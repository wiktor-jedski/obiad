<svelte:options namespace="svg" />

<script module lang="ts">
  /** Pad Thai's wok (centered on its cooking surface), burner and small prep bowl. */
  export { burner, wok, bowl };
</script>

{#snippet burner(heat: number)}
  <path
    d="M83 178 Q144 169 209 178 L218 184 V188 Q146 196 73 187 V184Z"
    fill="#605b58"
  />
  <path
    d="M83 184 Q144 190 208 184"
    fill="none"
    stroke="#ad9e8f"
    stroke-width="1.7"
  />
  {#if heat > 0}
    {#each [-43, -29, -15, 0, 15, 29, 43] as dx (dx)}
      <g
        transform="translate({144 + dx} {183 -
          dx * dx * 0.002}) scale(1 {heat})"
      >
        <path
          d="M-6 0 Q-8 -4 -4 -10 Q0 -14 0 -19 Q8 -12 6 -3 Q5 1 0 2Z"
          fill="#e68d48"
          stroke-width="1.4"
        />
        <path d="M-2 0 Q-3 -5 1 -10 Q5 -4 2 0Z" fill="#ffe490" stroke="none" />
      </g>
    {/each}
  {/if}
  <path d="M91 176 v-8 h9 v8 M188 176 v-8 h9 v8" fill="#736f67" />
{/snippet}

{#snippet wok(oil: number)}
  <!-- A loop on the far side and a long wooden grip on the near side. -->
  <path
    d="M-85 -5 Q-106 -16 -111 -8 Q-115 -1 -88 4"
    fill="none"
    stroke-width="7"
  />
  <path
    d="M-85 -5 Q-106 -16 -111 -8 Q-115 -1 -88 4"
    fill="none"
    stroke="#a49683"
    stroke-width="3.2"
  />
  <path d="M82 -1 L108 -14 L114 -7 L89 10Z" fill="#a6a298" />
  <path
    d="M103 -14 L148 -38 Q154 -40 157 -34 Q159 -29 153 -25 L110 -4 Q103 -6 103 -14Z"
    fill="#b9764d"
  />
  <path d="M114 -15 l32 -16" stroke="#e4ad79" fill="none" stroke-width="2" />
  <path
    d="M-94 -1 Q-88 36 -44 52 C-17 64 20 64 47 50 Q86 32 94 -1Z"
    fill="#536368"
  />
  <path
    d="M-78 18 Q-64 39 -41 44 M-32 47 l12 3"
    stroke="#91a19d"
    fill="none"
    stroke-width="3.5"
  />
  <path d="M17 56 Q50 52 68 32" stroke="#36474c" fill="none" stroke-width="2" />
  <ellipse rx="94" ry="25.5" fill="#b4b5a6" />
  <ellipse rx="89.3" ry="21.7" fill="#465154" stroke-width="1.6" />
  <path
    d="M-78 -4 Q-59 -15 -30 -15 M40 -12 q18 2 27 6"
    stroke="#728080"
    stroke-width="1.6"
    fill="none"
  />
  {#if oil > 0}
    <g transform="scale({oil} {0.5 + 0.5 * oil})" stroke-width="1.2">
      <path
        d="M-67 2 C-64 -5 -45 -6 -30 -7 Q-12 -13 10 -8 C29 -7 44 -12 61 -3 Q76 5 55 8 Q37 10 25 9 C5 15 -18 9 -29 10 Q-53 11 -67 2Z"
        fill="#b19654"
        stroke="#877347"
      />
      <path
        d="M-54 1 q12 -4 21 -4 M22 6 l12 -1 M46 -3 l7 2"
        stroke="#ffe59c"
        stroke-width="2"
        fill="none"
      />
    </g>
  {/if}
{/snippet}
{#snippet bowl(liquid = "", amount = 1)}
  <path d="M-30 0 Q-27 17 -12 22 Q0 25 12 22 Q27 17 30 0Z" fill="#71a295" />
  <path d="M-23 7 q6 8 14 10" stroke="#b7d5b9" stroke-width="2" fill="none" />
  <ellipse rx="30" ry="8.6" fill="#e8dfbf" />
  <ellipse
    rx="25.7"
    ry="5.6"
    fill="#c8baa0"
    stroke="#aa9a7d"
    stroke-width="1.2"
  />
  {#if liquid && amount > 0}
    <g transform="scale({0.6 + 0.4 * amount} {amount})">
      <ellipse cy="0.8" rx="25" ry="4.8" fill={liquid} stroke="none" />
      <path
        d="M-16 0 q4 -2 12 -2"
        fill="none"
        stroke="#ffda99"
        stroke-width="1.1"
      />
    </g>
  {/if}
{/snippet}
