# Samples · 검증용 AI 생성 샘플 (3장)

모든 샘플은 `images` 명령으로 **프롬프트만으로** 생성한 AI 이미지이며 실제 유물·유적 사진이 아닙니다.
`guides/anti-confusion-negative.md`의 7점 체크리스트로 육안 검수했습니다. (생성·검수: 2026-12-26)

| 파일 | 크기 | 비율 | 내용 |
|---|---|---|---|
| `joseon_woman_dangui_9x16.png` | 756×1344 | 9:16 | 조선 여성 당의/치마저고리 + 족두리·화관 계열 관, 한옥 배경 |
| `joseon_scholar_dopo_9x16.png` | 756×1344 | 9:16 | 조선 선비 도포 + 흑립(갓)·망건, 사랑채 툇마루 |
| `joseon_palace_background_9x16.png` | 756×1344 | 9:16 | 조선 고궁 정전(근정전 계열) 배경, 인물 없음 |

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
