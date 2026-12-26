# Anti-Confusion Guide · 혼동 방지 네거티브 & 구조 고정 앵커

AI 이미지·영상 모델은 "한국 전통 의상", "동양 궁궐" 같은 넓은 단어만 주면 훈련 데이터에서 더 흔한
**일본 기모노/사무라이**나 **중국 한푸/자금성** 쪽으로 끌려가기 쉽다.
이 문서는 **한복(Hanbok)** 과 **조선 궁궐·한옥(Joseon palace & hanok)** 을 다른 나라 복식·건축과
분리해 고정하는 복사·붙여넣기용 앵커와 네거티브 모음이다. (v0.1 · 2026-12-26)

> 사용 순서: ① 대상 항목의 `prompt_block_en` (data/catalog.json) + ② 배경 `prompt_block_en` (data/palace-backgrounds.json)
> → ③ 아래 **POSITIVE ANCHOR** 를 덧붙임 → ④ 아래 **NEGATIVE GLOBAL** 을 모델의 네거티브 칸/`--no`/Avoid 문장에 넣음.

---

## 1. 한눈에 보는 구조 차이 (What actually differs)

### 1-A. 한복 vs 기모노(Kimono) vs 한푸(Hanfu)

| 구분 | 한복 (Hanbok) | 기모노 (Kimono, Japan) | 한푸 (Hanfu, China) |
|---|---|---|---|
| 상의 길이·실루엣 | **짧은 저고리**(조선 후기 20cm 내외, 가슴선에서 끝) + 풍성한 치마 | 발목까지 내려오는 직선 통 실루엣 | 긴 교령포·유군(襦裙) 등 바닥을 끌기도 함 |
| 허리 | 치마허리를 가슴 바로 아래에 높이 묶어 **후킹한 실루엣** | **넓은 오비(帯)**를 허리에 감고 뒤에 매듭 | 가슴 위에서 묶는 **제흉유군(齊胸襦裙)**, 넓은 허리띠 |
| 여밈·깃 | **흰 동정** 띠가 목둘레에만 있고, 가슴 한가운데에서 **긴 고름**을 한 번 매어 늘어뜨림 | 깊은 V자 교령이 허리까지 이어지고 오비로 덮음 | 깊은 교령에 넓은 소매·긴 자락 |
| 소매 | 저고리는 좁고 **곡선 배래** 솔기가 특징. 도포·원삼은 넓은 두리소매 | 긴 직사각형 소매(후리소데 등) | 넓은 활수(広袖) 소매 |
| 장식·리본 | 고름 하나, 노리개 술, 금박 | 오비·오비지메·후리소데 전체 문양 | 긴 **표대(飘带) 리본 스트리머**, 피보(披帛) 숄, 화려한 머리 장식·관 |
| 신발 | **꽃신·태사혜·버선** (천/가죽, 코가 살짝 들린 마른신) | **게타(木屐)·조리(草履)·다비(足袋)** | 수놓은 천 신발·목제 신 |
| 머리 | **쪽머리 + 비녀**, 족두리·화관·첩지 | 시모다·간자시·다마카나구 | 높은 상투·관(冠)·긴 술 장식 |

### 1-B. 조선 궁궐·한옥 vs 자금성(Forbidden City) vs 일본 성·신사

| 구분 | 조선 궁궐·한옥 | 중국 자금성 | 일본 성·신사 |
|---|---|---|---|
| 지붕 기와 | **회색~먹색 무유 기와**, 양성(회반죽) 흰 마루 | **황금색 유약 기와**, 금빛 용마루 | 검은 기와 혹은 **흰 회벽** 성벽 |
| 처마·지붕선 | **완만한 곡선**, 중앙은 처지고 귀는 들림(앙곡·안허리곡). 용마루도 곡선 | 처마는 곡선이나 **용마루는 직선** | 처마·용마루가 대체로 **직선**, 천수각 겹지붕 |
| 단청 | 청록+주사 **절제된 모로·금모로** 단청, 오방색 | 청록·금색 장식이 매우 화려 | 붉은색 위주 채색 / 신사는 주홍색 |
| 기단·마당 | **화강암 월대·장대석 난간**, **박석 마당** | 흰 대리석 대형 월대, 거대한 붉은 기둥 바다 | 높은 경사진 석축 위 천수각 |
| 공간 | 자연 산세와 구릉을 살리고 담·행각으로 나눔 | 남북 일직선의 거대 축, 붉은 궁벽 | 해자·석벽·천수각 |
| 상징물 | 12지신상·서수, 봉황 답도, 꽃담 | 노란 용·옥새·궁등(등불) 바다 | **주홍 도리이(鳥居)**, 금색 샤치호코, 다다미·쇼지 |

> 출처 메모: 한국 지붕선의 곡선미와 중국(용마루 직선)·일본(처마·용마루 직선)의 차이는 우리역사넷
> 「외관의 아름다운 의장성 추구」에서 확인했다. 단청 오방색과 궁궐의 청록 배색은 단청 관련 공개 자료에서 확인했다.

---

## 2. POSITIVE ANCHOR — 구조 고정 문구 (그대로 복붙)

### 2-A. 한복 여성 (English)

```
Korean hanbok, authentic Joseon construction: short jeogori ending at the bust line with a white dongjeong collar band, curved baerae sleeve seam, long silk goreum ribbon tied once at the chest, high-waisted voluminously pleated chima, wearer's left jeogori panel over the right; hair in a low jjokmeori chignon with a binyeo hairpin; white beoseon and kkotshin; no kimono, no hanfu.
```

### 2-B. 한복 남성 (English)

```
Korean men's hanbok: straight-collared (jingnyeong) wrap robe or round-collared dallyeong, long goreum ties, wide or narrow sleeves per garment, ankle-length hem; black gat with cylindrical crown and wide upturned brim over a manggeon headband and topknot; white beoseon and taesahye; no queue, no kimono.
```

### 2-C. 조선 궁궐·한옥 (English)

```
Authentic Korean Joseon palace architecture: grey-charcoal unglazed giwa roof tiles, gentle concave roof slope with upturned eave corners, whitewashed ridge (yangseong), restrained teal-green and cinnabar-red dancheong on bracket clusters, granite platform and stone balustrade, rough bakseok stone paving, hanji-paper wooden lattice doors, wooded mountain behind; no yellow glazed roof, no Chinese palace, no Japanese castle.
```

### 2-D. 한국어 앵커 (한국어 모델 · 문서용)

```
정통 한복 구조: 저고리와 치마 분리, 흰 동정, 가슴의 긴 고름, 곡선 배래, 우임(왼쪽 섶이 오른쪽 섶을 덮음), 쪽머리와 비녀, 꽃신·버선. 기모노·오비·게타·한푸·유군·긴 표대 리본은 넣지 않는다.
정통 조선 궁궐: 회색~먹색 기와, 완만한 곡선 처마, 회반죽 양성 마루, 청록·주사 절제 단청, 화강암 기단, 박석 마당, 한지 창호 격자. 노란 유약 기와, 붉은 궁벽 바다, 일본 천수각, 주홍 도리이는 넣지 않는다.
```

---

## 3. NEGATIVE GLOBAL — 한복 혼동 방지 (복붙용)

### 3-A. 통합 네거티브 (한 줄, comma-separated)

```
kimono, yukata, furisode, wide obi sash, obi bow at the back, straight tubular kimono silhouette, deep kimono crossover lapel, geta sandals, zori sandals, tabi socks, hanfu, ruqun, qixiong ruqun, high-waist skirt tied above the chest, long trailing ribbon streamers, pibo shawl, elaborate hanfu hair tassels, tall guan crown, xiapei, floor-sweeping crossed robe, Qing dynasty dragon robe with mandarin collar, braided queue hairstyle, samurai topknot, katana, hakama, Japanese castle, torii gate, modern zipper, jeans, sneakers, text, watermark, signature, extra fingers, deformed hands, fused limbs, blurry face
```

### 3-B. 항목별 핵심 네거티브

| 항목 | 반드시 넣을 것 |
|---|---|
| 치마저고리·당의 | `kimono, wide obi, obi bow, straight tubular silhouette, hanfu, ruqun, long trailing ribbons` |
| 활옷·원삼 | `uchikake, wide obi, Chinese red wedding dress, qun kwa, phoenix crown with long tassels, western wedding gown` |
| 장옷 | `hooded cloak, niqab, modern coat, face fully visible` |
| 도포·두루마기 | `Chinese changshan, Mandarin collar, frog buttons down the center, taoist robe with yin-yang symbol, haori` |
| 철릭·쾌자 | `hakama, samurai armor, jinbaori, Ming round-collar robe` |
| 곤룡포·관복·사모 | `Chinese emperor, Qing dragon robe, mandarin square, Qing hat with feather, futou, Japanese kanmuri` |
| 갓·망건 | `samurai topknot, shaved pate, Chinese queue, conical bamboo hat, fedora` |
| 정자관 | `eboshi, Chinese scholar cap with wings, turban, baseball cap` |
| 족두리·화관·첩지·비녀 | `geisha kanzashi, Chinese phoenix crown, tall crown with hanging beads, western tiara` |
| 꽃신·태사혜·버선 | `geta, zori, tabi socks with split toe, Chinese lotus shoes, bound feet, high heels` |
| 부채 | `Japanese sensu, Chinese silk fan with long tassel, feather fan` |

### 3-C. 시드·프롬프트에 "否定"을 자연어로 넣는 모델용 문장

```
Avoid any Japanese kimono elements (wide obi, geta, straight tubular silhouette) and any Chinese hanfu elements (long trailing ribbons, high chest-tied skirt, floor-sweeping crossed robe). Keep the Korean hanbok structure: short jeogori, white dongjeong, long goreum, full chima, low chignon with binyeo.
```

---

## 4. NEGATIVE — 궁궐·한옥 건축 혼동 방지

### 4-A. 통합 건축 네거티브

```
Forbidden City, Chinese imperial palace, yellow glazed tile roof, golden roof, bright golden ridge ornament, vermilion imperial wall, endless rows of red columns, palace lantern arrays, red lanterns everywhere, Chinese dragon screen, Chinese marble dragon ramp, Chinese archway, Japanese castle, tenshu tower, white plastered castle walls, chidori-hafu gable, golden shachihoko, red torii gate, vermilion Shinto shrine, tatami room, futon, zen rock garden, Chinese garden pavilion with yellow roof, pagoda, modern buildings, skyscrapers, power lines, cars, tourists, plastic signage, text, watermark, signature
```

### 4-B. 중국 자금성(금지성) 티를 지우는 핵심 앵커

- **하지 말 것**: 노란 유약 기와, 금빛 용마루, 끝없는 붉은 기둥 열, 궁등(홍등) 바다, 거대한 붉은 궁벽, 황금빛 용 조각.
- **대신 고정할 것**: **회색~먹색 기와**, 회반죽 흰 마루, 청록+주사 절제 단청, 화강암 기단, **박석 마당**, 뒤의 자연 산세.
- 네거티브: `yellow glazed tile roof, golden roof, vermilion imperial wall, endless red columns, palace lanterns, red lanterns everywhere, Chinese dragon screen`

### 4-C. 일본 성·신사 티를 지우는 핵심 앵커

- **하지 말 것**: 흰 회벽의 겹지붕 천수각, 구불구불한 박공(치도리하후), 금색 샤치호코, 주홍 도리이, 신사, 다다미·쇼지, 정원의 조경된 자갈.
- **대신 고정할 것**: 낮은 회색 기와 목조 전각, 자연 산세와 담장, 흙마당·장독대, 한지 창호.
- 네거티브: `Japanese castle, tenshu tower, white plastered castle walls, chidori-hafu gable, golden shachihoko, red torii gate, vermilion Shinto shrine, tatami room, zen rock garden`

### 4-D. 건축 공간별 핵심 네거티브

| 공간 | 반드시 넣을 것 |
|---|---|
| 근정전·인정전 | `yellow glazed roof, Forbidden City, palace lanterns, endless red columns, Japanese castle` |
| 경회루·향원정 | `Chinese lake pavilion, golden pavilion, octagonal Chinese pagoda, stone lantern, torii` |
| 창덕궁 후원 | `Chinese garden, yellow roof, zen rock garden, red Chinese pavilion, lantern festival` |
| 덕수궁 석조전 | `Versailles, Buckingham Palace, French chateau, baroque dome, yellow palace, modern glass tower` |
| 방화수류정 | `Japanese castle, tenshu, white plaster castle, golden shachihoko, Chinese gate tower` |
| 한옥 안채·사랑채 | `Japanese house, engawa, shoji and tatami, Chinese siheyuan, air conditioner, modern furniture` |
| 한옥 마당 | `Japanese zen rock garden, raked white gravel, lawn, brick pavement, cars` |
| 기와 담장·꽃담 | `Forbidden City red wall, yellow glazed wall top, white plastered castle wall, concrete wall, graffiti` |

---

## 5. 모델별 적용법 (Flow / Veo / Midjourney / Nano Banana / SD)

| 모델 | 네거티브 넣는 법 | 팁 |
|---|---|---|
| **Midjourney** | 프롬프트 끝에 `--no kimono, obi, hanfu, yellow roof, ...` | `--style raw`, `--ar 9:16`(또는 `16:9`), `--creative 0~50` 낮게 |
| **Google Flow / Veo** | 프롬프트 마지막 문단에 `Avoid: ...` 문장으로 | 장면 묘사 뒤 "Korean hanbok only. No kimono or hanfu." 한 줄 |
| **Nano Banana (이미지 생성·편집)** | 대화형으로 "바꾸지 말고 유지: 흰 동정, 고름, 회색 기와. 넣지 말 것: ..." | 기존 이미지 편집 시 `--edit` 와 함께 "keep the hanbok unchanged" |
| **Stable Diffusion / ComfyUI** | Negative prompt 칸에 3-A/4-A 그대로 | CFG 5~7, 해상도 9:16 = 1080×1920 |
| **범용 (ChatGPT 이미지 등)** | 자연어 문장으로 3-C/4-A 요약 | "Do not draw yellow Chinese roofs / Japanese torii." |

---

## 6. 생성 후 자가 검수 체크리스트 (7점)

- [ ] **동정**: 저고리 목에 흰 띠가 보이는가? (사라지면 한푸·기모노 쪽으로 끌린 것)
- [ ] **고름**: 가슴 한가운데에서 한 번 매어 늘어지는 긴 고름이 있는가? (오비·넓은 허리띠면 탈락)
- [ ] **치마 실루엣**: 가슴 바로 아래에서 시작해 풍성하게 퍼지는가? (직선 통 실루엣이면 탈락)
- [ ] **소매**: 곡선 배래가 보이는가? (직사각형 긴 소매면 기모노 위험)
- [ ] **머리**: 쪽머리+비녀(또는 족두리·화관)인가? (간자시·긴 술 장식·높은 관이면 탈락)
- [ ] **신발**: 꽃신·태사혜·버선인가? (게타·조리·나막신이면 탈락)
- [ ] **배경**: 기와가 회색~먹색이고 처마가 부드러운 곡선인가? (노란 기와·금빛 용마루·흰 천수각·도리이면 탈락)

7점 중 5점 미만이면 네거티브를 늘려 **1회 재생성**한다. 재생성 때는 positive anchor를 맨 앞으로 옮기고,
`(Korean hanbok construction:1.2)`처럼 가중치를 주면 안정적이다.
