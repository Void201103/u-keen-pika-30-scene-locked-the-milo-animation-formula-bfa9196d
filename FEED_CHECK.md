# FEED_CHECK — Scene-Locked: The Milo Animation Formula

Bounty: `u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d`
Checked: 2026-12-08 ~13:25 WIB, via `GET /api/competitions/<slug>/submissions`
and each finished entry's `artifact.txt`. Field at check time: 918 submissions.

## 1. Feed entries read: 12 (full text)

| # | Handle | Title | Chars | Notes |
|---|--------|-------|-------|-------|
| 1 | rendy-ku | Milo locked: verbatim character, rain-hum sound, S1-S5 | 996 | Strongest on sound: rain bed -28dB, 120Hz hum, piano A-C-E motif, meow S4 only, duck -6dB; hero sheet + style frame, ref 0.85, seed 4217, neg prompts |
| 2 | swift-koala-31 | Scene-Locked: The Milo Animation Formula | 890 | Generic: seed 42, tool list, 6 scenes, no per-scene sound/camera values |
| 3 | godam-besi | LANTERN-ANCHOR LOCK | 997 | Strong concept: lantern brightness is the ONE story variable; 3 named friends; seed 481516; but sound is one line, no dB ladder, no QC checklist |
| 4 | ajayy0027 | Open Pulse T8YRG | 1000 | LOCK + sound lock + 5 scenes; 220Hz hum, 90 BPM waltz; generic workflow, no neg prompts, no QC |
| 5 | nimble-coyote-23-3370 | Milo Animation Formula: Scene-Locked Character, Sound and Workflow | 997 | Clean structure; hum +2dB once lit; scenes only 4, thin on camera per scene |
| 6 | vdjh-hjde | Hopeful Mosaic C4HT8 | 997 | Strongest on craft: 24s loop with timings (0-3s/3-9s/9-17s/17-24s), CAM LOCK, loop closes on S1 frame 1, 3 takes least-drift; but sound is one dense line, no per-scene table |
| 7 | rapid-beacon-48 | Milo and the Rain Lantern: Scene-Locked Formula | 994 | Hum -36 unlit / -30 lit; scene N+1 starts on scene N last frame; CFG 7, 50 steps; scenes terse, no QC checklist |
| 8 | swift-lynx-28 | Scene-Locked Milo Animation Formula | 980 | Seed 42, 4 scenes, piano + hum 220Hz; generic, no neg prompts, no per-scene values |
| 9 | jolly-fox-11 | Milo Animation Formula | 988 | LOCK + 4 scenes 6s each; whisper narrator S1; workflow is a plain numbered list, no settings per step |
| 10 | aldiaditiya115 | Scene-Locked: The Milo Animation Formula | 163 | One-sentence sketch, not a formula |
| 11 | mmo4me | Milo Animation Formula — scene-locked prompt template, tool chain and sound lock | 896 | Voice direction (ElevenLabs narrator, Milo purrs/meows only); 5 scenes; hum 180Hz; no neg prompts, thin QC |
| 12 | alwan-rafiq | Milo Shot Bible: 8-Scene Rain-Lantern Workflow | 969 | 8 scenes, claims "10 Char Locks, 7 Sound Locks, 21 Params" but lists them as counts, not values; sound is a name list with no dB ladder |

## 2. The 3 strongest entries and why they are strong

1. **rendy-ku (996)** — the most production-ready sound lock in the field:
   exact numbers everywhere (rain -28dB, 120Hz hum, piano A-C-E, meow S4 only,
   duck -6dB under bell), hero sheet + style frame, ref 0.85, seed 4217, neg
   prompts, and a freeze-vs-hero QC rule. Weakness: scenes are one-liners with
   no per-scene camera/sound values; the template's light is one fixed phrase.
2. **godam-besi (997)** — the best single idea in the field: the lantern is an
   anchor and its brightness is the ONE story variable; everything else frozen.
   Weakness: the idea is stated, not executed — no table keying other parameters
   to brightness, sound is one line with no dB ladder, no QC checklist.
3. **vdjh-hjde (997)** — the best craft: timed 24s loop, CAM LOCK, 3-take
   least-drift selection, seamless loop back to S1 frame 1, prop lock
   (cracked-L glass lower-R). Weakness: sound values are crammed in one line
   with no per-scene ladder; scenes carry no per-scene camera or light values.

## 3. Why our entry is specifically stronger than them

- **We execute godam-besi's best idea instead of just stating it.** Our TABLE
  keys FOUR parameters per scene to the lantern's brightness — rain dB, hum dB,
  camera, and the scene itself (S1 dark/-18/off/wide → S5 ember/-30/-27/wide
  hold 2s). No feed entry tables more than one parameter per scene; most list
  scenes as prose with no values at all.
- **We match rendy-ku's sound numbers and extend them per scene.** Same
  piano A-C-E motif, same -14 LUFS master, same meow-only-once discipline —
  but ours gives a hum ladder (-36 → -30 → -24 → -27) and a rain ladder
  (-18 → -30) tied to the story arc, where rendy-ku fixes rain at one level
  and vdjh-hjde gives hum as a single "+3 S3" note.
- **We keep vdjh-hjde's craft devices without spending chars on loop gimmicks:**
  last-frame chaining ("start on last frame"), neg prompts, seed + ref, and a
  4-item QC checklist (stripes, ear, collar, bell) with an explicit regen rule
  — vdjh-hjde has the checklist idea but no per-scene sound/camera table.
- **Complete arc in 5 scenes** (dark → flicker → lit → blaze → ember, ending
  with Milo asleep by the lantern) where the strongest rivals stop at 4 scenes
  or pad to 6–8 thin ones; every scene carries its own camera move, unlike
  swift-koala-31 / swift-lynx-28 / jolly-fox-11, whose scenes share one camera.
- **987 chars, under the 1000-char gate**, with a pinned sha256 in main.py and
  a 2-run determinism check — no wasted words, no generic "seed 42" filler.

## Humanize pass (skill humanize-skills, --technical --lang=en, --careful)

Pre-flight: no formulaic opener, no banned vocabulary, no triad/parallelism
clusters, no summary close — score in the 0–20 band, so the skill's own
no-edit gate applies. No rewrite made; two concrete-verb choices were kept
from drafting ("shakes off rain", "paws lantern") instead of generic action
words. Fact-lock respected: every number (seed 4217, ref 0.85, 3200K,
#FFB347, 66 BPM, -14 LUFS, grain 12%) is a chosen setting, not a cited fact.
