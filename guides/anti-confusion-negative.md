# Anti-Confusion Guide · 혼동 방지 네거티브 & 구조 고정 앵커

AI 이미지·영상 모델은 "한국 전통 의상", "동양 궁궐" 같은 넓은 단어만 주면 훈련 데이터에서 더 흔한
**일본 기모노/사무라이**나 **중국 한푸/자금성** 쪽으로 끌려가기 쉽다.
이 문서는 **한복(Hanbok)** 과 **조선 궁궐·한옥(Joseon palace & hanok)** 을 다른 나라 복식·건축과
분리해 고정하는 복사·붙여넣기용 앵커와 네거티브 모음이다. (v0.3 · 2026-12-26 · **군관·포졸·내관·사또·제주 돌담·소품·겨울모자 혼동 방지 추가**)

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

> **v0.3.1 추가**: 갓 7종 별칭·네거티브는 [`gat-guide.md`](gat-guide.md), 생애주기·신발·덧신과 **한국 나막신 vs 일본 게타** 구조 차이는 [`lifecycle-and-footwear.md`](lifecycle-and-footwear.md)에 정리했습니다.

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

### 1-C. 조선 국왕·왕비 vs 청·명 황제·황후 vs 일본 천황·황후 (복식·어좌)

AI는 "Korean king"만 주면 **청나라 황제(명황색 용포·변발·화령)** 나 **일본 천황(속대·관)** 으로 끌리기 쉽다.
조선 왕은 **황제가 아니라 국왕**이며, 평상 집무복은 **대홍색(붉은색) 곤룡포 + 익선관**이다.

| 구분 | **조선 국왕·왕비** | 청(淸) 황제·황후 | 명(明) 황제·황후 | 일본 천황·황후 |
|---|---|---|---|---|
| 평상 집무복(상복) | 왕: **대홍색 곤룡포**(둥근 깃 단령) + 금사 **오조원룡보** 4개(가슴·등·양어깨) + 옥대 + 흑화(목화). 왕비 소례복은 금박 당의 + **오조원룡보** | **명황색** 길룡포, 만주식 대금깃·말굽소매, 온몸을 뒤덮는 용문, 변발·삭발 | 황색 용포(둥근 깃), 익선관 또는 면류관(12류), 12장문 | 속대(束帯)에 관(冠), 황로색 포; 메이지 이후 서양 군복·예복 |
| 색 | 왕 **대홍(붉은색)**, 세자는 **흑색**; 1897년 대한제국 뒤 황제만 황색 | 황색(명황색)이 황제 전용 | 황색 | 황로색·백·자 등, 문양은 국화·봉황 |
| 관모·머리 | 왕: **익선관**(2단 모체, 뒤 양 대각·소각이 **위로**); 왕비: **대수**(삼각형 흑발 가발) + **봉잠·떨잠** | 청 궁모(삭갓)에 붉은 술·**공작 깃(화령)**, 변발 | 익선관(금사 익선관) 또는 면류관(앞뒤 12류) | 관(冠)에 긴 꼬리, 메이지 이후 서양식 |
| 용·보 문양 | 왕 **오조원룡보**(발톱 5개, 원형, 4개). 세자는 사조원룡보(발톱 4개), 세손은 삼조방룡보. 왕비는 오조원룡보 또는 봉황 흉배 | 온몸에 오조 금룡, 십이장문, 소매·깃까지 용문 | 큰 원형 용보(보자), 12장문 | 국화 문장, 봉황 문양 |
| 대례복 | 왕비 **적의**: 조선 후기 대홍색 → 대한제국기 **심청색**, 꿩(적) 무늬 51개(후기) 또는 9등, 하피·폐슬·대대·후수 함께 | 청 황후 조복·길복, 만주식 깃, 황색·청색 용포 | 황후 적의·대삼, 칠적관 | 십이단의(十二単), 후궁·왕비는 다층 기모노 |
| 어좌·배경 | **어좌 + 일월오봉도**(해 오른쪽·달 왼쪽, 5봉우리, 두 폭포, 적송 4그루, 물결) + **보개(닫집)**; 회색 기와, 전돌 바닥 | 자금성 태화전, **황금 유약 기와**, 금빛 용 옥좌, 붉은 기둥 바다, 궁등 바다 | 자금성(황금 기와), 붉은 궁벽 | 다다미·금병풍, 천황의 옥좌는 메이지 이후 서양식 |
| 절대 넣지 말 것 | — | 변발·대금깃·화령·말굽소매·황색 용포 | 면류관 12류·12장문 황포 | 속대·관(冠)·국화 문장·사무라이 |

> 출처 메모: 곤룡포의 대홍색·오조원룡보·세자 사조원룡보·익선관 형태·옥대·흑화, 적의의 심청색·꿩무늬·하피·폐슬·대대·대수·떨잠,
> 일월오봉도의 해(오른쪽)·달(왼쪽)·5봉우리·두 폭포·적송 4그루·물결 구성은 `SOURCES.md`에 적은 한국민족문화대백과사전·한국민속대백과사전·
> 우리역사넷·국가유산청 자료에서 요약했다. 원문 문장은 옮기지 않았다.

### 1-D. v0.3 군관·포졸 vs 사무라이·아시가루 vs 명·청 군인

| 구분 | **조선 구군복 무관** | **조선 포졸·군뢰** | 일본 사무라이·아시가루 | 명·청 군인 |
|---|---|---|---|---|
| 관모 | **전립**: 넓고 올라간 챙의 흑모毡, 꼭지에 **공작 깃(공작미)·삭모·호박 구슬**, 붉은 술 | **벙거지(주전립)**: 붉은 천·남색 안감 반달형, 앞에 '용(勇)'자, 청전우 | 가부토(투구)·진갓사(삿갓)·전립 유사 모자 | 청: 삭갑(윤곽 모자)·영립(술 총 달린 갓) / 명: 철모·쇠갑 |
| 상의 | 소매 **좁은** 동다리 위에 **소매 없는 전복**(둥근 깃·옆트임) | 좁은 소매 옷 위에 **더그레(호의)**, 5방색 | 갑옷(도우마루·구소쿠), 하오리·소반 | 면갑·포갑, 청: 대금깃·말굽소매·용포 |
| 허리 | 긴 남색 **전대** | 남색 무명 전대 (너비 10cm·길이 3m) | 넓은 하카마·오비 | 청: 변발·마름모 흉배 |
| 무기 | **환도**(굽은 칼)·병부·동개·등채 | 주장·곤장·통부(포교 표찰) | 카타나·창·사시모노(등의 깃발) | 대도·창·활 |
| 신발 | 흑목화(가죽 장화) | 흰 행전 + **미투리**(삼신) | 게타·이족화·와라지 | 청: 부츠 / 명: 전투화 |
| 절대 금지 | 사무라이 갑옷·가부토·카타나·아시가루·사시모노·유럽 가슴갑옷·청 삭갑·공작 깃 관모(청 궁모) | 사무라이·징갓사·중국 홍등·현대 경찰복 | — | — |

> **한 줄 구별**: 전립 = **넓은 챙 + 공작 깃 + 전복(소매 없음)**, 사무라이 = **갑옷 + 가부토 + 카타나 + 하카마**. 청 궁모는 **공작 깃이 있어도 삭갑(원추형 관모)이고 변발·대금깃**이 특징이다.

### 1-E. v0.3 내관·사또 vs 청 관리·환관 vs 명 관리

| 구분 | **조선 내관(내시)** | **조선 사또(수령)** | 청 관리·환관 | 명 관리 |
|---|---|---|---|---|
| 상의 | 품계에 따른 **사모·단령**, 흑단령·흉배·품대 | 흑단령 + **학 흉배**(문관) + 품대 | 대금깃·말굽소매 장포, **네모 만다린 스퀘어** | 둥근 깃 단령, **네모 흉배(보자)** |
| 관모 | **사모**(가로 날개 2개, 요즘 사극의 뿔 없는 사모는 연출) | 사모 | 삭갑(원추형)·량모, 변발 | 오사모(뒤로 긴 날개 2개)·익선관 |
| 머리 | **수염 없음**(환관) | 짧은 수염 | **변발 + 삭발 없음** | 상투+망건, 엷은 수염 |
| 색 | 녹색·쪽빛 단령(흉배 없는 일상) | 흑단령 | 청색·석청·황색 | 홍·청·녹 단령 |
| 절대 금지 | 청 관리·변발·말굽소매·공작 깃 삭갑·명 환관 모자 | 청 만다린 스퀘어·삭갑·변발·황색 용포·명 오사모 | — | — |

### 1-F. v0.3 제주 돌담·초가 vs 오키나와·일본 농가 vs 중국 농촌

| 구분 | **제주 돌담·초가** | 오키나와(류큐) | 일본 농가(민카) | 중국 농촌 |
|---|---|---|---|---|
| 담 | **검은 다공질 현무암 막쌓기**, 돌 사이 구멍(퍼풍), 구불구불 | 회백색 석회암·붉은 기와, 구스쿠 석벽 | 판자·대나무 울타리, 흰 회벽·검은 판자 | 회색 벽돌·황토벽 |
| 지붕 | **새(띠) 얹고 밧줄 그물(새줄)로 얽어맨 낮은 초가**, 리본·일본식 장식 없음 | **붉은 기와**, 시사(석사자) | 짙은 초가·기와, 겹지붕 | 회색 기와·초가 |
| 배치 | **올레→안마당→안뒤**, 안거리·밖거리, **정낭**(나무 장대) 대문 | 히뉴(오두막)·후쿠기·시사 | 엔가와·쇼지·다다미 | 사합원·마당 |
| 절대 금지 | 붉은 기와집·류큐 구스쿠·시사·일본 민카·다다미·콘크리트 블록 담 | — | — | — |

### 1-G. v0.3 소품·겨울모자 혼동 방지

| 소품·모자 | **조선(정답)** | 헷갈리는 것(네거티브) |
|---|---|---|
| 야간 조명 | **청사초롱**: 청사 몸통 + 홍사 상·하단, 대나무 손잡이, 촛불 | 중국 **붉은 원형 홍등**, 금 술, 일본 **초친(긴 원통 등)**, 등축제 |
| 비 우산 | **지우산**: 기름 먹인 한지+대나무 살 40개, 황갈색, 무장식 | 일본 **와가사**(빽빽한 옻칠 살·술), 중국 유지 우산(탑 그림), 우산 |
| 부채 | **합죽선**(대 껍질 살·흰 종이, 술 없음) / **태극선**(둥근 홍청 태극) | 일본 **센스**(옻칠 살·술), 중국 비단 부채·긴 술, 깃털 부채 |
| 수호상 | **해태**(문 앞 한 쌍, 불을 물리침) | 중국 석사자·용, 신사 여우상 |
| 담배 | **곰방대·장죽**(백통·대나무·호박) + 쌈지 | 서양 브라이어 파이프·시가·아편 파이프 |
| 동전·신동 | **상평통보**(둥근 동전+네모 구멍, 4자) / **호패**(상아·각) / **마패**(원형 놋쇠) | 일본 몬·인로·넷스케, 중국 동전·옥패, 현대 카드·메달 |
| 식기 | **소반 + 놋그릇**(밥그릇 덮개) | 중국 원탁·일본 칠기·스텐·플라스틱 |
| 겨울모자 | **남바위(풍뎅이)·아얌·조바위·볼끼·풍차** | 청 모피 관모(삭갑), 우샨카, 비니, 후드, 스카프, 귀마개 |
| 겨울 외투 | **솜저고리·누비저고리·솜치마·털배자·누비도포·솜두루마기** | 패딩 점퍼, 털코트, 모피 코트, 청 말굽소매 |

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

### 2-E. 조선 왕 (홍룡포·익선관·어좌·일월오봉도) — English

```
Korean Joseon king (not a Chinese emperor): deep crimson round-collared gonryongpo robe with four circular gold-embroidered five-clawed dragon badges on the chest, back and both shoulders, a carved jade belt (okdae), a black two-tiered ikseongwan cap with upright wing-like rear tabs, black leather ankle boots (mokhwa); seated on a carved wooden eojwa throne on a lotus-carved dais beneath a gilded dragon canopy (bogae), directly in front of a large Irworobongdo — red sun on the right, white full moon on the left, five blue-green mountain peaks with the tallest in the centre, two waterfalls, four red-trunked pines, stylized waves with white foam; grey-charcoal unglazed giwa roof; no yellow robe, no mandarin collar, no queue, no Qing hat with feather, no Forbidden City.
```

### 2-F. 조선 왕비 (적의·대수·금박 당의) — English

```
Korean Joseon queen: deep indigo (or late-Joseon crimson) jeogui ceremonial robe densely woven with round pheasant medallions, four round gold-embroidered five-clawed dragon badges on chest, back and shoulders, a red-trimmed rectangular pyeseul apron panel, a long silk daedae sash with jade pendants and a back tassel (husu), an embroidered hapi stole with a gold pendant over the shoulders, a tall triangular black daesu wig widening to the shoulders with two white jade phoenix hairpins at both sides and jade butterfly tteoljam ornaments at the centre front; for daily court wear a green geumbak dangui with white dongjeong, gold-foil auspicious motifs and dragon badges; no Chinese phoenix crown, no hanging bead crown, no hanfu, no kimono.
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
| 나막신(비 오는 날) | `geta, flat wooden sandal board, Y-shaped thong strap, hanao, zori, tabi split-toe socks, kimono` |
| 부채 | `Japanese sensu, Chinese silk fan with long tassel, feather fan` |
| 곤룡포·익선관 (왕) | `yellow dragon robe, mandarin collar, braided queue, Qing hat with peacock feather, horse-hoof cuffs, Ming crown with hanging beads, twelve-emblem robe, Japanese sokutai, kanmuri` |
| 적의·대수 (왕비) | `Chinese phoenix crown with dangling beads, Ming empress dragon robe, hanfu, qixiong ruqun, kimono, uchikake, wide obi, junihitoe, western tiara, veil` |
| 왕비 금박 당의 | `hanfu, kimono, wide obi, qun kwa, Chinese empress robe, phoenix crown with long tassels, western gown` |
| 어보·어책 | `Chinese imperial jade seal with dragon, Western wax seal, rubber stamp, Japanese hanko, English text` |
| 왕실 가마(연) | `Chinese sedan chair, Japanese norimono, kago, western royal carriage, wheels, yellow glazed roof, red lanterns everywhere` |
| 구군복 무관 | `samurai armor, kabuto, katana, ashigaru, sashimono, jingasa, Ming soldier, Qing bannerman, braided queue, peacock feather court hat, mandarin jacket, European cuirass, hakama, kimono` |
| 포졸·군뢰 | `samurai, ashigaru, jingasa, katana, Ming guard, Qing soldier, braided queue, Chinese red lantern, modern police uniform, bulletproof vest, kimono, hakama` |
| 내관·내시 | `Qing eunuch robe, mandarin jacket, horse-hoof cuffs, braided queue, peacock feather hat, Ming eunuch hat, yellow court robe, long beard, Japanese monk, kimono, hanfu` |
| 사또·수령 | `mandarin square, Qing court hat with peacock feather, braided queue, yellow dragon robe, Ming official hat, futou, Japanese kanmuri, samurai, kimono, hanfu, western judge wig` |
| 궁녀·상궁 | `hanfu, qixiong ruqun, kimono, wide obi, geisha kanzashi, Chinese phoenix crown, Qing palace maid, tall guan crown, western maid uniform, modern apron, exposed shoulders` |
| 기녀 한복 | `geisha, oiran, kimono, wide obi, uchikake, hanfu, qixiong ruqun, modern sexy hanbok costume, exposed shoulders, exposed cleavage, lingerie, nightclub, Chinese courtesan, western corset` |
| 돌복·색동저고리 | `kimono, hanfu, qipao, Japanese hakama, Chinese child robe, western baby dress, modern clothes, plastic toy, deformed hands, extra fingers, distorted face` |
| 서민 한복 | `kimono, hanfu, Confucian scholar robe, silk brocade, gold leaf, yangban gat with horsehair, Japanese straw hat, Chinese conical hat, samurai, modern clothes, sneakers` |
| 갈옷(제주) | `kimono, Okinawan bingata, Ryukyu robe, hanfu, Chinese farmer, synthetic neon color, modern jacket, raincoat, plastic boots, Japanese fisherman coat` |
| 겨울모자·토시 | `Qing fur court hat, Ushanka, Russian fur hat, modern beanie, knit hat, Japanese eboshi, kimono, hanfu, hooded parka, modern scarf, modern gloves, knitted mittens` |
| 청사초롱 | `Chinese red lantern, round red lantern, gold tassels, Japanese chochin, paper lantern festival, neon, plastic, modern lamp` |
| 지우산 | `Japanese wagasa, red wagasa, hanging tassel, Chinese oil-paper umbrella, pagoda painting, modern nylon umbrella, metal ribs, transparent umbrella` |
| 합죽선·태극선 | `Japanese sensu, lacquered ribs, hanging tassel, Chinese silk fan, long tassel, feather fan, plastic fan, western lace hand fan` |
| 상평통보·마패·호패 | `Japanese mon coin, Chinese cash coin, Qing coin, modern won coin, paper money, gold coin, Japanese inro, netsuke, modern ID card, plastic card, western medallion` |
| 주머니·보자기 | `Chinese embroidered purse, Japanese kinchaku, modern zipper pouch, plastic, leather wallet, furoshiki, Japanese knot, modern gift wrap` |
| 소반·놋그릇 | `Chinese round dining table, shared dishes, Japanese lacquer tray, miso soup, western plate, stainless steel, plastic, modern kitchen` |
| 담뱃대 | `western briar pipe, cigar, cigarette, hookah, opium pipe, Chinese long pipe with jade, modern lighter, plastic` |
| 저고리·치마 세부 | `kimono, wide obi, hanfu, qixiong ruqun, western blouse, zipper, button front, modern shirt, western ball gown, lace train, mermaid dress, high slit` |
| 무지기·대슘 속치마 | `petticoat lace, crinoline, hoop skirt, corset, western bustle, lingerie, exposed body, kimono, hanfu, modern skirt` |
| 사폭바지·마고자·조끼 | `hakama, samurai trousers, Chinese mandarin jacket, horse-hoof cuffs, frog buttons, qipao, braided queue, kimono, haori, wide obi, modern cardigan, zipper, western waistcoat, necktie, three-piece suit, modern jeans` |

### 3-E. NEGATIVE — v0.3 신규 항목 통합 (한 줄 복붙용)

```
samurai armor, kabuto helmet, katana, ashigaru, sashimono banner, jingasa, Ming soldier, Qing bannerman, braided queue, peacock feather court hat, mandarin jacket, horse-hoof cuffs, mandarin square, Qing eunuch robe, Ming eunuch hat, Japanese kanmuri, futou, Chinese red lantern, round red lantern with gold tassel, Japanese chochin, Japanese wagasa, Chinese oil-paper umbrella, Japanese sensu, Chinese silk fan with long tassel, Japanese mon coin, Chinese cash coin, Japanese inro, netsuke, furoshiki, Japanese kinchaku, Chinese embroidered purse, Russian fur hat, ushanka, modern beanie, hooded parka, modern scarf, knitted mittens, Okinawan bingata, Ryukyu robe, Okinawan red tile house, Ryukyu gusuku, Japanese thatched minka, Chinese farmer robe, hanfu, qixiong ruqun, kimono, wide obi, hakama, haori, uchikake, geisha, oiran, qipao, modern clothes, plastic, neon, text, watermark, signature, extra fingers, deformed hands, fused limbs, blurry face
```

### 3-C. NEGATIVE — 왕·왕비 혼동 방지 (한 줄 복붙용)

```
yellow dragon robe, yellow imperial robe, Qing dynasty dragon robe, mandarin collar, braided queue hairstyle, shaved forehead, Qing court hat with peacock feather, horse-hoof cuffs, Ming emperor crown with hanging beads, Ming yellow dragon robe, twelve-emblem imperial robe, Japanese sokutai, kanmuri, eboshi, samurai topknot, Japanese imperial chrysanthemum crest, Chinese phoenix crown with dangling beads, Ming empress crown, geisha kanzashi, hanfu, qixiong ruqun, kimono, uchikake, wide obi, junihitoe, western tiara, Forbidden City golden throne hall, Chinese dragon screen with flaming pearl, red lantern arrays, golden yellow glazed roof, text, watermark, extra fingers, deformed hands
```

### 3-D. 시드·프롬프트에 "否定"을 자연어로 넣는 모델용 문장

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
| 근정전·인정전 어좌·일월오봉도 | `Forbidden City interior, Chinese throne hall, golden dragon throne with yellow silk, Ming emperor throne, Qing court, Japanese throne room, chrysanthemum throne, red lanterns, people` |
| 교태전·대조전 왕비 침전 | `Forbidden City interior, Chinese palace bedroom, Japanese tatami, shoji screen, futon, chandelier, baroque furniture, western bed, red lanterns, people` |
| 지방 동헌·관아 | `Forbidden City, yellow glazed roof, Chinese palace courtyard, endless red columns, Japanese castle, torii gate, Chinese yamen, red lanterns, modern buildings, plastic signage, people, tourists` |
| 조선 저잣거리·주막 | `Chinese red lantern, round red lantern with gold tassel, Japanese chochin, Japanese yatai, neon sign, modern street, power lines, cars, plastic, Chinese market street with red walls, Forbidden City, red lanterns everywhere, tourists` |
| 제주 현무암 돌담·초가 | `Okinawa red tile house, Ryukyu gusuku, Japanese thatched minka, Japanese garden, Chinese village, grey brick wall, concrete block wall, red lanterns, modern buildings, cars, people, tourists` |
| 서원·향교 | `Chinese Confucian temple, Forbidden City, yellow glazed roof, Japanese shrine, torii gate, pagoda, Buddhist temple, red lanterns, modern school building, people, tourists` |
| 광화문 | `Tiananmen, red imperial wall, yellow glazed roof, Chinese gate tower, Japanese castle gate, red lanterns, modern skyscrapers, power lines, cars, crowds, tourists` |
| 아미산 굴뚝 | `Chinese porcelain tower, pagoda, Buddhist stone lantern, Japanese castle, European brick chimney, factory smoke stack, modern brick wall, red lanterns, tourists, people` |
| 창경궁 명정전 | `Forbidden City, yellow glazed roof, Chinese palace, double-storey Chinese hall, Japanese castle, pagoda, red lanterns, double-eave hall, people, tourists, modern buildings` |
| 창경궁 춘당지 | `Japanese zen garden, red arched bridge, torii gate, Japanese stone lantern, Chinese pavilion with yellow roof, pagoda, Forbidden City, red lanterns, people, tourists, modern buildings` |
| 덕수궁 중화전 | `yellow glazed roof, Forbidden City, Chinese throne hall, golden dragon throne, red imperial wall, red lanterns, Qing court, Ming emperor throne, Japanese shogun hall, western palace, people, tourists` |
| 경희궁 숭정전 | `Forbidden City, yellow glazed roof, Chinese palace, double-storey Chinese hall, Japanese castle, pagoda, red lanterns, modern university building, people, tourists` |
| 종묘 정전 | `Forbidden City, yellow glazed roof, Chinese temple, Chinese ancestral hall, Japanese shrine, torii gate, pagoda, red lanterns, golden ornament, people, tourists, modern buildings` |

### 4-F. v0.3 지방·제주·서원·신궁 앵커 (한 줄 고정문)

- **지방 동헌**: `modest provincial Joseon dongheon hall on a low granite base, grey unglazed giwa roof, whitewashed ridge, wooden signboard, granite courtyard, low tile-topped walls, wooded hill behind, two-storey wooden gate pavilion (amun)`
- **저잣거리·주막**: `packed-earth market street, thatched and tiled roadside houses, wooden pyeongsang benches, earthenware jars, cloth-awning stalls, blue-and-red silk cheongsachorong lanterns, wood smoke, no red Chinese lanterns`
- **제주 돌담·초가**: `porous black volcanic basalt doldam walls with small gaps, thatched choga house lower than the fields, straw-rope netted roof, wooden jeongnang gate poles, wind-bent silver grass, sea horizon`
- **서원·향교**: `elevated wooden lecture pavilion, white hanji-paper lattice doors, quiet earthen courtyard with old pine, low tile-topped wall, modest shrine behind, muted dancheong, wooded mountain`
- **광화문**: `massive granite base with three arched gateways, two-storey timber gate pavilion, grey unglazed hip roof, whitewashed ridge, pair of haetae stone statues, wide granite plaza, pine-covered mountain behind`
- **아미산 굴뚝**: `four hexagonal brick chimneys on a terraced flower garden, relief panels of ten longevity symbols and phoenixes, small grey tile caps, ornamental rocks and autumn flowers`
- **명정전**: `single-storey Jeongjeon hall on a two-tier granite terrace, grey gable-and-hip roof, flower-lattice doors, flagstone court with rank stones, east-facing facade in morning light`
- **춘당지**: `calm rectangular pond reflecting weeping willows and grey tiled palace roof, stone-edged bank, thin morning mist, modest Korean hall beyond the water`
- **중화전**: `single-storey throne hall on a wide two-tier granite terrace, grey unglazed tiles (not yellow), double-dragon relief on the stone stair ramp, carved dragons on the ceiling, flower-lattice doors, muted dancheong`
- **숭정전**: `modest single-storey Joseon hall, grey tiled hip-and-gable roof, two-tier granite platform, stone-paved courtyard with rank stones, low corridor buildings, quiet western palace`
- **종묘 정전**: `extremely long horizontal 19-bay shrine hall with grey tiled gable roof and whitewashed ridge, single-eave low eaves, vast two-tier bakseok terrace, straight royal stone path, low side wings turning at right angles, dark pine forest behind, silent and empty`

### 4-E. 어좌·일월오봉도 앵커 (조선 정전 안)

- **하지 말 것**: 자금성 태화전식 **황금 유약 기와**·금빛 옥좌·붉은 기둥 바다·궁등(홍등) 바다, 용이 여의주를 무는 **중국식 용 병풍**, 일본 천황의 국화 옥좌, 서양 왕좌.
- **대신 고정할 것**: **어좌**는 연화대좌·난간·보계가 딸린 높은 단상 위 나무 의자(금빛 용 무늬). 바로 뒤 **일월오봉도**: 가장 큰 중앙 봉우리 + 좌우에 작은 봉우리 둘씩, **해는 오른쪽(붉은 원), 달은 왼쪽(흰 원)**, 봉우리 사이의 **두 폭포**, 좌우 구석 바위 위 **적송 네 그루**, 아래를 가로지르는 **비늘 모양 물결과 흰 물거품**. 머리 위 **보개(닫집)**: 다출목 공포, 중앙의 **쌍룡과 여의보주**. 바닥은 전돌, 기둥은 석간주 둥근 나무기둥, 처마는 회색 기와.
- 네거티브: `Forbidden City interior, Chinese throne hall, golden dragon throne with yellow silk, Ming emperor throne, red lanterns, Japanese throne room, chrysanthemum throne, western royal throne, people`
- **순서 기억**: 해(붉음)는 화면 **오른쪽**, 달(흰색)은 화면 **왼쪽**. 뒤바뀌면 일월오봉도로 보지 않는다.
- **검수 주의**: 근정전은 어좌 뒤 벽체 **전체**에 일월오봉도가 그려져 있고, 인정전은 지금 상단 4폭 일월오봉도 + 하단 사령도(용·거북·봉황·기린) 장식판 구조다. 16~19세기 정전 분위기를 원하면 근정전형(벽 전체)을 쓰면 안전하다.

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
- [ ] **신발**: 꽃신·태사혜·버선인가? (게타·조리·다비면 탈락. **나막신은 비 오는 날 한정**이며 판자+발가락 Y자 끈이면 게타로 탈락 — [`lifecycle-and-footwear.md`](lifecycle-and-footwear.md) 5장)
- [ ] **배경**: 기와가 회색~먹색이고 처마가 부드러운 곡선인가? (노란 기와·금빛 용마루·흰 천수각·도리이면 탈락)

7점 중 5점 미만이면 네거티브를 늘려 **1회 재생성**한다. 재생성 때는 positive anchor를 맨 앞으로 옮기고,
`(Korean hanbok construction:1.2)`처럼 가중치를 주면 안정적이다.

### 6-B. 왕·왕비·어좌 자가 검수 체크리스트 (v0.2 추가 · 7점)

- [ ] **포 색**: 왕의 곤룡포가 **대홍색(붉은색)** 인가? (노란색이면 청·명 황제 또는 대한제국 황제로 튄 것)
- [ ] **용보**: 가슴·등·양어깨 **원형 금사 용보 4개**, 발톱이 **5개**인가? (가슴에 네모 흉배 1개뿐이면 관리나 청 관리복)
- [ ] **익선관**: 모체가 **2단**이고 뒤의 **양 각이 위로** 솟았는가? (옆으로 뻗은 날개는 사모, 공작 깃·홍색 술은 청 궁모)
- [ ] **목·머리**: 둥근 깃에 흰 안깃이 살짝 보이고 **변발·삭발이 없는가**? (변발·대금깃이면 청)
- [ ] **일월오봉도**: **해(오른쪽)·달(왼쪽)**, **5봉우리**, **폭포 2개**, **적송 4그루**, 아래 물결이 보이는가? (해·달이 뒤바뀌거나 용·구름 병풍이면 탈락)
- [ ] **어좌·보개**: 연화대좌·난간 위 어좌 + 머리 위 닫집(보개)에 쌍룡이 있는가?
- [ ] **왕비**: **심청색(또는 대홍색) 적의 + 꿩무늬 + 오조원룡보 + 하피 + 폐슬·대대**, 머리는 **삼각형 흑발 대수 + 봉잠·떨잠**인가? (봉황 날개가 달린 중국 봉관, 가느다란 기모노 오비, 후리소데 소매면 탈락)

왕·왕비 7점도 5점 미만이면 네거티브를 늘려 1회 재생성한다. "crimson robe, not yellow"와 "red sun on the right, white moon on the left"를
문장 맨 앞에 두면 안정적이다.

### 6-C. v0.3 신분·소품·지역 자가 검수 체크리스트 (8점)

- [ ] **구군복**: 전립에 **넓은 챙·공작 깃·붉은 술**, 상의는 **소매 없는 전복**, 허리에 **긴 전대**, 옆에 **환도**인가? (갑옷·가부토·카타나·하카마면 사무라이)
- [ ] **포졸**: 벙거지 + 소매 좁은 옷 위 더그레 + 남색 전대 + 흰 행전 + 미투리 + 곤장/주장인가? (징갓사·사무라이·조선 경찰복이면 탈락)
- [ ] **내관**: 사모(가로 날개) + 흑단령/녹단령 + 품대, **수염 없음**, 변발·대금깃·공작 깃 삭갑이 없는가?
- [ ] **사또**: 흑단령 + 사모 + **학 흉배** + 품대, **네모 만다린 스퀘어**가 없는가?
- [ ] **색동 돌복**: 소매에 **청·적·황·백·남(자주) 5색**이 뚜렷하고, 타래버선·복건/굴레가 있는가?
- [ ] **제주 갈옷**: **붉은 감색 + 빳빳한 무명 질감**, 현무암 돌담의 **구멍**, 초가 지붕의 **밧줄 그물**이 보이는가? (붉은 기와·류큐·일본 민카면 탈락)
- [ ] **청사초롱**: **청 몸통 + 홍 상·하단 + 촛불**인가? (붉은 원형 홍등·금 술·일본 초친이면 탈락)
- [ ] **겨울모자**: 아얌·조바위·볼끼·풍차·남바위의 구조(정수리 뚫림·모피 테두리·긴 드림)인가? (청 관모·우샨카·비니면 탈락)

8점 중 5점 미만이면 `negative_keywords`를 늘려 1회 재생성한다.
