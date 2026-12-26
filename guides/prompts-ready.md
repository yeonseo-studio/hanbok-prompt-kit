# Ready-to-Paste Prompts · 실전 프롬프트 10종 (v0.1)

`9:16` 숏폼과 `16:9` 시네마틱용 **바로 복붙하는** 프롬프트 템플릿.
Flow / Veo / Midjourney / Nano Banana / Stable Diffusion 어디에나 쓸 수 있게 **Positive 영문 블록 + Negative 영문 블록 + 모델별 꼬리표**로 나눴다.
모든 문장은 `data/catalog.json` 과 `data/palace-backgrounds.json` 의 검증 항목에서 조립했다.

## 조합 공식

```
[주제 블록: 인물·한복] + [배경 블록: 궁궐/한옥] + [빛·렌즈·움직임] + [POSITIVE ANCHOR] 
NEGATIVE: [전역 네거티브] + [항목별 네거티브] + [배경별 네거티브]
```

- **9:16** = `--ar 9:16` (Midjourney) · 세로 1080×1920 · 피사체 전신/무릎 위, 하단 여백은 자막 자리로 비워 둔다.
- **16:9** = `--ar 16:9` · 가로 1920×1080 · 인물은 좌측 1/3, 궁궐 지붕·처마는 상단 1/3에 둔다.
- 영상(Flow/Veo)은 끝에 카메라 문장을 붙인다: `slow dolly-in, 24fps, gentle wind moves the goreum and skirt hem`.

---

## T01 · 조선 선비 도포 + 흑립 · 9:16 (한옥 사랑채 툇마루)

**용도** 사극 인물 소개 숏폼 · **배경** 한옥 사랑채·툇마루

**Positive**
```
A Korean Joseon dynasty scholar (seonbi) in his late twenties, full-body vertical 9:16 portrait, wearing a white dopo robe with a straight collar crossing left over right, very wide rounded sleeves, a long goreum ribbon and an ankle-length hem with a layered back panel; black gat (heungnip) with a cylindrical crown and wide gently upturned brim over a black manggeon headband and neat topknot; white beoseon and taesahye shoes; standing on the wooden toenmaru veranda of a hanok sarangchae, grey tiled roof and white hanji-paper lattice doors behind him, a pine branch at the edge of frame, holding a folded bamboo fan; soft morning sunlight, shallow depth of field, 85mm lens, calm dignified expression, authentic Korean hanbok.
```
**Negative**
```
kimono, wide obi, hanfu, Chinese taoist robe with yin-yang symbol, Ming official robe, samurai topknot, Chinese queue, bamboo conical hat, modern glasses, hakama, text, watermark, extra fingers, deformed hands
```
**메모** 어깨선을 정면으로, 소매는 팔을 벌리지 말고 자연스럽게 늘어뜨린다. Midjourney는 끝에 `--ar 9:16 --style raw --no kimono, obi, hanfu, conical hat` 를 붙인다.

---

## T02 · 궁중 여성 당의 · 9:16 (경복궁 향원정 · 한복+고궁 결합)

**용도** 궁중 로맨스·사극 티저 · **배경** 경복궁 향원정

**Positive**
```
A Korean Joseon dynasty royal woman in a green silk dangui, vertical 9:16 full-body shot: knee-length over-jacket with a white dongjeong collar band, deep side slits from the armpit, rounded front hem corners that curl inward, long silk goreum ribbon and subtle gold-foil pomegranate patterns, worn over a full pleated crimson chima; hair in a low chignon with a binyeo hairpin and a small black jokduri; norigae tassel at the waist, white beoseon and kkotshin; she stands on a stone path beside a lotus pond with a hexagonal two-storey pavilion in the background — grey tiled six-sided roof with a ceramic finial, timber lattice windows and restrained teal-green and cinnabar dancheong; soft dawn mist, reflections on water, 50mm lens, gentle dignified walk, authentic Korean hanbok and Joseon palace.
```
**Negative**
```
kimono, wide obi sash, obi bow, hanfu, ruqun, long trailing ribbons, floor-sweeping robe, uchikake, Chinese phoenix crown, yellow glazed roof, Forbidden City, Chinese lake pavilion, octagonal pagoda, stone lantern, torii, text, watermark
```
**메모** 향원정 육각지붕과 절병통이 화면 위쪽 1/3에 들어오게. "no people"가 아니므로 배경에는 다른 인물을 넣지 않는다.

---

## T03 · 혼례 활옷 신부 · 9:16 (안채 마당)

**용도** 전통 혼례·웨딩 숏폼 · **배경** 조선 한옥 안채 마당

**Positive**
```
A Korean Joseon dynasty bride in a hwarot wedding robe, vertical 9:16 three-quarter full-body portrait: crimson silk robe densely embroidered with peonies, lotus, peaches, paired white cranes, butterflies and nine phoenixes, wide sleeves with colorful saekdong stripes and long white hansam cuffs, matched center-front collar, pale neck band, back hem longer than the front; a glimpse of blue inner lining; black jokduri over a low chignon with binyeo, white beoseon and embroidered kkotshin; hands folded in front; standing in the earthen inner courtyard of a hanok anchae with dark onggi jars on a stone terrace, grey tiled roof and white hanji-paper lattice doors behind her; warm golden late-afternoon light, soft bokeh, 85mm portrait lens, calm ceremonial mood, authentic Korean hanbok.
```
**Negative**
```
uchikake, kimono, wide obi, Chinese red wedding dress, qun kwa, phoenix crown with long tassels, hanfu, western wedding gown, white veil, bouquet of roses, Japanese shrine, torii, text, watermark
```
**메모** 자수 문양이 과도하게 3D 금속처럼 번쩍이지 않게 "silk thread embroidery"를 유지. 손을 가슴 위에 모은 자세.

---

## T04 · 사극 코믹 콩트 · 9:16 (툇마루)

**용도** 숏폼 코믹 사극(병맛·상황극) · **배경** 한옥 사랑채 툇마루

**Positive**
```
Comedic Korean historical drama still, vertical 9:16: a young Joseon woman in a very short pale-pink jeogori with white dongjeong and long goreum over a full crimson chima, hair in a low jjokmeori chignon with a binyeo, caught mid-gasp with wide comic eyes and one hand on her cheek; behind her a Joseon scholar in a pale blue dopo and black gat freezes with his mouth open, a paper fan slipping from his hand; both on the wooden toenmaru of a hanok sarangchae, grey tiled roof and hanji lattice doors, a ceramic jar tipped at the edge of the frame; bright even daylight, exaggerated slapstick expressions, dynamic but readable composition, 35mm lens, authentic Korean hanbok and hanok, playful mood.
```
**Negative**
```
kimono, obi, hanfu, ruqun, modern clothes, glasses, smartphone, anime face, grotesque face, extra limbs, deformed hands, yellow Chinese roof, torii, text, watermark
```
**메모** 표정은 과장해도 복식 구조(동정·고름·치마)는 유지. 자막은 하단 1/4에 넣을 빈 공간 확보.

---

## T05 · 모던 퓨전 한복 · 9:16 (경복궁 담장·도심)

**용도** 라이프스타일·한복 데일리 · **배경** 경복궁 기와 담장 + 현대 거리

**Positive**
```
Modern fusion hanbok street look, vertical 9:16 full-body portrait: a young Korean woman wearing a contemporary hanbok — a shortened pastel jeogori with white dongjeong and a single long goreum ribbon, curved baerae sleeves, paired with a full midi-length pleated chima in deep indigo and modern white sneakers; a small norigae tassel at the waist; hair in a loose low bun with a simple binyeo; she walks along a sunlit street beside the long grey-stone wall of a Joseon palace topped with grey giwa tiles and inlaid flower motifs, a tiled roof peeking above the wall, modern city softly blurred in the far background; bright natural light, clean fashion editorial styling, 50mm lens, confident casual expression.
```
**Negative**
```
kimono, yukata, wide obi, obi bow, geta, hanfu, ruqun, long trailing ribbons, high heels, Chinese red palace wall, yellow glazed wall top, Japanese castle wall, text, watermark, extra fingers
```
**메모** 퓨전이라도 **동정·고름·배래**는 유지해야 한복으로 읽힌다. 담장은 자경전 꽃담처럼 무늬 패널을 고정.

---

## T06 · 시네마틱 궁중 연회 — 경회루 · 16:9 (한복+고궁 결합)

**용도** 사극 오프닝·시네마틱 영상 · **배경** 경복궁 경회루

**Positive**
```
Cinematic 16:9 wide shot of a Joseon palace banquet at Gyeonghoeru Pavilion, Gyeongbokgung: a grand two-storey Korean pavilion with grey tiled hip-and-gable roof and softly upturned eaves standing on a stone island in a large rectangular palace pond, square granite lower columns and timber upper columns, stone balustrades with carved animal posts, three stone bridges, two small pine-covered islets, restrained teal-green and cinnabar dancheong under the eaves; on the upper floor, a Joseon king in a crimson gonryongpo with a round gold dragon badge and jade belt sits at the center, noblewomen in green dangui and full crimson chima kneel at low tables with brass bowls and wine cups, scholars in white dopo and black gat stand along the railing; calm water reflections, late afternoon golden light, slow dolly-in, 24fps, gentle breeze moves the silk sleeves and goreum, authentic Korean hanbok and Joseon palace architecture.
```
**Negative**
```
yellow glazed roof, golden pavilion, Forbidden City, Chinese lake pavilion, Chinese emperor robe, Qing dragon robe, palace lantern arrays, red lanterns everywhere, Japanese castle, torii, kimono, wide obi, hanfu, modern tourists, text, watermark
```
**메모** 왕의 곤룡포는 **붉은색·오조원룡보·익선관**으로 고정. 경회루 누각과 연못 반영이 화면의 60% 이상을 차지하게.

---

## T07 · 고궁 배경 only — 근정전 · 16:9 (인물 없음)

**용도** 배경 소스·기술 데모·썸네일 · **배경** 경복궁 근정전

**Positive**
```
Cinematic 16:9 establishing shot of Geunjeongjeon Hall, Gyeongbokgung Palace, Seoul, with no people: a stately two-storey Korean hip-and-gable palace hall with a grey-charcoal tiled roof, whitewashed ridge line, upturned eave corners and gently sagging mid-eave, dense teal-green and cinnabar dancheong bracket clusters, dark red-brown round wooden columns, standing on a two-tier granite stone platform with carved stone balustrades and zodiac animal posts, a phoenix relief on the central stair ramp, a wide courtyard paved with rough rectangular bakseok stones and rank stones along the central path, low corridor buildings enclosing the yard, pine-covered mountain behind; clear autumn morning light, light mist, slow crane shot upward, 24fps, authentic Korean Joseon palace architecture, no yellow roofs, no Chinese palace, no Japanese castle.
```
**Negative**
```
people, tourists, yellow glazed roof, golden roof, Forbidden City, Chinese palace lanterns, endless red columns, Japanese castle, tenshu, torii gate, modern buildings, power lines, cars, text, watermark, signature
```
**메모** 샘플 `samples/joseon_palace_background_9x16.png` 의 가로 버전. 인물이 꼭 필요하면 "a tiny distant silhouette in white hanbok" 정도만.

---

## T08 · 조선 한옥 안채 일상 — 여성 치마저고리 · 16:9

**용도** 생활 사극·음식·문화 콘텐츠 · **배경** 한옥 안채·마당

**Positive**
```
Cinematic 16:9 slice-of-life scene in a Joseon dynasty hanok anchae: a woman in a very short songhwa-yellow jeogori with white dongjeong, curved baerae sleeves and a long goreum ribbon, over a full crimson chima, hair in a low jjokmeori chignon with a binyeo, crouches beside a stone terrace of dark onggi jars in the earthen inner courtyard, lifting a lid with both hands; behind her a single-storey hanok with grey tiled roof, deep overhanging eaves, ochre plaster walls, timber posts on granite stones and white hanji-paper lattice doors; a wooden daecheong floor with cushions, a small persimmon tree, low stone steps, soft morning light after rain, puddles reflecting the roof, gentle camera slide, 24fps, authentic Korean hanbok and hanok architecture, quiet warm mood, no Japanese tatami, no Chinese courtyard.
```
**Negative**
```
kimono, wide obi, hanfu, Japanese house, tatami, shoji and engawa, Chinese siheyuan, yellow roof, modern furniture, plastic, tourists, text, watermark, extra fingers
```
**메모** 항아리·장독대·한지 문이 한옥임을 확실히 알려준다. 음식 장면이면 "brass bowls, fermented paste jars" 정도를 추가.

---

## T09 · 궁중 처녀 차림 당의 + 근정전 월대 · 16:9 (한복+고궁 결합)

**용도** 사극 드라마 예고·인물 대비 구도 · **배경** 경복궁 근정전

**Positive**
```
Cinematic 16:9 shot: a Korean Joseon royal woman in a green silk dangui with white dongjeong, deep side slits, rounded front hem corners and gold-foil motifs over a full crimson chima, hair in a low chignon with a binyeo and small jokduri, stands at the lower left third on the two-tier granite stone platform of Geunjeongjeon Hall; the top and right of frame are filled by the hall's grey tiled double-eave roof, whitewashed ridge, upturned eaves, dense teal-green and cinnabar dancheong bracket clusters and dark red-brown round columns; carved stone balustrades with zodiac animal posts and a wide bakseok stone courtyard stretch behind; late afternoon side light, wind lifts the goreum, slow static camera with subtle parallax, 24fps, authentic Korean hanbok and Joseon palace, no yellow roof, no Chinese palace.
```
**Negative**
```
kimono, wide obi, hanfu, ruqun, long trailing ribbons, floor-sweeping robe, Chinese phoenix crown, yellow glazed roof, Forbidden City, endless red columns, Japanese castle, torii, tourists, text, watermark
```
**메모** 인물 크기는 화면 높이의 1/2 이하로 두어 궁궐 지붕이 주인공이 되게 한다. 9:16으로 쓸 거면 T02를 쓰는 것이 안전.

---

## T10 · 조선 선비 + 창덕궁 후원 부용지 · 16:9 (한복+고궁 결합)

**용도** 문학·학문·시네마틱 풍경 · **배경** 창덕궁 후원 부용지·주합루

**Positive**
```
Cinematic 16:9 shot of a Joseon scholar in a white dopo with straight collar, wide rounded sleeves and long goreum, black gat over a manggeon, standing on the right third at the edge of Buyongji Pond in the Huwon garden of Changdeokgung Palace: a square pond with a small round island at its center, a two-storey grey-tiled pavilion with curved eaves on the north shore and an elegant cross-shaped pavilion on the south shore, reflected in still dark green water; natural rockery, old pines, moss-covered stones and dense wooded hills behind; restrained teal-green and cinnabar dancheong, soft afternoon light filtering through leaves, a book tucked under his arm, slow push-in, 24fps, serene scholarly mood, authentic Korean hanbok and Joseon secret garden, no Chinese garden, no yellow roof, no Japanese castle.
```
**Negative**
```
kimono, wide obi, hanfu, Chinese taoist robe, Chinese garden, yellow roof, red Chinese pavilion, Japanese garden, torii, zen rock garden, stone lantern, golden pagoda, tourists, text, watermark
```
**메모** "square pond with a round island"를 반드시 유지해야 부용지로 읽힌다. 주합루는 2층 누각·회색 기와.

---

## 부록 A · 모델별 꼬리표

| 모델 | 9:16 예시 | 16:9 예시 |
|---|---|---|
| Midjourney | `... --ar 9:16 --style raw --no kimono, obi, hanfu, yellow roof` | `... --ar 16:9 --style raw --no kimono, obi, hanfu, Forbidden City` |
| Stable Diffusion | Negative 칸에 3-A/4-A 그대로, 1080×1920 | 1920×1080, CFG 5~7 |
| Flow / Veo | Positive 끝에 `Vertical 9:16, slow dolly-in, 24fps. Avoid kimono, hanfu, yellow roofs.` | `Cinematic 16:9, slow crane shot, 24fps. Avoid ...` |
| Nano Banana | "세로 9:16으로 생성. 기존 한복 구조(동정·고름·치마)는 바꾸지 말 것." | "가로 16:9. 노란 기와·중국 궁전·일본 천수각을 넣지 말 것." |

## 부록 B · 프롬프트 수정 팁

- **동정이 사라질 때**: 문장 맨 앞에 `white dongjeong collar band, clearly visible` 를 넣고 `(white collar band:1.2)` 가중치.
- **고름이 오비처럼 보일 때**: `one thin silk ribbon tied once at the chest and hanging down the front, not a wide sash` 로 교체.
- **치마가 통처럼 보일 때**: `high-waisted chima starting just under the bust, spreading into a wide pleated bell shape` 추가.
- **기와가 노래질 때**: `unglazed grey-charcoal Korean giwa roof tiles, matte surface, no glaze` 를 배경 문장 맨 앞으로.
- **처마가 각질 때**: `soft concave curved eaves with slightly upturned corners and a gently dipped center` 추가.
- **궁궐이 중국처럼 클 때**: `modest intimate courtyard scale, wooden corridors, wooded mountain close behind` 추가.
