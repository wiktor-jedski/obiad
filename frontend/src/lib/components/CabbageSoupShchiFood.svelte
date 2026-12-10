<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { onionDie, mix } from "./ZucchiniKitchen.svelte";
  import { ribbon } from "./CabbageAndMincedMeatCasseroleFood.svelte";
  import { shreds } from "./CurryRiceWithChickenFood.svelte";
  import { potatoCube } from "./PaprikaCreamPorkStewFood.svelte";
  import { chunk } from "./RatatouilleFood.svelte";
  export type Vegetable =
    "onion" | "cabbage" | "carrot" | "celery" | "potato" | "tomato";
  export const greens = ["cabbage", "carrot", "celery"] as const;
  export const all = ["onion", ...greens, "potato", "tomato"] as const;
  function spots(n: number, angle: number) {
    return sites(n).map((s) => ({
      ...s,
      x: s.x * Math.cos(angle) - s.y * Math.sin(angle),
      y: s.x * Math.sin(angle) + s.y * Math.cos(angle),
    }));
  }
  export const pieces = {
    onion: spots(16, 2),
    cabbage: spots(24, 0.95),
    carrot: spots(21, 3.8),
    celery: spots(9, 5.1),
    potato: spots(11, 2.4),
    tomato: spots(12, -0.7),
  };
  export type Site = (typeof pieces)["potato"][number];
  export const potatoToTest = 8;
  export const xAt = (s: Site, turn: number) =>
    79 * s.x + turn * (6 * Math.cos(s.i));
  export const yAt = (
    s: Site,
    kind: Vegetable,
    soft: number,
    wet: number,
    turn: number,
  ) =>
    15 * s.y -
    (kind === "cabbage" || kind === "carrot"
      ? 11 * (1 - soft) * (1 - Math.abs(s.x))
      : 0) +
    2.5 * wet +
    turn * Math.sin(s.i);
  export const color = (red: number) =>
    `rgb(${mix(223, 208, red)} ${mix(180, 137, red)} ${mix(95, 81, red)})`;
  export { bit, layer, liquid, dill };
</script>

{#snippet bit(kind: Vegetable, i: number, soft: number, wet: number)}
  {#if kind === "onion"}<g
      opacity={1 - 0.43 * soft - 0.15 * wet}
      transform="scale({1.14 - 0.14 * soft} {1.13 - 0.34 * soft})"
      >{@render onionDie()}</g
    >
  {:else if kind === "cabbage"}<g
      opacity={1 - 0.17 * wet}
      transform="scale({1 - 0.1 * soft} {1.14 - 0.27 * soft})"
      >{@render ribbon(i, soft)}</g
    >
  {:else if kind === "carrot"}<g
      transform="scale(.98 {1 - 0.23 * soft})"
      opacity={1 - 0.13 * wet}>{@render shreds(i, soft)}</g
    >
  {:else if kind === "celery"}<g
      transform="scale(.98 {0.91 - 0.12 * soft})"
      stroke-width=".9"
      ><path
        d="M-7 -4 Q-4 .2 -1 -2 L3 -5 L8 -2 L6 3 Q2 7 -2 5 L-7 2Z"
        fill={soft > 0.5 ? "#b8c982" : "#a3c570"}
        stroke="#7c9259"
      /><path
        d="M-5 -2 Q0 3 5 -3"
        fill="none"
        stroke="#e1e6af"
        stroke-width="1.5"
      /></g
    >
  {:else if kind === "potato"}<g transform="scale(.78 {0.71 - 0.12 * wet})"
      >{@render potatoCube(soft > 0.8 ? 1 : 0)}</g
    >
  {:else if kind === "tomato"}<g transform="scale(.84 {0.84 - 0.2 * soft})"
      >{@render chunk("tomato", 0, soft)}<path
        d="M-3 -1 l1 -.5 m4 1 1 -.4"
        fill="none"
        stroke="#f9c68a"
        stroke-width="1.1"
      /></g
    >{/if}
{/snippet}

{#snippet layer(
  kind: Vegetable,
  soft: number,
  wet: number,
  turn = 0,
  skip = -1,
)}
  {#each pieces[kind] as s (s.i)}
    {#if s.i !== skip}<g
        transform="translate({xAt(s, turn)} {yAt(
          s,
          kind,
          soft,
          wet,
          turn,
        )}) rotate({s.angle * 0.48 + turn * 9})"
        >{@render bit(kind, s.i, soft, wet)}</g
      >{/if}
  {/each}
{/snippet}

{#snippet liquid(amount: number, red: number)}
  {#if amount > 0}
    {@const r = Math.sqrt(amount)}
    <g transform="scale({r})"
      ><ellipse
        rx="93"
        ry="22.5"
        fill={color(red)}
        stroke="#b59057"
        stroke-width="1.1"
      />
      <path
        d="M-81 1 q6 4 16 4 M-46 -14 q12 -3 20 -2 M50 10 q9 -.5 21 -4"
        fill="none"
        stroke="#f6d794"
        stroke-width="1.7"
      />
    </g>
  {/if}
{/snippet}

{#snippet dill()}
  <g
    stroke="#4e794a"
    stroke-linecap="round"
    stroke-linejoin="round"
    fill="none"
  >
    <path
      d="M-20 8 Q-1 0 17 -8 M-8 3 Q-4 -5 1 -11 M-1 0 Q7 1 14 2 M6 -4 Q8 -10 12 -14"
      stroke-width="1.65"
    />
    <path
      d="M-13 5 l1 -5 m2 4 2 -8 m.5 6 6 1 m-3 -6 1 -6 m0 4 5 -3 m-2 -2 1 -5 m6 14 5 4 m-2 -4 5 -1 m-1 2 5 3 m-8 -10 .5 -6 m.5 3.5 5 -4 m-2 -1 2 -5 m-1 9 5 -5 m-1 3 6 -1"
      stroke="#5d9254"
      stroke-width="1.35"
    />
  </g>
{/snippet}
