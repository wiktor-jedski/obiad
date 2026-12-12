# Blender recipe steps | review copy

[Play all 11 Blender renders](http://127.0.0.1:5188/__blender/pilot.mp4) · [Local MP4](out/pilot.mp4) · [Measurements](out/results.csv)

The 46.2 s reel contains the Cycles renders only. Each chapter contains one complete action. The reel has no baked labels, hold or fade. In the meal viewer, select the step to see the caption and time target.

**Decision:** Test the oven and batch transfers with the owner. The cover now fits behind the closed door. The portions keep the correct depth order in the pan. Neither operation needed a second asset scale. Keep the existing format for the other operations for now. This trial does not show a general reduction in manual corrections. The flexible wrap needs a separate decision. Do not publish from this test.

## Shots

The step links open the rendered versions on the local meal pages. Use `webm` instead of `mp4` to change the codec. The observations below are from the original pilot, not owner sign-off.

| Start (s) | Meal/step | Meals, column F | Current drawing, before this experiment | New Blender animation |
|---:|---|---|---|---|
| 0 | [280/1](http://127.0.0.1:5188/meals/280?step=1&blender=mp4) | Blank | Onion then garlic, two distinct piles. | Purple onion and two pale cloves separate into small pieces. No peeling. The cut pieces spread in regular rows. The original shows the piles more clearly. |
| 4.2 | [280/2](http://127.0.0.1:5188/meals/280?step=2&blender=mp4) | Blank | Broad blade, two caps to four recognizable slices. | Two caps separate into fans. Pale cut faces and stems read well. More cuts, no demonstrated defect to fix. |
| 8.4 | [280/9](http://127.0.0.1:5188/meals/280?step=9&blender=mp4) | Blank | Low-lip stream, ingredients disappear except a leaf. | A jug empties and the level rises. Food remains faintly visible through the stock. Surface 2.19 cm, highest food 2.043 cm. Covered, but less obvious than opaque soup. No amount specified. |
| 12.6 | [280/17](http://127.0.0.1:5188/meals/280?step=17&blender=mp4) | Blank | Ladle fills one steaming bowl. | The steel cup stays empty until the rim goes under. It comes up full of soup with a mushroom and pours into a steaming bowl. Fine garnish emerges in the broth; it is not tracked in the stream. Parity for hot service. |
| 16.8 | [19/4](http://127.0.0.1:5188/meals/19?step=4&blender=mp4) | Knife | At 1.8 s the blade looks like a spike. Halves and four rows of half-moons are present. | The wide blade halves both peeled onions, then cuts the halves. The rings identify the faces. The onions hide part of the edge during contact. Tool proportions improve, but the synchronized cuts look mechanical. |
| 21 | [19/6](http://127.0.0.1:5188/meals/19?step=6&blender=mp4&view=high) | Depth | Pickup overlaps at 0.4 s. At 1.6 s a resting portion draws over a carried portion. Batches and browning otherwise clear. | Two pairs travel left to right. Each pair turns, changes color on both sides and lands on the right platter. High view shows the tongs and bones. Crispness and minutes need the text. No burner graphic. |
| 25.2 | [19/11](http://127.0.0.1:5188/meals/19?step=11&blender=mp4) | Covered dish fit | Knob overlaps controls and stays above the door even as the dish shrinks. | The lid seats, the dish slides onto the rack and the door closes. The knob stays below the roof. Viewer: 180°C, about 1½ h. |
| 29.4 | [19/13](http://127.0.0.1:5188/meals/19?step=13&blender=mp4) | Covered dish fit | Same overlap. Layer swap, total time and fork pull already present. | After the step 12 swap, A/C replace B/D on top. Cover, roast and open. A fork lifts a piece and exposes the bone. The top portions look similar, so their identities are hard to infer. Viewer: about 2½ h **total**, not an additional interval. |
| 33.6 | [377/5](http://127.0.0.1:5188/meals/377?step=5&blender=mp4) | Wrong knife | At 1.1 s the blade is shorter than the carrot is wide. Carrots and leek become rounds. | Two orange roots and one green leek separate into round slices. The blade spans the food. Rows still overlap. Same board, blade, camera and stroke routine as 280/2; changed the lanes, radius, release spacing and timing. |
| 37.8 | [113/3](http://127.0.0.1:5188/meals/113?step=3&blender=mp4&view=high) | Blank; extra test | Four vegetables fall from a tilted bowl. The shallow pile matches step 4. | Cucumber and red onion join tomato and pepper in a partly filled bowl. Four types remain visible before the cheese in step 4. More depth, but the source is off screen. This is not a clear gain. |
| 42 | [3/14](http://127.0.0.1:5188/meals/3?step=14&blender=mp4) | Still open | Center curl and two successive wraps already present. The diagonal wrap leaves an open side. Step 15 reuses it. | A stuffed quarter folds at the middle. Two attached leaves turn over it in sequence. Green covers the top; filling remains visible at the end. Tighter bundle than step 15, not a missing-action fix. Check the back wrap with the owner. |

`clip.mp4.png` and `clip.webm.png` sample each encode every eight frames. `out/review/<shot>/` contains the Chromium captures. The 320 px viewport gives about 204 × 128 px for the action.

## Cost and output

Silent, 640 × 400, 25 fps, 105 frames and 4.2 s per action. H.264 CRF 17, VP9 CRF 23, both 4:2:0. Times measure rendering, not scene setup or encoding. The two alternate views are not in the reel.

| Shot | Render s | H.264 bytes | VP9 bytes | Mask flags / probes |
|---|---:|---:|---:|---:|
| 280/1 | 21.96 | 320744 | 220800 | 1/4 |
| 280/2 | 19.27 | 288140 | 193240 | 0/4 |
| 280/9 | 14.79 | 232097 | 195177 | 0/3 |
| 280/17 | 22.01 | 251499 | 196492 | 1/3 |
| 19/4 | 34.12 | 349393 | 244667 | 2/4 |
| 19/6 high | 56.63 | 274870 | 218856 | 0/6 |
| 19/11 | 64.96 | 288394 | 239896 | 0/4 |
| 19/13 | 63.79 | 380789 | 295573 | 0/4 |
| 377/5 | 30.30 | 337297 | 231514 | 1/4 |
| 113/3 high | 54.61 | 315232 | 263575 | 2/4 |
| 3/14 | 20.52 | 456769 | 347100 | 1/4 |
| [19/6 oblique](http://127.0.0.1:5188/meals/19?step=6&blender=mp4) | 53.99 | 251988 | 200610 | 0/6 |
| [113/3 oblique](http://127.0.0.1:5188/meals/113?step=3&blender=mp4) | 54.74 | 232620 | 171101 | 2/4 |

The selected shots took 402.96 s to render. Their individual files total 3,495,224 bytes in MP4 and 2,646,890 in WebM (24.3% less). The chaptered MP4 is 3,489,194 bytes after remuxing. The two extra views bring render time to 511.69 s. `out/results.csv` gives scene build times and per-shot SSIM against the rendered frames converted to 4:2:0. Lowest scores: H.264 0.9927 and VP9 0.9919 on kimchi. Both keep the small fork, leek rings and leaf veins. The visual limits below occur with both codecs. SSIM does not measure comprehension.

Approximate authoring times in minutes, excluding the full renders. Work ran in parallel. Do not add these as elapsed time.

| Work | Initial or reusable | Next use | Corrections and review |
|---|---:|---:|---:|
| Studio, scale, camera, GPU setup | 3 | Same driver for all | 1 |
| Board and mushroom cuts | 3 | About 1 each for the other rigid cuts | About 5: tip slices toward camera, separate dice, adjust support and timing |
| Pot, jug and water | 4 | 2 for serving | 6: stream, garnish, ladle clearance |
| Reusable portions, pan and oven | 7 including first two operations | 19/13 reuses 19/11; fork included in estimate | 4.5: tongs, timer space, glass, bone |
| Salad | 1.5 | Same pile for second view | 2: replace columns with collision-tested landings |
| Flexible cabbage | 5 | No second recipe | 3.5: leaf bends and framing |
| Browser and capture | 6 | Shared across all steps | About 5 plus hold-frame diagnosis |
| Geometry and mask checks | About 6 | Shared checks with named contact exceptions | Control and per-scene corrections above |

## Checks and limits

- One Blender unit is 1 cm. The board is 38 × 26 cm. Tool length is 32.81 cm; blade length 20.34 cm, height 5.35 cm. No scale keyframes. 377/5 uses eight strokes 12 frames apart instead of five 17 frames apart. A shorter release distance initially made the rounds look uncut. The final motion fans them out. The same geometry does not remove all layout work.
- `validation/geometry.py` checks evaluated world meshes, world scale, bounds, triangle BVHs, containment, vessel profiles, swept rim crossings and specified supports. Contact tolerance: 0.05 cm. Select half-frames for fast transfers. The open bowl is not a convex hull. A pile can extend above the lip.
- Seven controls: valid entry, base contact, between-frame wall crossing, below base, outside at rest, lid through roof and a piece wholly in the wall. The first two passed; the other five were detected. Early checks confused flush contact with penetration and missed a shallow roof crossing. Triangle plane tests and point containment corrected these cases. `out/controls/checks.json` and `01.png` through `07.png` give the pair, frame, result and view. Each shot has `geometry.json` with exclusions and any failures.
- The blade can meet food during low strokes, not the board. Tongs track A/B then C/D. Pickup frames 3/57, turn 25/79, second rest 32/86, platter 46/100. The fork contacts the morsel at the pull. The rack is at 11 cm, lid seat at 9.65 cm above the dish base, covered top 25.41 cm and roof 32.25 cm. Clearance: 6.84 cm. The door path was checked, not just the end state.
- Parts of the same assembly, liquids and soft details are not independent rigid pairs. The stream and level are procedural. The five main leaf surfaces have inter-leaf checks; the filling, ribs of the leaves and internal soft contacts do not have full self-collision coverage. Sampled neutral-length drift was at most 0.003 cm. Fold frames 7–42, back leaf 43–71, front leaf 71–101. Framing follows the final lift during 79–98. These checks do not prove all soft contacts are clear.
- `validation/visibility.py` renders each subject alone and in context at 320 × 200 with the shot camera. Thresholds: under 30 visible pixels, under 40% visible, under 15% in the lower quarter or contact with a frame edge. See `out/<shot>/masks/visibility.json` and the paired images. These are review prompts, not geometric errors.
- 19/4: 24.7% of the blade visible at frame 10 and 10.4% of its edge at 48. The broad blade reads on approach. 280/1: 37% of the edge visible at 34. 377/5: only 1.7% of a middle ring's lower area visible at 105. 280/17: the full ladle hides its cup interior at 34 (16.8% visible). 3/14: 38.7% of the back wrap at 60. The front wrap ends at 82.4%.
- Identical timing and geometry in both pan and salad views. For 19/6, portion A visibility at pickup, turn and set-down increases from 88.1/76.8/88.7% to 92.0/80.8/92.1%. For 113/3, a final onion slice increases from 34.8% to 66.5% but its lower area stays hidden. A cucumber rind at 70 decreases from 27.6% to 12%; the flesh and other pieces cover the rind. The high view shows the four ingredients better, the low view shows the bowl depth better.
- The original browser review used the removed drawings. The preview links do not work without that viewer. Check the Blender renders directly. Keep the 1 s hold, 450 ms fades and reset outside the clips.

## Rebuild

Read the [agent rules](../../docs/implementation/animations/blender-agent-rules.md). Search `assets/` for the object and its contact points, `operations/` for motion, and `effects/` for changes in appearance. Share primitives, materials, transforms and camera settings in `core/`. Add only the step selection, operation parameters and review probes to `recipes/`. Use `recipes/mushroom_soup.py` as the complete example.

Blender 5.3.0 `02f0899d78e3`, Blender Lab MCP 1.0.0, NVIDIA GeForce RTX 2070 SUPER 8 GB, driver 620.85.02. Cycles OptiX, 12 samples, seed 280, no motion blur. The interactive bridge was unavailable. The background MCP tool inspected an empty project, ran `bpy`, saved a copy and rendered on the GPU. A separate fresh build of 280/2 frame 32 had normalized RMSE 0.000305 against the batch frame. GPU rendering is not bit-exact. No open Blender project or saved preferences were used.

Use Blender with NumPy and Pillow, FFmpeg, ffprobe and Python 3. Each shot starts from factory settings. The commands below rebuild all shots, check geometry and visibility, then assemble the pilot and a complete meal. To select one action, append its ID to `./render.sh` and to the validation command after `--`. Use `19-6-high` for an alternate view.

```sh
cd experiments/blender
./render.sh
blender -b --factory-startup --python-exit-code 1 -P validation/check.py -- --controls
python -m rendering.finish
python -m rendering.finish --recipe 280
```

Keep approved frames separate. For a fast comparison, set `OBIAD_BLENDER_OUT=out/trial` for both commands. Use an unused output path. `--reference` compares directly with the approved PNGs and reports normalized RMSE above 0.005.

```sh
export OBIAD_BLENDER_OUT=out/trial
blender -b --factory-startup --python-exit-code 1 -P model.py -- 280-17 --frames 1,12,21,34,61,105 --reference out
blender -b --factory-startup --python-exit-code 1 -P validation/check.py -- 280-17
```

Each shot folder contains the editable `model.blend`. A full render includes the video files and stills `0001.png` and `0105.png`. Keep generated files under `out/`.
