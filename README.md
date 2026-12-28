# 🇰🇷 hanbok-prompt-kit · v0.3.3

> 한국 한복과 조선 고궁·한옥을 **AI 이미지·영상에서 정확하게** 그리기 위한 경량 프롬프트·구조 오픈소스 도감.
> A lightweight open-source prompt & structure kit for Korean hanbok and Joseon palace/hanok backgrounds in AI image & video generation.

**제작** yeonseo (연서AI스튜디오) · [@yeonseo-studio](https://github.com/yeonseo-studio/hanbok-prompt-kit) · **버전** v0.3.3 (2026-12-26) · **라이선스** MIT

> **v0.3.3 참고 유튜브 추가**: 한복 복식 공부용 **참고 유튜브 채널·영상 5개**를 [`SOURCES.md`](SOURCES.md) 2-E절과 아래 [참고 유튜브](#-참고-유튜브--외부-학습-참고-링크-v033) 표에 링크로만 추가했습니다. 영상·이미지·대본은 내려받거나 복제·AI 학습에 사용하지 않았고(0건), 공식 제휴·후원·검수·감수 관계가 없습니다. 항목 63·공간 25·템플릿 18·샘플 11장은 그대로입니다.

> **v0.3.2 샘플 추가 (갓 3종)**: 갓 가이드의 **주립(주칠 갓)·백립(흰 베 갓)·삿갓** 검증 샘플 3장을 `images` 명령으로 새로 생성해 `samples/`에 추가하고 `guides/gat-guide.md` 상단 미리보기 표에 연결했습니다(**샘플 8→11장**). 항목 63·공간 25·템플릿 18은 그대로입니다.

> **v0.3.1 보너스 가이드 (갓 7종·망건·갓끈 · 생애주기 · 신발)**: 흑립·주립·백립·초립·패랭이·전립·삿갓의 구조·착용 맥락·양태 크기 변화와 갓끈·갓영·망건(`guides/gat-guide.md`), 남녀 생애주기별 한복(돌복→미혼→혼례→기혼→회갑→상례)과 신발·덧신(꽃신·태사혜·흑목화·짚신·미투리·나막신·버선·누비버선·타래버선, 한국 나막신 vs 일본 게타 구조 차이) (`guides/lifecycle-and-footwear.md`). **항목 63·공간 25·템플릿 18·샘플 8장은 v0.3 그대로**이며, v0.3.1은 새 가이드 2종만 추가했습니다(새 이미지 생성 없음).
> **v0.3 추가 (생활·관리·군인·지역·아이·사계절·계급)**: 궁녀·상궁, 내관·내시, 무관 구군복, 포졸, 사또·수령, 어린이 색동 돌복, 기녀 한복, 서민 생활 한복, 제주 갈옷 / 저고리·치마·무지기·사폭바지·마고자·조끼 세부 / 방한모·토시 / 상평통보·마패·호패·주머니 / 지우산·청사초롱·부채·담뱃대·보자기·소반·놋그릇 + 11개 공간(동헌·주막·제주 돌담·서원·광화문·아미산·명정전·춘당지·중화전·숭정전·종묘 정전). **항목 32→63, 공간 14→25, 템플릿 T15~T18, 샘플 5→8장, 신규 가이드 3종**.
> **v0.2**: 조선 왕 홍룡포·익선관·옥대, 왕비 적의·대수·금박 당의, 어보·어책·연, 어좌·일월오봉도, 왕비 침전 내부, 템플릿 T11~T14.

---

## 🖼️ 샘플 미리보기 (11장 · 모두 AI 생성 창작 컷)

<table>
  <tr>
    <td align="center" width="33%"><img src="samples/joseon_woman_dangui_9x16.png" alt="조선 여성 당의·치마저고리 (9:16)" width="240"><br><sub><b>조선 여성 · 당의/치마저고리</b><br>동정 · 고름 · 배래 · 쪽머리와 비녀</sub></td>
    <td align="center" width="33%"><img src="samples/joseon_scholar_dopo_9x16.png" alt="조선 선비 도포+흑립 (9:16)" width="240"><br><sub><b>조선 선비 · 도포 + 흑립</b><br>직령 교임 · 두리소매 · 갓·망건 · 툇마루</sub></td>
    <td align="center" width="33%"><img src="samples/joseon_palace_background_9x16.png" alt="조선 고궁 정전 배경 (9:16, 인물 없음)" width="240"><br><sub><b>조선 고궁 · 근정전 계열 배경</b><br>회색 무유 기와 · 단청 · 2중 월대 · 박석 마당</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><img src="samples/joseon_king_gonryongpo_9x16.png" alt="조선 왕 홍룡포·익선관·어좌·일월오봉도 (9:16)" width="240"><br><sub><b>조선 왕 · 홍룡포 + 익선관</b><br>오조원룡보 · 옥대 · 목화 · 어좌·일월오봉도·보개</sub></td>
    <td align="center" width="33%"><img src="samples/joseon_queen_jeogui_9x16.png" alt="조선 왕비 적의·대수 대례복 (9:16)" width="240"><br><sub><b>조선 왕비 · 적의 + 대수</b><br>심청색 꿩무늬 · 하피·폐슬·대대 · 봉잠·떨잠</sub></td>
    <td align="center" width="33%"><img src="samples/joseon_military_gugunbok_9x16.png" alt="조선 무관 구군복·전립·전복·동헌 (9:16)" width="240"><br><sub><b>조선 무관 · 구군복</b><br>전립(공작 깃·붉은 술) · 전복 · 전대 · 환도 · 동헌</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><img src="samples/joseon_child_saekdong_9x16.png" alt="어린이 색동 돌복·한옥 마당 (9:16)" width="240"><br><sub><b>어린이 · 색동 돌복</b><br>오방색 색동 소매 · 다홍 치마 · 돌띠 · 복건 · 타래버선</sub></td>
    <td align="center" width="33%"><img src="samples/jeju_garot_stonewall_9x16.png" alt="제주 갈옷·현무암 돌담길·초가 (9:16)" width="240"><br><sub><b>제주 갈옷 · 돌담길</b><br>감물 들인 붉은 갈색 · 현무암 돌담 · 새줄 얽은 초가</sub></td>
    <td align="center" width="33%"><img src="samples/joseon_gat_jurip_9x16.png" alt="조선 주립(주칠 갓)·당상관·궁장 (9:16)" width="240"><br><sub><b>조선 주립 · 朱笠 (주칠 갓)</b><br>주홍 옻칠 모옥·넓은 양태 · 검은 망건 · 호박 구슬 갓끈 · 감색 철릭</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><img src="samples/joseon_gat_baengnip_9x16.png" alt="조선 백립(흰 베 갓)·삼베 상복·한옥 마당 (9:16)" width="240"><br><sub><b>조선 백립 · 白笠 (흰 베 갓)</b><br>흰 베 덮은 모옥·양태 · 흰 베 띠 · 미표백 삼베 상복</sub></td>
    <td align="center" width="33%"><img src="samples/joseon_gat_satgat_9x16.png" alt="조선 삿갓·미표백 베·짚신·안개 산길 (9:16)" width="240"><br><sub><b>조선 삿갓 · 蘆笠 (대오리 원뿔)</b><br>촘촘한 한 덩어리 원뿔 · 짙은 테두리 · 베 턱끈 · 짚신 · 안개 산길</sub></td>
    <td align="center" width="33%"></td>
  </tr>
</table>

> 샘플 11장은 모두 프롬프트만으로 AI 생성한 검증용 이미지(756×1344, 9:16)입니다. 생성 원문 프롬프트와 검수 결과는 [`samples/README.md`](samples/README.md)에 있습니다.
> 모든 샘플은 새로 AI 생성한 순수 창작 컷이며, 박물관·기관 사진·도면을 복제·저장한 것은 0건입니다.

---

## 왜 필요한가

AI 이미지·영상 모델에 "Korean traditional dress" 또는 "Asian palace"만 입력하면 결과가 **일본 기모노·사무라이**나
**중국 한푸·자금성(금지성)** 으로 흔해 빠집니다. 이유는 두 가지예요.

1. **단어만으로는 복식·건축 구조가 전달되지 않는다.** "한복"이라는 라벨보다 `동정(dongjeong)`·`고름(goreum)`·
   `배래(baerae)`·`치마(chima)` 같은 **부분 명칭**이 훨씬 강한 앵커가 됩니다.
2. **비슷한 이웃 문화의 시각 자료가 훈련 데이터에서 더 많다.** 그래서 적극적으로 **네거티브**로 밀어내야 합니다.

`hanbok-prompt-kit`은 전 세계 AI 크리에이터가 **바로 복사·붙여넣기**할 수 있는 한국 전용 프롬프트·구조 자산을 목표로 합니다.
모든 사실은 공식·공공 자료에서 확인했고(`SOURCES.md`), 추측은 넣지 않았습니다.

---

## 구성

```
hanbok-prompt-kit/
├─ README.md                         이 문서 (한국어 + English summary)
├─ LICENSE                           MIT License
├─ SOURCES.md                        출처 URL·확인 사실·공공누리 라이선스 메모 (v0.3~v0.3.3 추가 출처·참고 유튜브 포함)
├─ data/
│  ├─ catalog.json                   한복 복식·머리·장신구·소품 63항목 (구조화 JSON)
│  └─ palace-backgrounds.json        조선 궁궐·한옥·지방·제주·서원 배경 25곳 (구조화 JSON)
├─ guides/
│  ├─ anti-confusion-negative.md     기모노·한푸·자금성·일본 성·청·명·사무라이·류큐 혼동 방지 네거티브 & 앵커 (v0.3 확장)
│  ├─ prompts-ready.md               9:16 / 16:9 실전 프롬프트 18종 (v0.3: T15~T18 추가)
│  ├─ hanbok-anatomy.md              [신규] 한복 부위별 구조 용어 치트시트 (깃·동정·섶·고름·배래·스란단…)
│  ├─ seasonal-hanbok.md             [신규] 남녀 사계절 한복 가이드 (겹옷·홑옷·솜옷/누비 + 복붙 스니펫 6종)
│  ├─ rank-and-class.md              [신규] 신분·품계별 복식 구분 치트시트 (+ 댕기·비녀 구분 표)
│  ├─ gat-guide.md                   [v0.3.1] 조선 갓 7종(흑립·주립·백립·초립·패랭이·전립·삿갓) + 갓끈·갓영·망건 + 양태 변화 + 영문 프롬프트·네거티브
│  └─ lifecycle-and-footwear.md      [v0.3.1] 남녀 생애주기 한복(돌복→회갑→상례) + 신발·덧신(꽃신·태사혜·흑목화·짚신·미투리·나막신·버선) + 나막신 vs 게타 구분
├─ samples/
│  ├─ README.md                     샘플 11장 생성 프롬프트 원문·검수 결과 기록
│  ├─ joseon_woman_dangui_9x16.png   조선 여성 당의/치마저고리 (9:16)
│  ├─ joseon_scholar_dopo_9x16.png   조선 선비 도포+흑립 (9:16)
│  ├─ joseon_palace_background_9x16.png  조선 고궁 배경 (9:16, 인물 없음)
│  ├─ joseon_king_gonryongpo_9x16.png    조선 왕 홍룡포·익선관·어좌·일월오봉도 (9:16)
│  ├─ joseon_queen_jeogui_9x16.png       조선 왕비 적의·대수 대례복 (9:16)
│  ├─ joseon_military_gugunbok_9x16.png  [v0.3] 무관 구군복 + 동헌 (9:16)
│  ├─ joseon_child_saekdong_9x16.png     [v0.3] 어린이 색동 돌복 + 한옥 마당 (9:16)
│  ├─ jeju_garot_stonewall_9x16.png      [v0.3] 제주 갈옷 + 현무암 돌담길 (9:16)
│  ├─ joseon_gat_jurip_9x16.png          [v0.3.2] 주립(주칠 갓) + 당상관·궁장 (9:16)
│  ├─ joseon_gat_baengnip_9x16.png       [v0.3.2] 백립(흰 베 갓) + 삼베 상복 (9:16)
│  └─ joseon_gat_satgat_9x16.png         [v0.3.2] 삿갓 + 미표백 베·짚신·안개 산길 (9:16)
└─ scripts/
   ├─ build_catalog.py              catalog.json 재생성 스크립트 (v0.3 항목은 v03_catalog_items.py에서 불러옴)
   ├─ build_palace.py               palace-backgrounds.json 재생성 스크립트 (v0.3 공간은 v03_palace_spaces.py)
   ├─ v03_catalog_items.py          [v0.3] 신규 31항목 데이터 모듈
   ├─ v03_palace_spaces.py          [v0.3] 신규 11공간 데이터 모듈
   └─ validate.py                   JSON 구조·항목 수·필수 키·개인정보 토큰 검증
```

### 수록 항목 (63)

- **시대 (3)**: 삼국시대 기초 복식 · 통일신라 단령 관복·여성 복식 · 고려 사색 공복·백저포
- **여성 (13)**: 조선 후기 치마저고리 · 당의 · 장옷·쓰개치마 · 활옷 · 원삼 · 배자 · 적의(왕비) · 왕비 금박 당의 / **[v0.3]** 궁녀·상궁 · 기녀 한복 · 저고리 세부(민·반회장·삼회장·길이 변화) · 치마 세부(스란·대란·꼬리치마) · 무지기·대슘 속치마
- **남성 (13)**: 도포 · 철릭 · 쾌자 · 곤룡포·익선관 · 관복(단령·사모) · 두루마기 / **[v0.3]** 내관·내시 · 무관 구군복 · 포졸 · 사또·지방 수령 · 사폭바지 · 마고자 · 조끼
- **아동 (1)**: **[v0.3]** 어린이 색동저고리·돌복
- **민속·지역 (2)**: **[v0.3]** 서민 생활 한복 · 제주 갈옷
- **겨울 (6)**: **[v0.3]** 남바위 · 아얌 · 조바위 · 볼끼 · 풍차 · 토시
- **머리·장신구 (9)**: 쪽머리·비녀 · 족두리 · 화관 · 첩지 · 노리개 · 갓(흑립)·망건 · 사모 · 정자관 · 왕비 대수·어여머리
- **소품 (16)**: 꽃신 · 태사혜 · 버선 · 부채 · 어보·어책 · 연 / **[v0.3]** 상평통보 · 마패 · 호패 · 두루주머니·귀주머니 · 지우산 · 청사초롱 · 합죽선·태극선 · 곰방대·장죽 · 보자기·조각보 · 소반·놋그릇

### 수록 배경 (25)

- **궁궐 정전·전각 (palace_hall 5)**: 경복궁 근정전 / 창덕궁 인정전 / **[v0.3]** 창경궁 명정전 · 덕수궁 중화전 · 경희궁 숭정전
- **궁궐 누각·정원 (palace_pavilion 2, palace_garden 3)**: 경회루 · 향원정 / 창덕궁 후원(부용지·주합루) / **[v0.3]** 창경궁 춘당지 · 경복궁 아미산 굴뚝
- **궁궐 문·사당**: **[v0.3]** 경복궁 광화문 · 종묘 정전
- **왕실 내부 (palace_interior 3)**: 근정전 어좌·일월오봉도 · 인정전 어좌·일월오봉도 · 교태전·대조전 왕비 침전
- **근대·성곽 (modern_palace 1, fortress 1)**: 덕수궁 석조전 · 수원화성 방화수류정
- **한옥 (hanok 4)**: 안채 · 사랑채·툇마루 · 마당 · 기와 담장·꽃담
- **지방·생활 (v0.3)**: 동헌·관아 · 저잣거리·주막 · 제주 현무암 돌담·초가 · 서원·향교

각 항목·공간에는 한국어 명칭, 영문 표기, 로마자, 시대·맥락, **구조 특징**, **색감**, **영문 프롬프트 블록**,
**전용 네거티브 키워드**, 사실 메모, 출처 URL이 들어 있습니다.

---

## 빠른 사용법

### 1. 항목 고르기

```bash
python3 - <<'EOF'
import json
c = json.load(open('data/catalog.json'))
for i in c['items']:
    print(i['category'].ljust(8), i['id'].ljust(36), i['name_ko'])
p = json.load(open('data/palace-backgrounds.json'))
for s in p['spaces']:
    print(s['category'].ljust(16), s['id'].ljust(36), s['name_ko'])
EOF
```

### 2. 프롬프트 조립 (공식)

```
[인물·한복 prompt_block_en] + [배경 prompt_block_en] + [빛·렌즈·움직임]
+ [global_anchor.positive_anchor_en]
```

네거티브는 세 겹을 합칩니다.

```
[global_anchor.negative_global] + [항목 negative_keywords] + [배경 negative_keywords]
```

- **Midjourney**: 끝에 `--ar 9:16 --style raw --no kimono, wide obi, hanfu, yellow glazed roof, Forbidden City`
- **Flow / Veo**: 프롬프트 마지막에 `Avoid: ...` 자연어 문장으로
- **Nano Banana**: 대화형 지시 + `--edit` 로 기존 이미지의 한복 구조는 유지
- **Stable Diffusion / ComfyUI**: Negative prompt 칸에 그대로

### 3. 바로 쓰는 예시

**9:16 · 조선 무관 구군복 + 동헌**

```
Vertical 9:16 full-body portrait of a Korean Joseon dynasty military officer in full gugunbok ceremonial uniform: a black
felt jeollip hat with a wide upturned brim, a red silk tassel and a peacock feather with amber beads on the crown; a
narrow-sleeved dark indigo dongdari under-robe; over it a sleeveless dark navy jeonbok coat with a round collar and deep
side slits; a long indigo jeondae sash around the waist; a curved hwando saber at his hip; black leather boots; behind him
a modest Joseon dongheon hall with grey unglazed giwa tiles, a wide wooden porch and restrained dancheong; clear morning
light, 85mm lens, authentic Korean Joseon military dress; no samurai armor, no kabuto, no katana, no sashimono.
```

**16:9 · 조선 저잣거리·주막 야경**

```
Cinematic 16:9 night shot of a late Joseon market street turning into a village jumak tavern: a packed-earth road lined
with low thatched houses, cloth-awning stalls, wooden pyeongsang benches, earthenware jars and a steaming iron cauldron;
two pale blue-and-red silk cheongsachorong lanterns glow warmly under a deep blue evening sky; wood smoke, warm lantern
light on the dirt road, 24fps, 35mm lens; no Chinese red lanterns, no round red lanterns with gold tassels, no Japanese
chochin, no neon, no modern signage.
```

더 많은 템플릿은 [`guides/prompts-ready.md`](guides/prompts-ready.md)(T01~T18),
혼동 방지 문구는 [`guides/anti-confusion-negative.md`](guides/anti-confusion-negative.md)에 있습니다.
부위별 구조는 [`guides/hanbok-anatomy.md`](guides/hanbok-anatomy.md), 사계절은 [`guides/seasonal-hanbok.md`](guides/seasonal-hanbok.md),
신분·품계·댕기/비녀는 [`guides/rank-and-class.md`](guides/rank-and-class.md)를 보세요.
**[v0.3.1]** 갓 7종·망건·갓끈은 [`guides/gat-guide.md`](guides/gat-guide.md), 생애주기 한복·신발·덧신(나막신 vs 게타 포함)은 [`guides/lifecycle-and-footwear.md`](guides/lifecycle-and-footwear.md)에 있습니다.

### 4. 검증

```bash
python3 scripts/build_catalog.py && python3 scripts/build_palace.py && python3 scripts/validate.py
```

---

## 핵심 구조 앵커 (외워 두면 편한 5가지)

| 부위 | 한복 앵커 | 절대 넣지 말 것 |
|---|---|---|
| 목 | **흰 동정(dongjeong)** 띠 | 기모노 깊은 V자 교령 |
| 가슴 | **긴 고름(goreum)** 하나를 한 번 매어 늘어뜨림 | 넓은 오비(帯), 뒤 매듭 |
| 소매 | **곡선 배래(baerae)** 솔기 | 직사각형 긴 기모노 소매 |
| 아래 | 가슴 바로 아래에서 묶는 **풍성한 주름 치마(chima)** | 직선 통 실루엣, 가슴 위 제흉유군 |
| 머리 | **쪽머리 + 비녀** (또는 족두리·화관) | 간자시, 높은 중국 관, 긴 술 장식 |

| 궁궐 | 조선 앵커 | 자금성·일본 성 네거티브 |
|---|---|---|
| 지붕 | **회색~먹색 무유 기와**, 흰 회반죽 양성 마루 | 노란 유약 기와, 금빛 용마루, 흰 회벽 천수각 |
| 처마 | 부드러운 **곡선**(앙곡·안허리곡) | 직선 용마루, 치도리하후 박공 |
| 색 | 청록+주사 **절제 단청** | 붉은 궁벽·기둥 바다, 등불 바다 |
| 바닥 | 화강암 **월대**, **박석 마당** | 흰 대리석 계단, 다다미 |

### v0.2 · 조선 왕·왕비 앵커 (청·명·일본과 분리)

| 대상 | 조선 앵커 | 절대 넣지 말 것 |
|---|---|---|
| **왕** | **대홍색** 곤룡포(둥근 깃) · 원형 **금사 오조원룡보 4개** · 조각한 **옥대** · **익선관** · 검은 **목화** | 노란 황포, 변발, 만주식 대금깃, 청 궁모, 12류면류관 |
| **왕비** | **심청색**(또는 후기 **대홍색**) 적의 + **하피**·**폐슬**·**대대**, **삼각형 흑발 대수** + **봉잠**·**떨잠** | 봉황 날개 중국 봉관, 한푸·유군, 기모노 오비, 서양 티아라 |
| **어좌** | 연화대좌·난간 위 나무 의자 + 머리 위 **보개(닫집)**에 쌍룡 | 자금성 태화전 금빛 옥좌, 황금 기와, 붉은 기둥 바다 |
| **일월오봉도** | **해(붉음) 오른쪽 · 달(흰색) 왼쪽**, 5봉우리, 두 폭포, 적송 4그루, 물결 | 중국식 쌍룡 병풍·여의주, 용이 날아다니는 그림 |

### v0.3 · 신분·군복·지역·소품 앵커 (사무라이·청·류큐와 분리)

| 대상 | 조선 앵커 | 절대 넣지 말 것 |
|---|---|---|
| **무관 구군복** | **전립**(넓은 챙·공작 깃·붉은 술·호박 구슬) + 소매 좁은 **동다리** + **소매 없는 전복** + **긴 전대** + **환도** + 흑목화 | 사무라이 갑옷·가부토·카타나·아시가루·사시모노·청 삭갑 |
| **포졸** | **벙거지(붉은 천·'용'자)** + 좁은 소매 옷 위 **더그레(호의)** + 남색 전대 + **흰 행전** + **미투리** + 곤장/주장 | 징갓사·사무라이·중국 홍등·현대 경찰복 |
| **내관·내시** | 품계에 따른 **사모·단령** + 품대, **수염 없음** | 청 관리(변발·대금깃·말굽소매·공작 깃 삭갑), 명 환관 모자 |
| **사또·수령** | **흑단령** + **사모** + **학 흉배**(문관) + 품대 + 목화 | 청 **네모 만다린 스퀘어**, 삭갑, 변발, 황색 용포 |
| **문관 vs 무관** | 문관 **학**(당상 쌍학·당하 단학) / 무관 **호랑이**(쌍호·단호) | 문관 호랑이 흉배, 무관 학 흉배 |
| **상궁·궁녀** | 남치마 + 옥색 저고리 + **금칠/은 개구리첩지**, 어여머리 | 한푸·기모노·가발·서양 메이드복 |
| **어린이 돌복** | **오방색 색동 소매**(청·적·황·백·남) + 다홍 치마/풍차바지 + **돌띠** + **복건/굴레** + **타래버선** | 기모노·한푸·치파오·현대 아동복 |
| **제주 갈옷** | **감물 들인 붉은 갈색** + 빳빳한 무명 + **현무암 돌담(구멍)** + **새줄 얽은 초가** | 오키나와 붉은 기와·류큐·일본 민카·콘크리트 블록 |
| **청사초롱** | **청 몸통 + 홍사 상·하단** + 대나무 손잡이 + 촛불 | 중국 **붉은 원형 홍등**, 금 술, 일본 초친 |
| **지우산** | 기름 먹인 **한지** + 대나무 살 40개, 황갈색, 무장식 | 일본 **와가사**(옻칠 살·술)·중국 유지 우산 |
| **겨울모자** | **남바위·아얌·조바위·볼끼·풍차** (정수리 뚫림·모피 테두리·긴 드림) | 청 모피 관모, 우샨카, 비니, 후드 |
| **댕기·비녀** | 미혼·어린이 **댕기**(배씨·제비부리·도투락·앞댕기·쪽댕기), 기혼 **쪽머리+비녀**(용·봉잠은 왕실, 민잠·목·각은 서민) | 미혼에게 비녀, 기혼에게 긴 댕기, 서민에게 옥·금비녀 |

혼동 방지 전체 비교표는 [`guides/anti-confusion-negative.md`](guides/anti-confusion-negative.md)의 1-A~1-G,
신분별 정리는 [`guides/rank-and-class.md`](guides/rank-and-class.md)에 있습니다.

---

## 📺 참고 유튜브 — 외부 학습 참고 링크 (v0.3.3)

> **외부 참고 링크 전용**: 아래 5개 채널·영상은 한복의 착용·구성·고증을 눈으로 공부하기 위한 **외부 참고 링크**입니다. 영상·이미지·자막·대본을 내려받아 저장하거나, AI 학습에 사용하거나, 복제한 것은 **0건**입니다. 이 키트는 아래 창작자·기관과 **공식 제휴·후원·검수·감수·보증 관계가 없으며**, 공식 승인·감독을 받은 것이 아닙니다. 저작권은 각 창작자·기관에 있으므로 재사용 시 원 채널의 이용 조건을 직접 확인하세요.

| # | 채널 · 영상 | 링크 | 공부 포인트 |
|---|---|---|---|
| 1 | 한복진흥센터 (`@officialhackr`) — 한국공예디자인문화진흥원 공식 기관 | [유튜브 채널](https://www.youtube.com/channel/UCvzRQ8USmFYdekLPCriSLaQ) | `한복마름방` 전통 한복 패턴·제작 교육(장저고리·누비·보자기), `#힙한복단`, `한복웨이브` |
| 2 | 김사다함 (`@sadaham_kym`) — 남자 전통 한복 생활인 (2023 한복진흥센터 한복홍보대사) | [유튜브 채널](https://www.youtube.com/@sadaham_kym) | 도포·철릭·액주름포·행전·쓰개 등 실생활 착용·고증 |
| 3 | 한복씨 (`@hanbok_c`) | [유튜브 채널](https://www.youtube.com/channel/UCl4nYS_f6QtgHKYtgnImFAQ) | 여성 한복 일상 착용과 현대적 재해석·확장성 |
| 4 | 원광디지털대학교 한국복식과학학과 — 조선시대 왕의 '출근룩' 익선관복 해설 | [유튜브 영상](https://www.youtube.com/watch?v=jc8ZsnyJfvI) | 곤룡포·익선관·옥대·화 착용 순서와 복식 디테일 학술 해설 |
| 5 | 영화의상 리뷰 Costume Reviewer — 넷플릭스 《동궁》 의상 집중 리뷰 | [유튜브 영상](https://www.youtube.com/watch?v=f22V6uY-WPI) | 조선 전기·후기 혼재 디테일, 용보·와룡관·여성단령·적의·볼끼·풍차·구천·소창의·상례복·족두리·너울 해설 |

자세한 확인 메모와 라이선스 주의는 [`SOURCES.md`](SOURCES.md) 2-E절에 있습니다.

---

## 라이선스

- **코드·프롬프트·카탈로그 텍스트**: [MIT License](LICENSE) © 2026 yeonseo
- **참고한 사실·자료**: 각 기관의 공공누리(KOGL) 유형 또는 이용 조건을 따릅니다. 자세한 내용은 [`SOURCES.md`](SOURCES.md)의
  라이선스 메모를 확인하세요.
- 원문 이미지·문장은 복제하지 않았고, 공식 자료의 **사실을 요약**해 새 프롬프트로 작성했습니다.
- **v0.3.3 참고 유튜브 링크**: 외부 학습·참고용 링크로만 소개하며, 영상·이미지·자막·대본은 내려받거나 복제·AI 학습에 사용하지 않았습니다. 해당 창작자·기관과 공식 제휴·후원·검수·감수·보증 관계가 없습니다.

---

## 기여 안내

1. 새 복식·공간을 추가할 때는 **공식·공공 자료에서 사실을 확인**한 뒤 `scripts/build_catalog.py`(또는 `v03_catalog_items.py`) /
   `scripts/build_palace.py`(또는 `v03_palace_spaces.py`)에 항목을 추가하고 JSON을 재생성해 주세요.
2. 모든 항목에는 `prompt_block_en`, `negative_keywords`, `facts`, `sources`를 **반드시** 넣습니다.
3. 확인되지 않은 연대·구조·명칭은 넣지 않습니다. 추정이면 `facts`에 "추정"이라고 표시합니다.
4. 개인정보·실제 인물 사진·저작권이 불분명한 이미지는 올리지 않습니다.
5. 이미지 샘플을 추가할 때는 `samples/`에 넣고 `guides/anti-confusion-negative.md`의 체크리스트를 통과한 것만 올립니다.
6. 모든 기여는 MIT 라이선스로 배포됩니다.

---

## English summary

**hanbok-prompt-kit v0.3.3** is a compact, source-checked prompt and structure kit for generating
**Korean hanbok** and **Joseon palace / hanok / local places** with AI image and video models.

- `guides/gat-guide.md` **(v0.3.1)** — **7 Joseon gat hats** (heungnip black gat, jurip crimson gat, baengnip white mourning gat, chorip yellow bamboo youth hat, paeraengi open-weave commoner hat, jeollip felt military gat, satgat deep reed cone) with anatomy, chin-cord (gatkkeun) and horsehair manggeon details, a brim-size timeline from the 15th to the 19th century, whole copy-paste English prompt blocks, and strict negatives against Japanese sugegasa/jingasa, Chinese douli, Qing court hats and Western fedoras.
- `guides/lifecycle-and-footwear.md` **(v0.3.1)** — male & female **life-stage hanbok** (dolbok → childhood → unmarried → wedding → married → 60th birthday → mourning) plus **shoes and sockwear** (kkotshin danghye/unhye/suhye, taesahye, heukmokhwa, jipsin, mituri, namaksin, beoseon, nubi-beoseon, tarae-beoseon) with compact English tokens, a decisive **Korean namaksin vs Japanese geta** structure comparison, and a shared shoe negative (`no geta, no zori, no tabi split-toe socks`).
- `data/catalog.json` — **63 entries**: 3 historical periods; 13 women's (incl. queen's jeogui, geumbak dangui, court lady sanggung,
  gisaeng hanbok, jeogori/chima variants, mujigi underskirt); 13 men's (incl. king's gonryongpo, eunuch naegwan, gugunbok military
  officer, pojol police soldier, satto magistrate, sapok baji, magoja, joeggi); 1 child (saekdong dolbok); 2 folk/regional
  (commoner hanbok, Jeju garot); 6 winter (nambawi, ayam, jobawi, bolkki, pungcha, tosi); 9 head/accessories; 16 props
  (incl. sangpyeongtongbo coin, mapae, hopye, jumeoni, jiwoosan umbrella, cheongsachorong lantern, hapjukseon/taegeukseon fan,
  gombangdae pipe, bojagi/jogakbo, soban & brass yugi).
- `data/palace-backgrounds.json` — **25 verified spaces**: Gyeongbokgung (Geunjeongjeon, Gyeonghoeru, Hyangwonjeong, Gwanghwamun,
  Amisan chimneys, throne/Irworobongdo), Changdeokgung (Injeongjeon, Huwon, throne, queen's quarters), Changgyeonggung
  (Myeongjeongjeon, Chundangji), Deoksugung (Seokjojeon, Junghwajeon), Gyeonghuigung (Sungjeongjeon), Suwon Hwaseong
  (Banghwasuryujeong), Jongmyo Jeongjeon, 4 hanok spaces, plus local dongheon government hall, market street & jumak tavern,
  Jeju basalt doldam wall & thatched choga house, and seowon/hyanggyo Confucian academy.
- `guides/anti-confusion-negative.md` — anchors and negatives that separate hanbok from kimono/hanfu, Joseon palace architecture
  from the Forbidden City and Japanese castles/shrines, the Joseon king & queen from Qing/Ming emperors and the Japanese emperor,
  and (v0.3) Joseon military/police/eunuch/magistrate from samurai/ashigaru/Ming-Qing soldiers and Qing mandarins, Jeju doldam/choga
  from Okinawan/Japanese rural walls, plus local props (cheongsachorong, jiwoosan, haetae, fans, winter caps).
- `guides/prompts-ready.md` — **18 copy-paste templates** (T15–T18 new in v0.3: gugunbok at a dongheon, child saekdong dolbok,
  Jeju garot doldam path, market/jumak night scene with cheongsachorong).
- `guides/hanbok-anatomy.md` — part-by-part anatomy keywords (git, dongjeong, seop, goreum, baerae, kkeutdong, seurandan…).
- `guides/seasonal-hanbok.md` — men's & women's four-season guide (lined autumn/spring, sheer ramie/hemp summer, padded/quilted winter)
  with 6 ready-to-paste snippets.
- `guides/rank-and-class.md` — rank and class cheat sheet (royal dragon badges, civil crane vs military tiger, rank belts, commoners,
  and a daenggi / binyeo hair-ornament table).
- `samples/` — **11 visually checked 9:16 sample images** (3 new in v0.3.2: red jurip official, white baengnip mourner, satgat traveler; v0.3 added gugunbok officer, saekdong dolbok child, Jeju garot woman).
- `SOURCES.md` — source URLs, verified facts, and KOGL license notes (no text, photos or drawings copied). Section 2-D lists the v0.3.1 hat/footwear/lifecycle sources, and section 2-E lists the **v0.3.3 reference YouTube channels/videos** as external study links only (no footage, images or scripts downloaded, copied or used for AI training; no official endorsement, review, supervision or affiliation with any creator or institution).

**License**: MIT for code and prompt text; source facts follow each institution's public license (see `SOURCES.md`).
**Author**: yeonseo (연서AI스튜디오) · [@yeonseo-studio](https://github.com/yeonseo-studio/hanbok-prompt-kit)

---

## 한계와 면책

- 이 키트는 **표현 보조 도구**이며 역사 고증의 최종 기준이 아닙니다. 전시·출판·학술 용도라면 `SOURCES.md`의 1차 자료를
  직접 확인하세요.
- 모든 프롬프트는 2026-12-26 기준의 주요 모델(Flow/Veo, Midjourney, Nano Banana 계열)에서 검증한 문구를 기반으로 하지만,
  모델 업데이트에 따라 결과가 달라질 수 있습니다.
- 샘플 이미지는 **AI 생성 검증용**이며 실제 유물 사진이 아닙니다.
- v0.3.3에 추가한 유튜브 채널·영상 5개는 **외부 학습·참고 링크**일 뿐이며, 이 키트와 공식 제휴·후원·검수·감수·보증 관계가 없습니다. 영상·이미지·대본은 내려받거나 복제·AI 학습에 사용하지 않았습니다.

---

## 만든 사람 & 맞춤 의뢰 · Maker & Commissions

`hanbok-prompt-kit`은 연서AI스튜디오(yeonseo-studio)가 만들고 MIT 라이선스로 공개합니다. 이 키트에 없는 한복·궁궐 컷이나 영상이 필요하면 아래에서 맞춤 제작을 의뢰할 수 있습니다.
Built and maintained by yeonseo-studio (연서AI스튜디오) under the MIT License. For custom hanbok or palace visuals and videos beyond this kit, commissions are open below.

- **Instagram** · [@yeonseo.studio](https://www.instagram.com/yeonseo.studio/) — 새 한복·궁궐 샘플과 제작 소식 / new samples and studio notes
- **Fiverr** · [Hanbok AI Visuals](https://www.fiverr.com/s/8xKwj0q) — 한복 인물·궁궐 AI 이미지 맞춤 제작 / custom hanbok character and palace visuals
- **Fiverr** · [AI Short-Form Videos](https://www.fiverr.com/s/wbDRP0r) — AI 숏폼 영상 제작 / AI short-form video production
- **크몽 (Kmong)** · [가게 SNS 첫 세팅 AI 숏폼과 카드뉴스](https://kmong.com/gig/993712) — 가게 SNS용 숏폼·카드뉴스 제작 (한국어 상담) / Korean-language gig for shop social media

위 링크는 키트를 쓰는 데 필요하지 않습니다. 무료 공개와 MIT 라이선스는 그대로입니다.
None of these links are required to use the kit. It stays free under the MIT License.
