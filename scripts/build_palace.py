#!/usr/bin/env python3
"""Build data/palace-backgrounds.json for hanbok-prompt-kit v0.1.

Covers 7 Joseon palace/fortress spaces + 4 hanok spaces.
All factual notes are summaries of the public sources listed in SOURCES.md.
Run: python3 scripts/build_palace.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

P = {
    "khs_geunjeong": "https://digital.khs.go.kr/heri/heriDetail.do?ctptNo=1111102230000&ctptUid=13898859666526200071",
    "ency_geunjeong": "https://encykorea.aks.ac.kr/Article/E0002442",
    "ency_gyeonghoeru": "https://encykorea.aks.ac.kr/Article/E0002438",
    "ency_hyangwonjeong": "https://encykorea.aks.ac.kr/Article/E0002452",
    "khs_hyangwonjeong": "https://digital.khs.go.kr/heri/heriDetail.do?ctptNo=1121117610000&ctptUid=13898859672787200591",
    "ency_changdeok": "https://encykorea.aks.ac.kr/Article/E0055378",
    "royal_changdeok": "https://royal.khs.go.kr/ROYAL/contents/R102010000.do",
    "ency_huwon": "https://encykorea.aks.ac.kr/Article/E0025210",
    "ency_seokjojeon": "https://encykorea.aks.ac.kr/Article/E0015365",
    "ency_deoksugung": "https://encykorea.aks.ac.kr/Article/E0015361",
    "ency_banghwa": "https://encykorea.aks.ac.kr/Article/E0021826",
    "khs_banghwa": "https://digital.khs.go.kr/heri/heriDetail.do?ctptNo=1123117090000&ctptUid=13898859672612200576",
    "folk_hanok": "https://folkency.nfm.go.kr/topic/detail/8575",
    "history_hanok": "https://contents.history.go.kr/mobile/km/view.do?levelId=km_039_0040_0020_0010_0020_0020",
    "folk_madang": "https://folkency.nfm.go.kr/topic/detail/8319",
    "ency_dam": "https://encykorea.aks.ac.kr/Article/E0013772",
    "ency_jutaek": "https://encykorea.aks.ac.kr/Article/E0053452",
    "history_style": "https://contents.history.go.kr/front/km/view.do?levelId=km_039_0030_0030_0060",
    "history_arch": "https://contents.history.go.kr/mobile/km/view.do?levelId=km_039_0030_0030_0010",
    "ency_dancheong": "https://encykorea.aks.ac.kr/Article/E0013680",
    "folk_dancheong": "https://folkency.nfm.go.kr/topic/detail/11901",
    "koreana_dancheong": "https://www.koreana.or.kr/koreana/na/ntt/selectNttInfo.do?bbsId=1115&nttSn=125665",
    "ency_anchae": "https://encykorea.aks.ac.kr/Article/E0071924"
}

GLOBAL = {
    "positive_anchor_en": (
        "Authentic Korean Joseon palace architecture: grey to charcoal unglazed roof tiles (giwa), "
        "graceful concave roof slopes with gently upturned sock-toe eave corners (beoseon-ko) and a soft dipped center, "
        "whitewashed ridge line (yangseong), round timber columns with a subtle gentle middle swell (baeheullim), "
        "restrained dancheong in teal-green and cinnabar red on the bracket clusters and eaves, "
        "granite stone platform and balustrade, rough rectangular stone paving (bakseok) in the courtyard, "
        "wooden lattice doors pasted with hanji paper, warm ondol rooms and toenmaru verandas in hanok, natural mountain backdrop."
    ),
    "positive_anchor_ko": (
        "정통 조선 궁궐 건축: 회색~먹색 무유 기와, 부드러운 곡선 처마(앙곡)·버선코처럼 들린 귀, 처지는 중앙부(안허리곡), "
        "회반죽 양성 마루, 베흘림(민흘림) 둥근 기둥, 청록·주사 절제 단청, 화강암 기단·난간, 박석 마당, "
        "한지 창호 격자, 한옥의 구들·툇마루, 뒤쪽의 자연 산세."
    ),
    "negative_global": [
        "Forbidden City", "Chinese imperial palace", "yellow glazed tile roof", "golden roof",
        "bright golden ridge ornament", "vermilion imperial wall", "endless rows of red columns",
        "palace lantern arrays", "red lanterns everywhere", "Chinese dragon screen", "Chinese archway",
        "Japanese castle", "tenshu tower", "white plastered castle walls", "chidori-hafu gable",
        "golden shachihoko", "red torii gate", "vermilion Shinto shrine", "tatami room", "futon",
        "zen rock garden", "Chinese garden pavilion with yellow roof", "pagoda", "modern buildings",
        "skyscrapers", "power lines", "cars", "tourists", "plastic signage", "text", "watermark", "signature"
    ],
    "color_palette_hex": {
        "roof_tile_grey": "#5B5F63",
        "roof_tile_ink": "#2F3337",
        "ridge_whitewash": "#E9E5DA",
        "dancheong_teal": "#2E7D6E",
        "dancheong_green": "#3E8F7C",
        "dancheong_cinnabar": "#9B3A2E",
        "dancheong_ochre": "#C9A227",
        "dancheong_white": "#F2EFE6",
        "dancheong_ink": "#1F2326",
        "granite": "#B9B3A6",
        "bakseok_stone": "#9E998E",
        "hanji_paper": "#F1E7CF",
        "aged_wood": "#6B4A3A",
        "pine_green": "#3F5F4A"
    }
}

def space(**kw):
    return kw

spaces = []

spaces.append(space(
    id="gyeongbokgung_geunjeongjeon",
    name_ko="경복궁 근정전",
    name_en="Geunjeongjeon Hall, Gyeongbokgung Palace",
    romanization="Gyeongbokgung Geunjeongjeon",
    category="palace_hall",
    location="서울 종로구 경복궁",
    era="태조 4년(1395) 창건, 고종 4년(1867) 중건",
    designation="국보 제223호",
    context="조선 법궁 경복궁의 정전. 조회·즉위식·국가 의례와 외국 사신 접견이 열린 가장 격식 높은 전각.",
    architecture_dna={
        "roof": "정면 5칸·측면 5칸 중층 팔작지붕, 다포식. 회색~먹색 무유 기와, 양성(회반죽) 용마루, 용마루 끝 취두와 추녀마루의 용두·잡상.",
        "eaves": "겹처마. 중앙은 완만히 처지고 귀는 살짝 들리는 한국식 처마 곡선(앙곡·안허리곡).",
        "dancheong": "금모로 단청. 청·적·황·백·흑 오방색을 바탕으로 청록과 주사를 절제해 배색한 궁궐 단청. 공포부가 촘촘한 다포식.",
        "platform": "2중 월대(이중 기단). 장대석 난간, 하엽동자와 팔각 돌란대, 난간 엄지기둥의 12지신상·사신상·서수상. 중앙 계단 답도에는 봉황 돋을새김.",
        "courtyard": "넓은 박석 마당(세종대 박석 포장). 중앙 어도 좌우에 품계석이 늘어선다.",
        "interior": "통층 구조, 전돌 바닥, 뒤쪽 중앙 어좌와 일월오악도 병풍, 화려한 보개 천장.",
        "doors_windows": "솟을빗살 분합문과 교창. 원기둥에 귀솟음·안쏠림 기법.",
        "setting": "북악산 자락을 등지고, 행각이 마당을 둘러싼다."
    },
    signature_details=[
        "two-tier granite platform with stone balustrade and zodiac animal posts",
        "wide bakseok stone-paved courtyard with rank stones along the central path",
        "phoenix relief on the central stair ramp",
        "grey tiled double-eave hip-and-gable roof with whitewashed ridge",
        "dense multi-bracket sets (dapo) painted in teal-green and cinnabar",
        "red-brown round wooden columns"
    ],
    color_palette=["회색·먹색 기와", "양성 회반죽 마루(흰빛)", "청록·주사 단청", "석간주 기둥", "화강암 회색", "박석 잿빛"],
    prompt_block_en=(
        "Geunjeongjeon Hall of Gyeongbokgung Palace, Seoul, Joseon dynasty: a stately two-storey Korean hip-and-gable palace hall "
        "with a grey-charcoal tiled roof, whitewashed ridge line, upturned eave corners with a gentle sag in the middle, "
        "dense teal-green and cinnabar dancheong bracket clusters under the eaves, dark red-brown round wooden columns, "
        "standing on a two-tier granite stone platform with carved stone balustrades and zodiac animal posts, "
        "a wide courtyard paved with rough rectangular bakseok stones and rank stones along the central path, "
        "pine-covered mountain behind, clear autumn morning light, no people, no yellow roofs, authentic Korean palace architecture."
    ),
    negative_keywords=[
        "yellow glazed roof", "golden roof", "Forbidden City", "Chinese palace lanterns",
        "endless red columns", "Japanese castle", "tenshu", "torii", "Chinese marble dragon ramp"
    ],
    facts=[
        "근정전은 조선 법궁 경복궁의 정전으로 1395년 창건되었고 현존 건물은 1867년 중건된 것이다.",
        "정면 5칸·측면 5칸의 중층 팔작지붕 다포식 건물이며 내부는 통층이다.",
        "2중 월대의 난간 엄지기둥에는 12지신상·사신상·서수상이 조각되어 있고 중앙 계단 답도에는 봉황이 새겨져 있다.",
        "근정전에서 근정문에 이르는 마당에는 박석을 깔았고(세종대) 품계석이 배열되어 있다."
    ],
    sources=[P["khs_geunjeong"], P["ency_geunjeong"]]
))

spaces.append(space(
    id="gyeongbokgung_gyeonghoeru",
    name_ko="경복궁 경회루",
    name_en="Gyeonghoeru Pavilion, Gyeongbokgung Palace",
    romanization="Gyeongbokgung Gyeonghoeru",
    category="palace_pavilion",
    location="서울 종로구 경복궁 서북쪽",
    era="1412년 중건, 1867년 재건",
    designation="국보",
    context="나라의 경사 때 연회를 베풀고 외국 사신을 맞던 누각. 방형 연못 안 섬에 세워졌다.",
    architecture_dna={
        "roof": "정면 7칸·측면 5칸 중층 팔작지붕, 익공계. 회색 기와, 양성 마루, 취두·용두·잡상.",
        "structure": "48개의 기둥(24절기 상징). 하층은 사각 돌기둥, 상층은 나무기둥을 쓰고 아래가 넓고 위가 좁은 민흘림.",
        "site": "방형 연못 경회지 안 동쪽으로 치우친 섬. 장대석 축대 기단, 세 개의 돌다리로 육지와 연결. 서쪽에는 두 개의 작은 섬 당주.",
        "railing": "하엽동자와 팔각 돌란대, 엄지기둥의 12지신상.",
        "dancheong": "모로 단청. 상층 내부에 쌍봉·여의주 문양, 연등천장과 우물천장.",
        "eaves": "겹처마. 추녀마루와 용마루 곡선이 유연하다.",
        "water": "연못에 비친 누각과 소나무 섬, 버드나무, 석루조."
    },
    signature_details=[
        "large rectangular pond with a pavilion on a stone island",
        "three stone bridges connecting the island to the shore",
        "48 stone and timber columns with entasis",
        "two-tier hip-and-gable roof reflected in water",
        "stone balustrade with zodiac posts and lotus-leaf balusters",
        "small pine-covered islets in the pond"
    ],
    color_palette=["회색 기와", "연못의 청록·남색", "청록·주사 단청", "화강암 기단", "소나무 초록"],
    prompt_block_en=(
        "Gyeonghoeru Pavilion of Gyeongbokgung Palace, Seoul: a grand two-storey Korean pavilion with a grey tiled hip-and-gable roof "
        "and softly upturned eaves, standing on a stone island in the middle of a large rectangular palace pond; "
        "lower storey of square granite stone columns and upper storey of timber columns with entasis, stone balustrades "
        "with carved animal posts, three stone bridges linking the island to the shore, two small pine-covered islets, "
        "restrained teal-green and cinnabar dancheong under the eaves; calm water reflections, late afternoon golden light, "
        "distant mountain silhouette, no people, authentic Korean Joseon palace."
    ),
    negative_keywords=[
        "yellow roof", "golden pavilion", "Forbidden City", "Chinese lake pavilion", "large red lanterns",
        "Japanese castle", "torii gate", "stone lantern path", "Chinese marble boat"
    ],
    facts=[
        "경회루는 방형 연못 안 섬에 세운 정면 7칸·측면 5칸의 중층 팔작지붕 누각으로 기둥이 48개다.",
        "연못과 섬을 잇는 세 개의 돌다리가 있고 서쪽에는 두 개의 작은 섬 당주가 있다.",
        "하층은 사각 돌기둥, 상층은 나무기둥이며 돌난간에는 12지신상이 조각되어 있다.",
        "1412년(태종 12)에 크게 지었고 임진왜란으로 불탄 뒤 1867년(고종 4) 재건되었다."
    ],
    sources=[P["ency_gyeonghoeru"]]
))

spaces.append(space(
    id="gyeongbokgung_hyangwonjeong",
    name_ko="경복궁 향원정",
    name_en="Hyangwonjeong Pavilion, Gyeongbokgung Palace",
    romanization="Gyeongbokgung Hyangwonjeong",
    category="palace_pavilion",
    location="서울 종로구 경복궁 후원 향원지",
    era="1885년 추정",
    designation="보물",
    context="고종이 건청궁 앞 연못 향원지 가운데 섬에 세운 육각형 2층 정자. 왕과 가족의 휴식 공간.",
    architecture_dna={
        "roof": "정육각형 평면의 2층 정자, 육모지붕(모임지붕) 겹처마. 중심에 절병통을 얹는다. 회색 기와.",
        "structure": "육각형 초석 위에 1·2층을 관통하는 육모기둥. 단청은 모로.",
        "railing": "1층 평난간 툇마루, 2층 계자난간 툇마루.",
        "windows": "우물천장, 사방에 완자살창틀.",
        "site": "향원지 연못 가운데 작은 섬. 북쪽에서 목교 취향교(2021 복원)로 이어진다.",
        "water": "연꽃과 수초, 잉어가 있는 연못. 물안개와 반영."
    },
    signature_details=[
        "hexagonal two-storey pavilion on a small island",
        "six-sided pyramidal tiled roof with a ceramic finial",
        "wooden lattice windows and crossed-railing balustrade",
        "narrow wooden bridge to the northern shore",
        "lotus pond with soft mist and reflections"
    ],
    color_palette=["회색 기와", "연녹색 연못", "청록·주사 단청", "한지빛 창호", "소나무 초록"],
    prompt_block_en=(
        "Hyangwonjeong Pavilion of Gyeongbokgung Palace, Seoul: a delicate hexagonal two-storey Korean pavilion "
        "with a six-sided tiled pyramidal roof and a ceramic finial at the peak, standing on a small island in a lotus pond; "
        "timber lattice windows, railed verandas on both storeys, restrained teal-green and cinnabar dancheong, "
        "a narrow wooden bridge leading to the northern shore, lotuses and gentle mist on the water, "
        "soft dawn light, blue hour glow, no people, authentic Korean Joseon palace garden, not a Chinese pavilion."
    ),
    negative_keywords=[
        "octagonal Chinese pagoda", "yellow roof", "golden finial", "Japanese shrine", "torii",
        "stone lantern", "Chinese garden bridge with curved rails", "korean pavilion with red lanterns"
    ],
    facts=[
        "향원정은 향원지 가운데 섬 위에 세운 정육각형 2층 정자로 1885년 건립으로 추정된다.",
        "육모지붕 중앙에 절병통을 얹고 1·2층 툇마루에 각각 평난간과 계자난간을 두었다.",
        "향원지는 모서리를 둥글게 조성한 방형 연못이며 북쪽의 취향교가 섬과 이어진다."
    ],
    sources=[P["ency_hyangwonjeong"], P["khs_hyangwonjeong"]]
))

spaces.append(space(
    id="changdeokgung_injeongjeon",
    name_ko="창덕궁 인정전",
    name_en="Injeongjeon Hall, Changdeokgung Palace",
    romanization="Changdeokgung Injeongjeon",
    category="palace_hall",
    location="서울 종로구 창덕궁",
    era="1405년 창건, 1610년 중건 이후 여러 차례 중수",
    designation="국보 제225호",
    context="창덕궁의 정전. 즉위식과 조정 의식, 외국 사신 접견이 열렸고 1867년까지 약 270년간 실질 법궁 역할을 했다.",
    architecture_dna={
        "roof": "정면 5칸·측면 4칸 중층 다포계 팔작지붕. 회색 기와, 양성 마루, 취두·잡상.",
        "layout": "자연 지형을 살려 축을 곧게 강요하지 않고 건물을 배치. 인정문 앞 사다리꼴에 가까운 전정.",
        "courtyard": "품계석이 놓인 전정. 행각이 둘러싼다.",
        "dancheong": "궁궐 모로 단청. 청록과 주사를 절제한 오방색 배색.",
        "setting": "창덕궁은 자연과 조화를 이룬 가장 한국적인 궁으로 유네스코 세계유산(1997)에 등재되었다."
    },
    signature_details=[
        "two-storey hip-and-gable hall with multi-bracket sets",
        "grey tiled roof with gently curved eaves",
        "rank stones on the front courtyard",
        "surrounding low corridor buildings and stone walls",
        "wooded hills directly behind the palace"
    ],
    color_palette=["회색 기와", "청록·주사 단청", "화강암 회색", "한지빛 창호", "숲 초록"],
    prompt_block_en=(
        "Injeongjeon Hall of Changdeokgung Palace, Seoul: the main throne hall of a Joseon palace, a two-storey Korean building "
        "with a grey tiled hip-and-gable roof and softly upturned eaves, multi-bracket sets painted in restrained teal-green "
        "and cinnabar dancheong, standing on a granite stone platform at the head of a stone-paved courtyard lined with rank stones, "
        "low corridor buildings enclosing the yard, wooden lattice doors with hanji paper, a wooded mountain rising directly behind, "
        "early morning mist, no people, authentic Korean palace, quiet and natural."
    ),
    negative_keywords=[
        "yellow glazed tiles", "Forbidden City", "golden roof", "Chinese palace", "Japanese castle",
        "torii", "endless red colonnade", "red lanterns", "symmetrical Chinese axis"
    ],
    facts=[
        "인정전은 창덕궁의 정전으로 국보 제225호이며 정면 5칸·측면 4칸 중층 다포계 팔작지붕 건물이다.",
        "창덕궁은 1405년 창건되어 1610년 중건되었고 1867년 경복궁 중건까지 약 270년간 실질 법궁 역할을 했다.",
        "창덕궁은 자연 지형과 조화를 이룬 가장 한국적인 궁으로 1997년 유네스코 세계유산에 등재되었다."
    ],
    sources=[P["ency_changdeok"], P["royal_changdeok"]]
))

spaces.append(space(
    id="changdeokgung_huwon_buyongji",
    name_ko="창덕궁 후원·부용지·주합루",
    name_en="Changdeokgung Huwon (Secret Garden): Buyongji Pond and Juhamnu Pavilion",
    romanization="Changdeokgung Huwon Buyongji Juhamnu",
    category="palace_garden",
    location="서울 종로구 창덕궁 북쪽 후원",
    era="후원 1406년 조성, 주합루 1776년, 부용정 1792년",
    designation="창덕궁 및 후원 — 유네스코 세계유산(1997)",
    context="왕이 휴식하고 학문을 닦던 궁궐 정원. 부용지는 후원의 중심 공간이다.",
    architecture_dna={
        "pond": "약 1,000㎡의 사각형 연못 부용지. 가운데 지름 9m의 원형 인공섬 — 네모난 연못 안 둥근 섬은 천원지방 사상.",
        "pavilions": "남쪽 부용정(1792, 十자형 평면 팔작지붕), 북쪽 주합루(1776, 2층 누각, 1층 규장각), 동쪽 영화당.",
        "landscape": "자연 지세를 그대로 살리고 괴석·소나무·계류·연못을 배치. 인위적 직선 축보다 곡선 동선.",
        "roof": "회색 기와, 곡선 처마, 양성 마루.",
        "dancheong": "절제된 궁궐 단청.",
        "atmosphere": "숲 그늘, 이끼 낀 돌, 물소리, 사계절 산책길."
    },
    signature_details=[
        "square pond with a round island at its centre",
        "two-storey pavilion on the north shore",
        "cross-shaped pavilion on the south shore",
        "rockery, pines and wooded hills",
        "grey tiled roofs among dense forest"
    ],
    color_palette=["회색 기와", "연못 짙은 초록", "이끼 낀 회색 돌", "청록·주사 단청", "숲의 먹초록"],
    prompt_block_en=(
        "Buyongji Pond and Juhamnu Pavilion in the Huwon garden of Changdeokgung Palace, Seoul: a square Joseon palace pond "
        "with a small round island at its center, a two-storey grey-tiled pavilion with curved eaves on the north shore "
        "and an elegant cross-shaped pavilion on the south shore, reflected in still dark green water; "
        "natural rockery, old pines, moss-covered stones and dense wooded hills surrounding the pond, "
        "restrained teal-green and cinnabar dancheong, soft afternoon light through leaves, no people, "
        "authentic Korean Joseon secret garden, serene and natural."
    ),
    negative_keywords=[
        "Chinese garden", "Forbidden City", "yellow roof", "red Chinese pavilion", "Japanese garden",
        "torii gate", "zen rock garden", "white castle", "golden pagoda", "lantern festival"
    ],
    facts=[
        "부용지는 약 1,000㎡의 사각 연못이고 가운데에 지름 9m의 원형 인공섬이 있어 천원지방 사상을 상징한다.",
        "북쪽에 1776년 지은 주합루(1층 규장각), 남쪽에 1792년 지은 부용정(十자형 평면)이 있다.",
        "창덕궁 후원은 자연 지세를 살린 조선식 원림의 정수로 꼽히며 창덕궁과 함께 유네스코 세계유산이다."
    ],
    sources=[P["ency_huwon"], P["royal_changdeok"]]
))

spaces.append(space(
    id="deoksugung_seokjojeon",
    name_ko="덕수궁 석조전",
    name_en="Seokjojeon Hall, Deoksugung Palace (Korean Empire neoclassical stone palace)",
    romanization="Deoksugung Seokjojeon",
    category="modern_palace",
    location="서울 중구 덕수궁",
    era="1900년 착공, 1910년 완공 (대한제국기)",
    designation="덕수궁 내 근대 서양식 건축",
    context="대한제국 황궁의 서양식 석조전. 전통 한식 전각과 서양 신고전주의 건축이 한 궁 안에 공존하는 개화기 믹스 공간.",
    architecture_dna={
        "style": "신고전주의 양식의 3층 석조 건축. 정면 54.2m·측면 31m. 기본설계는 영국인 하딩(J. R. Harding).",
        "facade": "높은 기단 위 장중한 열주랑(portico), 정면과 양 측면의 돌출 현관, 삼각형 박공.",
        "motifs": "현관 삼각 박공 안에는 조선 왕실을 상징하는 오얏꽃 문양.",
        "interior": "1층 접견실·대식당, 2층 황제·황후 침실·서재·거실.",
        "mix": "주변에 석어당·함녕전·중화전 같은 한식 전각과 전통 담장·정원이 이어진다. 궁 안에 서양식 건물이 섞인 독특한 개화기 경관.",
        "setting": "정원과 분수대, 늙은 나무, 돌담."
    },
    signature_details=[
        "three-storey pale granite neoclassical palace",
        "tall portico with a row of columns and triangular pediment",
        "plum blossom relief in the pediment",
        "stone steps and formal garden in front",
        "traditional Korean palace buildings and tile walls nearby"
    ],
    color_palette=["옅은 회색 화강암", "흰 석조", "어두운 청동 지붕", "정원의 초록", "한식 기와 먹색(주변)"],
    prompt_block_en=(
        "Seokjojeon Hall in Deoksugung Palace, Seoul, Korean Empire period (1900-1910): a pale grey granite three-storey "
        "neoclassical stone palace with a tall columned portico, a triangular pediment carved with a subtle plum-blossom motif, "
        "broad stone steps and a formal garden; in the same frame, a traditional Korean Joseon palace hall with grey tiled roof "
        "and a tile-topped stone wall appears in the background, showing the meeting of Joseon and Western architecture; "
        "soft autumn afternoon light, ginkgo trees, no people, authentic Deoksugung, not a European royal palace."
    ),
    negative_keywords=[
        "Versailles", "Buckingham Palace", "French chateau", "baroque dome", "yellow palace",
        "Forbidden City", "Japanese brick government building", "modern glass tower"
    ],
    facts=[
        "석조전은 1900년대 착공해 1910년 완공된 대한제국의 서양식 석조 궁전으로 정면 54.2m·측면 31m의 3층 건물이다.",
        "신고전주의 양식으로 높은 기단 위에 열주랑과 삼각 박공을 두었고 기본설계는 영국인 하딩이 맡았다.",
        "덕수궁 안에는 한식 전각과 서양식 석조전이 공존해 개화기 건축 경관을 보여준다."
    ],
    sources=[P["ency_seokjojeon"], P["ency_deoksugung"]]
))

spaces.append(space(
    id="suwon_hwaseong_banghwasuryujeong",
    name_ko="수원화성 방화수류정",
    name_en="Banghwasuryujeong Pavilion, Suwon Hwaseong Fortress",
    romanization="Suwon Hwaseong Banghwasuryujeong",
    category="fortress",
    location="경기 수원시 팔달구 매향동, 용연 남측 용두 바위 위",
    era="1794년(정조 18) 건립, 1848년(헌종 14) 중수",
    designation="보물 제1709호",
    context="수원화성의 동북각루. 군사 지휘소이면서 용연 경관을 감상하는 정자 역할을 겸했다.",
    architecture_dna={
        "plan": "평면은 ㄱ자형을 기본으로 북측·동측이 凸형으로 돌출. 용연 방향으로 작은 쪽마루 툇간과 평난간.",
        "roof": "팔작지붕을 ㄱ자로 꺾고 툇칸마다 작은 지붕을 덧붙인 복잡한 지붕. 중심에 절병통, 용마루와 내림마루에 용두.",
        "structure": "2층 누각. 하층은 돌과 전돌로 쌓고 성 바깥쪽에 총안을 뚫었다. 상층 중앙에는 온돌방, 주위에 마루.",
        "site": "용연(반달 모양 연못) 남측 용두 바위 위, 북수문 화홍문 동측 구릉. 성곽과 연못이 함께 보인다.",
        "dancheong": "모로 단청. 대들보 위는 회를 발랐다.",
        "setting": "성곽 돌벽, 화홍문의 수문 아치, 연못 반영."
    },
    signature_details=[
        "irregular L-shaped two-storey pavilion on a rock above a pond",
        "complex tiled roof with small projecting roofs and a central ceramic finial",
        "stone and brick lower storey with arrow slits",
        "wooden veranda with low railing facing the water",
        "fortress wall and arched water gate nearby"
    ],
    color_palette=["회색 기와", "화강암 성곽 회색", "붉은 전돌", "청록·주사 단청", "연못 초록"],
    prompt_block_en=(
        "Banghwasuryujeong Pavilion on Suwon Hwaseong Fortress, Joseon dynasty (1794): an irregular L-shaped two-storey "
        "Korean pavilion rising from a rock above a half-moon pond, its complex grey-tiled roof combining hip-and-gable forms "
        "with small projecting roofs and a ceramic finial at the center; stone and red-brick lower walls with arrow slits, "
        "a wooden veranda with a low railing facing the water, restrained teal-green and cinnabar dancheong; "
        "a granite fortress wall and an arched stone water gate beside the pond, willow branches, soft late afternoon light, "
        "no people, authentic Korean Joseon fortress architecture."
    ),
    negative_keywords=[
        "Japanese castle", "tenshu", "white plaster castle", "chidori-hafu", "golden shachihoko",
        "Forbidden City", "yellow roof", "Chinese city wall gate tower", "torii"
    ],
    facts=[
        "방화수류정은 1794년(정조 18) 수원화성 축조 때 만든 동북각루로 용연 남측 용두 바위 위에 있다.",
        "평면은 ㄱ자형을 기본으로 북측·동측이 돌출한 2층 구조이며 팔작지붕을 꺾어 짜고 툇칸마다 작은 지붕을 덧붙였다.",
        "중심에 절병통을 세우고 용마루와 내림마루에 용두를 설치했으며 하층은 돌과 전돌로 쌓아 총안을 뚫었다.",
        "2011년 보물 제1709호로 지정되었다."
    ],
    sources=[P["ency_banghwa"], P["khs_banghwa"]]
))

spaces.append(space(
    id="hanok_anchae",
    name_ko="조선 한옥 안채",
    name_en="Joseon hanok anchae (women's main living quarters)",
    romanization="Hanok anchae",
    category="hanok",
    location="조선 양반·중류 가옥의 안쪽 깊숙한 곳",
    era="조선 후기",
    context="여성 중심의 생활 공간. 부엌·안방·웃방·대청·건넌방으로 구성되고 안마당을 품는다.",
    architecture_dna={
        "plan": "부엌·안방·웃방·대청·건넌방. 대청을 중심으로 안방과 건넌방이 양쪽에 놓인다.",
        "structure": "화강암 다듬은 장대석 기단과 주춧돌, 나무 기둥·보·도리, 흙벽.",
        "floor": "방은 돌 구들이 있는 온돌 바닥, 대청과 툇마루는 나무 마루, 부엌은 흙바닥.",
        "doors_windows": "나무 격자 창호에 한지(창호지)를 발라 채광한다. 분합문·띇門.",
        "roof": "회색 기와지붕, 넓은 처마가 여름 햇빛과 빗물을 막는다.",
        "details": "부엌 앞 장독대, 안마당, 대청의 연등천장, 낮은 우물반자."
    },
    signature_details=[
        "hanok courtyard house with a wooden-floored daecheong",
        "stone foundation and timber posts with plaster walls",
        "white hanji paper lattice doors",
        "ondol heated rooms under a tiled roof",
        "jangdokdae jars and a small inner yard"
    ],
    color_palette=["회색 기와", "흙벽 황토빛", "목재 갈색", "한지 창호 미색", "장독 흑갈색", "마당 흙빛"],
    prompt_block_en=(
        "A Joseon dynasty hanok anchae, the women's living quarters: a single-storey Korean house with grey tiled roof, "
        "deep overhanging eaves, timber posts on a granite stone foundation, ochre plaster walls and white hanji-paper lattice doors; "
        "a wooden daecheong floor opens to a small enclosed inner yard with earthen ground, a few onggi jars on a stone terrace, "
        "a quince tree and ceramic pots; warm morning sunlight, quiet domestic atmosphere, no people, "
        "authentic Korean hanok architecture, not a Japanese house."
    ),
    negative_keywords=[
        "Japanese house", "shoji screen with tatami", "engawa", "Chinese courtyard house", "siheyuan",
        "korean palace hall", "yellow roof", "modern furniture", "air conditioner"
    ],
    facts=[
        "안채는 부엌·안방·웃방·대청·건넌방으로 구성되며 대청은 제사와 여름 일상 공간으로 쓰였다.",
        "한옥은 장대석 기단, 나무 기둥, 흙벽, 회색 기와지붕으로 이루어진다.",
        "방은 구들을 놓은 온돌, 대청·툇마루는 나무 마루, 부엌은 흙바닥으로 바닥 재료가 나뉜다."
    ],
    sources=[P["folk_hanok"], P["history_hanok"], P["ency_anchae"]]
))

spaces.append(space(
    id="hanok_sarangchae_toenmaru",
    name_ko="조선 한옥 사랑채·툇마루",
    name_en="Joseon hanok sarangchae and toenmaru veranda",
    romanization="Hanok sarangchae / toenmaru",
    category="hanok",
    location="조선 양반 가옥의 바깥채",
    era="조선 후기",
    context="남성 주인이 거처하고 손님을 맞던 공간. 사랑방·사랑대청·누마루·툇마루로 구성된다.",
    architecture_dna={
        "plan": "큰사랑방·작은사랑방·사랑대청·누마루·툇마루. 사랑마당은 넓고 개방적이다.",
        "toenmaru": "칸의 절반 정도 폭인 퇴간에 설치한 마루. 실내와 마당을 잇는 매개 공간이며 넓은 처마 그늘이 생긴다.",
        "structure": "화강암 기단, 나무 기둥, 흙벽, 회색 기와지붕. 마루 아래로 바람이 통한다.",
        "doors_windows": "한지 바른 나무 격자 분합문, 교창. 방과 마루가 열고 닫히며 이어진다.",
        "floor": "방은 온돌, 사랑대청·누마루·툇마루는 나무 마루."
    },
    signature_details=[
        "wooden toenmaru veranda under deep eaves",
        "paper lattice doors opening onto the veranda",
        "raised nu-maru floor overlooking the yard",
        "granite foundation stones and timber columns",
        "wide open sarang courtyard with a few trees"
    ],
    color_palette=["회색 기와", "목재 갈색", "한지 미색", "흙벽 황토빛", "마당 흙빛", "소나무 초록"],
    prompt_block_en=(
        "A Joseon dynasty hanok sarangchae, the men's reception quarters: a Korean house with grey tiled roof, "
        "deep eaves and a long wooden toenmaru veranda raised on granite foundation stones, timber posts and white hanji-paper "
        "lattice doors opening onto the floor; a scholar's room with a low desk and books, a wide open earthen sarang courtyard "
        "with a pine tree and a few ceramic jars; dappled afternoon shade under the eaves, quiet scholarly atmosphere, "
        "no people, authentic Korean hanok, not a Japanese engawa house."
    ),
    negative_keywords=[
        "Japanese engawa", "shoji and tatami", "Chinese pavilion", "palace hall", "yellow roof",
        "veranda with western chairs", "modern windows"
    ],
    facts=[
        "사랑채는 남성 주인이 거처하고 손님을 맞는 공간으로 사랑방·사랑대청·누마루·툇마루로 구성된다.",
        "퇴는 칸의 절반 정도 폭의 공간이며 퇴간에 설치한 마루가 툇마루다.",
        "툇마루는 실내와 마당을 연결하는 매개 공간이며 바깥을 향한 개방성을 높인다."
    ],
    sources=[P["history_hanok"], P["folk_hanok"]]
))

spaces.append(space(
    id="hanok_madang",
    name_ko="조선 한옥 마당",
    name_en="Joseon hanok madang (courtyard)",
    romanization="Hanok madang",
    category="hanok",
    location="조선 한옥의 안마당·사랑마당·뒷마당",
    era="조선 후기~20세기 초",
    context="채광·통풍·통로·의례·작업이 모두 이루어지던 생활 공간. 20세기 이전에는 맨땅 마당이 기본이었다.",
    architecture_dna={
        "ground": "전래의 마당은 맨땅. 궁궐 마당의 박석과 달리 한옥 마당은 흙바닥이 기본이다.",
        "layout": "안채 깊숙한 안마당은 좁고 폐쇄적, 사랑채 앞 사랑마당은 넓고 개방적. 담장과 행랑채, 중문이 경계를 만든다.",
        "details": "부엌 앞 장독대, 담 아래 대석과 나무, 화계(꽃계단), 우물, 디딤돌, 빨랫줄.",
        "surroundings": "회색 기와지붕과 흙벽·한지 창호가 마당을 둘러싼다."
    },
    signature_details=[
        "earthen courtyard ground raked clean",
        "jangdokdae jars on a raised stone terrace",
        "hwagye flower steps with pots",
        "tiled wall and timber gate framing the yard",
        "a single old tree casting dappled shade"
    ],
    color_palette=["흙 마당 황토빛", "장독 흑갈색", "회색 기와", "한지 미색", "화계 풀빛", "나무 초록"],
    prompt_block_en=(
        "A Joseon dynasty hanok courtyard (madang): a quiet earthen yard swept clean, enclosed by timber-and-plaster walls "
        "with grey tiled coping and a wooden gate; a stone terrace of dark onggi jars in front of the kitchen, a few ceramic pots, "
        "low stone steps and a single old tree casting dappled shade; behind it a hanok with grey tiled roof, deep eaves, "
        "ochre walls and white hanji-paper lattice doors; soft morning light after rain, puddles reflecting the roof, "
        "no people, authentic Korean hanok, not a Japanese rock garden."
    ),
    negative_keywords=[
        "Japanese zen rock garden", "raked white gravel", "tatami", "Chinese courtyard", "red columns",
        "palace courtyard", "modern garden furniture", "lawn", "brick pavement", "cars"
    ],
    facts=[
        "전래의 마당은 맨땅으로 비어 있었고 20세기 도심 개량한옥에서 포장·정원으로 바뀌었다.",
        "안마당은 좁고 폐쇄적이며 사랑마당은 넓고 개방적인 형태다.",
        "마당에는 장독대, 화계, 대석, 나무, 우물 등이 더해졌다."
    ],
    sources=[P["folk_madang"], P["ency_jutaek"]]
))

spaces.append(space(
    id="hanok_giwa_damjang_kkotdam",
    name_ko="한옥 기와 담장·꽃담(화초담)",
    name_en="Hanok tile-topped stone wall and kkotdam (flower-patterned wall)",
    romanization="Hanok giwa damjang / kkotdam",
    category="hanok",
    location="조선 양반 가옥·궁궐 담장",
    era="조선",
    context="공간을 나누고 위계를 주던 담장. 사고석담·벽돌담·화초담(꽃담)이 대표적이며 담 위에는 기와지붕을 얹는다.",
    architecture_dna={
        "stone_wall": "사고석담: 네모 반듯한 사고석을 바른층쌓기로 쌓고 윗면에 기와지붕을 한다. 궁궐에서는 지붕 밑에 둥근 보를 보내 양동을 둔다.",
        "brick_wall": "벽돌담: 주택에서는 검은 회색 벽돌, 궁궐에서는 붉은 벽돌도 쓴다. 위에 암키와·수키와.",
        "kkotdam": "화초담(꽃담): 담벽에 길상문자(수복·강녕·부귀·다남·만수·쌍희), 사슴·학, 소나무·대나무·난초·국화, 십장생, 구갑·완자·번개무늬를 새긴다.",
        "example": "경복궁 자경전 바깥담의 번개무늬·바자무늬 화초담, 안뜰 후정의 십장생무늬 화초담.",
        "roof": "담 위 기와지붕은 회색 기와, 막새기와, 처마 곡선."
    },
    signature_details=[
        "tile-topped stone wall with neatly squared grey stones",
        "flower-patterned brick panels with auspicious motifs",
        "curved grey roof tiles along the wall top",
        "a timber gate and tiled roof peeking over the wall"
    ],
    color_palette=["화강암·사고석 회색", "검은 회색 벽돌", "회색 기와", "흙벽 황토빛", "단청 자적(문양)"],
    prompt_block_en=(
        "A Joseon dynasty Korean hanok wall: a long wall of neatly squared grey stones topped with a narrow roof of curved "
        "grey tiles, its brick panels inlaid with subtle auspicious motifs — longevity characters, clouds, cranes, pine and bamboo "
        "in muted ochre, white and dark red; a timber gate and the grey-tiled roof of a hanok rising behind the wall, "
        "a pine branch leaning over, soft afternoon light and shadows, no people, authentic Korean hanok wall, "
        "not a Chinese red palace wall nor a Japanese castle wall."
    ),
    negative_keywords=[
        "Forbidden City red wall", "yellow glazed wall top", "Chinese palace wall", "Japanese castle wall",
        "white plastered castle wall", "modern concrete wall", "graffiti", "barbed wire"
    ],
    facts=[
        "사고석담은 네모 반듯한 사고석을 바른층쌓기로 쌓고 윗면에 기와지붕을 얹은 담이다.",
        "화초담(꽃담)에는 수복·강녕·부귀·다남·만수·쌍희 같은 길상문자와 십장생, 구갑·완자·번개무늬를 새겼다.",
        "경복궁 자경전 바깥담에는 번개무늬·바자무늬 화초담, 안뜰 후정에는 십장생무늬 화초담이 있다."
    ],
    sources=[P["ency_dam"]]
))

doc = {
    "meta": {
        "name": "hanbok-prompt-kit — palace-backgrounds",
        "version": "0.1.0",
        "language": ["ko", "en"],
        "updated": "2026-12-26",
        "author": "yeonseo (연서AI스튜디오)",
        "handle": "@mokhyesoon",
        "license": "MIT",
        "description": (
            "Joseon palace and hanok background modules for AI image and video prompts. "
            "11 verified spaces: 3 Gyeongbokgung, 2 Changdeokgung, 1 Deoksugung, 1 Suwon Hwaseong, 4 hanok spaces."
        ),
        "count": len(spaces),
        "schema": {
            "id": "unique snake_case identifier",
            "name_ko": "Korean name",
            "name_en": "English name",
            "romanization": "Romanization",
            "category": "palace_hall | palace_pavilion | palace_garden | modern_palace | fortress | hanok",
            "location": "location",
            "era": "construction / period",
            "designation": "heritage designation if any",
            "context": "historical use",
            "architecture_dna": "verified architectural features",
            "signature_details": "short English visual anchors",
            "color_palette": "recommended colors",
            "prompt_block_en": "ready-to-paste English prompt block",
            "negative_keywords": "space-specific negative keywords",
            "facts": "verified fact notes (Korean)",
            "sources": "source URLs"
        }
    },
    "global_anchor": GLOBAL,
    "spaces": spaces,
}

out = ROOT / "data" / "palace-backgrounds.json"
out.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"wrote {out} with {len(spaces)} spaces")
