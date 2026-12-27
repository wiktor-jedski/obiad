# Obiad Requirements

This document is the source of truth for the active product requirements of the Obiad proof of concept.

## REQ-001 — Anonymous access

**Statement:** The POC shall make all substitution functions available to each visitor.

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Active |
| Verification | Playwright: A visitor completes a search in a new browser profile with no account or authentication step. |

## REQ-002 — Seeded catalog source

**Statement:** The POC shall load every runtime Food Object from a validated application catalog into local PostgreSQL. `scripts/start.py` shall select `data/catalogs/catalog.json` by default and accept `--catalog PATH` to override it. If the selected file is missing, the launcher shall warn and use the application-owned dummy catalog. Otherwise, it shall load the selected valid catalog before Fiber starts. CI and integration checks shall use only application-owned dummy catalog data.

**Catalog contract:** The source-agnostic application catalog shall require exactly `schemaVersion: 1`, at least one `foodObjects` entry, and a `foodFamilies` array that may be empty. It shall not accept `dataCommit`, another provenance field, or a catalog-kind discriminator. The offline `catalogload` command shall accept one required catalog-file path and connect through `OBIAD_SCHEMA_OWNER_DATABASE_URL`. This variable selects the target database, not the catalog file. It shall share the `dbsetup` advisory-lock key `0x0B1AD0001` to prevent concurrent database mutation.

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Active |
| Verification | Catalog validation: Version `1` and a one-Food-Object catalog with no Food Families succeed; other versions, empty Food Object arrays, and provenance fields fail. Launcher integration: The default or explicit catalog loads before Fiber starts. A missing file produces a warning and leaves the dummy data loaded. A present but invalid file stops startup. CI and integration stacks continue to load dummy data. |

## REQ-003 — Single-column Search page

**Statement:** The POC shall use one primary content column for the search, selected input, and results.

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Active |
| Verification | Playwright: `/` has one primary content column for Search, the selected input, and results. |

## REQ-004 — Generic Food Objects

**Statement:** Each production Food Object shall represent one generic prepared dish with nutritional data. An Ingredient, raw food, or product shall not be a production Food Object. Application-owned dummy rows retain legacy nonproduction fixtures for local development, CI, and integration checks; they do not define production Food Object eligibility.

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Active |
| Verification | Catalog check: Each production Food Object is one generic prepared dish. No Ingredient, raw food, or product record enters the production catalog. Dummy fixtures remain available only as nonproduction test data. |

## REQ-005 — Stable Food Object identity

**Statement:** Each Food Object shall have one stable opaque positive identity across all localized names and catalog exports.

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Active |
| Verification | Catalog check: The English and Polish forms of one record and its exported form have the same positive Food Object ID. |

## REQ-006 — Required localized names

**Statement:** A catalog shall accept a Food Object only when it has one nonempty English name and one nonempty Polish name.

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Active |
| Verification | Catalog validation: A complete record succeeds. A record with one missing or empty required name fails. |

## REQ-007 — Nutrition Basis

**Statement:** Each Food Object shall have one explicit Nutrition Basis unit, `g` or `ml`, and a Macro Profile per 100 of that unit.

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Active |
| Verification | Catalog validation: Complete `g` and `ml` fixtures succeed. An absent or invalid basis unit fails. |

## REQ-008 — One optional Serving

**Statement:** A catalog shall permit zero or one positive standard Serving for each Food Object. Its unit shall match the Food Object Nutrition Basis unit. Where a Meal derives a Serving, it shall divide the Decimal finished yield by the positive declared serving count, quantize the result to six fractional decimal places with Decimal `ROUND_HALF_UP`, and store that finite decimal in `g` or `ml`. It shall accept nonterminating divisions; no exact-representability rule applies. The finite stored decimal then follows the existing `float64` catalog-storage and browser-projection paths. This requirement does not promise arbitrary end-to-end precision.

**Serving derivation examples:**

| Finished yield | Declared serving count | Stored Serving |
| --- | ---: | --- |
| `1000 g` | `4` | `250.000000 g` |
| `1000 g` | `3` | `333.333333 g` |
| `1000 ml` | `4` | `250.000000 ml` |
| `1000 ml` | `3` | `333.333333 ml` |

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Active |
| Verification | Catalog validation: Zero or one valid Serving succeeds. A second, nonpositive, or mismatched-unit Serving fails. Meal compiler integration: Exact and nonterminating declared mass and volume yields derive the specified six-place half-up Serving value. |

## REQ-009 — One optional Food Family

**Statement:** A catalog shall permit zero or one flat Food Family reference for each Food Object.

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Active |
| Verification | Catalog validation: An omitted `food_family_id` succeeds, as does one valid reference. A supplied dangling reference, second reference, or nested membership fails. |

## REQ-010 — Valid Macro Profile

**Statement:** A catalog shall accept a Macro Profile only when protein, available carbohydrate, and fat are present and nonnegative and at least one is positive.

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Active |
| Verification | Catalog validation: Each invalid profile fails. Each valid profile succeeds. |

## REQ-011 — Image placeholder

**Statement:** IF a Food Object has no usable image, THEN its card shall show the bundled placeholder.

**Notes:** REQ-100 defines decode readiness and the explicit localized image-unavailable state when the bundled placeholder also fails.

**Catalog contract:** A Food Object may contain one optional nonempty string `imageKey`. Dummy, production, and third-party catalogs use the same field. An absent key is valid.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Catalog validation: An absent or nonempty string `imageKey` succeeds; an empty or nonstring key fails. Playwright: An image-less fixture shows the placeholder and a valid card. |

## REQ-012 — Five suggestions

**Statement:** WHEN a focused search field contains a Search Query, the system shall show exactly five Food Object suggestions.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Deprecated |
| Verification | Historical Playwright check: A normal query and zzzzzz each show five suggestions. |

**Notes:** REQ-108 replaces the five-suggestion limit with a 50-suggestion limit.

## REQ-013 — Interface-language search

**Statement:** The system shall compare a Search Query with Food Object names for the active interface language.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: English mode uses English names. Polish mode uses Polish names. |

## REQ-014 — Query normalization

**Statement:** Before comparison, the system shall remove spaces at the start and end, change repeated spaces to one space, and ignore letter case.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | API test: Case and space variants give the same ordered suggestions. |

## REQ-015 — Polish characters

**Statement:** The system shall keep Polish diacritics as characters that are different from their base letters.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | API test: z and ż have an edit distance of one. |

## REQ-016 — Levenshtein order

**Statement:** The system shall sort suggestions by increasing raw Levenshtein distance.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Deprecated |
| Verification | Historical API test: A known fixture has the expected raw-distance order. |

**Notes:** Deprecated because raw distance penalizes untyped suffixes and gives counter-intuitive autocomplete results. Replaced by REQ-076.

## REQ-017 — Suggestion tie order

**Statement:** Within one suggestion match tier, for equal raw Levenshtein distances, the system shall sort suggestions by active-language name and then by stable Food Object ID.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | API test: Tied fixtures have the specified order. |

## REQ-018 — First suggestion highlight

**Statement:** WHEN suggestions open, the system shall highlight the first suggestion.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: The first item is visible as the active item and active descendant. |

## REQ-019 — Suggestion keyboard control

**Statement:** The suggestion control shall use arrows to move, Enter to select, Escape to close, and Tab to move focus.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: Each key gives the specified selection, list, or focus state. |

## REQ-020 — Pointer suggestion selection

**Statement:** WHEN a user clicks or taps a suggestion, the system shall open that Food Object meal page at `/meals/:id` and start no Substitution Search.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: Pointer selection of the third suggestion shows `/meals/17`, the meal page, and zero Substitute Search requests. |

## REQ-021 — Empty Search Query

**Statement:** IF the normalized Search Query is empty, THEN the browser shall do nothing: keep the exact raw value and Search focus, show no validation message, change no interaction state, and start no Food Object suggestion or Substitution Search request.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: Empty, spaces-only, and mixed Unicode-whitespace-only values keep their exact raw values and focus and start zero suggestion and Substitution Search requests. |

## REQ-022 — Meal-page substitution entry

**Statement:** WHEN a user activates the localized `Find substitutes for this meal` link on a meal page, the system shall create a new browser history entry at `/meals/:id/substitutions` and start one Substitution Search for page `0` with the catalog default quantity.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: Activation changes the URL, adds one history entry, sends one `{foodObjectId, pageIndex: 0}` request, and uses neither the recipe yield nor meal-page edits. |

## REQ-023 — Serving default

**Statement:** WHERE a Food Object in a substitution view has a Serving, its default Substitution Input quantity shall be 1 Serving.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: A fixture with a Serving starts with 1 Serving. |

## REQ-024 — Nutrition Basis default

**Statement:** WHERE a selected Food Object has no Serving, the default quantity shall be its Nutrition Basis.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: Solid and liquid fixtures start with 100 g and 100 ml. |

## REQ-025 — Quantity syntax

**Statement:** The browser quantity control shall accept positive integer grams or millilitres and positive Serving counts that use a dot decimal separator, converting an entered Serving count to the base grams or millilitres using the returned Serving base quantity.

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Deprecated |
| Verification | Playwright: Valid values succeed, an entered Serving count converts using the returned Serving base quantity, and fractional base values, comma decimals, zero, negatives, empty text, and letters fail. |

**Notes:** Superseded by approved results design G in ISSUE-024; see REQ-092. The statement and verification above record the previous contract.

## REQ-026 — Invalid quantity

**Statement:** IF an entered quantity is invalid, THEN the browser shall cancel submission, keep the value, and show a localized field message.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Deprecated |
| Verification | Playwright: Each invalid value stays visible, starts zero requests, and shows the message. |

**Notes:** Superseded by approved results design G in ISSUE-024; see REQ-094. The statement and verification above record the previous contract.

## REQ-027 — Quantity editing

**Statement:** WHILE results are visible, the browser shall let the user edit the Substitution Input quantity without changing the current result values until the edited value is committed.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: A user changes the quantity after the first result page loads, and the current result values stay unchanged until the edited value is committed. |

## REQ-028 — Quantity recalculation

**Statement:** WHEN a valid quantity is committed, the browser shall reproject the current page values locally from the returned calculation basis, start no HTTP request, and keep eligibility, result identity, order, page, motion, focus, and Interface Language unchanged.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Deprecated |
| Verification | Playwright: After a valid commit the input and card values change proportionally and eligibility, result identity, order, page, focus, and Interface Language are unchanged, and no Substitute Search request is started. Browser calculation test: reprojected values match the full-precision projection. |

**Notes:** Superseded by approved results design G in ISSUE-024; see REQ-093. The statement and verification above record the previous contract.

## REQ-029 — Derived calories

**Statement:** The browser shall convert the entered quantity to the base grams or millilitres, using the returned Serving base quantity for a Serving count, then derive calories from the returned canonical per-100 g or per-100 ml Macro Profile as 4 times protein plus 4 times carbohydrate plus 9 times fat.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Browser calculation test: A known per-100 Macro Profile, base quantity, and Serving base give the expected full-precision input calories before display rounding, for base-unit and Serving-count inputs. |

## REQ-030 — Nutritional Similarity

**Statement:** The system shall calculate Nutritional Similarity from the protein, carbohydrate, and fat energy shares of the input and candidate Macro Profiles. Each share shall be the derived energy of one macronutrient (4, 4, or 9 times its grams) divided by total derived energy. Nutritional Similarity shall be one minus half the Manhattan distance between the two share vectors.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Calculation test: Known vectors give the expected values within the specified floating-point tolerance. |

## REQ-031 — Matched Quantity

**Statement:** The browser shall compute each candidate equal-calorie Matched Quantity from its returned canonical per-100 g or per-100 ml Macro Profile so that it contains the same derived calories as the entered Substitution Input quantity, after converting an entered Serving count to the base quantity using the returned Serving base quantity.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Browser calculation test: Known per-100 Macro Profiles and Serving base give the expected unrounded equal-calorie Matched Quantities before display rounding, for base-unit and Serving-count inputs. |

## REQ-032 — Input exclusion

**Statement:** The system shall remove the Substitution Input Food Object from the eligible Substitutes.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | API test: The input Food Object ID is absent from all result pages. |

## REQ-033 — Food Family exclusion

**Statement:** WHERE the input has a Food Family, the system shall remove all other members of that Food Family from eligible Substitutes.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | API test: Pizza Margherita results contain zero other pizza-family IDs. |

## REQ-034 — Similarity order

**Statement:** The system shall sort eligible Substitutes by decreasing unrounded Nutritional Similarity.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | API test: Result IDs match the full-precision fixture order. |

## REQ-035 — Result tie order

**Statement:** For equal Nutritional Similarity, the system shall sort Substitutes by English name and then by stable Food Object ID.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | API test: Tied result IDs have the same order in English and Polish. |

## REQ-036 — First result page

**Statement:** WHEN three or more eligible Substitutes exist, the first result page shall show the first three Substitutes.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: A designated input shows expected ranks 1, 2, and 3. |

## REQ-037 — Card data

**Statement:** Each result card shall show an image, localized name, the browser-projected Matched Quantity, the three browser-scaled macronutrients, and the backend-derived whole-number Macro similarity percentage.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright and browser calculation test: Each card shows the returned name and backend similarity plus the browser-projected Matched Quantity and macronutrients in English and Polish. |

## REQ-038 — Base-unit Matched Quantity

**Statement:** Each card shall show the browser-rounded Matched Quantity as whole grams for solids or whole millilitres for liquids.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: Cards show the browser-rounded whole g or ml and do not show a Serving equivalent. |

## REQ-039 — Display precision

**Statement:** The browser shall apply final display rounding to full-precision projected values, rounding Matched Quantity to a whole gram or millilitre and each macronutrient to 0.1 g; the Macro similarity percentage is presented as a whole percentage point.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Browser calculation test: Boundary fixtures show whole-unit Matched Quantity and one-decimal macronutrients, use the specified precision, and round exact halves up; Macro similarity is presented as a whole percentage point. |

## REQ-040 — Calculation precision

**Statement:** The browser shall use full calculation precision for the projection before it applies final display rounding.

| Attribute | Value |
| --- | --- |
| Type | Quality (Accuracy) |
| Status | Active |
| Verification | Browser calculation test: A fixture that is sensitive to early rounding gives the full-precision projection result. |

## REQ-041 — MORE replacement

**Statement:** WHEN the user activates MORE!, the system shall replace the cards with the next three unseen Substitutes.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Deprecated |
| Verification | Playwright: Expected next-page IDs replace all current card IDs. |

**Notes:** Superseded by approved results design G in ISSUE-024; see REQ-097. The statement and verification above record the previous contract.

## REQ-042 — Unique Substitutes

**Statement:** Each Food Object shall appear a maximum of one time in one Substitution Search.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | API test: All result IDs across all pages are unique. |

## REQ-043 — Last result page

**Statement:** WHEN the current page is the last page, the system shall show the remaining Substitutes and hide MORE!.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Deprecated |
| Verification | Playwright: Full and partial last pages show all remaining IDs and hide MORE!. |

**Notes:** Superseded by approved results design G in ISSUE-024; see REQ-097. The statement and verification above record the previous contract.

## REQ-044 — Zero-result state

**Statement:** IF zero eligible Substitutes exist, THEN the system shall replace the result area with a localized result message.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: The zero-result state shows the message in English and Polish. |

## REQ-045 — New-search reset

**Statement:** WHEN the user activates the meal-page substitution entry, the system shall show only the first result page for that meal search.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: Entering a substitution view after a paged earlier view shows only ranks 1, 2, and 3. |

## REQ-046 — Search spinner

**Statement:** WHILE a new search request is pending, the system shall show a spinner below the search control.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Deprecated |
| Verification | Superseded by REQ-080. |

**Notes:** Deprecated by the project owner on 2026-08-23 because the pending new-search state shall not show a spinner below Search. REQ-080 replaces this requirement.

## REQ-047 — MORE! spinner

**Statement:** WHILE a MORE! request is pending, the system shall show a spinner in the MORE! control.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Deprecated |
| Verification | Superseded by REQ-082. |

**Notes:** Deprecated by the project owner on 2026-08-23 because the pending MORE! control shall keep its label and use a gray disabled presentation. REQ-082 replaces this requirement.

## REQ-048 — Single pending request

**Statement:** WHILE a request is pending, the system shall accept one activation of the related control.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: Repeated activation starts exactly one request. |

## REQ-049 — Spinner stop time

**Statement:** The system shall remove a pending spinner within 100 ms after the request ends.

| Attribute | Value |
| --- | --- |
| Type | Quality (Performance) |
| Status | Deprecated |
| Verification | Browser timing: Each spinner is absent within 100 ms after the real response ends. |

**Notes:** Superseded by approved results design G in ISSUE-024; see REQ-098. The statement and verification above record the previous contract.

## REQ-050 — New-search failure

**Statement:** IF a new search fails, THEN the system shall clear cards, keep the input, and show a localized retry message.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Failure check: A database outage gives the specified cards, input, and message states. |

## REQ-051 — MORE! failure

**Statement:** IF a MORE! request fails, THEN the system shall keep the cards and control and show a localized retry message.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Deprecated |
| Verification | Failure check: A database outage on page 2 gives the specified cards, control, and message states. |

**Notes:** Superseded by approved results design G in ISSUE-024; see REQ-099. The statement and verification above record the previous contract.

## REQ-052 — First card motion

**Statement:** WHEN first-page results load, cards shall appear in rank order with 220 ms transitions and 100 ms start intervals.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Deprecated |
| Verification | Browser timing: Card order and times are within one animation frame of the specified values. |

**Notes:** Superseded by approved results design G in ISSUE-024; see REQ-100. The statement and verification above record the previous contract.

## REQ-053 — MORE! card motion

**Statement:** WHEN MORE! succeeds, current cards shall fade for 120 ms before replacement cards use the first-card motion.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Deprecated |
| Verification | Browser timing: The fade ends before replacement motion starts, and all specified times pass. |

**Notes:** Superseded by approved results design G in ISSUE-024; see REQ-100. The statement and verification above record the previous contract.

## REQ-054 — Reduced motion

**Statement:** WHILE reduced motion is active, the system shall show all replacement cards immediately.

| Attribute | Value |
| --- | --- |
| Type | Quality (Accessibility) |
| Status | Deprecated |
| Verification | Playwright: Reduced-motion emulation shows all replacement cards at the same time. |

**Notes:** Superseded by approved results design G in ISSUE-024; see REQ-100. The statement and verification above record the previous contract.

## REQ-055 — Complete translation

**Statement:** The POC shall provide English and Polish text for all interface content and accessibility content.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: Both languages have all labels, food names, messages, accessible names, and announcements. |

## REQ-056 — Initial language

**Statement:** The browser language shall set the initial interface language before the user saves a language preference.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: pl-PL gives Polish. en-US and de-DE give English. |

## REQ-057 — Language preference

**Statement:** WHEN the user selects English or Polski, the system shall apply and save the selected language.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: The selected language stays active after reload. |

## REQ-058 — Current-result translation

**Statement:** WHEN the language changes, the system shall keep current result IDs and order and update the visible Food Object names.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: A page-2 language change updates names and keeps IDs and order. |

## REQ-059 — Search field language change

**Statement:** WHEN the language changes, the search field shall lose focus, close suggestions, keep unfinished text, and use the new language at next focus.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: Selected-text and unfinished-text cases give the specified field and suggestion states. |

## REQ-060 — Empty-state layout

**Statement:** Before the first result state, the system shall put the search control in the prominent center position.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Browser check: The empty state has the search control in the specified center position. |

## REQ-061 — Result-state layout

**Statement:** WHILE results are visible on `/meals/:id/substitutions`, the system shall put the search control near the top and the cards below it.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Browser check: The substitution view has the specified vertical order. |

## REQ-062 — Responsive card layout

**Statement:** The system shall show three card columns at 1024 px or more and one card column from 320 px through 1023 px.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Deprecated |
| Verification | Browser check: Viewports of 320, 768, and 1280 px have the specified column counts. |

**Notes:** Superseded by approved results design G in ISSUE-024; see REQ-096. The statement and verification above record the previous contract.

## REQ-063 — Viewport fit

**Statement:** At viewport widths of 320 px or more, all page content shall fit inside the viewport width.

| Attribute | Value |
| --- | --- |
| Type | Quality (Usability) |
| Status | Active |
| Verification | Playwright: Page scrollWidth is not more than page clientWidth at each required viewport. |

## REQ-064 — Search focus

**Statement:** WHEN a new search succeeds, keyboard focus shall stay in the search field.

| Attribute | Value |
| --- | --- |
| Type | Quality (Accessibility) |
| Status | Deprecated |
| Verification | Playwright: The search field is the active element after cards appear. |

**Notes:** Deprecated on 2026-08-24. REQ-083 replaces this focus behavior.

## REQ-065 — MORE! focus

**Statement:** WHEN MORE! succeeds and another page exists, keyboard focus shall stay on MORE!.

| Attribute | Value |
| --- | --- |
| Type | Quality (Accessibility) |
| Status | Deprecated |
| Verification | Playwright: MORE! is the active element on an intermediate page. |

**Notes:** Deprecated on 2026-08-24. REQ-083 replaces this focus behavior.

## REQ-066 — Last-page focus

**Statement:** WHEN the last result page loads, keyboard focus shall move to the results heading.

| Attribute | Value |
| --- | --- |
| Type | Quality (Accessibility) |
| Status | Deprecated |
| Verification | Playwright: The results heading is the active element on the last page. |

**Notes:** Deprecated on 2026-08-24. REQ-083 replaces this focus behavior.

## REQ-067 — Result announcement

**Statement:** WHEN a result state loads, the system shall send its localized result count or status to a screen-reader status region.

| Attribute | Value |
| --- | --- |
| Type | Quality (Accessibility) |
| Status | Deprecated |
| Verification | Accessibility check: The status region gets the correct text for result and zero-result states. |

**Notes:** Deprecated on 2026-08-24. REQ-083, REQ-084, and REQ-085 replace this result-state notification behavior.

## REQ-068 — Accessible controls

**Statement:** Each interactive control shall have a localized accessible name, a visible focus indication, and the specified keyboard operation.

| Attribute | Value |
| --- | --- |
| Type | Quality (Accessibility) |
| Status | Active |
| Verification | Accessibility scan and keyboard check: Each control passes all three conditions. |

## REQ-069 — Color contrast

**Statement:** All text and interactive states shall comply with the WCAG 2.1 AA contrast limits.

| Attribute | Value |
| --- | --- |
| Type | Quality (Accessibility) |
| Status | Active |
| Verification | Contrast scan and visual check: Default, hover, focus, disabled, error, and loading states pass. |

## REQ-070 — Deterministic database setup

**Statement:** Database migrations and application-owned dummy catalog data shall make the complete deterministic POC catalog in a new PostgreSQL database. Database setup shall not read production data.

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Active |
| Verification | Integration test: A new database gets the expected stable dummy IDs and data with no manual data step or initialized production-data submodule. |

## REQ-071 — Catalog coverage

**Statement:** The application-owned dummy catalog shall contain at least 30 Food Objects and at least nine eligible Substitutes for each designated acceptance input. The production catalog shall contain at least ten accepted generic Meals before production startup. The Phase 31 production launcher shall enforce this ten-Meal minimum before database mutation. The generic catalog interface shall accept one or more Food Objects and zero or more Food Families, including the Phase 27 one-Meal artifact.

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Active |
| Verification | Catalog check: The generic interface accepts one Food Object and zero Food Families and rejects an empty Food Object list. The dummy catalog meets both acceptance limits. Production startup rejects fewer than ten accepted Meals before database mutation. |

**Phase 29 non-production exception:** The owner-approved Phase 29 batch shall contain at least one accepted Meal and exactly one frozen terminal outcome for each of its 13 targets. P29-G5 acceptance shall require explicit owner approval of the non-production scope and batch evidence. This acceptance shall not authorize production use. A future production review shall require at least five accepted Meals and source-use and retention evidence. The ten-Meal production-startup minimum remains unchanged.

**Exception verification:** Run the complete data integration suite without skips or expected failures. Verify the one-Meal floor, unchanged frozen outcomes, explicit non-production owner approval, and recorded production-use deferral in the Phase 29 batch evidence.

## REQ-072 — Test-designed nutrition

**Statement:** Application-owned dummy Macro Profiles shall produce the documented similarities, result order, and Matched Quantities.

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Active |
| Verification | Integration test: Each designated dummy-catalog scenario gives its documented scores, IDs, and quantities. |

## REQ-073 — POC compatibility

**Statement:** The POC shall run locally in the latest stable Chromium at viewport widths of 320 px, 768 px, and 1280 px.

| Attribute | Value |
| --- | --- |
| Type | Quality (Compatibility) |
| Status | Active |
| Verification | Smoke check: The primary flow succeeds at all three viewport widths. |

## REQ-074 — Request response time

**Statement:** After warm-up, each search and next-page request shall end in 500 ms or less with one active request. This limit measures the HTTP request, not the loading card minimum interval.

| Attribute | Value |
| --- | --- |
| Type | Quality (Performance) |
| Status | Active |
| Verification | Performance check: Each of 20 consecutive requests of each type meets the limit. |

## REQ-075 — First-card response time

**Statement:** The first result card shall become visible in 1 second or less after submission, excluding application and database startup.

| Attribute | Value |
| --- | --- |
| Type | Quality (Performance) |
| Status | Active |
| Verification | Browser performance check: Each of 20 searches meets the limit. |

**Notes:** Reconfirmed after the G cutover in ISSUE-024. Measure from search confirmation until the first substitute card is fully revealed, including image decode and the flip. Use 20 consecutive searches after warm-up with normal motion. The loading card minimum interval does not change this first-page limit.

## REQ-076 — Autocomplete match order

**Statement:** The system shall assign each normalized active-language Food Object name to its first applicable exact-match, full-name-prefix, substring, or fallback tier; sort those tiers in that order; and sort suggestions within each tier by increasing raw Levenshtein distance.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | API integration test: exact, full-name-prefix, substring, and fallback fixtures appear in tier order; within-tier distance and tie fixtures use the specified deterministic order; Polish query `ows` ranks `Owsianka` first. |

## REQ-077 — Selected suggestion in Search

**Statement:** WHEN the user selects a suggestion with Enter, click, or tap, the system shall open `/meals/:id`. The meal page shall have no Search field, and the later substitution view shall initialize its Search field with the selected name in the active Interface Language.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: Keyboard, pointer, and touch selection open the meal page without a Search field or request; the substitution view then shows the exact English or Polish selected name. |

## REQ-078 — Displayed calories

**Statement:** The browser shall show whole derived calories in kcal for the Substitution Input and every result card.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: The selected card and each substitute show whole projected calories with `kcal`; the selected calorie editor has the localized accessible name `Calories` or `Kalorie`. |

## REQ-079 — Compact result presentation

**Statement:** WHILE results are visible at a 1920 × 1080 desktop viewport, the system shall show the centered selected-food card, a centered `Found substitutions` or `Znalezione zamienniki` heading, and all first-page cards without vertical scrolling.

| Attribute | Value |
| --- | --- |
| Type | Quality (Usability) |
| Status | Deprecated |
| Verification | Playwright: At 1920 × 1080, after a three-card result search, `scrollHeight` is not more than `clientHeight`; the selected-food card and substitutions heading are centered. |

**Notes:** Superseded by approved results design G in ISSUE-024; see REQ-096. The statement and verification above record the previous contract.

## REQ-080 — No Search loading spinner

**Statement:** WHILE a new search request is pending, the system shall not show a spinner below the Search control.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: During a controlled pending new-search request, no spinner is present below Search. |

## REQ-081 — Single card loading spinner

**Statement:** WHILE a Substitute Search request is pending, each visible selected-food card and result card shall show exactly one centered spinner in place of its non-image content; a valid local quantity commit starts no request and never leaves card values pending.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Deprecated |
| Verification | Not applicable. Phase 23 removes this spinner behavior. |

**Notes:** Deprecated because selected-food and result-card spinners are removed. There is no replacement requirement.

## REQ-082 — Pending MORE! control

**Statement:** WHILE a MORE! request is pending, the system shall keep the localized MORE! label visible and present the control as gray and non-operable.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Deprecated |
| Verification | Playwright: During a controlled pending MORE! request, the focused control keeps its localized label, has `aria-disabled=true`, uses the specified gray colors, and repeated activation starts no additional request. |

**Notes:** Superseded by approved results design G in ISSUE-024; see REQ-098. The statement and verification above record the previous contract.

## REQ-083 — Successful result-page focus

**Statement:** WHEN a new Search or MORE! request succeeds and renders one or more result cards, the system shall move keyboard focus to the localized results heading after it renders the result page.

| Attribute | Value |
| --- | --- |
| Type | Quality (Accessibility) |
| Status | Deprecated |
| Verification | Playwright: After a new Search, an intermediate MORE! page, and the last page, the localized results heading is the active element in English and Polish. |

**Notes:** Superseded by approved results design G in ISSUE-024; see REQ-101. The statement and verification above record the previous contract.

## REQ-084 — Zero-result focus

**Statement:** WHEN a new Search succeeds and renders zero result cards, the system shall move keyboard focus to the localized zero-result message after it renders the zero-result state.

| Attribute | Value |
| --- | --- |
| Type | Quality (Accessibility) |
| Status | Active |
| Verification | Component integration: A successful zero-item response renders zero cards and makes the localized zero-result message the active element in English and Polish. |

## REQ-085 — No successful-result live announcement

**Statement:** WHEN a successful result state loads, the system shall not send a result count or result-status message through a live region.

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Active |
| Verification | Accessibility check: Successful nonzero and zero-result transitions produce no result count or result-status live-region update while focus moves to the required result target. |

**Notes:** Existing loading, validation, and failure announcements remain unchanged.

## REQ-086 — Production Meal catalog

**Statement:** The production catalog shall contain only validated recipe-derived Meals. Ingredient records shall not enter application runtime data.

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Active |
| Verification | Production startup check: Suggestions, Substitution Search, and PostgreSQL contain only exported Meals and no Ingredient record. |

## REQ-087 — Production data attribution

**Statement:** The production Data Sources footer shall link to USDA FoodData Central and to the release manifest. The manifest link shall show the full production-data commit ID. The frontend shall not publish the aggregate catalog. The aggregate catalog shall not contain attribution or license notices.

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Deprecated |
| Verification | In English and Polish, the footer shows only the USDA FoodData Central link and the full commit ID linked to `/release.json`. The public `/catalog.json` URL returns 404. Aggregate metadata contains no attribution or license field. |

**Notes:** ISSUE-025 moves attribution from the footer to Sources. REQ-105–REQ-107 replace this contract, retaining production manifest access and catalog privacy.

## REQ-088 — Recipe composition

**Statement:** Each production Meal shall contain an ordered composition of resolved Ingredient IDs and positive retained gram quantities. Seasonings and leaveners shall appear in the recipe without contributing to meal weight or macros, even when measured.

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Active |
| Verification | Production-data validation and recipe review: Unknown IDs, repeated identical uses and nonpositive quantities fail. A named retained/discarded split succeeds. The recipe lists measured seasonings without counting them in the yield or Macro Profile. |

## REQ-089 — Agent-authored recipe steps

**Statement:** Each production Meal shall contain one or more ordered short agent-authored steps. Each step shall contain nonempty English and Polish instructions that describe the same action, quantities, times, and temperatures. Source instruction prose shall not be stored or published.

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Active |
| Verification | Production-data validation and review: Empty or single-language steps fail; a complete ordered bilingual fixture succeeds; no source instruction prose is emitted in either language. |

## REQ-090 — Stable production record identity

**Statement:** Each production Ingredient, Meal, and Food Family shall have one stable opaque positive ID. Git history shall record changes; records shall have no revision field.

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Active |
| Verification | Production-data validation: Valid stable IDs succeed. Nonpositive IDs and revision fields fail. |

## REQ-091 — Aggregate catalog interface

**Statement:** The source-agnostic application-owned aggregate catalog interface shall require exactly `schemaVersion: 1`, at least one Food Object in `foodObjects`, and zero or more Food Families in `foodFamilies`. It shall reject `dataCommit`, other provenance fields, and catalog-kind discriminators. Each Food Object shall contain its stable ID, localized names, Macro Profile, and Nutrition Basis and may contain one Serving, one source URL, one Food Family ID, and an optional nonempty string `imageKey`.

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Active |
| Verification | Catalog-schema validation: Version `1` synthetic catalogs with at least one Food Object succeed, including catalogs with no Food Families and with omitted or valid nonempty `imageKey`. Other schema versions, empty Food Object arrays, empty or nonstring `imageKey`, `dataCommit`, other provenance fields, catalog-kind discriminators, invalid records or references, and unknown fields fail without writing generated output. |

**Notes:** Phase 30 release verification and the Phase 31 pinned-submodule launcher retain ownership of production provenance and attribution outside the generic catalog contract.

## REQ-092 — Numeric entry precision

**Statement:** The selected-food numeric editors shall accept positive whole g/ml and kcal, Serving counts with up to two decimal places, and macronutrients with up to one decimal place, with decimal comma or dot separators.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Browser integration: Accepted entries commit; empty, nonpositive, malformed, exponent, excess-precision, and over-limit entries fail without clamping. Quantity limits use the advertised active unit; nutrient targets use the base-unit limit scaled by the profile. |

## REQ-093 — Canonical portion editing

**Statement:** WHEN a selected-food quantity, calorie, protein, carbohydrate, or fat edit commits, the browser shall scale one unrounded canonical base portion and synchronously reproject all accumulated substitutes as equal-calorie matches without an HTTP request or a change to the food profile, ranking, similarity, focus, or card reveal state.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Browser integration: Each editor updates every loaded page proportionally, including while pagination is pending or failed; new cards use the latest portion. Unchanged focus and blur preserve the exact underlying amount. |

## REQ-094 — Editor commit and cancellation

**Statement:** The numeric editors shall commit on Enter or blur, cancel on Escape, retain draft and focus with a localized error on invalid Enter, and restore the last committed value with a localized error on invalid blur.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Browser integration: Exercise each outcome in English and Polish. True zero-profile values are read-only; positive values rounded to zero remain editable. |

## REQ-095 — Amount-preserving unit control

**Statement:** WHERE a selected food has a Serving, its header shall expose one whole-pill native button that switches between g/ml and ea without changing the canonical portion, including amounts beyond a rounded or floored Serving limit.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Browser integration: Every hit point switches units; both labels remain visible; aria-pressed means Servings active; the localized accessible name is Servings/Porcje. Space and Enter work. Pointer use retains logical focus without a persistent outline; keyboard focus has an outline. Foods without Servings have fixed units and no toggle. |

## REQ-096 — Results card presentation

**Statement:** The selected food and substitutes shall use the same 28 px rounded cards in one centered vertical list with a maximum width of 920 px.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Browser inspection: Below 640 px a square image is above details; at 640 px and wider it is on the left at 38% width. At 1024 px and wider names are 30 px, summary values 24 px, and bottom-aligned macros 18 px; smaller names and summaries are 18 px. Centered headings read Selected food/Wybrany produkt and Substitutes/Zamienniki. No rank labels or decorative slogans appear. The summary is quantity/unit, a separator, and kcal; substitute similarity is a right-aligned percentage with a localized accessible name. |

## REQ-097 — Accumulated pagination

**Statement:** WHEN the bottom sentinel enters the viewport and another page exists, the browser shall append the next page once without removing older cards or showing a MORE control.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Browser integration: IntersectionObserver starts one request per pending page; all earlier IDs remain, the last page stops pagination, and a new search resets accumulated pages and the local portion. |

## REQ-098 — Pagination loading indication

**Statement:** WHILE a next-page request or explicit retry is pending, the browser shall show a centered pagination spinner until both the response has settled and at least one second has elapsed after the spinner paints.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Deprecated |
| Verification | Browser timing: Fast and delayed responses and retries obey both conditions. No visual spinner appears below Search or inside any selected-food or substitute card; card reverses contain only reverse art and localized loading text. |

**Notes:** ISSUE-027 replaces the spinner with a loading card. REQ-117 keeps the same timing.

## REQ-099 — Pagination failure and retry

**Statement:** IF a next-page request fails, THEN the browser shall retain all loaded cards and the editable portion and expose a localized explicit retry without automatic retry or focus movement.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Browser integration: An outage retains IDs and edits; only Try again/Spróbuj ponownie starts the retry, with the same loading card minimum interval. |

## REQ-100 — Image-ready card reveal

**Statement:** Each selected-food and substitute card shall paint its reverse before an 800 ms flip after its image successfully decodes, using the X axis at 640 px and wider and the Y axis below 640 px.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Browser integration: Cached and appended images obey image.decode readiness and reverse paint. Local edits do not replay the flip. Reduced motion reveals after readiness without movement. A failed image decodes the bundled placeholder; if that also fails, localized Image unavailable/Obraz niedostępny replaces the broken image. The hidden front is inert until reveal completes. No fade or in-card visual spinner is present. |

## REQ-101 — Results focus

**Statement:** WHEN a new search succeeds with substitutes, the browser shall focus the selected-food heading; pagination and failures shall not move focus or scroll to a heading.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Browser integration: First success focuses the selected-food heading, zero success focuses the zero-result message, appended pages preserve focus and scroll position, and unrevealed card inputs cannot receive focus. |

## REQ-102 — Results typography and editors

**Statement:** Results nutrition values shall use locally bundled Source Serif 4, and selected-food editors shall use native text inputs styled as underlined numbers sized to their rendered text width.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Browser inspection: No remote font dependency exists. Inter headings and other existing UI fonts remain. Editors have no boxes; hover text and underline are sage, and focused values are bold mint. Whole g/ml and kcal, up-to-one-decimal macros, and up-to-two-decimal ea displays omit trailing zeros. |

## REQ-103 — Wordmark navigation

**Statement:** On `/` (in every Search state), `/sources`, `/meals/:id`, `/meals/:id/substitutions`, `/macro-search`, and `/macro-search/substitutions`, the `obiad` wordmark shall open a native disclosure with links to Meal search/Szukaj potraw at `/`, Macro search/Szukaj makro at `/macro-search`, and Sources/Źródła at `/sources`.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: Tab to the summary named `obiad — menu` and press Enter. The three links expose the agreed localized names and destinations. Every link performs full-page navigation; each destination also works by direct entry and reload. Escape and a click outside dismiss the disclosure. |

## REQ-104 — Interface Language disclosure

**Statement:** Both pages shall offer the Interface Language choice in a second native disclosure.

| Attribute | Value |
| --- | --- |
| Type | Quality (Accessibility) |
| Status | Active |
| Verification | Playwright: The summary shows EN or PL and a chevron; its accessible name is exactly `Interface language` or `Język interfejsu`. Tab and Enter open it and activate either English or Polski. Only the current language button has `aria-pressed="true"`. Selection updates the page, closes the disclosure, and returns focus to its summary. Escape and a click outside also dismiss it. |

## REQ-105 — Public source lists

**Statement:** In every build, `/sources` shall show separate vertical lists of food and recipe source links in the active Interface Language.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Browser inspection: In development and production, Foods/Składniki lists the approved food sources (including USDA FoodData Central); Recipes/Przepisy lists the recipe sources. Neither page has a footer. |

## REQ-106 — Production release link

**Statement:** Only a production data release shall add a link on `/sources` to `/release.json`, labeled with the full `VITE_DATA_COMMIT`.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Browser integration: Without a release, the two lists remain and no manifest link appears. With a release, the link text equals the full data commit and following it retrieves the manifest. Neither page requests the manifest before activation. |

## REQ-107 — Private aggregate catalog

**Statement:** The frontend shall not publish the aggregate catalog.

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Active |
| Verification | Release inspection: The public `/catalog.json` returns 404. Neither page requests the catalog. Catalog-schema validation rejects aggregate attribution and license fields; public source credits live on `/sources`, not in the aggregate. |

## REQ-108 — Ranked suggestion count

**Statement:** WHEN a focused search field contains an accepted, nonempty Search Query, the system shall show the first 50 ranked Food Objects, or all ranked Food Objects if the catalog contains fewer than 50.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Repository and HTTP integration fixtures with 51 identically named Food Objects assert exactly IDs 1–50 in stable rank order. Existing fixtures verify every result when fewer than 50 exist. |

## REQ-109 — Suggestion row height

**Statement:** Each suggestion option is `36px` high: use a `24px` line height and `6px` of padding above and below.

| Attribute | Value |
| --- | --- |
| Type | Constraint |
| Status | Active |
| Verification | Browser inspection: Each visible listbox option measures 36 CSS px high. Its padding-block is 6 CSS px and its computed line-height is 24 CSS px. |

## REQ-110 — Meal page substitute entry

**Statement:** A meal page at `/meals/:id` shall contain no Search field and shall show one localized `Find substitutes for this meal` or `Znajdź zamienniki dla tego dania` link immediately below its nutrition card and before its ingredients section.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: English and Polish meal pages show the exact link between the nutrition card and the ingredients section and no combobox. |

## REQ-111 — Substitution history and direct access

**Statement:** A suggestion selection shall create a normal history entry for `/meals/:id`. The meal-page link shall create a normal history entry for `/meals/:id/substitutions`. Browser Back from a substitution view shall return to its meal page and then to the previous search context. Back to an earlier substitution view shall restore its loaded result pages and scroll position. Direct visits and refreshes of meal and substitution URLs shall work without earlier search state. Meal names on substitution cards shall open their meal pages.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: Direct visits and reloads of both URLs work; Back restores paged results and scroll without a new request; a link opened from restored results starts a fresh catalog-default search; substitute-card names are meal links. |

## REQ-112 — Scrollable suggestions

**Statement:** WHEN suggestions exceed the visible panel, the system shall provide native scrolling to every returned suggestion without a visible scrollbar. The panel shall not exceed eight rows on a normal desktop viewport or the visible space between Search and the visual viewport bottom minus 16px. The system shall show an inner shadow at each boundary that has more content in that direction.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: Desktop wheel, mobile touch, and Arrow keys reach hidden suggestions and return to the top. Shadows follow the scroll position and disappear at their limits. Viewport resize and rotation preserve the 16px bottom gap, overscroll does not move the page, and no scrollbar is visible. |

## REQ-113 — Feeling lucky meal navigation

**Statement:** On `/` only, the system shall show one localized `I'm feeling lucky` or `Szczęśliwy traf` button below Search. The button shall use the centered outlined-pill style of `Find substitutes for this meal`, including its minimum height, typography, spacing, hover state, and keyboard focus state. WHEN a visitor activates it by pointer, touch, Enter, or Space, the browser shall select one Food Object ID uniformly at random from the complete valid catalog ID list embedded at build time, ignore Search text, and immediately create a normal history entry at `/meals/:id`. It shall start no random-food, suggestion, or Substitution Search request and show no pending or request-error state. Every embedded ID shall be eligible, including IDs without a recipe and the previously selected ID. While the suggestion panel is open, the button shall be hidden; closing the panel shall restore it.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: The English and Polish labels appear below Search with the reference pill styling and do not appear on meal, substitution, or sources pages. Click, tap, Enter, and Space open a valid `/meals/:id` history entry with no API request. Random bounds select the first and last embedded IDs; repeated activation can reuse an ID; Search text does not change the selected ID. Mobile portrait and landscape hide the button while suggestions are open and restore it on Escape. |

## REQ-114 — Macro search form and history

**Statement:** `/macro-search` shall show one form with the localized heading `Define macronutrient values for your meal per 100 g.` or `Określ wartości makroskładników swojego dania na 100 g.`, three side-by-side numeric protein, carbohydrate, and fat columns with fixed `g` units, and a `Search` or `Szukaj` submit button. The fields shall start empty and accept a decimal dot or comma with at most one decimal place while rejecting signs, scientific notation, non-numeric text, negative values, and more than one decimal place. Every field is required. Each value shall be at least 0 g, and the sum shall be greater than 0 g and at most 100 g; individual zero values are valid. The form shall show no errors before interaction, validate a field after blur and while its touched value changes, and keep Search disabled while the form is incomplete or invalid. The form shall show field and group errors below the Search button without moving the button. Each field error shall name the field. The form shall underline the affected input in red.

WHEN a valid profile is submitted, the browser shall replace the current form history entry with `/macro-search?protein=…&carbohydrates=…&fat=…`, push `/macro-search/substitutions?protein=…&carbohydrates=…&fat=…`, and start page `0` of one profile-based Substitution Search. URLs use canonical decimal-dot values. Direct entry and refresh reconstruct the profile from the URL; a valid results URL starts the request without earlier application state, and browser Back from results opens the populated form. Invalid URL values show validation errors and start no request.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: English and Polish exercise the exact copy, three-column geometry at desktop and mobile widths, the accepted and rejected input grammar, touched-field validation, every group bound, disabled Search, both history entries, direct entry, refresh, Back restoration, and invalid URLs with zero profile requests. |

## REQ-115 — Profile-based substitution search

**Statement:** The system shall expose `POST /api/v1/substitutes/search-by-profile` with the closed request body `{ macroProfile: { protein, carbohydrate, fat }, pageIndex }`. The backend shall independently require every profile member to be a finite nonnegative number and their sum to be greater than 0 and at most 100. It shall treat the profile as transient with no Food Object ID or Food Family, search every catalog Food Object without input or Food Family exclusion, and reuse full-precision Nutritional Similarity, deterministic tie order, three-item pages, eligibility counts, and page validation. The response shall echo the profile and page index, report the eligible count and whether more pages exist, and return the existing substitute-item data. The meal substitution endpoint and response contract remain unchanged. Meal and profile searches share one ranking and paging implementation.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Repository and HTTP integration: Every catalog object is eligible for a transient profile, including catalog-search input and Food Family members; profile bounds and structural failures use stable codes and fields; result IDs, tie order, similarity percentages, three-item pages, `hasMore`, and page errors match the shared ranking rules; the existing meal endpoint remains unchanged. |

## REQ-116 — Custom meal substitution results

**Statement:** A macro substitution view shall show no search form, retain the `Selected food` or `Wybrany produkt` and `Substitutes` or `Zamienniki` headings, and name the selected card `Your Meal` or `Twoja potrawa` with the bundled placeholder image. The custom meal shall have no meal-page link and shall initialize to `100 g` with grams only and no Serving or millilitre control. Initial calories shall be `4 * protein + 4 * carbohydrates + 9 * fat`. The selected-food quantity, calorie, and macro editors and their validation behavior are reused. Result-card edits shall change only the local equal-calorie portion projection; they shall not change the submitted per-100 g profile, start requests, or rerank substitutes. Existing substitute cards, pagination, animations, retries, and localized failure states are reused.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Playwright: English and Polish results show the agreed headings, custom name, placeholder, fixed `100 g`, derived calories, no meal link, and no unit toggle; quantity, calorie, and macro edits reproject every loaded card without a request or a change in order or similarity; page failures and retries keep the custom selected card and accumulated results. |

## REQ-117 — Loading card for more results

**Statement:** WHEN a next-page request or explicit retry starts, the browser shall show one loading card below the retained results until the request ends and at least one second has elapsed since the card first painted.

| Attribute | Value |
| --- | --- |
| Type | Behavior |
| Status | Active |
| Verification | Browser integration: Fast and delayed responses, failures, and retries meet both timing conditions. The loading card and card backs show the same centered sage bowl with three rising steam waves on a plain surface. The steam stays still with reduced motion. Screen readers receive localized loading text. |
