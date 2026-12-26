# Hanbok Anatomy · 한복 부위별 구조 용어 치트시트 (v0.3)

AI에게 "hanbok" 한 단어만 주면 기모노·한푸 쪽으로 끌려갑니다. **부위 이름을 영문 키워드로 박아 주는 것**이 가장 강한 앵커입니다.
이 문서는 `data/catalog.json`의 항목들을 **구조 부품 단위**로 쪼개어, 프롬프트에 바로 붙여 넣을 수 있게 정리했습니다.
(사실 요약 출처와 공공누리 유형은 [`SOURCES.md`](../SOURCES.md) 5장에 있습니다. 원문·사진 복제 0건.)

> 조합 공식: `[부위 키워드 2~4개] + [항목 prompt_block_en] + [배경] + [light/lens]`
> 네거티브: `no kimono, no wide obi, no deep kimono crossover lapel, no hanfu, no qixiong ruqun`

---

## 1. 저고리(Jeogori) — 상의 구조

| 부위 | 로마자 | 영문 프롬프트 키워드 | 이렇게 나오면 탈락 |
|---|---|---|---|
| 깃 | git | `white-trimmed collar band`, `rounded collar (dangko git) or square collar (mokpan git)` | 목부터 허리까지 깊게 파인 기모노 교령 |
| 동정 | dongjeong | `white dongjeong collar band, clearly visible, narrow white strip along the collar edge` | 깃 전체가 흰 색(동정이 아닌 흰 옷) |
| 섶 | seop | `overlapping front panel, wearer's left panel over the right (right-over-left wrap, 우임)` | 왼쪽 섶이 아래로 가는 좌임, 한푸 교령 |
| 고름 | goreum | `one long silk goreum ribbon tied once at the chest and hanging down the front` | 넓은 오비, 뒤 매듭, 양쪽으로 뻗은 긴 표대 |
| 배래 | baerae | `curved baerae sleeve seam, gently rounded sleeve underside` | 직사각형 긴 소매(후리소데형) |
| 끝동 | kkeutdong | `contrast-color cuffs (kkeutdong)`, `white godeulji cuffs` | 소매 끝이 넓은 직사각형 |
| 곁마기 | gyeommagi | `contrast underarm gusset panel (gyeommagi)` (삼회장 전용) | 겨드랑이에 이음선이 없는 한푸 |
| 도련 | doryeon | `short hem ending at the bust line`, `straight or curved front hem` | 엉덩이를 덮는 긴 상의(한푸·기모노) |
| 길 | gil | `short body panels ending just above the waist` | 발목까지 오는 원피스형 |
| 화장 | hwajang | `sleeve length from centre neck to cuff` (수치용, 프롬프트에는 불필요) | — |

### 1-B. 저고리 세부 종류 (catalog: `joseon_jeogori_variants`)

| 이름 | 구별점 | 영문 키워드 |
|---|---|---|
| 민저고리 | 깃·끝동·고름까지 몸판과 같은 단색 | `plain single-color jeogori` |
| 반회장저고리 | 깃·끝동·고름에 다른 색(자주·남색 등) | `ban-hoejang jeogori, contrast collar cuffs and goreum` |
| 삼회장저고리 | 깃·끝동·고름 + 겨드랑이 곁마기까지 배색 | `sam-hoejang jeogori, contrast collar cuffs goreum and underarm gusset` |
| 조선 초기형 | 허리 아래 긴 길이, A라인 품, 직선 배래, 넓은 목판깃·끝동 | `early Joseon long jeogori, straight sleeve, wide square collar` |
| 조선 중기형 | 반목판깃, 길이가 짧아짐 | `mid-Joseon jeogori, half-square collar` |
| 조선 후기형 | 20cm 내외로 매우 짧고 배래가 곡선, 가슴선에서 끝 | `late Joseon very short jeogori ending at the bust line, curved baerae` |

> 회장저고리 기록은 1632년 문헌에 처음 보이고, 1464년 상원사 문수동자상 복장유물이 가장 오래된 유물입니다.
> **삼회장·반회장이라는 이름은 20세기에 정착**했으며, 겨드랑이 곁마기까지 배색하면 삼회장으로 보는 견해가 일반적입니다.

---

## 2. 치마(Chima) — 하의 구조

| 부위 | 로마자 | 영문 프롬프트 키워드 | 이렇게 나오면 탈락 |
|---|---|---|---|
| 치마허리 | chima-heori | `wide white waistband tied high just under the bust` | 허리(배꼽)에 낮게 묶인 스커트 |
| 말기 | malgi | `white waistband edge (malgi)` | 넓은 오비·코르셋 벨트 |
| 치마폭/주름 | pok / jureum | `full bell-shaped pleated chima, many fine gathers at the waist` | 직선 통 실루엣, 타이트 스커트 |
| 스란단 | seurandan | `gold-foil patterned band near the hem (seurandan)`, `two gold bands, one at knee level and one at hem (daeran)` | 중국 용포 자락, 서양 레이스 |
| 치맛단 | chimatdan | `straight hem`, `slightly longer back hem` | 기차처럼 끌리는 한푸 자락 |
| 끝동(소매)과 대비 | — | `short jeogori + long voluminous chima (下厚上薄 silhouette)` | 상체가 길고 하체가 좁은 실루엣 |

### 2-B. 치마 세부 종류 (catalog: `joseon_chima_variants`, `joseon_mujigi_underskirt`)

| 이름 | 구별점 | 영문 키워드 |
|---|---|---|
| 민치마 | 금박 띠 없는 평상용 | `plain pleated chima` |
| 스란치마 | 스란단 1단 | `seuran chima, one gold-foil band` |
| 대란치마 | 스란단 2단(무릎+아랫단) | `daeran chima, two gold-foil bands` |
| 꼬리치마(거들치마) | 앞은 허리에 꽂아 짧고 뒤는 길게 | `kkori chima, front tucked up short, long back like a soft train` |
| 무지기치마 | 3·5·7층 속치마로 겉치마를 부풀림 | `tiered mujigi underskirt, 3 to 7 layers, dyed hem edges` |
| 대슘치마 | 모시 12폭 정장용 속치마, 밑단 백비 | `daeseum underskirt with stiffened hem` |

---

## 3. 남성·공용 보조 복식

| 품목 | 영문 키워드 | 핵심 구별점 |
|---|---|---|
| 사폭바지 | `wide-legged sapok baji, overlapping crotch panels, cuffs tied with daenim` | 넓은 통, 대님으로 발목 묶음, 하카마 아님 |
| 마고자 | `sleeved magoja over-jacket, no collar, no dongjeong, knotted buttons down the centre` | 깃·동정 없음, 단추 여밈 |
| 조끼 | `sleeveless hanbok vest with buttons and small patch pockets` | 서양 베스트 구조, 저고리 위에 |
| 배자 | `sleeveless baeja with front opening tied by goreum` | 앞중심 대금형·고름 여밈 |
| 두루마기 | `ankle-length durumagi overcoat with side gussets` | 옆이 막힌 겉옷 |
| 행전 | `white haengjeon leg wraps tied below the knee` | 정강이 감개 |
| 대님 | `ankle ties (daenim)` | 바짓부리 묶는 끈 |

---

## 4. 소품·모자·방한구 키워드

| 품목 | 영문 키워드 | 절대 헷갈리지 말 것 |
|---|---|---|
| 갓 | `black gat, cylindrical open-weave crown, wide gently upturned brim, manggeon headband` | 사무라이 상투·중국 삿갓 |
| 전립(구군복) | `black felt jeollip, wide brim, red tassel, peacock feather, amber beads` | 청 궁모(삭갓)·사무라이 진갓사 |
| 사모 | `black samo hat with two flat horizontal wing tabs` | 익선관(위로 솟은 각), 청 궁모 |
| 남바위 | `nambawi winter cap, open crown, three-tier curved edge, thick fur band, pink tassel` | 청 모피 관모·우샨카 |
| 아얌 | `ayam winter cap, open crown, long back drape over 100 cm` | 두건·러시아 모자 |
| 조바위 | `jobawi winter cap covering forehead and ears, ear edges folded in` | 비니·후드 |
| 볼끼 | `bolkki fur band covering cheeks, chin and ears, ties at the crown` | 귀마개·스카프 |
| 풍차 | `pungcha hood-cap with joined cheek flaps, triangular from behind` | 청 관모 |
| 토시 | `tosi padded wrist cuffs emerging from the sleeve` | 장갑·머플 |
| 청사초롱 | `cheongsachorong, cylindrical blue silk lantern with red top and bottom bands and clean bamboo handle` | 중국 홍등·일본 초친 |
| 지우산 | `jiwoosan, round oiled-hanji canopy on about 40 bamboo ribs, plain ochre paper, no tassel` | 일본 와가사(빽빽한 살·술)·중국 유지 |
| 합죽선 | `hapjukseon folding fan, split-bamboo ribs glued together, white paper, no tassel` | 일본 센스·중국 비단 부채 |
| 상평통보 | `round bronze coin with square hole, four raised characters 常平通寶` | 일본 몬·중국 동전 |
| 호패 | `rounded-top ivory tablet with carved Chinese characters, cord at the waist` | 인로·넷스케 |
| 마패 | `round brass passport plaque stamped with small horse figures` | 서양 메달·인장 |
| 소반 | `low red-lacquered wooden soban with curved legs, brass bowls with domed lids` | 중국 원탁·일본 칠기 |
| 조각보 | `jogakbo patchwork wrapping cloth of small silk scraps, hand-stitched` | 후로시끼·서양 퀼트 |

---

## 5. 바로 붙이는 영문 구조 앵커 (복붙용)

**여성 저고리·치마 기본형**
```
Korean hanbok, authentic Joseon construction: short jeogori ending at the bust line with a clearly visible white dongjeong collar band, long silk goreum ribbon tied once at the chest, curved baerae sleeve seam, wearer's left panel over the right (right-over-left wrap), full high-waisted pleated chima spreading into a bell silhouette; no deep kimono crossover lapel, no wide obi, no obi bow at the back, no hanfu, no qixiong ruqun, no long trailing ribbon streamers.
```

**남성 바지저고리 기본형**
```
Korean men's hanbok: straight-collared jeogori with white dongjeong and short goreum, wide-legged sapok baji with overlapping crotch panels, cuffs tied at the ankle with daenim, white beoseon and taesahye; black gat with cylindrical crown and wide upturned brim over a manggeon headband and topknot; no hakama, no kimono, no wide obi, no braided queue.
```

**구조 고정용 짧은 한 줄 (Midjourney `--no` 앞에)**
```
Korean hanbok only: white dongjeong, goreum ribbon, curved baerae, high-waisted pleated chima, low jjokmeori chignon with binyeo.
```

---

## 6. 생성 후 부위별 검수 7점 (v0.3 부위 확장판)

- [ ] **동정**: 흰 띠가 깃 가장자리에만 좁게 보이는가?
- [ ] **고름**: 가슴 한가운데에서 한 번 매어 늘어지는 긴 고름인가?
- [ ] **섶(우임)**: 왼쪽 섶이 오른쪽 섶을 덮는가?
- [ ] **배래**: 소매 아래가 완만한 곡선인가?
- [ ] **치마허리·말기**: 가슴 바로 아래에 흰 허리·말기가 보이는가?
- [ ] **치마 실루엣**: 주름이 허리에서 시작해 벨처럼 퍼지는가?
- [ ] **소품**: 청사초롱은 청+홍, 지우산은 기름 한지+대나무 살, 갓은 원통형 모옥+넓은 양태인가?

5점 미만이면 `positive anchor`를 문장 맨 앞으로 옮기고 1회 재생성합니다.

---

## 출처 메모 (요약 · 2026-12-26 확인)

- 한국민족문화대백과사전 「저고리」·「회장」·「치마」·「무지기」·「바지」·「한복」·「배자」·「누비」·「적삼」·「모시」·「한산모시」 — 공공누리 제1유형(출처표시) 조건(사이트 이용 안내 확인).
- 한국민족문화대백과사전 「남바위」·「아얌」·「조바위」·「볼끼」·「토시」·「난모」·「모자」·「상평통보」·「엽전」·「마패」·「호패」·「주머니」·「담뱃대」·「우산」·「청사초롱」·「부채」·「선자장」·「소반」·「놋그릇」·「보자기」·「규방공예」 — 공공누리 제1유형(출처표시) 조건.
- 한국민속대백과사전 「돌복」·「스란치마」·「무지기치마」·「마고자」·「기녀 복식」·「주머니」·「상(裳)」·「거들치마」·「갈옷」 — 라이선스 표시 미확인(사실 요약만).
- 전통문화포털 「궁녀복」·「기녀복」·「한복알기」 — 페이지 하단 공공누리 제4유형(출처표시+상업적 이용금지+변경금지) 표시.
- 국악사전 「저고리」·「속옷」, 복식사전(한국학중앙연구원 DH) 「회장저고리」·「삼회장저고리」·「풍차」·「갈옷」·「누비옷」 — 라이선스 표시 미확인(사실 요약만).
- 우리역사넷 「기생의 옷차림 사치」·「궁궐 안의 일상 옷차림」·「여성 속옷」 — 라이선스 표시 미확인.
- 전체 URL·라이선스 표는 [`SOURCES.md`](../SOURCES.md) 5장 참조.
