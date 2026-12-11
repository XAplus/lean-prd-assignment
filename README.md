# 짐틈 · Lean PRD Skill

AI Open Source Software Week 18 과제. 부산역에 일찍 도착한 자유여행객의 짐 보관을 사례로, 아이디어에서 가설·지표·MVP·실험·팀·스택·마일스톤·Pivot 조건을 연결한다.

- [PRD 개요와 12개 파일 안내](docs/prd/00-overview.md)
- [BML 로그](docs/prd/11-bml-log.md)
- [자동 검증 결과](docs/prd/VALIDATION.txt)

## 실행

Claude Code를 저장소 루트에서 열고 다음 프롬프트를 사용할 수 있다.

```text
/lean-prd 부산역에 일찍 도착한 자유여행객이 체크인 전 도보권에서 짐 맡길 곳을 찾는 웹 서비스
/lean-prd cycle H1 E1 결과와 증빙을 읽고 docs/prd에 반영해 줘
```

이미 문서가 있는 작업 폴더에서는 기존 사이클 로그가 보존된다. 생성부터 재현하려면 별도 작업 폴더에 `.claude/skills/lean-prd/`를 같은 경로로 옮긴다.

```sh
python3 .claude/skills/lean-prd/scripts/validate_prd.py docs/prd
```

## 실험과 기록

- [Cycle 1 증빙 및 프로토타입](experiments/cycle-1/README.md)
- [Skill 실행 기록과 Claude Code 재현 프롬프트](docs/skill-session.md)
- [회고 초안](RETROSPECTIVE.md)

가상 참가자 6개 중 확정은 2개, 장소 신뢰 보류는 3개였다. 사전 기준을 적용한 리허설에서 P1 Pivot을 반영했고 실제 표본은 0명이다. 실제 운영 결정은 보류 상태다.

```sh
python3 experiments/cycle-1/analyze.py
```
