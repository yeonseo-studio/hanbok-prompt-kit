# Samples · 검증용 AI 생성 샘플 (11장)

모든 샘플은 `images` 명령으로 **프롬프트만으로** 생성한 AI 이미지이며 실제 유물·유적 사진이 아닙니다.
`guides/anti-confusion-negative.md`의 체크리스트로 육안 검수했습니다. (생성·검수: 2026-12-26)

> v0.2에서 **조선 왕 곤룡포·익선관·어좌·일월오봉도**, **조선 왕비 적의·대수** 정통 샘플 2장을 추가했습니다.
> v0.3에서 **무관 구군복 + 동헌**, **어린이 색동 돌복 + 한옥 마당**, **제주 갈옷 + 현무암 돌담길** 샘플 3장을 추가했습니다.
> v0.3.2에서 갓 가이드용 **주립(주칠 갓) + 당상관**, **백립(흰 베 갓) + 삼베 상복**, **삿갓 + 미표백 베·짚신·안개 산길** 샘플 3장을 추가했습니다(8→11장).
> 같은 날 v0.3.2 갓 샘플 9~11번 3장은 **20~30대 훈남 배우 버전**(20대 후반·깔끔한 면도·자연스러운 피부 질감)으로 다시 생성해 같은 파일명으로 교체했습니다. 갓·망건·갓끈·복식 구조 앵커는 유지했고, 원문 프롬프트와 검수 메모도 재생성본 기준으로 갱신했습니다.
> 모든 이미지는 프롬프트로 새로 생성한 순수 창작 컷이며, 박물관·기관 사진·도면을 복제·저장한 것은 0건입니다.

| 파일 | 크기 | 비율 | 내용 |
|---|---|---|---|
| `joseon_woman_dangui_9x16.png` | 756×1344 | 9:16 | 조선 여성 당의/치마저고리 + 족두리·화관 계열 관, 한옥 배경 |
| `joseon_scholar_dopo_9x16.png` | 756×1344 | 9:16 | 조선 선비 도포 + 흑립(갓)·망건, 사랑채 툇마루 |
| `joseon_palace_background_9x16.png` | 756×1344 | 9:16 | 조선 고궁 정전(근정전 계열) 배경, 인물 없음 |
| `joseon_king_gonryongpo_9x16.png` | 756×1344 | 9:16 | 조선 왕 홍룡포·익선관·옥대·흑화 + 어좌·일월오봉도·보개 |
| `joseon_queen_jeogui_9x16.png` | 756×1344 | 9:16 | 조선 왕비 심청색 적의·하피·폐슬·대대 + 대수·봉잠·떨잠 |
| `joseon_military_gugunbok_9x16.png` · v0.3 | 756×1344 | 9:16 | 조선 무관 구군복(전립·동다리·전복·전대·환도) + 동헌 |
| `joseon_child_saekdong_9x16.png` · v0.3 | 756×1344 | 9:16 | 어린이 색동 돌복(오방색 색동 소매·다홍 치마·돌띠·복건·타래버선) + 한옥 마당 |
| `jeju_garot_stonewall_9x16.png` · v0.3 | 756×1344 | 9:16 | 제주 갈옷(감물 들인 붉은 갈색) + 현무암 돌담길·새줄 얽은 초가 |
| `joseon_gat_jurip_9x16.png` · v0.3.2 | 756×1344 | 9:16 | 조선 주립(짙은 주홍 옻칠 갓·검은 망건·호박 구슬 갓끈) + 감색 철릭 관복 + 궁장·박석 마당 — 20대 후반 훈남 버전 |
| `joseon_gat_baengnip_9x16.png` · v0.3.2 | 756×1344 | 9:16 | 조선 백립(흰 베로 덮은 갓·흰 베 띠) + 미표백 삼베 상복 + 한옥 대문 마당 — 20대 후반 훈남 버전 |
| `joseon_gat_satgat_9x16.png` · v0.3.2 | 756×1344 | 9:16 | 조선 삿갓(촘촘히 결은 대오리 원뿔·짙은 테두리·베 턱끈) + 미표백 베·짚신 + 안개 산길 — 20대 후반 훈남 버전 |

---

## 1. `joseon_woman_dangui_9x16.png`

### 사용한 프롬프트 (생성 원문)

```
Vertical 9:16 full-body portrait of a Korean Joseon dynasty royal woman wearing a dangui: a knee-length green silk ceremonial over-jacket with a clearly visible white dongjeong collar band, deep side slits opening from the armpit, rounded front hem corners that curl inward, a long silk goreum ribbon tied once at the chest, subtle gold-foil pomegranate motifs, worn over a full voluminously pleated crimson chima skirt with a wide waistband; her hair is in a smooth low jjokmeori chignon at the nape with a binyeo hairpin and a small black jokduri; a norigae tassel hangs at the waist; white beoseon and silk kkotshin with upturned toes; she stands calmly in a Joseon hanok courtyard with a grey tiled roof and white hanji-paper lattice doors softly blurred behind her; soft warm afternoon light, 85mm portrait lens, photorealistic, authentic Korean hanbok. Do not draw kimono, wide obi, hanfu, ruqun, long trailing ribbons, Chinese phoenix crown, or Japanese geisha hairstyle. No text, no watermark, correct hands with five fingers.
```

### 검수 결과

- **동정**: 목둘레 흰 동정이 선명하게 보임. ✅
- **고름**: 가슴 한가운데에서 한 번 매어 늘어뜨린 긴 자주색 고름 + 노리개 술. ✅
- **배래·소매**: 소매가 완만한 곡선으로 흘러내려 배래선이 읽힘. ✅
- **치마**: 허리 높이에서 시작해 풍성하게 퍼지는 다홍 치마(잔주름) — 직선 통 실루엣 아님. ✅
- **머리**: 쪽머리 + 가로로 꽂은 비녀, 정수리에 어두운 관과 구슬 장식. 족두리~화관 계열로 읽히며 당의와 함께 쓰인 예가 있는 관 계열. ✅
- **신발**: 흰 버선 + 수놓은 꽃신. ✅
- **배경**: 회색 기와·곡선 처마·목조 기둥·한지 창호·화강암 계단·박석 마당의 한옥. ✅
- **혼동 요소**: 기모노(오비·게타·직선 실루엣), 한푸(긴 표대·제흉유군) 티 없음. 손가락 정상(양손 모은 자세). 텍스트·워터마크 없음. ✅

> 메모: 겉옷 길이는 무릎보다 약간 짧은 미드시트로 생성되었으나, 항목 이름이 "당의/치마저고리"이고
> 요청한 앵커(동정·고름·배래·노리개·쪽머리·비녀)를 모두 만족하므로 재생성하지 않고 채택했다.
> 더 긴 당의가 필요하면 `data/catalog.json`의 `joseon_woman_dangui` 프롬프트에서 `knee-length`를 문장 앞쪽에 두면 된다.

---

## 2. `joseon_scholar_dopo_9x16.png`

### 사용한 프롬프트 (생성 원문)

```
Vertical 9:16 full-body portrait of a Korean Joseon dynasty scholar (seonbi) in his thirties wearing a white dopo robe: a long straight-collared (jingnyeong) wrap robe crossing left over right, very wide rounded sleeves, a long silk goreum ribbon, ankle-length hem, a layered back panel covering a center-back slit, a white inner collar; on his head a black gat (heungnip) with a cylindrical open-weave crown and a wide gently upturned brim, over a black manggeon headband and a neat topknot secured with a donggot pin; white beoseon and dark taesahye shoes; he stands on the wooden toenmaru veranda of a hanok sarangchae holding a folded bamboo fan, grey tiled roof and white hanji-paper lattice doors behind him, a pine tree to the side; soft morning sunlight, 85mm portrait lens, photorealistic, authentic Korean hanbok. Do not draw kimono, wide obi, hanfu, Chinese taoist robe, Ming official robe, samurai topknot, Chinese queue, conical bamboo hat, or katana. No text, no watermark, correct hands with five fingers.
```

### 검수 결과

- **도포**: 곧은 깃이 교차하는 직령 형태, 매우 넓은 두리소매, 발목까지 오는 길이, 긴 고름. ✅
- **갓(흑립)**: 원통형 개방직 모옥 + 넓고 부드럽게 올라간 양태 + 갓끈. ✅
- **망건**: 이마를 감싼 검은 망건 띠가 갓 아래로 보임. 상투는 갓에 가려짐. ✅
- **신발**: 흰 버선 + 흰 선 장식이 있는 어두운 태사혜 계열 신. ✅
- **소품**: 접부채(대살+종이)를 손에 들고 있음. ✅
- **배경**: 회색 기와지붕, 목조 툇마루, 한지 바른 격자 창호, 화강암 주춧돌, 소나무 — 한옥 사랑채. ✅
- **혼동 요소**: 기모노·오비·사무라이 상투·중국 변발·도사복·삿갓·카타나 없음. 손가락 정상. 텍스트·워터마크 없음. ✅

---

## 3. `joseon_palace_background_9x16.png`

### 사용한 프롬프트 (생성 원문)

```
Vertical 9:16 cinematic architectural photograph of Geunjeongjeon Hall of Gyeongbokgung Palace in Seoul, Joseon dynasty, with no people: a stately two-storey Korean hip-and-gable palace hall with a grey-charcoal unglazed tiled roof, whitewashed ridge line, upturned eave corners and a gently concave eave curve, dense teal-green and cinnabar-red dancheong bracket clusters under the eaves, dark red-brown round wooden columns, standing on a two-tier granite stone platform with carved stone balustrades and zodiac animal posts, a phoenix relief on the central stair ramp, a wide courtyard paved with rough rectangular bakseok stones and rank stones along the central path, low corridor buildings enclosing the courtyard, a pine-covered mountain behind; clear autumn early morning light with thin mist, photorealistic, 35mm lens, authentic Korean Joseon palace architecture. Do not draw yellow glazed tiles, golden roof, vermilion red walls, endless rows of red columns, palace lanterns, Forbidden City, Chinese palace, Japanese castle, tenshu tower, white plaster castle walls, torii gate, or modern buildings. No text, no watermark, no people.
```

### 검수 결과

- **지붕**: 회색~먹색 무유 기와, 흰 회반죽 양성 마루, 중층 팔작지붕, 부드러운 곡선 처마와 들린 귀. ✅
- **단청**: 처마 아래 청록+주사 절제 단청, 촘촘한 다포식 공포. ✅
- **기단·마당**: 2중 화강암 월대와 돌난간, 중앙 계단 답도, 넓은 박석 마당, 중앙 어도 좌우의 품계석. ✅
- **배경**: 북악산 계열의 소나무 숲 산세, 행각·회랑, 옅은 아침 안개. ✅
- **인물 없음**: 없음. ✅
- **혼동 요소**: 노란 유약 기와·금빛 용마루·붉은 궁벽 바다·궁등·자금성·일본 천수각·주홍 도리이·현대 건물 없음. ✅
- 텍스트·워터마크 없음. ✅

> 메모: 오른쪽 먼 산허리에 작은 흰 구조물이 1개 보이지만 전체 인상을 해치지 않아 채택했다.
> 인물을 넣을 때는 `guides/prompts-ready.md`의 T09(16:9) 또는 T02(9:16)를 쓰면 된다.

---

## 4. `joseon_king_gonryongpo_9x16.png` · v0.2 신규

### 사용한 프롬프트 (생성 원문)

```
Vertical 9:16 photorealistic full-body portrait of a Korean Joseon king (18th-19th century, before the Korean Empire) seated on the carved wooden eojwa throne of Geunjeongjeon Hall of Gyeongbokgung Palace: he wears a deep crimson round-collared gonryongpo robe with a white inner collar peeking at the neck, wide rounded sleeves, a long silk goreum ribbon, and four round gold-embroidered five-clawed dragon badges on the chest, back and both shoulders; a carved jade plaque belt (okdae) wrapped in crimson silk with gold edging; a black two-tiered ikseongwan cap with two pairs of upright wing-like rear tabs; black leather ankle boots (mokhwa); he sits upright, hands on his knees, calm authoritative expression; the throne on a raised lotus-carved stone platform with a carved balustrade; directly behind him fills the wall a large Irworobongdo screen - a red sun in the sky on the right, a white full moon on the left, five blue-green mountain peaks with the tallest in the center, two white waterfalls, four red-trunked pine trees on rocks at both corners, stylized blue-green waves with white foam at the bottom; above the throne a gilded datjip canopy (bogae) with dense bracket sets and twin gold dragons around a flaming pearl; dark red-brown timber columns, restrained teal-green and cinnabar dancheong, paper lattice doors with soft warm light; symmetric straight-on composition, 50mm lens. Do not draw a yellow robe, mandarin collar, braided queue, Qing hat with peacock feather, Ming crown with hanging beads, Japanese sokutai, Chinese throne hall, Forbidden City, golden throne with yellow silk, red lanterns, or any text or watermark. Correct hands with five fingers.
```

### 검수 결과

- **포 색**: **대홍색(붉은색)** 곤룡포. 노란 황포 아님. ✅
- **깃·안깃**: 둥근 깃 단령, 목둘레에 흰 안깃이 살짝 보임. 변발·삭발·대금깃 없음. ✅
- **용보**: 가슴 원형 금사 오조룡보 1개 + 양어깨 원형 용보 2개가 보임(등 보는 좌면이라 안 보임). 발톱 5개로 읽힘. ✅
- **익선관**: 검은 2단 모체, 뒤의 양 각이 머리 위로 두 봉우리처럼 올라와 보임. 사모(수평 날개)도 청 궁모(공작 깃·홍색 술)도 아님. ✅
- **옥대**: 대홍색 띠에 중앙 청옥판 + 양옆 원형 옥판 장식. 조각(雕玉) 표현은 단순화됐으나 옥대 앵커 충족. ✅
- **신발**: 발등이 덮인 검은 목화(흑화) — 발목 높은 가죽신. ✅
- **어좌**: 금빛 용을 조각한 나무 의자, 연화대좌·난간·계단이 있는 높은 단상 위, 앞에 발받침. ✅
- **일월오봉도**: **해(붉은 원) 오른쪽, 달(흰 보름달) 왼쪽**, 중앙에 가장 큰 봉우리 + 좌우 두 봉우리씩(5봉), 봉우리 사이 **폭포 두 줄기**, 양쪽 구석 바위 위 **적송 두 그루씩(4그루)**, 아래 **비늘 물결 + 흰 물거품**. 청록·적·백·금의 진채. 교과서적 구성. ✅
- **보개(닫집)**: 다출목 금빛 공포, 중앙에 금룡 두 마리와 사이의 여의보주. ✅
- **배경**: 석간주 둥근 나무기둥, 청록+주사 단청, 회색 기단, 격자 창호의 은은한 빛. 노란 유약 기와·자금성·홍등 없음. ✅
- **손·얼굴**: 양손을 무릎에 올린 자세, 손가락 정상(엄지 일부 가려짐). 얼굴·수염 깨끗. 텍스트·워터마크 없음. ✅

> 메모: 익선관 뒤쪽의 양 대각·소각은 정면 구도라 두 개의 둥근 봉우리처럼 보인다(뒤에서 올라온 각의 윗부분). 옥대는 청옥판 1개+원형 장식으로 단순화됐고, 가슴 용보의 발톱은 해상도상 5개로 읽히지만 아주 선명하지는 않다. 재생성 없이 채택.

---

## 5. `joseon_queen_jeogui_9x16.png` · v0.2 신규

### 사용한 프롬프트 (생성 원문)

```
Vertical 9:16 photorealistic full-body portrait of a Korean Joseon queen (Korean Empire period, late 19th-early 20th century) standing formally in a Joseon palace hall wearing jeogui, her highest ceremonial robe: a deep indigo silk robe densely woven with round pheasant medallions, wide sleeves ending in matching pheasant roundels, a straight front opening like a long vest, back hem slightly longer than the front, and four round gold-thread five-clawed dragon badges on the chest, back and both shoulders; a long rectangular pale-blue pyeseul panel hanging from the waist over a deeply pleated indigo skirt; a long silk daedae sash tied at the waist with jade pendants and a tasseled husu hanging behind; a richly embroidered hapi stole draped around the neck falling in a semicircle on the back and in two straight panels down the front fastened with a gold pendant; on her head a tall triangular black wig (daesu) widening toward the shoulders with two white jade phoenix hairpins sticking out sideways at both ends, a white jade butterfly tteoljam at the centre front, two round jade tteoljam at each side and pearl pins; blue beoseon and blue silk shoes; hands folded in front, calm dignified expression; behind her dark red-brown timber columns, restrained teal-green and cinnabar dancheong, white hanji-paper lattice doors; soft window light, 85mm portrait lens. Do not draw a Chinese phoenix crown with dangling beads, Ming empress dragon robe, hanfu, kimono, wide obi, uchikake, western tiara, veil, yellow imperial robe, Forbidden City, red lanterns, or any text or watermark. Correct hands with five fingers.
```

### 검수 결과

- **적의 색·문양**: **심청색(짙은 남색)** 비단에 **원형 꿩(적) 무늬**가 소매·자락 전체에 일정 간격으로 직조됨. ✅
- **보**: 가슴 중앙 원형 오조룡보 + 양어깨 원형 금사 용보 2개(등 보는 좌면이라 안 보임). ✅
- **하피**: 목에서 가슴·치마 끝까지 두 줄로 곧게 내려오는 금수 장식 띠(운하·적문 자수), 가슴 위 금추자로 맺음. ✅
- **폐슬**: 허리에서 무릎 아래까지 내려오는 연청색 장방형 패널, 금직 문양. ✅
- **대대·패옥·후수**: 허리 오른쪽에 옥패(청옥·청록 구슬)와 술을 단 긴 대대·후수. ✅
- **치마**: 심청색 잔주름 치마, 허리에서 풍성하게 퍼짐. ✅
- **대수**: 검은 땋은머리 가발을 삼각형으로 높이 쌓아 어깨까지 넓어짐. ✅
- **봉잠**: 좌우 끝에 흰 옥 봉황 형태 비녀가 양옆으로 뻗침. ✅
- **떨잠**: 앞 중심에 흰 옥 나비 떨잠, 양옆에 원형 청옥 떨잠(산호·진주 장식), 정수리에 금빛 장잠. 이마 위 진주·산호 비녀. ✅
- **신발**: 청색 버선 + 청색 비단신(청석 계열). ✅
- **배경**: 석간주 나무기둥, 청록+홍색 단청, 한지 바른 격자 창호·8짝 분합문, 마루. 창밖으로 회색 기와지붕이 살짝 보임. ✅
- **혼동 요소**: 중국 봉관(술 늘어뜨린 관), 한푸·유군, 기모노·오비·후리소데, 서양 티아라, 베일, 황포 없음. ✅
- **손**: 가슴 앞에 모은 자세, 손가락 정상. 텍스트·워터마크 없음. ✅

> 메모: 하피의 뒷면 반원 드리움과 후수·상(裳)의 뒷자락은 정면 구도라 보이지 않는다. 적의 앞자락은 여며지지 않고 곧게 내려오는 배자형으로 잘 나왔다. 머리 장식은 봉관이 아니라 대수(봉잠·떨잠)로 정확히 분리되어 나왔다. 재생성 없이 채택.

---

## 6. `joseon_military_gugunbok_9x16.png` · v0.3 신규

### 사용한 프롬프트 (생성 원문)

```
Vertical 9:16 photorealistic full-body portrait of a Korean Joseon dynasty military officer in gugunbok ceremonial uniform standing in front of a Joseon dongheon local government hall: a black felt jeollip hat with a wide upturned brim, a red silk tassel and a peacock feather with amber beads on the crown; a narrow-sleeved dark indigo dongdari under-robe; over it a sleeveless dark navy jeonbok coat with a round collar and deep side slits; a long indigo jeondae sash wound around the waist; a curved hwando saber in a lacquered scabbard at his hip and a wooden baton; black leather boots; upright military posture, one hand resting on the sash, calm stern face; behind him a single-storey Joseon dongheon hall with grey unglazed giwa tiles, whitewashed ridge, wide wooden porch and teal-green and cinnabar dancheong, a granite courtyard and low tile-topped walls; clear morning light, 85mm portrait lens, authentic Korean Joseon military dress. Do not draw samurai armor, kabuto helmet, katana, ashigaru, sashimono banner, Ming soldier, Qing bannerman, braided queue, peacock feather court hat, mandarin jacket, kimono, hakama, European armor. No text, no watermark, correct hands with five fingers.
```

### 검수 결과

- **전립**: 검은 펠트 넓은 챙, 붉은 술, 왼쪽으로 뻗은 공작 깃, 꼭지 금빛 장식 + 호박 구슬, 이마 위 갓끈 구슬줄. 사무라이 가부토·청 삭갑 아님. ✅
- **동다리**: 좁은 소매의 붉은 속옷이 전복 아래로 보임(대비용 붉은 색). 전립·전복·전대·환도 조합상 구군복으로 읽힘. ✅
- **전복**: 소매 없는 남색 반비의, 둥근 깃, 옆트임. ✅
- **전대**: 허리에 감은 긴 남색 천 띠, 한 손을 올린 자세. ✅
- **환도**: 허리 왼쪽에 매단 굽은 칼, 호장(칼자루)·술 장식. 카타나 아님. ✅
- **신발**: 검은 가죽 장화(목화). ✅
- **배경**: 회색 무유 기와 팔작지붕, 흰 양성 마루, 청록+주사 단청, 목조 대청과 툇마루, 화강암 마당, 낮은 기와 담장 — 동헌·관아 계열. ✅
- **얼굴·손**: 수염 있는 장년 남성, 표정 차분. 손가락 정상(한 손은 띠에 올려 손등 일부 가려짐). ✅
- **혼동 요소**: 사무라이 갑옷·카부토·카타나·아시가루·사시모노·명/청 군인·변발·만다린 재킷·기모노 없음. 텍스트·워터마크 없음. ✅

> 메모: 동다리 소매가 붉은색으로 대비되게 나왔고, 전립 앞에 금빛 원장식이 추가됐다. 유물마다 소매 색·전립 장식이 달라 앵커(전립·전복·전대·환도)를 모두 만족하므로 채택.

---

## 7. `joseon_child_saekdong_9x16.png` · v0.3 신규

### 사용한 프롬프트 (생성 원문)

```
Vertical 9:16 photorealistic full-body portrait of a cheerful Korean toddler about one year old in a traditional Joseon dolbok for the first birthday, standing in a sunlit hanok courtyard: a bright yellow jeogori with white dongjeong collar band and vibrant five-color saekdong striped sleeves in blue, red, yellow, white and deep indigo; a full crimson pleated chima; a red embroidered doldae sash with tiny lucky pouches; on the head a black bokgeon headdress with ties (or a gulle with a red daenggi ribbon); white quilted taraebeoseon socks with embroidered toes and red silk shoes; chubby cheeks, joyful smile, hands safely held with correct fingers; behind the child a hanok house with grey tiled roof, white hanji-paper lattice doors, earthen yard and a persimmon tree; warm soft afternoon sunlight, 85mm portrait lens, authentic Korean hanbok. Do not draw kimono, hanfu, qipao, Japanese hakama, Chinese child robe, western baby dress, modern clothes, deformed hands, extra fingers, distorted face. No text, no watermark.
```

### 검수 결과

- **색동 소매**: 청·적·황·백·남(자주) 5색 띠가 좌우 소매에 뚜렷하게 보임. ✅
- **저고리**: 노랑 겹저고리, 흰 동정, 짧은 고름. ✅
- **치마**: 다홍 잔주름 치마, 허리 높이. ✅
- **돌띠·주머니**: 허리 앞 자수 장식 띠 + 금박/자수 주머니와 술. ✅
- **머리**: 검은 바탕에 금사 자수가 들어간 복건 계열 관모(뒤로 검은 띠 늘어짐). 굴레·조바위는 아니지만 돌복 복건으로 읽힘. ✅
- **버선·신발**: 흰 타래버선(솜 누비 질감) + 꽃 수놓은 다홍 꽃신. ✅
- **표정·손**: 만 1세 전후 얼굴, 환하게 웃음. 양손을 든 자세로 손가락 정상(5개). ✅
- **배경**: 회색 기와지붕, 목조 처마와 툇마루, 한지 격자 창호, 흙마당, 감나무 열매 — 한옥 안채 마당. ✅
- **혼동 요소**: 기모노·한푸·치파오·일본 하카마·중국 아동복·현대 아동복 없음. 텍스트·워터마크 없음. ✅

> 메모: 관모가 굴레 대신 금사 자수 복건 계열로 나왔고, 돌띠가 넓은 자수 전대로 표현됐다. 아이 돌복의 핵심 앵커(색동·다홍 치마·돌띠·버선·꽃신)는 모두 만족하므로 채택.

---

## 8. `jeju_garot_stonewall_9x16.png` · v0.3 신규

### 사용한 프롬프트 (생성 원문)

```
Vertical 9:16 photorealistic full-body portrait of a Korean Jeju island woman wearing authentic garot workwear walking along a Jeju coastal path: a stiff reddish-brown persimmon-dyed cotton jeok-sam jacket with a simple band collar and cloth ties, loose matching galjungi trousers with the trouser legs tied at the ankle, a simple cloth headscarf, straw shoes; the fabric is matte brick-brown, hand-dyed with uneven ochre tones and slightly stiff like leather; she walks beside a low winding wall of porous black volcanic basalt stones (doldam) with small gaps, a Jeju thatched choga house with a low roof netted with straw ropes and basalt walls behind her, wind-bent silver grass and the sea horizon beyond; brisk coastal wind, silver overcast light with a break of sun, 35mm lens, authentic Korean Jeju folk dress. Do not draw kimono, Okinawan bingata, Ryukyu robe, hanfu, Chinese farmer robe, modern raincoat, plastic, bright synthetic colors. No text, no watermark, correct hands with five fingers.
```

### 검수 결과

- **갈옷 색·질감**: 감물 들인 붉은 갈색(벽돌빛·홍시빛), 무광의 살짝 뻣뻣한 무명 질감, 얼룩진 황갈색 톤. ✅
- **상의**: 단순한 교령에 고름·단추 여밈, 소매 통 넓은 저고리형 갈적삼. ✅
- **하의**: 같은 감색의 홑바지형 갈굴중이, 발목에 끈으로 묶음. ✅
- **머리·신발**: 베 두건(머리수건), 짚신 계열 신. ✅
- **얼굴·손**: 중년 여성의 자연스러운 얼굴, 양손 정상. ✅
- **돌담**: 검고 다공질인 현무암 막쌓기, 돌 사이 구멍이 살아 있고 구불구불한 돌담길. ✅
- **초가**: 지형보다 낮은 초가, 황금빛 새 지붕에 밧줄 그물(새줄), 현무암 벽체. ✅
- **배경**: 은회색 바다·억새·바람 — 제주 해안. ✅
- **혼동 요소**: 오키나와 붉은 기와·류큐 복식·일본 민카·한푸·중국 농부복·현대 우비 없음. 텍스트·워터마크 없음. ✅

> 메모: 상의 앞자락 아래에 작은 패치 주머니가 1개 보이고(전통 갈적삼은 주머니 없음), 겉옷이 약간 셔츠처럼 보이는 부분이 있다. 다만 갈색 감물·돌담·초가·새줄·베 두건·짚신 등 핵심 요소는 정확하므로 채택했다. 주머니를 지우려면 프롬프트에 `plain and without pockets`를 상의 문장 뒤에 바로 붙여 다시 생성하면 된다.

---

## 9. `joseon_gat_jurip_9x16.png` · v0.3.2 (20~30대 훈남 버전 재생성)

### 사용한 프롬프트 (생성 원문 · 2026-12-26 재생성)

```
Vertical 9:16 photorealistic full-body portrait of a handsome Korean man in his mid-to-late twenties, clean-shaven, with a calm charismatic K-drama sageuk officer gaze and natural realistic skin showing fine pores, standing in a Joseon palace stone courtyard next to a grey-tiled palace wall: on his head a jurip, a Korean gat lacquered in dark vermilion red, with a cylindrical crown of fine translucent horsehair and bamboo ribs, slightly wider at the base and glowing faintly in the light, and a wide gently curved upturned brim; a black horsehair manggeon mesh headband with a thick lower band at the forehead, a neat topknot visible through the crown, and a beaded chin cord of amber beads with a thin black silk tie under the chin; a deep navy Joseon cheollik over-robe with crimson collar trim and crimson inner sleeves, a wide black leather belt with silver-plated round plaques, black leather mokhwa boots; upright stance, one hand resting on his belt; behind him a long grey giwa-tiled palace wall on a granite base and a quiet stone-paved courtyard, pine branches above; soft overcast morning light, 85mm portrait lens, natural film photograph skin texture, subtle natural imperfections, cinematic, authentic Korean Joseon jurip. Do not draw an older man, no beard, no mustache, no grey hair, no plastic airbrushed skin, no waxy doll-like face, no heavy makeup, no glossy AI skin, no Qing court hat, no feathered mandarin hat, no red-tasseled conical hat, no peacock feather, no Japanese samurai helmet, no kabuto, no jingasa, no eboshi, no kimono, no hanfu, no Western hat. No text, no watermark, correct hands with five fingers.
```

### 검수 결과

- **인물·나이**: 20대 후반의 잘생긴 한국 남성, 깔끔한 면도(수염·수구레 없음), 차분하고 카리스마 있는 K-사극 무관의 시선. 피부는 미세한 음영·결이 살아 있는 자연스러운 필름 사진 질감으로, 플라스틱·인형 같은 AI 광택이나 진한 메이크업 없음. ✅
- **주립 구조**: 흑립과 같은 2부 구조(원통형 모옥 + 넓고 완만하게 올라간 양태)가 **짙은 주홍·적갈색 옻칠**로 표현됨. 모옥에는 가는 세로 살과 가로 띠의 직조 결(말총·죽사 질감)이 비치고, 안쪽에 상투 윤곽이 어둡게 보임. 정수리 위 작은 꼭지 있음. ✅
- **망건**: 갓 아래 이마를 두른 검은 망건 띠(편자)와 관자놀이 쪽 검은 그물 결이 보임. ✅
- **갓끈**: 호박 구슬이 갓 양옆에서 볼 옆으로 내려와 가슴 앞에서 둥글게 이어지는 구슬 갓끈. 턱 아래에는 가는 검은 실끈을 매듭지어 늘어뜨림. ✅
- **복식**: 짙은 감색 철릭형 관복, 자주색 깃 트임과 안소매, 흰 동정, 가슴 고름 매듭, 은빛 원판(은판) 장식이 달린 넓은 검은 가죽 허리띠, 검은 목화(가죽 장화). ✅
- **자세·손**: 허리띠에 올린 왼손 엄지·네 손가락 정상, 늘어뜨린 오른손도 손가락 정상(손톱까지 자연스러움). ✅
- **배경**: 회색 무유 기와 궁장(담장)과 화강암 기단, 궁궐 전각 지붕, 박석 마당, 소나무 가지. ✅
- **혼동 요소**: 청 삭갑(공작 깃·붉은 술·정자), 만다린 모, 베트남 관모, 일본 가부토·사무라이·에보시·진가사, 기모노, 한푸, 서양 모자 없음. 텍스트·워터마크 없음. ✅

> 메모: 20~30대 훈남 버전으로 다시 뽑으면서도 브리프의 "넓은 양태 + 장식 없는 호박 구슬 갓끈" 사양은 그대로 유지해 호수·공작 깃 입식이 없는 **간략형 주립**으로 생성했다. 갓끈 구슬이 가슴 위에서 U자로 모여 목걸이처럼 보이는 점, 모옥이 다소 낮고 양태가 넓은 점은 이전 v0.3.2 컷과 같다. 얼굴·손·복식 구조에 결함이 없어 채택. 입식이 들어간 버전이 필요하면 `guides/gat-guide.md` 4-2 프롬프트를 그대로 쓰면 된다.

---

## 10. `joseon_gat_baengnip_9x16.png` · v0.3.2 (20~30대 훈남 버전 재생성)

### 사용한 프롬프트 (생성 원문 · 2026-12-26 재생성)

```
Vertical 9:16 photorealistic full-body portrait of a handsome Korean man in his mid-to-late twenties, clean-shaven, with a serene dignified expression and natural realistic skin showing fine pores, standing calmly outside a quiet hanok courtyard gate: on his head a baengnip, a white Korean gat with the same two-part gat shape as a black gat, a cylindrical crown and a wide gently upturned brim, entirely covered in matte off-white coarse hemp cloth stretched over a fine bamboo frame; a white cloth mourning headband at the forehead and a neat black topknot; a plain off-white unbleached coarse hemp mourning durumagi robe with a white overlapping collar, white cloth ties and wide sleeves, matching loose white hemp trousers tied at the ankle, white beoseon socks and simple dark shoes; hands clasped quietly in front; behind him a low grey giwa-tiled hanok wall and a quiet earthen courtyard with bare winter trees; pale overcast winter light, 85mm portrait lens, natural film photograph skin texture, subtle natural imperfections, cinematic, authentic Korean Joseon mourning attire. Do not draw an older man, no beard, no mustache, no grey hair, no plastic airbrushed skin, no waxy doll-like face, no heavy makeup, no glossy AI skin, no white fedora, no cowboy hat, no bucket hat, no sun hat, no chef hat, no nurse cap, no nun veil, no hachimaki, no Japanese white headband, no Chinese white mourning cap, no kasa, no kimono, no hanfu, no modern black mourning ribbon. No text, no watermark, correct hands with five fingers.
```

### 검수 결과

- **인물·나이**: 20대 후반의 잘생긴 한국 남성, 깔끔한 면도, 차분하고 정갈한 표정. 피부는 자연스러운 톤과 음영이 살아 있고 AI 광택·진한 메이크업 없음. ✅
- **백립 구조**: 흑립과 같은 원통형 모옥 + 넓고 완만히 올라간 양태가 **미표백 대마(삼베) 베**로 덮임. 모옥 표면의 성근 베 직조 결과 양태 밑면의 방사형 대나무 살 결이 비침. ✅
- **머리 띠**: 이마를 감싸는 흰 베 띠(포망 계열)와 귀 위로 넘긴 검은 머리. 상투는 모옥 안에 들어가 보이지 않음. 턱 아래로 내려온 흰 끈이 목 앞에서 매듭지어짐. ✅
- **상복(삼베)**: 미표백 베의 두루마기형 상복 — 흰 동정·교령 깃, 넓은 두리소매, 가슴 앞 흰 고름 매듭. 같은 베 바지에 발목 끈(행전 계열), 흰 버선 + 짙은 가죽신(코 부분 검은 보강). ✅
- **얼굴·손**: 가슴 앞에 모은 두 손 — 위로 올린 손의 엄지와 네 손가락이 정상. 다만 작은 크기에서는 손가락 경계가 다소 뭉개져 보임(손가락 수·방향 이상 없음). ✅
- **배경**: 회색 기와지붕의 한옥 대문과 목조 기둥, 흙·돌 담장, 마른 겨울 나무, 흙 마당 — 조용한 겨울 한옥 마당. ✅
- **혼동 요소**: 서양 흰 페도라·카우보이 모자·버킷햇·썬햇·간호사 모자·셰프 모자·수녀 베일, 일본 하치마키·가사, 중국 흰 상복 모자, 기모노, 한푸, 현대 검은 상장 리본 없음. 텍스트·워터마크 없음. ✅

> 메모: 20~30대 훈남 버전으로 재생성. 브리프의 "white cloth-covered / off-white baengnip + white cloth band + coarse hemp sambe" 사양을 모두 만족한다. 흰 베 띠가 이마를 두르고 턱끈이 목 앞에서 매듭지어지는 형태로, 가이드 4-3의 "white cloth band instead of a black manggeon"과 일치한다. 배경·구도는 이전 v0.3.2 컷과 거의 같고 인물만 20대 후반 면도 버전으로 바뀌었다. 결함 없어 채택.

---

## 11. `joseon_gat_satgat_9x16.png` · v0.3.2 (20~30대 훈남 버전 재생성)

### 사용한 프롬프트 (생성 원문 · 2026-12-26 재생성)

```
Vertical 9:16 photorealistic full-body portrait of a handsome Korean man in his mid-to-late twenties, clean-shaven, with a subtle windswept natural look and natural realistic skin showing fine pores, a Joseon traveler walking along a misty mountain dirt trail: on his head a satgat, an authentic finely woven Korean conical hat woven from split bamboo and reed strips, a single seamless steep-to-medium cone from a small bound peak down to a wide edge, natural tan-brown weave with a dark bound rim along the wide edge, shading his face, a simple natural linen cord tied under his chin; a humble undyed off-white hemp durumagi robe tied with a cloth goreum, loose pale hemp trousers tied at the ankle, straw jipsin sandals, a small linen cloth bundle slung over one shoulder, a wooden staff in one hand; a dirt path winding between tall red pines and low granite rocks with thin morning mist, distant green mountain ridges; cool diffused dawn light, 85mm portrait lens, natural film photograph skin texture, subtle natural imperfections, cinematic, authentic Korean Joseon satgat. Do not draw an older man, no beard, no mustache, no grey hair, no plastic airbrushed skin, no waxy doll-like face, no heavy makeup, no glossy AI skin, no Japanese samurai kasa, no sugegasa, no jingasa, no Vietnamese non la, no flat palm-leaf cone, no Chinese douli, no wuxia veil hat, no bamboo hat with hanging gauze, no straw sombrero, no cowboy hat, no pith helmet, no kimono, no hakama. No text, no watermark, correct hands with five fingers.
```

### 검수 결과

- **인물·나이**: 20대 후반의 잘생긴 한국 남성, 깔끔한 면도, 바람에 살짝 흐트러진 머리카락과 차분한 시선. 피부는 자연스러운 톤·결이 살아 있고 AI 광택 없음. ✅
- **삿갓 구조**: 대오리·갈대를 촘촘히 결은 **한 덩어리 원뿔**(모자집·양태 구분 없음). 꼭대기 꼭지에서 넓은 가장자리까지 매끄럽게 내려오며, 가는 방사형 살과 촘촘한 가로 결이 뚜렷. 가장자리 둘레에 짙은 갈색의 **대나무 테두리**. 중간~깊은 원뿔로, 이마 위를 덮어 얼굴에 그늘이 짐. ✅
- **턱끈**: 갓 안쪽에서 턱 아래로 내려와 목 앞에서 매듭짓고 짧게 늘어뜨린 자연 소재 베 끈. ✅
- **복식**: 미표백 베의 두루마기형 겉옷(교령·흰 안깃, 가슴 앞 고름 매듭), 같은 베 바지(발목 끈), 발목 행전 위에 **짚신**(볼끈·코끈 있는 짚신, 맨발 착용). ✅ (참고: 이번 컷은 버선 없이 맨발에 짚신)
- **소품·분위기**: 어깨에 멘 미표백 베 보따리(가슴 앞 매듭), 오른손의 나무 지팡이 — 소박한 조선 여행자. ✅
- **배경**: 소나무 숲 산길, 화강암 바위, 안개 낀 능선 — 한국 산세. ✅
- **손**: 지팡이를 쥔 오른손 엄지·네 손가락 정상, 늘어뜨린 왼손도 정상. ✅
- **혼동 요소**: 일본 스게가사·가사·진가사·사무라이, 베트남 논라(매끈한 잎 하나), 중국 두립, 무협 베일·망사, 밀짚 솜브레로·카우보이·피스 헬멧, 기모노·하카마 없음. 텍스트·워터마크 없음. ✅

> 메모: 20~30대 훈남 버전으로 재생성. 브리프의 "steep-to-medium conical bamboo/reed weave, dark edge rim, natural linen chin strap" 사양에 맞춘 **맑은 안개 산길 여행자 변형**이다. 다만 동아시아 원뿔형 모자의 공통 실루엣은 남으므로, 다른 문화 모자와 더 확실히 분리하려면 `steep deep umbrella cone`, `dark bound rim`, `coarse split-bamboo weave`, `Korean Joseon satgat` 토큰을 유지할 것. 보따리 천이 이전 컷의 푸른 조각 대신 미표백 베로 나왔고, 버선 대신 맨발에 짚신을 신었으나 모두 브리프 범위 안이며 핵심 앵커(한 덩어리 원뿔·짙은 테두리·베 턱끈·미표백 베 두루마기·지팡이·짚신)를 만족한다. 결함 없어 채택.
