# Lifecycle & Footwear · 생애주기 한복과 신발·덧신 (v0.3.1)

> **Life-stage hanbok and footwear for AI prompts** — a bilingual male/female table from first birthday (돌복) to mourning (상례), plus Korean shoes and sockwear (꽃신·태사혜·흑목화·짚신·미투리·나막신·버선·누비버선·타래버선) with compact English prompt tokens and strict negatives.
> 조선 사람의 옷차림은 **나이와 의례 단계**에 따라 머리·관모·겉옷·신발이 한 세트로 바뀝니다. "a Korean family"만 쓰면 아기에게 갓을 씌우거나, 처녀에게 비녀를 꽂거나, 신부에게 활옷 대신 기모노를 입히는 식으로 섞입니다. 아래 표로 **단계별 세트**를 먼저 고정하세요.
> (원문·사진 복제 0건. 출처·공공누리 메모는 [`SOURCES.md`](../SOURCES.md) 2-D장. 구조 용어는 [`hanbok-anatomy.md`](hanbok-anatomy.md), 신분은 [`rank-and-class.md`](rank-and-class.md), 신발 혼동은 [`anti-confusion-negative.md`](anti-confusion-negative.md)와 함께 쓰세요.)

---

## 1. 한눈에 보는 남녀 생애주기 한복 (Life-stage Hanbok — male & female)

| 단계 | 남성 (Male) | 여성 (Female) | 영문 핵심 키워드 (compact EN tokens) | 핵심 구분 |
|---|---|---|---|---|
| **아기·돌복** (First birthday) | 색동저고리·**풍차바지**·조끼·색동마고자·오방장 두루마기, **복건**, **타래버선**, **태사혜** | **다홍 치마**·색동저고리·당의, **굴레**, **조바위**, **운혜**, **타래버선** | `saekdong striped sleeves, dolbok, doltti sash, bokgeon boy's hood, gulle girl's hood, taerae beoseon, five-direction colors` | **오방색 색동 소매 + 돌띠 + 복건/굴레 + 타래버선** |
| **유년·어린아이** (Childhood) | 땋은머리(총각머리) 시작, 복건·굴레, 색동·풍차바지, 무명 두루마기 | **종종머리** + **배씨댕기**, 말뚝댕기·어린이 도투락댕기, 색동·다홍 치마 | `girl's jjongjjong braids, baessi daenggi headpiece, malttuk daenggi, cotton hanbok, barefoot beoseon` | 3~4세 바둑머리 뒤 **종종머리**; 비녀·갓 없음 |
| **미혼 — 처녀·총각** (Unmarried) | **관례** 전: 땋은머리 + **검은 제비부리댕기**(장식 없는 포백). 관례(15세 이후) 후: 상투+망건, **초립**→흑립, 도포·두루마기 | **한 가닥 땋은머리 + 붉은 제비부리댕기**(비단·금박·옥판). 예복 시 **새앙머리**. **계례**(15세) 후 쪽+비녀 | `unmarried Joseon maiden, single long braid, red swallow-tail daenggi, silk jeogori and chima; unmarried youth, black cloth daenggi, braided hair` | **처녀=붉은 댕기 / 총각=검은 댕기**, 비녀·갓 없음 |
| **혼례** (Wedding) | **사모관대**: 사모·**청색 단령**(쌍학흉배)·각대·**목화**, 손에 **차선(네모 부채)**. 예식 후 **관대벗김**: 복건+초립+청도포 | **활옷**(다홍 비단·수·색동 소매·흰 한삼·대대) 또는 **초록 원삼**(민간은 색동 소매, 금박 없음), **족두리/화관**, **도투락댕기·앞댕기**, **운혜**, 연지곤지, 속에 녹의홍상 | `samogwandae groom, blue dallyeong with twin crane badge, black winged samo hat, black mokhwa boots; bride in hwarot or green wonsam, jokduri, long dangeot daenggi, front daenggi, unsu flower shoes` | 신랑 **사모관대**, 신부 **활옷/원삼 + 족두리·화관 + 큰댕기** |
| **성인·기혼** (Married adult) | **갓(흑립)+망건**+상투, 도포·창의·두루마기, 바지저고리·배자, 태사혜·흑목화 | **쪽머리 + 비녀**, **쪽댕기**(젊음 홍색→나이 자주색), 저고리+치마, 당의·배자, 꽃신 | `married woman, low jjokmeori chignon with binyeo hairpin, jade jeogori and crimson chima, dangui; married man, black gat and manggeon, white dopo` | 기혼 여성 **쪽머리+비녀**, 남성 **갓+망건** |
| **회갑·노년** (60th birthday & elder) | 회갑상에 자손이 드리는 **새 옷·최고 의복**(두루마기·갓), 도포는 상 받기 전 입고 상 받으면 벗기도 | 새 옷·최고 의복, 겨울 **남바위·조바위**, 옥색·자주색, 회혼례 때 **원삼·족두리** | `elderly Joseon couple in new silk hanbok, aged man in gat and durumagi, aged woman in jjokmeori with binyeo, purple daenggi` | 자주색 쪽댕기·비녀, 부모 생존 시 **색동옷** 입고 재롱 |
| **상례** (Mourning) | **백립**, 흰 두루마기·**행전**·건, 흰 포망, 베·삼베(참최는 가장 거친 생마포) | 흰 치마저고리, **개두·소족두리**, **백댕기**, 대수장군(12폭 치마), 베옷 | `white baengnip mourning hat, unbleached hemp durumagi, white cloth leg wraps, white mourning hanbok, white daenggi, hemp mourning dress` | **백립 + 흰 베옷**, 색·장신구 없음 |

---

## 2. 단계별 사실 메모 (Facts by stage)

### 2-1. 아기·돌복 (Baby & first birthday)
- 돌옷: 남아 **풍차바지·색동저고리·조끼·색동마고자·오방장 두루마기·복건·타래버선·태사혜**, 여아 **홍치마·색동저고리·당의·굴레·조바위·운혜**.
- **색동**은 청·적·황·백·남(자주) 오방색 자투리를 이어 붙인 소매로, 길상의 뜻을 담습니다. 허리에는 **돌띠**.
- 돌상·돌잡이 자리에는 아이가 **복건(남아)** 또는 **굴레(여아)** 를 쓰고 타래버선을 신깁니다.

### 2-2. 유년·어린아이 (Childhood)
- 여자아이는 3~4세 **바둑머리**가 지나면 **종종머리**(양쪽을 여러 가닥으로 땋아 내리는 머리)를 하고, 앞가리마에 **배씨(뱃씨)** 를 얹거나 **말뚝댕기·어린이 도투락댕기**를 답니다.
- 남자아이는 머리를 땋아 내리고(관례 전), 복건·굴레·두루마기 차림. **비녀·갓은 아직 없습니다.**
- 샘플 [`joseon_child_saekdong_9x16.png`](../samples/joseon_child_saekdong_9x16.png) 가 돌복 기준 컷입니다.

### 2-3. 미혼 — 처녀·총각 (Unmarried youth & maiden)
- **땋은머리**: 관례를 올리지 않은 남녀의 머리. 처녀는 한 가닥으로 땋아 **붉은 제비부리댕기**(비단, 금박·옥판·옥나비 장식 가능), 총각은 **검은 제비부리댕기**(포백, 장식 없음).
- **관례(冠禮)**: 남자 15세 이후, 상투를 틀고 관을 씌움. 예서의 삼가례는 치관 → **초립** → 복두 순. 실제로는 혼례에 흡수되어 간소하게 치렀습니다.
- **계례(筓禮)**: 여자 15세 또는 혼인이 정해지면 쪽을 찌고 **비녀**를 꽂음. 계례도 혼례 속에 흡수되어, 신부집에서 신랑이 들어오는 것을 보고 쪽을 트는 풍습으로 남았습니다.
- 처녀의 예복 머리는 **새앙머리**(두 가닥으로 땋아 말아 올리고 댕기를 드리운 머리). 궁중 소녀나인 '생각시'의 상징이기도 합니다.

### 2-4. 혼례 (Wedding)
- **신랑**: **사모관대** = 사모 + 단령 + 각대 + 목화. 혼인은 인륜지대사라 하여 **신분보다 높은 옷**을 입는 것이 허용되었고, 벼슬이 없어도 사모관대를 입었습니다. 혼례복으로는 **쌍학흉배가 달린 청색 단령**이 애용됨. 손에는 **차선**이라는 네모난 비단 부채로 얼굴을 가림. 예식 후 **관대벗김**으로 복건·초립·청도포 차림으로 갈아입음.
- **신부**: **활옷**(다홍 비단에 물결·바위·불로초·봉황·나비·연꽃·모란·동자와 '이성지합' 같은 길문자를 수놓고, 소매 색동과 흰 한삼, 대대를 띰) 또는 **초록 원삼**(민간용은 소매 색동이 여러 층이고 금박 대신 수, 칫수가 작음). 머리에는 **족두리 또는 화관**, **도투락댕기(뒷댕기)와 앞댕기(드림댕기)**, 발에는 **운혜**. 속에는 **녹의홍상**과 분홍 속저고리, 얼굴에 연지·곤지.
- **상징 컷**: 신랑 청색 단령+쌍학흉배+사모+목화 / 신부 초록 원삼(또는 다홍 활옷)+족두리+큰댕기+운혜.

### 2-5. 성인·기혼 (Married adult)
- 남성: 상투+망건+**갓(흑립)**, 도포·창의·심의·두루마기, 평상에는 바지저고리·배자. 신발은 태사혜·흑목화.
- 여성: **쪽머리+비녀**, **쪽댕기**(젊은 사람 홍색 / 나이 든 사람 자주색 / 과부 검정 / 상제 흰색). 저고리+치마, 예복에는 당의, 겨울에는 아얌·조바위.
- 비녀 재질: 왕실 용잠·봉잠, 민가 옥·산호·비취·은·민잠, 서민 목·각·골.

### 2-6. 회갑·노년 (60th birthday & elder)
- 환갑(회갑)은 예순한 살 생일. 자손들이 **새 옷과 최고의 의복**을 드리고 환갑상을 받음. 환갑주는 새 옷을 입고 배필과 나란히 앉아 자손의 헌주를 받음.
- 부모가 생존해 있으면 환갑주가 **색동옷을 입고 어린애처럼 재롱**을 떠는 풍속도 있었습니다.
- 결혼 60주년 **회혼례**에는 남자는 사모관대, 여자는 원삼·족두리로 다시 신랑·신부 차림을 함.
- 노년 여성 겨울에는 남바위·아얌·조바위·볼끼를 쓰고, 80~90세 노인도 내외가 함께 생존하면 자주댕기를 했다는 기록이 있습니다.

### 2-7. 상례 (Mourning)
- **성복(成服)**: 상복을 갖춰 입는 의례. 오복(참최·자최·대공·소공·시마)에 따라 베의 거친 정도가 다름. 남자 상복은 최의·상관·수질·요질·교대·상장·구·**행전**, 여자는 대수장군·**개두**·포총·계·구.
- 남자 상제: **백립**(흰 베를 입힌 갓), 흰 두루마기·행전·건, 베 망건(**포망**).
- 여자 상제: 흰 치마저고리, **개두**(베 너울) 또는 **소족두리**, 머리에는 **백댕기(포총)**.
- 색·금·비단·장신구는 모두 뺍니다. "흰 상복"을 현대 흰색 양복·간호사복으로 그리지 않도록 주의.

---

## 3. 생애주기별 복붙 영문 프롬프트 (Copy-paste EN blocks)

### 3-A. 돌복 — 첫돌 남아 (First birthday boy)
```
Vertical 9:16 full-body portrait of a Korean Joseon one-year-old boy at his doljanchi first-birthday table: a saekdong jeogori with sleeves striped in blue, red, yellow, white and purple five-direction colors, a white dongjeong collar and a small goreum tie, a dark blue punggcha baji with a striped saekdong magoja vest over it, a red-and-blue doltti sash around his waist, a black bokgeon headband-hood with a small top knot on his head, quilted taerae beoseon socks with embroidered toes and colored ties, black taesahye shoes; sitting beside a low dol table with rice cakes, fruit and threaded red-and-white dates, in a hanok yard; warm soft daylight, 85mm lens, photorealistic, authentic Korean dolbok; no kimono, no hanfu, no Chinese tang suit, no modern baby clothes, no sneakers, no geta, no zori, no tabi split-toe socks, no text, no watermark.
```

### 3-B. 돌복 — 첫돌 여아 (First birthday girl)
```
Vertical 9:16 full-body portrait of a Korean Joseon one-year-old girl at her first birthday: a crimson red chima with a saekdong jeogori whose sleeves are striped in five-direction colors, white dongjeong collar and a long goreum, a gulle hood framing her face with a small jewel ornament, a soft crimson jobawi-style cap with a tiny tassel over her hair, quilted taerae beoseon socks with embroidered toes, rounded unsu flower shoes; beside a dol table with rice cakes and fruit in a hanok yard; soft warm daylight, 85mm lens, photorealistic, authentic Korean dolbok; no kimono, no hanfu, no qipao, no modern party dress, no geta, no zori, no tabi split-toe socks, no text, no watermark.
```

### 3-C. 유년 — 처녀아이 종종머리 (Young girl)
```
Vertical 9:16 full-body portrait of a Korean Joseon girl about six years old in a hanok courtyard: her hair in jjongjjong braids, several thin braids on each side gathered with a small baessi headpiece of silk and silver on her front parting and two short embroidered daenggi ribbons, a pale jade cotton jeogori with white dongjeong and striped saekdong sleeves, a crimson chima, white beoseon and soft flower shoes; holding a paper lantern; gentle morning light, 85mm lens, photorealistic, authentic Korean child hanbok; no binyeo hairpin, no gat hat, no modern bow headband, no pigtails with plastic ties, no school uniform, no kimono, no hanfu, no geta, no zori, no tabi split-toe socks, no text, no watermark.
```

### 3-D. 미혼 처녀 (Unmarried maiden)
```
Vertical 9:16 full-body portrait of a Korean Joseon unmarried maiden in her late teens: one long braid down her back tied with a bright red swallow-tail daenggi ribbon of silk with a small jade ornament, no hairpin and no chignon, a pale yellow silk jeogori with white dongjeong and crimson trim, a long goreum, a full pleated crimson chima, white beoseon and rounded unsu flower shoes; standing by a flowering plum tree in a hanok yard; soft spring afternoon light, 85mm lens, photorealistic, authentic Korean Joseon maiden dress; no binyeo hairpin, no jokduri, no wonsam, no gat hat, no Japanese kimono, no obi, no hanfu, no modern ribbon, no geta, no zori, no tabi split-toe socks, no text, no watermark.
```

### 3-E. 혼례 신랑 — 사모관대 (Wedding groom)
```
Vertical 9:16 full-body portrait of a Korean Joseon bridegroom in full samogwandae: a black winged samo hat with two rounded side wings, a blue silk dallyeong round-collar robe with a twin-crane embroidered badge on the chest and back, wide sleeves, a wide black horn-buckled belt, white beoseon and black wooden mokhwa boots with red-trimmed seams, holding a rectangular blue silk fan (chaseon) covering his lower face; standing in a hanok courtyard with the wedding table; clear autumn light, 85mm lens, photorealistic, authentic Korean traditional wedding dress; no Qing mandarin hat, no red emperor robe, no yellow dragon robe, no golden crown, no Chinese official square rank badge, no kimono, no hakama, no geta, no zori, no tabi split-toe socks, no text, no watermark.
```

### 3-F. 혼례 신부 — 활옷·원삼 (Wedding bride)
```
Vertical 9:16 full-body portrait of a Korean Joseon bride in a hwarot wedding robe: a voluminous crimson-red silk hwarot over-jacket embroidered with waves, rocks, longevity fungus, lotus and peonies and auspicious characters, striped saekdong sleeves with long white hansam cuffs falling over her hands, a wide silk daedae sash, a rounded black jokduri crown, a very long black-purple gold-stamped dangeot daenggi at the back and a front daenggi at her forehead, round red cheek dots, red and green layered inner dress and a crimson chima, white beoseon and unsu flower shoes; standing before the wedding table in a hanok yard; warm candlelit glow, 85mm lens, photorealistic, authentic Korean traditional wedding dress; no Japanese kimono, no wide obi, no Chinese phoenix crown, no hanfu, no qipao, no white wedding gown, no veil, no geta, no zori, no tabi split-toe socks, no text, no watermark.
```

### 3-G. 기혼 여성 — 쪽머리·비녀 (Married woman)
```
Vertical 9:16 full-body portrait of a Korean Joseon married woman in her thirties: a neat low jjokmeori chignon with a jade binyeo hairpin and a red jjok-daenggi ribbon tucked at the side, a jade-green silk jeogori with white dongjeong, crimson hoesjang trim and a long goreum, a full pleated navy crimson-lined chima, a light silk baeja over-jacket, white beoseon and embroidered flower shoes; standing on a hanok wooden veranda; soft window light, 85mm lens, photorealistic, authentic Korean Joseon hanbok; no long trailing braid, no red swallow-tail daenggi, no gat hat, no kimono, no wide obi, no hanfu, no modern dress, no high heels, no geta, no zori, no tabi split-toe socks, no text, no watermark.
```

### 3-H. 회갑 노부부 (Elderly couple at a 60th birthday)
```
Vertical 9:16 full-body portrait of an elderly Korean Joseon couple celebrating their 60th birthday: the husband in a new light grey silk durumagi over white baji, a glossy black gat with a wide brim, a manggeon headband and an amber bead cord, and the wife in a pale jade jeogori and deep navy chima, a low chignon with a simple binyeo and a purple jjok-daenggi, a soft fur-trimmed baeja for winter; seated side by side behind a tall ritual table stacked with Korean confectionery, dried persimmons, jujubes and chestnuts, a folding screen behind them; warm indoor lantern light, 85mm lens, photorealistic, authentic Korean Joseon hanbok; no modern birthday hat, no Western suit, no crown, no kimono, no hanfu, no geta, no zori, no tabi split-toe socks, no text, no watermark.
```

### 3-I. 상제 — 백립과 흰 베옷 (Mourner)
```
Vertical 9:16 full-body portrait of a Korean Joseon male mourner: a white baengnip, the same cylindrical crown and wide upturned brim as a black gat but covered in white hemp cloth over a fine bamboo frame, a white cloth manggeon band, a plain unbleached hemp durumagi with white collar ties, white cloth leg wraps, white beoseon and plain white shoes; bare hands, no ornaments, standing in a courtyard of a hanok with a plain white paper lantern; pale overcast winter light, 85mm lens, photorealistic, authentic Korean Joseon mourning dress; no hachimaki headband, no Chinese white mourning cap, no nurse cap, no nun veil, no modern black suit, no black armband, no kimono, no geta, no zori, no tabi split-toe socks, no text, no watermark.
```

---

## 4. 신발·덧신 — 남녀 목차 (Shoes & sockwear, male & female)

| 신발·덧신 | 로마자 | 남 · 여 | 형태·재료 (facts) | 영문 토큰 (compact) | 절대 금지 (negative) |
|---|---|---|---|---|---|
| **꽃신** (총칭) | Kkotshin / flower shoes | 여 | 비단·가죽 **마른신**(맑은 날 신는 신). 조선시대 상류 여성의 고운 신발을 통틀어 부르는 말. **당혜·운혜·수혜**가 대표 | `Korean kkotshin flower shoes, embroidered silk shoes, upturned toe, leather sole` | `geta, zori, tabi split-toe socks, Chinese lotus shoes, bound feet, high heels, modern flats` |
| — **당혜** | Danghye · 唐鞋 | 여 | 앞코·뒤꿈치에 **당초문**, 안은 융, 거죽은 가죽을 비단으로 쌈. **최고급**으로 왕실·양갓집 부녀자용 | `danghye silk flower shoes, scrolling vine motif at the toe and heel, padded lining, bright silk over leather` | `geta, zori, tabi, qipao slippers, embroidered Chinese shoes` |
| — **운혜**(온혜) | Unhye · 雲鞋 | 여 | 앞코·뒤꿈치에 **구름 무늬**, 앞코가 날렵해 '제비부리신'. 조선 초부터 궁중, **혼례복**에 허용, 신부의 신 | `unhye cloud-pattern silk shoes, pointed swallow-beak toe, cloud motif, pale silk upper, leather sole` | `geta, zori, tabi, white wedding heels, modern pumps` |
| — **수혜** | Suhye · 繡鞋 | 여 | **수를 놓아 만든 신**. 기록에는 무용신으로 착용. 근래에는 꽃을 수놓은 꽃신을 뜻함 | `suhye embroidered silk shoes with stitched flowers` | `geta, zori, tabi, ballet pointe shoes` |
| **태사혜** | Taesahye · 太史鞋 | 남 | 코와 뒤축에 **태사문**을 놓은 마른신. 양반 노인·사인(士人)의 신. 흰 줄무늬 | `taesahye men's black shoes with white stripe trim at the toe and heel, leather sole, silk upper` | `geta, zori, tabi, samurai sandals, waraji, modern loafers` |
| **흑목화** | Heukmokhwa · 黑木靴 | 남 | **신목이 있는 신(화)**. 바닥은 나무, 신목은 천(모毡·가죽·융·금단), 솔기에 **홍색 선**. 조선 중·후기 관복·상복, 말기 공복, **혼례 사모관대** | `black mokhwa boots, wooden sole, cloth-covered shaft, red-trimmed seam, ankle-high Korean official boots` | `geta, zori, tabi, Western riding boots, Chinese official boots with white sole, samurai armor boots` |
| **짚신** | Jipsin · straw sandals | 남·여 | 짚·왕골·부들 등으로 삼은 **가장 오래된 서민 신**. 서민·농민 노동용 | `straw jipsin sandals, woven rice-straw, braided rope straps, bare ankles` | `geta, zori, flip-flops, espadrilles, modern sandals, socks with sandals` |
| **미투리** | Mituri · 麻鞋 | 남·여 | **삼·노·왕골·청올치**로 짚신보다 **곱고 촘촘하게** 삼은 신(6~8날, 총 50~60개). **선비가 맑은 날 나들이**에 신었고, 조선 말기에는 **꽃미투리**(미혼남녀 장식신)도 있음 | `mituri fine hemp sandals, tightly woven hemp cord uppers, slender sole, thin rope ties around the ankle` | `geta, zori, tabi, woven leather huarache, modern espadrilles, jute fashion shoes` |
| **나막신** | Namaksin · wooden clogs | 남·여 | 통나무를 **파서** 만든 나무 신. 비 오는 날·진땅용. **코가 들리고 앞굽(낮음)·뒷굽(높음)** 2개, 발등·코 덮임, **끈 없음**. 오동·버드나무를 으뜸 | `namaksin Korean wooden clogs, hollowed from one log, closed instep and upturned pointed toe, two carved heels, smooth plain wood, no straps` | `geta, flat wooden sandal board, Y-shaped thong strap, hanao, zori, tabi split-toe socks, kimono` |
| **버선** | Beoseon · socks | 남·여 | **흰 포** 버선. 부위: **수눅·코·회목·부리·목·볼**. 종류: 솜·겹·홑·누비·타래. 왕 면복 **적색**, 왕비 적의 **청색** 버선 | `white beoseon socks, soft curved toe seam, white cotton, ankle ties` | `tabi split-toe socks, toe socks, modern ankle socks, stockings, geta, zori` |
| **누비버선** | Nubibeoseon · quilted socks | 남·여 | 솜을 두고 **누벼** 만든 겨울용 버선. 세탁 뒤 손질이 쉽고 실용적 | `quilted cotton nubi beoseon socks, visible horizontal stitch lines, padded winter socks` | `tabi split-toe socks, puffer booties, modern knit socks, geta, zori` |
| **타래버선** | Tarae beoseon · child's quilted socks | 아동 | 어린이용 **누비버선**. 발등에 자수, 버선코에 **색실 삭모**, 앞부리·뒤꿈치 사뜨기. 남아는 **남색** 선·대님, 여아는 **붉은색**. 오목버선은 삼각형 6조각 | `taerae beoseon quilted baby socks, embroidered instep, multicolored thread tassel at the toe, wrapped toe seam, colored ankle ties` | `tabi split-toe socks, modern baby shoes, knit booties, geta, zori` |

> **버선 흰색 원칙**: 조선시대 버선은 특별한 경우(왕 면복 적색, 왕비 적의 청색)를 빼고 계급과 무관하게 **흰 포**가 기본입니다. 색 버선·무늬 양말은 넣지 않습니다.

---

## 5. 🇰🇷 한국 나막신 vs 🇯🇵 일본 게타 — 결정적 구조 차이 (Namaksin vs Geta)

AI 모델은 "wooden clog"만 듣고 **일본 게타(下駄)** 를 그리기 쉽습니다. 그러나 한국 나막신과 일본 게타는 **구조가 완전히 다릅니다.** 프롬프트에 이 차이를 박아 넣으세요.

| 구분 | **한국 나막신 (Namaksin)** | **일본 게타 (Geta)** |
|---|---|---|
| **몸체** | 통나무 속을 **파낸 닫힌 신발형**. **발등과 앞코를 덮음**, 앞코가 뾰족하게 들림 | **평평한 나무 판자(sole board)** 위에 발을 얹음. 발등을 덮는 갑피·울 없음 |
| **굽** | 나무를 통째로 깎아 만든 **앞뒤 굽 2개**(앞굽 낮고 뒷굽 높음; 人·八자형) | 판자 아래 **2개의 이(齒)** 또는 통굽. 신발 몸체와 별개 |
| **고정 방식** | **끈 없음.** 발을 파놓은 구멍에 그냥 넣고 신음(버선 착용) | **엄지발가락과 둘째발가락 사이에 Y자 끈(하나오·鼻緖)** 을 끼워 고정 |
| **양말** | **버선** (엄지 분리 없음) | **다비(足袋)** — 엄지가 분리된 발가락 양말 |
| **신는 날** | 주로 **비 오는 날·진땅**. 고무신 이전까지 남녀노소가 신음 | 맑은 날에도 일상 외출화·축제화 |
| **영문 키워드** | `namaksin Korean wooden clogs, hollowed from one log, closed instep and upturned pointed toe, two carved heels, no straps, worn over white beoseon` | `geta, flat wooden board sandal, Y-shaped thong strap (hanao), tabi split-toe socks` |

**나막신 전용 영문 프롬프트 블록**
```
Full-body shot of a Korean Joseon villager walking a muddy road in the rain: namaksin Korean wooden clogs hollowed out from a single log, the whole foot enclosed in a closed wooden body with a rounded upturned pointed toe, front and back carved wooden heels with the back heel higher, smooth plain wood grain with no ornament, no straps and no toe thong, white cloth beoseon socks visible at the ankle, hemp baji tucked above; grey rain and a thatched village wall behind; 85mm lens, photorealistic, authentic Korean namaksin; no geta, no flat wooden sandal board, no Y-shaped thong strap, no hanao, no zori, no tabi split-toe socks, no kimono, no modern rubber boots.
```

**나막신 전용 네거티브 (그대로 복붙)**
```
geta, flat wooden sandal board, Y-shaped thong strap, hanao, zori, tabi split-toe socks, kimono
```

> **검수 한 줄**: 발등이 **판자 위에 노출**되고 **발가락 사이 끈**이 보이면 게타(탈락). **통나무를 파낸 닫힌 갑피 + 앞뒤 굽 2개 + 끈 없음**이면 나막신(통과).

---

## 6. 신발·덧신 통합 네거티브 (한 줄 복붙)

```
geta, flat wooden sandal board, Y-shaped thong strap, hanao, zori, tabi split-toe socks, kimono, waraji, okobo, Chinese lotus shoes, bound feet, embroidered Chinese slippers, modern sneakers, high heels, flip-flops, rubber boots, leather work boots, socks with sandals, text, watermark
```

---

## 7. 생성 후 자가 검수 체크리스트 (생애주기 7점 · 신발 5점)

- [ ] **나이**: 아기·아이에게 **비녀·갓·사모**가 없는가? (돌복=복건/굴레+타래버선)
- [ ] **미혼 표지**: 처녀는 **긴 땋은머리 + 붉은 댕기**, 총각은 **검은 댕기**인가? (쪽·비녀·갓이면 기혼/관례 후)
- [ ] **혼례**: 신랑 **사모+청 단령+쌍학흉배+목화+차선**, 신부 **다홍 활옷 또는 초록 원삼 + 족두리/화관 + 도투락·앞댕기 + 운혜**인가?
- [ ] **기혼**: 여성 **쪽머리+비녀+쪽댕기**, 남성 **갓+망건**인가?
- [ ] **회갑**: 노부부의 새 옷·자주색 계열·은비녀, 화려하되 왕실 용포·봉관은 아닌가?
- [ ] **상례**: **백립 + 흰 베옷 + 백댕기**이고 색·장식이 없는가? (간호사복·현대 검정 정장이면 탈락)
- [ ] **신발**: 꽃신·태사혜·흑목화·짚신·미투리가 기모노 게타·조리·다비로 바뀌지 않았는가?
- [ ] **나막신 vs 게타**: 발등 덮인 통나무 신 + 굽 2개 + 끈 없음인가? (판자+Y자 끈이면 게타)
- [ ] **버선**: 흰색이고 **엄지 분리(다비)** 가 없는가?
- [ ] **타래버선**: 색실 삭모·자수·대님 색(남아 청, 여아 홍)이 보이는가?
- [ ] **미투리 vs 짚신**: 미투리는 삼·왕골로 **촘촘하고 고운** 신, 짚신은 **성긴 짚** 신으로 구분되는가?
- [ ] **금지 문화**: 기모노·오비·게타·조리·다비·한푸·치파오·중국 연꽃신·전족이 0건인가?

---

## 출처 메모 (요약 · 2026-12-26 확인)

- 한국민족문화대백과사전 「돌옷」「색동옷」「타래버선」「뱃씨」「종종머리」 — 공공누리 제1유형(출처표시) 조건.
- 한국민족문화대백과사전 「땋은머리」「새앙머리」「댕기」「수식」「비녀」「관례」「계례」 — 공공누리 제1유형 조건.
- 한국민족문화대백과사전 「혼례복」「사모관대」「혼례」「환갑」「상복」「상례」 — 공공누리 제1유형 조건.
- 한국민족문화대백과사전 「신」「혜」「화」「목화」「당혜」「운혜」「꽃신」·한국민속대백과사전 「꽃신」 — 공공누리 제1유형 표시 확인 / folkency는 라이선스 표시 미확인(사실 요약만).
- 한국민족문화대백과사전 「짚신」「미투리」「나막신」「버선」「태사혜」 — 공공누리 제1유형 조건.
- 국립민속박물관 웹진 「나무로 신을 짓겠소」(2018) — 나막신의 닫힌 통나무 구조·앞뒤 굽·끈 없음, 게타와의 차이 (라이선스 표시 미확인 · 사실 요약만).
- 전통문화포털 한복사전 「나막신」 — 통나무를 파서 굽까지 통째로 깎음, 태사혜·당혜 형태를 본뜸 (사실 요약만).
- 국립민속박물관 웹진 「여인의 발에 피는 꽃」(2019) — 당혜·운혜·수혜 구분, 꽃신의 의미 (라이선스 표시 미확인 · 사실 요약만).
- 전체 URL·라이선스 표는 [`SOURCES.md`](../SOURCES.md) 2-D장 참조.
