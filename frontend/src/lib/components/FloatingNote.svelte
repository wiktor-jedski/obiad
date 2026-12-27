<script lang="ts">
  let {
    anchor,
    text,
    id,
    ondismiss,
  }: {
    anchor: HTMLElement;
    text: string;
    id?: string;
    ondismiss: () => void;
  } = $props();

  function position(note: HTMLSpanElement) {
    const viewport = window.visualViewport;
    const left = (viewport?.offsetLeft ?? 0) + 8;
    const top = (viewport?.offsetTop ?? 0) + 8;
    const width = (viewport?.width ?? window.innerWidth) - 16;
    const bottom = top + (viewport?.height ?? window.innerHeight) - 16;
    const box = anchor.getBoundingClientRect();
    const above = box.top - top;
    const below = bottom - box.bottom;
    note.style.maxWidth = `min(24rem, ${width}px)`;
    note.style.maxHeight = `${Math.max(above, below)}px`;
    note.showPopover();
    const size = note.getBoundingClientRect();
    const center = box.left + (box.width - size.width) / 2;
    note.style.left = `${Math.max(left, Math.min(center, left + width - size.width))}px`;
    note.style.top = `${below >= size.height ? box.bottom : box.top - size.height}px`;

    function outside(event: Event) {
      const path = event.composedPath();
      if (path.includes(note)) {
        if (event.type === "pointerdown") event.preventDefault();
      } else if (event.type === "scroll") {
        // Keyboard navigation can queue a scroll before opening the note.
        if (anchor.getBoundingClientRect().top !== box.top) ondismiss();
      } else if (!path.includes(anchor)) {
        ondismiss();
      }
    }

    function escape(event: KeyboardEvent) {
      if (event.key === "Escape") {
        event.preventDefault();
        event.stopPropagation();
        ondismiss();
      }
    }

    const controller = new AbortController();
    const options = { capture: true, signal: controller.signal };
    document.addEventListener("keydown", escape, options);
    document.addEventListener("pointerdown", outside, options);
    document.addEventListener("scroll", outside, options);
    viewport?.addEventListener("resize", ondismiss, options);
    viewport?.addEventListener("scroll", ondismiss, options);
    return { destroy: () => controller.abort() };
  }
</script>

<span
  {id}
  use:position
  popover="manual"
  role="tooltip"
  class="fixed inset-auto m-0 w-max overflow-y-auto rounded-lg border border-dark-secondary bg-dark-surface px-3 py-2 text-left text-sm wrap-anywhere whitespace-normal text-dark-text-primary shadow-lg"
  >{text}</span
>
