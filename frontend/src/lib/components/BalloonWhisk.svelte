<svelte:options namespace="svg" />

<script lang="ts">
  let { wireColor }: { wireColor?: string } = $props();
</script>

<g
  stroke="#342d27"
  stroke-width="2.6"
  stroke-linejoin="round"
  stroke-linecap="round"
>
  <path
    d="M-3 -29 C-23 -5 -12 1 0 2 C13 1 18 -8 3 -29Z"
    fill="none"
    stroke={wireColor}
    stroke-width="2.8"
  />
  <path
    d="M-1 -29 Q-10 -5 -1 2 M1 -29 Q9 -8 1 2"
    fill="none"
    stroke={wireColor}
    stroke-width="1.8"
  />
  <path d="M-4 -32 h8 v7 h-8z" fill="#95a9a5" />
  <rect x="-5" y="-76" width="10" height="45" rx="5" fill="#bb7849" />
  <path d="M-1 -68 v25" fill="none" stroke="#daa372" stroke-width="2" />
</g>
