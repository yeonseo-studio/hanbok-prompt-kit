# Gat Guide · 조선의 갓 7종 — 흑립·주립·백립·초립·패랭이·전립·삿갓 (v0.3.2)

> **Korean gat hats for AI prompts** — 7 Joseon headwear types with copy-paste English blocks, chin-cord (갓끈·갓영) and headband (망건) details, a brim-size timeline, and strict negatives against Japanese, Chinese and Western hats.
> 조선의 관모는 **모자집(帽屋)과 양태(凉太)** 라는 뚜렷한 두 부분 구조가 시그니처입니다. AI 모델은 "Korean hat"만으로는 **일본 삿갓(스게가사·진가사)**, **중국 삿갓(두립)**, **청 관리 삭갑(공작 깃·붉은 술)**, **서양 페도라**로 미끄러지기 쉽습니다. 이 문서는 갓 한 종류씩 **구조·재료·색·착용 맥락**을 고정하고, 바로 붙여넣는 영문 프롬프트와 전용 네거티브를 줍니다.
> (원문·사진 복제 0건. 사실 요약 출처·공공누리 메모는 [`SOURCES.md`](../SOURCES.md) 2-D장. 구조 앵커는 [`hanbok-anatomy.md`](hanbok-anatomy.md), 신분표는 [`rank-and-class.md`](rank-and-class.md), 전체 네거티브는 [`anti-confusion-negative.md`](anti-confusion-negative.md)와 함께 쓰세요.)

---

## 🖼️ 샘플 미리보기 — 주립 · 백립 · 삿갓 (v0.3.2, 3장)

<table>
  <tr>
    <td align="center" width="33%"><img src="../samples/joseon_gat_jurip_9x16.png" alt="조선 주립(주칠 갓) + 당상관 (9:16)" width="240"><br><sub><b>주립 · 朱笠 (주칠 갓)</b><br>주홍 옻칠 원통 모옥 + 넓은 양태 · 검은 망건 · 호박 구슬 갓끈 · 감색 철릭 · 궁장</sub></td>
    <td align="center" width="33%"><img src="../samples/joseon_gat_baengnip_9x16.png" alt="조선 백립(흰 베 갓) + 삼베 상복 (9:16)" width="240"><br><sub><b>백립 · 白笠 (흰 베 갓)</b><br>흰 베 덮은 원통 모옥 + 양태 · 흰 베 띠 · 미표백 삼베 상복 · 한옥 대문 마당</sub></td>
    <td align="center" width="33%"><img src="../samples/joseon_gat_satgat_9x16.png" alt="조선 삿갓 + 미표백 베·짚신·안개 산길 (9:16)" width="240"><br><sub><b>삿갓 · 蘆笠 (대오리 원뿔)</b><br>촘촘히 결은 한 덩어리 원뿔 + 짙은 테두리 · 베 턱끈 · 미표백 베 · 짚신 · 안개 산길</sub></td>
  </tr>
</table>

> 위 3장은 v0.3.2에서 `images` 명령으로 프롬프트만으로 새로 생성한 검증용 컷(756×1344, 9:16)이며 실제 유물 사진이 아닙니다. 원문 프롬프트·검수 메모는 [`samples/README.md`](../samples/README.md) 9~11번에 있습니다.

---

## 1. 한눈에 보는 갓 7종 (Seven Joseon hats at a glance)

| 갓 | 로마자 · 한자 | 핵심 형태 | 색·재료 | 누가 · 언제 | English prompt core | 절대 금지 (core negative) |
|---|---|---|---|---|---|---|
| **흑립** | Heungnip · 黑笠 (black gat) | 원통형 모자집 + 아래로 우긋한 넓은 양태 | 옻칠한 **검정**, 대나무 세죽사·말총 | 성인 남성의 보통 갓, 사대부·서민 공용(후기) | `black lacquered gat, cylindrical horsehair crown, wide upturned brim, horsehair manggeon` | `sugegasa, jingasa, Chinese douli, Qing court hat, fedora` |
| **주립** | Jurip · 朱笠 | 흑립과 같은 구조, **붉은색** | 붉은 옻칠·붉은 천, 호수·공작 깃·패영 | 융복 차림의 당상관, 군례·행차 수행 | `red lacquered gat, crimson jurip, tiger-whisker plume, peacock feather, amber bead cord` | `Qing red-tasseled conical hat, Vietnamese headdress, eboshi, santa hat` |
| **백립** | Baengnip · 白笠 | 흑립과 같은 죽사 틀에 **베를 입힌 흰 갓** | 흰 베(백포립) | 상복·국상, 삼년상 후 담제까지 | `white cloth-covered gat, baengnip, mourning hat, bamboo frame under white hemp` | `hachimaki headband only, Chinese white mourning cap, kasa, nurse cap` |
| **초립** | Chorip · 草笠 | 원통형 모자집 + 평평한 정수리 + 살짝 올라간 양태 | **누런 빛 가는 대**, 강화 교동 특산 | 관례한 소년, 뒤에는 서민·궁중 잡직 | `chorip, fine yellow bamboo youth's hat, flat-topped cylindrical crown, slightly upturned brim` | `sugegasa, douli, non la, sombrero, pith helmet` |
| **패랭이** | Paeraengi · 平凉子 | 댓개비를 **성기게** 얽은 모자집+테, 둥근 정수리 | 누런 대나무, 역졸은 흑칠 | 천인·상제·역졸·보부상, 서민 여름 | `paeraengi, coarse open-weave bamboo hat, round flat top, wide brim, visible lattice weave` | `sugegasa, jingasa, douli, sombrero, basket hat` |
| **전립** | Jeollip · 戰笠(氈笠) | 높고 둥근 모자집 + 넓고 평평한 챙(모毡) | 검정·붉은 모毡, 정자·공작 깃·붉은 상모 | 군뢰 군장, 고위 무관 구군복 | `jeollip, black felt military gat, tall round crown, wide flat brim, peacock feather, red tassel, amber cicada ornaments` | `kabuto, samurai helmet, jingasa, Qing peacock-feather hat, opera helmet` |
| **삿갓** | Satgat · 蘆笠 | 우산처럼 깊은 **원뿔** 하나, 모자집·테 구분 없음 | 대오리·갈대·부들, 황갈색 | 농민·나무꾼·승려, 부들 삿갓은 얼굴 가리개 | `satgat, deep Korean umbrella-shaped woven reed hat, seamless cone, over white headcloth` | `douli, non la, sugegasa, kasa, sombrero, sun hat` |

> **한 줄 구별**: 갓(흑립·주립·백립·초립·패랭이)은 **모자집과 양태가 분리**되어 있고, **전립**은 그 위에 **모毡+공작 깃+붉은 술**, **삿갓**은 모자집과 테가 없는 **한 덩어리 깊은 원뿔**입니다.

---

## 2. 공통 구조 — 갓을 "갓답게" 만드는 5요소 (Gat anatomy)

| 요소 | 한국어 | 설명 | 영문 앵커 |
|---|---|---|---|
| **모옥(모자집)** | 帽屋 · crown | 위보다 아래가 조금 넓은 **원통형**. 흑립은 대나무 살(세죽사)이나 말총을 엮어 반투명하게 빛이 비침 | `cylindrical open-weave crown, slightly wider at the base, fine translucent bamboo ribs` |
| **양태** | 凉太 · brim | 아래로 **우긋하게 곡선**을 이루는 넓은 챙. 곡선을 잡는 일을 '버렁잡는다'라 함 | `wide gently upturned brim with a soft curve, layered fine bamboo weave` |
| **정자** | 頂子 · top ornament | 모자 꼭대기 장식. 대군 금정자, 정3품 이상 은정자, 사헌부·사간원·관찰사·절도사 옥정자, 감찰 수정정자. 융복·군복 예식에는 **옥로(백로 모양 옥 장식)** | `small top ornament by rank, jade egret finial (okro) on formal military dress` |
| **갓끈** | 笠纓 · 입영/영자 | 턱 아래로 매는 실용 끈(포백영) + 가슴 아래까지 길게 드리우는 **구슬끈(주영)**. 옥·마노·호박·산호·금패·밀화·수정, 대나무 죽영 | `bead gat cord of amber and jade beads reaching the chest, silk chin tie` |
| **망건** | 網巾 · headband | 상투를 튼 머리에 두르는 말총 그물 띠. **당(위)·편자(아래 띠)·앞·뒤** 4부분, 관자놀이에 **관자(작은 고리)** 를 달아 당줄을 걸어넘김. 갓은 망건 위에 씀 | `horsehair manggeon mesh headband with a thick lower band and small jade gwanga rings at the temples` |

- **갓끈·갓영**: 갓끈은 원래 갓을 턱 밑에 고정하는 실용품이었으나 재료가 옥·마노·호박·산호·밀화·수정으로 다양해지며 **사치품**이 되었습니다. 구슬 갓끈은 턱에 매지 않고 **가슴 밑까지 길게 늘어뜨리고** 따로 검은 헝겊끈으로 고정하기도 했습니다. 여름에는 땀에 젖는 비단끈 대신 **호박·대모·수정·금패·연밥 구슬 갓끈**을 달았습니다. 흥선대원군 때 간소화 시책으로 **대나무 갓끈(죽영)** 이 한때 유행했습니다.
- **재료 등급(진사립 → 마미립)**: 진사립(가는 죽사 네 겹 + 촉사, 왕·귀인) → 음양사립 → 음양립 → 포립 → 마미립(말총, 종립). "비싼 갓"을 그릴 때는 **은은한 반투명 격자 + 얇고 곧은 살결**, "서민 갓"은 **조금 성긴 격자**로 표현합니다.
- **쓰는 법**: 상투 튼 머리에 망건(그리고 탕건)을 쓰고 그 위에 갓. 1894년 단발령 뒤에도 갓은 계속 쓰였고, 1895년에는 천인층에도 갓을 허용하고 패랭이를 금했습니다.

---

## 3. 시대별 양태(챙) 넓이 변화 — "같은 흑립"도 시기마다 다릅니다 (Brim size evolution)

AI 프롬프트에 시대를 지정하면 갓의 **모자 높이·양태 넓이**도 함께 맞춰야 합니다.

| 시기 | 모자집(모옥) | 양태(챙) | 메모 · 영문 키워드 |
|---|---|---|---|
| **조선 초~1485** | 정수리가 둥글고 | 넓음 | 성종 20년(1485) "입자 모양이 승립과 같다"는 기록. `early Joseon gat, rounded crown, broad brim` |
| **연산군~중종 말** | 점점 뾰족→원통형, 극도로 높아짐 | 극히 좁아짐 | 1504 모자 높고 양태 작은 형태 시도, 1530 절충형. `tall narrow crown, very narrow brim` |
| **명종 초~말** | '김순고입자'로 경쾌해졌다가 낮아짐 | 우산 펼친 듯 극히 넓어짐 | `low crown, very wide umbrella-like brim` |
| **선조** | 다시 높아짐 | 좁아짐 | `tall crown, narrow brim` |
| **광해군** | 아주 낮아 **엎은 주발** 같음 | **극히 넓어 안반 같음** | `very low cup-like crown, extremely wide pancake brim` |
| **인조 말~효종** | 갑자기 높아짐(큰갓) | 넓음 | `high-crowned large gat, wide brim` |
| **숙종** | 낮아짐 | 좁아짐(작은갓) | `small gat, low crown, narrow brim` |
| **영조·정조** | 안정적 | 비교적 넓음 | 밀화·호박·대모 갓끈을 **가슴 밑까지**. `mid-late Joseon gat, amber bead cord to the chest` |
| **순조 말** | — | 더욱 넓어져 **앉은 사람을 완전히 덮음** | `enormous brim covering a seated wearer` |
| **흥선대원군 이후** | 낮고 작아짐 | 좁아짐(작은갓) | 간소화 시책, 대나무 갓끈 유행. `restrained late Joseon small gat, bamboo gat cord` |

> **실전 팁**: "조선 후기 선비"면 **영·정조~순조형(넓은 양태 + 긴 호박 구슬 갓끈)** 이 가장 알아보기 좋습니다. 고종 말기·대원군기로 가면 **작고 낮은 갓**이 정답입니다.

---

## 4. 갓 7종 — 복붙 프롬프트 + 전용 네거티브

### 4-1. 흑립 (黑笠) · Heungnip — Black gat

**Korean gat hat (흑립, heungnip)** is the iconic Joseon black hat: a glossy black-lacquered, slightly translucent cylindrical crown set on a wide, gently upturned brim, worn over a horsehair manggeon headband and topknot, with an amber or jade bead cord hanging down.

**사실 포인트**
- 조선 성인 남자의 대표 관모. 검은 옻칠이 본색이며, 모자집은 세죽사·말총, 양태는 가는 대를 엮어 **빛이 은은하게 비칩니다**.
- 상투 위에 **망건 → (탕건) → 갓** 순서. 턱 밑에 갓끈을 매거나 구슬 갓끈을 가슴까지 늘어뜨림.
- 양반은 넓은 양태·호박/밀화 갓끈, 서민은 조금 수수한 재질. 1895년에 천인층에도 허용됨.
- 1894년 단발령 이후에도 계속 착용. 1964년 '갓일'이 국가무형유산으로 지정됨.

```
Vertical 9:16 full-body portrait of a Korean Joseon scholar in a white hemp dopo with a black gat (heungnip): a glossy black-lacquered cylindrical crown of fine open-weave bamboo ribs, slightly wider at the base and faintly translucent in the light, a wide brim curving gently upward with a soft ripple, a black horsehair manggeon mesh headband with small jade ring ornaments at the temples and a topknot visible through the crown, a long amber-bead gat cord hanging to his chest; standing on a hanok toenmaru veranda with grey giwa tiles; soft morning light, 85mm lens, photorealistic, authentic Korean Joseon gat; no sugegasa, no jingasa, no conical bamboo hat, no Chinese douli, no Qing court hat with red tassel, no fedora, no bowler hat, no baseball cap, no samurai topknot, no Chinese queue, no kimono.
```

**전용 네거티브**: `sugegasa, jingasa, conical Asian hat, Chinese douli, Qing official hat, mandarin hat with red silk tassel and finial, feathered peacock court hat, fedora, bowler hat, baseball cap, samurai kabuto, shaved pate, Chinese queue, modern sunglasses`

---

### 4-2. 주립 (朱笠) · Jurip — Crimson lacquered gat

**Jurip (朱笠)** is the crimson-red version of the Joseon gat, worn by senior civil and military officials (rank 3 and above) in military court dress (융복) for royal processions and military ceremonies, decorated with tiger-whisker plumes, peacock feathers and an amber bead cord.

**사실 포인트**
- 형태는 흑립과 같고 **색만 붉음**. 조선 시대 문무 당상관(정3품 이상)이 **남색 철릭**의 융복을 입을 때 착용.
- 입식으로 **호수(호랑이 수염)와 공작우(공작 깃)** 를 꽂고 **패영(산호·호박·대모 구슬 갓끈)** 을 달았습니다. 영조 26년(1750)에는 옷감 끈(견영)을 함께 매기도 했습니다.
- 제작: 말총 종립 → **순조대 대나무 틀에 붉은 옷감을 씌운 사립** → **고종대 붉은 칠**로 변화. 고종대에는 자립이 칠사립으로 변하며 패영이 폐지되었다는 기록이 있습니다(『고종실록』 계열 기록).
- 1800년대 말 유물은 **모정이 낮고 양태가 매우 좁은** 작은 주립이며 구슬 갓끈과 호수 입식이 달려 있습니다.

```
Vertical 9:16 full-body portrait of a senior Korean Joseon official in military court dress: a crimson-red lacquered jurip gat, same shape as a black gat with a low cylindrical crown and a narrow upturned brim, four white tiger-whisker plumes fanning from the crown, a peacock feather at the top, a multi-strand amber and coral bead cord (paeyeong) draped from both ears to the chin; a deep indigo cheollik over trousers, wide red belt, black wooden boots, a sword at his hip; standing in a palace stone courtyard; overcast court light, 85mm lens, photorealistic, authentic Korean Joseon jurip; no Qing court hat, no red tasseled conical court hat, no Vietnamese headdress, no Japanese eboshi, no santa hat, no opera turban, no samurai helmet, no Chinese mandarin hat, no kimono.
```

**전용 네거티브**: `Qing red-tasseled conical hat, Chinese mandarin hat with finial, Vietnamese red headdress, Japanese eboshi, santa hat, red turban, Chinese opera helmet, samurai kabuto, gold crown, phoenix bridal crown`

> 샘플: [`joseon_gat_jurip_9x16.png`](../samples/joseon_gat_jurip_9x16.png) — 넓은 양태·호박 구슬 갓끈의 간략형(호수·공작 깃 입식 없음) 주립, v0.3.2 컷.

---

### 4-3. 백립 (白笠) · Baengnip — White mourning gat

**Baengnip (白笠)** is the white mourning gat of Joseon: built on the same fine bamboo frame as the black gat but covered in white hemp cloth, worn during state and family mourning.

**사실 포인트**
- 가는 죽사로 흑립과 같은 틀을 만들고 그 위에 **베를 입혀** 흰색으로 만든 갓. 별칭 **백포립(白布笠)**.
- **상복(喪服)** 에 착용. 국상(國恤)에는 백성도 써서 국상을 표했고, 사인(士人)은 삼년상을 마치고 **담제까지** 패랭이 대신 썼습니다.
- 조선 초에는 평상시에도 흔히 썼으나(흑립 성립 이전 평량자형으로 추정) 중엽 이후 **상용(喪用)** 으로 한정. 1454·1466·1469·1595년 백립 착용 금지·논의 기록.
- **상례 복식**: 남자 상제는 흰 두루마기·행전·건, 여자는 흰 치마저고리·개두·소족두리·백댕기.

```
Vertical 9:16 full-body portrait of a Korean Joseon mourner in mourning dress: a white baengnip, the same cylindrical crown and wide upturned brim as a black gat but covered in white hemp cloth over a fine bamboo frame, a white cloth band instead of a black manggeon, plain white unbleached hemp durumagi with white collar and white fabric ties, white cloth leg wraps; standing in an austere hanok courtyard with grey giwa tiles, no jewelry, no dyed colors; pale overcast winter light, 85mm lens, photorealistic, authentic Korean Joseon mourning dress; no hachimaki headband, no Japanese white headband, no Chinese white mourning cap, no kasa, no nurse cap, no nun veil, no modern black ribbon, no kimono.
```

**전용 네거티브**: `hachimaki, Japanese white headband, Chinese white mourning cap, kasa, nurse cap, chef hat, nun veil, modern black mourning ribbon, funeral veil, kimono, hanfu`

> 샘플: [`joseon_gat_baengnip_9x16.png`](../samples/joseon_gat_baengnip_9x16.png) — 흰 베로 덮은 원통 모옥·양태에 흰 베 띠와 미표백 삼베 상복을 입은 v0.3.2 컷.

---

### 4-4. 초립 (草笠) · Chorip — Yellow fine-bamboo youth hat

**Chorip (草笠)** is the pale yellow fine-bamboo hat worn by boys after their coming-of-age ceremony (관례) before they moved to a black gat — later also by commoners and palace attendants.

**사실 포인트**
- **누런 빛깔의 가는 대**를 결어 만듦. 조선 초에는 선비와 서인이 함께 썼고(『경국대전』 선비 초립 50죽, 서인 초립 30죽), 점차 **관례한 소년**이 흑립까지 쓰는 관모가 되어 **'초립동이'** 라는 말이 생김.
- 흑립이 일반화된 뒤에는 **상민의 쓰개**가 되었고, 궁정 **세악수·사복 견마부·창우**가 연회에서, **별감**은 상복에 **황초립 + 호수**를 달아 착용.
- 구조: 위가 좁고 아래가 넓은 원통형 모옥 + 평평한 정수리 + **살짝 위로 올라간 양태** (흑립의 양태는 아래로 우긋함). 강화도 교동 특산.

```
Vertical 9:16 full-body portrait of a Korean Joseon youth right after his coming-of-age ceremony: a chorip hat woven from fine pale-yellow bamboo strips, a narrow cylindrical crown with a flat top, a wide brim slightly tilted upward, fresh crisp weave showing tiny gaps, no black lacquer; a pale off-white cotton jeogori and wide baji tied at the ankle, white beoseon and taesahye shoes; standing in a sunlit hanok yard with a persimmon tree; clear spring light, 85mm lens, photorealistic, authentic Korean Joseon chorip; no sugegasa, no jingasa, no Chinese douli, no Vietnamese non la, no straw sombrero, no pith helmet, no school hat, no fedora, no kimono.
```

**전용 네거티브**: `sugegasa, jingasa, Chinese douli, Vietnamese non la, straw sombrero, pith helmet, school hat, fedora, modern cap, lacquered black gat, horsehair crown, samurai, kimono`

---

### 4-5. 패랭이 (平凉子) · Paeraengi

**Paeraengi (平凉子)** is the coarse open-weave split-bamboo hat of commoners and travelers in Joseon — a round flat-topped crown and a wide brim loosely woven from wide bamboo strips, so the lattice pattern is clearly visible.

**사실 포인트**
- 가늘게 오린 댓개비를 **성기게** 얽어 만든 갓. 모자집과 테 구분이 분명하고 **모정은 둥글다**. 이칭 평량립·폐양립·차양자.
- 흑립으로 이행하는 중간 단계의 형태이지만, 흑립이 사서인의 관모가 되면서 **천인계급·상인·역졸·보부상**과 **상제**의 쓰개로 남음.
- **역졸은 흑칠**, **보부상은 목화송이**를 큼직하게 얹어 씀. 천업인은 양반을 만나면 패랭이를 벗고 엎드리는 습속.
- 임진왜란 때 적이 흑립 쓴 양반은 잡아갔으나 패랭이 쓴 이는 극빈자로 보고 잡아가지 않아 **양반들도 한때 패랭이를 써서 크게 유행**. 1895년 금지 후에도 천인들은 계속 씀.

```
Vertical 9:16 full-body portrait of a Korean Joseon commoner on a dusty market road in summer: a paeraengi hat loosely woven from split bamboo strips, a rounded flat crown and a wide brim with an obvious open lattice weave and visible gaps, natural pale yellow-tan bamboo, no lacquer; a plain undyed cotton jeogori, wide hemp baji with white cloth leg wraps, straw jipsin sandals and bare ankles; a thatched-roof jumak tavern and low stone wall behind; hot midday light with deep shade, 85mm lens, photorealistic, authentic Korean Joseon paeraengi; no sugegasa, no jingasa, no Chinese douli, no Vietnamese non la, no straw sombrero, no basket hat, no pith helmet, no fedora, no kimono.
```

**전용 네거티브**: `sugegasa, jingasa, Chinese douli, Vietnamese non la, straw sombrero, mexican sombrero, basket hat, pith helmet, fedora, modern sun hat, black lacquered gat, horsehair`

---

### 4-6. 전립 (戰笠·氈笠) · Jeollip — Felt military gat

**Jeollip (戰笠/氈笠)** is the Joseon military felt hat: a tall rounded crown and a wide flat brim of pressed animal felt, worn by soldiers and high-ranking military officers (gugunbok) with a rank finial, peacock feather, red horsehair tassel and amber millflower ornaments.

**사실 포인트**
- 짐승 털로 **모毡(펠트)** 을 만들어 모자집은 높고 둥글게, 챙은 넓고 평평하게. 이칭 모립(毛笠)·전립(氈笠).
- 1499년(연산군 5) 기록에 처음 보이며, 임진왜란 이후 군사들 사이에 널리 사용. 정묘호란 때는 사대부까지 써서 **군민통용**이 되기도 함.
- 고위 무관용은 품질 좋은 모毡에 **정자(증자)** 를 직품에 맞춰 달고, **보라색 공작 깃(공작미)·붉은 상모(삭모)** 를 달아 끈으로 고리에 연결. 모자집 양옆에 **매미 모양 밀화 장식**, 안쪽은 **남색 운문단**, **밀화 갓끈**. 이는 '안올림 벙거지'라 불림.
- 하졸용 '벙거지'는 돼지털로 만들고 장식이 없음. **홍전립·주전립**은 군뢰복(붉은 전毡 + 청전우)에 사용. 말기에는 말총·가는 대의 **죽전립**, 정자로 옥로를 단 **옥로립**도 등장.
- 사진 샘플 [`joseon_military_gugunbok_9x16.png`](../samples/joseon_military_gugunbok_9x16.png) 가 구군복+전립의 기준 컷입니다.

```
Vertical 9:16 full-body portrait of a Korean Joseon military officer in full gugunbok: a jeollip hat of black pressed felt with a tall domed round crown and a wide flat brim, a silver finial on top, a violet peacock feather and a red horsehair tassel tied with a loop, amber cicada-shaped ornaments on both sides, dark navy cloud-pattern silk lining inside the brim, a bead cord under the chin; a narrow-sleeved indigo dongdari under a sleeveless navy jeonbok with a round collar, a long indigo sash, a curved saber; standing in a dongheon courtyard; clear morning light, 85mm lens, photorealistic, authentic Korean Joseon military dress; no kabuto, no samurai helmet, no samurai armor, no jingasa, no Qing official hat, no peacock-feather mandarin hat, no Chinese opera helmet, no Mongolian fur hat, no horned helmet, no katana, no kimono.
```

**전용 네거티브**: `kabuto, samurai helmet, samurai armor, jingasa, sugegasa, Qing official hat, peacock-feather mandarin hat, Chinese opera helmet, Mongolian fur hat, horned helmet, gallic helmet, katana, sashimono, kimono`

---

### 4-7. 삿갓 (蘆笠) · Satgat

**Satgat (삿갓)** is the deep umbrella-shaped woven reed hat of rural Korea — a single seamless cone from a small top peak to a wide edge, worn by farmers, woodcutters and monks, and as a face-concealing hat in some regions.

**사실 포인트**
- 대오리나 갈대를 엮어 **우산과 비슷한 모양**으로 만든 쓰개. 이칭 노립·농립·우립·야립.
- 재료에 따라 **늘삿갓(부들)**, **대삿갓(대오리)**, **세대삿갓(고운 대오리)**. 늘삿갓은 경기도·황해도 일부에서 **선비·부녀자의 내외용 얼굴 가리개**로도 쓰임. 대삿갓은 남승, 세대삿갓은 여승이 사용.
- 갓의 분류에서는 모자집과 테가 구분되지 않는 **원시형 방립형(方笠型)**. 대부분의 쓰개가 신분을 나타냈던 것과 달리 삿갓은 **실용성**을 끝까지 지킴.
- **혼동 주의**: 원뿔형은 중국 두립·베트남 논라·일본 스게가사와 비슷해 보이지만, 조선 삿갓은 **꼭대기에서 가장자리까지 민틋하게 내려오는 깊은 우산형 원뿔**입니다. 얕은 원뿔 + 턱 끈으로 그리면 중국·베트남·일본 모자로 보입니다.

```
Vertical 9:16 full-body portrait of a Korean Joseon farmer in the rain: a satgat, a deep umbrella-shaped hat woven from reed and bamboo strips, a single seamless wide cone running from a small bound peak to the rim with no separate crown and brim, dark honey-brown weave, a white cotton headcloth tied underneath; a soaked undyed hemp jeok-sam and rolled hemp baji, a straw rain cape over his shoulders, straw jipsin sandals; a muddy village path between thatched houses; grey monsoon rain, overcast light, 85mm lens, photorealistic, authentic Korean Joseon satgat; no Chinese douli, no Vietnamese non la, no Japanese sugegasa, no kasa, no shallow conical hat with chin cord, no straw sombrero, no cowboy hat, no sun hat, no kimono.
```

**전용 네거티브**: `Chinese douli, Vietnamese non la, Japanese sugegasa, kasa, shallow low cone straw hat, chin cord, straw sombrero, cowboy hat, sun hat, bucket hat, pith helmet, kimono, hanfu`

> 샘플: [`joseon_gat_satgat_9x16.png`](../samples/joseon_gat_satgat_9x16.png) — 맑은 안개 산길 여행자 변형(중간~깊은 원뿔·짙은 테두리·베 턱끈)의 v0.3.2 컷.

---

## 5. 갓끈·갓영 & 망건 — 프롬프트 블록 (Chin cord & headband)

### 5-1. 갓끈·갓영 (Gatkkeun / bead cord)

**Gat cord (갓끈·笠纓·영자, often called 갓영)** is the Joseon hat cord: a functional silk tie under the chin, or a long decorative bead strand of amber, jade, agate, coral, crystal or tortoiseshell reaching the chest.

| 구분 | 재료·형태 | 영문 토큰 |
|---|---|---|
| 포백영 | 헝겊·비단 끈 | `black silk cloth chin tie` |
| 주영(구슬 갓끈) | 옥·마노·호박·산호·금패·밀화·수정 | `amber and jade bead gat cord, alternating round beads and short cylindrical beads, small coral beads at the center, tassels at the ends, reaching the chest` |
| 죽영 | 대나무 끈(흥선대원군기 유행) | `slender bamboo gat cord` |
| 패영·정영 | 당상관 융복 자립에 산호·호박·대모 / 당하관 흑립에 수정 | `amber and coral paeyeong cord for senior rank, crystal cord for junior rank` |

```
... a black gat with a long amber-bead gatkkeun cord reaching his chest: translucent honey-amber round beads alternating with dark tortoiseshell cylinders, a small red coral bead at the center, short silk tassels at both ends, the cord fixed by a thin black silk tie under the chin; ...
```

**전용 네거티브**: `gold chain necklace, Buddhist mala beads, pearl necklace, monocle chain, Western pocket-watch chain, Japanese haori himo, kimono obi cord`

### 5-2. 망건 (Manggeon headband)

**Manggeon (網巾)** is the horsehair mesh headband worn under the gat in Joseon: a tight upper band, a thick lower band (편자), a net over the forehead and a band around the back of the head, with a small **gwanga (관자)** ring at each temple that holds the topknot cord.

- 4부분: **당(윗부분)·편자(아래 두꺼운 띠)·앞(이마 그물)·뒤(뒤통수)**. 앞이 높고 옆이 조금 낮은 모양.
- **관자**: 금·옥·뼈·뿔. 1품 옥관자(비취), 2품 금관자, 3품 당상 옥관자, 당하 3품 이하·서인은 대모·양각·소발굽. 상인은 소발굽.
- 16세기 후반 이후 **말총**으로 만들기 시작. 1980년 **망건장**이 국가무형유산으로 지정.
- 상인(喪人)은 **포망(베 망건)** 을 씀.

```
... a black horsehair manggeon headband under the gat: a fine knotted mesh over the forehead, a thick woven lower band, a small carved jade ring (gwanga) at each temple where the topknot cord passes, a topknot bound at the crown; ...
```

**전용 네거티브**: `hachimaki, Japanese headband, bandana, samurai topknot, chonmage, shaved pate, Chinese queue, Qing braid, Western headband, leather headband, modern cap`

### 5-3. 안전 네거티브 통합 (갓·망건 한 줄 복붙)

```
sugegasa, jingasa, Chinese douli, Vietnamese non la, kasa, Qing court hat, mandarin hat with red tassel, peacock-feather mandarin hat, Chinese opera helmet, samurai kabuto, samurai topknot, chonmage, shaved pate, Chinese queue, fedora, bowler hat, baseball cap, pith helmet, straw sombrero, sun hat, kimono, hanfu, modern sunglasses, text, watermark
```

---

## 6. 생성 후 자가 검수 체크리스트 (갓 7점)

- [ ] **두 부분 구조**: 모자집(원통형)과 양태(곡선 챙)가 구분되는가? (삿갓만 예외 — 한 덩어리 깊은 원뿔)
- [ ] **색**: 흑립=검정 옻칠, 주립=붉은 옻칠/붉은 천, 백립=흰 베, 초립=연한 노란 대, 패랭이=성긴 천연 대, 전립=모毡(검정·붉은), 삿갓=갈색 대·부들.
- [ ] **재질**: 흑립 양태가 **가늘고 반투명한 격자**로 빛을 통과시키는가? (두꺼운 펠트·밀짚으로 나오면 실패)
- [ ] **망건**: 갓 아래 이마에 **말총 그물 띠**와 관자놀이 고리가 보이는가? (하치마키·머리띠만이면 실패)
- [ ] **갓끈**: 턱에만 짧게 매었는가, 아니면 **구슬이 가슴까지** 늘어졌는가? (시대·신분에 맞게)
- [ ] **양태 세대**: 지정한 시대에 맞는 챙 넓이·모자 높이인가? (광해군=매우 넓고 낮음 / 대원군기=작고 낮음)
- [ ] **이웃 문화 분리**: 스게가사·진가사·두립·논라·청 삭갑·페도라·가부토가 없는가? (특히 전립=가부토, 삿갓=두립/논라, 주립=청 홍정모)

---

## 출처 메모 (요약 · 2026-12-26 확인)

- 한국민족문화대백과사전 「갓」「주립」「백립」「초립」「패랭이」「전립」「삿갓」「망건」「망건장」「관자」「갓끈」 — 공공누리 제1유형(출처표시) 조건.
- 한국민족문화대백과사전 「모자」「구군복」「목화」「화」「혜」 — 공공누리 제1유형 조건.
- 한국민족문화대백과사전 「상복」「관례」「계례」「혼례복」「사모관대」 — 공공누리 제1유형 조건.
- 한국민속대백과사전 「주립」「갓끈」「화」 — 라이선스 표시 미확인(사실 요약만).
- 전체 URL·라이선스 표는 [`SOURCES.md`](../SOURCES.md) 2-D장 참조.
