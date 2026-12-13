# Socratic StudyVault

읽은 내용을 정리하고, 그 내용을 **새로운 문제에서 혼자 쓸 수 있는지** 확인하는 학습 튜터입니다. 자료를 주면 출처를 따라갈 수 있는 Obsidian 볼트를 만들고, 주제만 주면 대화에서 바로 시작합니다.

예를 들어 시험 문제에서 답을 맞혔지만 이유를 추측했다고 해 보세요. 튜터는 객관식 정답을 그대로 기록합니다. 이어서 조건 하나가 바뀐 문제를 보기 없이 풀어 보게 합니다. 다음 주에 돌아오면 같은 개념을 다른 사례로 꺼내, 기억이 남아 있는지 확인합니다.

## 이렇게 시작하세요

| 하고 싶은 공부 | 첫 요청 예시 |
| --- | --- |
| 자격증 | `$socratic-studyvault 이 자격증의 공식 출제기준과 예시 문제를 첨부했어. 6주 동안 준비할 거야. 출제기준별로 범위를 정리하고 오늘은 실기 한 문제부터 내줘.` |
| 기술 심화 | `$socratic-studyvault 언어 모델의 temperature를 배우고 싶어. 작은 예로 출력이 어떻게 달라질지 내가 예측하게 해줘. 한 번에 질문 하나씩 하자.` |
| 전공 과목 | `$socratic-studyvault 강의계획서와 1주 차 강의노트야. 주 2회 30분씩 공부할 수 있어. 중간고사까지 학습 지도를 만들고, 첫 주 내용을 다음 주에도 다시 물어봐 줘.` |

자격증은 시행기관의 출제기준과 문항 형식을 기준으로 준비합니다. AWS 같은 IT 시험의 시나리오 문제, 계산 풀이, 구술 답변, 실기 결과물처럼 시험에 맞는 방식으로 연습할 수 있습니다. 처음 듣는 분야라면 “시험 범위 중 내가 알고 있는 것부터 확인해 줘”로 시작하세요.

## 두 스킬에서 가져온 것

| | StudyVault Tutor | Socratic Tutor | 통합 스킬에서의 연결 |
| --- | --- | --- | --- |
| 출발점 | 문서·코드·기존 노트를 읽고 개념별로 원문 위치를 기록 | 짧은 문답으로 이미 알고 있는 내용과 막히는 지점을 찾음 | 같은 개념 ID로 진단 결과와 읽을 자료를 연결 |
| 연습 | 4문항 4지선다, 오답 중심 재출제, 범위별 퀴즈 | 한 번에 한 질문, 예측·반례·설명, 막힐 때 단계적 도움 | 틀린 선택지를 다른 사례의 질문으로 바꾸고, 이해한 개념을 다시 시험 형식으로 연습 |
| 진도 | 시도·정답·최근 오답을 JSON과 Obsidian 대시보드에 저장 | 독립적인 수행으로 0–5 수준을 판정하고 간격을 두어 복습 | 정답률, 설명·적용 수준, 다음 복습일을 나란히 표시 |
| 마무리 | 저장한 볼트로 다음 대화에서 재개 | 여러 하위 기술을 섞어 최종 평가 | 계획에 평가 범위와 미해결 항목을 남겨 다음 세션에서 이어서 평가 |

정답률 **4/4**는 네 문제를 맞혔다는 뜻입니다. 숙련도 **4/5**는 새로운 사례를 도움 없이 풀고 근거를 제시했다는 뜻입니다. 숙련도를 올릴 때는 서로 다른 두 사례와 단서 없는 회상 근거를 요구합니다. **5/5**에는 다른 사람에게 가르칠 수 있는 설명과 경계 사례를 다룬 근거가 모두 필요합니다. 아직 관찰하지 못한 개념은 빈칸으로 남깁니다.

## 설치

**Codex**에서는 저장소의 [socratic-studyvault 폴더](skills/socratic-studyvault)를 프로젝트의 `.agents/skills/` 아래에 복사하고 새 대화에서 `$socratic-studyvault`를 호출하세요. 최종 경로는 `.agents/skills/socratic-studyvault/SKILL.md`입니다. 한 컴퓨터에서 여러 프로젝트에 쓰려면 Codex의 사용자 스킬 디렉터리에 같은 폴더를 복사하세요. 통합 스킬 하나로 두 학습 방식을 모두 쓸 수 있습니다. [Codex 스킬 설치 경로](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)

**ChatGPT 웹**에서 **Plugins → Add ZIP file** 메뉴가 보이면 [릴리스의 socratic-studyvault.zip](https://github.com/duaghwls/socratic-studyvault/releases/download/v1.0.1/socratic-studyvault.zip)을 가져오세요. 이 파일 안에는 `plugin.json`과 스킬이 들어 있습니다. 학습을 마친 뒤 받는 볼트 ZIP은 학습자 본인의 노트와 진도를 담습니다. [ChatGPT 플러그인 ZIP 가져오기](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)

## 다음 학습에서 이어가기

- 볼트의 시작점은 `00-Dashboard/Study-Map.md`입니다. 장기 과정의 목표와 다음 할 일은 `Learning-Plan.md`, 정답률과 설명·적용 수준은 `Learning-Progress.md`에서 확인하세요. 두 노트 모두 `00-Dashboard/` 안에 있습니다.
- “지난번에 틀린 개념부터”, “난도를 올려 줘”, “이번엔 답을 설명해 줘”, “진도만 보여 줘”처럼 요청할 수 있습니다. 전체 과정의 완료 여부는 목표 수준과 종합 평가 결과로 판정합니다.
- 새 대화에는 최신 학습 볼트 ZIP을 주고 “이어서 공부하자”고 하세요. 기존 StudyVault v1 볼트도 이어서 쓸 수 있습니다. 이전 객관식 기록은 보존되고, 설명·적용 수준은 새 관찰부터 쌓입니다.
- 파일을 쓸 수 없는 채팅에서는 “상태 저장해 줘”라고 하면 다음 대화에 붙여 넣을 체크포인트를 줍니다. 정식 파일 기록에 합칠 때는 해당 볼트의 원본 JSON과 노트도 필요합니다.

## 출처와 라이선스

볼트 구성, 표준 4지선다 라운드, 진도 및 ZIP 도구는 `duaghwls/studyvault-tutor` 리비전 `3281af0`을 바탕으로 확장했습니다. 그 포팅의 원작은 `bevibing/tutor-skills`입니다. 원작자의 저작권 표시와 MIT 허가문을 함께 배포합니다. [StudyVault Tutor 기반 리비전](https://github.com/duaghwls/studyvault-tutor/commit/3281af097cfafd0b0d6a55db6dd777553fd4c90f) · [최초 원본](https://github.com/bevibing/tutor-skills/tree/397110c9fefbc6bd5444277686600aec28063c05) · [MIT 라이선스](LICENSE)

문답 방식은 제공된 **Socratic Tutor** 설계에서 착안했습니다. 진단, 한 번에 한 질문, 독립 수행에 따른 수준 판정, 간격 복습, 최종 평가를 이 스킬의 개념 노트와 진도 형식에 맞춰 새로 작성했습니다.

보조 도구는 Python 3.10 이상에서 표준 라이브러리로 실행됩니다. [스킬 지침](skills/socratic-studyvault/SKILL.md) · [진도 포맷과 명령](skills/socratic-studyvault/references/continuity.md)
