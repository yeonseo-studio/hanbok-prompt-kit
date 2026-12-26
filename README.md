# 👘 hanbok-prompt-kit · v0.2

> 한국 한복과 조선 고궁·한옥을 **AI 이미지·영상에서 정확하게** 그리기 위한 경량 프롬프트·구조 오픈소스 도감.
> A lightweight open-source prompt & structure kit for Korean hanbok and Joseon palace/hanok backgrounds in AI image & video generation.

**제작** yeonseo (연서AI스튜디오) · [@mokhyesoon](https://github.com/mokhyesoon) · **버전** v0.2.0 (2026-12-26) · **라이선스** MIT

> **v0.2 추가 (조선 왕실)**: 왕 홍룡포·익선관·옥대·목화(곤룡포 보강), 왕비 적의·대수/어여머리·봉잠·떨잠·금박 당의, 어보·어책·왕실 가마(연), 근정전·인정전 어좌·일월오봉도, 교태전·대조전 왕비 전각 내부, 조선 왕 vs 청·명 황제 vs 일본 천황 혼동 방지 표, 정통 템플릿 T11~T14, 정통 샘플 2장.

---

## 🖼️ 샘플 미리보기

<table>
  <tr>
    <td align="center" width="33%"><img src="samples/joseon_woman_dangui_9x16.png" alt="조선 여성 당의·치마저고리 (9:16)" width="240"><br><sub><b>조선 여성 · 당의/치마저고리</b><br>동정 · 고름 · 배래 · 쪽머리와 비녀</sub></td>
    <td align="center" width="33%"><img src="samples/joseon_scholar_dopo_9x16.png" alt="조선 선비 도포+흑립 (9:16)" width="240"><br><sub><b>조선 선비 · 도포 + 흑립</b><br>직령 교임 · 두리소매 · 갓·망건 · 툇마루</sub></td>
    <td align="center" width="33%"><img src="samples/joseon_palace_background_9x16.png" alt="조선 고궁 정전 배경 (9:16, 인물 없음)" width="240"><br><sub><b>조선 고궁 · 근정전 계열 배경</b><br>회색 무유 기와 · 단청 · 2중 월대 · 박석 마당</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><img src="samples/joseon_king_gonryongpo_9x16.png" alt="조선 왕 홍룡포·익선관·어좌·일월오봉도 (9:16)" width="240"><br><sub><b>조선 왕 · 홍룡포 + 익선관</b><br>오조원룡보 · 옥대 · 목화 · 어좌·일월오봉도·보개</sub></td>
    <td align="center" width="33%"><img src="samples/joseon_queen_jeogui_9x16.png" alt="조선 왕비 적의·대수 대례복 (9:16)" width="240"><br><sub><b>조선 왕비 · 적의 + 대수</b><br>심청색 꿩무늬 · 하피·폐슬·대대 · 봉잠·떨잠</sub></td>
    <td align="center" width="33%"></td>
  </tr>
</table>

> 샘플 5장은 모두 프롬프트만으로 AI 생성한 검증용 이미지(756×1344, 9:16)입니다. 생성 원문 프롬프트와 검수 결과는 [`samples/README.md`](samples/README.md)에 있습니다.
> 모든 샘플은 새로 AI 생성한 순수 창작 컷이며, 박물관·기관 사진·도면을 복제·저장한 것은 0건입니다.

---

## 왜 필요한가

AI 이미지·영상 모델에 "Korean traditional dress" 또는 "Asian palace"만 입력하면 결과가 **일본 기모노·사무라이**나
**중국 한푸·자금성(금지성)** 으로 흔해 빠집니다. 이유는 두 가지예요.

1. **단어만으로는 복식·건축 구조가 전달되지 않는다.** "한복"이라는 라벨보다 `동정(dongjeong)`·`고름(goreum)`·
   `배래(baerae)`·`치마(chima)` 같은 **부분 명칭**이 훨씬 강한 앵커가 됩니다.
2. **비슷한 이웃 문화의 시각 자료가 훈련 데이터에서 더 많다.** 그래서 적극적으로 **네거티브**로 밀어내야 합니다.

`hanbok-prompt-kit`은 중국의 `ban-ge/hanfu-pose`처럼, 전 세계 AI 크리에이터가 **바로 복사·붙여넣기**할 수 있는
한국 전용 프롬프트·구조 자산을 목표로 합니다. 모든 사실은 공식·공공 자료에서 확인했고(`SOURCES.md`),
추측은 넣지 않았습니다.

---

## 구성

```
hanbok-prompt-kit/
├─ README.md                         이 문서 (한국어 + English summary)
├─ LICENSE                           MIT License
├─ SOURCES.md                        출처 URL·확인 사실·공공누리 라이선스 메모
├─ data/
│  ├─ catalog.json                   한복 복식·머리·장신구·소품 32항목 (구조화 JSON)
│  └─ palace-backgrounds.json        조선 궁궐·한옥·왕실 내부 배경 14곳 (구조화 JSON)
├─ guides/
│  ├─ anti-confusion-negative.md     기모노·한푸·자금성·일본 성·청·명 황제 혼동 방지 네거티브 & 구조 앵커
│  └─ prompts-ready.md               9:16 / 16:9 실전 프롬프트 14종 (Flow·Veo·Midjourney·Nano Banana)
├─ samples/
│  ├─ README.md                     샘플 생성 프롬프트 원문·검수 결과 기록
│  ├─ joseon_woman_dangui_9x16.png   조선 여성 당의/치마저고리 검증 샘플 (9:16)
│  ├─ joseon_scholar_dopo_9x16.png   조선 선비 도포+흑립 검증 샘플 (9:16)
│  ├─ joseon_palace_background_9x16.png  조선 고궁 배경 검증 샘플 (9:16, 인물 없음)
│  ├─ joseon_king_gonryongpo_9x16.png    조선 왕 홍룡포·익선관·어좌·일월오봉도 검증 샘플 (9:16)
│  └─ joseon_queen_jeogui_9x16.png       조선 왕비 적의·대수 대례복 검증 샘플 (9:16)
└─ scripts/
   ├─ build_catalog.py               catalog.json 재생성 스크립트
   ├─ build_palace.py                palace-backgrounds.json 재생성 스크립트
   └─ validate.py                    JSON 구조·항목 수·필수 키·개인정보 토큰 검증
```

### 수록 항목

- **시대 (3)**: 삼국시대 기초 복식 · 통일신라 단령 관복·여성 복식 · 고려 사색 공복·백저포
- **여성 (8)**: 조선 후기 치마저고리 · 당의 · 장옷·쓰개치마 · 활옷 · 원삼 · 배자 · **적의(왕비 대례복)** · **왕비 금박 당의(오조룡보)**
- **남성 (6)**: 도포 · 철릭 · 쾌자 · **곤룡포·익선관(왕의 시사복 — 홍룡포·옥대·흑화)** · 관복(단령·사모) · 두루마기
- **머리·장신구 (9)**: 쪽머리·비녀 · 족두리 · 화관 · 첩지 · 노리개 · 갓(흑립)·망건 · 사모 · 정자관 · **왕비 대수·어여머리(봉잠·떨잠)**
- **소품 (6)**: 꽃신(당혜·운혜·수혜) · 태사혜 · 버선 · 부채 · **어보·어책** · **왕실 가마(연)**
- **배경 (14)**: 경복궁 근정전 · 경회루 · 향원정 / 창덕궁 인정전 · 후원(부용지·주합루) / 덕수궁 석조전 /
  수원화성 방화수류정 / 한옥 안채 · 사랑채·툇마루 · 마당 · 기와 담장·꽃담 /
  **근정전 어좌·일월오봉도(당가)** · **인정전 어좌·일월오봉도** · **교태전·대조전 왕비 침전 내부**

각 항목에는 한국어 명칭, 영문 표기, 로마자, 시대·신분 맥락, **구조 특징**, **색감**, **영문 프롬프트 블록**,
**전용 네거티브 키워드**, 사실 메모, 출처 URL이 들어 있습니다.

---

## 빠른 사용법

### 1. 항목 고르기

```bash
# 카탈로그 항목 id 목록
python3 - <<'EOF'
import json
c = json.load(open('data/catalog.json'))
for i in c['items']:
    print(i['category'].ljust(8), i['id'].ljust(36), i['name_ko'])
p = json.load(open('data/palace-backgrounds.json'))
for s in p['spaces']:
    print(s['category'].ljust(14), s['id'].ljust(36), s['name_ko'])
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

**9:16 · 조선 여성 당의 + 경복궁 향원정**

```
A Korean Joseon dynasty royal woman wearing a green silk dangui: knee-length over-jacket with a white dongjeong collar band,
deep side slits from the armpit, rounded front hem corners that curl inward, long silk goreum ribbon, worn over a full pleated
crimson chima; hair in a low chignon with a binyeo hairpin and a small black jokduri; norigae tassel; standing beside a lotus pond
with a hexagonal two-storey pavilion in the background — grey six-sided tiled roof, timber lattice windows, restrained teal-green
and cinnabar dancheong; soft dawn mist, 9:16 vertical full-body shot, authentic Korean hanbok and Joseon palace.
```

**16:9 · 경복궁 근정전 배경 (인물 없음)**

```
Geunjeongjeon Hall of Gyeongbokgung Palace: a two-storey Korean hip-and-gable palace hall with grey-charcoal tiled roof,
whitewashed ridge, upturned eave corners, dense teal-green and cinnabar dancheong bracket clusters, dark red-brown round columns,
two-tier granite stone platform with carved balustrades and zodiac animal posts, wide courtyard of rough bakseok stones,
pine-covered mountain behind, clear autumn morning light, 16:9 cinematic, no people, authentic Korean palace architecture.
```

더 많은 템플릿은 [`guides/prompts-ready.md`](guides/prompts-ready.md),
혼동 방지 문구는 [`guides/anti-confusion-negative.md`](guides/anti-confusion-negative.md)에 있습니다.

### 4. 검증

```bash
python3 scripts/validate.py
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
| **왕** | **대홍색** 곤룡포(둥근 깃) · 원형 **금사 오조원룡보 4개**(가슴·등·양어깨) · 조각한 **옥대** · **익선관**(2단 모체, 뒤 양 각 위로) · 검은 **목화** | 노란 황포, 변발·삭발, 만주식 대금깃, 공작 깃 청 궁모, 12류면류관, 속대·관(冠) |
| **왕비** | **심청색**(또는 후기 **대홍색**) 적의에 **원형 꿩무늬**, 금사 오조원룡보 4개, **하피**·**폐슬**·**대대**·후수, **삼각형 흑발 대수** + **봉잠**·**떨잠** | 봉황 날개 달린 중국 봉관·긴 술, 한푸·유군·표대, 기모노 오비·후리소데, 서양 티아라 |
| **어좌** | 연화대좌·난간 위 나무 의자 + 머리 위 **보개(닫집)**에 쌍룡 | 자금성 태화전 금빛 옥좌, 황금 기와, 붉은 기둥 바다, 홍등 |
| **일월오봉도** | **해(붉음) 오른쪽 · 달(흰색) 왼쪽**, 5봉우리(중앙 가장 큼), 두 폭포, 적송 4그루, 물결·흰 물거품 | 중국식 쌍룡 병풍·여의주 원형, 용이 날아다니는 그림 |
| **왕비 당의** | 연녹·녹색 **당의** + 금박·직금 봉황운문 + **오조룡보** + 용첩지·봉잠 | 원삼·활옷과 혼동, 한푸·기모노, 서양 드레스 |

혼동 방지 전체 비교표(조선 vs 청·명·일본)는 [`guides/anti-confusion-negative.md`](guides/anti-confusion-negative.md)의 1-C, 2-E~F, 3-C, 4-E, 6-B에 있습니다.

---

## 라이선스

- **코드·프롬프트·카탈로그 텍스트**: [MIT License](LICENSE) © 2026 yeonseo
- **참고한 사실·자료**: 각 기관의 공공누리(KOGL) 유형 또는 이용 조건을 따릅니다. 자세한 내용은 [`SOURCES.md`](SOURCES.md)의
  라이선스 메모를 확인하세요.
- 원문 이미지·문장은 복제하지 않았고, 공식 자료의 **사실을 요약**해 새 프롬프트로 작성했습니다.

---

## 기여 안내

1. 새 복식·공간을 추가할 때는 **공식·공공 자료에서 사실을 확인**한 뒤 `scripts/build_catalog.py` 또는
   `scripts/build_palace.py`에 항목을 추가하고 JSON을 재생성해 주세요.
2. 모든 항목에는 `prompt_block_en`, `negative_keywords`, `facts`, `sources`를 **반드시** 넣습니다.
3. 확인되지 않은 연대·구조·명칭은 넣지 않습니다. 추정이면 `facts`에 "추정"이라고 표시합니다.
4. 개인정보·실제 인물 사진·저작권이 불분명한 이미지는 올리지 않습니다.
5. 이미지 샘플을 추가할 때는 `samples/`에 넣고 `guides/anti-confusion-negative.md`의 7점 체크리스트를 통과한 것만 올립니다.
6. 모든 기여는 MIT 라이선스로 배포됩니다.

---

## English summary

**hanbok-prompt-kit v0.2** is a compact, source-checked prompt and structure kit for generating
**Korean hanbok** and **Joseon palace / hanok** settings with AI image and video models.

- `data/catalog.json` — 32 entries: 3 historical periods, 8 women's garments (incl. queen's jeogui, geumbak dangui),
  6 men's garments (incl. the king's crimson gonryongpo & ikseongwan), 9 hair/accessory entries (incl. the queen's daesu,
  phoenix and tteoljam pins), 6 items (incl. eobo royal seal & eochaek, royal palanquin yeon). Each includes Korean name,
  English name, romanization, verified structure notes, color palette, a ready-to-paste English prompt block, and item-specific negatives.
- `data/palace-backgrounds.json` — 14 verified spaces: Geunjeongjeon, Gyeonghoeru, Hyangwonjeong,
  Changdeokgung Injeongjeon, Changdeokgung Huwon (Buyongji & Juhamnu), Deoksugung Seokjojeon,
  Suwon Hwaseong Banghwasuryujeong, 4 hanok spaces (anchae, sarangchae/toenmaru, madang, tile-topped kkotdam wall),
  and 3 royal interiors: the Geunjeongjeon throne with Irworobongdo, the Injeongjeon throne with Irworobongdo,
  and the Gyotaejeon–Daejojeon queen's quarters.
- `guides/anti-confusion-negative.md` — anchors and negatives that separate hanbok from kimono/hanfu, Joseon palace architecture
  from the Forbidden City and Japanese castles/shrines, and the **Joseon king & queen from Qing/Ming emperors and the Japanese emperor**.
- `guides/prompts-ready.md` — 14 copy-paste templates for 9:16 short-form and 16:9 cinematic (T11–T14 add the king on the
  Irworobongdo throne, the queen in jeogui, the royal palanquin procession, and an alternate-history wide shot).
- `samples/` — 5 visually checked 9:16 sample images (2 new royal samples: king & queen).
- `SOURCES.md` — source URLs, verified facts, and KOGL license notes (no text, photos or drawings copied).

**License**: MIT for code and prompt text; source facts follow each institution's public license (see `SOURCES.md`).
**Author**: yeonseo (연서AI스튜디오) · [@mokhyesoon](https://github.com/mokhyesoon)

---

## 한계와 면책

- 이 키트는 **표현 보조 도구**이며 역사 고증의 최종 기준이 아닙니다. 전시·출판·학술 용도라면 `SOURCES.md`의 1차 자료를
  직접 확인하세요.
- 모든 프롬프트는 2026-12-26 기준의 주요 모델(Flow/Veo, Midjourney, Nano Banana 계열)에서 검증한 문구를 기반으로 하지만,
  모델 업데이트에 따라 결과가 달라질 수 있습니다.
- 샘플 이미지는 **AI 생성 검증용**이며 실제 유물 사진이 아닙니다.
