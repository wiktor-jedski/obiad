<svelte:options namespace="svg" />

<script module lang="ts">
  import { bowl, ease, mix, part } from "./ZucchiniKitchen.svelte";
  import { chunk } from "./RatatouilleFood.svelte";
  import { die, garnish } from "./MangoChowFood.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";

  type Kind = "onion" | "pepper" | "tomato" | "mango" | "avocado";
  type Point = { x: number; y: number };
  const rows = [5, 7, 9, 8, 6];
  const places = rows.flatMap((length, row) =>
    Array.from({ length }, (_, col) => ({
      x: (col - (length - 1) / 2) * 12.8 + (row % 2 ? 1.4 : -0.8),
      y: -15 + row * 6.2 + (((col * 5 + row) % 3) - 1),
    })),
  );
  const leftToRight = [...places].sort((a, b) => a.x - b.x);
  const kinds: Kind[] = ["onion", "pepper", "tomato", "mango", "avocado"];
  const quantities = [2, 2, 16, 9, 6];
  const grouped = kinds.flatMap((kind, n) =>
    Array<Kind>(quantities[n]).fill(kind),
  );
  export const pieces = places.map((end, i) => {
    const k = (13 * i + 6) % places.length;
    return { i, kind: grouped[k], start: leftToRight[k], end };
  });
  // These are the bites that the chip's lower corner touches in the serving scene.
  export const picked = pieces
    .filter((s) => s.end.x > 0 && s.end.y > -12)
    .sort(
      (a, b) =>
        Math.hypot(a.end.x - 27, a.end.y + 2) -
        Math.hypot(b.end.x - 27, b.end.y + 2),
    )
    .slice(0, 3);
  const herbSites = Array.from({ length: 16 }, (_, i) => {
    const r = Math.sqrt((i + 0.4) / 16),
      a = i * 2.4;
    return {
      i,
      x: r * Math.cos(a),
      y: r * Math.sin(a),
      end: places[(i * 11 + 3) % places.length],
    };
  });
  function fold(turn: number, start: Point, end: Point) {
    const pass = end.x >= start.x ? 0 : 1;
    const meet = 0.03 + (0.3 * (pass ? 55 - start.x : start.x + 55)) / 110;
    return ease(turn - pass, meet, 0.9);
  }
  export { salsa, bite };
</script>

{#snippet bite(kind: Kind, i: number)}
  {#if kind === "mango"}
    <g transform="scale(.78 .70)">{@render die(i)}</g>
  {:else if kind === "pepper"}
    <g transform="scale(.73)">{@render chunk("pepper", 1)}</g>
  {:else if kind === "tomato"}
    <path
      d="M-7 -3 Q-5 -6 -1 -6 L6 -4 Q8 -1 6 3 L2 5 L-6 3Z"
      fill={i % 3 ? "#ed7652" : "#df6549"}
      stroke="#ab4434"
      stroke-width="1"
    />
    <path
      d="M-6 0 Q0 3 6 -1 L6 3 Q3 6 0 5 L-6 3Z"
      fill="#c74c38"
      stroke="none"
    />
    <path
      d="M-3 -3 l2 -.4 m2 1.4 1.7 -.7"
      stroke="#ffcf80"
      stroke-width="1.3"
      fill="none"
    />
  {:else if kind === "onion"}
    <path
      d="M-6 -3 L-1 -5 L6 -2 L4 4 L-2 5 L-6 2Z"
      fill="#efdae4"
      stroke="#a56285"
      stroke-width="1"
    />
    <path
      d="M-5 -.8 Q-1 2 4 .3 M-5 1.4 Q-1 3.9 3.5 2.7"
      fill="none"
      stroke="#c082a0"
      stroke-width="1.25"
    />
  {:else}
    <path
      d="M-7 -3 L-2 -6 Q2 -6 6 -3 L7 2 L2 5 L-6 3Z"
      fill="#b9ce77"
      stroke="#829747"
      stroke-width="1.05"
    />
    <path
      d="M-7 -3 L1 -.5 L6 -3 L5 0 L1 2 L-6 .1Z"
      fill="#d5df8c"
      stroke="none"
    />
    <path d="M1 0 L6 -3 L7 2 L2 5Z" fill="#91ad57" stroke="none" />
  {/if}
{/snippet}

<!-- All positions are relative to the bowl rim. The full, mixed bowl is also the starting food for chilling and serving. -->
{#snippet salsa(
  herbs = 1,
  wet = 1,
  salt = 1,
  pepper = 1,
  turn = 2,
  spoon = 0,
  onChip = false,
)}
  {@const lift = ease(herbs, 0, 0.24)}
  {@const leave = ease(herbs, 0.72, 1)}
  {@const hx = -76 + 23 * lift - 52 * leave}
  {@const hy = -52 - 6 * lift - 18 * leave}
  {@const ha = (45 * (ease(herbs, 0.2, 0.43) - leave) * Math.PI) / 180}
  {@render bowl()}
  {#if wet > 0}<ellipse
      cx="2"
      cy=".5"
      rx={57 * wet}
      ry={10 * wet}
      fill="#c6b96b"
      fill-opacity=".87"
      stroke="none"
    />{/if}
  {#if spoon > 0}
    {@const sweep =
      turn <= 1 ? ease(turn, 0.07, 0.88) : 1 - ease(turn - 1, 0.07, 0.88)}
    {@const arc = Math.sin(Math.PI * sweep)}
    <g opacity={spoon}
      ><WoodenSpoon
        x={mix(-43, 43, sweep)}
        y={-3 - 7 * arc - 40 * (1 - spoon)}
        angle={19 + 21 * sweep}
      /></g
    >
  {/if}
  {#each pieces as s (s.i)}
    {@const f = fold(turn, s.start, s.end)}
    {@const arc = Math.sin(Math.PI * f)}
    {#if !onChip || !picked.includes(s)}
      <g
        transform="translate({mix(s.start.x, s.end.x, f)} {mix(
          s.start.y,
          s.end.y,
          f,
        ) -
          9 * arc}) rotate({(s.i % 3) * 9 - 9 + (s.i % 2 ? 17 : -15) * arc})"
      >
        {@render bite(s.kind, s.i)}
        {#if s.i % 3 === 0}<path
            opacity={wet * 0.9}
            d="M-4 -2.7 l3 -.85"
            stroke="#fff3aa"
            stroke-width="1.25"
            fill="none"
          />{/if}
      </g>
    {/if}
  {/each}
  {#each [false, true] as dark (dark)}
    {@const amount = dark ? pepper : salt}
    {#each herbSites as h (h.i)}
      {@const f = ease(turn, 0, 1.8)}
      {#if amount > (h.i + 0.4) / herbSites.length}<circle
          cx={mix((dark ? 17 : -7) + h.x * 9, h.end.x + 4, f)}
          cy={mix(-6 + h.y * 4, h.end.y - 1, f)}
          r={dark ? 0.8 : 0.86}
          fill={dark ? "#4c3a2a" : "#fff3cf"}
          stroke="none"
        />{/if}
    {/each}
  {/each}
  {#if herbs < 1}
    <g
      transform="translate({hx} {hy}) rotate({(ha * 180) / Math.PI}) scale(.38)"
      opacity={1 - leave}>{@render bowl()}</g
    >
  {/if}
  {#each herbSites as h (h.i)}
    {@const release = 0.24 + 0.017 * h.i}
    {@const slide = ease(herbs, release, release + 0.09)}
    {@const fall = part(herbs, release + 0.09, release + 0.26)}
    {@const u = mix(17 * h.x, 25, slide)}
    {@const v = mix(2.6 * h.y - 2, 0, slide)}
    {@const ox = hx + u * Math.cos(ha) - v * Math.sin(ha)}
    {@const oy = hy + u * Math.sin(ha) + v * Math.cos(ha)}
    {@const stir = ease(turn, 0.11 + 0.018 * h.i, 1.72 + 0.012 * h.i)}
    <g
      transform="translate({mix(
        ox,
        mix(-38 + h.x * 9, h.end.x - 2, stir),
        fall,
      )} {mix(
        oy,
        mix(-11 + h.y * 4, h.end.y - 4, stir) - 8 * Math.sin(stir * Math.PI),
        fall * fall,
      )}) rotate({h.i * 49 + 35 * slide}) scale({0.59 + 0.2 * fall})"
    >
      {@render garnish(1, h.i)}
    </g>
  {/each}
{/snippet}
