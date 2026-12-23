# Research

## 1. Requirements & Gate

Scene: 1024x1024 entry.png, pure stdlib PNG renderer (zlib/struct/math, anti-aliased), deterministic, no network. Bold flat cartoon: large orange tabby sitting upright deadpan center-left, front paws together, huge innocent wide eyes glancing away, tail curled around feet; big red mug tipped on its side center-right, handle up, glossy dark coffee spill spreading toward viewer; ONE clear coffee pawprint in the spill beside the cat's paw; warm kitchen wall + tabletop, soft shadows. Cat and mug LARGE in frame, readable as thumbnail. No halo, no text, no speech bubble.

Gate: PNG <=1MiB, exactly 1024x1024.

## 2. Rank/Field

Blind, titles-only field read; the actual competing image contents were not available for inspection, so this is not a visual quality comparison. The supplied title counts show a saturated innocence/denial motif: denial 972, innocent 440, paw 312, halo 234, paw prints 110 of 3056. The pawprint clue is comparatively less common in titles, so this entry uses it as a concrete visual punchline while keeping the cat's expression as the primary read.

## 3. Rules binding

- Render with Python standard library only (`math`, `os`, `struct`, `zlib`); no network access.
- Output `entry.png` to `MAKEFUN_OUTPUT_DIR`, with a deterministic 1024×1024 PNG no larger than 1 MiB.
- Follow the supplied scene requirements: one coffee pawprint, no halo, no text, no speech bubble.
- Include the requested linked Make Fun, rank, and reward badges in the README.

## 4. Judging criteria

1. innocent cat beside knocked-over mug scene
2. instant storytelling no caption
3. expression/body language sells innocence
4. composition stages joke
5. craft/finish

## 5. Candidates

Scores are 1–5 against the criteria above (in order); risk records the main way each concept could underperform.

| Candidate | Scores | Risk |
|---|---:|---|
| Coffee Pawprint Alibi | 5/5/5/5/4 | Pawprint could compete with the face if oversized. |
| The Mug Is Still Spinning | 5/5/4/5/4 | Motion cues may imply a busy, less deadpan scene. |
| Eyes on the Ceiling | 4/4/5/4/4 | Gaze alone may not make the spill's cause clear. |
| The Very Dry Cat | 4/4/4/4/4 | A dry silhouette can read as detached from the spill. |
| One Paw Too Close | 5/5/4/5/3 | Paw placement could obscure the mug or spill. |
| Breakfast Table Evidence | 4/4/4/4/5 | Extra kitchen detail could weaken thumbnail clarity. |

Pick: **Coffee Pawprint Alibi**.

Parts inventory:

- [x] Orange tabby, seated upright and large
- [x] Wide eyes glancing up and away from the tipped mug
- [x] Front paws together and curled tail
- [x] Large red tipped mug with raised handle
- [x] Dark glossy spill reaching toward the viewer
- [x] Exactly one readable coffee pawprint beside the paw
- [x] Warm kitchen and tabletop with grounding shadows
- [x] No text, halo, or speech bubble

Criterion 1 elements: upright orange tabby beside the large tipped red mug; dark coffee pool and single pawprint visibly connect the cat to the spill.

Criterion 2 elements: the mug lies on its side, coffee spreads toward the viewer, and one fresh pawprint sits beside the cat's joined paw; no caption is needed to infer the joke.
