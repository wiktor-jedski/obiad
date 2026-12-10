<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { bite, kraut } from "./LazankiWithSauerkrautAndSausageFood.svelte";
  import { meat } from "./BlackBeanMeatStewFeijoadaFood.svelte";
  import { bay } from "./OssobucoFood.svelte";
  import SoupVessel from "./SoupVessel.svelte";
  import { ease, part } from "./ZucchiniKitchen.svelte";

  const counts = {
    kraut: 30,
    white: 28,
    mushroom: 10,
    spice: 13,
    pork: 7,
    onion: 11,
    bacon: 9,
    sausage: 9,
    plum: 8,
  };
  type Kind = keyof typeof counts;
  const added = {
    kraut: 6,
    white: 9,
    mushroom: 11,
    spice: 11,
    pork: 17,
    onion: 17,
    bacon: 17,
    sausage: 17,
    plum: 19,
  } satisfies Record<Kind, number>;
  const spiceLocations = [
    [-32, -4],
    [29, 2],
    [-20, 6],
    [9, -7],
    [43, -3],
    [-37, 2],
    [6, 7],
    [-13, -6],
    [22, 6],
    [-46, -1],
    [35, -7],
    [-3, 2],
    [50, 3],
  ];
  // SAFETY: Kind comes from the keys of counts, which has not changed since its declaration.
  const kinds = Object.keys(counts) as Kind[];
  export const food = kinds.flatMap((kind, k) =>
    sites(counts[kind]).map((s) => {
      const a = 1.79 * k;
      return {
        ...s,
        kind,
        key: kind + s.i,
        at: added[kind],
        order: s.i / (counts[kind] - 1),
        x:
          kind === "spice"
            ? spiceLocations[s.i][0] / 52
            : s.x * Math.cos(a) - s.y * Math.sin(a),
        y:
          kind === "spice"
            ? spiceLocations[s.i][1] / 11
            : s.y * Math.cos(a) + s.x * Math.sin(a),
      };
    }),
  );
  export type Piece = (typeof food)[number];
  export const krauts = food.filter((s) => s.kind === "kraut");
  export const whites = food.filter((s) => s.kind === "white");
  export const mushrooms = food.filter((s) => s.kind === "mushroom");
  export const spices = food.filter((s) => s.kind === "spice");
  export const pork = food.filter((s) => s.kind === "pork");
  export const skilletMix = food.filter(
    (s) => s.kind === "bacon" || s.kind === "sausage" || s.kind === "onion",
  );
  export const plums = food.filter((s) => s.kind === "plum");
  const order = [...food].sort((a, b) => a.at - b.at || a.y - b.y);
  export const dx = (s: Piece) => 52 * s.x;
  export const dy = (s: Piece) => s.y * 10 - 3 * (1 - s.x * s.x);
  export const gravy = "#8a5939";
  export const delivered = (t: number) => ease(t, 0.23, 0.77);
  export { pourJug };
  export { morsel, surface, vessel, cabbageStrand, cap, prune };
</script>

<!-- Jug coordinates start at the pouring lip. The liquid is clipped to the
     glass, but its free surface stays in the room's coordinate system. -->
{#snippet pourJug(
  t: number,
  x: number,
  y: number,
  destY: number,
  color: string,
  id: string,
  initialDepth: number,
)}
  {@const startAngle = Math.atan2(initialDepth, 27)}
  {@const drain = ease(t, 0.2, 0.74)}
  {@const leave = ease(t, 0.78, 1)}
  {@const angle =
    (startAngle * ease(t, 0.02, 0.2) +
      (Math.atan2(46, 10) - startAngle) * drain) *
    (1 - leave)}
  {@const deg = (angle * 180) / Math.PI}
  {@const top = Math.max(
    0,
    initialDepth * Math.cos(angle) - 27 * Math.sin(angle),
  )}
  {@const head = part(t, 0.2, 0.23)}
  {@const tail = part(t, 0.74, 0.77)}
  {#if head > tail}
    <path
      d="M{x - 4 * tail} {y + (destY - y) * tail} L{x - 4 * head} {y +
        (destY - y) * head}"
      stroke={color}
      fill="none"
      stroke-width={5 - 2.5 * drain}
    />
  {/if}
  <g
    transform="translate({x + 52 * leave} {y -
      24 * leave}) rotate({-deg}) scale(.9)"
    opacity={1 - leave}
  >
    <path
      d="M46 7 Q69 2 63 23 Q61 34 47 34 L47 28 Q59 28 59 15 Q61 9 49 12Z"
      fill="#c6d9d4"
      stroke="#546b6e"
    />
    <path
      id="{id}-glass"
      d="M0 0 L11 2 H49 L45 46 Q28 50 10 46Z"
      fill="#cbdedb"
      stroke="#546b6e"
    />
    {#if drain < 1}
      <clipPath id="{id}-liquid"><use href="#{id}-glass" /></clipPath>
      <g clip-path="url(#{id}-liquid)"
        ><rect
          transform="rotate({deg})"
          x="-60"
          y={top}
          width="150"
          height="100"
          fill={color}
          stroke="none"
        /></g
      >
    {/if}
    <path
      d="M35 7h10 M39 17h6 M35 26h10 M39 35h5"
      fill="none"
      stroke="#58706f"
      stroke-width="1.6"
    />
  </g>
{/snippet}

{#snippet cabbageStrand(i: number, cooked: number, braised: number)}
  <g transform="scale({0.91 + 0.06 * (i % 3)} {1 - 0.23 * cooked})" fill="none">
    <path
      d="M-12 2 Q-8 -3 -5 -1 T2 -1 Q5 -5 9 -3 L14 -5"
      stroke={`hsl(${64 - 29 * braised} 25% ${53 - 17 * braised}%)`}
      stroke-width="4.3"
    />
    <path
      d="M-12 1.8 Q-8 -3 -5 -1.2 T2 -1.2 Q5 -5 9 -3.2 L14 -5.2"
      stroke={`hsl(${69 - 34 * braised} 46% ${[80, 85, 72][i % 3] - 22 * braised}%)`}
      stroke-width="2.9"
    />
  </g>
{/snippet}
{#snippet cap()}
  <path
    d="M-7 -5 Q-8 1 -7 5 L-10 15 Q-10 20 -4 20 Q5 23 10 16 Q10 12 6 6 L6 -5Z"
    fill="#bb9164"
    stroke="#705039"
    stroke-width="1.2"
  />
  <path
    d="M-5 15 q3 -4 2 -10 m6 10 1 -5"
    fill="none"
    stroke="#91704e"
    stroke-width="1.1"
  />
  <path
    d="M-22 -5 Q-22 -13 -14 -15 Q-9 -21 -3 -21 Q4 -23 11 -17 Q18 -16 22 -6 Q20 0 11 -2 Q4 1 -3 -1 Q-15 2 -22 -5Z"
    fill="#815538"
    stroke="#60432e"
    stroke-width="1.3"
  />
  <path
    d="M-22 -5 Q-16 -7 -8 -4 Q-2 -2 6 -5 Q13 -7 22 -6 Q19 -1 11 -2 Q6 1 -3 -1 Q-14 2 -22 -5Z"
    fill="#c39b6c"
    stroke="#825c3b"
    stroke-width=".9"
  />
  <path
    d="M-16 -10 q4 -4 8 -5 m4 -2 3 -1"
    fill="none"
    stroke="#b58961"
    stroke-width="1.3"
  />
{/snippet}
{#snippet prune()}
  <path
    d="M-18 -9 Q-15 -19 -4 -18 Q5 -22 13 -15 Q21 -12 20 -2 Q23 10 13 14 Q8 21 -3 17 Q-13 18 -17 10 Q-22 4 -18 -9Z"
    fill="#49303d"
    stroke="#382733"
    stroke-width="1.4"
  />
  <path
    d="M-12 -6 q-4 6 2 12 l3 -4 -2 -5 q-1 -5 2 -9 M-1 -13 q-3 5 1 11 t-1 11 M9 -12 q2 4 -1 8 t2 10 m5 -9 -1 5"
    stroke="#79545c"
    fill="none"
    stroke-width="1.9"
  />
  <path
    d="M-15 -8 q0 -4 4 -6 m13 2 4 -1"
    stroke="#a0797d"
    fill="none"
    stroke-width="1.65"
  />
{/snippet}
{#snippet morsel(s: Piece, cooked = 1, braised = 0)}
  {#if s.kind === "kraut"}
    {#if braised === 0}{@render kraut(s.i, true, cooked)}{:else}<g
        transform="scale(.60 .70)">{@render cabbageStrand(s.i, 1, braised)}</g
      >{/if}
  {:else if s.kind === "white"}{@render cabbageStrand(s.i, cooked, braised)}
  {:else if s.kind === "mushroom"}
    <g transform="rotate({(s.i % 3) * 12 - 12})" stroke-width=".95">
      <path
        d="M-10 2 Q-9 -1 -4 -4 Q0 -5 4 -4 Q9 -4 11 -1 L10 1 Q4 -2 0 0 Q-6 2 -7 4Z"
        fill="#ad8154"
        stroke="#69472e"
      />
      <path d="M-8 2 q3 -4 7 -5 t10 2" stroke="#d0a67b" fill="none" />
    </g>
  {:else if s.kind === "spice"}
    {#if s.i < 2}<g transform="scale(.74)">{@render bay()}</g>
    {:else if s.i >= 11}<path
        d="m-3 3 4 -5 m-1 -1 q-1 -3 2 -3 q4 0 3 3 q-2 2 -5 0Z"
        stroke="#63452e"
        fill="#986d45"
        stroke-width="2"
      />
    {:else}<circle
        r={s.i < 4 ? 3.3 : s.i >= 9 ? 3 : 2.1}
        fill={s.i < 4 ? "#856041" : s.i >= 9 ? "#4b5360" : "#3e3831"}
        stroke="#4f4339"
        stroke-width=".8"
      /><path
        d="m-1.6 -.8 1.2 -.65"
        stroke={s.i >= 9 ? "#acafbf" : "#b89b72"}
        stroke-width="1"
      />{/if}
  {:else if s.kind === "pork"}<g transform="scale(.61)"
      >{@render meat("shoulder", cooked)}</g
    >
  {:else if s.kind === "plum"}<path
      d="M-10 .7 Q-5 -3 1 -3 l9 -1 -1 3.4 -8 2.4 -8 1.2Z"
      fill="#5b3542"
      stroke="#472c37"
      stroke-width="1"
    /><path
      d="m-6 1 5 -1 3 .3 4 -1.3"
      fill="none"
      stroke="#9c6773"
      stroke-width="1"
    />
  {:else}{@render bite(s.kind, s.i, cooked)}{/if}
{/snippet}
{#snippet vessel(fill = "#816c54")}
  <g transform="translate(-160 -112)"><SoupVessel {fill} /></g>
{/snippet}
<!-- All subsequent pot, portion and ladle views use these same browned ingredients. -->
{#snippet surface(stage: number, braised = 0, liquid = 1)}
  {#if stage >= 11 && liquid > 0}<ellipse
      rx={60 * Math.sqrt(liquid)}
      ry={15 * Math.sqrt(liquid)}
      fill={`hsl(${34 - 11 * braised} 40% ${51 - 14 * braised}%)`}
      stroke="none"
    />{/if}
  {#each order as s (s.key)}
    {#if stage >= s.at}<g
        transform="translate({dx(s)} {dy(s)}) rotate({s.angle *
          0.72}) scale({s.kind === 'spice' ? 0.78 : 1})"
        >{@render morsel(s, 1, braised)}</g
      >{/if}
  {/each}
{/snippet}
