# Search bar scroll

## Description

The suggestion API returns only the first eight ranked Food Objects. A user cannot select a lower-ranked result when more results are available.

Return up to 50 results and make the suggestion panel scrollable. Preserve the current desktop panel size, ranking, selection behavior, and keyboard behavior. Hide scrollbars and use inner boundary shadows to show when more content is available above or below.

### Agreed behavior

- Preserve the existing exact, prefix, substring, and fuzzy-fallback tiers and their sort order. Change only the result cap from 8 to 50.
- Keep the current eight-row desktop height as the maximum panel height at every viewport width.
- Calculate the panel height from the available visible space:

  ```text
  min(eight-row height, visual viewport bottom - Search bottom - 16px)
  ```

- Calculate the visual viewport bottom from `visualViewport.offsetTop + visualViewport.height`. This accounts for the content above Search, the expanded Search layout, the on-screen keyboard, and the gap below Search.
- Measure the available space when the panel opens after Search expands. Recalculate it on viewport resize, keyboard changes, device rotation, and visual-viewport movement.
- Apply the same viewport-aware calculation on desktop, mobile phones, and tablets. Do not use a width breakpoint to select the height behavior.
- On a normal desktop viewport, the eight-row maximum keeps the panel appearance unchanged.
- On a very short viewport, use the remaining space even when it shows only part of a row. Do not overlap the keyboard or force the page to scroll. If no space remains, the panel has no visible area until the viewport changes.
- Use native wheel, trackpad, touch, and keyboard scrolling. Hide visible scrollbars without disabling scrolling.
- Use `overscroll-behavior: contain` so scrolling at the panel limits does not move the page behind it.
- Show the bottom inner shadow only when content remains below the visible area.
- Show the top inner shadow only when content remains above the visible area.
- Hide both shadows when the content does not overflow. Remove each shadow at its corresponding scroll limit.
- Update the shadows from the actual scroll position, including keyboard-driven scrolling.
- Reset the panel to the top when the query changes and whenever the panel reopens.
- Preserve the existing active-option behavior and `scrollIntoView({ block: "nearest" })` keyboard navigation.

## Implementation plan

1. Change the suggestion cap in `backend/internal/repository/suggest.go` from 8 to 50.
2. Update the suggestion response limits and descriptions in `api/openapi.yaml`. Regenerate the client if the generated output changes.
3. Update `frontend/src/App.svelte`, `frontend/src/lib/components/Search.svelte`, and `frontend/src/lib/components/SuggestionList.svelte` to provide:
   - the eight-row maximum height;
   - visual-viewport-aware available-height measurement;
   - native scrolling with hidden scrollbars and contained overscroll;
   - top and bottom overflow shadows;
   - scroll reset for a new query or reopened panel.
4. Keep the listbox and option ARIA relationships unchanged.
5. Update the affected requirements and architecture statements that specify eight suggestions.
6. Update existing integration tests that assert the eight-result contract. Add coverage for the new limit and the scrolling behavior.

## Acceptance criteria

- When more than 50 ranked Food Objects exist, the API returns the first 50 in the existing rank order.
- When fewer than 50 ranked Food Objects exist, the API returns all of them in the existing rank order.
- The panel has the same height as the current eight-result panel on a normal desktop viewport.
- A desktop user can scroll to an initially hidden suggestion, select it, and scroll back to the top.
- A mobile user can perform the same actions with touch scrolling in portrait and landscape orientations.
- Opening or closing the on-screen keyboard and rotating the device updates the panel height to fit the available visible space with a 16px gap.
- The panel never overlaps the on-screen keyboard and never forces page scrolling to create space.
- No visible scrollbar appears, but wheel, trackpad, touch, and keyboard scrolling remain available.
- The bottom shadow is present initially only when more content exists below. It disappears at the bottom limit.
- The top shadow appears after scrolling down and disappears at the top limit.
- Neither shadow appears when all results fit inside the panel.
- Continued scrolling at either panel limit does not scroll the page behind the panel.
- A changed query or reopened panel starts at the first result.
- Arrow Up and Arrow Down keep the active option visible and preserve the existing selection behavior.

## Verification

- Add repository and HTTP integration fixtures with 51 ranked Food Objects and assert exactly the first 50 IDs. Update and run the existing suggestion integration tests for the new result counts.
- Add `frontend/e2e/suggestion-scroll.spec.ts` for desktop scrolling, mobile touch scrolling, viewport resizing, shadows, hidden scrollbars, overscroll containment, and selection of hidden results.
- Extend `frontend/e2e/suggestion-keyboard.spec.ts` for scrolling to lower-ranked active options and returning to the top.
- Run the focused backend and frontend checks after the changes. Resolve all diagnostics from the changed code and affected tests.
