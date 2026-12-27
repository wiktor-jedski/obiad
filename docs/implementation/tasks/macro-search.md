# Macro search

Implements IDEA-009.

## Description

Add a search flow that accepts a transient macronutrient profile per 100 g and finds nutritionally similar catalog foods. Reuse the existing substitution results, projection, pagination, and failure behavior without saving the custom meal.

## Agreed behavior

### Navigation and copy

- Add `Macro search` / `Szukaj makro` to the obiad menu. It opens `/macro-search`.
- Rename the existing menu item to `Meal search` / `Szukaj potraw`. It continues to open `/`.
- The macro form heading is `Define macronutrient values for your meal per 100 g.` / `Określ wartości makroskładników swojego dania na 100 g.`
- The submit button is `Search` / `Szukaj`.

### Macro form

- Show protein, carbohydrates, and fat as three side-by-side numeric columns at every supported width.
- Use the existing nutrition-card visual treatment and fixed `g` units.
- Start with all three fields empty. Do not treat an empty field as zero.
- Accept a decimal dot or comma and at most one decimal place.
- Reject signs, scientific notation, non-numeric text, and negative values.
- Require every field explicitly. Each value must be at least 0 g, and their sum must be greater than 0 g and at most 100 g.
- Individual zero values are valid. Apply no other plausibility rules.
- Show no errors before interaction. Validate a field after blur and while the user changes a touched field.
- Show all errors below the Search button. Name each invalid field in its message and underline the input in red.
- Keep Search disabled while the form is incomplete or invalid.

### URLs and browser history

- On a valid submission, replace the current form history entry with `/macro-search?protein=…&carbohydrates=…&fat=…`.
- Push `/macro-search/substitutions?protein=…&carbohydrates=…&fat=…` as a new history entry and start page 0 of the search.
- Use canonical decimal-dot values in URLs.
- Direct entry and refresh reconstruct the profile from the URL. A valid results URL starts its substitution request without earlier application state.
- Browser Back from results opens the populated macro form.
- Invalid URL values show validation errors and start no substitution request.
- Preserve loaded results and scroll position when browser Back restores an earlier macro substitution view, matching meal substitutions.

### Backend search

- Add `POST /api/v1/substitutes/search-by-profile` through the OpenAPI contract.
- Accept `{ macroProfile: { protein, carbohydrate, fat }, pageIndex }` and validate the profile independently of browser validation.
- Treat the input as a transient profile with no Food Object ID or Food Family.
- Search every catalog food. Apply no input or Food Family exclusion.
- Reuse full-precision Nutritional Similarity, deterministic tie order, three-item pages, eligibility counts, and page validation.
- Return the echoed profile, paging metadata, and the existing substitute-item data needed by the browser projection.
- Keep the existing meal substitution endpoint and response contract unchanged.
- Share the ranking and paging implementation between meal and macro searches without duplicating their algorithms.

### Results

- Show no search form in the macro substitution view.
- Keep the `Selected food` / `Wybrany produkt` and `Substitutes` / `Zamienniki` section headings.
- Name the selected card `Your Meal` / `Twoja potrawa` and use the existing placeholder image.
- Do not link the custom meal name to a meal page; it has no saved meal or recipe.
- Initialize the custom meal to `100 g`. Support grams only, with no serving or millilitre toggle.
- Derive initial calories as `4 * protein + 4 * carbohydrates + 9 * fat`.
- Reuse the existing selected-food quantity, calorie, and macro editors and their validation behavior.
- Treat result-card edits as portion-target changes. They must not change the submitted per-100 g profile, start requests, or rerank substitutes.
- Reuse existing substitute cards, equal-calorie projection, accumulated pagination, animations, retry behavior, and localized failure states.

## Implementation plan

1. Extend the OpenAPI contract and generated client with the profile-based substitution operation.
2. Extract the shared backend candidate ranking and paging mechanism, then add profile validation and the new server operation.
3. Add macro-search and macro-substitution routes, localized navigation, and the agreed menu copy.
4. Implement the three-column macro form, numeric parsing, touched-field validation, and URL-backed history flow.
5. Adapt the substitution interaction and results modules to accept either a catalog selected food or the transient custom profile while preserving their existing meal behavior.
6. Initialize the custom selected card with grams, 100 g, derived calories, localized name, and placeholder image.
7. Update requirements and architecture documents that own the new route, API, validation, history, and search behavior.
8. Add backend integration coverage for profile validation, no exclusions, ranking, ties, paging, and failures.
9. Add browser integration coverage for input grammar, validation timing, disabled Search, both languages, URL entry, refresh, Back restoration, placeholder image, fixed grams, local edits without reranking, pagination, and request failures.

## Acceptance criteria

1. The obiad menu contains `Meal search` / `Szukaj potraw` and `Macro search` / `Szukaj makro`, opening `/` and `/macro-search` respectively.
2. The macro form shows three numeric columns at desktop and supported mobile widths and accepts valid dot/comma decimal input with at most one decimal place.
3. Empty, malformed, negative, excessive-precision, zero-sum, and over-100 g inputs show the agreed errors and keep Search disabled. Individual zero values remain valid when the sum is positive.
4. A valid submission creates the two URL-backed history entries and requests page 0 through the new profile-based operation.
5. Direct entry and refresh of a valid results URL reconstruct `Your Meal` / `Twoja potrawa` and load its substitutes. Browser Back restores the populated form.
6. The backend includes every catalog food for a transient profile, including foods that would be excluded as the input or Food Family in an equivalent catalog search.
7. Result IDs and tie order match the existing full-precision similarity rules, and each page contains at most three unique substitutes.
8. The results view has no search form. The selected card uses the localized custom name, placeholder image, `100 g`, and derived calories, with no meal-page link or unit toggle.
9. Editing quantity, calories, or a macro changes only the local portion projection. Loaded substitute order and similarity percentages remain unchanged, and no search request occurs.
10. Existing meal search, meal substitution, pagination, animation, retry, localization, and browser-history behavior remain unchanged.
