import { get } from "svelte/store";
import { mount } from "svelte";
import "./app.css";

import "./lib/interfaceLanguage";
import App from "./App.svelte";
import { mealNames } from "./lib/recipes";
import { readSearchReturn } from "./lib/searchReturn";
import { interactionState } from "./lib/interactionState";
import { parseRoute } from "./lib/route";
import { restoreSubstitutionPage } from "./lib/substitutionSearch";
import { interfaceLanguage } from "./lib/interfaceLanguage";

const route = parseRoute(window.location.pathname);
const restored = readSearchReturn(route);
if (restored) {
  interactionState.restore(restored.interaction);
  const page = restored.pages[restored.interaction.pageIndex];
  if (page !== undefined) restoreSubstitutionPage(page);
} else if (route.name === "substitutions") {
  interactionState.startSubstitution(
    route.mealId,
    mealNames(route.mealId),
    get(interfaceLanguage),
  );
}

mount(App, {
  target: document.getElementById("app")!,
  props: { restored },
});
