#!/usr/bin/env python3
"""Build data/catalog.json for hanbok-prompt-kit v0.1.

All factual notes are summaries of the public sources listed in SOURCES.md.
Run: python3 scripts/build_catalog.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

from v03_catalog_items import ITEMS as V03_ITEMS  # noqa: E402  (v0.3 additions)

GLOBAL_ANCHOR = {
    "positive_anchor_en": (
        "Authentic Korean hanbok construction: separate short jeogori jacket and long chima skirt; "
        "white dongjeong collar band; long silk goreum ribbon tied at the chest; curved baerae sleeve seam; "
        "wearer's left jeogori panel over the right (right-over-left wrap); flat fabric shoes with upturned toes."
    ),
    "positive_anchor_ko": (
        "정통 한복 구조: 저고리와 치마 분리, 흰 동정, 가슴의 긴 고름, 곡선 배래, 우임(왼쪽 섶이 오른쪽 섶을 덮음), "
        "코가 살짝 올라간 천 신발."
    ),
    "male_anchor_en": (
        "Korean men's hanbok: straight-collared (jingnyeong) wrap robe or round-collared dallyeong; "
        "wide or narrow sleeves according to garment; long goreum ties; black gat with cylindrical crown and wide brim "
        "over a manggeon headband and topknot; white beoseon."
    ),
    "negative_global": [
        "kimono", "yukata", "furisode", "wide obi sash", "obi bow at the back",
        "straight tubular kimono silhouette", "wooden geta", "zori sandals", "tabi socks",
        "deep kimono crossover lapel", "hanfu", "ruqun", "qixiong ruqun",
        "high-waist skirt tied above the chest", "long trailing ribbon streamers",
        "pibo shawl", "elaborate hanfu hair tassels", "tall guan crown", "xiapei",
        "floor-sweeping crossed robe", "Qing dynasty dragon robe", "braided queue hairstyle",
        "samurai topknot", "katana", "Japanese castle", "torii gate",
        "modern zipper", "jeans", "sneakers", "Chinese red lantern", "Japanese wagasa umbrella",
        "samurai armor", "ashigaru", "Qing mandarin robe", "braided queue", "Okinawan bingata",
        "text", "watermark", "signature",
        "extra fingers", "deformed hands", "fused limbs", "blurry face"
    ]
}

S = {
    "ency_hanbok": "https://encykorea.aks.ac.kr/Article/E0023690",
    "ency_jeogori": "https://encykorea.aks.ac.kr/Article/E0049084",
    "ency_dopo": "https://encykorea.aks.ac.kr/Article/E0015901",
    "ency_cheollik": "https://encykorea.aks.ac.kr/Article/E0056124",
    "ency_kwaeja": "https://encykorea.aks.ac.kr/Article/E0058664",
    "ency_durumagi": "https://encykorea.aks.ac.kr/Article/E0016977",
    "ency_gwanbok": "https://encykorea.aks.ac.kr/Article/E0004850",
    "ency_samo": "https://encykorea.aks.ac.kr/Article/E0079813",
    "ency_samo_entry": "https://encykorea.aks.ac.kr/Article/E0025586",
    "sillok_samo": "https://sillok.history.go.kr/id/kca_11712020_008",
    "ency_moja": "https://encykorea.aks.ac.kr/Article/E0018539",
    "ency_gat": "https://encykorea.aks.ac.kr/Article/E0000945",
    "ency_susik": "https://encykorea.aks.ac.kr/Article/E0031498",
    "ency_taesahye": "https://encykorea.aks.ac.kr/Article/E0058951",
    "ency_beoseon": "https://encykorea.aks.ac.kr/Article/E0022501",
    "ency_buchae": "https://encykorea.aks.ac.kr/Article/E0024573",
    "ency_honsseon": "https://encykorea.aks.ac.kr/Article/E0063902",
    "folk_hanbok": "https://folkency.nfm.go.kr/topic/detail/7251",
    "folk_hwarot": "https://folkency.nfm.go.kr/topic/detail/7272",
    "folk_wonsam": "https://folkency.nfm.go.kr/topic/detail/7132",
    "folk_jokduri": "https://folkency.nfm.go.kr/topic/detail/7183",
    "folk_dopo": "https://folkency.nfm.go.kr/topic/detail/6952",
    "folk_po": "https://folkency.nfm.go.kr/topic/detail/7237",
    "folk_kkotshin": "https://folkency.nfm.go.kr/topic/detail/11880",
    "folk_wang": "https://folkency.nfm.go.kr/topic/detail/12095",
    "kculture_hanbok": "https://www.kculture.or.kr/cms/content/view/902",
    "kculture_sang": "https://www.kculture.or.kr/clothes/code/943/menu/923/idx/94/currentPage/3",
    "museum_dangui": "https://www.museum.go.kr/MUSEUM/contents/M0501000000.do?pageSize=10&relicRecommendCategory=&relicRecommendId=411790&sc=&schM=view&sv=",
    "history_dangui": "https://contents.history.go.kr/front/km/view.do?levelId=km_009_0050_0020_0030_0010",
    "history_gungnyeo": "https://contents.history.go.kr/front/km/print.do?levelId=km_009_0080_0010_0130&whereStr=",
    "history_jangot": "https://contents.history.go.kr/front/nh/view.do?levelId=nh_034_0040_0020_0010_0020_0010",
    "history_hanok": "https://contents.history.go.kr/mobile/km/view.do?levelId=km_039_0040_0020_0010_0020_0020",
    "kh_mori": "https://www.kh.or.kr/brd/board/741/L/menu/740?bbIdx=100211&brdType=R&searchField=&searchText=&thisPage=1",
    "nfm_kbox": "https://nfm.go.kr/k-box/ui/guide/card.do",
    "nfm_kkotshin": "https://webzine.nfm.go.kr/2019/01/17/%ec%97%ac%ec%9d%b8%ec%9d%98-%eb%b0%9c%ec%97%90-%ed%94%bc%eb%8a%94-%ea%bd%83/",
    "archives_hanbok": "https://theme.archives.go.kr/next/koreaOfRecord/Hanbok.do",
    "joongang_moja": "https://www.joongang.co.kr/article/23375773",
    # ---- v0.2 royal court additions (verified 2026-12-26; fact summaries only) ----
    "ency_gonryongpo": "https://encykorea.aks.ac.kr/Article/E0004150",
    "ency_sangbok": "https://encykorea.aks.ac.kr/Article/E0027104",
    "ency_wangbok": "https://encykorea.aks.ac.kr/Article/E0039082",
    "ency_gonryongbo": "https://encykorea.aks.ac.kr/Article/E0004151",
    "folk_gonryongpo": "https://folkency.nfm.go.kr/topic/detail/6866",
    "gogung_ikseongwan": "https://www.gogung.go.kr/gogung/pgm/psgudMng/view.do?psgudSn=363625",
    "ency_ikseongwan_gohjong": "https://encykorea.aks.ac.kr/Article/E0049240",
    "folk_ikseongwan": "https://folkency.nfm.go.kr/topic/detail/7145",
    "ency_mokhwa": "https://encykorea.aks.ac.kr/Article/E0018753",
    "ency_hwa": "https://encykorea.aks.ac.kr/Article/E0064532",
    "ency_jeogui": "https://encykorea.aks.ac.kr/Article/E0049188",
    "ency_wangbibok": "https://encykorea.aks.ac.kr/Article/E0039088",
    "history_wangbi_honryebok": "https://contents.history.go.kr/front/km/view.do?levelId=km_009_0050_0020_0020",
    "history_royal_women": "https://contents.history.go.kr/front/km/print.do?levelId=km_009_0050_0010_0030&whereStr=",
    "folk_daesu": "https://folkency.nfm.go.kr/topic/detail/6943",
    "folk_tteoljam": "https://folkency.nfm.go.kr/topic/detail/11937",
    "ency_jeonwangbi_dangui": "https://encykorea.aks.ac.kr/Article/E0049543",
    "gogung_eobo": "https://www.gogung.go.kr/onlinemuseum/pgm/royalMng/royalMain.do",
    "kmowkc_eobo": "https://www.kmowkc.org/front/heritage/detail.do?heritageId=U014",
    "heritage_eobo": "https://www.heritage.go.kr/heri/cul/culSelectDetail.do?ccbaAsno=22160100&ccbaCpno=1121122160100&ccbaCtcd=11&ccbaKdcd=12&pageNo=1_1_1_0",
    "ency_yeon": "https://encykorea.aks.ac.kr/Article/E0036664",
    "sillokwiki_yeon": "https://dh.aks.ac.kr/sillokwiki/index.php/%EC%97%B0(%E8%BC%A6)",
    "khs_blog_royal_palanquin": "https://m.blog.naver.com/chagov/222060698334",
}

def item(**kw):
    return kw

items = []

# ---------------------------------------------------------------- periods
items.append(item(
    id="samguk_basic",
    name_ko="삼국시대 기초 복식 (저고리·바지·치마)",
    name_en="Three Kingdoms Period basic dress (jeogori, baji, chima)",
    romanization="Samguk sidae gibon boksik",
    category="period",
    era="삼국시대 (기원전후~7세기)",
    context="고구려 고분벽화·문헌으로 확인되는 한복의 원형. 저고리(유)·바지(고)·치마(상)의 기본 골격이 자리 잡은 시기.",
    structure=[
        "저고리는 허리 아래까지 내려오는 긴 길이로 남녀 구분 없이 입었다.",
        "허리에 띠를 두르고, 깃·섶·도련·수구에 다른 색 천으로 선(襈)을 두른다.",
        "소매는 좁은 편이며, 치마는 주름치마·색동치마·선을 댄 치마 등이 있었다.",
        "상류층은 바지를 속바지로 받쳐 입고, 하류층은 활동을 위해 짧은 치마를 입기도 했다."
    ],
    key_details=[
        "hip-length jeogori tunic", "waist sash", "narrow sleeves with contrasting seon trim",
        "long pleated or color-striped skirt", "simple tied hair with ribbon"
    ],
    color_palette=["백색·흑색 평민복", "자(紫)·비(緋)·청(靑)·황(黃) 귀족 공복", "오방색 자수·선 장식"],
    prompt_block_en=(
        "Ancient Korean Three Kingdoms period figure (Goguryeo tomb-mural style, 5th-6th century): "
        "a long hip-length jeogori tunic with narrow sleeves and a waist sash, contrasting seon bands at collar, "
        "cuffs and hem, over wide trousers or a long pleated skirt; round face, hair tied back with a simple ribbon; "
        "white beoseon and low flat shoes. Muted earthen palette of white, indigo, ochre and soft red; "
        "flat mural-like decorative rendering, plain warm background."
    ),
    negative_keywords=["Tang dynasty robe", "Ming hanfu", "kimono", "wide obi", "gold crown", "armor"],
    facts=[
        "삼국시대 저고리는 허리 정도까지 내려오는 길이에 남녀 구분 없이 입었다.",
        "신라 법흥왕 7년(520) 6부 복색을 자·비·청·황 네 색으로 정하였다.",
        "고구려 고분벽화에는 허리 띠와 좁은 소매, 깃·섶·도련·수구의 선(襈)이 보인다."
    ],
    sources=[S["ency_hanbok"], S["ency_jeogori"], S["archives_hanbok"]]
))

items.append(item(
    id="silla_unified",
    name_ko="통일신라 복식 (단령 관복·여성 복식)",
    name_en="Unified Silla dress (dallyeong court robe and women's dress)",
    romanization="Tongil Silla boksik",
    category="period",
    era="통일신라 (649년 의관 제도 정비 이후)",
    context="당의 제도를 받아들여 복두·단령포·대·홀이 공복으로 자리 잡고, 흥덕왕 복식금제(832)로 신분별 복식이 정비된 시기.",
    structure=[
        "남성 관리: 둥근 깃의 단령포, 복두, 품급별 대, 홀, 흑화.",
        "여성: 짧은 저고리(단의) 위에 긴 치마, 그 위에 반비·배당·표 등을 걸쳤다.",
        "머리에 화관·고깔을 쓰고 옥·대모·각으로 만든 빗과 잔을 꽂았다.",
        "복식금제로 신분에 따라 직물·색·장식이 제한되었다."
    ],
    key_details=[
        "round collar dallyeong robe", "black bokdu cap with two rear wings",
        "jade-plaque belt", "hol tablet", "short jeogori with long skirt",
        "semi-transparent shoulder shawl"
    ],
    color_palette=["자(紫)·비(緋)·청(靑)·황(黃) 공복", "백색·흑색 평민복", "금·옥 장신구"],
    prompt_block_en=(
        "Unified Silla period Korean official (8th century) wearing a round-collared dallyeong robe in violet, "
        "a black bokdu cap with two soft rear wings, a belt with jade plaques, black boots, and holding a hol tablet; "
        "or a Silla noblewoman in a short jeogori over a long high-waisted skirt with a sheer shawl draped over the shoulders, "
        "hair arranged up with a small floral crown and ornamental hairpins. Clean museum-like light, silk texture, "
        "Korean Silla aesthetic, no Chinese court insignia."
    ),
    negative_keywords=["Forbidden City official", "Ming court robe", "Japanese kanmuri", "hanfu", "kimono", "wide obi"],
    facts=[
        "648년(진덕여왕 2) 김춘추가 당 태종에게서 의대를 받아오고 이듬해 의관 제도를 정비하였다.",
        "경주 용강동 토용에서 복두와 단령 차림의 통일신라 인물상을 볼 수 있다.",
        "흥덕왕 9년(832) 복식금제로 직물·색·장식에 신분별 규제를 두었다."
    ],
    sources=[S["ency_hanbok"], S["ency_gwanbok"], S["folk_po"]]
))

items.append(item(
    id="goryeo_dress",
    name_ko="고려 복식 (사색 공복·백저포·여성 예복)",
    name_en="Goryeo dynasty dress (four-color court robes, white ramie robe, women's ceremonial dress)",
    romanization="Goryeo boksik",
    category="period",
    era="고려 (918~1392)",
    context="신라 제도를 이어받아 당·송·원·명의 영향을 거치며 공복과 편복이 정비된 시기. 서민은 고유 복식을 유지했다.",
    structure=[
        "관리: 복두와 둥근 깃 단령포, 품급별 자·비·녹포와 대 장식, 금어·은어, 홀, 흑화.",
        "광종 11년(960) 사색 공복제(자·단·비·녹)로 시작해 뒤에 자·비·록 3색으로 정리되었다.",
        "서민 편복: 흰 모시로 만든 백저포가 널리 입혀졌다.",
        "여성: 상류층은 자의·중의, 평상시에는 백저포를 남자 포와 비슷하게 입었다.",
        "고려 말 저고리 길이가 짧아지며 고름이 생기기 시작했다."
    ],
    key_details=[
        "black bokdu cap", "round-collar dallyeong", "gold or silver fish badge at the belt",
        "white ramie baekjeopo", "wide-sleeved women's robe", "low bun with small hairpin"
    ],
    color_palette=["자색·비색·녹색 공복", "백색 모시", "청자빛 연녹·먹빛"],
    prompt_block_en=(
        "Goryeo dynasty Korean scholar-official (12th-13th century) in a round-collared dallyeong robe of "
        "deep green or purple, black bokdu cap, a belt with gold fish ornament, black boots and a hol tablet; "
        "or a Goryeo woman in a white ramie baekjeopo over a short jeogori and long skirt, hair in a low bun with "
        "a small binyeo pin. Quiet celadon-green, ink and soft purple palette, elegant understated silk, "
        "Korean Goryeo period, no Mongol or Qing details."
    ),
    negative_keywords=["Mongol deel", "fur-trimmed steppe coat", "Qing queue", "hanfu", "kimono", "obi"],
    facts=[
        "고려는 건국 초 신라 제도를 따르다 광종 11년(960)에 사색 공복제를 정하였다.",
        "1123년 서긍의 『고려도경』에 복두, 품급별 자·비·녹포, 대, 금어·은어, 홀, 흑화가 보인다.",
        "원 간섭기에는 몽골식 질손과 변발이 유행했고 공민왕 때 관복을 개정했다.",
        "고려 말 저고리 길이가 짧아지면서 고름이 생겼다."
    ],
    sources=[S["ency_hanbok"], S["ency_gwanbok"], S["folk_po"]]
))

# ---------------------------------------------------------------- joseon women
items.append(item(
    id="joseon_woman_chima_jeogori",
    name_ko="조선 후기 여성 치마저고리",
    name_en="Joseon late-period woman's chima-jeogori",
    romanization="Joseon chima-jeogori",
    category="women",
    era="조선 후기(18~19세기, 저고리 길이 20cm 내외)",
    context="가장 널리 알려진 한복 기본형. 짧은 저고리와 풍성한 치마의 '하후상박' 실루엣이 조선 후기에 완성되었다.",
    structure=[
        "저고리: 길·소매·깃·섶·동정·고름으로 구성. 앞이 트여 있고 왼쪽 섶이 오른쪽 섶을 덮는 우임(右衽).",
        "조선 전기 60~80cm의 장저고리 → 중기 50cm 안팎 → 후기 20cm 내외로 짧아지며 가슴선을 덮지 못할 정도가 되었다.",
        "배래는 직선배래(전기) → 사선배래(중기) → 곡선배래(후기)로 변했다.",
        "동정은 흰 천을 덧댄 것. 때가 타면 떼어 교체하는 실용과 정갈한 장식의 기능을 겸한다.",
        "치마는 허리말기·치마폭·치마끈으로 구성, 잔주름을 잡아 풍성하게 퍼지는 실루엣.",
        "삼회장저고리는 깃·끝동·겨드랑이에 다른 색 감을 대어 격식을 높였다."
    ],
    key_details=[
        "very short jeogori ending near the bust line", "white dongjeong collar band",
        "curved baerae sleeve seam", "long goreum ribbon tied at the chest",
        "high-waisted full pleated chima", "triple-color samhoejang trim"
    ],
    color_palette=["송화색·노랑·분홍 저고리", "다홍·쪽빛·옥색 치마", "흰 동정", "자주·빨강 회장"],
    prompt_block_en=(
        "Korean Joseon dynasty woman (late 18th-19th century) in full-body 3/4 view wearing chima-jeogori: "
        "a very short jeogori jacket ending at the bust line with a white dongjeong collar band, curved baerae sleeve seam, "
        "and a long wide silk goreum ribbon tied in a single loop at the chest, worn over a high-waisted, voluminously pleated "
        "chima skirt with a wide waistband. Jacket in pine-flower yellow or pale pink, skirt in deep crimson or indigo, "
        "contrasting trim at cuffs; hair in a low smooth jjokmeori chignon with a binyeo hairpin, small norigae tassel at the waist; "
        "white beoseon and kkotshin shoes. Soft natural daylight, hanok courtyard background, authentic Korean hanbok."
    ),
    negative_keywords=[
        "kimono", "wide obi sash", "obi bow", "straight tubular silhouette", "floor-length narrow skirt",
        "hanfu", "ruqun", "long trailing ribbons", "elaborate hair crown", "modern blouse"
    ],
    facts=[
        "조선 후기 여자 저고리는 20cm 내외로 짧아져 가슴선을 덮지 못할 정도였고 치마는 풍성했다.",
        "저고리는 깃·동정·고름·섶으로 구성되고 왼쪽 섶이 오른쪽 섶을 덮는 우임으로 여민다.",
        "동정은 본래 깃의 때를 교체하기 위한 실용 조각이었으나 정갈한 미적 요소가 되었다."
    ],
    sources=[S["folk_hanbok"], S["ency_jeogori"], S["kculture_hanbok"], S["kculture_sang"]]
))

items.append(item(
    id="joseon_woman_dangui",
    name_ko="당의(唐衣)",
    name_en="Dangui (Joseon ceremonial over-jacket)",
    romanization="Dangui",
    category="women",
    era="조선 후기(18~19세기 형태 정착)",
    context="왕실 여성의 소례복·궁중 평상 예복. 반가 부인은 입궐 예복으로, 일반 여성은 혼례복으로 입었다.",
    structure=[
        "저고리 위에 덧입는 긴 겉옷으로 길이는 무릎 근처에 이른다(유물 77~83cm).",
        "겨드랑이 아래 옆선이 깊게 트여 앞·뒤 자락이 분리될 수 있다.",
        "앞자락 끝이 안쪽으로 말려 둥근 곡선을 이루는 것이 특징이다.",
        "깃·동정·고름은 저고리와 같은 구조이며 소매는 넓지 않다.",
        "겉감은 녹색 계열, 안감은 홍색이 대표적이고 금박·직금 무늬로 장식한다."
    ],
    key_details=[
        "knee-length over-jacket", "deep side slits from the armpit", "rounded inwardly-curled front hem corners",
        "white dongjeong", "long goreum ribbon", "green silk with subtle gold foil",
        "crimson lining"
    ],
    color_palette=["연두·초록 겉감", "다홍 안감", "흰 동정", "금박 석류·수복 문양"],
    prompt_block_en=(
        "Korean Joseon dynasty royal woman wearing a dangui: a knee-length green silk ceremonial over-jacket "
        "with a white dongjeong collar band, deep side slits opening from the armpit, rounded front hem corners that curl inward, "
        "a long silk goreum ribbon, and subtle gold-foil pomegranate and longevity motifs, worn over a full pleated crimson chima; "
        "hair in a low chignon with a binyeo hairpin and a small jokduri or hwagwan; a norigae tassel hangs at the waist; "
        "standing on the stone courtyard of a Joseon palace, soft warm afternoon light, dignified expression, authentic Korean hanbok."
    ),
    negative_keywords=[
        "kimono", "wide obi sash", "obi bow", "hanfu", "ruqun", "long trailing ribbons",
        "floor-sweeping robe", "elaborate gold crown", "fan of hair ornaments"
    ],
    facts=[
        "당의는 조선시대 여성 예복으로 왕실에서는 소례복, 반가 부인은 입궐 예복, 일반인은 혼례복으로 입었다.",
        "국립중앙박물관 소장 당의의 길이는 77~83cm이며 녹색 겉감에 홍색 안감이 대표적이다.",
        "겨드랑이 아래 옆선이 깊게 트이고 앞자락 끝이 둥글게 말리는 곡선이 특징이다."
    ],
    sources=[S["museum_dangui"], S["history_dangui"], S["folk_hanbok"]]
))

items.append(item(
    id="joseon_woman_jangot",
    name_ko="장옷·쓰개치마",
    name_en="Jangot and sseugae-chima (Joseon women's outdoor veils)",
    romanization="Jangot / Sseugae-chima",
    category="women",
    era="조선 후기",
    context="양반가 여성의 바깥출입 때 얼굴과 몸을 가리던 쓰개. 장옷은 겉옷에서, 쓰개치마는 치마에서 비롯되었다.",
    structure=[
        "장옷: 깃·소매·고름이 있는 긴 겉옷 형태로 머리에 쓰고 앞을 여며 얼굴을 가린다.",
        "몸에 입을 때의 고름과 머리에 쓸 때 잡는 고름을 따로 단 장옷도 있었다.",
        "쓰개치마: 일반 치마처럼 주름진 천을 머리에 쓰고 치마허리로 얼굴 둘레를 감싼다.",
        "초기에는 쓰개치마를 양반가 여성이, 장옷을 일반 부녀자가 썼다고 하나 조선 말기에는 함께 쓰였다.",
        "얼굴은 앞이 살짝 열려 눈·코 정도만 드러난다."
    ],
    key_details=[
        "long pale outer robe pulled over the head", "collar and sleeves visible at the shoulders",
        "front ribbon held by the hand", "face mostly hidden, only eyes and nose visible",
        "full skirt wrapped around head and shoulders", "modest walking posture"
    ],
    color_palette=["옥색·백색·연두 장옷", "먹빛·남색 치마", "흰 동정"],
    prompt_block_en=(
        "Korean Joseon dynasty woman going outdoors wearing a jangot: a long pale outer robe with a collar, sleeves and ribbon "
        "pulled up over the head and held at the front so the fabric covers the hair and most of the face, only the eyes and nose "
        "faintly visible; a full hanbok skirt below; or a sseugae-chima, a pleated skirt wrapped around the head and shoulders. "
        "She walks modestly along a stone-and-tile wall of a hanok alley, soft overcast light, quiet restrained mood, authentic Korean hanbok."
    ),
    negative_keywords=[
        "kimono", "hooded cloak", "niqab", "veil with face fully visible", "hanfu", "wide obi",
        "modern coat", "sunglasses"
    ],
    facts=[
        "장옷은 본래 여성의 외출용 겉옷이었으나 조선 후기에는 머리에 쓰고 얼굴을 가리는 쓰개로도 쓰였다.",
        "장옷에는 몸에 입을 때의 고름과 머리에 쓸 때의 고름을 따로 단 예가 있다.",
        "쓰개치마는 치마를 머리에 쓰고 치마허리로 얼굴 둘레를 감쌌다."
    ],
    sources=[S["history_jangot"], S["folk_hanbok"]]
))

items.append(item(
    id="joseon_woman_hwarot",
    name_ko="활옷",
    name_en="Hwarot (Joseon royal wedding robe)",
    romanization="Hwarot",
    category="women",
    era="조선 중·후기~근대",
    context="궁중 홍장삼에서 유래한 여성 혼례복. 왕실과 민간 모두 홍색 비단에 길상문양을 가득 수놓았다.",
    structure=[
        "맞깃(대금형)에 색동과 흰 한삼을 단 넓은 소매, 옆이 깊게 트이고 무가 없다.",
        "앞길보다 뒷길이 약 20cm 길며 뒷자락 끝에 손잡이가 달린 예가 많다.",
        "뒷길을 중심선에서 잇지 않고 한 폭으로 마름질해 자수를 놓는다.",
        "겉감은 홍색 비단, 안감은 청색 비단으로 음양의 조화를 상징한다.",
        "모란·연꽃·복숭아·구봉·연화동자·백로·나비, '이성지합'·'백복지원' 길상어문을 수놓는다."
    ],
    key_details=[
        "crimson silk robe densely embroidered with peonies and lotus", "wide sleeves with striped saekdong and white hansam cuffs",
        "matched center-front collar", "front hem shorter than back hem", "fabric handle at the back hem",
        "blue inner lining", "white paper band at the neckline", "hands folded in front"
    ],
    color_palette=["홍색 겉감", "청색 안감", "오색 색동", "흰 한삼", "금실·오색 자수"],
    prompt_block_en=(
        "Korean Joseon dynasty bride in a hwarot wedding robe: a crimson silk ceremonial robe densely embroidered with auspicious motifs "
        "— peonies, lotus flowers, peaches, paired white cranes, butterflies, nine phoenixes, wave-and-rock patterns and Chinese auspicious characters — "
        "wide sleeves ending in colorful saekdong stripes and long white hansam cuffs, a pale band at the neckline, "
        "a matched center-front collar, the back hem longer than the front with a small fabric handle; a glimpse of blue inner lining; "
        "wearing a black jokduri or beaded hwagwan over a low chignon with binyeo, white beoseon and silk kkotshin; hands folded in front, "
        "calm ceremonial mood, warm hanok courtyard light, authentic Korean hanbok."
    ),
    negative_keywords=[
        "kimono", "uchikake", "wide obi", "red Chinese wedding dress", "qun kwa", "hanfu", "phoenix crown with long tassels",
        "western wedding gown", "veil"
    ],
    facts=[
        "활옷은 홍색 바탕에 길상무늬를 가득 수놓은 전통 여성 혼례복으로 궁중 홍장삼에서 유래했다.",
        "겉감은 홍색 비단, 안감은 청색 비단이며 앞길보다 뒷길이 20cm 정도 길다.",
        "모란·연꽃·복숭아·구봉·연화동자·백로·나비와 '이성지합'·'백복지원' 등의 길상어문을 수놓는다."
    ],
    sources=[S["folk_hwarot"], S["history_dangui"]]
))

items.append(item(
    id="joseon_woman_wonsam",
    name_ko="원삼(圓衫)",
    name_en="Wonsam (Joseon women's ceremonial robe)",
    romanization="Wonsam",
    category="women",
    era="조선 후기(17세기 후반 완성~19세기)",
    context="왕실·반가 여성의 예복이며 서민에게는 신부의 혼례복이었다. 신분에 따라 색과 문양이 달랐다.",
    structure=[
        "소매가 넓고 끝에 색동과 흰 한삼이 달린다.",
        "깃은 둥근 맞깃이며 앞이 겹쳐지지 않아 단추나 고름으로 마주 여민다.",
        "뒤가 앞보다 약 30cm 길고 옆선이 깊게 트인다(무 없음).",
        "가슴·등·양어깨에 보 또는 흉배를 달고, 가슴 높이에 긴 대대(봉대)를 묶어 뒤로 드리운다.",
        "황후는 황원삼, 왕비는 홍원삼, 비빈·대비는 자적원삼, 공주·옹주는 녹원삼을 입었고 민간에도 녹원삼이 허용되었다.",
        "민간 원삼은 색동 폭이 넓고 여러 줄이며 금박이 적다."
    ],
    key_details=[
        "wide sleeves with saekdong stripes and white hansam cuffs", "round matched collar",
        "long daedae sash tied high and trailed behind", "back hem much longer than front",
        "rank badge on chest", "green silk for princess or bride"
    ],
    color_palette=["녹원삼(공주·옹주·민간 신부)", "홍원삼(왕비)", "자적원삼(비빈)", "황원삼(황후)", "오색 색동"],
    prompt_block_en=(
        "Korean Joseon dynasty woman in a wonsam: a grand ceremonial robe with a round matched collar, very wide sleeves ending in "
        "striped saekdong cuffs and long white hansam cuffs, the back hem falling much longer than the front, deep side slits, "
        "a round floral rank badge on the chest, and a long red daedae sash tied high at the chest and trailing behind; "
        "green silk wonsam for a princess or commoner bride (crimson for a queen); black jokduri over a low chignon with binyeo, "
        "white beoseon and kkotshin; standing formally in a Joseon palace courtyard, soft golden light, authentic Korean hanbok."
    ),
    negative_keywords=[
        "kimono", "uchikake", "wide obi", "hanfu", "high-waisted ruqun", "long ribbon streamers",
        "Chinese opera costume", "dragon embroidery on commoner"
    ],
    facts=[
        "원삼은 넓은 소매 끝에 색동과 흰 한삼이 달리고 뒤가 앞보다 30cm 정도 길며 양옆이 트여 있다.",
        "황후 황원삼, 왕비 홍원삼, 비빈·대비 자적원삼, 공주·옹주 녹원삼이었고 녹원삼은 민간 혼례복으로 허용되었다.",
        "입은 뒤 가슴 높이로 긴 대대(봉대)를 묶어 뒤로 드리운다."
    ],
    sources=[S["folk_wonsam"], S["history_dangui"], S["history_gungnyeo"]]
))

items.append(item(
    id="joseon_woman_baeja",
    name_ko="배자",
    name_en="Baeja (sleeveless over-vest)",
    romanization="Baeja",
    category="women",
    era="조선 후기~근대",
    context="저고리 위에 덧입는 소매 없는 짧은 옷. 남녀 모두 입었고 겨울에는 털배자로 방한했다.",
    structure=[
        "소매가 없는 짧은 조끼 모양으로 저고리 위에 입는다.",
        "좌우 같은 모양의 깃이 달리고 고름이나 단추로 여민다.",
        "길이는 저고리와 비슷하거나 약간 길다.",
        "겨울에는 안에 솜을 넣거나 털을 두른 털배자를 입었다."
    ],
    key_details=[
        "sleeveless short vest over the jeogori", "matched collar", "front ribbon ties or knotted buttons",
        "quilted or fur-trimmed winter version", "layered hanbok silhouette"
    ],
    color_palette=["겉감과 다른 색 배색", "남색·자주·옥색", "털배자(밤색·회색)"],
    prompt_block_en=(
        "Korean Joseon dynasty woman wearing a baeja: a short sleeveless vest with a small matched collar and front ribbon ties "
        "or knotted buttons, worn over a short jeogori and full chima skirt; optionally a quilted or fur-trimmed winter baeja; "
        "hair in a low chignon with binyeo; standing in a warm hanok room beside a paper lattice door, soft window light, "
        "authentic Korean hanbok layers."
    ),
    negative_keywords=["kimono haori", "wide obi", "cardigan", "modern vest", "hanfu", "jacket with sleeves"],
    facts=[
        "배자는 저고리 위에 입는 소매 없는 옷으로 좌우 같은 모양의 깃이 달려 있고 고름이나 단추로 여민다.",
        "남녀 모두 착용하였고 겨울에는 털배자를 많이 입었다."
    ],
    sources=[S["kculture_hanbok"], S["nfm_kbox"]]
))

items.append(item(
    id="joseon_queen_jeogui",
    name_ko="적의(翟衣) — 왕비 대례복",
    name_en="Jeogui (Joseon queen's ceremonial pheasant robe)",
    romanization="Jeogui",
    category="women",
    era="고려 말 도입(1370) → 조선 후기 제도 정비(영조대 『국혼정례』)~대한제국기",
    context="왕비와 왕세자빈이 책봉·가례·종묘 제례 같은 국가 대례에 입던 최고 법복. 조선 후기에는 대홍색이었고, 1897년 대한제국 선포 뒤 황후·왕비는 짙은 심청색 적의를 입었다.",
    structure=[
        "적의는 꿩(적) 무늬를 직조하거나 금수한 예복이다. 조선 후기 제도에는 대홍색 단에 금사 오조원룡보를 앞뒤에 붙이고 원적문(둥근 꿩무늬)을 앞 14개·뒤 18개·양 소매 18개·의단 1개, 모두 51개 배치했다고 전한다.",
        "앞자락이 서로 여며지지 않고 곧게 내려오는 배자형 구조이며 뒷길이가 앞길이보다 조금 길다. 소매는 넓고 수구 바깥에도 원적문을 수놓는다.",
        "허리에는 대대를 매고 그 아래 무릎을 가리는 장방형 폐슬을 늘어뜨리며, 옥패와 수(후수)를 찬다. 발에는 적말·적석을 신는다.",
        "하피는 목에 걸치는 한 폭의 긴 장식이다. 등에서는 흉배 아래까지 반원으로 늘어뜨리고 앞에서는 치마 끝까지 두 폭이 겹치지 않게 내려뜨려 금추자로 맺는다. 바탕에 운하문·적문을 금으로 그린다.",
        "대한제국기 적의는 심청색 바탕에 꿩무늬를 일정 간격으로 직조하고 가슴·등·양어깨에 금사 오조원룡보를 달았으며, 버선과 신도 청색이다. 국립고궁박물관 소장 영친왕비 적의(1922년경)가 대표 유물이다.",
        "머리에는 원래 칠적관을 썼으나 임진왜란·병자호란 뒤 관 제도가 끊겨 가발로 만든 대수를 쓰고 봉잠·떨잠을 꽂았다. 왕세자빈의 적의는 흑단에 사조원룡보였다."
    ],
    key_details=[
        "deep indigo (simcheong) ceremonial robe densely woven with round pheasant medallions",
        "four round gold-embroidered five-clawed dragon badges on chest, back and both shoulders",
        "wide sleeves with pheasant roundels at the cuffs; straight front opening like a long vest, back hem slightly longer",
        "long rectangular pyeseul apron panel hanging from the waist over the skirt",
        "long silk daedae sash with jade pendants (paegok) and a tasselled husu hanging behind",
        "hapi stole draped around the neck, falling in a semicircle on the back and in two straight panels down the front, joined by a gold pendant",
        "deep indigo pleated skirt, blue beoseon and blue silk shoes (Korean Empire style)",
        "tall triangular black daesu wig with phoenix hairpins and jade tteoljam ornaments"
    ],
    color_palette=["심청색(짙은 남색) 적의", "금사 오조원룡보·꿩무늬", "대홍색 하피 안감·대대", "흑발 대수", "백옥·진주·산호 떨잠", "청석·청말"],
    prompt_block_en=(
        "Korean Joseon queen (Korean Empire period, late 19th-early 20th century) in a vertical 9:16 full-body portrait wearing jeogui, "
        "her highest ceremonial robe: a deep indigo (simcheong) silk robe densely woven with round pheasant medallions, wide sleeves "
        "ending in matching pheasant roundels, a straight front opening like a long vest, the back hem slightly longer than the front; "
        "four round gold-thread five-clawed dragon badges on the chest, back and both shoulders; a long rectangular pyeseul panel "
        "hanging from the waist over a deeply pleated indigo skirt; a long silk daedae sash tied at the waist with jade pendants and "
        "a tasselled husu hanging behind her; a richly embroidered hapi stole draped around the neck, falling in a semicircle on the back "
        "and in two straight panels down the front, fastened with a gold pendant; on her head a tall triangular black wig (daesu) "
        "widening to the shoulders, with two white jade phoenix hairpins at the sides, a jade butterfly tteoljam at the centre front, "
        "round jade tteoljam at both sides and pearl pins; blue beoseon and blue silk shoes; she stands formally inside a Joseon palace hall, "
        "dark red-brown timber columns, restrained teal-green and cinnabar dancheong, white hanji-paper lattice doors behind her; "
        "soft window light, calm dignified expression, 85mm portrait lens, photorealistic, authentic Korean royal ceremonial dress; "
        "not a Chinese phoenix crown, not a hanfu robe, not a kimono."
    ),
    negative_keywords=[
        "Chinese phoenix crown with dangling beads", "Ming empress dragon robe", "hanfu", "qixiong ruqun", "pibo shawl",
        "kimono", "uchikake", "wide obi", "twelve-layered junihitoe", "Japanese court dress", "western tiara", "veil",
        "yellow imperial robe", "cheongsam", "mandarin collar", "long train"
    ],
    facts=[
        "적의는 왕비의 법복으로, 1370년(공민왕 19) 명에서 왕비 관복이 전해지면서 도입되었다.",
        "조선 후기 적의 제도는 대홍색 단에 오조원룡보와 원적문 51개를 배치하는 방식으로 정비되었다.",
        "1897년 대한제국 선포 뒤 황후·왕비의 적의는 심청색으로 바뀌었고, 꿩무늬와 함께 이화문 등을 넣었다.",
        "적의 일습은 적의·중단·폐슬·대대·옥대·패옥·후수·하피·보·말·석 등으로 구성된다.",
        "적관이 전란 뒤 사라지면서 조선에서는 대수를 머리 장식으로 쓰고 떨잠을 여러 개 꽂았다.",
        "영친왕비 적의(국립고궁박물관 소장, 1922년경)는 심청색 바탕에 꿩무늬를 직조하고 오조룡보를 단 대표 유물이다."
    ],
    sources=[
        S["ency_jeogui"], S["ency_wangbibok"], S["history_wangbi_honryebok"], S["history_royal_women"],
        S["folk_daesu"], S["folk_tteoljam"]
    ]
))

items.append(item(
    id="joseon_queen_dangui_geumbak",
    name_ko="왕비 금박 당의 (오조룡보)",
    name_en="Queen's geumbak dangui (gold-foil ceremonial jacket with five-clawed dragon badge)",
    romanization="Geumbak dangui",
    category="women",
    era="조선 말기~대한제국기",
    context="왕비·왕세자빈의 소례복. 궁중에서 평상 예복으로 입던 당의에 지위를 표시하는 금박·직금 문양과 금사로 수놓은 보를 달았다.",
    structure=[
        "저고리 위에 덧입는 무릎 길이 겉옷. 겨드랑이 아래 옆선이 깊게 트여 앞뒤 자락이 나뉘고 앞자락 끝이 안쪽으로 말린다.",
        "겉감은 연녹·녹색 봉황운문단이고 안감은 홍색이며, 흰 동정·끝동과 흰 한삼이 달리고 자주색 고름을 맨다.",
        "어깨·길 아래·깃에 봉황·운문을 직금하고, 석류·모란·연꽃·복숭아와 '수복'·'백수백복'·'다남' 같은 길상 문자를 금박으로 찍는다.",
        "가슴·등·양어깨에는 금사로 수놓은 오조원룡보를 붙여 왕비의 위계를 나타낸다. 왕세자빈 등 다른 신분은 봉황 흉배를 달았다.",
        "머리에는 용 문양 첩지를 얹고 쪽을 찐 뒤 봉잠을 꽂는다.",
        "세종대학교 박물관 소장 '전 왕비 당의'(국가민속문화유산)는 연녹색 봉황문단 겹당의에 오조룡보가 달린 대표 유물이다."
    ],
    key_details=[
        "knee-length green silk dangui over-jacket with white dongjeong collar band",
        "deep side slits from the armpit, front hem corners curling inward",
        "white hansam cuffs, long purple goreum ribbon, crimson lining",
        "gold-foil auspicious characters and pomegranate, peony, phoenix motifs",
        "round five-clawed gold dragon badges on chest, back and both shoulders",
        "low chignon with a jade dragon cheopji at the centre parting and a phoenix binyeo",
        "full pleated crimson chima, norigae tassel at the waist"
    ],
    color_palette=["연녹·녹색 봉황운문단", "다홍 안감", "금박 수복·다남 문자", "금사 오조룡보", "흰 동정·한삼", "자주 고름"],
    prompt_block_en=(
        "Korean Joseon queen (late 19th century) in a vertical 9:16 full-body portrait wearing a geumbak dangui: a knee-length "
        "green silk ceremonial over-jacket with a white dongjeong collar band, deep side slits opening from the armpit, rounded front "
        "hem corners curling inward, white hansam cuffs, a long purple silk goreum ribbon, subtle gold-woven phoenix and cloud motifs "
        "on the shoulders and hem and gold-foil auspicious characters with pomegranate and peony patterns; round five-clawed gold "
        "dragon badges on the chest, back and both shoulders, worn over a full pleated crimson chima; hair in a low smooth chignon "
        "with a jade dragon cheopji ornament at the centre parting and a phoenix binyeo hairpin; a norigae tassel hangs at the waist; "
        "white beoseon and silk kkotshin; she stands in a Joseon palace chamber with white hanji-paper lattice doors and dark timber "
        "columns behind her; soft warm afternoon light, 85mm portrait lens, photorealistic, authentic Korean royal hanbok; "
        "no kimono, no hanfu, no wide obi, no Chinese phoenix crown."
    ),
    negative_keywords=[
        "hanfu", "kimono", "wide obi", "uchikake", "qun kwa", "Chinese empress robe", "phoenix crown with long tassels",
        "western gown", "modern zipper", "yellow robe", "mandarin collar", "long trailing ribbons"
    ],
    facts=[
        "당의는 왕비의 소례복으로, 조선 말엽부터 왕비·왕세자빈의 당의에 지위를 표시하는 금박 무늬와 보를 달았다.",
        "왕비는 왕과 마찬가지로 오조원룡보를 달고, 다른 이들은 봉황을 수놓은 흉배를 달았다.",
        "전 왕비 당의(국가민속문화유산)는 연녹색 봉황운문단 겹당의에 오조룡보가 가슴·등·양어깨에 부착된 유물이다.",
        "왕비는 당의에 용첩지를 쓰고 쪽을 찐 머리에 봉잠을 꽂았다."
    ],
    sources=[S["ency_jeonwangbi_dangui"], S["history_royal_women"], S["ency_wangbibok"], S["ency_susik"]]
))

# ---------------------------------------------------------------- joseon men
items.append(item(
    id="joseon_man_dopo",
    name_ko="도포(道袍)",
    name_en="Dopo (Joseon scholar's long overcoat)",
    romanization="Dopo",
    category="men",
    era="조선 중기(임진왜란 이후)~말기",
    context="사대부와 유생의 대표 편복·예복. 조선 중기 이후 널리 입었고 1884년 의제개혁으로 두루마기에 자리를 내주었다.",
    structure=[
        "곧은 깃(직령)이 교차하는 교임형 포로 소매가 매우 넓은 두리소매이다.",
        "길이는 발목까지 오고 품도 넓다.",
        "뒷자락이 두 겹으로 보이는 구조: 좌우 앞무(전삼)가 뒷길 안쪽으로 들어가 등에 고정되어 뒤트임을 덮는다.",
        "색은 청색(실제 옥색)과 백색이 대표적이며 경사에는 청색, 일상에는 백색을 입었다.",
        "고름은 두루마기와 같은 형태다."
    ],
    key_details=[
        "straight collar crossing left over right (jingnyeong)", "very wide rounded sleeves",
        "ankle-length hem", "layered back panel covering a center-back slit", "long silk goreum",
        "white or pale blue muslin"
    ],
    color_palette=["백색", "옥색·청색", "남색", "흰 동정"],
    prompt_block_en=(
        "Korean Joseon dynasty scholar (seonbi) wearing a dopo: a long straight-collared wrap robe with very wide rounded sleeves, "
        "a long goreum ribbon, ankle-length hem, and a distinctive double-layered back panel covering a center-back slit; "
        "white or pale blue muslin fabric with a white inner collar; black gat (heungnip) with a wide brim and cylindrical crown "
        "over a manggeon headband and topknot; white beoseon and taesahye shoes; standing on the wooden toenmaru of a hanok sarangchae, "
        "holding a folded fan or a book, morning light, dignified calm, authentic Korean hanbok."
    ),
    negative_keywords=[
        "kimono", "wide obi", "hanfu", "Chinese taoist robe with yin-yang symbol", "Ming official robe",
        "samurai kimono", "hakama", "modern coat", "glasses"
    ],
    facts=[
        "도포는 곧은 깃의 교임형 포로 넓은 두리소매, 넓은 품, 발목까지 오는 길이가 특징이다.",
        "뒷자락은 두 겹으로 되어 있고 뒷중심이 트여 있으며 전삼이 이를 가린다.",
        "도포는 임진왜란 이후 사대부 편복으로 자리 잡았고 1884년 의제개혁으로 폐지되어 두루마기로 대체되었다."
    ],
    sources=[S["ency_dopo"], S["folk_dopo"]]
))

items.append(item(
    id="joseon_man_cheollik",
    name_ko="철릭",
    name_en="Cheollik (Joseon pleated-waist robe)",
    romanization="Cheollik",
    category="men",
    era="고려 중엽 이후~조선 말기",
    context="상의와 주름잡은 치마를 허리에서 연결한 직령교임형 옷. 무관의 공복·융복·시위복으로 널리 쓰였다.",
    structure=[
        "상의와 주름 잡은 치마 부분을 허리 부근에서 이은 직령교임형 구조.",
        "오른쪽 깊은 곳의 두 쌍 고름(맺은 단추도 있음)으로 여민다.",
        "상의와 하의 길이 비율은 초기 1:1 → 1620년대 1:2 → 말기 1:3으로 변했다.",
        "소매는 초기 좁은 소매 → 1620년대 두리소매 → 말기 직사각형의 매우 넓은 소매로 변했다.",
        "겉옷은 초록·남색·붉은색·청현색 등이 쓰였고 궁중의 겹·솜 철릭은 안이 붉고 겉이 초록이 많다."
    ],
    key_details=[
        "straight collar crossover", "pleated skirt section joined at the waist",
        "two pairs of ribbon ties at the chest", "wide rectangular sleeves (late Joseon)",
        "long full skirt of fine pleats", "belt at the waist"
    ],
    color_palette=["초록·남색·붉은색·청현색", "궁중 겹철릭: 겉 초록·안 홍색", "흑립"],
    prompt_block_en=(
        "Korean Joseon dynasty military official or court attendant wearing a cheollik: a straight-collared wrap robe "
        "whose finely pleated skirt section is joined at the waist, two pairs of ribbon ties at the chest, wide rectangular sleeves, "
        "and a full pleated lower half to the ankle; indigo or deep red outer fabric with a contrasting inner layer; "
        "black gat over a manggeon, leather belt, black boots; standing in a hanok courtyard with a calm, upright posture, "
        "authentic Korean hanbok."
    ),
    negative_keywords=[
        "kimono", "hakama", "wide obi", "hanfu", "Ming round-collar robe", "samurai armor", "modern trousers"
    ],
    facts=[
        "철릭은 상의와 주름 잡은 치마를 허리 부근에서 연결한 직령교임형의 특수 형태다.",
        "조선 말엽에는 소매 끝이 직사각형으로 각이 지고 소매 폭 비율이 1:2에 이를 만큼 넓어졌다.",
        "무관의 공복·융복과 교외 거동 때의 시위복으로 널리 쓰였다."
    ],
    sources=[S["ency_cheollik"]]
))

items.append(item(
    id="joseon_man_kwaeja",
    name_ko="쾌자",
    name_en="Kwaeja (sleeveless over-vest for military and commoners)",
    romanization="Kwaeja",
    category="men",
    era="조선",
    context="군복의 하나로 왕 이하 서민·하급군속·조례가 겉옷 위에 덧입던 옷. 전복(戰服)과 형태가 비슷하다.",
    structure=[
        "대금(맞깃)에 둥근 옷깃이며 무가 있고 옆트임·뒷트임이 있는 전복(戰服)과 비슷하다.",
        "전복보다 어깨 넓이가 좁다.",
        "겉옷 위에 덧입으며 길이는 엉덩이 부근까지 온다.",
        "『만기요람』에는 홍색 3승포·청색 목면쾌자가 기록되어 있다."
    ],
    key_details=[
        "sleeveless or very short-sleeved over-vest", "rounded matched collar",
        "side and back slits", "narrow shoulders", "worn over a long robe"
    ],
    color_palette=["홍색 3승포", "청색 목면", "남색·먹빛"],
    prompt_block_en=(
        "Korean Joseon dynasty man wearing a kwaeja: a sleeveless over-vest with a rounded matched collar, narrow shoulders, "
        "and side and back slits, worn over a long durumagi or jeogori; red cotton kwaeja over a blue robe for a soldier or attendant, "
        "or muted indigo for a scholar; black gat over a manggeon; standing in a quiet hanok courtyard, natural light, "
        "18th-century Korean style, authentic hanbok."
    ),
    negative_keywords=["kimono", "haori", "wide obi", "hanfu", "samurai jinbaori", "armor", "modern vest"],
    facts=[
        "쾌자는 대금에 둥근 옷깃이며 무가 있고 옆트임·뒷트임이 있는 전복과 비슷하나 어깨 넓이가 좁다.",
        "왕 이하 서민, 하급군속·조례가 겉옷 위에 덧입었다.",
        "『만기요람』에 홍색 3승포·청색 목면쾌자가 기록되어 있다."
    ],
    sources=[S["ency_kwaeja"]]
))

items.append(item(
    id="joseon_man_gonryongpo",
    name_ko="곤룡포·익선관 (왕의 시사복 — 홍룡포·옥대·흑화)",
    name_en="Gonryongpo and ikseongwan (Joseon king's crimson dragon robe and winged cap)",
    romanization="Gonryongpo / Ikseongwan",
    category="men",
    era="조선 (1444년 제도 수용 이후~1897년 대한제국 선포 전)",
    context="조선 국왕이 평상시 집무를 볼 때 입던 상복(常服). 익선관·대홍색 곤룡포·옥대·흑화가 한 벌을 이룬다. 1897년 대한제국 선포 뒤 황제는 황색 용포를 입었으므로, 황색 용포는 황제용으로 구분한다.",
    structure=[
        "곤룡포는 겉이 둥근 깃(단령)인 포로 오른쪽으로 여며지고, 조선 왕은 대홍색(붉은색)을 입었다. 소매는 시대에 따라 좁고 긴 직배래에서 넓은 두리소매로 변했다.",
        "가슴·등·양어깨에는 금사로 수놓은 원형 용보를 붙인다. 왕은 발톱이 다섯 개인 오조원룡보, 왕세자는 흑색 곤룡포에 발톱이 네 개인 사조원룡보, 왕세손은 발톱이 세 개인 삼조방룡보를 가슴과 등에만 달았다.",
        "허리에는 용을 조각한 옥대(조옥대)를 띠고, 발에는 발목이 높은 검은 가죽신(흑궤자피화, 조선 말기에는 목화)을 신는다. 안에는 바지·저고리 위에 철릭·답호를 받쳐 입었다.",
        "익선관은 모체가 전두부·후두부 2단으로 되어 있고, 뒤에 매미 날개 모양의 양 대각과 양 소각을 위를 향해 꽂는다. 모체 중앙에는 굵게 꼰 자색 장식끈 두 줄을 두른다.",
        "후기형은 옷깃의 팸이 깊어지고 겨드랑이 아래가 트여 있으며, 트인 부분을 두 군데 정도 징거 속옷이 보이지 않게 했다. 옷고름은 넓고 길게 늘어뜨렸다."
    ],
    key_details=[
        "deep crimson (dark red) round-collared royal robe, never yellow",
        "four circular gold-embroidered five-clawed dragon badges on chest, back and both shoulders",
        "carved jade belt (okdae) wrapped in crimson silk with gold edging",
        "black two-tiered ikseongwan cap with upright curved rear wings (large and small tabs)",
        "black leather ankle boots (mokhwa) with a slightly pointed toe",
        "white inner collar peeking at the neck, long wide silk goreum",
        "wide rounded sleeves (late Joseon form)"
    ],
    color_palette=["대홍색 곤룡포", "금사 오조원룡보", "옥대(옥에 용을 조각)", "흑익선관·흑화", "흰 안깃"],
    prompt_block_en=(
        "Korean Joseon king (18th-19th century, before the Korean Empire) in a vertical 9:16 full-body portrait wearing gonryongpo: "
        "a deep crimson round-collared royal robe with a white inner collar peeking at the neck, wide rounded sleeves, "
        "a long silk goreum ribbon, and four round five-clawed gold dragon badges embroidered on the chest, back and both shoulders "
        "among cloud motifs; a carved jade plaque belt (okdae) wrapped in crimson silk with gold edging; "
        "a black two-tiered ikseongwan cap with two pairs of upright wing-like rear tabs (large and small), wrapped in black gauze; "
        "black leather ankle boots (mokhwa) with a slightly pointed toe; he stands calmly in a Joseon palace hall, "
        "dark red-brown timber columns and restrained teal-green and cinnabar dancheong behind him, warm side light, 85mm lens, "
        "photorealistic, authentic Korean royal attire; not a Chinese emperor, no yellow robe, no mandarin collar, no queue."
    ),
    negative_keywords=[
        "yellow dragon robe", "yellow imperial robe", "Qing dynasty dragon robe", "mandarin collar",
        "braided queue hairstyle", "shaved forehead", "Qing court hat with peacock feather", "horse-hoof cuffs",
        "Ming emperor crown with hanging beads", "twelve-emblem imperial robe", "Japanese sokutai", "kanmuri",
        "kimono", "hanfu", "Chinese emperor", "western military uniform"
    ],
    facts=[
        "곤룡포는 왕이 집무할 때 입던 상복으로 익선관·옥대·화와 한 벌을 이룬다.",
        "1444년(세종 26) 명에서 익선관·포복·옥대·조록피화를 받아 제도화되었고, 1449년(세종 31) 무렵 왕은 오조룡보를 입게 되었다.",
        "왕의 곤룡포는 대홍색에 금사 오조원룡보를 가슴·등·양어깨에 붙였고, 왕세자는 흑색에 사조원룡보, 왕세손은 삼조방룡보를 가슴과 등에만 달았다.",
        "익선관은 모체가 2단으로 되어 있고 뒤에 양 대각과 양 소각이 위를 향해 붙는다.",
        "왕의 옥대는 옥에 용무늬를 조각해 대홍색 단으로 싸고 금으로 다섯 선을 그렸으며, 화는 흑궤자피로 만들었다.",
        "1897년 대한제국 선포 뒤 황제는 황색 곤룡포(황룡포)를 입었다."
    ],
    sources=[
        S["ency_gonryongpo"], S["folk_gonryongpo"], S["ency_sangbok"], S["ency_wangbok"],
        S["ency_gonryongbo"], S["gogung_ikseongwan"], S["ency_ikseongwan_gohjong"], S["folk_ikseongwan"],
        S["ency_mokhwa"], S["ency_hwa"]
    ]
))

items.append(item(
    id="joseon_man_gwanbok",
    name_ko="관복(단령·사모)",
    name_en="Gwanbok (Joseon official's dallyeong robe and samo hat)",
    romanization="Gwanbok / Dallyeong",
    category="men",
    era="조선",
    context="나라가 정한 벼슬아치의 정복. 상복·공복에는 단령포·품대·화를 신고, 공복에는 복두, 상복에는 사모를 썼다.",
    structure=[
        "단령포는 둥근 깃의 포이며 품대를 띠고 화를 신는다.",
        "상복에는 사모를 쓰고 흉배를 달며 홀은 들지 않는다.",
        "공복 색은 『경국대전』에 1품~정3품 홍포, 종3품~6품 청포, 7~9품 녹포로 정해졌다.",
        "영조대에는 3품 이상 담홍포·3품 이하 홍포로 바뀌었고 1785년에는 3품 이하가 청록색이 되었다.",
        "흉배 제도는 1454년(단종 2) 처음 정해졌다."
    ],
    key_details=[
        "round-collared dallyeong robe", "square rank badge on chest",
        "rank belt with plaques", "black samo with two horizontal wing tabs", "black boots", "hol tablet for court dress"
    ],
    color_palette=["현록색·홍색·청색 단령", "흑사모", "흉배 금사"],
    prompt_block_en=(
        "Korean Joseon dynasty civil official in gwanbok: a round-collared dallyeong robe in hyeonrok green "
        "(or crimson for a high rank), a square rank badge on the chest, a study belt with rank plaques, "
        "a black samo hat with two flat horizontal wing tabs spreading from the back, black boots, holding a hol tablet; "
        "standing in a palace courtyard, formal upright posture, soft daylight, authentic Korean Joseon official attire."
    ),
    negative_keywords=[
        "Ming official", "Chinese mandarin square", "Qing hat with feather", "kimono", "hanfu",
        "western suit", "glasses"
    ],
    facts=[
        "상복과 공복은 단령포를 입고 품대를 띠며 화를 신는다. 공복에는 복두, 상복에는 사모를 썼다.",
        "『경국대전』의 공복 색은 1품~정3품 홍포, 종3품~6품 청포, 7~9품 녹포였다.",
        "흉배 제도는 1454년(단종 2) 처음 정해졌다."
    ],
    sources=[S["ency_gwanbok"], S["ency_samo"]]
))

items.append(item(
    id="joseon_man_durumagi",
    name_ko="두루마기",
    name_en="Durumagi (Korean overcoat)",
    romanization="Durumagi",
    category="men",
    era="조선 말기~현대",
    context="도포·창의가 폐지된 뒤 남녀 모두 예의를 갖출 때 입은 포제. 오늘날 한복의 대표 겉옷.",
    structure=[
        "곧은 깃(직령)이 교차하는 교임형이며 소매는 좁다.",
        "양옆에 무를 달아 옆을 막고 길이는 발목에서 20~25cm 위까지 온다.",
        "고름으로 여미며 한자로 주의(周衣)라고 쓴다.",
        "1884년 의제개혁으로 좁은 소매가 일반화되고 1895년 을미개혁으로 관민 모두 흑색 두루마기를 입게 되었다.",
        "남녀 모두 입는 예복·방한복이다."
    ],
    key_details=[
        "straight-collared cross wrap", "narrow sleeves", "side gussets",
        "ankle-length hem", "long goreum tie", "white collar band"
    ],
    color_palette=["흰색·옥색·회색·먹색", "남색", "흰 동정"],
    prompt_block_en=(
        "Korean Joseon late dynasty / early modern man wearing a durumagi overcoat: a straight-collared wrap overcoat "
        "with narrow sleeves, side gussets, an ankle-length hem and a long goreum tie, in white, pale celadon or charcoal; "
        "white beoseon and taesahye shoes; black gat over a manggeon; standing in a quiet hanok alley at the gate, "
        "soft overcast light, calm vintage mood, authentic Korean hanbok."
    ),
    negative_keywords=["kimono", "haori", "wide obi", "hanfu", "Chinese changshan", "Mandarin collar", "frog buttons down the center"],
    facts=[
        "두루마기는 직령교임식이며 양옆에 무를 달아 옆을 막고 길이는 발목에서 20~25cm 정도 위다.",
        "1884년 의제개혁으로 좁은 소매가 일반화되었고 1895년 을미개혁으로 관민이 흑색 두루마기를 입게 되었다.",
        "남녀 모두 예의를 갖출 때 입는 기본 포이며 방한용으로도 쓰였다."
    ],
    sources=[S["ency_durumagi"], S["kculture_hanbok"]]
))

# ---------------------------------------------------------------- hair & accessories
items.append(item(
    id="joseon_hair_jjokmeori_binyeo",
    name_ko="쪽머리·비녀",
    name_en="Jjokmeori chignon and binyeo hairpin",
    romanization="Jjokmeori / Binyeo",
    category="head",
    era="조선 후기(영조 32년 1756 가체금지령 이후 정착)",
    context="조선 여성의 기본 머리매무새. 영조가 사치스러운 가체를 금하고 쪽진 머리를 장려하면서 비녀 사용이 일반화되었다.",
    structure=[
        "쪽머리: 머리를 가르마 타서 뒤통수에 낮게 모아 쪽을 짓는다.",
        "쪽 위치는 조선 말엽에 내려와 저고리 위에 오다가 개화기에 다시 뒤통수로 올라갔다.",
        "비녀: 긴 몸체와 장식 머리(잠두)로 구성. 용잠·봉잠·매죽잠·민잠·말뚝잠 등이 있다.",
        "비녀는 혼인한 여성의 표시였으며 머리를 고정하는 실용과 장식의 기능을 겸했다.",
        "쪽댕기(쪽을 틀 때 쓰는 헝겊)를 함께한다."
    ],
    key_details=[
        "smoothly parted hair drawn into a low chignon at the nape",
        "long binyeo hairpin with a carved plum-branch or simple round head",
        "small jjok-daenggi ribbon", "no loose hair", "minimal visible ornament"
    ],
    color_palette=["흑발", "은·옥·산호·비취 비녀", "홍색·자주색 댕기"],
    prompt_block_en=(
        "Three-quarter back view portrait of a Korean Joseon dynasty woman's jjokmeori hairstyle: smoothly parted hair "
        "drawn into a neat low chignon at the nape, secured with a long binyeo hairpin whose decorative head is carved as "
        "a plum branch, a butterfly or a simple round knob; a small jjok-daenggi ribbon; optionally a cheopji ornament at the center parting; "
        "no loose strands, no elaborate gold crown; wearing a short jeogori with white dongjeong, soft natural light, "
        "authentic Korean Joseon beauty."
    ),
    negative_keywords=[
        "geisha hairstyle", "elaborate kanzashi", "loose long hair", "tall Chinese hair crown",
        "hair sticks with long tassels", "modern perm", "hanfu hair ornaments"
    ],
    facts=[
        "영조 32년(1756) 가체 금지령으로 쪽진 머리를 장려하고 가체 대용으로 족두리를 쓰게 했다.",
        "쪽진머리는 쪽이 뒤통수에 있다가 점차 내려와 말엽에는 저고리 위에 오다가 개화기에 다시 올라갔다.",
        "비녀는 긴 몸체와 머리 부분으로 이루어지며 용잠·봉잠·매죽잠·민잠·말뚝잠 등이 있다."
    ],
    sources=[S["kh_mori"], S["ency_susik"]]
))

items.append(item(
    id="joseon_jokduri",
    name_ko="족두리",
    name_en="Jokduri (Joseon woman's ceremonial crown)",
    romanization="Jokduri",
    category="head",
    era="조선(1756 가체금지령 이후 정착)",
    context="예복에 갖추어 쓰는 작은 관모. 원삼·활옷에 맞추어 신부가 쓰며 오늘날 전통 혼례에도 이어진다.",
    structure=[
        "비단 여섯 쪽(사대엽·삼소엽)에 정수리 원심을 더해 7쪽으로 둘레를 만든다.",
        "속은 솜을 넣은 솜족두리, 대나무·종이 틀을 넣은 각족두리로 나뉜다.",
        "장식이 없는 민족두리와 옥·진주·산호·밀화 등으로 꾸민 꾸민족두리가 있다.",
        "흑색 비단이 대표적이며 보이지 않게 비녀로 고정한다."
    ],
    key_details=[
        "small black silk crown of seven curved panels", "round top piece",
        "softly padded", "optional jade, pearl and coral bead ornaments", "worn atop a low chignon"
    ],
    color_palette=["흑색 비단", "옥·진주·산호·밀화 장식", "홍색 안감"],
    prompt_block_en=(
        "Korean Joseon dynasty woman wearing a jokduri: a small black silk ceremonial crown built from seven curved panels "
        "with a round top piece, softly padded and optionally decorated with small jade, pearl, coral or amber beads; "
        "worn atop a low chignon fixed with a binyeo hairpin; paired with a wonsam or hwarot wedding robe; "
        "portrait lighting, calm dignified expression, authentic Korean Joseon bridal attire."
    ),
    negative_keywords=[
        "geisha kanzashi", "tall Chinese phoenix crown", "veil", "western tiara", "flower crown",
        "kimono hair ornaments", "hanging beaded crown"
    ],
    facts=[
        "족두리는 1756년(영조 32) 가체 금지령 이후 여성의 예관으로 정착했다.",
        "사대엽·삼소엽·일정심으로 이루어진 7쪽 구조이며 흑색 비단을 사용한다.",
        "꾸민족두리는 옥·진주·산호·밀화 등으로 장식하고 민족두리는 장식이 없다."
    ],
    sources=[S["folk_jokduri"], S["history_gungnyeo"]]
))

items.append(item(
    id="joseon_hwagwan",
    name_ko="화관(花冠)",
    name_en="Hwagwan (Joseon woman's flower crown)",
    romanization="Hwagwan",
    category="head",
    era="조선 후기",
    context="가장 화려한 여성 예복용 관모. 가체 금지령 이후 장려되어 일반화되었고 활옷·당의와 함께 썼다.",
    structure=[
        "딱딱한 종이 위에 자주색·검정색 종이를 바르고 가장자리를 금색 종이·금칠·금실로 장식한다.",
        "오색 구슬로 꽃모양을 두르고 떨나비를 단다.",
        "정면에 수자문 옥·비취, 정수리에 백옥 봉황, 산호·비취·마노 등을 꾸민다.",
        "관모라기보다 머리에 얹는 수식에 가깝다."
    ],
    key_details=[
        "flower-shaped crown with colorful glass beads", "paper and silk petals with gold accents",
        "small dangling side ornaments", "worn over hairpins above a low chignon"
    ],
    color_palette=["흑·자주 바탕", "오색 구슬", "금색", "백옥·산호·비취"],
    prompt_block_en=(
        "Korean Joseon dynasty woman wearing a hwagwan: a small ornate ceremonial flower crown made of paper and silk, "
        "ringed with colorful glass-bead flowers, gold accents and tiny dangling ornaments at the sides, sitting over "
        "hairpins above a low chignon; paired with a crimson hwarot or green dangui; festive wedding portrait, "
        "soft warm light, authentic Korean Joseon headdress, not a Chinese phoenix crown."
    ),
    negative_keywords=[
        "Chinese phoenix crown", "geisha kanzashi", "tall crown with hanging beads", "western tiara",
        "large tropical flower crown", "hanfu headdress"
    ],
    facts=[
        "화관은 오색 구슬로 꽃모양을 두르고 떨나비를 달았으며 활옷이나 당의를 입을 때 썼다.",
        "가체 금지령 이후 화관과 족두리 사용을 장려하면서 일반화되었다.",
        "딱딱한 종이 위에 자주색·검정색 종이를 바르고 금색으로 가장자리를 장식했다."
    ],
    sources=[S["kh_mori"], S["history_gungnyeo"]]
))

items.append(item(
    id="joseon_cheopji",
    name_ko="첩지",
    name_en="Cheopji (Joseon court hair ornament)",
    romanization="Cheopji",
    category="head",
    era="조선 후기(영조 때 발제 개혁 이후)",
    context="궁중과 상류 여성이 예장할 때 가리마 위에 얹던 머리장식. 신분에 따라 용·봉·개구리 문양이 달랐다.",
    structure=[
        "길이 5~6.6cm의 작은 장식으로 머리부분과 긴 부분으로 이루어진다.",
        "머리부분은 1cm 정도이며 조각이 되어 있다.",
        "왕비는 용·봉 문양, 내명부·외명부는 개구리 문양을 썼다.",
        "검정·자주·홍색 비단에 붉은 실로 고정해 가리마 위에 올린다."
    ],
    key_details=[
        "small 5-6 cm ornament at the center parting", "carved frog or dragon-phoenix motif",
        "silver, gilt or brass", "fastened over a silk headband on a low chignon"
    ],
    color_palette=["은·도금·놋쇠", "검정·자주·홍색 비단", "옥·비취 장식"],
    prompt_block_en=(
        "Close detail portrait of a Korean Joseon court woman wearing a cheopji: a small 5-6 cm silver or gilt ornament "
        "fastened to the center parting over a silk headband, its carved head shaped as a frog (court lady) or a dragon-phoenix (queen); "
        "smooth low chignon with a binyeo hairpin, short jeogori with white dongjeong, quiet palace interior, soft light, "
        "authentic Korean Joseon ornament."
    ),
    negative_keywords=[
        "geisha kanzashi", "Chinese hairpin with long tassels", "flower crown", "large jeweled tiara",
        "hanfu hair ornament", "modern hair clip"
    ],
    facts=[
        "첩지는 상류계급 여인이 예장할 때와 궁중에서 평상시에 가리마 위에 하는 머리장식이다.",
        "길이는 5~6.6cm이며 용·봉 모양은 왕비용, 개구리 모양은 내명부·외명부용이었다."
    ],
    sources=[S["ency_susik"], S["history_gungnyeo"]]
))

items.append(item(
    id="joseon_queen_daesu_eoyeomeori",
    name_ko="왕비 대수·어여머리 (봉잠·떨잠)",
    name_en="Queen's daesu and eoyeomeori headdress with phoenix and tteoljam pins",
    romanization="Daesu / Eoyeomeori",
    category="head",
    era="조선 후기(17세기 이후)~대한제국기",
    context="왕비가 적의를 입을 때는 대수, 원삼을 입을 때는 어여머리로 머리를 크게 꾸미고 봉잠·떨잠을 꽂았다. 적관이 전란으로 끊기면서 가발(체발)로 만든 머리 장식이 그 자리를 대신했다.",
    structure=[
        "대수는 위가 좁고 아래로 내려갈수록 넓게 퍼지는 삼각형 가발로 어깨까지 펼쳐지고 높이가 20cm를 넘는다.",
        "양 끝에는 봉황을 새긴 비녀(봉잠)를 좌우로 꽂아 팽팽하게 뻗치고, 정수리에는 땋은머리(위체)를 얹는다.",
        "이마 중앙에 진주동곳·용비녀를 꽂고, 앞 중심에 나비 모양 떨잠(선봉잠), 양옆에 둥근 떨잠, 맨 위 중앙에 큰 옥판 장잠을 꽂는다.",
        "떨잠은 옥·금 판에 비취·산호·진주를 물리고 용수철 위에 봉황·나비·국화·매화 모양의 '떨새'를 달아 움직일 때마다 떨린다.",
        "어여머리는 원삼에 맞추어 땋은머리와 가발로 크게 틀어 올린 머리로, 이마 위에 어염족두리를 올리고 떨잠을 앞 중심과 좌우에 꽂는다.",
        "대수 아래에는 옥판을 이어 단 마리삭금댕기를 두르고 여덟 가닥 댕기를 드리운다."
    ],
    key_details=[
        "tall triangular black wig widening toward the shoulders (daesu), over 20 cm high",
        "two white-jade phoenix hairpins projecting sideways at both ends",
        "jade butterfly tteoljam with tiny trembling ornaments at the centre front",
        "two round jade tteoljam at both sides, pearl donggot and dragon hairpin at the forehead",
        "large carved jade plate pin at the crown top",
        "braided topknot wig (wiche), band of linked jade plates and eight hanging silk ribbons behind",
        "no Chinese phoenix crown, no hanging bead crown, no geisha kanzashi"
    ],
    color_palette=["흑발(체발)", "백옥·청옥·비취", "진주·산호", "금·도금", "홍색·청색 댕기"],
    prompt_block_en=(
        "Close-up portrait of a Korean Joseon queen's daesu ceremonial headdress (worn with the jeogui robe): a tall triangular "
        "black wig of braided hair widening toward the shoulders, over 20 cm high, with two white jade phoenix hairpins sticking out "
        "sideways at both ends; a white jade butterfly tteoljam ornament with tiny trembling ornaments at the centre front, two round "
        "jade tteoljam ornaments at each side, a pearl donggot and dragon hairpin at the centre of the forehead, and a large carved "
        "jade plate pin at the very top; a band of linked jade plates and eight hanging silk ribbons at the back; three-quarter view, "
        "soft window light of a Joseon palace hall, 85mm lens, photorealistic, authentic Korean royal headdress; not a Chinese phoenix "
        "crown with dangling beads, not a Japanese geisha kanzashi, not a western tiara."
    ),
    negative_keywords=[
        "Chinese phoenix crown with dangling beads", "Ming empress crown", "geisha kanzashi", "flower kanzashi with long tassels",
        "western tiara", "Japanese kanmuri", "veil", "modern hair", "loose long hair", "hanfu hair ornament"
    ],
    facts=[
        "대수는 왕비가 대례복인 적의를 입을 때 갖추던 머리로, 17세기 이후 체발로 만들었다.",
        "대수는 위가 좁고 아래로 넓어지는 삼각형 모양이며 높이가 20cm가 넘는다.",
        "양 끝에는 봉황을 조각한 옥비녀를 꽂고, 이마에 진주동곳·용비녀·떨잠을 꽂았다.",
        "떨잠은 대수·큰머리·어여머리에 앞 중심과 좌우에 꽂았으며 움직일 때마다 떨리는 떨새를 달았다.",
        "어여머리는 원삼에 맞춘 큰머리로, 왕비는 원삼에 어여머리를 하고 떨잠을 꽂았다."
    ],
    sources=[S["folk_daesu"], S["folk_tteoljam"], S["ency_wangbibok"], S["history_wangbi_honryebok"]]
))

items.append(item(
    id="joseon_norigae",
    name_ko="노리개",
    name_en="Norigae (Joseon tassel pendant)",
    romanization="Norigae",
    category="head",
    era="조선",
    context="저고리 고름이나 치마허리에 다는 대표적인 여성 장신구. 매듭과 술로 장식한다.",
    structure=[
        "저고리 고름이나 치마허리에 걸어 술이 치마 위로 늘어지게 한다.",
        "매듭과 술, 장식판(패물)으로 구성되며 술이 하나면 단작, 셋이면 삼작노리개라 한다.",
        "금·은·보석·비단 등으로 만들고 매미·나비·박쥐·표주박·석류 등 길상 모티프를 쓴다.",
        "나이와 신분에 상관없이 여성들이 두루 찼다."
    ],
    key_details=[
        "silk cord knot (maedeup)", "decorative junction piece in gold, silver, jade or amber",
        "long silk tassel", "single or triple pendant", "butterfly, bat or gourd motifs"
    ],
    color_palette=["금·은·옥", "자주·연두·분홍·남색 매듭실", "오색 술"],
    prompt_block_en=(
        "Close-up of a Korean Joseon woman's norigae pendant hanging from the jeogori goreum or chima waistband: "
        "a hand-tied silk maedeup knot, a small decorative junction piece in gold, silver, jade or amber, and a long silk tassel; "
        "single (danjak) or triple (samjak) pendant with butterfly or gourd motifs; soft silk sheen, shallow depth of field, "
        "warm indoor light, authentic Korean hanbok accessory."
    ),
    negative_keywords=[
        "Chinese jade pendant with long cord", "kimono obidome", "western brooch", "chain necklace",
        "hanfu waist ornament", "keychain"
    ],
    facts=[
        "노리개는 저고리 고름이나 치마허리에 차는 대표적인 장신구로 매듭과 술로 장식한다.",
        "술이 하나면 단작노리개, 셋이면 삼작노리개라 하며 매미·나비·박쥐·표주박 등 길상 모티프를 썼다."
    ],
    sources=[S["kculture_hanbok"], S["ency_susik"]]
))

items.append(item(
    id="joseon_gat_manggeon",
    name_ko="갓(흑립)·망건",
    name_en="Gat (heungnip) and manggeon headband",
    romanization="Gat / Heungnip / Manggeon",
    category="head",
    era="조선",
    context="조선 성인 남자의 대표 관모. 상투 위에 망건을 쓰고 그 위에 갓을 썼다.",
    structure=[
        "갓은 원통형의 모옥(모자집)과 아래가 약간 우긋한 곡선을 이루는 양태(차양), 갓끈으로 구성된다.",
        "모옥은 위보다 아래가 조금 넓고 흑칠이 본색이다.",
        "망건은 상투 머리카락이 흩어지지 않도록 이마에 두르는 띠로 말총이나 인모로 짠다.",
        "망건에는 동곳·풍잠·관자 장식을 단다.",
        "갓 정상에는 정자(옥로 등)를 장식하기도 했다."
    ],
    key_details=[
        "black horsehair hat with cylindrical open-weave crown", "wide brim with a gentle upturn",
        "thin chin cord", "black manggeon headband over a topknot", "donggot pin", "no queue"
    ],
    color_palette=["흑칠·검정 말총", "옥·은 정자", "흰 동정"],
    prompt_block_en=(
        "Korean Joseon dynasty man wearing a black gat (heungnip): a horsehair hat with a cylindrical open-weave crown, "
        "a wide brim that turns gently upward, a thin chin cord and a small jade or wooden finial; underneath, "
        "a black manggeon headband wrapping a neat topknot secured with a donggot pin; wearing a dopo or durumagi with "
        "white dongjeong; close and tied hair, no queue; standing in a hanok courtyard, soft daylight, authentic Korean hanbok."
    ),
    negative_keywords=[
        "samurai topknot", "shaved pate", "Chinese queue", "bamboo conical hat", "cowboy hat",
        "kimono", "hanfu scholar hat", "wide-brimmed fedora"
    ],
    facts=[
        "갓은 모자 부분인 모옥과 차양인 양태, 갓끈으로 이루어지며 흑립이 전형이다.",
        "갓은 상투 튼 머리에 망건과 탕건을 쓰고 그 위에 썼다.",
        "망건은 말총이나 인모로 짜서 상투 머리카락이 흩어지지 않게 했다."
    ],
    sources=[S["ency_gat"], S["joongang_moja"]]
))

items.append(item(
    id="joseon_samo",
    name_ko="사모(紗帽)",
    name_en="Samo (Joseon official's winged cap)",
    romanization="Samo",
    category="head",
    era="조선",
    context="백관이 단령과 함께 쓴 관모. 1418년(태종 18)부터 갓 대신 백관이 사모를 쓰고 등청하게 되었다.",
    structure=[
        "앞이 낮고 뒤가 높은 2층 모체에 양옆으로 날개(각)가 달린다.",
        "대나무를 엮어 모체를 만들고 흑칠한 뒤 흑사포를 발랐다.",
        "초기에는 좁고 긴 연각이었으나 뒤에 수평으로 뻗은 경각이 되었다.",
        "조선 후기에는 각의 폭이 넓어지고 말기에는 짧아지며 앞으로 굽는다.",
        "혼례 때 서민 신랑도 사모관대를 입을 수 있었다."
    ],
    key_details=[
        "two-tiered black cap, front lower and back higher", "two flat horizontal wing tabs",
        "black gauze surface", "worn with round-collared dallyeong", "front three-quarter view"
    ],
    color_palette=["흑칠·흑사포", "단령 현록·홍색", "품대"],
    prompt_block_en=(
        "Korean Joseon dynasty official wearing a black samo: a two-tiered rounded horsehair cap, the front lower and "
        "the back higher, with two flat horizontal wing tabs spreading from the back; a fine black gauze texture; "
        "worn with a round-collared dallyeong robe, rank belt and black boots; front three-quarter view, "
        "formal posture in a palace courtyard, soft daylight, authentic Korean Joseon official attire."
    ),
    negative_keywords=[
        "Ming official winged hat", "Chinese futou", "Qing hat with feather", "Japanese kanmuri",
        "kimono", "top hat", "bicorne"
    ],
    facts=[
        "사모는 앞이 낮고 뒤가 높은 2층 모체에 양옆으로 날개가 달린 관모이다.",
        "1417년(태종 17) 12월 예조와 의례상정소의 상계로 이듬해(1418, 태종 18) 정월 초1일부터 백관이 갓 대신 사모를 쓰게 되었다.",
        "혼인 때에는 신분을 넘는 복식이 허용되어 서민 신랑도 사모관대를 입었다."
    ],
    sources=[S["ency_samo"], S["ency_moja"], S["ency_samo_entry"], S["sillok_samo"]]
))

items.append(item(
    id="joseon_jeongjagwan",
    name_ko="정자관(程子冠)",
    name_en="Jeongjagwan (Joseon scholar's indoor cap)",
    romanization="Jeongjagwan",
    category="head",
    era="조선 중기~말기",
    context="사대부와 유생이 집안에서 도포·창의와 함께 쓴 관. 말총으로 짠 산 모양의 관모이다.",
    structure=[
        "말총을 짜서 만들며 산(山)자 모양의 봉우리가 단층·이층·삼층으로 겹쳐 올라간다.",
        "위쪽이 트여 있으며 층이 많을수록 격식이 높다.",
        "상투에 망건을 두르고 탕건을 쓴 위에 쓴다.",
        "송나라 정호·정이 형제에게서 명칭이 유래했으나 조선 특유의 관으로 정착했다."
    ],
    key_details=[
        "horsehair indoor cap", "layered mountain-shaped ridges, open top", "two or three tiers",
        "worn over a low tanggeon cap", "worn with dopo in a sarangchae"
    ],
    color_palette=["검정·흑갈색 말총", "백색·옥색 도포", "흰 동정"],
    prompt_block_en=(
        "Korean Joseon dynasty scholar wearing a jeongjagwan: a horsehair indoor cap shaped like a layered mountain, "
        "open at the top and rising in two or three tiers above a low tanggeon cap; he wears a dopo robe with a white collar band "
        "and sits reading on the wooden floor of a hanok sarangchae beside a paper lattice door; soft morning light, "
        "quiet thoughtful atmosphere, authentic Korean Joseon scholar."
    ),
    negative_keywords=[
        "bamboo conical hat", "wide-brimmed hat", "Chinese scholar cap with wings", "Japanese eboshi",
        "kimono", "turban", "modern baseball cap", "glasses"
    ],
    facts=[
        "정자관은 사대부와 유생이 집안에서 도포·창의와 함께 쓰던 말총 관모이다.",
        "산(山)자 모양의 단수가 단층·이층·삼층으로 겹쳐 올라가며 위가 트여 있다.",
        "망건을 쓰고 탕건을 쓴 위에 착용했다."
    ],
    sources=[S["joongang_moja"], S["ency_moja"]]
))

# ---------------------------------------------------------------- items
items.append(item(
    id="joseon_kkotshin",
    name_ko="꽃신(당혜·운혜·수혜)",
    name_en="Kkotshin (Joseon embroidered silk shoes)",
    romanization="Kkotshin / Danghye / Unhye",
    category="item",
    era="조선",
    context="조선시대 젊은 여성과 상류층이 신던 고운 비단신. 혼례·잔치에 신었고 운혜는 신부의 혼례 신으로 자리 잡았다.",
    structure=[
        "신목이 없는 혜(鞋)의 일종으로 비단으로 만든 마른신이다.",
        "앞코와 뒤축에 무늬를 넣는데 당혜는 당초문, 운혜는 구름문, 수혜는 자수를 놓았다.",
        "앞코가 날렵하게 뻗어 제비부리처럼 생겼다.",
        "매화·대나무·나비 등을 색실로 수놓고 신코를 색으로 장식한다.",
        "좌우 구분이 없다."
    ],
    key_details=[
        "low-cut heel-less silk shoe", "upturned pointed toe", "embroidered plum blossom, bamboo or butterfly",
        "seam from heel to toe peak", "worn with white beoseon"
    ],
    color_palette=["홍색·청색·연두 비단", "금실·오색 자수", "흰 버선"],
    prompt_block_en=(
        "Korean Joseon dynasty kkotshin silk shoes: low-cut, heel-less silk shoes with an upturned pointed toe, "
        "embroidered with plum blossom, bamboo or butterfly motifs in colored thread, with a curved seam running from the heel "
        "to the peaked toe; a pair resting on a wooden floor beside the hem of a hanbok skirt and white beoseon; "
        "soft warm light, fine silk texture, authentic Korean traditional footwear."
    ),
    negative_keywords=[
        "kimono geta", "zori sandals", "Chinese lotus shoes", "bound feet", "high heel", "boots",
        "modern sneakers", "wrapped cloth shoes"
    ],
    facts=[
        "꽃신은 신목이 짧은 비단신으로 당혜·운혜·수혜 등을 통칭한다.",
        "당혜는 앞코와 뒤축에 당초문, 운혜는 구름문을 넣었고 운혜는 신부의 혼례 신으로 자리 잡았다.",
        "수를 놓은 꽃신은 혼례식이나 큰 잔치에서 착용했다."
    ],
    sources=[S["folk_kkotshin"], S["nfm_kkotshin"], S["nfm_kbox"]]
))

items.append(item(
    id="joseon_taesahye",
    name_ko="태사혜",
    name_en="Taesahye (Joseon man's low shoes)",
    romanization="Taesahye",
    category="item",
    era="조선",
    context="울을 헝겊이나 가죽으로 만든 남자용 신. 사대부·양반계급의 나이 많은 사람이 평상시에 신었다.",
    structure=[
        "울을 헝겊이나 가죽으로 하고 코와 뒤에 흰 줄무늬(선문)를 새긴다.",
        "발목이 낮은 마른신 형태이며 코가 둥글게 올라간다.",
        "고종이 착용한 태사혜 한 켤레가 국립중앙박물관에 소장되어 있다.",
        "흰 버선과 함께 신는다."
    ],
    key_details=[
        "low leather or fabric shoe", "rounded upturned toe", "white line trim at toe and heel seam",
        "worn with white beoseon and durumagi"
    ],
    color_palette=["검정·먹색 가죽", "흰 선문", "흰 버선"],
    prompt_block_en=(
        "Korean Joseon dynasty man's taesahye shoes: low leather or fabric shoes with a rounded upturned toe "
        "and fine white line trim at the toe and heel seam, a pair placed on a wooden toenmaru beside white beoseon "
        "and the hem of a durumagi; soft natural light, quiet hanok setting, authentic Korean traditional footwear."
    ),
    negative_keywords=[
        "kimono geta", "zori", "Chinese cloth shoes", "modern leather dress shoes", "cowboy boots",
        "sandals", "Tabbi socks"
    ],
    facts=[
        "태사혜는 울을 헝겊이나 가죽으로 하고 코와 뒤에 흰 줄무늬를 새긴 남자용 신이다.",
        "흔히 사대부나 양반계급의 나이 많은 사람이 평상시에 신었다.",
        "국립중앙박물관에 고종이 착용했다는 태사혜 한 켤레가 소장되어 있다."
    ],
    sources=[S["ency_taesahye"], S["nfm_kbox"]]
))

items.append(item(
    id="joseon_beoseon",
    name_ko="버선",
    name_en="Beoseon (Korean traditional socks)",
    romanization="Beoseon",
    category="item",
    era="삼국시대~현대",
    context="발을 따뜻하게 하고 맵시를 내기 위해 천으로 만드는 족의. 조선시대에는 특별한 경우를 빼고 흰색 포 버선을 신었다.",
    structure=[
        "수눅·코·회목·부리·목·볼의 부위 명칭이 있다.",
        "코가 앞으로 툭 튀어나와 한복 신발의 곡선과 어울린다.",
        "솜버선·겹버선·홑버선·누비버선·타래버선으로 나뉜다.",
        "조선시대에는 왕의 면복에 적색 버선, 왕비 적의에 청색 버선을 신었고 그 외에는 흰색 포 버선을 신었다."
    ],
    key_details=[
        "white cotton sock", "curved heel seam", "pointed slightly upturned toe",
        "ankle-height cuff", "worn with kkotshin or taesahye"
    ],
    color_palette=["흰색", "면·모시", "왕실 적색·청색 버선"],
    prompt_block_en=(
        "Korean traditional white beoseon socks: cotton socks with a curved heel seam and a pointed slightly upturned toe, "
        "ankle-height cuff, neatly folded and resting on hanji paper beside kkotshin shoes; or close-up of feet in white beoseon "
        "stepping onto a wooden toenmaru floor; soft natural light, clean quiet hanok interior, authentic Korean detail."
    ),
    negative_keywords=[
        "tabi socks with split toe", "western socks", "stockings", "bare feet with sandals",
        "modern sneakers", "slippers"
    ],
    facts=[
        "버선은 족의(足衣)라 하며 천으로 만들어 신었다.",
        "조선시대에는 특별한 경우가 아니면 계급에 상관없이 흰색 포 버선을 신었다.",
        "왕의 면복에는 적색 버선, 왕비의 적의에는 청색 버선을 신었다."
    ],
    sources=[S["ency_beoseon"]]
))

items.append(item(
    id="joseon_buchae",
    name_ko="부채(방구부채·접부채)",
    name_en="Buchae (Korean fan: round banguseon and folding jeopseon)",
    romanization="Buchae / Banguseon / Jeopseon",
    category="item",
    era="고려~조선",
    context="부치는 채라는 뜻. 방구부채(단선·원선)와 접부채(접선)로 크게 나뉘며 혼례 때 얼굴을 가리는 데도 쓰였다.",
    structure=[
        "방구부채: 대오리 살에 종이·비단을 붙인 둥근 부채.",
        "접부채: 부챗살에 종이를 붙여 접었다 펼 수 있는 휴대용 부채.",
        "선추(부채에 매는 장식)를 달기도 한다.",
        "혼례 때 신랑은 청색, 신부는 홍색 부채로 얼굴 하반부를 가렸다.",
        "남자는 외출 시 접부채, 집안에서는 방구부채를 쓰는 풍속이 있었다."
    ],
    key_details=[
        "bamboo ribs with hanji paper", "ink painting of orchids or bamboo", "silk loop tassel",
        "round fan or folding fan", "held in a scholar's hand or covering the lower face of a bride"
    ],
    color_palette=["흰 종이·부들빛", "먹 그림", "홍색·청색 혼례 부채", "자색 선추"],
    prompt_block_en=(
        "Korean Joseon dynasty fan: a folding jeopseon made of bamboo ribs and hanji paper painted with ink orchids and bamboo, "
        "with a silk loop tassel; or a round banguseon; held in a scholar's hand beside a dopo sleeve, or a red silk wedding fan "
        "embroidered with peonies covering the lower half of a bride's face; soft natural light, delicate paper texture, "
        "authentic Korean object, not a Japanese sensu or Chinese silk fan."
    ),
    negative_keywords=[
        "Japanese sensu fan", "Chinese silk fan with long tassel", "feather fan", "paper umbrella",
        "modern electric fan", "lace fan"
    ],
    facts=[
        "부채는 방구부채(단선·원선)와 접부채(접선)로 크게 나뉜다.",
        "혼례 때 신랑은 청색, 신부는 홍색 부채를 사용해 얼굴 아래를 가렸다.",
        "남자가 외출할 때는 접부채를, 방구부채는 집안에서 사용했다."
    ],
    sources=[S["ency_buchae"], S["ency_honsseon"]]
))

items.append(item(
    id="joseon_eobo_eochaek",
    name_ko="어보·어책 (왕실 의례용 인장·책문)",
    name_en="Eobo royal seal and eochaek investiture book",
    romanization="Eobo / Eochaek",
    category="item",
    era="조선~대한제국기 (1420~1910년 유물)",
    context="왕·왕비·세자의 책봉과 시호·존호 의례 때 만든 의례용 인장(어보)과 그 내용을 적은 책(어책). 종묘에 신주와 함께 봉안했고, '조선왕실 어보와 어책'은 2017년 유네스코 세계기록유산에 등재되었다.",
    structure=[
        "어보는 육면체 인판 위에 손잡이(뉴)를 얹은 인장이다. 손잡이는 용(용뉴)·거북(귀뉴)·막대(직뉴) 모양이 있다.",
        "재료는 금·도금·옥·은이며 가로세로가 같다. 밑면에는 구첩전(九疊篆) 보문을 새기고, 손잡이에 영자·방울·술로 된 보수를 단다.",
        "어책은 금동·옥·대나무·비단 등에 책봉·시호·존호의 문구를 새겨 엮은 책으로 옥책·죽책·금책이 있다.",
        "왕이 즉위하면 왕비도 금보·옥책·교명을 받았고, 왕세자는 옥인·죽책·교명을 받았다.",
        "국새와 달리 어보는 의례 때만 쓰는 인장이다. 2023년 보물 '조선왕조 어보·어책·교명'은 어보 312과·어책 288첩·교명 28축이다."
    ],
    key_details=[
        "square gold or jade seal topped with a carved dragon, tortoise or bar-shaped knob",
        "seal face carved in intricate nine-fold seal script",
        "red silk cord with amber beads and tassel (bosu)",
        "bound jade tablets or bamboo slips inscribed in gold, tied with silk cord",
        "ornate red lacquer box lined with brocade",
        "royal investiture ceremony objects of the Joseon court"
    ],
    color_palette=["금·도금", "청옥·백옥", "주칠 어보함", "홍색 보수·술", "금니 명문"],
    prompt_block_en=(
        "Museum-quality still life of Joseon royal ceremonial objects on a dark polished wooden table, soft directional light: "
        "a square gold royal seal (eobo) topped with a finely carved tortoise-shaped knob, its face engraved in intricate seal script, "
        "tied with a red silk cord with amber beads and a tassel; beside it a bound investiture book (okchaek) of thin jade tablets "
        "inscribed with fine gold seal-script characters and tied with a red silk cord, resting on yellow silk inside an open red lacquer box; "
        "a folded brocade wrapper behind them; shallow depth of field, 85mm lens, photorealistic, authentic Korean royal objects; "
        "no Chinese imperial jade seal, no Western wax seal, no modern rubber stamp, no English text."
    ),
    negative_keywords=[
        "Chinese imperial jade seal with dragon", "Western wax seal", "rubber stamp", "modern office desk", "Japanese hanko",
        "western crown", "English text", "mandarin court", "Forbidden City", "golden throne"
    ],
    facts=[
        "어보는 왕실 의례를 위해 만든 인장으로, 손잡이·인판·보수로 이루어지고 금·옥·은 등으로 만들었다.",
        "어보와 어책은 왕세자·왕비 책봉, 즉위, 시호·존호 의례 때 제작해 종묘에 신주와 함께 봉안했다.",
        "어책은 옥·죽·금동·비단 등에 책봉·시호·존호의 내용을 새겨 엮은 책이다.",
        "조선왕실 어보와 어책은 2017년 유네스코 세계기록유산에 등재되었고, 2023년 보물로 지정된 어보·어책·교명은 어보 312과·어책 288첩·교명 28축이다."
    ],
    sources=[S["gogung_eobo"], S["kmowkc_eobo"], S["heritage_eobo"]]
))

items.append(item(
    id="joseon_royal_palanquin",
    name_ko="왕실 가마 — 연(輦)·가마",
    name_en="Royal palanquin (yeon) of the Joseon court",
    romanization="Yeon / Gama",
    category="item",
    era="조선 (세종대 여연 제도)~대한제국기",
    context="왕·왕비·세자·세자빈이 궁궐 밖 의례 행차에 타던 가마. 대연·소연·소여가 있었고, 왕비와 세자도 연을 탈 수 있었지만 대군·공주·옹주는 탈 수 없었다.",
    structure=[
        "지붕·몸체·가마채로 이루어지고 집(가옥) 모양을 본떴다. 네 모서리에 둥근 기둥, 그 사이에 각기둥을 세우고 아랫부분에 난간을 두른다.",
        "몸체에 주칠을 하고, 바깥에는 황금으로 구름 속 용, 안에는 구름 속 봉황을 그리며 난간에는 백택·기린 같은 상상의 동물을 그린다.",
        "지붕은 아청색 저사로 덮고 안은 녹색, 처마에는 금과 주홍 장식, 꼭대기에는 도금한 호로병 모양 꼭대기를 얹는다.",
        "사면에 주렴과 아청색 휘장을 드리우고, 네 모서리 봉황 장식에 술(유소)을 내린다. 가마채 양 끝에는 도금한 용머리 장식을 끼운다.",
        "국립고궁박물관에 소장된 연은 나무와 비단으로 140×140×260cm, 가마채는 600cm이다.",
        "궁궐 안 짧은 거리에는 지붕과 벽이 없는 여(輿)를 타고, 공주·옹주는 휘장이 넓은 덩(德應)을 탔다."
    ],
    key_details=[
        "house-shaped palanquin with a red-lacquered body and vermilion pillars",
        "golden dragons among clouds on the outside, phoenixes inside",
        "dark indigo silk canopy roof with green lining and gilded gourd-shaped finial",
        "gold-and-cinnabar eave decoration and hanging tassels at the four phoenix corners",
        "beaded curtain and indigo curtains on all four sides",
        "long carrying poles with gilded dragon-head ends",
        "carried by bearers in Joseon court livery in a palace procession"
    ],
    color_palette=["주칠(붉은 옻칠)", "주홍·황금 장식", "아청색 지붕·휘장", "녹색 안감", "도금 용머리"],
    prompt_block_en=(
        "A Joseon royal palanquin (yeon) in a palace procession: a house-shaped palanquin with a red-lacquered body, vermilion pillars "
        "at the four corners and a low railing, painted outside with golden dragons among clouds and inside with phoenixes, a dark indigo "
        "silk canopy roof with green lining and a gilded gourd-shaped finial, upturned eaves with gold-and-cinnabar ornament and "
        "hanging tassels at the four corners, beaded curtains and indigo side curtains, long carrying poles ending in gilded dragon-head "
        "finials; carried by bearers in Joseon court livery across the stone courtyard of a Joseon palace, grey-tiled gate and "
        "restrained teal-green and cinnabar dancheong behind; soft late afternoon light, cinematic 16:9, photorealistic, authentic "
        "Korean royal procession; no Chinese sedan chair, no Japanese norimono, no wheels, no yellow glazed roof."
    ),
    negative_keywords=[
        "Chinese sedan chair", "Japanese norimono", "kago", "rickshaw", "western royal carriage", "wheels",
        "golden yellow imperial roof", "Forbidden City", "red lanterns everywhere", "kimono", "hanfu", "tourists"
    ],
    facts=[
        "연은 왕이 거둥할 때 타던 가마로, 조선시대에는 대연·소연·소여와 왕비의 대연·소연, 세자의 연이 있었다.",
        "연은 주칠을 하고 황금으로 구름 속 용·봉을 그렸으며, 사면에 주렴과 휘장을 드리우고 가마채 끝에 도금한 용머리를 달았다.",
        "대군·왕자·공주·옹주는 연을 탈 수 없었고, 왕과 왕비·세자·세자빈만 탈 수 있었다.",
        "궁궐 안에서는 지붕 없는 여(輿)를, 공주·옹주는 휘장이 넓은 덩(德應)을 탔다."
    ],
    sources=[S["ency_yeon"], S["sillokwiki_yeon"], S["khs_blog_royal_palanquin"]]
))

items.extend(V03_ITEMS)  # v0.3: everyday, official, military, regional, children, seasonal variants & props

catalog = {
    "meta": {
        "name": "hanbok-prompt-kit",
        "version": "0.3.0",
        "language": ["ko", "en"],
        "updated": "2026-12-26",
        "author": "yeonseo (연서AI스튜디오)",
        "handle": "@yeonseo-studio",
        "url": "https://github.com/yeonseo-studio/hanbok-prompt-kit",
        "license": "MIT",
        "description": (
            "Lightweight open-source prompt catalog for Korean hanbok in AI image and video generation. "
            "63 verified entries covering periods, women's and men's dress, Joseon royal court, everyday and "
            "children's dress, court ladies and eunuchs, military and police uniforms, magistrates, gisaeng, "
            "commoners, Jeju garot, jeogori and chima variants, men's sapok baji, magoja and vest, winter "
            "accessories, coins, passes, pouches and everyday props."
        ),
        "count": len(items),
        "schema": {
            "id": "unique snake_case identifier",
            "name_ko": "Korean name",
            "name_en": "English name",
            "romanization": "Revised Romanization",
            "category": "period | women | men | child | folk | head | winter | item",
            "era": "historical period",
            "context": "who wore it and when",
            "structure": "verified construction notes (Korean)",
            "key_details": "short English visual anchors for prompts",
            "color_palette": "recommended colors",
            "prompt_block_en": "ready-to-paste English prompt block",
            "negative_keywords": "item-specific negative keywords",
            "facts": "verified fact notes (Korean)",
            "sources": "source URLs"
        }
    },
    "global_anchor": GLOBAL_ANCHOR,
    "items": items,
}

out = ROOT / "data" / "catalog.json"
out.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"wrote {out} with {len(items)} items")
