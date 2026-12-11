# Meal search navigation

## Description

Change the search flow so that suggestion selection opens the selected meal page. Start the substitution search only when the user activates a button on that page.

### Agreed behavior

- Click, tap, or Enter on a suggestion opens `/meals/:id` and starts no substitution search.
- Keep the meal page without a search field.
- Add a localized `Find substitutes for this meal` button immediately below the nutrition card and before the ingredients section.
- Keep quantity and nutrition edits on the meal page local to that page. Do not carry them into the substitution view.
- The button creates a new browser history entry at `/meals/:id/substitutions`.
- Keep the existing search field and results behavior in the substitution view.
- Each activation of the button starts a fresh substitution search with the catalog-defined default quantity and only the initial results page.
- Direct visits and refreshes of meal and substitution URLs must work without earlier search state.
- Browser Back from the substitution view returns to the meal page. Another Back returns to the previous search context.
- Browser Back to an earlier substitution view restores its loaded results and scroll position.
- Meal names on substitution cards continue to link to their meal pages.

### Implementation plan

1. Add route handling for `/meals/:id/substitutions` and navigation that creates normal browser history entries.
2. Change suggestion selection to open `/meals/:id` without starting a substitution request.
3. Add the localized meal-page button at the agreed position and link it to the substitution URL.
4. Initialize substitution searches from the URL when necessary. Use the catalog-defined default quantity, not the recipe yield or meal-page edits.
5. Preserve the existing search-return data needed to restore earlier results and scroll position through browser Back.
6. Update the requirements and architecture text that describe the old selection and navigation behavior.
7. Add browser integration coverage for pointer and keyboard selection, direct URL visits, refreshes, history navigation, default quantity, edit isolation, and request timing.

## Acceptance criteria

1. Given a user types a meal name and selects a suggestion with click, tap, or Enter, when the selection completes, then the browser shows `/meals/:id`, the selected meal page is visible, and no substitution request has started.
2. The meal page has no search field and shows a localized `Find substitutes for this meal` button immediately below its nutrition card and before its ingredients.
3. When the user activates the button, the browser creates a new history entry at `/meals/:id/substitutions` and starts one substitution search with the catalog-defined default quantity.
4. The substitution view shows the existing search field and the initial results page. Quantity or nutrition edits made on the meal page do not affect it.
5. Opening or refreshing either meal or substitution URLs directly produces the same working flow without earlier search state.
6. Browser Back returns from substitutions to the meal page and then to the previous search context. Back to an earlier substitution view restores its loaded results and scroll position.
7. Activating the button after opening a meal from substitution results starts a fresh search rather than restoring the earlier substitution view.
8. Meal names on substitution cards still open their meal pages.
