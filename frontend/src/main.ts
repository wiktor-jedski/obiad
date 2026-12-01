import { mount } from "svelte";
import "./app.css";

import "./lib/interfaceLanguage";
import App from "./App.svelte";
import PrototypeApp from "./lib/components/redesign-prototype/PrototypeApp.svelte";
import { readSearchReturn } from "./lib/searchReturn";
import { interactionState } from "./lib/interactionState";
import { restoreSubstitutionPage } from "./lib/substitutionSearch";
import { readVariantParam } from "./lib/components/redesign-prototype/variant";

const restored = readSearchReturn();
if (restored) {
  interactionState.restore(restored.interaction);
  restoreSubstitutionPage(restored.pages[restored.interaction.pageIndex]);
}

// The prototype surface only exists in development builds.
const variant = import.meta.env.DEV ? readVariantParam() : undefined;

if (variant) {
  mount(PrototypeApp, { target: document.getElementById("app")! });
} else {
  mount(App, {
    target: document.getElementById("app")!,
    props: { restored },
  });
}
