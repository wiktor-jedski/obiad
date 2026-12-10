<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { onion } from "./FrenchOnionSoupFood.svelte";
  import { whole } from "./RatatouilleFood.svelte";
  import { metalTray } from "./WarmRoastAsparagusSaladFood.svelte";
  import { bowl } from "./ZucchiniKitchen.svelte";
  export { morsel, roastedTray, surface, soupBowl };
  export const bits = sites(46).map((s) => {
    const cell = (s.i * 17) % 46,
      row = Math.floor(cell / 8);
    return {
      ...s,
      kind: s.i % 12 === 2 ? "garlic" : s.i % 4 === 0 ? "onion" : "carrot",
      tx: 71 + (cell % 8) * 25 + (row % 2) * 4,
      ty: 83 + row * 13 + ((s.i % 3) - 1) * 1.5,
    };
  });
  export type Bit = (typeof bits)[number];
  const flecks = sites(30);
  export const puree = "#d97932",
    broth = "#e29244";
</script>

{#snippet morsel(b: Bit, roast: number, coat: number)}
  {#if b.kind === "carrot"}
    <g
      transform="scale({0.82 + 0.07 * (b.i % 4)} {1 - 0.12 * roast})"
      stroke-width="1.3"
      stroke="#99562c"
    >
      <path
        d="M-8 -3Q-7 -6 -3 -6L7 -4L8 2L5 6L-7 4Z"
        fill={`hsl(${26 - 6 * roast} 74% ${56 - 15 * roast}%)`}
      />
      <path
        d="M-8 -3Q-6 -8 -2 -7L7 -5Q8 -3 5 -1L-3 .3Z"
        fill={`hsl(${30 - 7 * roast} 86% ${66 - 13 * roast}%)`}
      />
      <path
        d="M5 -1L5 5M-6 2l3 .7"
        fill="none"
        stroke="#a55d2e"
        stroke-width="1.1"
      />
      <path
        d="M-7 2l3 .8 2 -.3 M5 1l.5 2"
        stroke="#794324"
        stroke-width="1.7"
        fill="none"
        opacity={roast}
      />
    </g>
  {:else if b.kind === "onion"}
    <g transform="scale(.86 .90)">{@render onion(b.i, roast, 0.75 * roast)}</g>
  {:else}
    <g transform="rotate(28) scale(.35)"
      >{@render whole("garlic")}<path
        d="M-19 6q19 17 34 -.8q-8 16 -26 10Z"
        fill="#c08141"
        stroke="none"
        opacity={roast}
      /></g
    >
  {/if}
  {#if coat > 0}<g opacity={coat}>
      <path
        d="M-4 -1.7l2.4 -.8"
        stroke="#ffdb82"
        fill="none"
        stroke-width="1.2"
      />
      {#if b.i % 3 === 0}<ellipse
          cx="1"
          cy="1"
          rx="1.55"
          ry=".55"
          transform="rotate(-20)"
          fill="#685034"
          stroke="none"
        />{:else if b.i % 4 === 1}<circle
          cx="1.6"
          cy="1"
          r=".95"
          fill="#bb8b4e"
          stroke="#856137"
          stroke-width=".45"
        />{/if}
    </g>{/if}
{/snippet}

{#snippet roastedTray(roast: number)}
  {@render metalTray()}
  {#each bits as b (b.i)}<g
      transform="translate({b.tx} {b.ty}) rotate({b.angle})"
      >{@render morsel(b, roast, 1)}</g
    >{/each}
{/snippet}

<!-- Normalized to the inner rim of the shared mixing bowl. The walls mask the lower liquid line. -->
{#snippet surface(
  id: string,
  level: number,
  color: string,
  spice = 0,
  stir = 0,
)}
  <clipPath {id}><ellipse rx="64" ry="14" /></clipPath>
  {#if level > 0}<g clip-path="url(#{id})"
      ><g transform="translate(0 {27.9 * (1 - level)})">
        <ellipse rx="64" ry="14" fill={color} stroke="none" />
        <path
          d="M-53 -.8q6 -4 17 -5 M16 9q20 -.5 29 -5 M-12 2q6 -1 12 -.8"
          fill="none"
          stroke="#f8bd71"
          stroke-width="1.6"
        />
        {#if spice > 0}{#each flecks as f (f.i)}<ellipse
              cx={55 * (f.x * Math.cos(stir) - f.y * Math.sin(stir))}
              cy={11 * (f.y * Math.cos(stir) + f.x * Math.sin(stir))}
              rx=".92"
              ry=".56"
              fill="#915432"
              stroke="none"
              opacity={0.75 * spice}
            />{/each}{/if}
      </g></g
    >{/if}
{/snippet}
{#snippet soupBowl(id: string, level: number, color: string, spice = 0)}
  {@render bowl()}{@render surface(id, level, color, spice)}
{/snippet}
