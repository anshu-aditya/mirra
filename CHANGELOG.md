# Changelog

## 0.5.2 – 2026-12-12
- The "Shots" tab is now called **Gallery** (tab, page title and the "Photo saved to Gallery" message).

## 0.5.1 – 2026-12-12
- Personal greeting: on first visit Mirra asks "What should Mirra call you?" and greets each person by their own name. The name is stored only on that device, with "Not you? Change name" to switch or clear it. No name is hard-coded any more.
- 5 new checks; suite is now 141/141.

## 0.5.0 – 2026-12-12
- New: **photo editor** in Shots. 9 filters (Original, Warm, Cool, Vivid, B&W, Fade, Moody, Golden, Bright), 6 sliders (brightness, contrast, saturation, warmth, fade, vignette), Before/After toggle, Reset. Non-destructive: the original is always kept, and saved or exported files include the edit.
- 13 new checks; suite is now 136/136.

## 0.4.1 – 2026-12-12
- Fix: wardrobe colour couldn't be changed, so every item was saved as beige. There's now a row of 20 named colour swatches plus a Custom picker, and the chosen colour name is shown.
- New: typing a colour in the item name (e.g. "Navy blazer") picks that colour automatically.
- New: tap any wardrobe item to edit its name, type or colour.
- Fix: type label showed "Accessorie".
- 8 new checks; suite is now 123/123.

## 0.4.0 – 2026-12-12
- New: **Recreate a photo you like**. Upload a screenshot or paste an image link. Mirra reads the pose on the device, uses the photo as the reference, coaches you into it, and matches the outfit colours to your wardrobe (telling you what's missing). Half-body photos coach only the upper body.
- Clear guidance for Instagram, Pinterest and TikTok links (use a screenshot) and for links that block apps.
- 9 new checks; suite is now 115/115.

## 0.3.1 – 2026-12-12
- Fix (critical): camera now reconnects when you switch pose or product in Camera mode. Before, it stayed black while showing "You · live".
- Fix (critical, privacy): deleting the last photo now also removes it from browser storage, so it no longer comes back after a refresh.
- Photo-check mode falls back to the demo person when a new pose starts.
- 9 new regression checks; suite is now 106/106.

## 0.3.0 – 2026-12-12
- New: **Create a new pose for me**. An original pose made from the brand description, the creator's vibe, experience, height and build, with a name, tip and reasons. Can be practised with live coaching and auto capture.
- New: end-to-end test suite (`tests/e2e_test.py`) and [test report](docs/10-test-report.md): 97/97 checks at the time
- Fix: generator now gives different poses for different vibes and levels

## 0.2.0 – 2026-12-12
- Shots: Save and Save all (iOS share sheet → Save to Files → iCloud Drive, or downloads on desktop), Delete
- Camera shots captured at camera resolution (up to 1440 px tall) with clear file names
- Shots survive storage limits by keeping as many recent ones as fit

## 0.1.0 – 2026-12-12 · Hackathon release
- Mirror home: clock, weather, calendar, brand-deal tracker
- Pose Coach: 5 product types × 5 poses, split and full-screen modes, demo / camera / photo input, live score and tips, auto capture
- Stylist: wardrobe, outfit builder around a featured product, grooming checklist
- Shots gallery
- NABC, pitch deck, market and business analysis, charts
