# Ready-to-Paste Prompts · 실전 프롬프트 18종 (v0.3)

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

## T11 · 조선 왕 홍룡포 + 익선관 + 어좌·일월오봉도 · 9:16 (정극)

**용도** 사극 인물 소개·정통 왕실 컷 · **배경** 근정전 어좌·일월오봉도 (당가)

**Positive**
```
Vertical 9:16 full-body portrait of a Korean Joseon king (18th-19th century, before the Korean Empire) seated on the carved wooden eojwa throne of Geunjeongjeon Hall: he wears a deep crimson round-collared gonryongpo robe with a white inner collar peeking at the neck, wide rounded sleeves, a long silk goreum ribbon and four round gold-embroidered five-clawed dragon badges on the chest, back and both shoulders; a carved jade plaque belt (okdae) wrapped in crimson silk with gold edging; on his head a black two-tiered ikseongwan cap with two pairs of upright wing-like rear tabs; black leather ankle boots (mokhwa); he sits upright with calm authority, hands resting on his knees; the throne stands on a raised lotus-carved platform with a carved balustrade and steps inside the dim throne hall; directly behind him fills the wall a large Irworobongdo screen — red sun in the sky on the right, white full moon on the left, five blue-green mountain peaks with the tallest in the centre, two white waterfalls, four red-trunked pine trees on rocks at both corners and stylized blue-green waves with white foam across the bottom; above the throne a gilded datjip canopy (bogae) with dense bracket sets and twin gold dragons around a flaming pearl; dark red-brown round timber columns, restrained teal-green and cinnabar dancheong, paper lattice doors letting in soft warm light; symmetric straight-on composition, 50mm lens, photorealistic, authentic Korean Joseon royal attire and throne hall.
```
**Negative**
```
yellow dragon robe, yellow imperial robe, Qing dynasty dragon robe, mandarin collar, braided queue, shaved forehead, Qing court hat with peacock feather, horse-hoof cuffs, Ming crown with hanging beads, twelve-emblem imperial robe, Japanese sokutai, kanmuri, samurai topknot, Chinese throne hall, Forbidden City interior, golden dragon throne with yellow silk, red lanterns, people, tourists, text, watermark, extra fingers, deformed hands
```
**메모** 해(붉음)는 **오른쪽**, 달(흰색)은 **왼쪽**. "crimson robe, not yellow"를 문장 맨 앞에 두면 안정적이다. 보개(닫집)까지 들어가면 9:16 상단에 어좌 머리 위 공간을 남겨 둔다.

---

## T12 · 조선 왕비 적의 + 대수 대례복 · 9:16 (정극)

**용도** 사극 티저·왕비 즉위·가례 장면 · **배경** 조선 궁궐 전각 내부(교태전·대조전 계열)

**Positive**
```
Vertical 9:16 full-body portrait of a Korean Joseon queen in her highest ceremonial robe, jeogui, standing inside a Joseon palace hall: a deep indigo (simcheong) silk robe densely woven with round pheasant medallions, wide sleeves ending in matching pheasant roundels, a straight front opening like a long vest, the back hem slightly longer than the front, and four round gold-thread five-clawed dragon badges on the chest, back and both shoulders; a long rectangular pyeseul panel hanging from the waist over a deeply pleated indigo skirt; a long silk daedae sash tied at the waist with jade pendants (paegok) and a tasselled husu hanging behind; a richly embroidered hapi stole draped around the neck, falling in a semicircle on the back and in two straight panels down the front, fastened with a gold pendant; on her head a tall triangular black wig (daesu) widening to the shoulders, with two white jade phoenix hairpins sticking out sideways at both ends, a white jade butterfly tteoljam at the centre front, two round jade tteoljam at each side and pearl pins at the forehead; blue beoseon and blue silk shoes; she stands formally with hands folded in front, calm dignified expression; behind her dark red-brown timber columns, restrained teal-green and cinnabar dancheong, white hanji-paper lattice doors and eight-panel folding doors; soft window light, 85mm portrait lens, photorealistic, authentic Korean royal ceremonial dress.
```
**Negative**
```
Chinese phoenix crown with dangling beads, Ming empress crown, Ming empress dragon robe, hanfu, qixiong ruqun, pibo shawl, kimono, uchikake, wide obi, junihitoe, Japanese court dress, western tiara, veil, yellow imperial robe, Forbidden City, red lanterns, text, watermark, extra fingers, deformed hands
```
**메모** 적의는 **조선 후기 대홍색**으로도 바꿔 쓸 수 있다(그때는 `deep crimson jeogui`로 교체). 머리가 봉황 날개가 달린 중국 봉관처럼 나오면 `triangular black wig daesu, phoenix hairpins only, no crown`을 맨 앞에 둔다.

---

## T13 · 왕실 가마 '연(輦)' 행차 — 궁궐 밤길 · 16:9 (정통 사극)

**용도** 사극 오프닝·행차 시퀀스 · **배경** 조선 궁궐 정전 앞 월대·박석 마당 (밤)

**Positive**
```
Cinematic 16:9 night shot of a Joseon royal procession crossing the stone courtyard of a palace: at the centre a grand royal palanquin (yeon) shaped like a small house, with a red-lacquered body, vermilion pillars at the four corners and a low railing, painted outside with golden dragons among clouds and inside with phoenixes, a dark indigo silk canopy roof with green lining and a gilded gourd-shaped finial, upturned eaves with gold-and-cinnabar ornament, hanging tassels at the four phoenix corners, beaded curtains and indigo side curtains, long carrying poles ending in gilded dragon-head finials; bearers in Joseon court livery carry it in step; ahead and behind, court officials in round-collared dallyeong robes and black winged samo hats walk in order, attendants in plain robes hold tall pale paper lanterns on poles; behind them a grey-tiled Joseon palace gate and stone wall with restrained teal-green and cinnabar dancheong, a bronze incense burner with thin smoke; moonlight and warm lantern glow on the stone paving, shallow mist, slow tracking shot, 24fps, photorealistic, authentic Korean Joseon royal procession; no Chinese sedan chair, no Japanese norimono, no wheels, no yellow glazed roof, no red Chinese lanterns.
```
**Negative**
```
Chinese sedan chair, Japanese norimono, kago, rickshaw, western royal carriage, wheels, golden yellow imperial roof, Forbidden City, red lanterns everywhere, Japanese castle, torii, kimono, hanfu, Qing queue, mandarin collar, modern buildings, tourists, text, watermark
```
**메모** 가마를 둘러싼 **연꽃·용머리·주렴·휘장**이 조선 가마의 표식. 조명은 따뜻한 한지 등불로 제한하고 있으면 붉은 궁등 바다가 되므로 `pale paper lanterns`로 고정한다.

---

## T14 · 대체역사 판타지 — 조선 왕 + 일월오봉도 시네마틱 와이드 · 16:9

**용도** 대체역사·판타지 사극 예고 · **배경** 근정전 어좌·일월오봉도 (당가)

**Positive**
```
Cinematic 16:9 alternate-history fantasy shot inside Geunjeongjeon Hall of Gyeongbokgung: a lone Joseon king in deep crimson gonryongpo with four round gold five-clawed dragon badges, a carved jade belt and a black two-tiered ikseongwan cap with upright rear wing tabs stands on the granite steps before his empty carved wooden eojwa throne, gripping the jade belt, seen from a low wide angle; behind the throne a monumental Irworobongdo wall — red sun at upper right, white moon at upper left, five towering blue-green mountain peaks with the tallest in the centre, two white waterfalls, four red-trunked pines on rocks and stylized blue-green waves with white foam; above, a gilded datjip canopy with twin golden dragons and a flaming pearl; dark red-brown timber columns, restrained teal-green and cinnabar dancheong, tall paper lattice doors with blinding light leaking through, drifting golden dust and embers in shafts of light, long shadows across the dark brick floor; epic scale, symmetrical composition, anamorphic lens, 24fps, slow push-in, photorealistic, authentic Korean royal attire and Joseon throne hall; not Chinese, no yellow robe, no mandarin collar, no queue, no Forbidden City.
```
**Negative**
```
yellow dragon robe, yellow imperial robe, Qing dragon robe, mandarin collar, braided queue, Qing hat, Ming emperor crown, Forbidden City, Chinese throne hall, golden yellow glazed roof, red lanterns, Japanese castle, torii, kimono, hanfu, western fantasy armor, glowing magic runes, floating crystals, dragon creature, text, watermark
```
**메모** 판타지여도 **복식·어좌·일월오봉도는 정통 그대로** 둔다. 빛·먼지·그림자로만 비현실감을 만들고, 용이 실제로 날아다니는 설정은 피한다(금룡 조각은 보개 장식에만).

---

## T15 · 무관 구군복 + 지방 동헌 · 9:16 (조선 후기 무관)

**용도** 사극 무관 소개·의장 숏폼 · **배경** 지방 동헌·관아 (`dongheon_government_office` + `joseon_military_gugunbok`)

**Positive**
```
Vertical 9:16 full-body portrait of a Korean Joseon dynasty military officer in full gugunbok ceremonial uniform standing in the granite courtyard of a local government office (dongheon): a black felt jeollip hat with a wide upturned brim, a red silk tassel and a peacock feather with amber beads on the crown; a narrow-sleeved dark indigo dongdari under-robe; over it a sleeveless dark navy jeonbok coat with a round collar and deep side slits; a long indigo jeondae sash wound around the waist; a curved hwando saber in a lacquered scabbard at his hip with a red tassel and a wooden baton; black leather boots; upright military posture, one hand resting on the sash, calm stern face; behind him a modest single-storey Joseon dongheon hall on a low granite base with grey unglazed giwa tiles, whitewashed ridge, a wide wooden porch, dark timber columns and restrained teal-green and cinnabar dancheong, a two-storey wooden gate pavilion at the far left and a low tile-topped wall; clear morning light, 85mm portrait lens, photorealistic, authentic Korean Joseon military dress; no samurai armor, no kabuto helmet, no katana, no ashigaru, no sashimono banner, no Ming soldier, no Qing bannerman, no braided queue, no peacock-feather court hat, no mandarin jacket, no kimono, no hakama, no European armor; correct hands with five fingers, no text, no watermark.
```
**Negative**
```
samurai armor, kabuto, katana, ashigaru, sashimono banner, jingasa, Ming soldier, Qing bannerman, braided queue, peacock feather court hat, mandarin jacket, yellow dragon robe, kimono, hakama, European cuirass, medieval knight, Forbidden City, yellow glazed roof, Chinese yamen, red lanterns, text, watermark, extra fingers, deformed hands
```
**메모** 전립의 **공작 깃·붉은 술·호박 구슬**, **전복의 소매 없음**, **긴 전대**, **환도**가 4대 표식. 동정(흰 목 깃)이 보이면 문관 단령과 섞인 것이므로 `round-neck jeonbok over narrow-sleeved dongdari, no white dongjeong`을 앞에 둔다.

---

## T16 · 어린이 색동 돌복 + 한옥 마당 · 9:16 (첫돌)

**용도** 가족·돌잔치·명절 숏폼 · **배경** 한옥 안채 마당 (`joseon_child_saekdong_dolbok` + 한옥 마당)

**Positive**
```
Vertical 9:16 full-body portrait of a cheerful Korean toddler about one year old in a traditional Joseon dolbok for the first birthday, standing in a sunlit hanok courtyard: a bright yellow jeogori with white dongjeong collar band and vibrant five-color saekdong striped sleeves in blue, red, yellow, white and deep indigo-purple; a full crimson pleated chima; a red embroidered doldae sash with tiny lucky pouches and tassels; on the head a black bokgeon headdress with embroidered gold details and ties, or a gulle with a red daenggi ribbon; white quilted taraebeoseon socks with embroidered toes and red silk kkotshin shoes; chubby cheeks, joyful smile, hands safely held with correct fingers; behind the child a hanok house with grey tiled roof, white hanji-paper lattice doors, earthen yard and a persimmon tree with orange fruit; warm soft afternoon sunlight, 85mm portrait lens, photorealistic, authentic Korean hanbok; no kimono, no hanfu, no qipao, no Japanese hakama, no Chinese child robe, no western baby dress, no modern clothes, no plastic toys, no deformed hands, no extra fingers, no distorted face; no text, no watermark.
```
**Negative**
```
kimono, hanfu, qipao, Japanese hakama, Chinese child robe, western baby dress, modern clothes, plastic toy, deformed hands, extra fingers, fused fingers, distorted face, adult body, text, watermark
```
**메모** 색동 소매의 **청·적·황·백·남(자주)** 다섯 색이 2개 이상 뭉개지면 `five distinct saekdong sleeve stripes: blue, red, yellow, white, deep indigo`로 교체. 손가락이 뭉개지면 `hands gently held by an adult's hands at the edge of frame`로 우회한다.

---

## T17 · 제주 갈옷 + 현무암 돌담길 · 9:16 (제주 노동복)

**용도** 지역 문화·제주 여행 숏폼 · **배경** 제주 현무암 돌담길·초가 (`jeju_garot` + `jeju_doldam_choga`)

**Positive**
```
Vertical 9:16 full-body portrait of a Korean Jeju island woman wearing authentic garot workwear walking along a Jeju coastal path: a stiff reddish-brown persimmon-dyed cotton jeok-sam jacket with a simple band collar and cloth ties, plain and without pockets, loose matching galjungi trousers with the trouser legs tied at the ankle, a simple cloth headscarf, straw jipsin sandals; the fabric is matte brick-brown, hand-dyed with uneven ochre tones and slightly stiff like leather; she walks beside a low winding wall of porous black volcanic basalt stones (doldam) with small gaps, a Jeju thatched choga house with a low roof netted with straw ropes and basalt walls behind her, wind-bent silver grass and the sea horizon beyond; brisk coastal wind, silver overcast light with a break of sun, 35mm lens, photorealistic, authentic Korean Jeju folk dress; no kimono, no Okinawan bingata, no Ryukyu robe, no hanfu, no Chinese farmer robe, no modern raincoat, no plastic, no bright synthetic colors; correct hands with five fingers, no text, no watermark.
```
**Negative**
```
kimono, Okinawan bingata, Ryukyu robe, hanfu, Chinese farmer, synthetic neon color, modern jacket, raincoat, plastic boots, Japanese fisherman coat, red tile house, Ryukyu gusuku, concrete block wall, text, watermark, extra fingers, deformed hands
```
**메모** 갈옷은 **감물 들인 붉은 갈색 + 빳빳한 무명 질감 + 일정하지 않은 얼룩**이 핵심. 밝은 주황·빨강으로 번지면 `muted persimmon brown, matte, uneven hand-dyed tone`으로 낮춘다. 초가지붕의 **밧줄 그물(새줄)** 을 꼭 유지.

---

## T18 · 조선 저잣거리·주막 야경 — 청사초롱·초가 · 16:9 (시네마틱)

**용도** 사극 오프닝·여행·시장 장면 · **배경** 조선 장터·주막 (`joseon_market_street_jumak` + `joseon_cheongsachorong`)

**Positive**
```
Cinematic 16:9 night shot of a late Joseon dynasty market street turning into a village jumak tavern: a packed-earth road lined with low thatched houses and a few grey tiled roofs, cloth-awning stalls with grain sacks, bolts of undyed cotton and baskets of vegetables, wooden pyeongsang benches in a tavern yard, earthenware jars and a steaming iron cauldron by the kitchen; a wooden pole with a dried fish hung above the thatch; a hostess in a short jade jeogori and indigo chima sets out bowls on a bench; two pale blue-and-red silk cheongsachorong lanterns with clean bamboo handles glow warmly along the road under a deep blue evening sky, lighting the faces of a few travellers in white cotton robes and bamboo paeraengi hats; wood smoke, warm lantern light on the dirt road, slow tracking shot, 24fps, 35mm lens, photorealistic, authentic Korean Joseon village; no Chinese red lanterns, no round red lanterns with gold tassels, no Japanese chochin, no yatai food stall, no modern signage, no neon, no plastic, no cars, no power lines, no text, no watermark.
```
**Negative**
```
Chinese red lantern, round red lantern with gold tassel, Japanese chochin, lantern festival, Japanese yatai, neon sign, modern street, power lines, cars, plastic, Chinese market street with red walls, Forbidden City, red lanterns everywhere, text, watermark
```
**메모** 등불은 **청사 몸통 + 홍사 상·하단 + 촛불 주황**으로 고정. 붉은 원형 홍등이 하나라도 보이면 `cylindrical blue silk lantern with red bands only`를 맨 앞으로 옮겨 1회 재생성.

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
- **왕이 황제로 바뀔 때**: 문장 맨 앞에 `Korean Joseon king, crimson robe, not yellow` 를 두고 `yellow dragon robe, mandarin collar, queue`를 네거티브 맨 앞으로.
- **익선관이 사모·청 궁모로 바뀔 때**: `black two-tiered cap with two upright curved wing tabs at the back, no horizontal wings, no peacock feather` 추가.
- **일월오봉도 해·달이 뒤바뀔 때**: `red sun on the right, white full moon on the left` 를 배경 문장 맨 앞으로 옮긴다.
- **왕비 적의가 한푸·기모노로 바뀔 때**: `deep indigo jeogui, pheasant roundels, four round gold dragon badges, triangular black daesu wig with phoenix hairpins`를 맨 앞에 두고 `phoenix crown, hanfu, kimono, wide obi`를 네거티브 맨 앞으로.
- **구군복이 사무라이로 바뀔 때**: `Joseon gugunbok: black felt jeollip with peacock feather and red tassel, sleeveless navy jeonbok over narrow-sleeved dongdari, long indigo jeondae, hwando saber`를 맨 앞에, `samurai armor, kabuto, katana, jingasa`를 네거티브 맨 앞으로.
- **색동 소매가 뭉개질 때**: `five distinct saekdong sleeve stripes: blue, red, yellow, white, deep indigo`를 팔 문장 맨 앞으로.
- **갈옷이 주황 비옷처럼 나올 때**: `muted persimmon brown, matte, stiff hand-dyed cotton, uneven ochre tone, no pockets`로 교체.
- **청사초롱이 중국 홍등으로 바뀔 때**: `cylindrical blue silk lantern, red bands at top and bottom, bamboo handle, candle glow`를 맨 앞에, `Chinese red lantern, round red lantern, gold tassel`을 네거티브 맨 앞으로.
- **오류(유물·건축)가 섞일 때**: `guides/anti-confusion-negative.md` 3-D·4-A의 통합 네거티브를 그대로 붙인다.
