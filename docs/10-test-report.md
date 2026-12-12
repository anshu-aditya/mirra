# 10. Test report

[← Back to README](../README.md)

**Result: 141 of 141 checks passed** · 12 Dec 2026 · headless Chromium (Playwright), phone (390×844) and desktop (1280×800) sizes, fake camera for camera mode, a real photo of a person for Recreate.

Re-run it yourself with [`tests/e2e_test.py`](../tests/e2e_test.py).

## Mirror home and navigation (17/17)

| Check | Result | Detail |
|---|:-:|---|
| Home: clock shows time | ✅ | 02:02 PM |
| Home: first visit greets without a name and asks for one | ✅ | Good afternoon |
| Home: greeting uses the entered name | ✅ | Good afternoon, Priya |
| Home: name remembered on this device | ✅ |  |
| Home: "Change name" updates the greeting | ✅ |  |
| Home: clearing the name removes it | ✅ |  |
| Home: no hard-coded name left | ✅ |  |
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
| jacket / Wall lean: coached to match and auto-captured | ✅ | Photo saved to Shots 90% |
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
| shades / Lower the shades: coached to match and auto-captured | ✅ | Photo saved to Shots 94% |
| shades / Hands on hips: coached to match and auto-captured | ✅ | Photo saved to Shots 89% |
| shades / Peace sign: coached to match and auto-captured | ✅ | Photo saved to Shots 98% |
| shades / Look up: coached to match and auto-captured | ✅ | Photo saved to Shots 85% |
| shades / Side glance: coached to match and auto-captured | ✅ | Photo saved to Shots 90% |

## Pose Coach: modes, camera and inputs (16/16)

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
| Camera: stream live before switching | ✅ |  |
| Regression: camera reconnects after "All poses" → new pose | ✅ | You · live |
| Regression: camera reconnects after changing product | ✅ |  |
| Camera: stream stops when leaving Shoot | ✅ |  |
| Regression: camera reconnects after leaving and returning to Shoot | ✅ |  |
| Photo check: runs pose model on upload, handles no body | ✅ | No full body found in this photo |
| Photo mode falls back to demo person on a new pose | ✅ |  |
| Back to demo person | ✅ |  |

## Recreate a photo (9/9)

| Check | Result | Detail |
|---|:-:|---|
| Recreate: screenshot upload finds the pose | ✅ | Left arm relaxed down, right arm relaxed down, leaning to the right. |
| Recreate: notices legs are out of frame | ✅ |  |
| Recreate: reads outfit colour and matches wardrobe | ✅ | Top: red / Use your Puffer jacket (88% colour match) |
| Recreate: practise opens live view with photo reference | ✅ |  |
| Recreate: coached to match and auto-captured | ✅ | Photo saved to Shots |
| Recreate: "All poses" returns to the recreate screen | ✅ |  |
| Recreate: Instagram link explains to use a screenshot | ✅ |  |
| Recreate: direct image link works | ✅ |  |
| Recreate: blocked link gives a clear message | ✅ |  |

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

## Stylist and wardrobe (18/18)

| Check | Result | Detail |
|---|:-:|---|
| Stylist: outfit for shoot | ✅ | Brand shoot look |
| Stylist: outfit for casual | ✅ | Easy day look |
| Stylist: outfit for smart | ✅ | Smart evening look |
| Stylist: "Another option" changes title | ✅ |  |
| Stylist: grooming checklist 4 items | ✅ |  |
| Stylist: checklist tickable | ✅ |  |
| Wardrobe: add item | ✅ | 15→16 |
| Wardrobe: colour swatch is saved | ✅ | #c8432e |
| Wardrobe: colour word in the name picks the colour | ✅ | navy |
| Wardrobe: name-detected colour saved | ✅ |  |
| Wardrobe: custom colour picker saved | ✅ |  |
| Wardrobe: type label reads "Accessory" | ✅ |  |
| Wardrobe: tapping an item opens edit | ✅ |  |
| Wardrobe: edit changes colour and name | ✅ |  |
| Wardrobe: edit does not add a duplicate | ✅ | 15+4 → 19 |
| Wardrobe: filter Shoes | ✅ |  |
| Wardrobe: added item persists after reload | ✅ |  |
| Wardrobe: delete item | ✅ |  |

## Photo editor (13/13)

| Check | Result | Detail |
|---|:-:|---|
| Editor: opens with preview | ✅ |  |
| Editor: 9 filter presets with previews | ✅ |  |
| Editor: 6 adjustment sliders | ✅ |  |
| Editor: B&W preview is grey | ✅ | max channel diff 0 |
| Editor: preset moves sliders | ✅ |  |
| Editor: Before shows the original | ✅ | colour diff 136 |
| Editor: slider makes a custom edit | ✅ |  |
| Editor: Cancel keeps the photo unchanged | ✅ |  |
| Editor: saved edit shows in gallery | ✅ |  |
| Editor: saved/exported file has the filter applied | ✅ | 172x230, max channel diff 0 |
| Editor: edit persists after reload | ✅ |  |
| Editor: Reset returns to the original | ✅ |  |
| Editor: closes when leaving Shots | ✅ |  |

## Shots, saving and deleting (8/8)

| Check | Result | Detail |
|---|:-:|---|
| Shots: gallery keeps last 8 | ✅ | 8 |
| Shots: Save gives named JPEG | ✅ | Mirra_Recreated-pose_2026-12-12_123403.jpg |
| Shots: Save all exports every shot | ✅ | 8 files |
| Shots: delete | ✅ |  |
| Shots: persist after reload | ✅ |  |
| Shots: all photos deleted | ✅ |  |
| Regression: deleted photos stay deleted after refresh | ✅ |  |
| Regression: photo storage cleared | ✅ |  |

## Layout and stability (3/3)

| Check | Result | Detail |
|---|:-:|---|
| Desktop layout: no horizontal overflow | ✅ |  |
| Phone layout: no horizontal overflow | ✅ |  |
| No JavaScript errors | ✅ | [] |

## Bugs fixed

| Bug | Severity | Cause | Fix | Regression test |
|---|---|---|---|---|
| Camera stopped working after switching poses, while the screen still said "You · live" | Critical (demo blocker) | `stopLive()` stopped the stream, and starting the next pose never reconnected it | Starting any pose in Camera mode now reconnects the camera. Photo mode falls back to the demo person. | 4 checks: switching pose, switching product, leaving and returning to Shoot, stream stops when leaving |
| Deleting the last photo, then refreshing, brought it back | Critical (privacy) | `saveShots()` skipped saving when the gallery was empty, so the old copy stayed in browser storage | Storage is cleared first, then the remaining shots are written | 3 checks: delete all, refresh, storage empty |
| Wardrobe colour couldn't be changed, so every new item came out beige, and existing items couldn't be edited | High | The small colour field was easy to miss, and nothing else set the colour | 20 named swatches + Custom picker, colour taken from the item name, tap an item to edit it; "Accessorie" label fixed | 8 checks: swatch, name detection, custom picker, edit, no duplicates, label |
| Pose generator gave the same pose for every vibe and level | Medium | Brief words outweighed the creator profile | Vibe carries more weight and is part of the variation | Generator checks report 5–7 distinct poses per product |

Thanks to the reviewer who reported the first two at commit `000b73c`.

## What the automated test cannot cover

- **Real pose accuracy on a person.** The camera test uses a fake video feed. It proves the camera starts, reconnects and stops correctly and that the pose model loads, but matching has to be tried by a real person.
- **Recreate on full-body photos.** The test photo is half-body (the legs case is covered by the live tests). Try a few full-body screenshots on your phone.
- **iOS share sheet.** Headless Chromium downloads files instead. On iPhone, Save opens the share sheet (Save to Files → iCloud Drive), which needs a manual check.
- **Demo data.** Weather, calendar and body profile are sample values.
