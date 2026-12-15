# Mandatory rules for agents

1. **Search before creating.** Inspect the asset and operation catalog first.
2. **Reuse existing assets without modification** when they satisfy the requirement.
3. **Parameterize existing assets** when a legitimate variation is needed.
4. **Create new assets only when existing assets cannot represent the required object.**
5. **Create new reusable assets in the shared library**, never inside recipe scripts.
6. **Reuse motion as well as geometry.** Pouring oil and pouring water should share the same underlying operation.
7. **Never change an asset's proportions to fix a scene layout.** Adjust placement or camera instead.
8. **Fix defects at their source.** A defective knife is a library defect, not a recipe defect.
9. **Validate all affected consumers** when changing a shared asset.
10. **Preserve approved animations** through reference renders and visual regression checks.
11. **Coordinate asset ownership between subagents.** Two agents must not independently implement the same missing utensil.

## Avoid

- **TIMER-1:** Obscured or unreadable time values and units at phone width.
- **TIMER-2:** `′` or `'` instead of `min`.
- **TIMER-3:** Missing stated durations or invented times.
- **TIMER-4:** Countdowns, elapsed time or changing temperatures instead of static targets.
- **CUT-1:** Moving the board during a cut.
- **CUT-2:** Cutting with the spine, pushing straight down to slice or separating food before blade contact. For slicing, draw the edge toward the handle.
- **POUR-1:** A tilted liquid surface, a stream detached from the low lip or a source that stays full as the receiving vessel fills.
- **POUR-2:** Loose pieces overtaking one another or turning back under the plate. Pieces nearest the low lip leave first.
- **POUR-3:** Steering airborne toppings. Move the source to spread them.
- **STAGE-1:** Idle props that crowd or hide the action.
- **TOOL-DEPTH-1:** Incorrect depth during pickup, transfer or release. Keep tools intact and distinguish resting food from carried food.
- **LADLE-1:** Food entering a ladle through the cup wall or bottom. Move every layer around the cup, including loose grains. Keep the cup empty until the entire rim is below the surface. For pressing, keep the rim above the liquid and the cup empty.
- **FOOD-1:** Food off the board, outside the vessel or stuck on the rim after transfer.
- **FRAME-1:** Cropping working tools, handles or cloths while in use.
- **COVER-1:** Gaps under a closed lid or a fully closed lid when the recipe says to leave it ajar.
- **SCALE-1:** Changing tool size between cuts.
- **PAN-1:** Resting a hot pan on two narrow planks.
- **PAN-2:** Leaving the pan base over the burner when the recipe says to set the pan aside.
- **COOL-1:** Adding an ice bath unless the recipe calls for one.
- **TEAR-1:** Using miniature tongs to tear food.
- **GINGER-1:** Showing unpeeled ginger at the grater.
- **WASH-1:** Washing vegetables on or over the cutting board.
- **ICON-1:** Decorative icons that label ingredients.
- Replacing a shared timer or omitting its standard label.
- Fixing one defect while breaking another part of the step, transition or final pose.
