<svelte:options namespace="svg" />

<script module lang="ts">
  // Coordinates are relative to the centre of the wok or serving dish.
  const prawns = [
    { x: -42, y: 4, angle: -10, size: 1.25 },
    { x: -4, y: -9, angle: 48, size: 0.86 },
    { x: 38, y: 3, angle: -68, size: 0.94 },
    { x: -9, y: 10, angle: 155, size: 0.74 },
  ];
  const bundles = [
    { x: 12, y: -4, endX: -20, endY: -3, scale: 1.1, delay: 0.06 },
    { x: 21, y: 5, endX: 23, endY: 6, scale: 0.9, delay: 0.18 },
  ];
  const onions = [
    [-48, -2, 17],
    [-30, 9, -12],
    [-22, -8, 9],
    [0, 4, -30],
    [16, -11, 16],
    [34, 11, 40],
    [49, -3, 64],
  ];
  const sprouts = [
    [-46, 1, -22],
    [-29, -9, 9],
    [-17, 5, 30],
    [7, 6, -24],
    [21, -6, 32],
    [38, 7, -12],
    [48, -3, -36],
  ];
  const toppings = [
    { id: "nut-a", kind: "peanut", x: -46, y: -5, angle: 28 },
    { id: "leaf-a", kind: "coriander", x: -29, y: 7, angle: 56 },
    { id: "nut-b", kind: "peanut", x: -15, y: -4, angle: -32 },
    { id: "leaf-b", kind: "coriander", x: 5, y: -6, angle: -26 },
    { id: "nut-c", kind: "peanut", x: 18, y: 6, angle: 31 },
    { id: "nut-d", kind: "peanut", x: 34, y: -4, angle: -42 },
    { id: "leaf-c", kind: "coriander", x: 46, y: 2, angle: 48 },
  ] as const;

  function between(value: number, start: number, end: number) {
    return Math.min(1, Math.max(0, (value - start) / (end - start)));
  }
  function lerp(from: number, to: number, t: number) {
    return from + (to - from) * t;
  }
</script>

<script lang="ts">
  import NoodleNest from "./NoodleNest.svelte";
  import PadThaiBite from "./PadThaiBite.svelte";

  let {
    cooked = 1,
    stir = 0,
    add = 1,
    toss = 1,
    dress = 1,
    fold = -1,
    garnish = -1,
  }: {
    cooked?: number;
    stir?: number;
    add?: number; // Negative before the noodle and spring onion addition.
    toss?: number;
    dress?: number;
    fold?: number; // Negative until the beansprouts and first half of the toppings arrive.
    garnish?: number; // Negative until the second half is added at the table.
  } = $props();

  // The spoon scoops from the left side and rolls the ingredients over the centre.
  const scoop = $derived(Math.sin(Math.PI * between(fold, 0.48, 0.89)));

  // A cast towards the far lip, release, then a ballistic arc back into the wok.
  function flight(delay: number) {
    return between(toss, 0.15 + delay, 0.83 + delay * 0.6);
  }
  function lift(t: number) {
    return 4 * t * (1 - t);
  }
</script>

{#if add >= 0}
  {#each bundles as bundle (bundle.x)}
    {@const slide = between(add, 0.2 + bundle.delay, 0.71 + bundle.delay)}
    {@const t = flight(bundle.delay)}
    {@const arc = lift(t)}
    {@const x =
      lerp(65 + bundle.x * 0.32, bundle.x, slide) +
      (bundle.endX - bundle.x) * t -
      23 * arc +
      12 * scoop}
    {@const y =
      lerp(-66 + bundle.y, bundle.y, slide * slide) +
      (bundle.endY - bundle.y) * t -
      60 * arc -
      7 * scoop}
    <g
      transform="translate({x} {y}) rotate({-7 -
        t * 174 +
        13 * scoop}) scale({bundle.scale * (0.72 + 0.28 * slide)})"
    >
      <NoodleNest />
      {#if dress > 0}
        <g opacity={dress}><NoodleNest dressed /></g>
      {/if}
    </g>
  {/each}
{/if}

{#each prawns as prawn, i (prawn.x)}
  {@const t = flight(i * 0.036)}
  {@const arc = lift(t)}
  {@const sweep = Math.sin(stir * Math.PI * 3) * Math.sin(stir * Math.PI)}
  {@const x =
    prawn.x +
    17 * sweep +
    (i % 2 ? -11 : 9) * t -
    (18 + i * 3) * arc +
    scoop * 8}
  {@const y =
    prawn.y +
    5 * Math.sin(stir * Math.PI * 4) +
    (i % 2 ? 4 : -5) * t -
    (46 + i * 5) * arc -
    scoop * 4}
  <g
    transform="translate({x} {y}) rotate({prawn.angle +
      29 * sweep -
      t * (122 + i * 7)}) scale({prawn.size})"
  >
    <PadThaiBite kind="prawn" {cooked} />
  </g>
{/each}

{#if add >= 0}
  {#each onions as [targetX, targetY, angle], i (targetX)}
    {@const slide = between(add, 0.15 + 0.036 * i, 0.63 + 0.032 * i)}
    {@const t = flight(i * 0.024)}
    {@const arc = lift(t)}
    {@const landingX = -28 + targetX * 0.47}
    {@const x =
      lerp(38 + targetX * 0.31, landingX, slide) +
      (targetX - landingX) * t -
      24 * arc +
      8 * scoop}
    {@const y =
      lerp(-65 + targetY * 0.56, targetY * 0.65, slide * slide) +
      targetY * 0.35 * t -
      (57 + i * 2) * arc -
      4 * scoop}
    <g transform="translate({x} {y}) rotate({angle - 196 * t})"
      ><PadThaiBite kind="onion" /></g
    >
  {/each}
{/if}

{#if fold >= 0}
  {#each sprouts as [targetX, targetY, angle], i (targetX)}
    {@const slide = between(fold, 0.11 + i * 0.025, 0.43 + i * 0.02)}
    {@const spread = between(fold, 0.48, 0.9)}
    {@const x =
      lerp(55 + targetX * 0.55, -18 + targetX * 0.44, slide) +
      (18 + targetX * 0.56) * spread +
      scoop * 11}
    {@const y = lerp(-65 + targetY * 0.75, targetY, slide * slide) - 8 * scoop}
    <g transform="translate({x} {y}) rotate({angle + scoop * 28})"
      ><PadThaiBite kind="sprout" /></g
    >
  {/each}
{/if}

{#each [false, true] as finishing (finishing)}
  {@const amount = finishing ? garnish : fold}
  {#if amount >= 0}
    {#each toppings as item, i (item.id)}
      {@const slide = between(
        amount,
        0.16 + i * 0.03,
        (finishing ? 0.63 : 0.45) + i * 0.023,
      )}
      {@const spread = finishing ? 1 : between(fold, 0.48, 0.91)}
      {@const targetX = finishing ? -item.x + 4 : item.x}
      {@const targetY = finishing ? -item.y + 4 : item.y}
      {@const fromX = (finishing ? -64 : 65) + item.x * 0.4}
      {@const x =
        lerp(fromX, targetX - (1 - spread) * 21, slide) +
        (finishing ? 0 : scoop * 9)}
      {@const y =
        lerp(-74 + item.y * 0.45, targetY, slide * slide) -
        (finishing ? 0 : scoop * 6)}
      <g
        transform="translate({x} {y}) rotate({item.angle +
          slide * (finishing ? 65 : -77)})"
      >
        <PadThaiBite kind={item.kind} />
      </g>
    {/each}
  {/if}
{/each}
