<svelte:options namespace="svg" />

<script module lang="ts">
  import Skillet from "./Skillet.svelte";
  import SoupVessel from "./SoupVessel.svelte";
  import { sites } from "./MejadraKitchen.svelte";

  export { die, saucepan, flake };
  export const pasta = sites(41);
  export const ham = sites(20);
  export const cheese = sites(72);
  export const seasoning = sites(22);
  export const cream = "#fff0d3";
  export const sauce = "#df9468";
</script>

{#snippet die(i: number)}
  <g stroke="#a65e59" stroke-width="1.05">
    <path d="M-5.8 -.8 l3.6 -3.8 8 .1 -3.6 3.8Z" fill="#f2aca3" />
    <path d="M-5.8 -.8 l8 .1 v5.8 l-8 -.6Z" fill="#dd8d84" />
    <path
      d="M2.2 -.7 l3.6 -3.8 v5.8 l-3.6 3.8Z"
      fill={i % 4 === 0 ? "#bd6d61" : "#cc7a74"}
    />
    <path
      d="M-2.7 -.8 q1.2 -1.6 3.3 -2 M-3.6 2 l1.6 .1"
      fill="none"
      stroke="#ffd6bd"
      stroke-width="1"
    />
  </g>
{/snippet}

{#snippet flake(i: number, herb: boolean)}
  {#if herb}
    <path
      d={i % 3
        ? "M-2.8 1.1 Q-2.2 -1.8 2.5 -1.5 Q2.1 .9 -1.5 1.7Z"
        : "m-2 -1.4 4.5 .8 -.5 1.6 -4 -.9Z"}
      fill={i % 2 ? "#657540" : "#84834b"}
      stroke="#586137"
      stroke-width=".45"
    />
  {:else}
    <ellipse
      rx={i % 3 ? 1.4 : 1.9}
      ry="1.1"
      fill={i % 2 ? "#b54a2b" : "#c96236"}
      stroke="none"
    />
  {/if}
{/snippet}

<!-- Same deep pot body and long skillet grip as the milk pan. Origin is the liquid surface. -->
{#snippet saucepan(id: string, level: number, color: string, tilt = 0)}
  <defs>
    <clipPath id="{id}-body"
      ><ellipse cx="160" cy="112" rx="66.3" ry="20.3" /><path
        d="M94 112 L98 147 Q99 166 160 166 Q220 166 222 147 L226 112Z"
      /></clipPath
    >
    <clipPath id="{id}-grip"
      ><path d="M238 112 L248 86 L310 63 L315 94 L246 124Z" /></clipPath
    >
  </defs>
  <g transform="translate(-160 -112)">
    <g transform="translate(-23 0)" clip-path="url(#{id}-grip)"
      ><Skillet metalHandle /></g
    >
    <g clip-path="url(#{id}-body)"><SoupVessel fill="#837367" /></g>
  </g>
  {#if level > 0}
    {@const r = Math.sqrt(level)}
    <ellipse
      cx={-59 * tilt * (1 - r)}
      cy={2 * (1 - level)}
      rx={60 * r}
      ry={14.9 * r}
      fill={color}
      stroke="none"
    />
  {/if}
{/snippet}
