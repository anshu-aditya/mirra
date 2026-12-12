# Changelog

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
