# 이륜차 안전지도 — 무료 배포 안내

이륜차 공익제보 다발존과 이륜차 교통사고 다발지점을 지도에 표시하는 정적 웹사이트입니다.
서버·DB가 필요 없어 GitHub Pages, Netlify 등 무료 호스팅에 그대로 올릴 수 있습니다.

## 1. 폴더 구성
| 경로 | 내용 |
|---|---|
| index.html | 웹사이트 본체(모바일 대응) |
| lib/ | 지도 라이브러리(Leaflet 1.9.4, MarkerCluster 1.5.3) — 수정 불필요 |
| data/data.js | 기본 표시 자료 — 2026년 이륜차 공익신고 194,872건을 집계한 공익제보 다발존 963곳 |
| tools/build_data.py | 공익신고 원자료 CSV로 data.js를 다시 만드는 스크립트(연도별 갱신용) |
| data/공익제보다발존_양식.csv | 공익제보 다발존 CSV 작성 양식 |

## 2. 무료 배포 (GitHub Pages, 약 10분)
1. github.com 가입 → 우측 상단 [+] → New repository → 이름 입력(예: moto-map) → Public → Create
2. 저장소 화면에서 "uploading an existing file" 클릭 → 압축을 푼 폴더 안의 파일·폴더 전체를 끌어다 놓기 → Commit changes
3. Settings → Pages → Branch를 `main` / `(root)` 로 지정 → Save
4. 1~2분 후 `https://아이디.github.io/moto-map/` 주소로 접속(휴대폰 포함)

※ 대안: app.netlify.com/drop 에 폴더를 끌어다 놓으면 가입 후 즉시 주소가 발급됩니다.

## 3. 실제 자료 반영 방법
### (가) 사고 다발지점 — 공공데이터포털 원자료
- 공공데이터포털 「전국교통사고다발지역표준데이터」(한국도로교통공단) CSV 내려받기
  https://www.data.go.kr/data/15029185/standard.do
- 「한국도로교통공단_이륜차 교통사고 다발지역」(Open API) 참고
  https://www.data.go.kr/data/15105286/openapi.do
- 사이트의 [자료 불러오기] → 사고 다발지점 CSV에 그대로 선택하면 ‘사고유형구분’이 이륜차인 행만 자동 선별됩니다. (UTF-8·EUC-KR 모두 인식)

### (나) 공익제보 다발존 — 2026년 공익신고 자료 반영 완료
- 선정기준: 반경 100m 내 공익신고 30건 이상 구역(신고 최다 지점부터 순차 지정, 중복 집계 없음)
- 게시 범위: 구역 단위 집계값(신고건수, 위반유형별 건수, 과태료 건수)만 수록하며 개별 신고 위치와 상세 주소는 수록하지 않음
- 갱신 방법: `python tools/build_data.py 신고자료.csv data/data.js` 실행 후 data.js만 다시 업로드

### (다) 모든 방문자에게 동일 자료를 보여주려면
[자료 불러오기]는 해당 기기 브라우저에만 저장됩니다. 대외 공개용으로는 data/data.js 의 HOTSPOTS 목록을
실제 자료로 교체한 뒤 GitHub에 다시 올리십시오. (SITE_INFO의 baseDate·source도 함께 수정)

## 4. 유의사항
- 공익제보 자료는 개인정보(제보자·차량번호 등)를 제외하고 지점 단위 집계값만 게시하십시오.
- 기관 명의로 대외 게시할 경우 정보보안·홈페이지 운영 관련 내부 승인 절차를 확인하십시오.
- 배경지도는 OpenStreetMap 무료 타일을 사용합니다(대량 접속 서비스로 확대 시 VWorld 등 공공 배경지도 전환 권장).
