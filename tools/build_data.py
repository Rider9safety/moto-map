"""공익신고 CSV → 지도용 data/data.js 생성
사용법: python build_data.py 공익신고.csv data/data.js
필요 패키지: pip install pandas numpy scikit-learn
입력 열: 순번,경도,위도,발생지역,도로교통법 처분결과,차량구분,처리결과,인정실적 (CP949 인코딩)
"""
import json
import pandas as pd, numpy as np, json, sys
from sklearn.neighbors import BallTree
R=6371000.0; SRC=sys.argv[1];RAD=100;MIN=30
df=pd.read_csv(SRC,encoding='cp949').dropna(subset=['경도','위도']).reset_index(drop=True)
X=np.radians(df[['위도','경도']].values)
# 후보 중심: 좌표 반올림(약 10m) 고유값
cand=df[['위도','경도']].round(4).drop_duplicates().values
tree=BallTree(X,metric='haversine')
alive=np.ones(len(df),bool)
cand_idx=tree.query_radius(np.radians(cand),r=RAD/R)
counts=np.array([len(i) for i in cand_idx])
zones=[];order=np.argsort(-counts)
import heapq
heap=[(-c,i) for i,c in enumerate(counts)];heapq.heapify(heap)
while heap:
    negc,i=heapq.heappop(heap)
    idx=cand_idx[i];idx=idx[alive[idx]]
    if len(idx)!=-negc:
        if len(idx)>0: heapq.heappush(heap,(-len(idx),i))
        continue
    if len(idx)<MIN: break
    alive[idx]=False; zones.append(idx)
print('zones',len(zones),'covered',sum(len(z) for z in zones),'of',len(df))
sz=np.array([len(z) for z in zones]);print(np.percentile(sz,[0,25,50,75,90,99,100]))

# ---- 구역별 집계 및 파일 생성 ----
from collections import Counter
df=pd.read_csv(SRC,encoding='cp949')
total=len(df)
df['유형']=None
df0=df
df=df.dropna(subset=['경도','위도']).reset_index(drop=True)
LAW={'제5조':'신호·지시 위반','제13조1항':'보도 통행','제13조3항':'중앙선 침범','제13조5항':'안전지대 진입',
'제14조2항':'통행차로 위반','제14조5항':'진로변경 금지 위반','제18조':'횡단·유턴·후진 위반','제23조':'끼어들기',
'제25조1항':'교차로 통행방법 위반','제25조2항':'교차로 통행방법 위반','제25조5항':'교차로 통행방법 위반','제25조':'교차로 통행방법 위반',
'제27조1항':'보행자 보호의무 위반','제32조':'정차·주차 금지 위반','제38조1항':'방향지시 위반','제48조1항':'안전운전 의무 위반',
'제50조3항':'안전모 미착용'}
df['유형']=df['도로교통법 처분결과'].map(LAW).fillna('기타');df0['유형']=df0['도로교통법 처분결과'].map(LAW).fillna('기타')
SIDO={'서울특별시':'서울','부산광역시':'부산','대구광역시':'대구','인천광역시':'인천','광주광역시':'광주','대전광역시':'대전','울산광역시':'울산','세종특별자치시':'세종','경기도':'경기','강원특별자치도':'강원','충청북도':'충북','충청남도':'충남','전북특별자치도':'전북','전라남도':'전남','경상북도':'경북','경상남도':'경남','제주특별자치도':'제주','전남광주통합특별시':'전남광주'}
out=[]
for k,idx in enumerate(zones):
    z=df.iloc[idx]
    addr=z['발생지역'].mode().iat[0]; p=addr.split()
    sido=SIDO.get(p[0],p[0][:2])
    # 시군구: 두번째(+세번째가 '구'로 끝나면 합침, 예: 수원시 영통구)
    sg=p[1] if len(p)>1 else ''
    rest=p[2:]
    if rest and rest[0].endswith('구') and sg.endswith('시'): sg=sg+' '+rest[0]; rest=rest[1:]
    dong=' '.join(rest[:-1]) if len(rest)>1 else (rest[0] if rest else '')
    lot=rest[-1] if len(rest)>1 else ''
    name=f"{dong} {lot}".strip()+' 일대'
    tc=Counter(z['유형']).most_common()
    fine=int((z['처리결과']=='과태료').sum())
    out.append({'id':f'r{k}','name':name,'sido':sido,'sigungu':sg,'lat':round(float(z['위도'].mean()),6),'lng':round(float(z['경도'].mean()),6),
      'count':int(len(z)),'issue':', '.join(t for t,_ in tc[:2]),'types':[[t,int(c)] for t,c in tc],'fine':fine})
out.sort(key=lambda d:-d['count'])
for i,d in enumerate(out): d['rank']=i+1; d['id']=f'r{i}'
types=Counter(df0['유형']).most_common()
sidoc=Counter(df0['발생지역'].str.split().str[0].map(lambda s:SIDO.get(s,s))).most_common()
stats={'total':total,'zones':len(out),'inZones':int(sum(d['count'] for d in out)),'fine':int((df0['처리결과']=='과태료').sum()),
 'types':[[t,int(c)] for t,c in types],'sido':[[s,int(c)] for s,c in sidoc]}
js=f"""/*
 * 이륜차 안전지도 기본 자료
 * ─────────────────────────────────────────────
 * 공익제보 다발존: 2026년 이륜차 공익신고 자료(194,872건)를 집계하여 생성
 *   - 선정기준: 반경 100m 내 공익신고 30건 이상인 구역
 *   - 산정방식: 신고가 가장 많은 지점부터 반경 100m 구역을 차례로 지정(중복 집계 없음)
 *   - 개별 신고의 상세 위치는 포함하지 않고 구역 단위 집계값만 수록
 * 사고 다발지점: 비어 있음 — [자료 불러오기]로 도로교통공단 원자료 CSV를 불러오거나 이 파일에 추가
 */
window.SITE_INFO={{title:"이륜차 안전지도",subtitle:"공익제보 다발존 · 교통사고 다발지점",baseDate:"2026년 공익신고 기준",
source:"한국교통안전공단 이륜차 공익신고 자료(2026년)",accidentSource:""}};
window.REPORT_STATS={json.dumps(stats,ensure_ascii=False)};
window.HOTSPOTS=[
"""+",\n".join(json.dumps({'type':'report',**d},ensure_ascii=False,separators=(',',':')) for d in out)+"\n];\n"
open(sys.argv[2] if len(sys.argv)>2 else 'data/data.js','w',encoding='utf-8').write(js)
print(len(out),stats['inZones'],stats['fine']); print(out[:5]); print(types[:8]); print(sidoc)
