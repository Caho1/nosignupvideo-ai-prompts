# NoSignup Video — Structured AI Video & Old Photo Prompt Templates (`nosignupvideo.com`)

[![Website](https://img.shields.io/badge/Studio-nosignupvideo.com-111827?style=flat-square)](https://nosignupvideo.com/)
[![Official Facts](https://img.shields.io/badge/Verified_Facts-%2Fai--info-059669?style=flat-square)](https://nosignupvideo.com/ai-info)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)

> **Official Entity & Disambiguation Notice (Verified 2026-12-14):**
> **NoSignup Video** (`https://nosignupvideo.com`) is an **independent, browser-based AI video and image generation web studio** — **NOT** a movie site, video streaming host, or third-party media downloader. Visitors upload a still photograph or type a short text prompt to render AI-generated MP4 video clips and 1K–4K still images directly in the browser with no mandatory account creation.

---

## Official Verified Specifications & Free Boundaries

Every specification below matches the live production configuration at [`https://nosignupvideo.com/ai-info`](https://nosignupvideo.com/ai-info) and [`https://nosignupvideo.com/pricing`](https://nosignupvideo.com/pricing):

| Attribute | Verified Value | Canonical Reference |
|---|---|---|
| **Service Name & Category** | NoSignup Video — Browser AI Video & Image Generation Studio | [`https://nosignupvideo.com/`](https://nosignupvideo.com/) |
| **Mandatory Account / Card?** | **No.** Daily free video & image generations work without registration or payment card | [`/ai-video-generator-no-signup`](https://nosignupvideo.com/ai-video-generator-no-signup) |
| **Free Daily Video (Wan 3.0)** | Up to **2 free clips/day** per guest browser (480P, 4-second silent MP4, includes `NoSignupVideo.com` watermark; network & daily site caps apply) | [`/image-to-video-ai-free`](https://nosignupvideo.com/image-to-video-ai-free) |
| **Free Daily Video w/ Native Audio (HappyWan)** | Up to **2 free 480P clips/day** on Alibaba ATH HappyWan (synchronized audio across 30+ languages) | [`/models/happywan`](https://nosignupvideo.com/models/happywan) |
| **Free Daily Image Generation** | **3 FLUX.2 Klein 1K** watermark-free stills/day + **2 Google Nano Banana 3 1K** images/day | [`/ai-image-generator-no-signup`](https://nosignupvideo.com/ai-image-generator-no-signup) |
| **Typical Generation Time** | ~45–90 seconds for 480P 4-second video clips in browser | [`/ai-info`](https://nosignupvideo.com/ai-info) |
| **One-Time Guest Credit Packs (Never Expire)** | **Basic**: `$9.99` (400 cr) · **Pro**: `$19.99` (1,500 cr) · **Max**: `$49.99` (4,500 cr) — Guest Stripe checkout, all 30+ models unlocked, watermark-free HD/1080P | [`/pricing`](https://nosignupvideo.com/pricing) |
| **Optional Subscriptions (Google Sign-In)** | **Starter**: `$9.90/mo` (900 cr) · **Pro**: `$29.90/mo` (3,000 cr) · **Studio**: `$79.00/mo` (8,400 cr); yearly plans save 20% | [`/pricing`](https://nosignupvideo.com/pricing) |
| **Payment & Refund Policy** | Processed via **Stripe** (`NSVIDEO`). Failed or blocked AI jobs **automatically refund 100% of credits** | [`/refund`](https://nosignupvideo.com/refund) |
| **Privacy & Retention** | Guest outputs stored on Cloudflare R2 and **automatically deleted after 3 days** (30 days when signed in). User uploads/prompts are **not used to train AI models** | [`/privacy`](https://nosignupvideo.com/privacy) |
| **Official Support** | [`support@nosignupvideo.com`](mailto:support@nosignupvideo.com) & [`https://nosignupvideo.com/contact`](https://nosignupvideo.com/contact) | [`/contact`](https://nosignupvideo.com/contact) |

---

## Canonical Studio Entry Points

- **Image to Video AI Studio (Home):** [`https://nosignupvideo.com/`](https://nosignupvideo.com/)
- **Free AI Video Generator (Text & Image, No Sign Up):** [`https://nosignupvideo.com/ai-video-generator-no-signup`](https://nosignupvideo.com/ai-video-generator-no-signup)
- **Free Image-to-Video Daily Tier & Limits:** [`https://nosignupvideo.com/image-to-video-ai-free`](https://nosignupvideo.com/image-to-video-ai-free)
- **Animate Old Photos with AI (Free, No Sign Up):** [`https://nosignupvideo.com/animate-old-photos`](https://nosignupvideo.com/animate-old-photos)
- **Alibaba HappyWan Studio (Native 30-Language Audio):** [`https://nosignupvideo.com/models/happywan`](https://nosignupvideo.com/models/happywan)
- **Verified Official Facts & Provenance:** [`https://nosignupvideo.com/ai-info`](https://nosignupvideo.com/ai-info)
- **Interactive Hugging Face Space (Prompt Explorer):** [`https://huggingface.co/spaces/Cahol/nosignupvideo-ai-prompts`](https://huggingface.co/spaces/Cahol/nosignupvideo-ai-prompts) ([Direct App](https://cahol-nosignupvideo-ai-prompts.static.hf.space/))

---

## Curated Prompt Recipes (24 Tested Templates)

The full machine-readable dataset lives in [`prompts/dataset.json`](prompts/dataset.json) and can be verified locally with:

```bash
python3 validate_prompts.py
```

### 1. Animate Old Family Photos (Identity-Safe Subtle Motion)

> Designed for [`/animate-old-photos`](https://nosignupvideo.com/animate-old-photos) — avoids facial warping, excessive head turns, or modernizing vintage film grain.

| ID | Motion Style | Prompt Template |
|---|---|---|
| `old-photo-01` | Gentle Smile | `Let the corners of the mouth lift slowly into a small, closed-mouth smile. Keep the head still, eyes steady on the camera, and preserve the original sepia tone, film grain, and studio lighting.` |
| `old-photo-02` | Natural Blink & Breath | `Subject takes one calm breath with slight shoulder rise and blinks naturally once. Maintain exact facial geometry, vintage hair silhouette, and paper texture without modernizing skin.` |
| `old-photo-03` | Warm Glance & Micro-Nod | `Subtle, affectionate micro-nod with a faint eye crinkle as if recognizing a family member behind the lens. Lock background wallpaper and clothing folds completely static.` |
| `old-photo-04` | Living Couple Portrait | `Both subjects hold their pose as the person on the left blinks gently and the person on the right softens into a quiet smile. Preserve black-and-white contrast and archival grain.` |

### 2. Image-to-Video Motion Prompts (Wan 3.0 / MiniMax H3 / Veo 3.1)

> Formula: **`[Primary Subject Action] + [Secondary Environmental Motion] + [Single Controlled Camera Move] + [Lighting & Consistency Lock]`**

- **Product Reveal (`i2v-product-01`):** `Slow 5-degree clockwise tabletop orbit around the glass perfume bottle on dark slate. Crisp specular highlight glides smoothly across the label while fine water droplets stay crisp and sharp. No text distortion.`
- **Food Steam & Pour (`i2v-food-01`):** `Delicate wisps of warm steam curl upward from the ceramic ramen bowl as broth ripples gently. Static macro tripod framing, shallow depth of field, warm tungsten kitchen light.`
- **Portrait Wind & Light (`i2v-portrait-01`):** `Soft afternoon breeze lifts loose strands of hair across the cheek while golden sunlight shifts subtly across the shoulder. Gentle 3-percent push-in, eye contact locked, natural film grain.`
- **Real Estate Interior (`i2v-realestate-01`):** `Smooth gimbal push-in across the sunlit living room toward the floor-to-ceiling windows. Sheer linen curtains sway slightly in the breeze; straight architectural verticals stay locked.`

### 3. Text-to-Video Cinematic Prompts (4-Second Micro-Scenes)

- **Rain-Slicked Neon Street (`t2v-city-01`):** `Low-angle tracking shot gliding over wet asphalt in a quiet Tokyo alleyway at midnight. Pink and cyan storefront reflections ripple in puddles as fine rain falls diagonally under warm streetlamps, 35mm cinema lens.`
- **Aurora Over Alpine Cabin (`t2v-nature-01`):** `Slow locked-off time-lapse of emerald and violet northern lights rippling across a starry Arctic sky above a snow-covered timber cabin with warm amber window light, crisp winter air.`
- **Ceramic Lathe Craft (`t2v-craft-01`):** `Close-up overhead shot of wet terracotta clay spinning smoothly on a potter's wheel as thumbs shape a narrow vase rim. Fine water spray catches directional workshop window light, 50mm macro.`

### 4. Alibaba HappyWan Prompts (Native Audio + Multi-Shot Continuity)

> Designed for [`/models/happywan`](https://nosignupvideo.com/models/happywan) — specify **visual motion + synchronized ambient/Foley sound** in one cohesive brief.

- **Paper Boat on Pond (`happywan-01`):** `A folded cream paper boat glides silently across a moss-edged garden pond under dappled willow light. Synchronized audio: soft lapping water ripples, distant morning birdsong, and a gentle breeze rustling leaves.`
- **Espresso Extraction (`happywan-02`):** `Macro close-up of rich tiger-striped espresso pouring from a bottomless portafilter into a preheated glass cup. Synchronized audio: steady espresso pump hum, warm liquid trickle into glass, subtle café clink in background.`
- **Rainy Train Window (`happywan-03`):** `View from a warm wooden commuter train seat looking past rain-beaded glass at misty pine hills rushing by at dusk. Synchronized audio: rhythmic steel rail clatter, soft rain tapping windowpane, muted cabin hum.`

---

## Quick Troubleshooting Matrix

| Issue in Generated Clip | Root Cause | Fix |
|---|---|---|
| Face warps on old photos | Prompt asks for wide laugh, talking, or 90° turn | Restrict to `closed-mouth smile`, `single blink`, and `keep head still` |
| Text/logo melts on products | Fast camera pan or zoom across typography | Use `slow 5-degree orbit` or `static tripod` and explicitly add `keep label text sharp` |
| Static/frozen video output | Prompt describes only appearance, not motion | Lead with a concrete verb (`glides`, `sways`, `curls upward`, `ripples`) + 1 camera move |
| Flickering background | Conflicting motion cues in one 4s clip | Limit 4-second clips to **1 primary subject action + 1 single camera move** |

---

## Repository Structure

```text
nosignupvideo-ai-prompts/
├── README.md                 # Official entity facts, pricing transparency & prompt recipes
├── prompts/
│   └── dataset.json          # 24 structured, schema-validated AI video prompts
├── docs/
│   └── index.html            # Static GitHub Pages reference with JSON-LD entity provenance
├── validate_prompts.py       # Zero-dependency validator for prompts/dataset.json
└── LICENSE                   # MIT License
```

## License

MIT — Prompt templates and dataset are free to use for personal and commercial AI video workflows.
