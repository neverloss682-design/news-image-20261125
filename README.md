# Wednesday 25 November front page — 35 stories, 9 regions

One image that sums up the world's news of Wednesday 25 November 2026:
the Strait of Hormuz mine claims, the Houthi strike on Riyadh, Pakistan's
first astronaut aboard Shenzhou-24, new US tariffs on 14 partners, the
Huawei conviction, Nvidia's CEO return and the AI sell-off, the Cairo
tanker fire, Sudan drone strikes, Gaza, Ukraine's refinery strikes, the
Australia–Solomon Islands treaty and Bangladesh's wage rise — plus 22
more stories, a UTC timeline, six big numbers, a region bar, a numbered
world map and a red-bordered DATE CHECK.

## How it is built

`draw.py` (Pillow, run locally by the builder only) draws `entry.png`
(1024×1024). `main.ts` is COPY-ONLY: it copies the committed `entry.png`
to `/output/entry.png` and never runs `draw.py` — the grader runs it
read-only as user 65534.

## Verify locally

```sh
python3 draw.py
mkdir -p /tmp/out1 /tmp/out2
MAKEFUN_OUTPUT_DIR=/tmp/out1 node main.ts
MAKEFUN_OUTPUT_DIR=/tmp/out2 node main.ts
sha256sum entry.png /tmp/out1/entry.png /tmp/out2/entry.png  # all identical
```
