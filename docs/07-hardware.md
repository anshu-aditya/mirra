# 7. Hardware

[← Back to README](../README.md)

![BOM](../assets/charts/hardware-bom.svg)

## Build

```
 ┌───────────────────────────┐  ← Camera Module 3 Wide (120° diagonal FOV), top centre
 │▌                         ▐│  ← LED strips on both sides (even, soft light)
 │▌   two-way acrylic       ▐│
 │▌   mirror                ▐│
 │▌   ┌───────────────┐     ▐│
 │▌   │ 24" display   │     ▐│  ← UI shows through where pixels are bright
 │▌   │ behind mirror │     ▐│
 │▌   └───────────────┘     ▐│
 │▌                         ▐│
 └───────────────────────────┘
        Raspberry Pi 5 + USB mic + PSU on the back
```

## Bill of materials (single prototype)

| Part | Est. price (US$) | Note |
|---|--:|---|
| Raspberry Pi 5, 4 GB | 110 | Price after the 2026 memory-driven increases |
| 24" IPS display | 100 | Estimate, any thin monitor without a stand |
| Two-way acrylic mirror | 60 | Estimate, cut to size |
| Camera Module 3 Wide | 45 | 12 MP Sony IMX708, autofocus |
| Frame and mounting | 40 | Estimate |
| PSU, microSD, cables | 35 | Estimate |
| LED strips + driver | 20 | Estimate |
| USB microphone | 15 | Estimate |
| **Total** | **~425** | |

Raspberry Pi prices rose several times in 2025–2026 because of memory costs, so check current prices before ordering. A 4 GB board is enough because the lite pose model runs comfortably in that memory.

## Path to production

- Replace the Pi 5 board with a Compute Module 5 on a custom carrier board
- Buy panels and mirror glass in volume
- Target production cost: ≤ $357 for a $549 retail price (35% gross margin)
