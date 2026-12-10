<svelte:options namespace="svg" />

<script module lang="ts">
  import SoupVessel from "./SoupVessel.svelte";
  import { burner } from "./CarbonaraFood.svelte";
  import { piece } from "./ChickenBasquaiseFood.svelte";
  import { baton } from "./SichuanEggplantFood.svelte";
  import { mince } from "./CabbageRollFood.svelte";
  import { plate } from "./PierogiFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { salt } from "./RatatouilleFood.svelte";
  import { spoon, mix, ease, part } from "./ZucchiniKitchen.svelte";
  import { slotted } from "./BeefStewTools.svelte";
  export { chip, pork, wedge, hob, liquor, season, saucer, skimmer, fond };
  export const px = 131,
    py = 110,
    dishX = 251,
    dishY = 58;
  export const clusters = [91, 131, 171];
  const crumbles = [
    [-14, -3, -12],
    [2, -6, 9],
    [-4, 6, -6],
    [14, 3, 18],
  ];
  export const meat = clusters.flatMap((x, g) =>
    crumbles.map(([dx, dy, a], i) => ({
      i: 4 * g + i,
      g,
      dx,
      dy,
      a: a + g * 6,
      x: x + dx,
      y: py + (g === 1 ? 4 : -2) + dy,
    })),
  );
  export const chips = sites(6).flatMap((s) =>
    clusters.map((x, g) => ({
      i: 3 * s.i + g,
      g,
      dx: 15 * s.x,
      dy: 6 * s.y,
      a: s.angle + g * 9,
      x: x + 15 * s.x,
      y: py + (g === 1 ? 4 : -2) + 6 * s.y,
    })),
  );
  const wedgePlaces = [
    [-15, -4, -12],
    [10, -4, 18],
    [-3, 5, -10],
  ];
  export const wedges = Array.from({ length: 12 }, (_, i) => {
    const group = Math.floor((i % 6) / 3),
      batch = Math.floor(i / 6),
      [dx, dy, a] = wedgePlaces[i % 3];
    const side = group ? 1 : -1;
    return {
      i,
      batch,
      group,
      dx,
      dy,
      a: a + batch * 4,
      panX: px + side * 31 + dx,
      panY: py + dy,
      plateX: dishX + side * 22 + dx * 0.84,
      plateY: dishY + dy * 0.76 - 4 + batch * 6,
      stewX: px + side * 33 + dx + (batch ? 2 : -4),
      stewY: py + dy + (batch ? 6 : -5),
    };
  });
  export const arc = (t: number) => Math.sin(Math.PI * t);
  export const dishMeatX = (x: number) => dishX + 0.66 * (x - px);
  export const dishMeatY = (y: number) => dishY + 0.72 * (y - py) + 1;
  export function scoop(
    t: number,
    x: number,
    y: number,
    tx: number,
    ty: number,
  ) {
    const glide = ease(t, 0.23, 0.69),
      release = ease(t, 0.7, 0.85),
      up = arc(glide);
    const sx = mix(x, tx, glide),
      sy = mix(y, ty - 10, glide) - 30 * up;
    return {
      x: sx,
      y: sy - 24 * (1 - ease(t, 0, 0.19)) - 20 * ease(t, 0.84, 1),
      foodX: sx,
      foodY: sy + 10 * release,
      release,
      angle: -8 * up + 23 * release,
      alpha: ease(t, 0, 0.07) - ease(t, 0.89, 1),
      drain: ease(t, 0.27, 0.34) - ease(t, 0.43, 0.55),
    };
  }
  // The food slides to the lowered edge of the plate before falling into the pot.
  export function tipped(x: number, y: number, dir: number, t: number) {
    const a = dir * 28 * (ease(t, 0, 0.18) - ease(t, 0.7, 0.91));
    return {
      x,
      y,
      a,
      c: Math.cos((a * Math.PI) / 180),
      s: Math.sin((a * Math.PI) / 180),
      dir,
    };
  }
  export function drop(
    pose: ReturnType<typeof tipped>,
    t: number,
    dx: number,
    dy: number,
    rim: number,
    x: number,
    y: number,
    delay = 0,
  ) {
    const slide = ease(t, 0.12 + delay, 0.34 + delay),
      d = part(t, 0.31 + delay, 0.58 + delay);
    const u = mix(dx, rim * pose.dir, slide),
      v = mix(dy, 0, slide);
    return {
      x: mix(pose.x + u * pose.c - v * pose.s, x, d),
      y: mix(pose.y + u * pose.s + v * pose.c, y, d * d),
      d,
    };
  }
  const grains = sites(14),
    fondSites = sites(17);
</script>

{#snippet chip(i: number, gold = 0)}
  <g
    filter={gold === 0
      ? undefined
      : `sepia(${gold * 0.72}) saturate(${1 + gold * 0.95}) brightness(${1 - gold * 0.11})`}
  >
    {@render piece("garlic", i)}
  </g>
  {#if gold > 0}<path
      d="M-6 .7 Q-2 4.9 3.8 2.2 Q.4 5.7 -5 2.6Z"
      fill="#b9803d"
      stroke="none"
      opacity={gold}
    />{/if}
{/snippet}
{#snippet wedge(i: number, brown = 0, glaze = 0, seasoned = 0)}
  {@render baton(i, brown, glaze, glaze)}
  {#if seasoned > 0}<g opacity={seasoned} stroke="none"
      ><ellipse
        cx={-6 + (i % 4)}
        cy="-2.9"
        rx="1"
        ry=".68"
        fill="#453b30"
      /><circle cx="5" cy="-1.6" r=".77" fill="#695442" /><path
        d="M-2 -3.4 l1.6 -.2 .2 1.1 -1.6 .1Z"
        fill="#fcf3d9"
      /></g
    >{/if}
{/snippet}
{#snippet pork(done: number)}
  {@render mince(done)}
  <path
    d="M-5 2 Q-1 5 1 3 Q6 4 8 -.8 Q9 3 6 4.4 Q3 6 1 5 Q-4 7 -5 2Z"
    fill="#643c29"
    opacity={done}
    stroke="none"
  />
{/snippet}
{#snippet hob(heat: number, oil = 1)}
  {@render burner(px, 176, heat)}
  <g transform="translate({px} {py}) scale(1.23 1.19) translate(-160 -112)"
    ><SoupVessel fill="#745e49" /></g
  >
  {#if oil > 0}<g transform="translate({px} {py}) scale({Math.sqrt(oil)})"
      ><ellipse
        rx="71"
        ry="17.6"
        fill="#d5ab57"
        stroke="#b48645"
        stroke-width="1"
      /><path
        d="M-56 -6 q8 -4 21 -4 m49 23 q19 -1 30 -5"
        stroke="#f4d893"
        fill="none"
        stroke-width="1.7"
      /></g
    >{/if}
{/snippet}
{#snippet fond(release: number, visibility = 1)}
  {#each fondSites as s (s.i)}
    {@const freed = ease(release, (1 + s.x) * 0.4, (1 + s.x) * 0.4 + 0.18)}
    <path
      d="M-4 .2 l2 -2.4 2.6 .8 2.5 -.2 1.2 1.5 -4.7 1.6Z"
      transform="translate({px + 66 * s.x + 5 * freed} {py +
        14 * s.y -
        4 * freed}) rotate({s.angle + 40 * freed})"
      fill="#623b28"
      opacity={visibility * (1 - 0.82 * freed)}
      stroke="none"
    />
  {/each}
{/snippet}
{#snippet liquor(fill: number, color: string, reduced = 0)}
  {#if fill > 0}
    <g transform="translate({px} {py + 5 * reduced}) scale({Math.sqrt(fill)})">
      <ellipse
        rx={73 - 9 * reduced}
        ry={17.7 - 5 * reduced}
        fill={color}
        stroke={reduced > 0.5 ? "#76472d" : "#967753"}
        stroke-width="1"
      />
      <path
        d="M-53 -5 q8 -3 20 -4 m42 18 q12 1 22 -2 m7 -10 8 1"
        stroke={reduced > 0.5 ? "#c79358" : "#e5c193"}
        stroke-width={1.3 + reduced}
        opacity=".8"
        fill="none"
      />
    </g>
  {/if}
{/snippet}
{#snippet saucer(x: number, y: number, size: number, angle = 0)}
  <g transform="translate({x} {y}) rotate({angle}) scale({size})"
    >{@render plate()}</g
  >
{/snippet}
{#snippet season(
  kind: "salt" | "pepper" | "sugar",
  t: number,
  x: number,
  bottom: number,
)}
  {@const y = bottom - 43}
  {@const sugar = kind === "sugar"}
  {@const color = kind === "pepper" ? "#493b34" : sugar ? "#fff0cc" : "#fffaf0"}
  {#if t > 0 && t < 1}
    {#if sugar}
      {@const tilt = ease(t, 0.08, 0.28) - ease(t, 0.73, 0.96)}
      <g
        transform="translate({x + 6} {y - 2}) rotate({-41 * tilt}) scale(.78)"
        opacity={ease(t, 0, 0.09) - ease(t, 0.82, 1)}
      >
        {@render spoon()}
        <path
          d="M-12 1 Q-9 -4 -6 -4 Q-3 -8 2 -6 Q9 -7 12 -3 Q9 1 3 3 Q-7 7 -12 1Z"
          transform="scale(1 {1 - ease(t, 0.21, 0.65)})"
          fill={color}
          stroke="#baa782"
          stroke-width="1"
        />
      </g>
    {:else}{@render salt(
        x + 2 * Math.sin(22 * t),
        y,
        t,
        kind === "pepper",
      )}{/if}
    {#each grains as s (s.i)}
      {@const f = part(t, 0.2 + s.i * 0.022, 0.54 + s.i * 0.022)}
      {#if f > 0 && f < 1}<ellipse
          cx={x + s.x * (2 + 14 * f)}
          cy={mix(y + 2, bottom + s.y * 3, f * f)}
          rx={sugar ? 1.6 : 1.2}
          ry={sugar ? 1.25 : 1}
          fill={color}
          stroke={kind === "pepper" ? "#4b3b33" : "#b8a886"}
          stroke-width=".46"
        />{/if}
    {/each}
  {/if}
{/snippet}
{#snippet skimmer(s: ReturnType<typeof scoop>, size = 1)}
  {#if s.alpha > 0}<g
      transform="translate({s.x} {s.y}) rotate({180 + s.angle}) scale({size})"
      opacity={s.alpha}>{@render slotted()}</g
    >{/if}
  {#if s.drain > 0}<g
      transform="translate({s.x} {s.y + 5})"
      fill="#d9ad54"
      stroke="#b58e44"
      stroke-width=".6"
      opacity={s.drain}
      ><path
        d="M-6 2 q-3 5 -.5 5.5 q3 0 .5 -5.5 M2 6 q-2 4 0 4.5 q2 0 0 -4.5"
      /></g
    >{/if}
{/snippet}
