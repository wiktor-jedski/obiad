<svelte:options namespace="svg" />

<script module lang="ts">
  import { tin } from "./RadishPieFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { mash } from "./PierogiFood.svelte";
  import { spoon, part, mix, ease } from "./ZucchiniKitchen.svelte";
  import { shaker } from "./TongsAndShaker.svelte";

  export {
    chop,
    cap,
    dish,
    onions,
    casserole,
    glaze,
    ribbon,
    cabbageMash,
    seasoning,
  };
  export const chops = [
    [98, 111],
    [160, 107],
    [222, 111],
    [98, 135],
    [160, 133],
    [222, 135],
  ];
  export const shreds = sites(55);
  export const sauce = "#ecdaae";
  export const bakedSauce = "#d7b97e";
  const sauceColor = (c: number) =>
    c === 0
      ? sauce
      : c === 1
        ? bakedSauce
        : `rgb(${236 - 21 * c} ${218 - 33 * c} ${174 - 48 * c})`;
  const face =
    "M-37 -2 Q-34 -12 -22 -16 Q-9 -21 0 -18 Q10 -16 19 -16 Q34 -16 38 -7 Q42 1 32 9 Q22 17 10 14 L1 12 Q-8 12 -15 16 Q-24 19 -32 12 Q-40 7 -37 -2Z";
  const fat =
    "M-37 -2 Q-41 -11 -28 -19 Q-11 -29 2 -24 Q11 -20 20 -22 Q37 -23 38 -7 Q34 -16 19 -16 Q10 -16 0 -18 Q-9 -21 -22 -16 Q-34 -12 -37 -2Z";
  const seasoningSites = sites(20);
  const mashLeaves = sites(24);
</script>

{#snippet chop(flat = 0, cooked = 0)}
  <g
    transform="scale({0.82 + 0.18 * flat} {0.9 + 0.1 * flat})"
    stroke-width="1.7"
    stroke-linejoin="round"
  >
    <path
      d={face}
      transform="translate(0 {8 - 5.7 * flat})"
      fill={`hsl(${6 + 18 * cooked} 40% ${58 - 20 * cooked}%)`}
      stroke="#885745"
    />
    <path
      d={face}
      fill={`hsl(${6 + 22 * cooked} ${61 - 18 * cooked}% ${77 - 28 * cooked}%)`}
      stroke="#9b6552"
    />
    <path
      d="M-30 4 Q-20 1 -18 -5 Q-16 -10 -10 -12 M-24 10 Q-14 3 -8 3 Q-2 2 2 -3 M9 10 Q19 10 27 3 M16 -10 q10 -1 13 3"
      fill="none"
      stroke={`hsl(${11 + 20 * cooked} 58% ${87 - 24 * cooked}%)`}
      stroke-width="2.3"
    />
    <path
      d="M-12 -6 q3 -4 9 -5 m1 13 7 -5 m10 2 8 -4"
      stroke={`hsl(${5 + 20 * cooked} 48% ${66 - 30 * cooked}%)`}
      fill="none"
      stroke-width="1.3"
    />
  </g>
{/snippet}
{#snippet cap()}<path
    d={fat}
    fill="#f5ddc9"
    stroke="#b78c7a"
    stroke-width="1.5"
  /><path
    d="M-31 -13 q13 -11 29 -9 m14 3 12 -.5"
    stroke="#fff0db"
    fill="none"
    stroke-width="2"
  />{/snippet}

{#snippet dish()}
  <g transform="translate(160 123) scale(1.25 1.02)">{@render tin()}</g>
{/snippet}
{#snippet onions(i: number, cooked = 0)}
  <g
    transform="rotate({i % 2 ? 6 : -6})"
    fill={`hsl(${43 - 7 * cooked} ${100 - 40 * cooked}% ${90 - 15 * cooked}%)`}
    stroke="#9e7f50"
    stroke-width="1.5"
  >
    <path
      d="M-26 3 Q-24 -12 -13 -13 Q-1 -13 3 -1 Q-7 -10 -13 -8 Q-20 -7 -26 3Z"
    />
    <path d="M-5 4 Q-4 -9 8 -11 Q20 -12 26 0 Q16 -7 8 -6 Q2 -5 -5 4Z" />
    <path d="M-16 7 Q-5 -3 2 0 Q10 1 16 6 Q7 3 2 5 Q-8 9 -16 7Z" />
  </g>
{/snippet}
{#snippet glaze(cooked: number)}
  <path
    d="M-33 -5 Q-23 -17 -7 -16 Q2 -17 12 -14 Q25 -16 33 -9 Q37 -3 25 -2 Q18 -3 17 3 Q16 10 11 8 Q8 2 5 5 Q1 9 -4 8 Q-9 5 -15 9 Q-24 15 -27 9 Q-25 5 -28 4 Q-37 4 -33 -5Z"
    fill={sauceColor(cooked)}
    stroke="#bc9d67"
    stroke-width="1.25"
  />
  <path
    d="M-25 -5 q7 -5 16 -5 m9 2 q7 3 16 -1"
    stroke="#fff0c7"
    fill="none"
    stroke-width="2"
  />
  <path
    d="M-24 -2 l.6 -1 m8 7 1 -.7 m6 -12 .8 1 m12 6 1 -.5 m14 -5 .7 -.6"
    stroke="#937444"
    stroke-width="1.7"
  />
{/snippet}
<!-- All six portions keep their places while the sauce travels through the dish. -->
{#snippet casserole(id: string, coated: number, cooked = 0, omit = -1)}
  {@render dish()}
  <clipPath id={id + "-fill"}
    ><ellipse
      cx={88 + 72 * coated}
      cy="123"
      rx={135 * coated}
      ry={62 * Math.sqrt(coated)}
    /></clipPath
  >
  <ellipse
    cx="160"
    cy="123"
    rx="115"
    ry="29.5"
    fill={sauceColor(cooked)}
    stroke="#c2a678"
    stroke-width="1"
    clip-path={"url(#" + id + "-fill)"}
  />
  {#each chops as c, i (c)}
    {#if i !== omit}
      <g transform="translate({c[0]} {c[1]})"
        ><g transform="scale(.77 .61)"
          >{@render chop(1, cooked)}{@render onions(i, cooked)}</g
        ></g
      >
      <g clip-path={"url(#" + id + "-fill)"}
        ><g transform="translate({c[0]} {c[1]}) scale(.77 .61)"
          >{@render glaze(cooked)}<g opacity=".55"
            >{@render onions(i, cooked)}</g
          ></g
        ></g
      >
    {/if}
  {/each}
{/snippet}
{#snippet ribbon(i: number, soft = 0)}
  <g
    transform="scale({1 - 0.18 * soft} {1 - 0.23 * soft})"
    stroke-linecap="round"
  >
    <path
      d="M-14 3 Q-9 -4 -4 -.8 Q-1 1 3 -2 L6 -5 Q8 -7 13 -5 L16 -7"
      fill="none"
      stroke="#5d8049"
      stroke-width="4.3"
    />
    <path
      d="M-14 2.5 Q-9 -4 -4 -1.3 Q-1 .5 3 -2.5 L6 -5.5 Q8 -7.5 13 -5.5 L16 -7.5"
      fill="none"
      stroke={["#9aba72", "#bbce87", "#d8df9e", "#83ab69"][i % 4]}
      stroke-width="3"
    />
  </g>
{/snippet}
{#snippet cabbageMash(greens: number)}
  {@render mash()}
  <g opacity={greens}>
    {#each mashLeaves as s (s.i)}
      <g
        transform="translate({27 * s.x} {9 * s.y -
          1}) rotate({s.angle}) scale(.22 .27)">{@render ribbon(s.i, 1)}</g
      >
    {/each}
  </g>
{/snippet}
{#snippet seasoning(
  t: number,
  kind: "salt" | "pepper" | "nutmeg",
  cx: number,
  cy: number,
  spread = 38,
)}
  {@const leave = ease(t, 0.76, 0.98)}
  {@const spice = kind === "nutmeg"}
  {@const color = spice ? "#a66e42" : kind === "pepper" ? "#4e4031" : "#fff8de"}
  {#if leave < 1}
    <g opacity={1 - leave} transform="translate(0 {-25 * leave})">
      {#if spice}
        <g
          transform="translate({cx} {cy - 49}) rotate({40 *
            ease(t, 0.04, 0.3)}) scale(.75)"
          >{@render spoon()}
          <path
            d="M-10 0 Q-6 -7 1 -7 Q10 -9 11 -3 Q7 1 -3 3Z"
            fill={color}
            stroke="#86522e"
            opacity={1 - ease(t, 0.17, 0.62)}
          />
        </g>
      {:else}<g transform="translate(0 {cy - 119})"
          >{@render shaker(cx, kind === "pepper", t)}</g
        >{/if}
    </g>
  {/if}
  {#each seasoningSites as s (s.i)}
    {@const at = 0.1 + 0.019 * s.i}
    {@const fall = part(t, at, at + 0.24)}
    {#if fall > 0}<ellipse
        cx={cx + mix(s.x * 4, s.x * spread, fall)}
        cy={mix(cy - (spice ? 47 : 54), cy + 7 * s.y, fall * fall)}
        rx={spice ? 1.35 : 1.55}
        ry="1.05"
        fill={color}
        stroke={kind === "salt" ? "#ad9c7d" : "#71513d"}
        stroke-width=".45"
      />{/if}
  {/each}
{/snippet}
