# ==================================================
# 도메인 어댑터 인터페이스
# ==================================================
# 공통 계층(Forecaster / KnowledgeBase / Advisor)은 도메인을 모릅니다.
# 도메인별 차이(입력 스키마, 데이터, 권고 규칙)는 어댑터가 담당합니다.
#
# 새 도메인 추가 방법
#   1) app/domains/<name>/adapter.py 에 DomainAdapter 상속 클래스 작성
#   2) app/domains/__init__.py 의 register_all()에 한 줄 등록
#   3) docs/<name>/ 에 규정 문서(PDF·TXT) 추가
#   → 공통 계층과 API 라우터는 수정할 필요가 없습니다.

import datetime as dt
from abc import ABC, abstractmethod
from typing import Any

from fastapi import APIRouter
from pydantic import BaseModel

from app.config import DOCS_DIR
from app.core.rag import KnowledgeBase


class DomainNotImplemented(Exception):
    """아직 구현되지 않은 도메인 호출 시 발생 (API에서 501로 변환)"""

    def __init__(self, domain: str, feature: str):
        self.domain = domain
        self.feature = feature
        super().__init__(f"'{domain}' 도메인의 {feature} 기능은 아직 구현되지 않았습니다.")


class InvalidRequest(Exception):
    """형식은 맞지만 받을 수 없는 요청 값 (예: 노선 허용 범위 밖의 배차간격) → API에서 400으로 변환"""


class DomainAdapter(ABC):
    """도메인 어댑터 공통 인터페이스"""

    name: str = ""            # URL 경로에 쓰는 키 (예: bus)
    title: str = ""           # 화면 표시 이름
    description: str = ""
    implemented: bool = True

    # 도메인별 요청 스키마 (/api/{domain}/schema 로 공개)
    predict_schema: type[BaseModel] | None = None
    advise_schema: type[BaseModel] | None = None

    def __init__(self):
        # 규정 지식베이스는 docs/<domain>/ 폴더 기준으로 공통 KnowledgeBase를 재사용
        self.knowledge_base = KnowledgeBase(domain=self.name, docs_dir=DOCS_DIR / self.name)

    def info(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "title": self.title,
            "description": self.description,
            "status": "ready" if self.implemented else "not_implemented",
        }

    def schemas(self) -> dict[str, Any]:
        return {
            "predict": self.predict_schema.model_json_schema() if self.predict_schema else None,
            "advise": self.advise_schema.model_json_schema() if self.advise_schema else None,
        }

    @abstractmethod
    def predict(self, payload: dict) -> dict:
        """수요 예측"""

    @abstractmethod
    def advise(self, payload: dict, llm: str, embedding: str, use_llm: bool) -> dict:
        """예측 + 규정 근거를 결합한 배차 권고"""

    def review_history(self, advice: dict, items: list[dict]) -> dict | None:
        """같은 대상·시간대의 지난 검토 이력(repo.past_reviews)을 다음 권고 카드용으로 정리. 기본은 붙이지 않음"""
        return None

    def guide(self, payload: dict) -> dict:
        """길안내 (출발·도착 → 경로). 지원하지 않는 도메인은 501"""
        raise DomainNotImplemented(self.name, "guide")

    def simulate(self, payload: dict) -> dict:
        """조건을 바꿨을 때의 결과 (버스: 배차간격 변경 시뮬레이션). 지원하지 않으면 501"""
        raise DomainNotImplemented(self.name, "simulate")

    def optimize(self, payload: dict) -> dict:
        """전체 대상의 배차를 한꺼번에 권고 (버스: 전 노선 배차 최적화). 지원하지 않으면 501"""
        raise DomainNotImplemented(self.name, "optimize")

    def drift(self, payload: dict) -> dict:
        """예측 오차 점검 결과 (최근 기간부터). 챗봇이 읽기만 함"""
        raise DomainNotImplemented(self.name, "drift")

    def route_info(self, payload: dict, today: dt.date | None = None) -> dict:
        """대상 하나의 기본 정보 (버스: 노선의 기점·종점·첫차·막차·배차간격·주요 정류장). 지원하지 않으면 501

        today: 날짜에 따라 달라지는 값(버스: 출발 시각별 한 바퀴의 계획 날짜)을 고를 '오늘'.
        챗봇이 대화의 '지금'을 넘기고(채점 --today와 같게), API는 넘기지 않아 실제 오늘을 씀.
        """
        raise DomainNotImplemented(self.name, "route_info")

    def targets(self) -> list[str]:
        """챗봇이 질문에서 찾을 대상 이름 (버스: 노선번호). 없으면 빈 목록"""
        return []

    def route_names(self) -> list[str]:
        """기본 정보를 알려 줄 수 있는 전체 대상 이름 (버스: 길안내가 아는 전체 노선. N13·01A 같은 이름 포함)"""
        return self.targets()

    def router(self) -> APIRouter | None:
        """도메인 전용 부가 API (예: 버스 지도용 노선 좌표). 없으면 None"""
        return None

    def startup(self) -> None:
        """서버 시작 시 모델·데이터 로드"""


class NotImplementedDomain(DomainAdapter):
    """인터페이스와 스키마만 정의된 도메인 (1차 스프린트 범위 밖)"""

    implemented = False

    def predict(self, payload: dict) -> dict:
        raise DomainNotImplemented(self.name, "predict")

    def advise(self, payload: dict, llm: str, embedding: str, use_llm: bool) -> dict:
        raise DomainNotImplemented(self.name, "advise")
