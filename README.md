# with예준

예준과 함께하는 그래머 인 유즈 중급(Grammar in Use Intermediate) 영어 학습 + 데일리 루틴·냉장고 관리 웹앱입니다. 책의 Unit 1(현재진행 I am doing)부터 Unit 142(동사구)까지 하루 한 유닛씩, 그 유닛의 실제 본문·예문을 정독하고 소리 내어 읽은 뒤 **유닛별 Exercises 연습문제**로 문장을 직접 풀며 공부합니다.

- 실행 주소: https://jj911015-arch.github.io/with-yejun/
- 설치 없이 브라우저에서 바로 열리고, 휴대폰에서는 "홈 화면에 추가"로 앱처럼 쓸 수 있습니다.
- 모든 기록(학습 진도, 식단, 체중, 냉장고 목록)은 서버로 보내지 않고 그 기기 브라우저에만 저장됩니다.

## 구성

| 파일 | 설명 |
| --- | --- |
| `index.html` | 앱 전체 (HTML·CSS·JS 한 파일) |
| `english-curriculum.json` | 그래머 인 유즈 중급 전체 **142유닛** 커리큘럼 (Unit 1~142, 하루 한 유닛). `data/units/*.py`와 `data/exercises.py`를 원본으로 `data/build.py`로 생성합니다 |
| `demo-diary.json` | 매일 영어 일기 첨삭본 (original · v1 원문 살린 교정 · v2 원어민 회화, 각 버전 🔊 듣기) |
| `manifest.json` | 홈 화면 추가(PWA) 설정 |
| `demo-diet.json`, `demo-fridge.json`, `seed-weight.json` | 식단·냉장고·체중 초기 데이터 (비어 있는 상태로 시작) |
| `assets/` | 아이콘과 캐릭터 이미지 |
