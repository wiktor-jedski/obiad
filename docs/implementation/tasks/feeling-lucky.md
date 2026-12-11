# Feeling lucky meal navigation

## Description

Implement IDEA-006. Add a landing-page button that immediately opens a randomly selected meal page instead of starting a substitution search.

### Agreed behavior

- Show the button below Search on `/` only. Do not show it on meal, substitution, or sources pages.
- Use `I'm feeling lucky` in English and `Szczęśliwy traf` in Polish.
- Match the centered, outlined-pill style of `Find substitutes for this meal`, including its minimum height, typography, spacing, hover state, and keyboard focus state.
- Embed the complete valid catalog ID list into the frontend at build time. Use the production release manifest's `mealIds`; make development and test builds use IDs that match their selected or dummy catalog.
- On activation, ignore any Search text, select one ID uniformly at random, and immediately navigate to `/meals/:id` through normal browser history.
- Select from the full catalog, including meals without recipes. A selected meal page may therefore show the existing recipe-not-found message.
- Allow the same ID on consecutive selections. Do not persist selection history or add repeat prevention.
- Make no random-food or suggestion request for this action. Add no pending state, request error state, or retry flow.
- Use an accessible button with pointer, touch, and keyboard activation.
- Do not add visibility logic solely because the suggestion panel opens. Its existing overlay should cover the button naturally.
- Verify the expanded suggestion panel and button in mobile portrait and landscape views. If either view leaves the button partially hidden or actionable beneath the panel, explicitly hide the button while the panel is open. Do not ship a partially obscured button.

### Implementation plan

1. Expose the build's complete catalog ID list to the frontend without exposing or downloading the full catalog at runtime.
2. Add the localized button below the landing-page Search and reuse the reference button's styling convention.
3. Implement synchronous random ID selection and navigation to the selected meal URL.
4. Keep the action outside substitution-search state and request handling.
5. Update the relevant requirements, architecture, and IDEA-006 status documentation.
6. Add browser integration coverage for English and Polish labels, immediate navigation, valid IDs, request absence, landing-page-only placement, and keyboard and touch activation.
7. Test the suggestion overlay on desktop and mobile, including both portrait and landscape orientations. Add explicit open-panel hiding only if needed to prevent partial occlusion or unintended activation.

## Acceptance criteria

1. On `/`, the localized feeling-lucky button appears below Search with the same visual style as the meal-page substitution button. It does not appear on other routes.
2. Given the embedded catalog IDs, when the user activates the button by click, tap, Enter, or Space, then the browser immediately opens `/meals/:id` for one of those IDs and creates a normal history entry.
3. Activation starts no random-food, suggestion, or substitution request and has no pending or request-error UI.
4. Every catalog ID is eligible for every selection, including IDs without recipes and the previously selected ID.
5. Search text does not filter or otherwise affect random selection.
6. Returning to `/` and activating the button again performs a new independent selection.
7. On mobile portrait and landscape, opening Search suggestions never leaves a partially hidden or actionable button beneath the expanded panel. Closing the panel restores the button if explicit hiding was necessary.
8. The button has an accessible name, visible keyboard focus, and the same responsive styling conventions as the reference button.
