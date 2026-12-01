<script lang="ts">
  import {
    getDictionary,
    interfaceLanguages,
    type InterfaceLanguage,
  } from "../../i18n";
  import { interfaceLanguage } from "../../interfaceLanguage";

  const active = $derived($interfaceLanguage);
  const dictionary = $derived(getDictionary(active));

  function select(language: InterfaceLanguage): void {
    interfaceLanguage.set(language);
  }
</script>

<div
  role="group"
  aria-label={dictionary.interfaceLanguage()}
  class="inline-flex items-center gap-0.5 rounded-full border border-current/20 p-0.5"
>
  {#each interfaceLanguages as language (language)}
    <button
      type="button"
      lang={language}
      aria-pressed={active === language}
      onclick={() => select(language)}
      class="cursor-pointer rounded-full px-2.5 py-1 font-data text-xs font-medium uppercase transition-colors duration-200 {active ===
      language
        ? 'bg-dark-primary text-dark-text-on-bright'
        : 'text-current/70 hover:bg-current/10'}"
    >
      {language}
    </button>
  {/each}
</div>
