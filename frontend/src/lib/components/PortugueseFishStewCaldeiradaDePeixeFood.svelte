<svelte:options namespace="svg" />

<script module lang="ts">
  import PaellaCatch from "./PaellaCatch.svelte";
  import { portion } from "./FishInGreekStyleFood.svelte";
  export { clam, mantle, arms, ring, seaBite, tomato, codBite };
  export type Catch = "squid" | "tentacles" | "prawn" | "clam" | "mussel";
  const shell =
    "M-14 3 C-15 -4 -7 -12 1 -12 C9 -13 17 -8 17 -2 Q18 6 9 10 Q1 14 -6 9 L-14 6Z";
  const tube =
    "M-47 -13 Q-33 -20 -10 -18 Q27 -19 48 -9 Q59 -3 56 1 Q37 16 6 17 Q-22 20 -46 15 Q-52 3 -47 -13Z";
</script>

{#snippet clamFace()}
  <path d={shell} fill="#c7afa1" stroke="#79655e" stroke-width="1.5" />
  <path
    d="M-11 4Q-7 -4 1 -9 M-10 5Q-4 -1 8 -8 M-8 7Q3 3 12 -5 M-7 8Q6 8 14 0"
    fill="none"
    stroke="#9f8678"
    stroke-width="1.2"
  />
  <path
    d="M-9 -2 Q1 -11 9 -7 M2 9 q9 -2 12 -8"
    fill="none"
    stroke="#ead8b8"
    stroke-width="1.5"
  />
{/snippet}
{#snippet clam(open: number)}
  {@render clamFace()}
  {#if open > 0}
    <g opacity={open}
      ><path
        d="M-11 4Q-3 -9 8 -7Q19 -4 11 4Q2 12 -9 6Z"
        fill="#f2d9bf"
        stroke="#99746d"
      /><path
        d="M-7 4 Q-4 -4 2 -3 Q6 -7 9 -3 Q12 1 4 5 Q0 8 -7 4Z"
        fill="#e6b282"
        stroke="#ac8266"
        stroke-width="1"
      /></g
    >
    <g transform="rotate({-39 * open} -12 5) scale(1 {1 - 0.23 * open})"
      >{@render clamFace()}</g
    >
  {/if}
{/snippet}
{#snippet mantle(skin: number)}
  <path d={tube} fill="#eee3e1" stroke="#947f88" stroke-width="1.8" />
  <path
    d="M-41 -9Q-19 -15 -3 -12M-29 12Q8 16 37 2"
    fill="none"
    stroke="#cdb9bd"
    stroke-width="2"
  />
  {#if skin > 0}<g opacity={skin}>
      <path
        d="M16 -14 Q34 -31 49 -20 L55 -5 Q60 11 46 22 Q30 18 18 12Z"
        fill="#bc929b"
        stroke="#927681"
      />
      <path d={tube} fill="#cba8b1" stroke="#847480" />
      <path
        d="M-39 -8 q2 -2 3 0 m9 -4 2 0 m8 7 3 -1 m8 -5 2 .3 m6 7 2 -1 m10 1 3 -1 m9 -2 2 0 m-55 12 3 0 m15 3 3 0"
        stroke="#997582"
        fill="none"
        stroke-width="2.3"
      />
    </g>{/if}
  <ellipse
    cx="-46"
    cy="1"
    rx="4.2"
    ry="14"
    fill="#d5c1c6"
    stroke="#937d85"
    stroke-width="1.2"
  />
{/snippet}
{#snippet arms(cook = 0)}
  <g fill="none" stroke-linecap="round">
    {#each [-10, -5, 0, 5, 10] as a (a)}
      <path
        d="M0 {a * 0.3} q-11 {a - 4} -21 {a + 3} t-15 {a * 0.7 - 1}"
        stroke="#9d7c88"
        stroke-width="3.4"
      />
      <path
        d="M0 {a * 0.3} q-11 {a - 4} -21 {a + 3} t-15 {a * 0.7 - 1}"
        stroke={"hsl(338 30% " + (81 + 12 * cook) + "%)"}
        stroke-width="1.7"
      />
    {/each}
    <path
      d="M-13 -6Q-5 -5 -2 -8Q5 -7 5 -1L4 5Q-4 9 -14 5Q-7 0 -13 -6Z"
      fill={"hsl(338 29% " + (80 + 13 * cook) + "%)"}
      stroke="#a98a92"
      stroke-width="1.2"
    />
  </g>
{/snippet}
{#snippet ring(cook: number)}
  <g stroke-width="1.2">
    <path
      d="M-14 1 C-15 -6 -5 -11 5 -10 C16 -10 19 -3 14 3 C8 11 -10 12 -14 4Z M-8 1 C-6 7 5 5 9 .5 Q13 -5 5 -5 Q-2 -6 -8 1Z"
      fill-rule="evenodd"
      fill={"hsl(" + (337 + 46 * cook) + " 32% " + (80 + 15 * cook) + "%)"}
      fill-opacity={0.72 + 0.28 * cook}
      stroke="#ac9695"
    />
    <path d="M-12 2 Q-6 8 6 4" fill="none" stroke="#fcf3df" />
  </g>
{/snippet}
{#snippet seaBite(kind: Catch, cook: number, open = cook)}
  {#if kind === "clam"}{@render clam(open)}
  {:else if kind === "mussel"}<PaellaCatch kind="mussel" {open} />
  {:else if kind === "squid"}{@render ring(cook)}
  {:else if kind === "tentacles"}<g transform="translate(7 0) scale(.69)"
      >{@render arms(cook)}</g
    >
  {:else}<PaellaCatch kind="shrimp" cooked={cook} />{/if}
{/snippet}
{#snippet codBite(i: number, cook: number)}
  <g
    transform="scale(.60 .57)"
    style:filter={"brightness(" + (1 + 0.11 * cook) + ")"}
    >{@render portion(i % 3)}</g
  >
  {#if cook > 0 && i % 3 !== 0}<path
      d="M-10 -2 q7 0 11 -6 m-6 10 q7 0 13 -7"
      fill="none"
      stroke="#c0b9a2"
      stroke-width={1.8 * cook}
    />{/if}
{/snippet}
{#snippet tomato(crush: number, stew: number)}
  <g transform="scale({1 - 0.18 * crush} {1 - 0.67 * crush}) rotate(-12)">
    <path
      d="M-18 -1 Q-17 -11 -4 -12 Q9 -13 16 -7 Q22 -1 14 7 Q4 15 -7 11 Q-19 8 -18 -1Z"
      fill="#ca5039"
      stroke="#8d4431"
      stroke-width="1.5"
    />
    <path
      d="M-13 -2 Q-11 -7 -4 -8 M2 8q9 0 11 -6"
      stroke="#f19a70"
      fill="none"
      stroke-width="2"
    />
  </g>
  {#if crush > 0}<g opacity={crush} transform="scale({1 + stew * 0.18} 1)">
      <path
        d="M-18 2 q-8 -3 -5 -5 q5 -2 11 0 l6 -2 7 3 10 -2 7 2 q9 5 -1 7 l-11 -1 -8 3 -10 -2 -5 2 q-9 -2 -1 -5Z"
        fill="#cd5636"
        stroke="#b04a31"
        stroke-width="1"
      />
      <path
        d="m-15 -1 4 1 m7 2 3 -1 m6 0 4 1 m5 0 2 -1"
        stroke="#efb779"
        stroke-width="1.8"
        fill="none"
      />
    </g>{/if}
{/snippet}
