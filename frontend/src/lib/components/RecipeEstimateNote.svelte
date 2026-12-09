<script lang="ts">
  import type { Messages } from "../i18n";

  let { dictionary }: { dictionary: Messages } = $props();
  const noteId = $props.id();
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
    type="button"
    class="inline-flex size-6 items-center justify-center rounded-full border border-current text-sm font-bold text-dark-secondary focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-dark-primary"
    aria-label={dictionary.estimatedAmount()}
    aria-describedby={noteId}
    onpointerenter={(event) => {
      if (event.pointerType === "mouse") visible = true;
    }}
    onfocus={() => (visible = true)}
    onblur={() => (visible = false)}
    onclick={(event) => {
      event.currentTarget.focus();
      visible = true;
    }}
    onkeydown={(event) => {
      if (event.key === "Escape") visible = false;
    }}>!</button
  >
  <span
    id={noteId}
    role="tooltip"
    hidden={!visible}
    class="text-sm text-dark-secondary"
  >
    {dictionary.estimationNote()}
  </span>
</span>
