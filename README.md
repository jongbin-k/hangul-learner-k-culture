# 한글 배우기 · 자모·조합·따라읽기·사전
### Learn Hangul — Jamo, Syllable Builder, Read-Along & Dictionary

A free **30-language Hangul and Korean culture learning web app** for foreigners, multilingual families, low-literacy learners and children — built so that anyone can learn Hangul the way a 3–4 year old first learns it: easily, comfortably and with sound.

> Inspired by **Baekbeom Kim Koo (백범 김구)** — “The power of high culture” (《백범일지》) — and by **Ahn Jung-geun (안중근)** — peace (《동양평화론》).

**Author / 제작자: 종빈 (Jongbin)**

**Repository / 저장소:** https://github.com/jongbin-k/hangul-learner-k-culture

[English](#english) · [한국어](#한국어) · [Attribution & License](ATTRIBUTION_AND_LICENSE.md) · [License (MIT)](LICENSE)

---

## English

### What is this?

`한글 배우기 · 자모·조합·따라읽기·사전` is a single-page web app (`index.html`) backed by a small Flask JSON API (`app.py`). It teaches Hangul from the very first consonant to 10,000 vocabulary words, and connects the learner to an encyclopedia of Korean culture (K-Food, K-Pop, K-Beauty, K-Places, visitor experiences and “Korea on the World Stage”).

The interface switches between **30 languages** (English is the built-in English baseline for every tab, button, placeholder and banner; other languages are translated at runtime). Korean children, foreign learners and Korean-heritage families can all use the same app.

### Features (verified from the source)

| # | Tab | What it does |
|---|-----|--------------|
| 1 | **가갸표 · Chart** | 140 rainbow 3-D combinations (14 consonants × 10 vowels) with tap-to-hear audio, jamo names and romanization. |
| 2 | **자음·모음 · Jamo** | 14 consonants and 10 vowels with pronunciation tips, example words and audio (live pronunciation via `GET /api/tts`; see “Note on audio files” below). |
| 3 | **글자 만들기 · Syllable Builder** | Combine initial / medial / final consonants. **Basic / Advanced mode** (Basic: 14 vowels + single final consonants; Advanced: compound vowels ㅘ~ㅢ + 11 double final consonants). Vowels are ordered **아야어여오요우유으이**. Live pronunciation for all **11,172** Hangul syllables via `GET /api/tts`, a **0.7× slow-playback** toggle, and a **KS X 1001 2,350 common-syllable badge**. |
| 4 | **숫자 읽기 · Numbers** | Native Korean (순우리말), Sino-Korean (한자어) and digit-by-digit reading; type any number; listen in Korean, your language, or both; labels in 30 languages via `GET /api/num_labels`. |
| 5 | **그림 낱말 · Picture Words** | **10,000 Korean words** (0 duplicates) across **11 categories**, with server-side pagination (**50 per page**) and Korean/English search via `GET /api/words`. Live pronunciation via `GET /api/tts`; 105-word offline fallback on static hosting. |
| 6 | **표준사전 · Standard Korean Dictionary** | Live search of the **표준국어대사전 (Standard Korean Dictionary) Open API**; polite endings fall back to the base form (e.g. 안녕하세요 → 안녕하다); a foreign word is translated to Korean first; definitions are translated into the selected language. |
| 7 | **세계↔한글 · World ↔ Hangul** | Two-way translation and Hangul pronunciation for 30 languages with auto-detect: foreign text → Hangul spelling, meaning and pronunciation; Korean text → the selected language and its pronunciation (`GET /api/en2ko`). |
| 8 | **K-문화 · K-Culture** | A full Korean-culture encyclopedia — see the table below. |
| 9 | **따라 쓰기 · Handwriting Tracing** | Finger/stylus tracing of 16 letters (가~하, 한, 글) with a guide stroke, pronunciation, clear and next controls. |

**30 languages:** English, 한국어, 日本語, 中文 简体, 中文 繁體, Tiếng Việt, ไทย, Bahasa Indonesia, Español, Français, Deutsch, Italiano, Português, Русский, العربية, हिन्दी, Türkçe, Polski, Nederlands, Svenska, Українська, Bahasa Melayu, Filipino, မြန်မာ, ខ្មែរ, Oʻzbekcha, Монгол, नेपाली, বাংলা, فارسی. Static UI text carries an English baseline (`data-en`, `data-en-html`, `data-en-ph`, `data-en-title`); non-English/Korean languages are machine-translated through `POST /api/translate_batch`.

#### K-Culture content (all counts verified in `index.html`)

| Section | Count | Notes |
|---------|------:|-------|
| **K-Food** | **118** | Photo-style guide built from 4 AI-generated collage sprite sheets (`kfood_pack_1–4.jpg`): Korean full-course meals, Myeongdong street food, regional specialties, Korean/English descriptions and romanization. |
| **K-Pop** | **33** + **20 videos** | Curated song cards with **Apple Music 30-second previews** and “Listen on Apple Music” links; **20 static YouTube MV links**, **8 group filter chips** and a **live instant search bar** (filters picks and videos as you type). **128 verified artists** for one-tap discography search (Top 12 visible + collapsible drawer; 국악·퓨전 lists only 송소희 · 이날치); full discography up to 200 tracks through `GET /api/kpop_search` (iTunes Search API). |
| **K-Beauty** | **36** + **16 brands / 64 products** | Skincare, cleansing, makeup, hair/body terms; 16 Olive Young brand pages with 64 signature products and official Olive Young search links. |
| **K-Places** | **63** + **7 panoramas** | Royal palaces at night (9), **FREE light shows & hot spots** (9 — Starfield Library COEX, DDP Seoul Light, Cheonggyecheon lantern festival, Gwangjang Market, Ikseon-dong, National Museum of Korea and more), **folk, theme & classics** (9 — Korean Folk Village, Everland, Lotte World, Cheomseongdae, Haeinsa, Mungyeong Saejae, Dae Jang Geum Park, Cheonjiyeon Waterfall, Dongpirang Mural Village), Andong · UNESCO heritage (9), Seoul (9), Busan · Gyeongju (6), nationwide coast & nature (12). Also 8 viral 4K/8K videos and official tourism channels. A **7-card 4-season & Seoul night panorama showcase** (`kplace_sky_panoramas.jpg`) adds Lotte World Tower Seoul Sky (123F) night view, Namsan Seoul Tower night view, Korean winter snowfields, Hangang river-cruise drone night view, Yeouido Spring Flower Festival cherry blossoms (2026: Apr 3–7), Hangang Drone Light Show (2026: Apr 10–Jun 5 · Sep 12–Oct 31) and the Hangang lawn picnic (ramyeon & chicken delivery). |
| **Korea Experiences** | **6** | Same-day medical care, express glasses, skin/aesthetic care, hair salon service, makeup & personal color, and **Hangang ramyeon & park delivery-zone picnic** — each with tips and useful Korean phrases. |
| **Korea on the World Stage** | **15 fields · 50 videos** | `✨ 세계 속 한국 (15)` / `Korea on the World Stage (15)` (renamed from “World-Class Korea”): where Korea shines on the world stage, grouped into 3 parts (great history / sports champions / global K-culture: martial arts · dance · esports), with English captions on every video link. |

Every photo in the app — the 7 panoramas, K-Places 63, K-Food 118, K-Beauty 36 and community posts — opens in a **tap-to-zoom lightbox** (`#photoZoomOverlay`: 1×–4× zoom, pinch / double-tap zoom and drag to pan).

An opening quote strip (`#ejaeOpening`) sits above the golden banner: **“거절(실패)은 이정표다. 빛나기에 늦은 때는 없다.” / “Rejection is redirection. Never give up — it's never too late to shine like you were born to be.” — 이재 (EJAE · ‘Golden’ 가수)**. Below it, the golden banner quotes Baekbeom Kim Koo's “The power of high culture” and Ahn Jung-geun's peace — all in Korean and English (translated for other languages at runtime).

Every screen ends with a bilingual legal/attribution footer (`#appLegalFooter`): an unofficial free educational (non-commercial) notice, **제작: 종빈 (Built by Jongbin)**, vocabulary sources (NIKL KOGL Type 1 · Tano CC BY-SA 4.0 · NIKL Learner DB CC BY-SA 2.0 KR — adapted word data shared under CC BY-SA), and a no-affiliation notice for brands, artists and titles.

### Quick start (local)

Requirements: Python 3 with `flask` and `requests`. This repository already has the app files at its root (`app.py`, `index.html`, `serve.py`, `*.jpg`) together with the documentation; the paths below assume that repository root. (The pre-rendered `audio/` clips are not included — see “Note on audio files” below.)

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install flask requests

# Keep runtime data (config.json, culture_posts.db, num_labels_*.json) out of the source tree
export DATA_DIR=./data
mkdir -p "$DATA_DIR"
```

`app.py` defines only the JSON API (it has no static route and no `app.run()`); the Pickle mini-app runtime serves `index.html` and the static assets and routes `api/*` to Flask. For local use, save this small wrapper next to `app.py` as `serve.py` — it does not modify `app.py`, and it serves **only** `index.html`, `audio/` and the image files (never `app.py`, `config.json` or `data/`):

```python
# serve.py — local development wrapper (safe static serving; app.py is untouched)
from flask import abort, send_from_directory
from app import app

@app.get("/")
def home():
    return send_from_directory(".", "index.html")

@app.get("/<path:path>")
def asset(path):
    if path == "index.html":
        return send_from_directory(".", path)
    if path.startswith("audio/") and ".." not in path:
        return send_from_directory(".", path)
    if "/" not in path and path.lower().endswith((".jpg", ".jpeg", ".png")):
        return send_from_directory(".", path)
    abort(404)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
```

```bash
python serve.py
# open http://127.0.0.1:5000
```

### Note on audio files (`audio/`)

The 71 pre-rendered `audio/*.mp3` clips are **intentionally not included** in this public repository (the redistribution terms of the Apple speech-synthesis output were a concern). Pronunciation is provided live at runtime by `GET /api/tts` (requires the Flask backend and network access). `audio/` is listed in `.gitignore` so such clips are never committed by accident.

If `audio/` is absent (the default checkout), any clip that fails to load automatically falls back to `GET /api/tts` for the same Korean text, and then to the browser's `speechSynthesis` if the backend is unreachable. If you place your own `audio/` clips locally, they are tried first.

#### Dictionary API key (표준국어대사전 Open API)

The dictionary search needs a free **Open API key** from the National Institute of Korean Language (표준국어대사전, `https://stdict.korean.go.kr/openapi/openApiInfo.do`; also listed on 공공데이터포털 as `https://www.data.go.kr/data/3057780/openapi.do`). Enter it in the app's 표준사전 key field (saved through `POST /api/dict_key`), or place it in `$DATA_DIR/config.json` as `{"dict_key": "<your-key>"}`. **No API key is included in this repository** — never commit `config.json`.

#### External services used at runtime

| Service | Used for | Note |
|---------|----------|------|
| 표준국어대사전 Open API (국립국어원) | Dictionary search (`/api/dict`) | Requires the user's own free key. |
| Google Translate web endpoints (`translate.googleapis.com/translate_a/single`, fallback `clients5.google.com/translate_a/t`) | UI translation, dictionary definitions, number labels, two-way translation | Unofficial, keyless endpoints used by `app.py` (`_translate_any`), with automatic fallback when rate-limited (HTTP 429). For a large public deployment, plan for an official translation API. |
| Google Translate TTS (`translate.google.com/translate_tts`) | Live pronunciation of any syllable or sentence (`/api/tts`) | Same caveat as above. No pre-rendered `audio/*.mp3` clips are shipped in this repository, so pronunciation comes from this live endpoint. |
| iTunes Search API (`itunes.apple.com`) | K-Pop artist discography search (`/api/kpop_search`) | Returns track metadata and `previewUrl`; links open Apple Music. |
| Apple Music previews (`preview/apple/us/{trackId}.m4a`) | 30-second K-Pop previews | On the hosted mini-app this path is served by the platform. When self-hosting, add a small route that looks up the track's `previewUrl` via the iTunes API and streams it (or rely on the per-track “Listen on Apple Music” link). |

### Pickle view-only link vs. full Flask hosting

On the Pickle **view-only link** (`pickle.com/m/...`) the backend does not run, so only the static UI, the image assets and the 105-word offline word list are available. The following dynamic features need the Flask backend:

- `POST /api/translate_batch` — 30-language UI and K-Culture translation
- `GET /api/words` — 10,000-word catalog, 50-per-page pagination and search
- `GET /api/dict` — Standard Korean Dictionary search
- `GET /api/tts` — live pronunciation of all 11,172 syllables and text
- `GET /api/en2ko` — two-way World ↔ Hangul translation / phonetic conversion
- `GET /api/num_labels` — 30-language number labels
- `GET /api/kpop_search` — up to 200 released tracks per artist
- `GET/POST/DELETE /api/culture_posts` — community K-Food / K-Beauty posts (SQLite)

Hosting the full Flask app (for example on a small server or PaaS) gives every feature. Remember to set `DATA_DIR` to a writable folder and keep it out of the repository.

### Repository layout

```
.
├── app.py                   # Flask JSON API (11 API paths)
├── index.html               # Single-file front end (HTML + CSS + JS, 9 tabs, 30 languages)
├── serve.py                 # Local dev wrapper (safe static serving; app.py untouched)
├── kfood_pack_1–4.jpg       # K-Food 118 (AI-generated collage sprite sheets, 6×6 ×3 + 3×3 ×1)
├── kbeauty_all.jpg          # K-Beauty 36 (6×6 sprite)
├── kplace_seoul_night_all.jpg # K-Places: Seoul · night palaces · Busan/Gyeongju · FREE light shows · coast (merged 6×6 sprite, 1800×1800)
├── kplace_heritage_nature.jpg # K-Places: Andong UNESCO heritage + coast & nature (6×3 sprite)
├── kplace_folk_theme.jpg    # K-Places: folk, theme & classics (3×3 sprite)
├── kplace_sky_panoramas.jpg # K-Places: 7 wide 16:9 panoramas stacked vertically (960×3780)
├── README.md                # this file
├── ATTRIBUTION_AND_LICENSE.md
├── DATA_GO_KR_DRAFT.md
├── LICENSE                  # MIT (original code; third-party data: see ATTRIBUTION_AND_LICENSE.md)
└── .gitignore               # excludes config.json, data/, audio/, .mini-apps/, etc.
```

There are **9 JPG sprites** in total: `kfood_pack_1–4.jpg`, `kbeauty_all.jpg`, `kplace_seoul_night_all.jpg` (merged from the former `kplace_all.jpg` + `kplace_night_hot.jpg`, 0 photos lost), `kplace_heritage_nature.jpg`, `kplace_folk_theme.jpg` and `kplace_sky_panoramas.jpg`.

`audio/` (71 pre-rendered MP3 clips) is intentionally not included — see “Note on audio files (`audio/`)” above. Runtime files (not shipped, created automatically): `$DATA_DIR/config.json`, `$DATA_DIR/culture_posts.db`, `$DATA_DIR/num_labels_<lang>.json`.

### Attribution and license

- The vocabulary catalog, dictionary data and other third-party content are credited in **[ATTRIBUTION_AND_LICENSE.md](ATTRIBUTION_AND_LICENSE.md)**. In short: the 10,000-word catalog combines original entries with public datasets from the National Institute of Korean Language (KOGL Type 1) and CC BY-SA 4.0 / CC BY-SA 2.0 KR data — **the adapted word list must stay under CC BY-SA 4.0 with its attribution and share-alike notice** when redistributed.
- Original code, text and documentation: © 2026 **종빈 (Jongbin)**, released under the **MIT License** (see [LICENSE](LICENSE)). The MIT License covers the original code only; the third-party data keeps its own licenses — in particular, the adapted 10,000-word list stays under CC BY-SA 4.0 with its attribution and share-alike notice.
- Food, place and beauty images are **AI-generated collage illustrations**, not photographs; YouTube videos are external links only; Apple Music previews are 30-second promotional previews. See ATTRIBUTION_AND_LICENSE.md for details.

### Author

**종빈 (Jongbin)** — creator and maintainer.

---

## 한국어

### 소개

`한글 배우기 · 자모·조합·따라읽기·사전`은 단일 페이지 웹 앱(`index.html`)과 작은 Flask JSON API(`app.py`)로 이루어진 무료 학습 앱입니다. 첫 자음부터 10,000개 낱말까지 한글을 익히고, 이어서 K-푸드·K-팝·K-뷰티·K-명소·한국 체험·세계 속 한국까지 담은 한국 문화 백과로 이어집니다.

외국인, 다문화 가정, 문맹인, 어린이가 **3~4세 아이가 처음 한글을 배우듯** 쉽고 편하게, 소리와 함께 배울 수 있도록 만들었습니다. 화면은 **30개국 언어**로 전환할 수 있으며(모든 탭·버튼·안내문·배너에 영어 기준 문안이 들어 있고, 한국어·영어 외 언어는 실행 중 자동 번역), 백범 김구 선생의 “높은 문화의 힘”(《백범일지》)과 안중근 의사의 평화 정신(《동양평화론》)을 황금색 배너에 담았습니다.

모든 화면 맨 아래에는 한·영 병기 법적 고지·출처 푸터(`#appLegalFooter`)가 있습니다: 비공식·무료 교육용 앱(비상업 목적) 안내, **제작: 종빈**, 어휘 출처(국립국어원 한국어 학습용 어휘 목록 공공누리 제1유형 · Tano CC BY-SA 4.0 · 국립국어원 한국어기초사전 CC BY-SA 2.0 KR, 가공 어휘는 CC BY-SA), 브랜드·가수·작품명 공식 제휴 아님 안내.

**제작자: 종빈 (Jongbin)**

### 주요 기능 (소스에서 확인한 실제 수치)

| # | 탭 | 기능 |
|---|----|------|
| 1 | **가갸표** | 무지개 입체 가갸표 140자(자음 14 × 모음 10). 누르면 소리와 함께 자모 이름·로마자가 표시됩니다. |
| 2 | **자음·모음** | 자음 14개, 모음 10개의 발음 팁·예시 낱말·소리(실행 중 `GET /api/tts` 실시간 발음). |
| 3 | **글자 만들기** | 초성·중성·종성 조합. **기초/고급 모드**(기초: 14모음+단받침, 고급: 복합모음 ㅘ~ㅢ+겹받침 11개), 모음은 **아야어여오요우유으이** 순서. **11,172자** 전부를 `GET /api/tts`로 실시간 발음, **0.7× 느리게 듣기** 토글, **KS X 1001 표준 2,350자 상용 글자 배지**. |
| 4 | **숫자 읽기** | 순우리말·한자어·한 자리씩 읽기, 숫자 직접 입력, `한국어 / 선택 언어 / 둘 다` 듣기, 30개국 언어 라벨(`GET /api/num_labels`). |
| 5 | **그림 낱말** | **10,000개**(중복 0) **11개 분류**, 서버 페이지네이션(**50개씩**)과 한·영 검색(`GET /api/words`). 실행 중 실시간 발음(`GET /api/tts`), 정적 호스팅에서는 105개 오프라인 목록. |
| 6 | **표준사전** | **표준국어대사전 오픈 API** 실시간 검색. `안녕하세요`처럼 어미가 붙은 말은 기본형(`안녕하다`)으로 되돌려 찾고, 외국어를 넣으면 먼저 한국어로 번역해 검색하며, 뜻풀이를 선택 언어로 번역해 보여 줍니다. |
| 7 | **세계↔한글** | 30개국 언어와 자동 감지 양방향 변환·한글 표기: 외국어 → 한글 표기·뜻·발음, 한국어 → 그 나라 말과 발음(`GET /api/en2ko`). |
| 8 | **K-문화** | 아래 표의 한국 문화 백과. |
| 9 | **따라 쓰기** | 가~하, 한, 글 16글자를 손가락으로 따라 쓰는 캔버스. 가이드 획, 발음 듣기, 지우기, 다음 글자. |

**30개국 언어:** English, 한국어, 日本語, 中文 简体, 中文 繁體, Tiếng Việt, ไทย, Bahasa Indonesia, Español, Français, Deutsch, Italiano, Português, Русский, العربية, हिन्दी, Türkçe, Polski, Nederlands, Svenska, Українська, Bahasa Melayu, Filipino, မြန်မာ, ខ្មែរ, Oʻzbekcha, Монгол, नेपाली, বাংলা, فارسی. 고정 UI 문안은 영어 기준(`data-en`, `data-en-html`, `data-en-ph`, `data-en-title`)을 두고, 한국어·영어 외 언어는 `POST /api/translate_batch`로 번역합니다.

#### K-문화 콘텐츠 (모두 `index.html`에서 확인한 수치)

| 구분 | 수 | 내용 |
|------|---:|------|
| **K-푸드** | **118** | AI 삽화 콜라주 4장(`kfood_pack_1~4.jpg`)으로 만든 도감. 한정식, 명동 길거리 음식, 지역 별미 등 한국어·영어 설명과 로마자 표기. |
| **K-팝** | **33** + **영상 20** | **Apple Music 30초 미리듣기**와 “Apple Music에서 듣기” 링크가 달린 대표곡 카드, **정적 YouTube 공식 영상 20편**, **그룹 필터 칩 8개**, **실시간 즉시 검색창**(입력하는 대로 추천곡·영상이 함께 걸러짐). **검증된 아티스트 128명** 원터치 디스코그래피 검색(상위 12개 항상 표시 + 전체 펼치기 서랍, 국악·퓨전은 송소희·이날치만); 가수 검색은 `GET /api/kpop_search`(iTunes Search API)로 발매곡을 최대 200곡까지 불러옵니다. |
| **K-뷰티** | **36** + **브랜드 16곳·64종** | 스킨케어·클렌징·메이크업·헤어/바디 용어 36종, 올리브영 브랜드관 16곳과 대표 제품 64종, 공식 올리브영 검색 링크. |
| **K-명소** | **63** + **파노라마 7** | 고궁 야간 개장(9), **무료 불빛쇼·핫플**(9 — 코엑스 별마당 도서관, DDP 서울라이트, 청계천 서울빛초롱, 광장시장, 익선동, 국립중앙박물관 등), **민속·테마·명소**(9 — 용인 한국민속촌, 에버랜드, 롯데월드, 첨성대, 해인사, 문경새재, 대장금파크, 천지연폭포, 동피랑 벽화마을), 안동·유네스코 유산(9), 서울(9), 부산·경주(6), 전국 바다·자연(12) — 고궁 야간 투어, 무료 불빛쇼, 안동 유네스코 유산, 해동용궁사와 바다 명소 포함. 인기 4K·8K 영상 8편과 공식 관광 채널 안내도 포함. 여기에 **한국 사계절·서울 대표 파노라마 7장**(`kplace_sky_panoramas.jpg`)을 더했습니다: 롯데월드타워 서울스카이(123층) 야간, 남산서울타워 야간, 한국의 겨울 설원, 한강 유람선 드론 야경, 여의도 봄꽃축제 벚꽃(2026 4/3~4/7), 한강 드론 라이트 쇼(2026 4/10~6/5 · 9/12~10/31), 한강 잔디밭 라면·치킨 배달 피크닉. |
| **한국 체험** | **6** | 당일 병원·의료, 초고속 안경, 피부·성형, 미용실 서비스, 화장·퍼스널 컬러, **한강 라면·잔디밭 배달 피크닉** — 팁과 바로 쓰는 한국어 표현. |
| **세계 속 한국** | **15대 분야 · 영상 50편** | `✨ 세계 속 한국 (15)` / `Korea on the World Stage (15)`(‘세계 1위 한국’에서 이름을 바꿈): 세계 무대에서 빛나는 한국의 15개 분야, 역사·스포츠·K-무예/댄스/e스포츠 3부작으로 묶은 영상 50편(모든 링크에 영어 한 줄 설명). |

앱의 모든 사진(파노라마 7장, K-명소 63, K-푸드 118, K-뷰티 36, 커뮤니티 글 사진)은 눌러서 크게 보는 **사진 확대 라이트박스**(`#photoZoomOverlay`: 1×~4× 확대, 핀치·두 번 탭 확대, 끌어서 이동)로 열립니다.

맨 위에는 **이재 (EJAE · ‘Golden’ 가수)**의 오프닝 문구 띠(`#ejaeOpening`)가 있습니다: **“거절(실패)은 이정표다. 빛나기에 늦은 때는 없다.” / “Rejection is redirection. Never give up — it's never too late to shine like you were born to be.” — 이재 (EJAE · ‘Golden’ 가수)**. 그 아래 황금색 배너에 백범 김구 선생의 “높은 문화의 힘”과 안중근 의사의 평화 정신을 한·영 병기로 담았습니다(다른 언어는 실행 중 번역).

### 로컬 실행 방법

준비물: Python 3, `flask`, `requests`. 이 저장소 루트에 앱 파일(`app.py`, `index.html`, `serve.py`, `*.jpg`)과 문서가 이미 함께 들어 있습니다. 아래 경로는 그 저장소 루트 기준입니다. (미리 녹음한 `audio/` 묶음은 들어 있지 않습니다 — 아래 “음성 파일(`audio/`) 안내” 참고.)

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install flask requests

# 실행 중 생기는 파일(config.json, culture_posts.db, num_labels_*.json)을 소스 폴더 밖으로
export DATA_DIR=./data
mkdir -p "$DATA_DIR"
```

`app.py`는 JSON API만 정의하고 정적 파일 라우트나 `app.run()`은 들어 있지 않습니다. 피클 미니앱 실행 환경은 `index.html`과 정적 파일을 직접 제공하고 `api/*`만 Flask로 넘깁니다. 로컬에서는 `app.py` 옆에 아래 `serve.py`를 만들어 쓰면 `app.py`를 고치지 않고도 한 주소에서 프런트와 API를 함께 띄울 수 있습니다. 이 래퍼는 `index.html`, `audio/`, 이미지 파일만 제공하고 `app.py`·`config.json`·`data/`는 노출하지 않습니다.

```python
# serve.py — 로컬 실행용 래퍼 (app.py는 그대로 둡니다)
from flask import abort, send_from_directory
from app import app

@app.get("/")
def home():
    return send_from_directory(".", "index.html")

@app.get("/<path:path>")
def asset(path):
    if path == "index.html":
        return send_from_directory(".", path)
    if path.startswith("audio/") and ".." not in path:
        return send_from_directory(".", path)
    if "/" not in path and path.lower().endswith((".jpg", ".jpeg", ".png")):
        return send_from_directory(".", path)
    abort(404)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
```

```bash
python serve.py
# 브라우저에서 http://127.0.0.1:5000 열기
```

### 음성 파일(`audio/`) 안내

미리 녹음한 `audio/*.mp3` 71개는 **공개 저장소에 넣지 않았습니다**(Apple 음성 합성 결과물의 재배포 약관을 확인하지 못해 제외). 발음은 실행 중 `GET /api/tts`로 실시간으로 제공됩니다(Flask 백엔드와 인터넷 연결 필요). `audio/`는 `.gitignore`에 넣어 실수로 커밋되지 않게 했습니다.

`audio/` 폴더가 없으면(기본 체크아웃) 불러오지 못한 소리는 같은 한국어 글자로 `GET /api/tts` 실시간 발음을 자동으로 대신 재생하고, 백엔드에 연결할 수 없으면 브라우저 `speechSynthesis`로 넘어갑니다. 직접 만든 `audio/` 클립을 폴더에 넣어 두면 그 소리를 먼저 재생합니다.

#### 표준국어대사전 오픈 API 인증키

표준사전 검색에는 국립국어원 표준국어대사전 오픈 API의 무료 인증키가 필요합니다(`https://stdict.korean.go.kr/openapi/openApiInfo.do`, 공공데이터포털 `https://www.data.go.kr/data/3057780/openapi.do`). 앱의 표준사전 인증키 입력란(`POST /api/dict_key`)에 넣거나 `$DATA_DIR/config.json`에 `{"dict_key": "<인증키>"}`로 저장하면 됩니다. **이 저장소에는 어떤 인증키도 들어 있지 않으며**, `config.json`은 절대 커밋하지 마세요.

#### 실행 중 쓰는 외부 서비스

| 서비스 | 쓰임 | 참고 |
|--------|------|------|
| 표준국어대사전 오픈 API(국립국어원) | 표준사전 검색(`/api/dict`) | 사용자의 무료 인증키 필요. |
| Google 번역 웹 엔드포인트(`translate.googleapis.com/translate_a/single`, 대체 `clients5.google.com/translate_a/t`) | UI 번역, 사전 뜻풀이 번역, 숫자 라벨, 양방향 번역 | `app.py`의 `_translate_any`가 쓰는 비공식·무키 엔드포인트이며, 429 제한 시 자동으로 대체 경로를 탑니다. 대규모 공개 서비스라면 정식 번역 API를 검토하세요. |
| Google 번역 TTS(`translate.google.com/translate_tts`) | 아무 글자·문장이나 실시간 발음(`/api/tts`) | 위와 같은 참고 사항. 이 저장소에는 묶음 `audio/*.mp3`가 들어 있지 않아 발음이 모두 이 실시간 경로로 제공됩니다. |
| iTunes Search API(`itunes.apple.com`) | K-팝 가수 발매곡 검색(`/api/kpop_search`) | 곡 정보와 `previewUrl`을 돌려주며, 링크는 Apple Music으로 연결됩니다. |
| Apple Music 미리듣기(`preview/apple/us/{trackId}.m4a`) | K-팝 30초 미리듣기 | 피클 호스팅 환경이 제공하는 경로입니다. 직접 호스팅할 때는 iTunes API에서 `previewUrl`을 받아 스트리밍하는 라우트를 하나 추가하거나, 곡마다 이미 있는 “Apple Music에서 듣기” 링크를 쓰면 됩니다. |

### 피클 보기 전용 링크와 전체 Flask 호스팅의 차이

피클 **보기 전용 링크**(`pickle.com/m/...`)에서는 백엔드가 돌지 않아 고정 UI, 묶음 소리, 105개 오프라인 낱말만 보입니다. 아래 동적 기능은 Flask 백엔드가 있어야 동작합니다.

- `POST /api/translate_batch` — 30개국 UI·K-문화 번역
- `GET /api/words` — 10,000개 낱말 목록, 50개씩 페이지네이션·검색
- `GET /api/dict` — 표준국어대사전 검색
- `GET /api/tts` — 11,172자와 문장의 실시간 발음
- `GET /api/en2ko` — 세계↔한글 양방향 번역·한글 표기 변환
- `GET /api/num_labels` — 30개국 숫자 라벨
- `GET /api/kpop_search` — 가수별 발매곡 최대 200곡 검색
- `GET/POST/DELETE /api/culture_posts` — K-푸드·K-뷰티 이용자 글(SQLite)

전체 Flask 앱을 호스팅하면(작은 서버나 PaaS 등) 모든 기능이 살아납니다. `DATA_DIR`은 쓰기 가능한 폴더로 지정하고 저장소에는 넣지 마세요.

### 저장소 구성

```
.
├── app.py                   # Flask JSON API (API 경로 11개)
├── index.html               # 단일 파일 프런트 (HTML+CSS+JS, 탭 9개, 30개국 언어)
├── serve.py                 # 로컬 실행용 래퍼 (안전한 정적 제공, app.py는 그대로)
├── kfood_pack_1–4.jpg       # K-푸드 118 (AI 삽화 콜라주 스프라이트 6×6 ×3 + 3×3 ×1)
├── kbeauty_all.jpg          # K-뷰티 36 (6×6 스프라이트)
├── kplace_seoul_night_all.jpg # K-명소: 서울·고궁 야간·부산/경주·무료 불빛쇼·전국 바다 (합친 6×6 스프라이트, 1800×1800)
├── kplace_heritage_nature.jpg # K-명소: 안동 유네스코 유산 + 바다·자연 (6×3 스프라이트)
├── kplace_folk_theme.jpg    # K-명소: 민속·테마·명소 (3×3 스프라이트)
├── kplace_sky_panoramas.jpg # K-명소: 16:9 와이드 파노라마 7장 세로 스프라이트 (960×3780)
├── README.md                # 이 문서
├── ATTRIBUTION_AND_LICENSE.md
├── DATA_GO_KR_DRAFT.md
├── LICENSE                  # MIT (원본 코드; 제3자 데이터는 ATTRIBUTION_AND_LICENSE.md 참고)
└── .gitignore               # config.json, data/, audio/, .mini-apps/ 등 제외
```

이미지 스프라이트는 모두 **9장**입니다: `kfood_pack_1–4.jpg`, `kbeauty_all.jpg`, `kplace_seoul_night_all.jpg`(이전 `kplace_all.jpg` + `kplace_night_hot.jpg`를 사진 손실 없이 합침), `kplace_heritage_nature.jpg`, `kplace_folk_theme.jpg`, `kplace_sky_panoramas.jpg`.

`audio/`(미리 녹음한 MP3 71개)는 공개 저장소에 넣지 않았습니다 — 위 “음성 파일(`audio/`) 안내” 참고. 실행 중 자동으로 생기는 파일(배포 대상 아님): `$DATA_DIR/config.json`, `$DATA_DIR/culture_posts.db`, `$DATA_DIR/num_labels_<언어>.json`.

### 출처와 라이선스

- 낱말 목록과 사전 데이터 등 외부 자료의 출처는 **[ATTRIBUTION_AND_LICENSE.md](ATTRIBUTION_AND_LICENSE.md)**에 정리했습니다. 요약하면 10,000개 낱말은 자체 큐레이션 1,284개와 국립국어원 공공데이터(공공누리 제1유형), CC BY-SA 4.0 / CC BY-SA 2.0 KR 자료를 합친 것이므로, **가공한 낱말 목록을 다시 배포할 때는 출처 표시와 동일조건변경허락(CC BY-SA 4.0) 고지를 함께 해야 합니다.**
- 자체 제작 코드·문서: © 2026 **종빈 (Jongbin)**, **MIT 라이선스**([LICENSE](LICENSE)). MIT는 원본 코드에만 적용되고, 제3자 데이터는 각자의 라이선스를 따릅니다. 가공한 10,000개 낱말 목록은 출처 표시·동일조건변경허락 고지와 함께 CC BY-SA 4.0으로 유지됩니다.
- 음식·명소·뷰티 이미지는 실제 사진이 아니라 **AI로 만든 콜라주 삽화**이고, 유튜브 영상은 외부 링크만 연결하며, Apple Music 미리듣기는 30초 홍보용 미리듣기입니다. 자세한 내용은 ATTRIBUTION_AND_LICENSE.md를 보세요.

### 제작자

**종빈 (Jongbin)** — 제작·관리.
