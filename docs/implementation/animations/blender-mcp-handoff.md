# Blender implementation plan: recipe steps on the GPU PC

## Decision to make

Can a small set of stylized 3D scenes prevent bad proportions, collisions and hidden actions with fewer manual corrections than [improved SVG](https://github.com/wiktor-jedski/obiad/blob/task-svg-animations/docs/implementation/animations/svg-geometry-handoff.md)? Test on existing recipes. Do not migrate the catalog or commission new recipes.

The [animation guide](recipe-animation-guide.md) requires code-drawn SVG, not video. This plan is for an isolated experiment only. Keep the production viewer, release inputs and `animation_path` values unchanged. Adoption requires a separate decision and a guide change. Keep the [approved review rules](references/README.md), no hands, floating utensils, existing captions and manual step selection. Preserve the [ledger](meal-review-ledger.xlsx). Historical findings are test cases, not proof of a current defect.

## Establish the baseline

The SVG animations already had a review and repair pass. Many defects were fixed. The owner then found additional failures and stopped partway through a second review. **Column F of the Meals sheet contains that partial follow-up**, not column D, which has the same `feedback` header. A blank F cell is not a pass. Do not treat columns D–E or reference images as the current defect list.

Start with F: **19/4** (knife), **19/6** (depth), **19/11 and 19/13** (covered dish in the oven), **377/5** (knife) and **3/14** (still open at follow-up). **113/3** is an additional stress test, not an owner-reported failure. For each case record the report separately from the current SVG playback and the Blender result. If the current SVG already works, require parity. Do not credit Blender with fixing a historical defect. The implementer collects this evidence; the owner need not repeat the search.

## Set up the second PC

1. Use the PC with the better GPU. Copy or check out matching revisions of the application **and** the `data/` catalog, including the meal JSON and SVG sources. Record both revisions. Check the current step captions against the cases below. Bring the baseline captures if the SVG work runs elsewhere.
2. Run Blender, its MCP integration and the agent on that PC. Keep the Blender connection local. Check the available MCP tools rather than assuming a tool name or port. In a new project, verify that the agent can inspect the scene, run a small `bpy` script, save a copy and retrieve a rendered frame. Do not modify an existing artist project. Record Blender, MCP, renderer, GPU and driver versions. Verify that a test render uses the intended GPU.
3. Use MCP to build and inspect the scene. Save the reusable assets, operation scripts, camera presets, validation settings and render commands outside the production catalog. Use project-relative paths and fixed seeds. Rebuild and render one case from a fresh Blender session without relying on MCP chat history or manual viewport edits. Do not commit render caches or generated media.
4. Start the app with `scripts/start.py` from the repository root using the full catalog. Check `/meals/19`, `/meals/280`, `/meals/377`, `/meals/113` and `/meals/3`. Capture the selected SVG steps before editing. Use a local-only comparison on the same meal pages, not a separate review page. Test the final encoded output, not only Blender's viewport.

## Cases and order

Use `meal/step` numbering. Start with the listed steps, not five complete conversions. Read the entire recipe for input and output states. For an isolated step, reconstruct the preceding state; do not insert an extra recipe action.

| Case | What to build and what can fail |
| --- | --- |
| [280 — Mushroom soup with buckwheat](../../../data/meals/280-mushroom-soup-with-buckwheat.json) | Approved control. Start with **280/2** (mushroom slices) and **280/9** (water just covers the ingredients). Use **280/1** (chop garlic and onion) and **280/17** (serve hot) to check a second board action and a bowl result. Do not turn chopping into peeling or invent a liquid quantity. |
| [19 — Roasted pork ribs with onion](../../../data/meals/19-roasted-pork-ribs-with-onion.json) | Owner-reported problem meal. **19/4:** halve the peeled onions and show half-moons. Judge the silhouette against both board and food. **19/6:** brown both sides in batches. Track individual portions at pickup, turn and set-down. **19/11 and 19/13:** fit the covered dish on the rack and close the door. Preserve the layer swap from step 12 and distinguish about 1½ h from about 2½ h **total**. Check the final tenderness demonstration. Compare with the [existing scenes](../../../data/animations/RoastedPorkRibsWithOnion.svelte). |
| [377 — Snert](../../../data/meals/377-snert-dutch-split-pea-soup.json) | **377/5:** slice both carrots and leek. Reserve this case until the board operation is fixed. Reuse the tool, layout and motion from 280/2 with different ingredient geometry. Record any custom scale, camera or timing adjustment as a reuse cost. |
| **Additional case 1:** [113 — Shopska salad](../../../data/meals/113-shopska-salad.json) | **113/3:** combine the prepared vegetables in a bowl. Use the cucumber and onion slices and tomato and pepper pieces from steps 1–2. Check the settled arrangement in step 4. A collision-free pile can still hide every recognizable piece. Test whether a higher view shows depth without flattening, shrinking or losing food. |
| **Additional case 2:** [3 — Cabbage kimchi](../../../data/meals/3-cabbage-kimchi.json) | **3/14:** start with the stuffed quarter from step 13. Fold it in half and wrap two of its own outer leaves around it. Compare the result with step 15. Test controlled bends or shape keys, not a full cloth simulation. Watch for new leaves appearing, self-intersection, visible stretching, hidden filling and an unclear hand-free fold. This tests where rigid geometry stops helping. |

Build one board and one vessel case first. Test 19/4 and 113/3 early, before polishing materials. If the objects are still unreadable, compare views before adding assets. Keep the two additional cases separate in the verdict: a failure with flexible leaves need not rule out 3D for rigid objects.

## Scene construction

- Use one consistent unit scale. Approve the tool, ingredient and vessel dimensions together. Lock rigid dimensions, including parent transforms. Position the scene with named contact points and resting surfaces. Do not resize a single asset to get through an opening. Keep object identities across pickup, transfer, release and the next step.
- Use simple shapes, flat colors, soft contact shadows and strong silhouettes on the viewer's dark background. Use the existing visual language. Avoid glossy reflections, motion blur and decorative props. Check thin features after compression.
- Script the operation once. Drive contacts, separation and the visible result from the same timeline. Use prepared pieces for rigid cuts. Keep the remaining food at its original scale. Use explicit motion for carried items, not uncontrolled rigid-body motion.
- For 280/9 use a level surface, a procedural stream at the low lip and a linked fill level. Stop when the food is covered. No full fluid simulation. Keep labels and static recipe targets in the frontend so they remain readable and testable.

## Validate geometry and visibility separately

**Geometry.** Define the bowl wall and base as a closed solid with an open route into the cavity. Keep the interior, rim opening and support surface as distinct regions. A convex hull over the entire bowl would close the opening and reject valid placements.

1. At each output frame evaluate the scene after parenting, animation, constraints and modifiers. Transform meshes to the same world coordinates. Use bounding boxes to discard distant pairs only. For the remaining pairs, use a triangle BVH to find surface intersections. Also test containment against the wall solid or signed distances to the vessel profile. Surface tests alone can miss an object wholly inside a wall.
2. Allow resting contact within a documented tolerance tied to scene units. Reject penetration beyond it. Check the full piece, not just its origin. Track passage through the rim during transfer and support at rest. Reject a piece outside the vessel even if it never intersects the wall. Do not reject a valid pile solely because it rises above the rim. Use subframes or swept checks for fast movement across thin walls.
3. Limit intentional contacts to named pairs and phases. A working tool may meet food, a lid may touch its seat and a dish may rest on a rack. This does not permit a tool through a bowl wall or a lid through the oven roof. Check the door's entire path. For folded leaves distinguish surface contact from visible penetration. Flag uncertain soft-body cases for inspection.
4. Prove the checks with a valid transfer through the opening, contact at rest, a side-wall crossing between frames, a piece below the base, an outside resting piece and a covered dish that clips the oven. Report meal, step, frame, pair and reason. Save diagnostic frames. Do not label an unchecked pair as clear.

**Visibility.** Render an object mask with the scene and compare it with the same object rendered alone from the same camera. Check projected size, visible fraction, frame edges and the action's contact region. A correct mesh can project to a line. Treat these signals as review flags, not proof that the action reads well.

Start with fixed orthographic views: oblique for the board and elevated for the bowl or pan. Render **19/6 and 113/3** from both views with identical geometry and timing. If neither shows the action, test one short camera change before contact. Hold the view during contact and release. Compare at phone width with the caption covered. Prefer the simplest view that makes the movement and result clear, even if it looks less natural.

## Playback and decision

- Match [RecipeAnimation](../../../frontend/src/lib/components/RecipeAnimation.svelte): 8:5 frame, 4.2 s action, 1 s hold, 450 ms fade out and 450 ms fade in. Reset only while hidden. Keep the hold and fades in the viewer. Start with silent 640 × 400 at 25 fps (105 frames). Export first and final stills for reduced motion. Compare MP4/H.264 and WebM/VP9 at comparable visual quality. Measure bytes; do not extrapolate from raw frames.
- In the isolated preview, load only the selected clip. Keep the SVG for steps outside the experiment. Check rapid step changes, arrows, list, captions, replay and reduced motion at 320 px and desktop. Verify that the previous step never flashes. The existing SVG text sampler cannot read text burned into video.
- Return reproducible sources and commands, a per-step comparison of encoded clips and SVG captures, validation failures, render time, encoded bytes, authoring and correction time, and any exceptions needed for reuse. Separate one-time asset work from the next use. Report what the reviewer could identify without the caption, then compare with the instruction.
- Recommend adoption only for operations that improve observed defects without new visibility failures or repeated per-recipe fixes. If results are mixed, name which operations should stay SVG. A successful pilot is not approval to publish. Before any release, agree on the media policy, complete the affected meals and follow the guide's full playback and owner review.
