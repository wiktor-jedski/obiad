<script lang="ts">
  import { foodPlaceholderUrl, resolveFoodImage } from "../../assets";

  let {
    imageKey,
    alt,
    class: className = "",
  }: {
    imageKey?: string;
    alt: string;
    class?: string;
  } = $props();

  const source = $derived(resolveFoodImage(imageKey));

  function onError(event: Event): void {
    const image = event.currentTarget;
    if (image instanceof HTMLImageElement) image.src = foodPlaceholderUrl;
  }
</script>

<img
  src={source}
  {alt}
  loading="lazy"
  decoding="async"
  onerror={onError}
  class={className}
/>
