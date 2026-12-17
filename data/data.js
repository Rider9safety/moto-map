/*
 * 지도 기본 데이터 파일
 * ─────────────────────────────────────────────
 * ※ 아래 값은 화면 구성 확인용 "예시(가상) 데이터"입니다.
 *   실제 운영 시 이 파일의 내용을 실제 자료로 교체하거나,
 *   웹사이트 상단 [자료 불러오기] 메뉴에서 CSV를 불러오십시오.
 *
 * type : "report"   = 이륜차 공익제보 다발존
 *        "accident" = 이륜차 교통사고 다발지점
 * lat, lng : 위도, 경도 (WGS84, 소수점)
 */
window.SITE_INFO = {
  title: "이륜차 안전지도",
  subtitle: "공익제보 다발존 · 교통사고 다발지점",
  baseDate: "예시 데이터",          // 예: "2026.11.30 기준"
  source: "예시(가상) 데이터 — 실제 자료로 교체 필요"
};

window.HOTSPOTS = [
  // ── 공익제보 다발존 (예시) ──
  { type:"report", name:"강남역 사거리 일대", sido:"서울", sigungu:"강남구", lat:37.4979, lng:127.0276, count:142, issue:"인도주행·신호위반", note:"예시" },
  { type:"report", name:"신림역 교차로", sido:"서울", sigungu:"관악구", lat:37.4842, lng:126.9297, count:98, issue:"신호위반·번호판 가림", note:"예시" },
  { type:"report", name:"홍대입구역 일대", sido:"서울", sigungu:"마포구", lat:37.5572, lng:126.9245, count:87, issue:"인도주행", note:"예시" },
  { type:"report", name:"서면 교차로", sido:"부산", sigungu:"부산진구", lat:35.1577, lng:129.0592, count:76, issue:"신호위반", note:"예시" },
  { type:"report", name:"동대구역 앞", sido:"대구", sigungu:"동구", lat:35.8793, lng:128.6286, count:64, issue:"중앙선침범·인도주행", note:"예시" },
  { type:"report", name:"둔산동 시청 사거리", sido:"대전", sigungu:"서구", lat:36.3504, lng:127.3845, count:51, issue:"신호위반", note:"예시" },
  { type:"report", name:"구월동 일대", sido:"인천", sigungu:"남동구", lat:37.4486, lng:126.7027, count:47, issue:"안전모 미착용", note:"예시" },
  { type:"report", name:"상무지구 일대", sido:"광주", sigungu:"서구", lat:35.1521, lng:126.8495, count:39, issue:"인도주행", note:"예시" },

  // ── 교통사고 다발지점 (예시) ──
  { type:"accident", name:"영등포로터리 부근", sido:"서울", sigungu:"영등포구", lat:37.5170, lng:126.9076, count:9, dead:0, injured:11, note:"예시" },
  { type:"accident", name:"천호사거리 부근", sido:"서울", sigungu:"강동구", lat:37.5386, lng:127.1236, count:8, dead:1, injured:9, note:"예시" },
  { type:"accident", name:"수원역 교차로 부근", sido:"경기", sigungu:"수원시", lat:37.2664, lng:127.0001, count:7, dead:0, injured:8, note:"예시" },
  { type:"accident", name:"부평역 사거리 부근", sido:"인천", sigungu:"부평구", lat:37.4895, lng:126.7240, count:6, dead:0, injured:7, note:"예시" },
  { type:"accident", name:"반월당 교차로 부근", sido:"대구", sigungu:"중구", lat:35.8652, lng:128.5935, count:6, dead:1, injured:6, note:"예시" },
  { type:"accident", name:"연산교차로 부근", sido:"부산", sigungu:"연제구", lat:35.1858, lng:129.0817, count:5, dead:0, injured:6, note:"예시" },
  { type:"accident", name:"성정동 사거리 부근", sido:"충남", sigungu:"천안시", lat:36.8187, lng:127.1386, count:5, dead:0, injured:5, note:"예시" },
  { type:"accident", name:"전주 객사 부근", sido:"전북", sigungu:"전주시", lat:35.8182, lng:127.1446, count:4, dead:0, injured:4, note:"예시" }
];
