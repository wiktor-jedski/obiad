#### 1. Visual Identity

| Role             | Hex Code  | Usage                                                                            |
| :--------------- | :-------- | :------------------------------------------------------------------------------- |
| **Background**   | `#0A0F0A` | **Deep Obsidian Green** - The primary app background.                            |
| **Surface**      | `#161D16` | **Elevated Green-Gray** - For cards, search bars, and sections.                  |
| **Primary**      | `#4ADE80` | **Vibrant Mint** - High-visibility green for buttons and active states.          |
| **Secondary**    | `#86EFAC` | **Soft Sage** - Secondary actions and borders.                                   |
| **Accent**        | `#FFB86C` | **Soft Amber** - Highlighted states and high-emphasis actions.                   |
| **Error**         | `#F87171` | **Muted Red** - Validation and request errors.                                   |
| **Text-Primary**  | `#F3F4F6` | **Off-White** - Primary headings and body text.                                  |
| **Text-Muted**   | `#9CA3AF` | **Cool Gray** - For descriptions, labels, and metadata.                          |
| **Text-On-Bright** | `#0A0F0A` | **Deep Obsidian Green** - Text on Primary and Accent controls.                   |

#### 2. Typography

| Element         | Font Family        | Size / Weight |
| :-------------- | :----------------- | :------------ |
| **Headings**    | Inter / Sans-Serif | Bold (700)    |
| **Body**        | Inter / Sans-Serif | Regular (400) |
| **Data/Labels** | Roboto Mono        | Medium (500)  |
| **Results nutrition** | Locally bundled Source Serif 4 / Serif | Regular (400); focused editor bold |

#### 3. Tech Stack Integration

This project uses **Svelte 5** with **Tailwind CSS**. Use Tailwind utility classes and extend the theme with the color palette above.

**Tailwind Theme Extension (tailwind.config.js):**

```javascript
theme: {
  extend: {
    colors: {
      // Dark mode
      'dark-background': '#0A0F0A',
      'dark-surface': '#161D16',
      'dark-primary': '#4ADE80',
      'dark-secondary': '#86EFAC',
      'dark-accent': '#FFB86C',
      'dark-error': '#F87171',
      'dark-text-primary': '#F3F4F6',
      'dark-text-muted': '#9CA3AF',
      'dark-text-on-bright': '#0A0F0A',
    },
    fontFamily: {
      sans: ['Inter', 'sans-serif'],
      mono: ['Roboto Mono', 'monospace'],
    },
  },
}
```

#### 4. Global Layout Patterns

The page uses one centered primary content column with a maximum width of `1280px`.

Keep controls and adjacent content in position when data changes. Reserve space for nutrition errors and the recipe scaling note. Show macro search errors below the Search button. Do not reserve space inside the macro search card. Food titles can wrap. The search panel, landing dialogue, numeric editor widths, pagination and responsive layout can change size by design.

Show ingredient estimates in opaque notes inside the viewport. A note must not move nearby content. Support touch, pointer and keyboard use. Dismiss the note on an outside tap or Escape.

On Search and Sources, place the `obiad` wordmark disclosure at the top left and the matching Interface Language disclosure at the top right. Each summary shows a chevron and has a visible keyboard focus state. Keep the language summary compact (EN or PL); use English and Polski in the open panel.

On `/sources`, stack Foods/Składniki above Recipes/Przepisy at every viewport width. Give each source its own list item and underlined link. In a production release, allow the full linked commit ID to wrap rather than truncating it. Neither page uses a footer.

- **Mobile:** `320–639px`, one results card column; square image above details.
- **Tablet:** `640–1023px`, one results card column; image left at 38% width.
- **Desktop:** `≥1024px`, one results card column; image left at 38% width.
- **Results list:** Centered, maximum `920px`; selected food and substitutes share `28px` rounded cards. Center section headings. Use no per-card rank labels or decorative slogans.
- **Results type:** Inter names and Source Serif 4 nutrition. Names and summaries use `18px` below desktop. Desktop names use `30px`, summaries `24px`, and bottom-aligned macros `18px`. Show quantity/unit, a separator, and kcal; place the substitute similarity percentage at the right with a localized accessible name.
- **Empty state:** the search control uses the prominent center position.
- **Mobile search:** While the focused field contains a nonblank draft, place it below the header and hide the landing dialogue. Clearing the field or leaving it restores the empty-state layout.
- **Result state:** the search control is near the top, with result cards below it.
- **Meal page:** Link each meal name on the selected card and substitution cards when a recipe is available. Keep the rest of the card unchanged. The link opens `/meals/{id}` in the same tab. Back returns to the previous search position.
- **Recipe quantities:** Start with the full recipe. An edit to quantity, calories, or a macro scales the measured ingredient amounts together. List unweighed ingredients after measured ingredients. Keep labels such as “to taste”, “for frying”, and “optional” in the selected language without scaling them. Keep the preparation steps unchanged under “Recipe” or “Przepis”. When scaled, explain that the ingredient list shows the scaled amounts and the steps show the original amounts. Reload restores the full recipe.
- **Recipe viewer:** Center the step counter above the dark gray window and the instruction below it. Use the Recipe heading style for the counter. Reserve three lines for the instruction. Scroll longer instructions inside this space and start each step at the top. The arrows and numbered list select the same step. Use color and background, not bold text, to mark the selected row. See the [recipe animation guide](../implementation/animations/recipe-animation-guide.md) for playback and review rules.

For local use, export the current catalog first (`cd data && uv run obiad-data export-catalog --output catalogs/catalog.json`). From the application root, run `scripts/start.py`. Use `--catalog PATH` to select another file. If the file is missing, the launcher warns and uses test foods without recipe links.

#### 5. Component Standards (Svelte)

- **File Structure:** Components live in `src/lib/components/` with `.svelte` extension.
- **Script Setup:** Use Svelte 5 runes (`$state`, `$derived`, `$effect`).
- **State Management:** Global state via Svelte stores + TanStack Query for server state.
- **Styling:** Tailwind classes in `class` attributes; avoid `<style>` blocks unless necessary.
- **Buttons:** Use a 4px border radius and property-specific `200ms` transitions. Reduced-motion mode uses immediate state changes.
- **Pill controls:** Fully rounded controls are accepted for chip-like filters, badges, segmented choices, compact icon actions, and selected-state tokens where the pill shape communicates grouping or status. Pill controls must still use visible focus states, accessible names, and stable hit targets.
- **Inputs:** Use the Surface background, a 1px Secondary border, and Text-Primary text. Focus uses a Primary border without an outer highlight.
- **Search suggestions:** Use a `24px` line height and `6px` of padding above and below. Allow long names to wrap. Tap anywhere on the row to open the meal.
- **Macro values:** Keep the same gap between labels and values on editable and read-only cards. Keep editable input targets `44px` high.
- **Selected-food editors:** Native text inputs look like normal underlined numbers, with no boxes. Size them to rendered text width. Hover text and underline use sage; focus uses bold mint. The whole header unit pill is one native button with stable position, visible labels, localized Servings/Porcje name, and `aria-pressed` for servings. Pointer use keeps logical focus without a persistent outline; keyboard focus has an outline.
- **Loading states:** Center a sage bowl with three rising steam waves on each plain card back. Use no pattern, visible text, or spinner. Keep the localized loading text for screen readers. With reduced motion, keep the steam still.
- **Pagination:** Show one such card below the loaded results until the response settles and at least one second passes after paint, including explicit retries. Append cards at the viewport bottom. Existing cards stay visible during pagination and failure. Local edits update all loaded cards without hiding content or replaying motion.
- **Reveal:** Wait for actual image decode, paint the reverse even for cached images, then flip for `800ms`: X axis at `640px` and wider, Y axis below. Reduced motion reveals after readiness without movement. Decode the bundled placeholder on image failure; if both fail, show localized image-unavailable text. Keep the hidden front inert. Do not use a fade.

#### 6. Compliance & Accessibility

- **Contrast:** Normal text has at least `4.5:1` contrast. Large text and interface graphics have at least `3:1` contrast. Use Text-On-Bright on Primary and Accent.
- **Responsive:** Page content fits inside each viewport width of `320px` or more.
- **Testing:** Use Bun and `@testing-library/svelte` for component integration tests. Use Playwright for browser integration, motion, responsive layout, and visual states.
