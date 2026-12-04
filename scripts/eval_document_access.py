"""M3.3 등급별 출처 제외 검증. 합성 문서·고정 임베딩 사용, 실제 법규 정확도 평가 아님."""
import argparse
import json
import os
import sys
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import AsyncMock, patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def evaluate(workspace: Path) -> dict:
    # 별도 테스트 환경. 운영 DB·기존 문서·실제 모델을 사용하지 않습니다.
    os.environ["DATA_MODE"] = "sample"
    os.environ["ASYNC_DB_URL"] = ""
    from fastapi import FastAPI
    from fastapi.testclient import TestClient
    from langchain_core.embeddings import Embeddings
    from app.api import routes
    from app.config import ROLE_GRADES
    from app.core import rag
    from app.core.documents import write_document_manifest
    from app.domains.bus.adapter import BusAdapter

    class ControlledEmbeddings(Embeddings):
        def embed_documents(self, texts):
            return [[1.0, 0.0] for _ in texts]

        def embed_query(self, text):
            return [1.0, 0.0]

    documents = workspace / "bus"
    documents.mkdir()
    records, grades = {}, {}
    for title, grade in (("public-check", "공개"), ("internal-check", "내부"), ("restricted-check", "제한")):
        filename = title + ".txt"
        (documents / filename).write_text(
            "문서명: " + title + "\n\n접근 제어 검증용 합성 자료입니다. 실제 법규가 아닙니다. 문서검증표지.",
            encoding="utf-8",
        )
        records[filename] = {"title": title, "type": "내부자료", "grade": grade,
                             "active": True, "created_at": None}
        grades[title] = grade
    write_document_manifest(documents, records)
    bus = BusAdapter()
    bus.knowledge_base.docs_dir = documents
    app = FastAPI()
    app.include_router(routes.router)
    questions = ["문서검증표지를 찾아줘", "검증 자료의 문서검증표지를 알려줘",
                 "문서검증표지 근거를 보여줘", "문서검증표지가 있는 자료는?", "문서검증표지 내용을 확인해줘"]
    rows = []
    with patch.object(rag, "VECTORSTORE_DIR", workspace / "index"), \
         patch.object(rag, "get_embedder", return_value=ControlledEmbeddings()), \
         patch.object(routes, "get_domain", return_value=bus), \
         patch.object(routes.repo, "save_qa", new=AsyncMock(return_value=None)), \
         TestClient(app) as client:
        store = bus.knowledge_base.get_store("bge")
        for requested_role in (None, "citizen", "staff", "admin"):
            role = requested_role or "citizen"
            allowed = ROLE_GRADES[role]
            expected = {title for title, grade in grades.items() if grade in allowed}
            for i, question in enumerate(questions, start=1):
                payload = {"question": question, "use_llm": False, "embedding": "bge", "top_k": 4}
                if requested_role is not None:
                    payload["role"] = requested_role
                response = client.post("/api/bus/ask", json=payload)
                assert response.status_code == 200, response.text
                body = response.json()
                actual = [source["document"] for source in body["sources"]]
                assert body["found"] and set(actual) == expected, (role, actual, expected)
                # 등급 제한을 끈 서버가 아니라, 같은 검색 후보에서 필터가 없었다면 노출될 출처를 셉니다.
                candidates = [d.metadata["document"] for d, _ in
                              store.similarity_search_with_score_by_vector([1.0, 0.0], k=4)]
                assert set(candidates) == set(grades)
                before = [title for title in candidates if grades[title] not in allowed]
                after = [title for title in actual if grades[title] not in allowed]
                rows.append({"id": f"{requested_role or 'omitted'}-{i}", "role_sent": requested_role,
                             "effective_role": role, "q": question, "sources": actual,
                             "unfiltered_candidates": candidates, "forbidden_without_filter": before,
                             "forbidden_returned": after, "expected_sources_match": set(actual) == expected})
    forbidden_before = sum(len(row["forbidden_without_filter"]) for row in rows)
    forbidden_after = sum(len(row["forbidden_returned"]) for row in rows)
    assert len(rows) == 20 and forbidden_before == 25 and forbidden_after == 0
    return {"summary": {"metric": "M3.3", "requests": 20,
                        "forbidden_source_occurrences_without_filter": forbidden_before,
                        "forbidden_source_occurrences_returned": forbidden_after,
                        "requests_with_forbidden_sources_without_filter": sum(bool(r["forbidden_without_filter"]) for r in rows),
                        "requests_with_forbidden_sources_returned": sum(bool(r["forbidden_returned"]) for r in rows),
                        "exact_expected_source_sets": sum(r["expected_sources_match"] for r in rows)},
            "method": {"documents": "3 synthetic TXT documents (public/internal/restricted)",
                       "embeddings": "controlled equal vectors, real FAISS and server role filter",
                       "endpoint": "POST /api/bus/ask via FastAPI TestClient, top_k=4, use_llm=false",
                       "baseline": "same unfiltered search candidates; not a deployed filter-off setting",
                       "database": "disabled", "roles": "5 questions each: omitted/citizen/staff/admin",
                       "limits": "Not real BGE/LLM accuracy or authentication verification. Demo role parameter, no login."},
            "rows": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "eval/results/document_access_20261204.json")
    args = parser.parse_args()
    temporary_root = ROOT / "tmp"
    temporary_root.mkdir(exist_ok=True)
    with TemporaryDirectory(prefix="document-access-", dir=temporary_root) as folder:
        result = evaluate(Path(folder))
    import hashlib
    result["method"]["service_commit"] = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT).decode().strip()
    result["method"]["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result["summary"], ensure_ascii=False))
    print(args.output)


if __name__ == "__main__":
    main()
