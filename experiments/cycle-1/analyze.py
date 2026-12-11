#!/usr/bin/env python3
"""Aggregate the preregistered synthetic E1 cohort and print its branch."""
import csv
from pathlib import Path

CYCLE_DIR = Path(__file__).resolve().parent
VALID_REASONS = {"location_trust", "price", "schedule", "other"}


def report(path: Path) -> str:
    with path.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))

    session_ids = set()
    confirmed = 0
    trust_holds = 0
    for row in rows:
        code = row["session_id"]
        if not code or code in session_ids:
            raise ValueError(f"세션 코드가 비어 있거나 중복됨: {code!r}")
        session_ids.add(code)
        if row["source"] != "synthetic" or row["variant"] != "home":
            raise ValueError(f"{code}: E1 가상 주거지 조건만 집계 가능")
        result = row["result"]
        reason = row["reason_code"]
        if result == "confirmed" and reason == "":
            confirmed += 1
        elif result == "held" and reason in VALID_REASONS:
            trust_holds += reason == "location_trust"
        else:
            raise ValueError(f"{code}: 결정 또는 사유 코드 오류")
        if not row["qualitative_note"].strip():
            raise ValueError(f"{code}: 정성 시나리오 없음")

    count = len(session_ids)
    if count != 6:
        branch = "보류 — 유효 표본 6명 조건을 충족하지 않음"
    elif confirmed >= 4:
        branch = "리허설 분기 Persevere — E4 재현 계획"
    elif confirmed < 3 and trust_holds >= 3:
        branch = "리허설 분기 Pivot P1 — 파트너 거점 재실험 계획"
    else:
        branch = "리허설 분기 재실험 — 증거 보완"
    rate = f"{confirmed / count:.1%}" if count else "산출 불가"
    lines = [
        "E1 / H1 / M2 — 가상 데이터 리허설 (실제 사용자 0명)",
        f"유효 시나리오: {count}개",
        f"요청 확정: {confirmed}/{count} ({rate})",
        f"장소 신뢰 보류: {trust_holds}건",
        "사전 기준: 6개 중 4개 이상 통과, 3개 미만 실패, 장소 신뢰 보류 3건 이상이면 T1",
        f"판단: {branch}",
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    print(report(CYCLE_DIR / "synthetic-responses.csv"))
