<p align="center">
  <img src="assets/banner.jpg" alt="Mirra: the smart mirror that coaches solo creators" width="100%">
</p>

<p align="center">
  <a href="#-live-demo"><b>Live demo</b></a> ·
  <a href="docs/01-problem.md">Problem</a> ·
  <a href="docs/02-solution-and-alternatives.md">Solution</a> ·
  <a href="docs/03-business-model.md">Business model</a> ·
  <a href="docs/04-market.md">Market</a> ·
  <a href="docs/05-financial-projections.md">Projections</a> ·
  <a href="docs/06-architecture.md">Architecture</a> ·
  <a href="docs/10-test-report.md">Test report</a> ·
  <a href="docs/pitch/Mirra_Presentation.pdf">Pitch deck</a>
</p>

<p align="center">
  <img alt="Status" src="https://img.shields.io/badge/status-hackathon%20prototype-ff6a4d">
  <img alt="Domain" src="https://img.shields.io/badge/domain-Smart%20System%20Automation-2f6fdb">
  <img alt="Pose model" src="https://img.shields.io/badge/pose-MediaPipe%20(on--device)-1f9e74">
  <img alt="Tests" src="https://img.shields.io/badge/tests-136%2F136%20passing-1f9e74">
  <img alt="License" src="https://img.shields.io/badge/license-MIT-lightgrey">
</p>

---

## In one sentence

**Mirra is a smart mirror that turns any solo creator into a confident model:** tell it which product a brand sent you, and it finds the best poses for that product, coaches you into each one in real time, takes the photo by itself, and styles you from the clothes you already own.

## Contents

- [The problem](#-the-problem)
- [The solution](#-the-solution)
- [Live demo](#-live-demo)
- [Why Mirra and not the alternatives](#-why-mirra-and-not-the-alternatives)
- [Business model](#-business-model)
- [Market size](#-market-size)
- [Projections](#-5-year-projection)
- [How it works](#-how-it-works)
- [Hardware](#-hardware)
- [Roadmap](#-roadmap)
- [Repository structure](#-repository-structure)
- [Run it yourself](#-run-it-yourself)
- [Data notes and sources](#-data-notes-and-sources)

---

## 🎯 The problem

Brand deals have moved from celebrities to small creators, and most of those creators are not trained models.

| Fact | Number | Source |
|---|---|---|
| Global influencer marketing spend, 2025 | **$32.55B**, up from $24B in 2024 | Influencer Marketing Hub |
| Brands that prefer micro and mid-tier creators | **73%** | Later, 2025 |
| Share of Instagram influencers who are nano creators (2024) | **75.9%** | Influencer Marketing Hub |
| Creators worldwide | **~50 million** | Goldman Sachs Research |
| Creators earning more than $100k a year | **~4%** | Goldman Sachs Research |

A creator gets a pair of sneakers and a request for five good photos. What happens next:

- 30–40 minutes on Pinterest and Instagram looking for pose ideas
- 100+ timer selfies, still unsure if any of them match the reference
- Guessing the outfit and forgetting what is in the wardrobe
- No photographer, no stylist, nobody saying "chin up, turn left"

Weak photos mean fewer repeat deals. 96% of creators are not professionals, so they can't afford a photographer or stylist for each deal. → [Full problem statement](docs/01-problem.md)

## 💡 The solution

<table>
<tr>
<td width="25%"><img src="assets/screenshots/home.jpg" alt="Mirror home screen"></td>
<td width="25%"><img src="assets/screenshots/a_poses.jpg" alt="Top 5 poses for sneakers"></td>
<td width="25%"><img src="assets/screenshots/gen_result.jpg" alt="Pose created from the brand brief"></td>
<td width="25%"><img src="assets/screenshots/rc_live.jpg" alt="Recreate a photo"></td>
</tr>
<tr>
<td><b>Mirror home</b><br>Clock, weather, calendar, brand-deal tracker</td>
<td><b>Pose search</b><br>Top 5 poses for the exact product</td>
<td><b>New pose for you</b><br>Created from the brand brief and your profile</td>
<td><b>Recreate</b><br>Copy the pose and look from any photo</td>
</tr>
</table>

1. **Pick the product** the brand sent: sneakers, hoodie, jacket, watch or sunglasses.
2. **Mirra finds poses** that work for that product and ranks them for your body profile.
3. **Practise with live feedback.** The reference sits on one half of the mirror and you on the other (or full screen). Mirra tracks 33 body points, compares your joint angles with the reference and tells you the one thing to fix.
4. **Auto capture.** Hold a match of 85% or more and Mirra counts down and takes the photo.
5. **Or create a brand-new pose.** Paste the brand description and choose your vibe, experience and body profile. Mirra designs an original pose around the product, explains why it fits, and coaches you into it.
6. **Or recreate a photo you love.** Upload a screenshot or paste an image link. Mirra reads the pose from the photo, shows it as your reference, matches the outfit colours against your wardrobe (and says what's missing), and coaches you into the same pose.
7. **Edit your photos.** 9 one-tap filters (Warm, Cool, Vivid, B&W, Fade, Moody, Golden, Bright) and sliders for brightness, contrast, saturation, warmth, fade and vignette, with a Before/After toggle. Edits never overwrite the original.
8. **Save to iCloud.** Save one shot or all of them through the iPhone share sheet (Save to Files → iCloud Drive → Mirra).
9. **Style.** It builds outfits from your digital wardrobe around the product, the weather and the occasion, plus a grooming checklist.

→ [Solution and alternatives in detail](docs/02-solution-and-alternatives.md)

## ▶ Live demo

**Open the app:** the GitHub Pages link of this repository (https://anshu-aditya.github.io/mirra/). It runs on phone, tablet and laptop.

| Mode | What it does |
|---|---|
| **Demo person** | A simulated person gets coached into the pose and photographed. Safest for a stage demo. |
| **Camera** | Uses your front camera and live pose tracking. Stand 2–3 m back so your whole body is visible. |
| **Check a photo** | Upload a photo you already took and get a match score and a correction. |

→ [Step-by-step demo script for judges](docs/09-demo-guide.md)

## ⚖ Why Mirra and not the alternatives

| | Pose ideas per product | Live pose correction | Auto capture | Wardrobe styling | Mirror + daily info |
|---|:-:|:-:|:-:|:-:|:-:|
| **Mirra** | ✅ | ✅ | ✅ | ✅ | ✅ |
| HiMirror, CareOS (beauty / wellness mirrors) | — | — | — | — | ✅ |
| Fitness mirrors (e.g. Lululemon Mirror) | — | workout form only | — | — | ✅ |
| Wardrobe apps (Whering, Acloset, Cladwell) | — | — | — | ✅ | — |
| Pinterest / pose idea apps | ✅ | — | — | — | — |
| Amazon Echo Look (discontinued 2020) | — | — | photo only | ✅ | — |

<img src="assets/charts/competitor-prices.svg" alt="Competitor price points" width="100%">

**What we learned from the alternatives.** Amazon shut down the Echo Look in July 2020 and moved its style features into an app. Lululemon took a **$443M impairment** on Mirror and stopped selling the hardware in 2023. The lesson: hardware alone doesn't sell. **Mirra is software-first.** The same app runs on any phone, tablet or laptop, and the mirror is an optional premium upgrade.

## 💰 Business model

| Stream | Who pays | Price (planned) | Role |
|---|---|---|---|
| **Mirra Free** | — | $0 | 3 guided poses a day, basic wardrobe. Brings users in. |
| **Mirra Pro** | Creators | $7.99 / month or $59 / year | Unlimited poses, all products, auto capture, full stylist, exports |
| **Mirra Mirror** | Creators, studios | $549 one-time (includes 12 months of Pro) | Premium hardware, hands-free, perfect lighting |
| **Brand Briefs** | Brands, agencies | $149 per campaign | The brand uploads its shot list, and creators get those exact poses guided in Mirra. Fewer reshoots for the brand. |

→ [Business model, pricing logic and unit economics](docs/03-business-model.md)

## 📊 Market size

<img src="assets/charts/influencer-market.svg" alt="Influencer marketing market growth" width="100%">

| Level | Size | How it's calculated |
|---|---|---|
| **TAM** | **$3.0B / year** | 50M creators worldwide × $60 per year (Pro) |
| **SAM** | **$300M / year** | 10% of them: fashion, beauty and lifestyle creators with brand deals in Europe + India *(assumption)* |
| **SOM** | **$10.5M / year** | Year-5 target: 175,000 paying Pro users, about 3.5% of SAM |

<img src="assets/charts/tam-sam-som.svg" alt="TAM SAM SOM" width="100%">

Context: research firms estimate the 2025 smart mirror market at anywhere from **$0.64B to $4.49B**. Our plan doesn't depend on that number, because revenue is led by software.

<img src="assets/charts/smart-mirror-estimates.svg" alt="Smart mirror market estimates by firm" width="100%">

→ [Full market analysis](docs/04-market.md)

## 📈 5-year projection

> **This is a scenario built from stated assumptions, not a forecast.** Every input is in [`scripts/make_charts.py`](scripts/make_charts.py) and explained in [docs/05](docs/05-financial-projections.md).

<img src="assets/charts/revenue-projection.svg" alt="Revenue projection" width="100%">

| Year | Free users | Paying Pro | Pro revenue | Mirrors sold | Hardware revenue | Brand briefs | **Total revenue** |
|---|--:|--:|--:|--:|--:|--:|--:|
| 2027 | 20,000 | 800 | $0.05M | 200 | $0.11M | $0.01M | **$0.17M** |
| 2028 | 120,000 | 6,000 | $0.36M | 1,500 | $0.82M | $0.09M | **$1.27M** |
| 2029 | 450,000 | 27,000 | $1.62M | 5,000 | $2.75M | $0.45M | **$4.81M** |
| 2030 | 1,200,000 | 78,000 | $4.68M | 10,000 | $5.49M | $1.34M | **$11.51M** |
| 2031 | 2,500,000 | 175,000 | $10.50M | 15,000 | $8.24M | $2.98M | **$21.72M** |

## 🧠 How it works

```mermaid
flowchart LR
    A[Brand sends product] --> B[Pick product in Mirra]
    B --> C[Pose search<br/>web + brand lookbooks]
    C --> D[Rank top 5<br/>for body profile]
    D --> E[Live camera]
    E --> F[MediaPipe Pose<br/>33 keypoints, on-device]
    F --> G[Joint angles<br/>arms, legs, lean]
    G --> H{Match ≥ 85%?}
    H -- no --> I[One spoken / on-screen tip] --> E
    H -- yes --> J[3-2-1 countdown<br/>auto capture] --> K[Shots gallery<br/>→ phone → brand]
```

- **Pose estimation:** MediaPipe Pose (lite model) runs in the browser. No camera image leaves the device.
- **Scoring:** a weighted difference of upper-arm, forearm, thigh, shin and torso-lean angles. Joints that matter for the product count more (legs for sneakers, arms for watches).
- **Feedback:** the joint with the largest weighted error becomes the tip, for example *"Lift your right arm higher"*.

→ [Architecture, scoring formula and data flow](docs/06-architecture.md)

## 🔧 Hardware

<img src="assets/charts/hardware-bom.svg" alt="Prototype bill of materials" width="100%">

A two-way acrylic mirror with a 24" display behind it, a Raspberry Pi 5, Camera Module 3 Wide on top, LED side strips for even light, a USB mic for voice commands, and a companion phone app. → [Hardware design and BOM](docs/07-hardware.md)

## 🗺 Roadmap

- [x] Hackathon demo: mirror home, pose coach (demo / camera / photo), stylist, shots
- [x] NABC, pitch deck, market and business analysis
- [x] Pose generator from brand brief + creator profile (rule-based)
- [x] Save shots to iCloud Drive via the share sheet
- [x] Recreate a photo: pose + look from a screenshot or image link
- [x] Photo editor: filters and adjustments, non-destructive
- [x] End-to-end test suite (136 checks)
- [ ] AI pose model trained on lookbook photos (replaces the rule-based generator)
- [ ] "Photo-ready" check: framing, light, sharpness, expression
- [ ] Physical prototype on Raspberry Pi 5 with two-way mirror
- [ ] Live pose search from the web per product
- [ ] Voice commands ("Mirra, start sneaker shoot")
- [ ] Companion phone app: wardrobe capture, photo transfer
- [ ] Pilot with 10 creators in Chemnitz and Leipzig
- [ ] Brand Briefs beta with 3 fashion brands

→ [Detailed roadmap](docs/08-roadmap.md)

## 📁 Repository structure

```
mirra/
├── app/                      # The web app (deployed to GitHub Pages)
│   ├── index.html            # Whole app: UI, pose coach, stylist
│   └── mp/                   # MediaPipe Pose runtime + lite model (on-device)
├── assets/
│   ├── banner.jpg
│   ├── charts/               # All charts (SVG) + projection.json
│   └── screenshots/          # App screenshots
├── docs/
│   ├── 01-problem.md
│   ├── 02-solution-and-alternatives.md
│   ├── 03-business-model.md
│   ├── 04-market.md
│   ├── 05-financial-projections.md
│   ├── 06-architecture.md
│   ├── 07-hardware.md
│   ├── 08-roadmap.md
│   ├── 09-demo-guide.md
│   ├── 10-test-report.md     # 136/136 automated checks
│   ├── sources.md            # Every number, with its source
│   └── pitch/                # NABC (.docx) and pitch deck (.pdf)
├── index.html                # Redirects the Pages root to app/
├── scripts/make_charts.py    # Rebuilds every chart from the numbers
├── tests/e2e_test.py         # End-to-end test of every feature
├── tests/fixtures/           # Test photo (NASA, public domain)
└── .github/                  # Issue and PR templates
```

## 🚀 Run it yourself

```bash
git clone https://github.com/<your-username>/mirra.git
cd mirra/app
python3 -m http.server 8000
# open http://localhost:8000
```

The camera only works on `localhost` or over HTTPS. GitHub Pages is HTTPS. To rebuild the charts, run `pip install matplotlib` and then `python3 scripts/make_charts.py`.

## 📝 Data notes and sources

- Market figures are **published third-party estimates**. Different research firms disagree, sometimes by 7x. Where they differ, both numbers are shown.
- Everything about Mirra's future (prices, users, revenue) is **our own assumption**, clearly marked, and can be changed in one script.
- Demo weather, calendar and body profile are **sample data**.
- All sources with links: [docs/sources.md](docs/sources.md)

## 👤 Team

**Anshu** · M.Sc. Embedded Systems, TU Chemnitz · background in cloud/DevOps and IMU-based human motion analysis.

## 📄 License

[MIT](LICENSE). MediaPipe Pose files in `app/mp/` are © Google, Apache License 2.0.
