# 10. Test report

[← Back to README](../README.md)

**Result: 97 of 97 checks passed** · 12 Dec 2026 · headless Chromium (Playwright), phone (390×844) and desktop (1280×800) sizes, fake camera for camera mode.

Re-run it yourself with [`tests/e2e_test.py`](../tests/e2e_test.py).

## Mirror home and navigation (12/12)

| Check | Result | Detail |
|---|:-:|---|
| Home: clock shows time | ✅ | 11:51 AM |
| Home: greeting | ✅ |  |
| Home: 4 calendar events | ✅ |  |
| Home: 4-day forecast | ✅ |  |
| Home: deal tracker starts at 0 | ✅ |  |
| Home: Start shoot opens product step | ✅ |  |
| Home: Style me opens stylist | ✅ |  |
| Nav: home tab | ✅ |  |
| Nav: shoot tab | ✅ |  |
| Nav: stylist tab | ✅ |  |
| Nav: gallery tab | ✅ |  |
| Home: deal tracker counts sneaker shots | ✅ | 1 of 5 photos taken |

## Pose Coach: all 25 library poses (35/35)

| Check | Result | Detail |
|---|:-:|---|
| sneakers: search animation visible | ✅ |  |
| sneakers: 5 poses listed | ✅ | 5 |
| sneakers / Side step: coached to match and auto-captured | ✅ | Photo saved to Shots 87% |
| sneakers / Hands on hips: coached to match and auto-captured | ✅ | Photo saved to Shots 88% |
| sneakers / Crossed ankles: coached to match and auto-captured | ✅ | Photo saved to Shots 90% |
| sneakers / Low squat: coached to match and auto-captured | ✅ | Photo saved to Shots 88% |
| sneakers / Walk out: coached to match and auto-captured | ✅ | Photo saved to Shots 86% |
| hoodie: search animation visible | ✅ |  |
| hoodie: 5 poses listed | ✅ | 5 |
| hoodie / Hood up: coached to match and auto-captured | ✅ | Photo saved to Shots 99% |
| hoodie / Pocket chill: coached to match and auto-captured | ✅ | Photo saved to Shots 89% |
| hoodie / Arms crossed: coached to match and auto-captured | ✅ | Photo saved to Shots 93% |
| hoodie / Sleeve tug: coached to match and auto-captured | ✅ | Photo saved to Shots 94% |
| hoodie / Look away: coached to match and auto-captured | ✅ | Photo saved to Shots 91% |
| jacket: search animation visible | ✅ |  |
| jacket: 5 poses listed | ✅ | 5 |
| jacket / Collar pop: coached to match and auto-captured | ✅ | Photo saved to Shots 99% |
| jacket / Over the shoulder: coached to match and auto-captured | ✅ | Photo saved to Shots 98% |
| jacket / Open front: coached to match and auto-captured | ✅ | Photo saved to Shots 91% |
| jacket / Wall lean: coached to match and auto-captured | ✅ | Photo saved to Shots 89% |
| jacket / Zip up: coached to match and auto-captured | ✅ | Photo saved to Shots 92% |
| watch: search animation visible | ✅ |  |
| watch: 5 poses listed | ✅ | 5 |
| watch / Check the time: coached to match and auto-captured | ✅ | Photo saved to Shots 96% |
| watch / Chin rest: coached to match and auto-captured | ✅ | Photo saved to Shots 92% |
| watch / Cuff adjust: coached to match and auto-captured | ✅ | Photo saved to Shots 88% |
| watch / Hand in hair: coached to match and auto-captured | ✅ | Photo saved to Shots 98% |
| watch / Wave hello: coached to match and auto-captured | ✅ | Photo saved to Shots 98% |
| shades: search animation visible | ✅ |  |
| shades: 5 poses listed | ✅ | 5 |
| shades / Lower the shades: coached to match and auto-captured | ✅ | Photo saved to Shots 93% |
| shades / Hands on hips: coached to match and auto-captured | ✅ | Photo saved to Shots 89% |
| shades / Peace sign: coached to match and auto-captured | ✅ | Photo saved to Shots 98% |
| shades / Look up: coached to match and auto-captured | ✅ | Photo saved to Shots 85% |
| shades / Side glance: coached to match and auto-captured | ✅ | Photo saved to Shots 90% |

## Pose Coach: modes and inputs (10/10)

| Check | Result | Detail |
|---|:-:|---|
| Full screen: reference overlay shown first | ✅ |  |
| Full screen: reference pane hidden | ✅ |  |
| Full screen: overlay hides, live view | ✅ |  |
| Split mode restores reference | ✅ |  |
| Try again re-runs coaching | ✅ | Photo saved to Shots |
| Step chip "1 Product" goes back | ✅ |  |
| Camera: stream starts and pose model loads | ✅ | Tracking on. Match the reference and hold still, Mirra takes the photo by itself. |
| Camera: asks to step back when no body found | ✅ | Step back so your whole body is in view |
| Photo check: runs pose model on upload, handles no body | ✅ | No full body found in this photo |
| Back to demo person | ✅ |  |

## Pose generator (22/22)

| Check | Result | Detail |
|---|:-:|---|
| sneakers: brief prefilled | ✅ |  |
| sneakers: generator works for 4 vibes x 2 levels | ✅ | 7 distinct poses: Fresh Heel Pop, Gallery Heel Pop, Power Heel Pop, Quiet Heel Pop, Street Heel Pop, Sunday He |
| sneakers: "Another idea" gives a pose | ✅ |  |
| sneakers: practise generated pose → auto-captured | ✅ | Photo saved to Shots |
| hoodie: brief prefilled | ✅ |  |
| hoodie: generator works for 4 vibes x 2 levels | ✅ | 6 distinct poses: Easy Hood Pull, Easy Pocket, Soft Hood Pull, Soft Pocket, Sunday Hood Pull, Sunday Pocket |
| hoodie: "Another idea" gives a pose | ✅ |  |
| hoodie: practise generated pose → auto-captured | ✅ | Photo saved to Shots |
| jacket: brief prefilled | ✅ |  |
| jacket: generator works for 4 vibes x 2 levels | ✅ | 6 distinct poses: Classic Collar, Classic Open Front, Gallery Collar, Gallery Open Front, Quiet Collar, Quiet  |
| jacket: "Another idea" gives a pose | ✅ |  |
| jacket: practise generated pose → auto-captured | ✅ | Photo saved to Shots |
| watch: brief prefilled | ✅ |  |
| watch: generator works for 4 vibes x 2 levels | ✅ | 5 distinct poses: Classic Dial Forward, Gallery Dial Forward, Gallery Wrist Up, Quiet Dial Forward, Quiet Wris |
| watch: "Another idea" gives a pose | ✅ |  |
| watch: practise generated pose → auto-captured | ✅ | Photo saved to Shots |
| shades: brief prefilled | ✅ |  |
| shades: generator works for 4 vibes x 2 levels | ✅ | 6 distinct poses: Bright Frame Touch, Bright Look Over, Fresh Frame Touch, Fresh Look Over, Sunny Frame Touch, |
| shades: "Another idea" gives a pose | ✅ |  |
| shades: practise generated pose → auto-captured | ✅ | Photo saved to Shots |
| Generator reads brief: luxury + sole | ✅ | Brief says luxury, elegant, minimal, so the mood is luxury. |
| Generator adapts to profile (tall) | ✅ |  |

## Stylist and wardrobe (10/10)

| Check | Result | Detail |
|---|:-:|---|
| Stylist: outfit for shoot | ✅ | Brand shoot look |
| Stylist: outfit for casual | ✅ | Easy day look |
| Stylist: outfit for smart | ✅ | Smart evening look |
| Stylist: "Another option" changes title | ✅ |  |
| Stylist: grooming checklist 4 items | ✅ |  |
| Stylist: checklist tickable | ✅ |  |
| Wardrobe: add item | ✅ | 15→16 |
| Wardrobe: filter Shoes | ✅ |  |
| Wardrobe: added item persists after reload | ✅ |  |
| Wardrobe: delete item | ✅ |  |

## Shots and saving (5/5)

| Check | Result | Detail |
|---|:-:|---|
| Shots: gallery keeps last 8 | ✅ | 8 |
| Shots: Save gives named JPEG | ✅ | Mirra_Sunny-Frame-Touch_2026-12-12_115538.jpg |
| Shots: Save all exports every shot | ✅ | 8 files |
| Shots: delete | ✅ |  |
| Shots: persist after reload | ✅ |  |

## Layout and stability (3/3)

| Check | Result | Detail |
|---|:-:|---|
| Desktop layout: no horizontal overflow | ✅ |  |
| Phone layout: no horizontal overflow | ✅ |  |
| No JavaScript errors | ✅ | [] |

## What the automated test cannot cover

- **Real pose accuracy on a person.** The camera test uses a fake video feed. It proves the camera starts and the pose model loads and runs, but the matching has to be tried by a real person in front of a real camera.
- **iOS share sheet.** Headless Chromium downloads files instead. On iPhone, Save opens the share sheet (Save to Files → iCloud Drive), which needs a manual check.
- **Demo data.** Weather, calendar and body profile are sample values.

## Issue found and fixed during testing

- The pose generator gave the same pose for every vibe and experience level, because the brief's words outweighed the creator's profile. The vibe now carries more weight and is part of the variation, so it gives 5–7 different poses per product across vibes and levels.
