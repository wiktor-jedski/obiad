# Redesign prototype

THROWAWAY prototype. It exists to compare three whole-site redesign directions
for `obiad` — search page, sources page, post-search results, and meal page.

The prototype is **not** production code and must not be merged into `master`.
It is preserved on the branch `prototype/redesign-candidates`.

## Running it

```
python scripts/start.py --catalog data/catalogs/catalog.json
```

Then open one of:

- `http://127.0.0.1:5173/?variant=A` — search page
- `http://127.0.0.1:5173/results?variant=A` — post-search results
- `http://127.0.0.1:5173/sources?variant=A` — sources page
- `http://127.0.0.1:5173/meals/1?variant=A` — meal page

Replace `A` with `B` or `C` to compare candidates. The floating bar at the
bottom switches candidates, and the Left/Right arrow keys do the same. The
candidate is kept in the `variant` query parameter, so every URL is shareable.

The prototype surface only mounts in development builds
(`import.meta.env.DEV` in `frontend/src/main.ts`). A production build serves the
normal application and contains no prototype markup.

## Candidates

| Key | Name    | Direction                                                            |
| --- | ------- | -------------------------------------------------------------------- |
| A   | Refined | Moderate redesign that keeps the current dark-green identity.        |
| B   | Paper   | Editorial light redesign: paper, serif, hairline rules.              |
| C   | Console | Dense keyboard-first operations console: mono, data table, commands. |

## Layout

```
variant.ts             candidate registry, URL helpers
labels.ts              prototype-only EN/PL labels
prototypeState.svelte.ts  shared searched-food and substitutes session
searchSession.svelte.ts   shared search field state
mealState.svelte.ts       shared meal recipe state
exampleState.svelte.ts    shared live example pair
PrototypeApp.svelte       query client provider
PrototypeRouter.svelte     routes and candidate switch
PrototypeSwitcher.svelte   floating candidate bar
PrototypeNav.svelte        shared navigation and language toggle
PrototypeImage.svelte      shared image with placeholder fallback
PrototypeNumberInput.svelte shared inline number editor
variants/a|b|c/           the three candidates, four screens each
```

## Notes

- The meal pages reuse the production `RecipeStepGuide` component unchanged, so
  the preparation animations are identical to production.
- The prototype talks to the live API: suggestions, substitutes, random example
  and recipe assets all come from the running backend.
- The selected food is kept in `sessionStorage` so a results reload keeps the
  same food.
