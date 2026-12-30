# media-team-calendar

2026 마르투스 청년부 미디어팀 송년회용 어드벤트 캘린더. MEDIA TEAM 아홉 글자가 적힌 창문을 열면 선물과 미션이 나오고, 모두 열면 엔딩 크레딧과 개인 편지를 볼 수 있다.

## 파일

- `leader.html`: 팀장 준비용. 선물, 이름, 편지, 비밀번호를 적는다. 내용은 그 브라우저에만 저장된다.
- `database.rules.json`: 실시간 연결용 Firebase 규칙.
- `build_guest.py`: 팀장 화면에서 만든 코드로 팀원용 페이지를 만든다.

## 팀원용 페이지 만들기

1. `leader.html`의 "편지 쓰기 > 다 쓴 뒤: 팀원용 코드 만들기"에서 코드를 만들어 `code.txt`로 저장한다.
2. Firebase에서 Realtime Database를 만들고 규칙에 `database.rules.json`을 붙여 넣는다.
3. `python3 build_guest.py code.txt <데이터베이스 주소> index.html`
4. GitHub Pages로 `index.html`을 연다.

누가 어떤 창문을 열었는지는 Firebase로 모든 폰에 바로 반영된다. 저장되는 값은 창문 번호와 사람 번호뿐이고, 한 번 열린 창문은 규칙이 덮어쓰기를 막는다.

선물, 이름, 편지는 암호화되어 들어간다(PBKDF2, AES-GCM). 시작 암호와 봉투 비밀번호, "전체 복사"로 만든 백업은 저장소에 올리지 않는다.
