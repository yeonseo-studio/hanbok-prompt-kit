#!/usr/bin/env python3
"""v0.3 palace-backgrounds additions for hanbok-prompt-kit (11 spaces).

Every factual note is a short original summary of the official/public sources
listed in SOURCES.md. No museum photo, drawing or verbatim curatorial text is
copied. Imported by scripts/build_palace.py.
"""

from v03_catalog_items import U


def space(**kw):
    return kw


SPACES = []

# ================================================================ v0.3 everyday places (4)
SPACES.append(space(
    id="dongheon_government_office",
    name_ko="지방 동헌·관아 (수령의 정청)",
    name_en="Joseon local magistrate's hall (dongheon) and government office",
    romanization="Dongheon · Gwana",
    category="local_government",
    location="조선 각 군현의 읍성·관아 구역 (원주 선화당, 김제 사칠헌, 충주 청녕헌, 울산 일학헌 등)",
    era="조선 후기",
    designation="",
    context="수령이 지방 행정과 재판을 보던 정청. 동쪽에 있다고 하여 동헌이라 했고, 서쪽의 내아와 담·행랑으로 구분했다.",
    architecture_dna={
        "plan": "조선 후기 동헌은 보통 3~4층 석축 위에 정면 6~7칸·측면 4칸으로, 중앙 3칸은 마루 대청, 양쪽에 1~2칸 온돌방, 전후에는 1칸 툇마루를 두었다.",
        "structure": "장대석 기단에 다듬은 초석을 놓고 방주·두리기둥을 세워 익공 또는 주심포로 결구하며, 겹처마 팔작지붕이다.",
        "roof": "회색~먹색 무유 기와, 흰 회반죽 양성 용마루, 부드러운 앙곡 처마. 지방 동헌은 용마루·합각마루를 양성하지 않는 경우도 있다.",
        "dancheong": "가칠단청 또는 긋기단청의 담백한 색. 궁궐처럼 금모로 단청을 하지 않는다.",
        "courtyard": "넓은 화강암 마당, 아문(누문), 내삼문, 담장과 행랑. 정면 처마 아래 '○○당' 또는 '○○헌' 현판.",
        "gate": "정문인 아문은 2층 누문이고, 내아와는 담이나 행랑으로 격리되어 협문으로 오갔다.",
        "setting": "읍성 안 관아 구역. 객사·향교와 함께 지방 관아의 핵심 건물이며 뒤에 낮은 산세가 있다."
    },
    signature_details=[
        "single-storey Joseon dongheon hall on a granite stone base with grey tiled hip-and-gable roof",
        "wide wooden porch and central wooden-floored daecheong between two ondol rooms",
        "plain muted dancheong, dark timber columns and a carved wooden signboard",
        "broad granite-paved courtyard enclosed by low tile-topped walls and corridor buildings",
        "two-storey wooden gate pavilion (amun) at the front",
        "low wooded hill behind, quiet provincial town mood"
    ],
    color_palette=["회색 기와", "목재 갈색", "한지 미색", "흙벽 황토빛", "화강암 회백색", "가칠단청"],
    prompt_block_en=(
        "A Joseon dynasty local government hall (dongheon) in a provincial town: a single-storey Korean hall with grey unglazed "
        "giwa tiles, whitewashed ridge, gently curved upturned eaves, dark timber columns and plain muted teal and cinnabar "
        "dancheong on the bracket clusters; a central wooden-floored daecheong with a wide porch between two warm ondol rooms, "
        "a wooden signboard under the eaves; standing on a low granite base facing a wide granite-paved courtyard enclosed by "
        "low tile-topped walls and corridor buildings; a two-storey wooden gate pavilion with a grey tiled roof at the front; "
        "a low wooded hill behind, clear autumn morning light; 35mm lens, photorealistic, authentic Korean Joseon local "
        "architecture; no Forbidden City, no yellow glazed roof, no Chinese palace courtyard, no Japanese castle, no torii, "
        "no people, no text, no watermark."
    ),
    negative_keywords=[
        "Forbidden City", "yellow glazed roof", "Chinese palace courtyard", "endless red columns", "Japanese castle",
        "torii gate", "Chinese yamen", "red lanterns", "modern buildings", "plastic signage", "people", "tourists",
        "text", "watermark"
    ],
    facts=[
        "동헌은 조선시대 지방 관서에서 정무와 재판을 보던 중심 건물로, 내아의 동편에 있어 동헌이라 불렀다.",
        "조선 후기 동헌은 보통 3~4층 석축 위에 정면 6~7칸·측면 4칸 규모에 중앙 3칸 대청과 양쪽 온돌방·툇마루를 두었다.",
        "동헌 정면에는 '○○당' 또는 '○○헌' 현판을 달았고, 내아와는 담이나 행랑으로 격리되어 협문으로 통했다.",
        "원주 선화당, 김제 사칠헌, 충주 청녕헌, 울산 일학헌 등이 현존하는 대표적 동헌이다.",
        "향청·작청·공수청·장청·형방청·관노청·형옥 등이 동헌 주변에 배치되었다."
    ],
    sources=[U["ency_dongheon"], U["ency_gwana"], U["ency_suryeong"], U["folk_seongeup"]]
))

SPACES.append(space(
    id="joseon_market_street_jumak",
    name_ko="조선 저잣거리·주막 (오일장 장터와 술막)",
    name_en="Joseon market street and jumak tavern (five-day market)",
    romanization="Jeojatgeori · Jumak",
    category="market",
    location="조선 각 군현의 장터·큰 고개 길목·나루터",
    era="조선 후기",
    context="5일마다 열린 장시(오일장)와 길손에게 술·밥·잠자리를 제공한 주막. 장터와 길목에 주막이 늘어섰다.",
    architecture_dna={
        "houses": "초가와 기와집이 섞인 길가 집들. 주막은 초가지붕에 마당이 넓고 방 몇 개와 술청이 있는 소박한 구조다.",
        "bench": "주막 마당에는 나무 평상이 여러 개 놓여 있고, 장터에는 좌판과 천막·가마니가 펼쳐진다.",
        "sign": "간판 대신 문짝에 '酒' 자를 써 붙이거나 창호지 바른 등을 달고, 장대 위에 용수를 올리기도 했다.",
        "lantern": "밤길 안내에는 청사초롱(청사에 홍사 상·하단)이 쓰였다. 중국식 붉은 원형 홍등과 다르다.",
        "street": "흙으로 다져진 비포장 길, 수레바퀴 자국, 장작더미, 항아리, 나룻배가 있는 나루터."
    },
    signature_details=[
        "packed-earth market street with thatched and tiled roadside houses",
        "wooden pyeongsang benches in a tavern yard, earthenware jars and a steaming iron pot",
        "cloth awning stalls with grain sacks, bolts of cotton and baskets of produce",
        "blue-and-red silk cheongsachorong lanterns glowing at dusk, never red Chinese lanterns",
        "wooden pole with a dried fish hung high above a thatched roof",
        "distant travellers leading a loaded donkey, late-Joseon genre-painting mood"
    ],
    color_palette=["초가 볏짚 황금빛", "흙길 갈색", "회색 기와", "청사롱 파랑·홍색", "무명 미색", "저녁 하늘 남청색"],
    prompt_block_en=(
        "A late Joseon dynasty market street at dusk turning into a village jumak tavern: a packed-earth road lined with low "
        "thatched houses and a few grey tiled roofs, cloth-awning stalls with grain sacks, bolts of undyed cotton and baskets "
        "of vegetables, wooden pyeongsang benches in a tavern yard, earthenware jars and a steaming iron cauldron by the "
        "kitchen; a wooden pole with a dried fish hung above the thatch; a hostess in a short jade jeogori and indigo chima "
        "sets out bowls on a bench; two pale blue-and-red silk cheongsachorong lanterns glow warmly along the road under a "
        "deep blue evening sky; wood smoke, warm lantern light on the dirt road, 35mm lens, photorealistic, authentic Korean "
        "Joseon village; no Chinese red lanterns, no round red lanterns with gold tassels, no Japanese chochin, no yatai "
        "food stall, no modern signage, no neon, no plastic, no cars, no text, no watermark."
    ),
    negative_keywords=[
        "Chinese red lantern", "round red lantern with gold tassel", "Japanese chochin", "Japanese yatai", "neon sign",
        "modern street", "power lines", "cars", "plastic", "Chinese market street with red walls", "Forbidden City",
        "red lanterns everywhere", "text", "watermark"
    ],
    facts=[
        "장시(장문)는 조선시대 지방 군현의 정기 시장으로, 17세기 이후 5일마다 열리는 5일장이 일반화되었다.",
        "조선 후기 대동법 시행과 화폐 유통으로 장시가 늘어나 18세기 후반에는 전국에 1,062개가 있었다.",
        "주막은 장터·큰 고개 길목·나루터에 분포했고, 술·밥·숙박과 함께 소식이 모이는 정보 중심지였다.",
        "주막은 문짝에 '酒'자를 써붙이거나 장대 위에 용수를 달아 표시했고, 마당에 평상이 놓여 있었다.",
        "청사초롱은 청사에 홍사로 상·하단을 두른 초롱으로, 음(청)과 양(홍)의 조화를 상징했다."
    ],
    sources=[U["ency_jumak"], U["ency_eumsikjeom"], U["ency_jangmun"], U["sillokwiki_jangsi"], U["ency_cheongsachorong"]]
))

SPACES.append(space(
    id="jeju_doldam_choga",
    name_ko="제주 현무암 돌담길·초가 (올레와 정낭)",
    name_en="Jeju basalt doldam wall lane and thatched choga house",
    romanization="Jeju doldam · Choga",
    category="island_village",
    location="제주특별자치도 제주시·서귀포시 (성읍민속마을 등)",
    era="조선~근대",
    designation="국가민속문화유산 제주 성읍마을 (1984) / 제주 성읍마을 내 초가 가옥 5건",
    context="제주의 검은 현무암 돌담과 띠로 이은 초가. 바람 많은 섬 환경에 맞춘 낮은 집과 구멍 난 돌담이 특징이다.",
    architecture_dna={
        "wall": "검은 다공질 현무암을 막쌓기로 쌓아 돌 사이에 구멍이 생기게 한 돌담. 바람을 찢어 저항을 줄이는 파풍효과가 있다.",
        "roof": "한라산 기슭의 새(띠)를 지붕에 얹고 그 위를 새줄(밧줄)로 그물처럼 얽어맨 초가지붕. 2년마다 새로 잇는다.",
        "house": "집을 주위 지형보다 낮게 지어 바람을 피하고, 나무·흙 주벽체에 현무암 덧벽을 댄 2중 벽체로 된 1자형 초가.",
        "plan": "안거리(부모 세대)와 밖거리(자녀 세대)로 세대별 분리, 모커리·눌굽을 배치하고 올레→안마당→안뒤로 이어진다.",
        "gate": "대문 대신 '정낭'이라 불리는 나무 장대 서너 개를 정주석 돌기둥 구멍에 꽂아 방문과 부재를 알렸다.",
        "details": "처마의 풍차(風遮), 지붕 위 망태 모양 새줄, 굴묵·정지·고팡, 낮은 장독대, 채소밭."
    },
    signature_details=[
        "endless low winding wall of porous black volcanic basalt stones with gaps",
        "thatched choga house lower than the surrounding fields, roof netted with straw ropes",
        "wooden jeongnang poles slotted into stone gateposts instead of a gate",
        "narrow olle lane between two doldam walls leading to an earthen yard",
        "wind-bent silver grass, low blue-green barley fields and sea wind",
        "no colorful paint, no Okinawan red-tile house, no Japanese garden"
    ],
    color_palette=["검은 현무암 흑회색", "초가 황금빛", "흙벽 갈색", "보리밭 연두", "바다 남청색", "하늘 은회색"],
    prompt_block_en=(
        "A Jeju island village lane in Korea: a narrow earthen olle path winding between low walls of porous black volcanic "
        "basalt stones stacked with small gaps, leading to a thatched choga house built lower than the surrounding fields, "
        "its golden tassel-grass roof netted with straw ropes and its walls of basalt over timber and earth; wooden jeongnang "
        "gate poles slotted into stone posts instead of a gate; low stone jar terrace and a small vegetable patch in the yard; "
        "wind-bent silver grass and barley fields beyond, a strip of sea on the horizon; brisk coastal wind, silver overcast "
        "light with a break of sun, 35mm lens, photorealistic, authentic Korean Jeju architecture; no Okinawan red-tile house, "
        "no Ryukyu gusuku wall, no Japanese thatched minka, no Chinese village, no red lanterns, no modern buildings, no people, "
        "no text, no watermark."
    ),
    negative_keywords=[
        "Okinawa red tile house", "Ryukyu gusuku", "Japanese thatched minka", "Japanese garden", "Chinese village",
        "grey brick wall", "concrete block wall", "red lanterns", "modern buildings", "cars", "people", "tourists",
        "text", "watermark"
    ],
    facts=[
        "제주 초가는 한라산 기슭에서 나는 새(띠)를 지붕에 얹고 새줄로 그물처럼 얽어매 거센 바람에 대항했다.",
        "제주 초가는 안거리(부모 세대)와 밖거리(자녀 세대)로 세대별 공간을 나누고, 올레→안마당→안뒤로 이어지는 외부 공간을 이룬다.",
        "벽체는 나무·흙 주벽체와 다공질 현무암 덧벽으로 된 2중 구조이며, 모서리를 둥글게 쌓아 바람의 영향을 줄였다.",
        "제주 돌담은 현무암 막쌓기로 돌 사이 구멍이 있어 바람의 저항을 줄이는 파풍효과가 있고, 밭담은 '흑룡만리'라 불렸다.",
        "제주 전통 가옥에는 대문 대신 나무 장대를 꽂는 정낭이 있었다."
    ],
    sources=[
        U["ency_jeju_choga"], U["folk_doldam"], U["folk_jeju_fieldwall"], U["folk_seongeup"],
        U["grandculture_choga"], U["grandculture_doldam"], U["heritage_seongeup"]
    ]
))

SPACES.append(space(
    id="seowon_hyanggyo",
    name_ko="조선 서원·향교 (강당과 명륜당)",
    name_en="Joseon seowon and hyanggyo Confucian academy",
    romanization="Seowon · Hyanggyo",
    category="academy",
    location="전국 향교·서원 (영주 소수서원, 안동 도산서원·병산서원, 경주 옥산서원 등)",
    era="조선 (서원 1543년 백운동서원 창건~, 향교 고려~조선)",
    designation="유네스코 세계유산 '한국의 서원'(2019, 9개 서원)",
    context="유학을 가르치고 선현을 제향한 교육 공간. 향교는 국가가 세운 관학, 서원은 사림이 세운 사설 교육 기관이다.",
    architecture_dna={
        "plan": "강학 공간(강당·동재·서재)과 제향 공간(사당·대성전)으로 나뉘고, 향교는 전묘후학 또는 전학후묘로 배치한다.",
        "hall": "강당은 중앙 대청마루와 좌우 온돌방으로 구성되며, 명륜당처럼 누마루나 높은 기단 위에 세워지기도 한다.",
        "style": "서원 건물은 검소한 익공·도리집 양식이고 단청은 사당에만 긋기·얼모로로 옅게 한다.",
        "doors_windows": "한지 바른 나무 격자문·분합문, 툇마루, 마루 아래 통풍 구조.",
        "courtyard": "소나무·은행나무·산수유가 서 있는 조용한 흙마당, 낮은 담장과 삼문.",
        "setting": "산과 물을 가까이 두고 경관과 조화를 이루는 터에 앉힌다."
    },
    signature_details=[
        "elevated wooden lecture pavilion with a wide daecheong floor and tile roof",
        "white hanji-paper lattice doors and timber columns on a low granite base",
        "quiet earthen courtyard with old pine and ginkgo trees",
        "low tile-topped wall and a simple three-bay gate",
        "muted dancheong, restrained scholarly atmosphere, soft mountain behind",
        "no Chinese temple, no Japanese shrine, no pagoda"
    ],
    color_palette=["회색 기와", "목재 갈색", "한지 미색", "흙마당 황토빛", "소나무 초록", "옅은 단청"],
    prompt_block_en=(
        "A Joseon dynasty Korean Confucian academy (seowon): an elevated wooden lecture pavilion on a low granite base with "
        "grey unglazed giwa tiles, gentle upturned eaves, dark timber columns, a wide wooden daecheong floor and white "
        "hanji-paper lattice doors; a quiet earthen courtyard with old pine and ginkgo trees, a low tile-topped wall and a "
        "simple wooden gate; a modest shrine building behind a low stone wall, muted dancheong and restrained wooden "
        "brackets; a soft wooded mountain behind; clear early morning light and thin mist, 35mm lens, photorealistic, "
        "authentic Korean Joseon academy architecture; no Chinese Confucian temple, no Forbidden City, no yellow glazed roof, "
        "no Japanese shrine or torii, no pagoda, no red lanterns, no people, no tourists, no text, no watermark."
    ),
    negative_keywords=[
        "Chinese Confucian temple", "Forbidden City", "yellow glazed roof", "Japanese shrine", "torii gate",
        "pagoda", "Buddhist temple", "red lanterns", "modern school building", "people", "tourists", "text", "watermark"
    ],
    facts=[
        "서원은 조선 중기 이후 학문 연구와 선현 제향을 위해 사림이 세운 사설 교육기관이다.",
        "1543년(중종 38) 풍기군수 주세붕이 순흥에 백운동서원을 세운 것이 조선 서원의 효시다.",
        "서원은 사당·강당·동재·서재·서고 등으로 구성되고, 강당은 행사와 강론을 여는 중심 건물이다.",
        "향교는 고려·조선시대 지방 유학교육기관으로, 대성전과 명륜당·동재·서재를 전묘후학 또는 전학후묘로 배치했다.",
        "서원 건축은 익공·도리집 등 간소한 양식으로 짓고 단청도 사당에만 옅게 했다.",
        "2019년 소수·남계·옥산·도산·필암·도동·병산·무성·돈암서원 9곳이 '한국의 서원'으로 유네스코 세계유산에 등재되었다."
    ],
    sources=[
        U["ency_seowon"], U["ency_hyanggyo"], U["ency_gangdang"], U["ency_myeongnyundang"],
        U["ency_daeseongjeon"], U["khs_seowon"], U["unesco_seowon"]
    ]
))

# ================================================================ v0.3 five palaces + Jongmyo (7)
SPACES.append(space(
    id="gyeongbokgung_gwanghwamun",
    name_ko="경복궁 광화문 (삼홍예 궁문과 해태)",
    name_en="Gwanghwamun Gate, Gyeongbokgung Palace",
    romanization="Gyeongbokgung Gwanghwamun",
    category="palace_gate",
    location="서울 종로구 세종로 경복궁 남쪽 정문",
    era="1398년(태조 7) 창건, 1865년(고종 2) 중건, 2010년 원위치 복원",
    designation="",
    context="조선 법궁 경복궁의 정문. 석축 기단에 3개의 홍예문을 두고 그 위에 2층 문루를 올린 조선 궁궐 정문 형식이다.",
    architecture_dna={
        "base": "석축 기단에 3개의 홍예문. 가운데 문은 높이 17척 5촌·너비 18척, 양옆 문은 높이 16척·너비 14척 5촌으로 왕과 신하의 출입을 구분했다.",
        "gatehouse": "문루는 정면 3칸·측면 2칸의 중층집으로 우진각지붕을 얹었고, 다포식(안 3출목·밖 2출목)이며 겹처마이다.",
        "roof": "회색~먹색 무유 기와, 언덕 위에 환한 회반죽 양성 마루, 처마 끝 취두·용두·잡상.",
        "statues": "문 앞 좌우에 해태상 한 쌍이 서서 화재와 재앙을 물리치고 공평무사함을 상징한다.",
        "surround": "정면에 육조거리(세종로)가 뻗고 뒤로 북악산이 솟는다. 궁성 담장과 십자각이 양옆을 지킨다."
    },
    signature_details=[
        "three granite arched gateways passing through a massive stone base",
        "two-storey timber gate pavilion with grey tiled hip roof and upturned eave corners",
        "pair of haetae stone guardian statues in front of the gate",
        "sweeping granite plaza and wooded Bugaksan mountain rising behind",
        "restrained teal-green and cinnabar dancheong, dark red-brown columns",
        "low-angle frontal shot, pale winter morning light, no crowds"
    ],
    color_palette=["회색 기와", "화강암 회백색", "석간주 기둥", "청록·주사 단청", "북악산 겨울 소나무"],
    prompt_block_en=(
        "Gwanghwamun Gate of Gyeongbokgung Palace, Seoul, Joseon dynasty: a massive granite stone base pierced by three "
        "round arched gateways, the centre arch taller than the two side arches, topped by a two-storey Korean timber gate "
        "pavilion with a grey-charcoal unglazed tiled hip roof, whitewashed ridge, gently upturned eaves and dense teal-green "
        "and cinnabar dancheong brackets, dark red-brown round columns; a pair of haetae stone guardian statues sitting in "
        "front of the gate; a wide granite plaza sweeping before it and the pine-covered mass of Bugaksan mountain rising "
        "behind; crisp pale winter morning light, low-angle frontal composition, 35mm lens, photorealistic, authentic Korean "
        "Joseon palace gate; no Tiananmen, no red imperial walls, no yellow glazed roof, no Chinese gate tower, no Japanese "
        "castle gate, no modern buildings, no crowds, no text, no watermark."
    ),
    negative_keywords=[
        "Tiananmen", "red imperial wall", "yellow glazed roof", "Chinese gate tower", "Japanese castle gate",
        "red lanterns", "modern skyscrapers", "power lines", "cars", "crowds", "tourists", "text", "watermark"
    ],
    facts=[
        "광화문은 1398년(태조 7) 경복궁 궁성을 쌓은 뒤 남문으로 세워졌고, 임진왜란 때 불탄 것을 1865년(고종 2)에 다시 지었다.",
        "석축기단에 3개의 홍예문을 두어 가운데 문과 양옆 문의 높이·너비를 달리하며 왕과 신하의 출입을 구분했다.",
        "문루는 정면 3칸·측면 2칸의 다포식 중층집으로 우진각지붕을 얹었고, 위에는 취두·용두·잡상이 놓여 있다.",
        "광화문 앞에는 해태상 한 쌍이 있어 화재와 재앙을 물리치고 공평무사를 비는 뜻을 담았다.",
        "광화문은 일제강점기 이전과 6·25 전쟁을 거쳐 2010년 원래 위치에 목조로 복원되었다."
    ],
    sources=[U["ency_gwanghwamun"], U["ency_haetae"], U["sillokwiki_gwanghwamun"]]
))

SPACES.append(space(
    id="gyeongbokgung_amisan_chimney",
    name_ko="경복궁 아미산 굴뚝 (교태전 후원 육각 굴뚝)",
    name_en="Amisan Garden Chimneys, Gyeongbokgung Palace",
    romanization="Gyeongbokgung Amisan gulduk",
    category="palace_garden",
    location="서울 종로구 경복궁 교태전 뒤뜰 아미산",
    era="1866년(고종 3) 경복궁 중건기",
    designation="보물 제811호 (1985)",
    context="교태전 뒤뜰에 연못 흙을 쌓아 만든 인공 화계 아미산. 화초·괴석과 함께 놓인 육각 벽돌 굴뚝 4기가 남아 있다.",
    architecture_dna={
        "terrace": "경회루 연못을 판 흙으로 작은 산을 쌓아 아미산이라 했고, 2단 장대석 석축을 4개 층으로 쌓은 화계다.",
        "garden": "괴석을 얹은 석분·석지와 화초를 배치한 교태전 후원 정원으로, 궁궐 살림 뒤뜰의 장식성을 보여 준다.",
        "chimneys": "화강석 지대석 위에 벽돌을 30~31단 쌓은 육각형 굴뚝 4기. 각 면에 4종류씩 무늬를 구성했다.",
        "reliefs": "아래는 벽사상 부조, 회벽에는 십장생·사군자·만자문, 중단은 봉황·귀면 부조 벽돌, 윗부분은 당초문 회벽이다.",
        "top": "소로·창방·첨차 모양 벽돌을 쌓고 기와지붕을 이었으며, 꼭대기에 점토 연가를 두었다."
    },
    signature_details=[
        "four ornate hexagonal brick chimneys standing on a terraced flower garden",
        "carved relief panels: ten longevity symbols, bamboo and plum, phoenixes and monster masks",
        "curved grey tile caps like miniature roof eaves on each chimney",
        "flower terrace of stacked granite blocks with ornamental rocks and autumn flowers",
        "restrained court garden behind a queen's hall, warm late autumn light",
        "intimate human-scale composition, not a monumental palace hall"
    ],
    color_palette=["회색 벽돌", "회백색 회벽", "회색 기와", "화강암 회백색", "가을 단풍 붉은색", "황국 노랑"],
    prompt_block_en=(
        "The Amisan garden behind Gyotaejeon Hall of Gyeongbokgung Palace, Seoul, Joseon dynasty: four ornate hexagonal brick "
        "chimneys standing on a terraced flower garden built of stacked granite blocks, each chimney about three metres tall "
        "with relief panels of ten longevity symbols, bamboo and plum, phoenixes and monster masks, framed by pale plaster "
        "panels, and capped with a tiny curved grey tile roof; ornamental rocks and autumn flowers on the terrace, a low "
        "palace wall and a corner of a grey-tiled hall behind; warm late autumn afternoon light, 35mm lens, photorealistic, "
        "authentic Korean Joseon court garden; no Chinese porcelain tower, no pagoda, no Buddhist stone lantern, no Japanese "
        "castle, no European brick chimney, no factory smoke stack, no tourists, no text, no watermark."
    ),
    negative_keywords=[
        "Chinese porcelain tower", "pagoda", "Buddhist stone lantern", "Japanese castle", "European brick chimney",
        "factory smoke stack", "modern brick wall", "red lanterns", "tourists", "people", "text", "watermark"
    ],
    facts=[
        "아미산은 교태전 뒤뜰에 경회루 연못을 판 흙을 쌓아 만든 인공 화계로, 교태전의 후원이다.",
        "아미산 남쪽에는 화강석 지대석 위에 벽돌을 30~31단 쌓은 육각형 굴뚝 4기가 남아 있다.",
        "굴뚝 각 면에는 벽사상·십장생·사군자·만자문·봉황·귀면·당초문 무늬를 배치하고 기와지붕과 연가를 얹었다.",
        "아미산 굴뚝은 1866년 경복궁 중건기 유물로 1985년 보물 제811호로 지정되었다.",
        "1917년 교태전이 헐려 창덕궁 대조전을 짓는 재목으로 쓰였을 때 이 굴뚝만 남았다."
    ],
    sources=[U["ency_amisan"], U["heritage_amisan"], U["ency_jongmyo"]]
))

SPACES.append(space(
    id="changgyeonggung_myeongjeongjeon",
    name_ko="창경궁 명정전 (가장 오래된 정전)",
    name_en="Myeongjeongjeon Hall, Changgyeonggung Palace",
    romanization="Changgyeonggung Myeongjeongjeon",
    category="palace_hall",
    location="서울 종로구 창경궁로 창경궁",
    era="1484년(성종 15) 창건, 1616년(광해군 8) 재건",
    designation="국보 제226호 (1985)",
    context="창경궁의 정전. 왕대비가 거처할 이궁으로 지어져 동향이며, 현존 조선 정전 중 가장 오래된 단층 건물이다.",
    architecture_dna={
        "plan": "정면 5칸(18.03m)·측면 3칸(9.64m)에 뒤로 퇴간 1칸을 내달았고, 2층 월대(2.5m) 위에 세웠다.",
        "roof": "다포계 합각지붕. 회색 무유 기와, 흰 양성 마루, 추녀마루 잡상·선인, 용마루 취두.",
        "structure": "안 7포·밖 5포 다포집. 세 번째 기둥을 생략해 보좌 주위를 넓게 했고 꽃살창호가 화려하다.",
        "interior": "보좌에 4단 나무계단과 연꽃 난간, 어탑 뒤 일월오봉병, 보개에는 봉황과 구름 조각, 천장 한복판에 봉황·구름 조각.",
        "orientation": "좌향이 동쪽인 정전. 왕이 정사하던 정궁이 아니라 왕대비 거처용 이궁이었기 때문이다.",
        "courtyard": "행각·월랑으로 둘러싸인 조정, 판석 마당, 중앙 어도, 좌우 24개 품계석."
    },
    signature_details=[
        "single-storey Jeongjeon hall with grey charred-tile gable-and-hip roof on a two-tier stone terrace",
        "5-bay front with elaborate flower-lattice doors and dense dancheong brackets",
        "stone staircases at front and sides, rectangular flagstone court and rank stones",
        "smaller and more intimate than Geunjeongjeon or Injeongjeon",
        "east-facing orientation, soft morning light on the facade",
        "phoenix motif on the throne canopy and ceiling"
    ],
    color_palette=["회색 기와", "목재 갈색", "청록·주사 단청", "화강암 회백색", "판석 회색", "꽃살문 붉은빛"],
    prompt_block_en=(
        "Myeongjeongjeon Hall of Changgyeonggung Palace, Seoul, Joseon dynasty: a single-storey Korean royal hall on a "
        "two-tier granite stone terrace, five bays wide with a grey unglazed gable-and-hip roof, whitewashed ridge and softly "
        "upturned eaves, dense teal-green and cinnabar dancheong brackets, dark red-brown timber columns and elaborate "
        "flower-lattice doors; a rectangular flagstone courtyard with a central royal path and 24 rank stones, low corridor "
        "buildings enclosing the court; the hall faces east, so soft early morning sun lights the facade; 35mm lens, "
        "photorealistic, authentic Korean Joseon palace; no Chinese palace, no yellow glazed roof, no Forbidden City, no "
        "Japanese castle, no pagoda, no people, no tourists, no text, no watermark."
    ),
    negative_keywords=[
        "Forbidden City", "yellow glazed roof", "Chinese palace", "double-storey Chinese hall", "Japanese castle",
        "pagoda", "red lanterns", "double-eave hall", "people", "tourists", "modern buildings", "text", "watermark"
    ],
    facts=[
        "명정전은 1484년(성종 15) 창경궁 창건 때 세웠고 임진왜란 때 불탄 것을 1616년(광해군 8)에 다시 지었다.",
        "정면 5칸·측면 3칸의 다포계 합각지붕 단층 건물로, 근정전·인정전 같은 중층 정전과 달리 소규모 단층이다.",
        "창경궁이 왕대비 거처용 이궁으로 지어졌기 때문에 명정전은 동향이며, 조선 정전 중 가장 오래된 건물이다.",
        "2층 월대 위에 세웠고 마당에는 어도와 24개의 품계석이 있으며, 꽃살창호·보개 봉황 조각이 화려하다.",
        "1985년 국보 제226호로 지정되었다."
    ],
    sources=[U["ency_myeongjeongjeon"], U["ency_changgyeonggung"]]
))

SPACES.append(space(
    id="changgyeonggung_chundangji",
    name_ko="창경궁 춘당지 (연못과 버드나무 수변)",
    name_en="Chundangji Pond, Changgyeonggung Palace",
    romanization="Changgyeonggung Chundangji",
    category="palace_garden",
    location="서울 종로구 창경궁 후원",
    era="1909년(융희 3) 조성",
    designation="",
    context="춘당대 앞 권농장 자리에 냇물을 모아 판 연못. 조선의 활터·잔치터 춘당대가 있던 자리와 이어진다.",
    architecture_dna={
        "pond": "1909년(융희 3) 춘당대 앞 권농장 자리에 창덕궁 뒤 언덕의 작은 냇물을 모아 연못을 파고 춘당지라 이름했다.",
        "history": "춘당대는 1503년(연산군 9) 기록에 처음 보며, 왕이 활쏘기를 관람하고 기우제를 지내고 잔치를 베풀던 곳이다.",
        "banks": "소나무·느티나무·단풍나무·버드나무·참나무 수림이 둘러선 수변. 버드나무 가지가 물에 드리운다.",
        "buildings": "주변에 영화당·통명전·의춘문 등 한식 전각이 남아 있어 연못 너머로 회색 기와 처마가 보인다.",
        "mood": "일제강점기에 수정과 일본식 궁원이 들어섰다가 궁 복원과 함께 연못으로 정비되었다."
    },
    signature_details=[
        "calm rectangular pond reflecting willow branches and grey tiled roofs",
        "weeping willows, zelkova and maple trees along a stone-edged bank",
        "a modest Korean hall with grey giwa roof and hanji lattice doors beyond the water",
        "wooden footbridge or low stone bank, quiet garden path",
        "misty morning or late afternoon golden light, gentle ripples",
        "serene royal garden, no Japanese garden lantern or red bridge"
    ],
    color_palette=["연못 물빛 청록", "버드나무 연두", "회색 기와", "단풍 붉은색", "한지 미색", "흙길 갈색"],
    prompt_block_en=(
        "Chundangji Pond in the rear garden of Changgyeonggung Palace, Seoul: a calm pond reflecting weeping willows, "
        "zelkova and maple trees along a stone-edged bank, a hint of a crescent moon bridge; beyond the water a modest Korean "
        "palace hall with grey unglazed giwa roof, gently upturned eaves and white hanji-paper lattice doors; a quiet garden "
        "path with low walls, thin morning mist over the water, soft golden light filtering through willow leaves; 35mm lens, "
        "photorealistic, authentic Korean Joseon palace garden; no Japanese zen garden, no red arched bridge, no torii, no "
        "stone lantern, no Chinese pavilion with yellow roof, no pagoda, no people, no tourists, no text, no watermark."
    ),
    negative_keywords=[
        "Japanese zen garden", "red arched bridge", "torii gate", "Japanese stone lantern", "Chinese pavilion with yellow roof",
        "pagoda", "Forbidden City", "red lanterns", "people", "tourists", "modern buildings", "text", "watermark"
    ],
    facts=[
        "춘당지는 1909년(융희 3) 춘당대 앞 권농장 자리에 창덕궁 뒤 언덕의 냇물을 모아 판 연못이다.",
        "춘당대는 1503년(연산군 9) 기록에 처음 보며, 왕이 활쏘기를 관람하고 기우제를 지내고 잔치를 벌이던 곳이다.",
        "1909년 연못을 파면서 연못가에 수정을 짓고 궁원을 일본식으로 바꾸었으나, 창경궁 복원과 함께 연못으로 정비되었다.",
        "주변 수림은 소나무·느티나무·단풍나무·버드나무·참나무 등이 울창하며, 영화당·통명전 등 전각이 이어진다."
    ],
    sources=[U["sillokwiki_chundangji"], U["ency_changgyeonggung"]]
))

SPACES.append(space(
    id="deoksugung_junghwajeon",
    name_ko="덕수궁 중화전 (대한제국 황제국 정전)",
    name_en="Junghwajeon Hall, Deoksugung Palace (Korean Empire throne hall)",
    romanization="Deoksugung Junghwajeon",
    category="palace_hall",
    location="서울 중구 세종대로 덕수궁",
    era="1902년 법전 신축, 1904년 화재 후 1906년 중건",
    designation="보물 제819호 (1985, 중화전 및 중화문)",
    context="대한제국 황제가 하례를 받고 국가 행사를 거행한 정전. 겉은 조선 궁궐 형식이지만 안에는 황제 상징 용 조각이 들어간다.",
    architecture_dna={
        "plan": "정면 5칸(61.4척)·측면 4칸(58척) 단층 겹처마 팔작지붕. 넓은 이중 월대 위 높은 초석에 원기둥을 세웠다.",
        "roof": "회색 무유 기와, 양성 마루, 취두·용두·잡상·토수. 황색 유약 기와가 아니라 조선 궁궐과 같은 회색 기와다.",
        "imperial": "천장에는 황제를 상징하는 용 두 마리를 조각으로 장식했고, 답도에는 쌍용문을 새겼으며 월대 석계 모서리에 석수를 놓았다.",
        "detail": "고주와 창방에는 낙양각을 달고, 분합문·광창·꽃살창호를 달았으며, 모루단청과 운기당초문 쇠서의 다포(내4출목·외3출목).",
        "history": "1902년 중층 법전으로 지었으나 1904년 대화재로 소실되어 1906년 단층으로 중건했고, 중화문도 중층에서 단층으로 줄었다.",
        "setting": "남향 정전 앞에 중화문, 뒤에 석어당·즉조당과 서양식 석조전·정관헌이 섞인 덕수궁 경내."
    },
    signature_details=[
        "single-storey grey-tiled throne hall on a wide two-tier granite terrace",
        "double-dragon relief carved on the central stone stair ramp",
        "two carved dragons on the ceiling and rich flower-lattice doors",
        "layered dark red-brown columns, restrained muted dancheong, smoke-grey roof",
        "stone guardian animals at the terrace stair corners, imperial Korean Empire details",
        "not Chinese, no yellow glazed tiles, no golden throne"
    ],
    color_palette=["회색 기와", "석간주 기둥", "모루단청 청록·주사", "화강암 회백색", "금빛 용 조각", "꽃살문 붉은빛"],
    prompt_block_en=(
        "Junghwajeon Hall of Deoksugung Palace, Seoul, Korean Empire period (1906): a single-storey Korean throne hall on a "
        "wide two-tier granite terrace, five bays wide with a grey unglazed hip-and-gable roof, whitewashed ridge, upturned "
        "eaves with ridge figurines, layered dark red-brown columns, muted dancheong and elaborate flower-lattice doors; "
        "a double-dragon relief carved on the central stone stair ramp and small stone guardian animals at the stair corners; "
        "inside the open doors, two carved dragons on the wooden ceiling and a dragon-painted throne screen; the hall stands "
        "at the centre of a quiet Korean palace courtyard with a granite-paved path and low corridor buildings; soft late "
        "afternoon light, 35mm lens, photorealistic, authentic Korean royal architecture of the Korean Empire; the roof keeps "
        "grey unglazed tiles, not yellow glaze; no Forbidden City, no yellow glazed roof, no Chinese throne hall, no golden "
        "throne, no red lanterns, no people, no tourists, no text, no watermark."
    ),
    negative_keywords=[
        "yellow glazed roof", "Forbidden City", "Chinese throne hall", "golden dragon throne", "red imperial wall",
        "red lanterns", "Qing court", "Ming emperor throne", "Japanese shogun hall", "western palace", "people",
        "tourists", "text", "watermark"
    ],
    facts=[
        "중화전은 대한제국 황제가 하례를 받고 국가 행사를 거행하던 덕수궁의 정전이며 1985년 보물 제819호로 지정되었다.",
        "1902년(광무 6) 중층 법전으로 지었으나 1904년 경운궁 대화재로 소실되어 1906년 단층으로 중건되었다.",
        "정면 5칸·측면 4칸 겹처마 팔작지붕이며, 이중 월대 위에 서고 답도에 쌍용문을 새겼다.",
        "천장에는 황제를 상징하는 용 두 마리를 조각 장식했고, 고주·창방에 낙양각을 달았으며 모루단청을 했다.",
        "지붕은 조선 궁궐과 같은 회색 무유 기와와 취두·용두·잡상을 갖추었으며 황색 유약 기와가 아니다."
    ],
    sources=[U["ency_junghwajeon"], U["ency_jongmyo"], U["heritage_junghwajeon"]]
))

SPACES.append(space(
    id="gyeonghuigung_sungjeongjeon",
    name_ko="경희궁 숭정전 (서궐 정전)",
    name_en="Sungjeongjeon Hall, Gyeonghuigung Palace",
    romanization="Gyeonghuigung Sungjeongjeon",
    category="palace_hall",
    location="서울 종로구 새문안로 경희궁터 (현재 동국대학교 정각원으로 이전된 건물)",
    era="1617~1620년 경희궁 창건, 1831년 중건, 1926년 현 위치 이전",
    designation="서울특별시 유형문화유산 (1974)",
    context="광해군이 세운 이궁 경희궁(경덕궁)의 정전. 조하를 받고 정령을 반포하던 서궐의 중심 건물이다.",
    architecture_dna={
        "plan": "정면 5칸·측면 4칸의 단층 팔작기와지붕. 2중 기단 위에 원기둥을 세웠고 남향이다.",
        "base": "위아래 2단 월대 가운데 상월대가 파손되었고, 앞뜰에는 돌을 깔고 품계석을 세웠으며 사방에 행각을 둘렀다.",
        "style": "다포계 주심포식 건물로 밖은 이출목, 안은 보머리이며 기둥 사이에 공포 대신 화반을 놓았다.",
        "ceiling": "소란반자 천장 한복판에 조정천장을 만들었다.",
        "roof": "회색 기와 팔작지붕에 용마루 취두, 합각마루 용두, 추녀마루 잡상을 갖추었다.",
        "mood": "담백하고 절제된 기단과 월대, 조용한 서궐의 정전. 궁터는 1988년 이후 복원되었다."
    },
    signature_details=[
        "modest single-storey Joseon hall with grey tiled hip-and-gable roof",
        "two-tier granite platform and broad stone-paved courtyard with rank stones",
        "multi-bracket eaves with simple painted dancheong and dark timber columns",
        "low corridor buildings enclosing the yard, quiet western-palace atmosphere",
        "clean uncluttered facade, soft morning light, pale winter sky",
        "no yellow roof, no Chinese palace ornaments"
    ],
    color_palette=["회색 기와", "화강암 회백색", "목재 갈색", "옅은 단청 청록·주사", "박석 회갈색"],
    prompt_block_en=(
        "Sungjeongjeon Hall of Gyeonghuigung Palace, Seoul, Joseon dynasty: a modest single-storey Korean royal hall with a "
        "grey unglazed hip-and-gable roof, whitewashed ridge and upturned eaves, dark timber columns and multi-bracket eaves "
        "with simple restrained dancheong; it stands on a two-tier granite platform with wide stone steps and a stone-paved "
        "courtyard lined with rank stones, low corridor buildings enclosing the yard; a quiet, slightly austere western "
        "palace atmosphere; clear morning light, thin winter mist, 35mm lens, photorealistic, authentic Korean Joseon palace "
        "architecture; no Forbidden City, no yellow glazed roof, no Chinese palace, no Japanese castle, no pagoda, no people, "
        "no tourists, no modern buildings, no text, no watermark."
    ),
    negative_keywords=[
        "Forbidden City", "yellow glazed roof", "Chinese palace", "double-storey Chinese hall", "Japanese castle",
        "pagoda", "red lanterns", "modern university building", "people", "tourists", "text", "watermark"
    ],
    facts=[
        "경희궁은 1616년(광해군 8) 원종의 집터에 세운 이궁으로 처음에는 경덕궁이라 했고, 1760년(영조 36) 경희궁으로 고쳤다.",
        "숭정전은 정면 5칸·측면 4칸 단층 팔작지붕 건물로, 2중 기단 위에 원기둥을 세우고 남향으로 놓였다.",
        "숭정전은 다포계 주심포식 건물로 취두·용두·잡상을 갖추었으며, 1617~1620년 경희궁 창건 때 지어졌다.",
        "1829년(순조 29) 화재로 대부분 소실되었다가 1831년에 중건되었고, 1926년 동국대학교 정각원으로 옮겨졌다.",
        "원래의 궁터에는 기단부와 전계석이 남아 있으며 1988년 이후 숭정전 모방 신건물이 복원되었다."
    ],
    sources=[U["ency_sungjeongjeon"], U["ency_gyeonghuigung"]]
))

SPACES.append(space(
    id="jongmyo_jeongjeon",
    name_ko="종묘 정전 (19칸 수평 전각과 넓은 월대)",
    name_en="Jeongjeon Hall of Jongmyo Shrine",
    romanization="Jongmyo Jeongjeon",
    category="royal_shrine",
    location="서울 종로구 종로 종묘",
    era="1395년(태조 4) 창건, 1608년(광해군 원년) 재건, 이후 증축",
    designation="국보 제227호 (1985) / 종묘 사적 제125호 / 유네스코 세계유산(1995)",
    context="조선 역대 왕과 왕비의 신주를 봉안한 국가 제례 시설. 단순 질박한 신실 19칸이 옆으로 길게 이어져 압도적 장엄함을 이룬다.",
    architecture_dna={
        "hall": "정면 19칸·측면 3칸. 각 신실은 한 칸으로 감실·제사 공간·퇴칸이 전개되며, 좌우에 2칸 제기고가 연속된다.",
        "roof": "홑처마 맞배지붕, 7량 구조, 1출목 2익공. 회색 무유 기와, 흰 양성 마루에 취두와 잡상.",
        "structure": "장대석 바른층쌓기 기단 위에 낮은 돌 초석과 원기둥을 세우고, 앞뒤칸과 안쪽에 우물천장을 설치했다.",
        "terrace": "상하 2중 월대에 전면 박석을 치밀하게 깔고, 어도는 전돌, 곳곳에 차일고리가 박혀 있다.",
        "wings": "상월대 좌우 끝에 5칸씩 동월랑·서월랑을 직각으로 배치해 ㄷ자 형식을 이룬다.",
        "dancheong": "가칠단청의 검소함. 화려한 금모로 단청 없이 나무결과 흰 마루가 도드라진다.",
        "setting": "장방형 담장 안, 넓은 앞마당과 긴 축선, 뒤로 우거진 숲, 엄숙하고 적막한 분위기."
    },
    signature_details=[
        "very long horizontal 19-bay shrine hall with grey tiled gable roof and whitewashed ridge",
        "single-eave roof, low eaves, plain timber columns and minimal restrained paint",
        "vast two-tier stone woldae terrace paved with rough bakseok stones",
        "straight stone royal path leading to the central steps",
        "low side wings turning at right angles at both terrace ends",
        "empty, silent, symmetrical minimal composition, thin dawn mist and dark pines behind"
    ],
    color_palette=["회색 기와", "흰 회반죽 마루", "목재 갈색", "박석 회갈색", "전돌 붉은회색", "소나무 짙은 초록"],
    prompt_block_en=(
        "Jeongjeon Hall of Jongmyo Shrine, Seoul, Joseon dynasty: an extraordinarily long horizontal Korean ancestral shrine "
        "hall, nineteen bays wide, with a simple single-eave gable roof of grey unglazed giwa tiles, whitewashed ridge, low "
        "eaves and plain dark timber columns with only restrained dancheong; the hall stands on a vast two-tier granite stone "
        "terrace densely paved with rough bakseok stones, a straight stone royal path leading to the central steps, low side "
        "wings turning at right angles at both terrace ends; a long enclosing low wall, dark pine forest behind, empty "
        "silence, thin dawn mist, pale cold light; symmetrical straight-on wide composition, 35mm lens, photorealistic, "
        "authentic Korean Joseon royal shrine; no Forbidden City, no yellow glazed roof, no Chinese temple, no Japanese "
        "shrine or torii, no pagoda, no red lanterns, no people, no tourists, no text, no watermark."
    ),
    negative_keywords=[
        "Forbidden City", "yellow glazed roof", "Chinese temple", "Chinese ancestral hall", "Japanese shrine",
        "torii gate", "pagoda", "red lanterns", "golden ornament", "people", "tourists", "modern buildings",
        "text", "watermark"
    ],
    facts=[
        "종묘 정전은 1395년(태조 4) 창건되었으나 임진왜란 때 소실되었고, 현재의 건물은 1608년(광해군 원년)에 다시 지었다.",
        "정전은 본래 정면 7칸이었으나 증축을 거쳐 정면 19칸·측면 3칸이 되었고, 19실에 왕과 왕비의 신주를 모시고 있다.",
        "홑처마 맞배지붕 7량 구조에 1출목 2익공이며, 상하 2중 월대에 박석을 깔고 동·서월랑 5칸씩을 ㄷ자로 두었다.",
        "종묘는 1995년 유네스코 세계유산에, 종묘제례 및 종묘제례악은 2001년 인류 구전 및 무형유산걸작에 등재되었다.",
        "1985년 국보 제227호로 지정되었고, 2020년부터 기와 교체 등 대보수를 거쳐 2025년 4월 일반에 공개되었다."
    ],
    sources=[U["ency_jongmyo_jeongjeon"], U["ency_jongmyo"], U["ency_woldae"], U["heritage_jongmyo_jeongjeon"]]
))
