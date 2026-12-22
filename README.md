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
| **⭐ Be a K-Star!** | **6 categories** | `⭐ 나도 K-스타 (6)` / `⭐ Be a K-Star! (6)` creator-video plaza: 6 categories (K-pop Dance · Be a Model · Cool Gadgets · Korean Food · Talent Show · About Korea) with 6 verified official seed videos, posting (+10 tokens), **sharing (+3 tokens per video, once per guest per day via `POST /api/kstar/share`)**, likes (+2 tokens to the creator), reporting (auto-hidden after 3 reports) and a token ranking. Every leaderboard row and the “My contribution” card show the **contribution breakdown** (`📤 uploads (+10) · 🔗 shares (+3) · ❤️ likes (+2)`) with tier badges (`👑` 100+ · `🥇` 50+ · `🥈` 20+ · `🥉`). `kstar.db` is created automatically in `$DATA_DIR` on first request — no user data is shipped in the repository. On the independent web version every card has a **`🔗 Share +3` button** (native share sheet / clipboard / long-press copy sheet), an **in-page YouTube embed player** (`youtube-nocookie.com/embed/<11-char id>?autoplay=1`), a direct **`↗ 원본에서 보기` / View original** link to the creator's YouTube or TikTok video, a **`원본 채널 연결`** credit label, and the upload form shows an **official YouTube/TikTok oEmbed preview** (`GET /api/kstar/meta`) that auto-fills empty title/nickname fields. Shared links (`/?kstar=<video_id>`) open the K-Star plaza and highlight that video. |

Every photo in the app — the 7 panoramas, K-Places 63, K-Food 118, K-Beauty 36 and community posts — opens in a **tap-to-zoom lightbox** (`#photoZoomOverlay`: 1×–4× zoom, pinch / double-tap zoom and drag to pan).

An opening quote strip (`#ejaeOpening`) sits above the golden banner: **“거절(실패)은 이정표다. 빛나기에 늦은 때는 없다.” / “Rejection is redirection. Never give up — it's never too late to shine like you were born to be.” — 이재 (EJAE · ‘Golden’ 가수)**. Below it, the golden banner quotes Baekbeom Kim Koo's “The power of high culture” and Ahn Jung-geun's peace — all in Korean and English (translated for other languages at runtime).

Every screen ends with a bilingual legal/attribution footer (`#appLegalFooter`): an unofficial free educational (non-commercial) notice, **제작: 종빈 (Built by Jongbin)**, vocabulary sources (NIKL KOGL Type 1 · Tano CC BY-SA 4.0 · NIKL Learner DB CC BY-SA 2.0 KR — adapted word data shared under CC BY-SA), and a no-affiliation notice for brands, artists and titles.

### Quick start (local)

Requirements: Python 3 with `flask` and `requests`. This repository already has the app files at its root (`app.py`, `index.html`, `serve.py`, `*.jpg`) together with the documentation; the paths below assume that repository root. (The pre-rendered `audio/` clips are not included — see “Note on audio files” below.)

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Keep runtime data (config.json, culture_posts.db, kstar.db, num_labels_*.json) out of the source tree
export DATA_DIR=./data
mkdir -p "$DATA_DIR"
```

`app.py` is one Flask app: it defines the JSON API (including `/api/kstar/*`) **and** the safe static routes used for independent hosting — `GET /` (and `/index.html`) plus a `/<path:filename>` route that serves **only the 9 allow-listed `.jpg` sprite files**. Nothing else (`app.py`, `serve.py`, `*.db`, `config.json`, `.env`, dotfiles, arbitrary paths or traversal attempts) is ever exposed; everything else returns 404. Inside the Pickle mini-app the platform serves `index.html` and the assets itself and routes `api/*` to Flask.

```bash
# Local development server (starts Flask on http://127.0.0.1:5000)
python serve.py

# Production-style start (the same command Render.com runs)
gunicorn app:app --bind 0.0.0.0:$PORT --workers 1 --threads 4 --timeout 60
```

### Independent web features (Render.com / any Flask host)

The public web release adds capabilities the Pickle mini-app sandbox blocks:

- **⭐ 나도 K-스타 in-page YouTube player** — the `▶ 바로 보기` button on a YouTube card opens a modal that loads `https://www.youtube-nocookie.com/embed/<11-char id>?autoplay=1` (the 11-character id is parsed and validated in the browser; only https youtube.com / youtu.be / shorts links are accepted). Inside the player modal there is a **`↗ 유튜브 원본에서 보기`** button in case the creator disabled embedding.
- **Share +3 tokens & contribution breakdown** — every K-Star card has a `🔗 Share +3` button. Mobile browsers open the native share sheet (`navigator.share`); elsewhere the `/?kstar=<video_id>` link is copied (clipboard API → `execCommand` → long-press copy sheet). `POST /api/kstar/share` awards +3 tokens the first time a guest shares a video on that UTC day (`already_shared_today: true`, `awarded: 0` on repeats), and every leaderboard row + the “My contribution” card show `📤 uploads (+10) · 🔗 shares (+3) · ❤️ likes (+2)` with tier badges.
- **Original-creator links (no re-hosting)** — every card shows `원본 채널 연결` and a direct `↗ 원본에서 보기` button (`<a href target="_blank" rel="noopener">`) to the original YouTube or TikTok video, so views and credit stay with the creator. Videos are never copied or re-uploaded.
- **Official YouTube/TikTok oEmbed auto-preview** — pasting a valid link into the upload form calls `GET /api/kstar/meta?url=…`. The server first validates the URL host with the same allow-list as submission, then calls only `https://www.youtube.com/oembed` (with `format=json`) or `https://www.tiktok.com/oembed` with a 4-second timeout and no redirects. It prefills empty **Title** / **Nickname** fields and shows `원본 연결: {author_name} · {provider}`. If oEmbed is unavailable it returns `{ "ok": false }` and the form still works.
- **Direct YouTube search links for K-Pop** — every curated pick and every iTunes search result has a clickable `▶ YouTube에서 찾기 ↗` link, and typing in the search box shows a `▶ YouTube에서 '…' 검색 ↗` link (the Pickle mini-app caps static links at 100; the independent web has no such limit).
- **Per-visitor guest identity** — on the public web there is no Pickle proxy `X-User` header, so the browser stores an anonymous guest id in `localStorage` and sends it as `X-Kstar-Guest` (the server prefixes it `guest-`). `X-User` stays authoritative whenever it is present (inside Pickle).

### Deploy on Render.com (free tier · 1-click Blueprint)

This repository ships `render.yaml` and `requirements.txt`, so it deploys on Render.com's **free tier (0 KRW, no credit card required)**:

1. Sign in at https://dashboard.render.com (GitHub login works).
2. Click **New +** → **Blueprint**, pick the repository `jongbin-k/hangul-learner-k-culture` and apply. Or use **New +** → **Web Service** with:
   - Runtime: **Python** · Plan: **Free**
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app --bind 0.0.0.0:$PORT --workers 1 --threads 4 --timeout 60`
   - Environment variables: `PYTHON_VERSION=3.11.9`, `DATA_DIR=/tmp/hangul_data`
3. Render builds the service and gives you a public URL such as `https://hangul-learner-k-culture.onrender.com`.

**Honest notes about the free tier**

- **Cold start:** a free Web Service sleeps after ~15 minutes without traffic; the first visit afterwards can take ~30–60 seconds to wake up. Reload once if the first request times out.
- **Ephemeral disk:** `/tmp` (where `DATA_DIR` points) is temporary. `kstar.db` (the 6 official seed videos plus any visitor posts) and community posts reset whenever the service restarts or redeploys; the 6 seed videos are re-created automatically on boot. For permanent posts, attach a Render Disk or use an external database.
- **No API key included:** the Standard Korean Dictionary needs the user's own free key, entered in the app's 표준사전 field (stored in `$DATA_DIR/config.json`, which is ephemeral on Render). Translation/TTS use keyless Google endpoints and may be rate-limited.
- **Apple Music 30-second previews** (`preview/apple/us/{trackId}.m4a`) are served by Pickle's hosting only; on Render those `<audio>` previews will not play — use the “Listen on Apple Music” and `▶ YouTube에서 찾기` links instead.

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
- `GET /api/kstar/feed`, `POST /api/kstar/submit`, `/api/kstar/like`, `/api/kstar/share`, `/api/kstar/report`, `GET /api/kstar/meta` — ⭐ 나도 K-스타 creator-video plaza (SQLite `kstar.db`, created on boot with 6 official seed videos) and the official YouTube/TikTok oEmbed preview. `kstar_shares` (video_id, guest_id, share_day, created_at) awards +3 tokens once per guest, per video, per UTC day; `/api/kstar/feed` rows and `me` include `uploads_count`, `shares_count`, `likes_received`, `tokens` and `tier`.

Hosting the full Flask app (for example on Render.com — see the 1-click Blueprint above, or a small server/PaaS) gives every feature, plus the independent-web extras (in-page YouTube embed player, direct original-channel links, K-Pop YouTube search links and per-visitor guest identity). Remember to set `DATA_DIR` to a writable folder and keep it out of the repository.

### Repository layout

```
.
├── app.py                   # Flask app: JSON API (16 API paths incl. /api/kstar/*) + safe static routes for index.html & the 9 JPGs
├── index.html               # Single-file front end (HTML + CSS + JS, 9 tabs, 30 languages)
├── serve.py                 # Local dev launcher (python serve.py → http://127.0.0.1:5000)
├── requirements.txt         # flask>=3.0 · requests>=2.31 · gunicorn>=22.0
├── render.yaml              # Render.com free-tier 1-click Blueprint (build + gunicorn start + DATA_DIR=/tmp/hangul_data)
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

`audio/` (71 pre-rendered MP3 clips) is intentionally not included — see “Note on audio files (`audio/`)” above. Runtime files (not shipped, created automatically): `$DATA_DIR/config.json`, `$DATA_DIR/culture_posts.db`, `$DATA_DIR/kstar.db` (tables + 6 official seed videos created on first request), `$DATA_DIR/num_labels_<lang>.json`. None of these are ever committed — `.gitignore` excludes `*.db`, `config.json`, `audio/`, `.mini-apps/` and `.env`.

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
| **⭐ 나도 K-스타** | **6개 카테고리** | `⭐ 나도 K-스타 (6)` 창작 영상 광장: K-팝 춤·나도 모델·신기한 제품·한국 요리·장기자랑·한국 소개 6개 카테고리와 공식 검증 시드 영상 6편, 영상 등록(+10 토큰), **공유(+3 토큰, 방문자별·영상별 하루 1회, `POST /api/kstar/share`)**, 좋아요(+2 토큰), 신고(3회 시 자동 숨김), 토큰 랭킹. 랭킹 행과 ‘내 기여도’ 카드에 **기여도 내역**(`📤 업로드 (+10) · 🔗 공유 (+3) · ❤️ 좋아요 (+2)`)과 티어 배지(`👑` 100+ · `🥇` 50+ · `🥈` 20+ · `🥉`)를 표시합니다. `kstar.db`는 첫 요청 때 `$DATA_DIR`에 자동 생성되며 저장소에는 이용자 데이터가 전혀 없습니다. 독립 웹 버전에서는 카드마다 **`🔗 공유 +3` 버튼**(네이티브 공유 시트 / 클립보드 / 길게 눌러 복사 시트), **유튜브 인페이지 임베드 플레이어**(`youtube-nocookie.com/embed/<11자 id>?autoplay=1`), 원본 영상으로 바로 가는 **`↗ 원본에서 보기` 링크**, **`원본 채널 연결`** 표시가 붙고, 등록 폼에는 **공식 YouTube·TikTok oEmbed 미리보기**(`GET /api/kstar/meta`)가 제목·닉네임 빈칸을 자동으로 채워 줍니다. 공유 링크(`/?kstar=<영상 id>`)로 열면 K-스타 광장이 열리고 해당 영상이 강조 표시됩니다. |

앱의 모든 사진(파노라마 7장, K-명소 63, K-푸드 118, K-뷰티 36, 커뮤니티 글 사진)은 눌러서 크게 보는 **사진 확대 라이트박스**(`#photoZoomOverlay`: 1×~4× 확대, 핀치·두 번 탭 확대, 끌어서 이동)로 열립니다.

맨 위에는 **이재 (EJAE · ‘Golden’ 가수)**의 오프닝 문구 띠(`#ejaeOpening`)가 있습니다: **“거절(실패)은 이정표다. 빛나기에 늦은 때는 없다.” / “Rejection is redirection. Never give up — it's never too late to shine like you were born to be.” — 이재 (EJAE · ‘Golden’ 가수)**. 그 아래 황금색 배너에 백범 김구 선생의 “높은 문화의 힘”과 안중근 의사의 평화 정신을 한·영 병기로 담았습니다(다른 언어는 실행 중 번역).

### 로컬 실행 방법

준비물: Python 3, `flask`, `requests`. 이 저장소 루트에 앱 파일(`app.py`, `index.html`, `serve.py`, `*.jpg`)과 문서가 이미 함께 들어 있습니다. 아래 경로는 그 저장소 루트 기준입니다. (미리 녹음한 `audio/` 묶음은 들어 있지 않습니다 — 아래 “음성 파일(`audio/`) 안내” 참고.)

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 실행 중 생기는 파일(config.json, culture_posts.db, kstar.db, num_labels_*.json)을 소스 폴더 밖으로
export DATA_DIR=./data
mkdir -p "$DATA_DIR"
```

`app.py`는 하나의 Flask 앱으로, JSON API(`/api/kstar/*` 포함)와 **독립 호스팅용 안전한 정적 라우트**를 함께 정의합니다. `GET /`(및 `/index.html`)는 `index.html`을, `/<path:filename>`은 **허용 목록에 있는 `.jpg` 스프라이트 9장만** 제공하며 그 밖의 경로(`app.py`, `serve.py`, `*.db`, `config.json`, `.env`, 숨김 파일, 경로 우회 시도)는 모두 404를 돌려줍니다. 피클 미니앱 실행 환경에서는 플랫폼이 `index.html`과 정적 파일을 직접 제공하고 `api/*`만 Flask로 넘깁니다.

```bash
# 로컬 개발 서버 (http://127.0.0.1:5000)
python serve.py

# 운영용 실행 (Render.com이 쓰는 명령과 같음)
gunicorn app:app --bind 0.0.0.0:$PORT --workers 1 --threads 4 --timeout 60
```

### 독립 웹(Render.com / Flask 직접 호스팅)에서 좋아지는 점

피클 미니앱 제약(100개 정적 링크 한도, JS로 만든 `<a href>` 차단, 외부 임베드 제한)을 넘어서는 기능입니다:

- **⭐ 나도 K-스타 유튜브 인페이지 플레이어** — YouTube 카드의 `▶ 바로 보기` 버튼을 누르면 모달이 열리고 `https://www.youtube-nocookie.com/embed/<11자 id>?autoplay=1`이 재생됩니다(11자 id는 브라우저에서 형식 검증, https youtube.com·youtu.be·shorts 주소만 허용). 크리에이터가 임베드를 막아 둔 경우를 위해 플레이어 아래에 **`↗ 유튜브 원본에서 보기`** 버튼이 있습니다.
- **공유 +3 토큰·기여도 내역** — 모든 K-Star 카드에 `🔗 공유 +3` 버튼이 있습니다. 모바일에서는 네이티브 공유 시트(`navigator.share`), 그 밖에는 `/?kstar=<영상 id>` 링크를 복사(클립보드 API → `execCommand` → 길게 눌러 복사 시트)합니다. `POST /api/kstar/share`는 같은 방문자가 같은 영상을 UTC 기준 하루에 처음 공유할 때 +3 토큰을 주고, 다시 누르면 `already_shared_today: true`, `awarded: 0`으로 친절하게 응답합니다. 랭킹 행과 ‘내 기여도’ 카드에는 `📤 업로드 (+10) · 🔗 공유 (+3) · ❤️ 좋아요 (+2)` 내역과 티어 배지가 표시됩니다.
- **원본 크리에이터 연결(재업로드 없음)** — 모든 카드에 `원본 채널 연결` 표시와 **`↗ 원본에서 보기`** 버튼(`<a href target="_blank" rel="noopener">`)이 있어 원본 YouTube·TikTok 영상으로 바로 연결됩니다. 영상은 복사·재업로드 없이 원본 주소로만 열리므로 조회수와 크레디트가 원본 크리에이터에게 돌아갑니다.
- **공식 YouTube·TikTok oEmbed 자동 미리보기** — 등록 폼에 유효한 주소를 붙여넣으면 `GET /api/kstar/meta?url=…`이 호출됩니다. 서버는 등록과 같은 허용 호스트 검증을 먼저 통과시킨 뒤에만 공식 `https://www.youtube.com/oembed`(`format=json`) 또는 `https://www.tiktok.com/oembed`를 4초 타임아웃·리다이렉트 금지로 호출합니다. 응답이 오면 빈 **제목**·**닉네임** 칸을 자동으로 채우고 `원본 연결: {author_name} · {provider}`를 표시합니다. oEmbed를 쓸 수 없으면 `{ "ok": false }`로 조용히 돌아오고 등록은 그대로 됩니다.
- **K-팝 YouTube 직접 검색 링크** — 추천곡 카드와 iTunes 검색 결과마다 `▶ YouTube에서 찾기 ↗` 링크가 생기고, 검색창에 글자를 치면 `▶ YouTube에서 '…' 검색 ↗` 버튼이 나타납니다(피클 앱은 정적 링크 100개 한도가 있지만 독립 웹은 제한이 없습니다).
- **방문자별 익명 게스트 ID** — 공개 웹에는 피클 프록시의 `X-User` 헤더가 없으므로 브라우저가 `localStorage`에 익명 ID를 저장해 `X-Kstar-Guest`로 보냅니다(서버는 `guest-` 접두사를 붙임). 피클 안처럼 `X-User`가 있으면 언제나 `X-User`가 우선입니다.

### Render.com 무료 배포 (1-클릭 Blueprint)

이 저장소에는 `render.yaml`과 `requirements.txt`가 들어 있어 Render.com **무료 플랜(0원, 신용카드 불필요)**에 그대로 배포할 수 있습니다:

1. https://dashboard.render.com 에 로그인합니다(GitHub 로그인 가능).
2. **New +** → **Blueprint** → 저장소 `jongbin-k/hangul-learner-k-culture` 선택 → Apply. 또는 **New +** → **Web Service**로 직접 만들 때:
   - Runtime: **Python** · Plan: **Free**
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app --bind 0.0.0.0:$PORT --workers 1 --threads 4 --timeout 60`
   - 환경 변수: `PYTHON_VERSION=3.11.9`, `DATA_DIR=/tmp/hangul_data`
3. 빌드가 끝나면 `https://hangul-learner-k-culture.onrender.com` 같은 공개 주소가 발급됩니다.

**무료 플랜의 솔직한 참고 사항**

- **콜드 스타트:** 무료 Web Service는 약 15분간 트래픽이 없으면 잠들고, 그 뒤 첫 접속은 깨어나는 데 30~60초쯤 걸릴 수 있습니다. 첫 요청이 시간 초과로 보이면 한 번 새로고침해 보세요.
- **임시 디스크:** `DATA_DIR`가 가리키는 `/tmp`는 임시 공간입니다. `kstar.db`(공식 시드 영상 6편 + 방문자 등록 글)와 커뮤니티 글은 서비스가 재시작·재배포될 때 초기화되며, 시드 영상 6편은 부팅 때 자동으로 다시 만들어집니다. 글을 영구 보관하려면 Render Disk를 붙이거나 외부 데이터베이스를 쓰세요.
- **인증키 미포함:** 표준국어대사전은 사용자의 무료 인증키가 필요합니다(앱의 표준사전 입력란에서 저장, `$DATA_DIR/config.json`에 기록되며 Render에서는 임시 저장). 번역·TTS는 무키 Google 엔드포인트를 쓰므로 요청이 많으면 제한(429)될 수 있습니다.
- **Apple Music 30초 미리듣기**(`preview/apple/us/{trackId}.m4a`)는 피클 호스팅에서만 제공되는 경로입니다. Render에서는 `<audio>` 미리듣기가 재생되지 않으니 “Apple Music에서 듣기”와 `▶ YouTube에서 찾기` 링크를 쓰면 됩니다.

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
- `GET /api/kstar/feed`, `POST /api/kstar/submit`, `/api/kstar/like`, `/api/kstar/share`, `/api/kstar/report`, `GET /api/kstar/meta` — ⭐ 나도 K-스타 창작 영상 광장(SQLite `kstar.db`, 부팅 때 공식 시드 영상 6편 자동 생성)과 공식 YouTube·TikTok oEmbed 미리보기. `kstar_shares`(video_id, guest_id, share_day, created_at)로 방문자별·영상별·UTC 하루 1회 +3 토큰을 적립하고, `/api/kstar/feed`의 랭킹 행과 `me`에는 `uploads_count`·`shares_count`·`likes_received`·`tokens`·`tier`가 들어갑니다.
- `POST /api/analytics/event`, `GET /api/analytics/summary`, `GET /stats` — 소유자 전용 **익명 접속 통계**. 기존 `kstar_*` 테이블은 건드리지 않고 `analytics_events`·`analytics_daily`만 `CREATE TABLE IF NOT EXISTS`로 추가합니다(`DATABASE_URL`이 있으면 PostgreSQL, 없으면 SQLite `analytics.db`). IP 주소·User-Agent 원문·이메일·이름·위치는 저장하지 않으며, 브라우저가 만든 무작위 익명 ID(`localStorage.hl_anon_id`)를 KST 하루 단위 솔트로 해시해 일별 고유 방문자만 셉니다. `/api/analytics/summary`와 `/stats` 대시보드는 환경 변수 **`OWNER_STATS_KEY`**가 설정된 경우에만 열리며(헤더 `X-Owner-Key` 또는 `?key=`, `hmac.compare_digest` 비교), 설정되지 않으면 403으로 잠깁니다. Render → Environment에서 `OWNER_STATS_KEY`에 길고 임의적인 비밀 문자열을 넣고 저장하면 재배포 뒤 `/stats`에서 입력해 오늘/7일/누적 방문, 일별 추이, 언어·탭·유입 경로 Top 10, 나도 K-스타 퍼널(열기→올리기 시도→성공/실패 사유→공유 클릭), 기존 K-스타 요약을 볼 수 있습니다.

전체 Flask 앱을 호스팅하면(위의 Render.com 1-클릭 Blueprint, 또는 작은 서버·PaaS) 모든 기능이 살아나고, 독립 웹 추가 기능(유튜브 인페이지 임베드 플레이어, 원본 채널 직행 링크, K-팝 YouTube 검색 링크, 방문자별 게스트 ID)까지 쓸 수 있습니다. `DATA_DIR`은 쓰기 가능한 폴더로 지정하고 저장소에는 넣지 마세요.

### 저장소 구성

```
.
├── app.py                   # Flask 앱: JSON API(API 경로 16개, /api/kstar/* 포함) + index.html·JPG 9장 안전 정적 라우트
├── index.html               # 단일 파일 프런트 (HTML+CSS+JS, 탭 9개, 30개국 언어)
├── serve.py                 # 로컬 개발 실행기 (python serve.py → http://127.0.0.1:5000)
├── requirements.txt         # flask>=3.0 · requests>=2.31 · gunicorn>=22.0
├── render.yaml              # Render.com 무료 1-클릭 Blueprint (빌드 + gunicorn 실행 + DATA_DIR=/tmp/hangul_data)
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

`audio/`(미리 녹음한 MP3 71개)는 공개 저장소에 넣지 않았습니다 — 위 “음성 파일(`audio/`) 안내” 참고. 실행 중 자동으로 생기는 파일(배포 대상 아님): `$DATA_DIR/config.json`, `$DATA_DIR/culture_posts.db`, `$DATA_DIR/kstar.db`(테이블 + 공식 시드 영상 6편, 첫 요청 때 생성), `$DATA_DIR/num_labels_<언어>.json`. 어느 것도 커밋되지 않도록 `.gitignore`가 `*.db`, `config.json`, `audio/`, `.mini-apps/`, `.env`를 제외합니다.

### 출처와 라이선스

- 낱말 목록과 사전 데이터 등 외부 자료의 출처는 **[ATTRIBUTION_AND_LICENSE.md](ATTRIBUTION_AND_LICENSE.md)**에 정리했습니다. 요약하면 10,000개 낱말은 자체 큐레이션 1,284개와 국립국어원 공공데이터(공공누리 제1유형), CC BY-SA 4.0 / CC BY-SA 2.0 KR 자료를 합친 것이므로, **가공한 낱말 목록을 다시 배포할 때는 출처 표시와 동일조건변경허락(CC BY-SA 4.0) 고지를 함께 해야 합니다.**
- 자체 제작 코드·문서: © 2026 **종빈 (Jongbin)**, **MIT 라이선스**([LICENSE](LICENSE)). MIT는 원본 코드에만 적용되고, 제3자 데이터는 각자의 라이선스를 따릅니다. 가공한 10,000개 낱말 목록은 출처 표시·동일조건변경허락 고지와 함께 CC BY-SA 4.0으로 유지됩니다.
- 음식·명소·뷰티 이미지는 실제 사진이 아니라 **AI로 만든 콜라주 삽화**이고, 유튜브 영상은 외부 링크만 연결하며, Apple Music 미리듣기는 30초 홍보용 미리듣기입니다. 자세한 내용은 ATTRIBUTION_AND_LICENSE.md를 보세요.

### 제작자

**종빈 (Jongbin)** — 제작·관리.
