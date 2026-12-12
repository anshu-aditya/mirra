# 6. Architecture

[← Back to README](../README.md)

## System overview

```mermaid
flowchart TB
    subgraph Mirror["Mirra Mirror (Raspberry Pi 5)"]
        CAM[Camera Module 3 Wide] --> POSE[MediaPipe Pose<br/>on-device]
        MIC[USB mic] --> VOICE[Voice commands]
        POSE --> COACH[Pose Coach<br/>angles · score · tips]
        COACH --> UI[Mirror UI<br/>display behind two-way mirror]
        STY[Stylist engine] --> UI
        INFO[Weather · calendar] --> UI
        LED[LED strips] -.lighting.- CAM
    end
    subgraph Phone["Companion app"]
        WARD[Wardrobe capture] --> STY
        GAL[Shots gallery] 
    end
    subgraph Cloud["Cloud (no camera images)"]
        SEARCH[Pose search + ranking]
        BRIEF[Brand Briefs]
    end
    SEARCH --> COACH
    BRIEF --> COACH
    COACH -->|photos| GAL
```

The **hackathon demo** in `app/` implements the Mirror UI, Pose Coach and Stylist as one web app. Pose search uses a built-in library of 25 poses (5 products × 5 poses) in place of the cloud search.

## Pose scoring

1. MediaPipe Pose returns 33 landmarks per frame. Mirra uses 12 of them: shoulders, elbows, wrists, hips, knees and ankles.
2. The view is mirrored, so the user's left is on the left of the screen.
3. For each limb segment an angle from vertical is computed, with the sign pointing away from the body:
   - upper arm (shoulder → elbow), forearm (elbow → wrist)
   - thigh (hip → knee), shin (knee → ankle)
   - torso lean (hip centre → shoulder centre)
4. Each angle is compared with the reference pose: `d = wrap(user − reference)`.
5. Weighted error: `E = Σ wᵢ·|dᵢ| / Σ wᵢ`. The weights are 1.4 for joints the product is about (legs for sneakers, arms for the others), 0.6–0.8 for the rest, and 0.8 for torso lean.
6. **Score = clamp(100 − 1.45·E, 0, 100).**
7. At a score of 85 or more for 0.7 s, a 3-2-1 countdown starts and the frame is captured.
8. Otherwise the joint with the largest weighted error becomes the tip, for example "Lift your right arm higher" or "Bend your left knee more".

## Pose generator (new poses from a brand brief)

1. **Read the brief.** Mood words in the brand description are counted into four moods: energetic (bold, urban, sport…), relaxed (cozy, calm, everyday…), luxury (premium, classic, minimal…) and playful (fun, bright, summer…). The creator's vibe adds extra weight to its mood.
2. **Product first.** Each product has must-have moves: sneakers are carried by the legs (side step, heel pop, wide stance), watches by the wrist (dial forward, wrist up), sunglasses by a hand at the frame, hoodies and jackets by the arms.
3. **Combine.** The pose uses the product's move, plus arm or leg moves that fit the mood, plus body lean and head tilt.
4. **Fit the person.** Experience scales the angles (beginners get softer, easier poses; pros get bigger ones). Height and build adjust the stance and lean.
5. **Brief details.** Words like "side" or "sole" change the move, for example lifting the heel to show the sole.
6. **Explain.** Every pose comes with a name, a tip and the reasons it was chosen. "Another idea" makes a new variation.

The result uses the same angle format as library poses, so live scoring, feedback and auto capture work on it unchanged. In the full product, an AI pose model trained on lookbook photos replaces these rules.

## Recreate a photo

1. **Input.** A screenshot from the phone, or a direct image link. Links to Instagram, Pinterest or TikTok posts are detected and the user is asked for a screenshot instead, because those sites block apps from reading their images. Any other link must allow cross-site reading (CORS), or a clear message explains why it can't be used.
2. **Pose.** MediaPipe Pose runs on the image, on the device. The photo is shown un-mirrored, so left and right are swapped to match what the user sees, and the same angles are computed as for library poses.
3. **Visibility.** If knees or ankles aren't clearly visible (a half-body photo), legs are left out of scoring and only the upper body is coached.
4. **Look.** Colours are sampled from the torso, thighs and feet regions found by the pose points (using the median, to ignore patterns and shadows), named (e.g. "beige"), and matched to the closest wardrobe items. Below 70% similarity, Mirra says what's missing.
5. **Practise.** The original photo becomes the reference panel (with its skeleton), and live scoring, tips and auto capture work as usual.

## Photo editor

- **Non-destructive.** The original photo is kept, and the edit is stored as a small set of numbers (brightness, contrast, saturation, warmth, fade, vignette). Reset brings back the original at any time.
- **Same result everywhere.** Filters are applied pixel by pixel in JavaScript (not CSS filters), so the preview, the gallery and the exported file look identical in Safari, Chrome and Firefox.
- **Presets** are named sets of the same six values: Warm, Cool, Vivid, B&W, Fade, Moody, Golden, Bright. Moving a slider turns a preset into a "Custom edit".
- **Export.** Save / Save all render the edit at full resolution before handing the file to the share sheet.

## Privacy

- Camera frames and photos used for Recreate are processed in the browser or on the Pi. They're never uploaded.
- Captured photos stay on the device until the user taps Save, which hands them to the system share sheet (e.g. iCloud Drive). Nothing is uploaded by Mirra.
- The cloud only receives text: product type, pose IDs, brief IDs.

## Tech stack (demo)

| Layer | Choice |
|---|---|
| UI | Plain HTML, CSS, JavaScript (one file, no build step) |
| Pose | `@mediapipe/pose` 0.5 (lite model, WebAssembly) |
| Rendering | Canvas 2D: mannequins, skeleton, score ring |
| Storage | `localStorage` for wardrobe and the last 8 shots; Save / Save all export photos via the iOS share sheet (Save to Files → iCloud Drive) or as downloads |
| Hosting | GitHub Pages (HTTPS, required for the camera) |
