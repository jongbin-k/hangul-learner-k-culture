# 출처 및 라이선스 고지 / Attribution & License

이 문서는 `한글 배우기 · 자모·조합·따라읽기·사전`(이하 “이 앱”)에 들어 있는 외부 자료, 공공데이터, 생성 이미지, 외부 링크의 출처와 이용 조건을 사실대로 정리한 것입니다. 공개 저장소(GitHub)와 공공데이터포털 활용사례 제출 시 이 문서를 함께 올려 주세요.
*This file states, honestly, the sources and license terms of every third-party and public dataset, generated image and external link used by the app. Please keep it with the repository and the 공공데이터포털 submission.*

---

## 1. 한눈에 보기 (국문)

| 자료 | 분량 | 원출처 | 이용 조건 | 저장소 포함 여부 |
|------|-----:|--------|-----------|------------------|
| 자체 큐레이션 낱말 (`WORD_CATALOG`) | **1,284개** | 제작자 **종빈**이 직접 고른 낱말·영어 뜻·이모지 | 자체 제작(코드·문서는 MIT — `LICENSE` 참고) | 포함 (`app.py`) |
| TOPIK Vocab EN | **4,832개** | 국립국어원 「한국어 학습용 어휘 목록」(2003)을 바탕으로 한 `topik-vocab-en.csv` (영어 뜻: TOPIK Vocab) | **공공누리 제1유형(KOGL Type 1)** — 출처 표시 | 포함 (`WORD_EXTRA_BZ`) |
| Tano 단어 목록 | **981개** | `github.com/iryna-dolid/tano-word-list` (`words.csv`) — 국립국어원 한국어기초사전·한국어-외국어 학습사전(영어) 가공본 | **CC BY-SA 4.0** (원 데이터 CC BY-SA 2.0 KR) | 포함 (`WORD_EXTRA_BZ`) |
| NIKL 한국어기초사전 등급 어휘 | **2,903개** | Hugging Face `binjang/NIKL-korean-english-dictionary` (`2024_01.csv`) — 국립국어원 한국어기초사전 | **CC BY-SA 2.0 KR** | 포함 (`WORD_EXTRA_BZ`) |
| **합계** | **10,000개** (중복 0) | 위 네 출처를 합쳐 11개 분류로 재정리 | 아래 4항의 동일조건변경허락 고지 참고 | `app.py`의 `WORD_EXTRA_BZ`(bz2+base64) |
| 표준국어대사전 오픈 API | 실시간 검색 | 국립국어원 표준국어대사전 (`stdict.korean.go.kr`, 공공데이터포털 `data.go.kr/data/3057780`) | **공공누리 제1유형(KOGL Type 1)** — 출처 표시 | 포함 안 함(실시간 호출, 인증키는 사용자 설정) |
| 음성 묶음 `audio/*.mp3` (71개) | 71개 | 제작자가 한국어 음성 합성(macOS `speech` 명령, 음성 `ko-kr-assistant-3`) + `ffmpeg`으로 제작 | 자체 제작 (음성 합성 도구의 이용 약관 확인 필요 — 6항 참고) | **미포함** (공개 저장소에서 제외 — 6항 참고) |
| 음식·명소·뷰티 이미지 9장 | K-푸드 118 / K-뷰티 36 / K-명소 63 + 파노라마 7 | **AI 생성 콜라주 삽화** (사진 아님) | 자체 생성 (7항의 주의 문구 참고) | 포함 (`*.jpg`) |
| K-팝 카드 33곡 · Apple Music 미리듣기 | 33곡, 최대 200곡 검색 | iTunes Search API / Apple Music | 곡 정보·미리듣기는 Apple이 제공, 재배포하지 않고 링크·스트리밍만 함 | 카드 정보만 포함 |
| YouTube 영상·채널 | 고유 영상 링크 52개, 채널·재생목록 8개 | 각 영상의 YouTube 게시자 | 영상은 내려받지 않고 **외부 링크만** 연결 | 링크만 포함 |
| 글꼴 | — | CSS에서 `Pretendard`, `Jua` 이름만 지정 | 글꼴 파일을 저장소에 포함하지 않음(기기 설치 글꼴 사용) | 포함 안 함 |

영문 요약: *The 10,000-word catalog = 1,284 original curated entries + 4,832 entries derived from NIKL's 「한국어 학습용 어휘 목록」 (KOGL Type 1, English glosses via TOPIK Vocab EN) + 981 entries from the Tano word list (CC BY-SA 4.0, adapted from NIKL's 한국어기초사전 under CC BY-SA 2.0 KR) + 2,903 graded entries from NIKL's 한국어기초사전 via Hugging Face `binjang/NIKL-korean-english-dictionary` (CC BY-SA 2.0 KR). The combined adapted word list must remain under **CC BY-SA 4.0** with attribution and share-alike when redistributed.*

---

## 2. 낱말 데이터 10,000개의 출처와 가공 내역

`app.py`의 `WORD_EXTRA_BZ`(bz2 + base64)에는 위 표의 공개 자료를 합친 8,716개가 들어 있고, 이어서 `WORD_CATALOG`의 자체 큐레이션 1,284개와 합쳐져 정확히 **10,000개**(한국어 표제어 중복 0)가 됩니다.

### 2.1 자체 큐레이션 1,284개 (원본)
- 제작자 **종빈**이 직접 고른 낱말, 영어 뜻, 이모지입니다.
- 분류별: 인사 76 · 생활 223 · 음식 153 · 교통 74 · 가족 54 · 몸·건강 101 · 감정·표현 101 · 동사 175 · 자연·동물 128 · 시간·숫자 84 · 학교·직장 115 = **1,284개**.

### 2.2 TOPIK Vocab EN — 4,832개 (공공누리 제1유형)
- **원출처:** 국립국어원(구 국립국어연구원) 「한국어 학습용 어휘 목록」(2003, 조남호), 1단계 982개 · 2단계 2,111개 · 3단계 2,872개, 총 5,965개.
  - 국립국어원 자료실: `https://www.korean.go.kr/front/etcData/etcDataView.do?etc_seq=70` (텍스트), `...etc_seq=71` (엑셀)
  - **이용 조건:** 공공누리 제1유형(KOGL Type 1) — 출처 표시 (상업적 이용·변경 허용).
- **가져온 형태:** `https://topikvocab.foldalpha.com/download/topik-vocab-en.csv` (한국어 학습용 어휘 목록에 TOPIK Vocab이 영어 뜻·예문을 붙인 CSV). 이 앱은 그중 한국어 음절로 된 표제어 4,832개를 사용했습니다.
- **가공:** 다른 출처와 겹치지 않는 표제어만 추려 영어 뜻을 90자 안에서 다듬고, 품사·주제에 따라 이 앱의 11개 분류로 재배치했습니다.

### 2.3 Tano 단어 목록 — 981개 (CC BY-SA 4.0)
- **원출처:** `https://github.com/iryna-dolid/tano-word-list` (`words.csv`, Tano 앱의 단어 목록). 이 목록은 국립국어원 「한국어기초사전」 및 「국립국어원 한국어-외국어 학습사전(영어)」(`https://krdict.korean.go.kr`)을 **CC BY-SA 2.0 KR** 조건으로 가공한 것입니다.
- **Tano의 가공 내역(원문 고지):** 영어 뜻 축약·편집·의미 구분, 로마자 표기·빈도 순위·학습 순서·등급·앱 분류 추가, 낱말마다 사전 학습용 예문 하나를 골라 영어 번역 추가(AI 초안—Anthropic Claude—및 검수), 같은 단어·같은 뜻의 카드 205개 병합. 가공본은 **CC BY-SA 4.0**으로 공개되었습니다(CC BY-SA 2.0 KR 4(b) 조항에 따라 동일한 라이선스 요소의 후속 버전 허용).
- **Tano가 밝힌 빈도·등급 관련 출처:**
  - 국립국어원 「현대 국어 사용 빈도 조사」(조남호, 2002) — 공공누리 제1유형(KOGL Type 1)
  - 국립국어원 「한국어 학습용 어휘 목록」(조남호, 2003) — 공공누리 제1유형(KOGL Type 1)
  - OpenSubtitles 2018 자막 단어 빈도, Hermit Dave의 FrequencyWords(`https://github.com/hermitdave/FrequencyWords`) 경유 — CC BY-SA 4.0, Kiwi 형태소 분석기(`https://github.com/bab2min/Kiwi`)로 사전형으로 환원
  - 등급 구분: 국립국어원 「국제 통용 한국어 표준 교육과정 적용 연구」(2018) 누적 어휘량 기준
- **이 앱의 가공:** Tano의 짧은 영어 뜻(80자 이내)과 주제 분류를 981개 표제어에 대해 가져와 11개 분류로 재배치했습니다. (빈도 순위 숫자 자체는 앱 데이터에 저장하지 않았습니다.)

### 2.4 NIKL 한국어기초사전 등급 어휘 — 2,903개 (CC BY-SA 2.0 KR)
- **원출처:** 국립국어원 「한국어기초사전」(`https://krdict.korean.go.kr`)을 정리한 Hugging Face 데이터셋 `binjang/NIKL-korean-english-dictionary`의 `2024_01.csv` (파서: `https://github.com/binjang/NIKL-dictionary-parser`, 데이터셋 표기 라이선스 MIT, 원 사전 라이선스 **CC BY-SA 2.0 KR**).
- **가공:** 초급·중급·고급 등급이 있고 한국어 뜻·영어 정의·의미 범주가 있는 표제어 중, 앞의 출처들과 겹치지 않는 것을 등급 순(초급 → 중급 → 고급)으로 2,903개 채워 넣었습니다. 영어 정의 첫 항목을 90자 안에서 다듬고, 사전 의미 범주를 이 앱의 11개 분류로 재배치했습니다. 접사·어미·조사는 제외했습니다.

### 2.5 합친 10,000개의 분류별 수
인사 138 · 생활 3,311 · 음식 360 · 교통 329 · 가족 278 · 몸·건강 450 · 감정·표현 1,655 · 동사 2,082 · 자연·동물 359 · 시간·숫자 618 · 학교·직장 420 = **10,000개**.

---

## 3. CC BY-SA 동일조건변경허락 고지 (꼭 지켜 주세요)

이 앱에 내장된 10,000개 낱말 목록(특히 `WORD_EXTRA_BZ`를 풀면 나오는 8,716개와 그와 합쳐진 분류 결과물)은 **CC BY-SA(저작자표시-동일조건변경허락)** 자료를 가공한 것입니다. 따라서 이 목록을 포함해 이 앱을 다시 배포하거나 수정해 배포할 때는 다음을 지켜야 합니다.

1. **출처 표시(Attribution):** 국립국어원(한국어기초사전·한국어-외국어 학습사전, 한국어 학습용 어휘 목록), Tano 단어 목록(`github.com/iryna-dolid/tano-word-list`), TOPIK Vocab EN을 밝히고 각 라이선스 링크를 답니다.
2. **변경 사항 표시:** 이 앱이 한 가공(뜻풀이 축약·90자 다듬기, 중복 제외, 11개 분류 재배치, 이모지 부여, 10,000개로 합침)을 적습니다.
3. **동일 조건 변경 허락(ShareAlike):** 가공한 낱말 목록은 **CC BY-SA 4.0**(cc-by-sa-4.0, `https://creativecommons.org/licenses/by-sa/4.0/`)으로 공개해야 합니다. CC BY-SA 2.0 KR 자료를 4.0으로 올려 쓰는 것은 라이선스가 허용하는 방식입니다.
4. **추가 제한 금지:** DRM·열람 제한 등으로 위 권리를 막는 조건을 붙이지 않습니다.

영문 고지 문구(그대로 붙여넣어 쓰셔도 됩니다):

> Vocabulary data in this app is adapted from:
> - 국립국어원 한국어기초사전 (Basic Korean Dictionary) and 국립국어원 한국어-외국어 학습사전, https://krdict.korean.go.kr — CC BY-SA 2.0 KR, adapted under CC BY-SA 4.0
> - Tano word list, https://github.com/iryna-dolid/tano-word-list — CC BY-SA 4.0 (adapted from the above)
> - 국립국어원 「한국어 학습용 어휘 목록」 (2003) via TOPIK Vocab EN, https://topikvocab.foldalpha.com — 공공누리 제1유형 (KOGL Type 1)
> - NIKL Korean–English Dictionary dataset, https://huggingface.co/datasets/binjang/NIKL-korean-english-dictionary — derived from 한국어기초사전, CC BY-SA 2.0 KR
> Changes: English glosses shortened (≤90 characters), duplicate headwords removed, entries re-categorized into 11 app categories, emoji added, original 1,284 curated entries merged → 10,000 entries total. The adapted word list is released under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/).
> Frequency information in the underlying sources: 국립국어원 「현대 국어 사용 빈도 조사」(2002) and 「한국어 학습용 어휘 목록」(2003), KOGL Type 1; OpenSubtitles 2018 via Hermit Dave’s FrequencyWords (CC BY-SA 4.0), lemmatized with Kiwi.

---

## 4. 공공누리 제1유형(KOGL Type 1) 고지

- 국립국어원 「한국어 학습용 어휘 목록」, 「현대 국어 사용 빈도 조사」, 표준국어대사전 오픈 API는 **공공누리 제1유형(출처표시)** 조건으로 이용했습니다. 출처를 밝히면 상업적으로도 이용하고 변경할 수 있습니다.
- 표준국어대사전 검색 결과는 저장하지 않고 실행 중에만 화면에 표시합니다. 앱 화면과 이 문서에 **출처: 국립국어원 표준국어대사전**을 밝혀 주세요.
- 공공데이터포털 목록: 문화체육관광부_국립국어원_표준국어대사전 `https://www.data.go.kr/data/3057780/openapi.do` (이용허락범위: 공공저작물 출처표시 제1유형), 문화체육관광부_국립국어원 한국어기초사전 `https://www.data.go.kr/data/15040738/openapi.do`.

---

## 5. 표준국어대사전 오픈 API 인증키

- 이 저장소에는 어떤 오픈 API 인증키도 들어 있지 않습니다. 앱은 사용자가 등록한 인증키(`config.json`의 `dict_key`)로 국립국어원 표준국어대사전 오픈 API를 호출합니다.
- 인증키는 국립국어원 오픈 API 안내(`https://stdict.korean.go.kr/openapi/openApiInfo.do`)에서 이메일로 무료 발급받을 수 있고, 하루 호출 한도(50,000건)가 있습니다.
- `config.json`은 **절대 저장소에 커밋하지 마세요**(`.gitignore`에 넣을 것).

---

## 6. 음성 파일 (`audio/*.mp3`, 71개)

> **공개 저장소에는 포함하지 않았습니다.** Apple 음성 합성 출력물의 재배포 약관을 확인하지 못해 공개 GitHub 저장소에서는 71개 MP3를 제외했고, 발음은 실행 중 `GET /api/tts` 실시간 합성으로 제공합니다(`README.md`의 “음성 파일(`audio/`) 안내” 참고).

- 자음 14개 이름(`c0–c13`), 모음 10개(`v0–v9`), 가갸표 14줄(`row_0–row_13`, 앱에서 `ROW_TIMES`로 140칸에 잘라 사용), 기본 낱말 25개(`w0–w24`), 한·글(`s14–s15`), 쌍자음·복합모음(`extra_jamo`), 숫자 읽기(`num_native`, `num_sino`, `num_big`, `num_tens`, `num_10`)가 들어 있습니다.
- 제작: 2026-12-18, 제작자가 macOS `speech` 명령(한국어 음성 `ko-kr-assistant-3`)으로 합성한 뒤 `ffmpeg`으로 잘라 만든 자체 제작 녹음입니다.
- **공개 전 확인하실 점:** macOS 음성 합성 출력물의 재배포 조건은 Apple 소프트웨어 라이선스 약관을 따릅니다. GitHub에 공개하기 전에 약관을 한 번 확인하시고, 재배포가 어렵다면 음성 파일은 저장소에서 빼고 앱이 실행 중 `api/tts`로 소리를 내도록(또는 새로 녹음/허용된 TTS로 교체) 하는 방법이 있습니다. (`api/tts`는 Google 번역 TTS 엔드포인트를 사용하며 이 또한 공개 대규모 서비스에는 정식 API를 권장합니다.)

---

## 7. AI 생성 이미지 (음식·명소·뷰티·파노라마 스프라이트 9장)

- `kfood_pack_1–4.jpg`, `kbeauty_all.jpg`, `kplace_seoul_night_all.jpg`, `kplace_heritage_nature.jpg`, `kplace_folk_theme.jpg`, `kplace_sky_panoramas.jpg` 9장은 **AI 이미지 생성 도구(피클 `images` 명령)**로 만든 콜라주·파노라마 삽화입니다. **실제 음식·장소·제품을 촬영한 사진이 아닙니다.**
  - `kplace_seoul_night_all.jpg`(1800×1800, 6×6): 서울·고궁 야간 개장·부산·경주·무료 불빛쇼·전국 바다 명소의 콜라주 스프라이트로, 이전 `kplace_all.jpg`와 `kplace_night_hot.jpg`를 사진 손실 없이 합친 것입니다.
  - `kplace_sky_panoramas.jpg`(960×3780): 16:9 와이드 파노라마 7장을 세로로 이어 붙인 스프라이트 — 롯데월드타워 서울스카이(123층) 야간, 남산서울타워 야간, 한국의 겨울 설원, 한강 유람선 드론 야경, 여의도 봄꽃축제 벚꽃, 한강 드론 라이트 쇼, 한강 잔디밭 라면·치킨 배달 피크닉. 앱에서는 각 칸을 눌러 라이트박스로 크게 볼 수 있습니다.
- 그러므로 이 이미지를 실제 상품·명소 사진처럼 소개하거나, 실제 브랜드·업소의 사진으로 오인하게 쓰면 안 됩니다. 앱의 요리 이름, 명소 이름, K-뷰티 브랜드(설화수, 라네즈, 이니스프리 등)와 제품 이름은 **해당 권리자의 상표**이며, 정보 제공·검색 안내 목적으로만 표기했습니다. 올리브영 링크는 올리브영 공식 검색 페이지로 연결되는 링크일 뿐 제휴 관계를 뜻하지 않습니다.
- 공개 저장소 README에는 “이미지는 AI로 생성한 삽화이며 실제 사진이 아님”을 밝혀 두시길 권합니다(이 문서에 그 문구가 있습니다).

---

## 8. K-팝 카드, Apple Music 미리듣기, 외부 링크

- **K-팝 33곡 카드:** 가수·곡명·설명은 제작자가 정리한 글이고, 곡 메타데이터(`trackId`, Apple Music 링크)는 Apple의 iTunes Search API에서 확인한 값입니다. 미리듣기는 30초 홍보용 미리듣기이며 앱 화면에 “Preview provided courtesy of iTunes” 문구가 표시됩니다. 음원 파일은 저장소에 포함하지 않습니다.
- **가수 발매곡 검색(`/api/kpop_search`):** 실행 중 iTunes Search API(`https://itunes.apple.com`)를 호출해 최대 200곡의 정보와 `previewUrl`을 받아옵니다. 검색 결과는 저장하지 않습니다.
- **YouTube:** 영상은 내려받지 않으며 `youtube.com/watch`, 채널·재생목록 링크만 연결합니다. 영상 제목·채널명·설명은 각 창작자/권리자의 것이고, 일부 영상은 국가·지역에 따라 재생이 제한될 수 있습니다.
- **올리브영·VisitKorea 등 외부 링크:** 모두 공개 페이지로 연결되는 링크이며, 해당 사이트의 내용에 대한 권리는 각 사이트에 있습니다.
- **글꼴:** `index.html`은 CSS에서 글꼴 이름 `Pretendard`, `Jua`만 지정하고 글꼴 파일을 함께 배포하지 않습니다(사용자 기기의 글꼴 또는 시스템 글꼴로 표시됨). 나중에 웹 글꼴을 추가하면 그 글꼴의 라이선스(OFL 등)를 함께 적어 주세요.

---

## 9. 제작자와 원본 코드 라이선스

- 자체 제작 코드(`app.py`, `index.html`, `serve.py`), 문서, 큐레이션 낱말 1,284개, AI 생성 이미지: © 2026 **종빈 (Jongbin)**.
- 원본 코드의 라이선스는 **MIT 라이선스**(저장소의 `LICENSE` 파일)입니다. MIT는 이 앱의 코드에만 적용되고, 내장 데이터(CC BY-SA 4.0 / KOGL 제1유형)와 외부 자료에는 각자의 라이선스가 그대로 유지됩니다.
- 이 문서(ATTRIBUTION_AND_LICENSE.md)와 제3자 고지는 저장소에 함께 두며, 낱말 목록을 따로 내려받을 수 있게 배포하게 되면 그 목록만은 CC BY-SA 4.0으로 제공해야 합니다.
