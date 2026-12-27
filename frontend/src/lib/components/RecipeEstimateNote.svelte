<script lang="ts">
  import type { Messages } from "../i18n";
  import FloatingNote from "./FloatingNote.svelte";

  let { dictionary }: { dictionary: Messages } = $props();
  const noteId = $props.id();
  let marker = $state<HTMLButtonElement>();
  let visible = $state(false);
</script>

<span
  role="group"
  onpointerleave={(event) => {
    if (
      event.pointerType === "mouse" &&
      !event.currentTarget.matches(":focus-within")
    )
      visible = false;
  }}
>
  <button
    bind:this={marker}
    type="button"
    class="inline-flex size-6 items-center justify-center rounded-full border border-current text-sm font-bold text-dark-secondary focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-dark-primary"
    aria-label={dictionary.estimatedAmount()}
    aria-describedby={visible ? noteId : undefined}
    onpointerenter={(event) => {
      if (event.pointerType === "mouse") visible = true;
    }}
    onfocus={() => (visible = true)}
    onblur={() => (visible = false)}
    onclick={(event) => {
      event.currentTarget.focus();
      visible = true;
    }}>!</button
  >
  {#if visible && marker}
    <FloatingNote
      id={noteId}
      anchor={marker}
      text={dictionary.estimationNote()}
      ondismiss={() => (visible = false)}
    />
  {/if}
</span>
