<svelte:options namespace="svg" />

<script module lang="ts">
  import { ease, mix, part } from "./ZucchiniKitchen.svelte";
  import { onion } from "./ChickenCouscousFood.svelte";
  import { transfer } from "./PotatoSaladFood.svelte";
  import ChickenBreast from "./ChickenBreast.svelte";
  export {
    round,
    gratin,
    bacon,
    breast,
    spinach,
    pea,
    helping,
    leaves,
    rounds,
    shreds,
  };
  const rounds = Array.from({ length: 18 }, (_, i) => ({
    x: 84 + (i % 6) * 29 + 5 * (Math.floor(i / 6) % 2),
    y: 101 + Math.floor(i / 6) * 12,
    angle: -10 + ((i * 19) % 23),
  }));
  const leaves = Array.from({ length: 10 }, (_, i) => ({
    x: 118 + ((i * 31) % 80),
    y: 107 + ((i * 7) % 13),
    angle: -50 + ((i * 39) % 105),
  }));
  const shreds = Array.from({ length: 65 }, (_, i) => ({
    x: 76 + 2.55 * i,
    y: 99 + ((i * 17) % 29),
    a: -32 + ((i * 31) % 68),
  }));
  const onionBed = Array.from({ length: 23 }, (_, i) => ({
    x: 78 + ((i * 49) % 160),
    y: 99 + ((i * 13) % 31),
    a: -25 + ((i * 63) % 89),
  }));
</script>

{#snippet round()}
  <ellipse
    rx="18"
    ry="8.5"
    fill="#d5ab73"
    stroke="#9d7348"
    stroke-width="1.5"
  />
  <ellipse
    cy="-2"
    rx="17.8"
    ry="7.8"
    fill="#f2d89e"
    stroke="#b59059"
    stroke-width="1.2"
  />
  <path
    d="M-12 -3 Q-7 -7 2 -7"
    fill="none"
    stroke="#ffebbd"
    stroke-width="1.6"
  />
{/snippet}

{#snippet gratin(
  id: string,
  onions: number,
  liquid: number,
  potatoes: number,
  seasoned: number,
  cream: number,
  cheese: number,
  gold: number,
  stir = 0,
  spreadLiquid = false,
)}
  <!-- Handles, glazed rim and the near wall stay put while the layers are built in one dish. -->
  <path
    d="M59 102 H43 Q34 103 33 115 Q32 121 41 122 H58 M257 103 h18 q12 0 11 11 q0 9 -10 9 h-21"
    fill="#a9583c"
  />
  <path
    d="M48 98 Q49 88 64 87 H248 Q263 87 266 99 L277 129 Q277 143 262 148 Q157 160 60 146 Q48 144 47 133Z"
    fill="#be704e"
  />
  <path
    d="M55 96 Q56 90 67 90 H247 Q257 90 259 97 L269 126 Q270 133 260 135 Q158 146 59 133 Q50 133 52 126Z"
    fill="#edd8ba"
    stroke="#985b40"
  />
  <path
    d="M63 98 Q64 95 70 95 H244 Q251 95 252 100 L261 125 Q262 129 256 130 Q157 138 61 128Z"
    fill="#c6a889"
    stroke="#bb9578"
  />
  {#if liquid > 0}<path
      d="M66 103 Q126 97 247 103 l7 23 Q159 135 61 125Z"
      fill="#cfb070"
      transform={spreadLiquid
        ? `translate(166 113) scale(${Math.sqrt(liquid)}) translate(-166 -113)`
        : undefined}
      opacity={spreadLiquid ? 0.8 : liquid * 0.8}
      stroke="none"
    />{/if}
  {#each onionBed as item, i (item)}<g
      transform={transfer(
        onions,
        i,
        onionBed.length,
        item.x + 3 * Math.sin(i + stir * 6) * stir,
        item.y,
        item.a,
        1,
      )}
      >{@render onion(ease(onions, 0.65, 1), 0.18 * part(onions, 0.8, 1), 0)}</g
    >{/each}
  {#if potatoes >= 0}
    {#each rounds as r, i (r)}<g
        transform={transfer(potatoes, i, rounds.length, r.x, r.y, r.angle, 1)}
        >{@render round()}</g
      >{/each}
  {/if}
  {#if seasoned > 0}{#each shreds as s, i (s)}{#if i % 3 === 0 && seasoned >= i / shreds.length}<circle
          cx={s.x}
          cy={s.y - 1}
          r="1.1"
          fill={i % 2 ? "#625442" : "#faf2d5"}
          stroke="none"
        />{/if}{/each}{/if}
  {#if cream > 0}
    <defs
      ><clipPath id={`${id}-cream`}
        ><rect x="55" y="81" width={213 * cream} height="59" /></clipPath
      ></defs
    >
    <g clip-path={`url(#${id}-cream)`}>
      <path
        d="M66 103 q-3 -8 18 -8 q16 -7 30 -1 q13 -6 28 -1 q20 -8 33 -1 q13 -6 32 0 q18 -4 27 3 q19 -4 19 8 q12 3 6 11 q12 8 -4 14 q-12 6 -29 2 q-18 7 -33 2 q-18 6 -39 1 q-18 6 -33 0 q-20 4 -29 -2 q-23 4 -28 -4 q-12 -4 -3 -12 q-8 -7 5 -12Z"
        fill={`rgb(${mix(251, 227, gold)} ${mix(239, 172, gold)} ${mix(203, 85, gold)})`}
        stroke="#c6ab7b"
        stroke-width="1.3"
      />
      <path
        d="M76 111 q17 -8 40 -4 m10 -4 q21 -5 43 -2 m15 18 q25 -7 53 -4 m-125 9 q15 -5 26 -3"
        fill="none"
        stroke={gold > 0.6 ? "#bd8547" : "#eadbb4"}
        stroke-width="2"
      />
    </g>
  {/if}
  {#each shreds as s, i (s)}
    {@const start = 0.06 + (0.75 * i) / shreds.length}
    {@const fall = part(cheese, start, start + 0.11)}
    {#if cheese > start}
      <g transform="translate({s.x} {mix(78, s.y, fall * fall)}) rotate({s.a})"
        ><path
          d="M-3.5 0 q4 -2 8 0"
          fill="none"
          stroke={gold > 0.5 && i % 4 === 0 ? "#ab7136" : "#e4be6c"}
          stroke-width={gold > 0.5 ? 2.8 : 2}
        /></g
      >
    {/if}
  {/each}
{/snippet}

{#snippet bacon(crisp: number)}
  <g transform="scale({1 - 0.12 * crisp} 1)">
    <path
      d="M-31 -5 q7 -4 15 -1 q7 3 16 -1 q8 -3 15 0 q8 3 16 -1 l-1 10 q-9 4 -17 0 q-7 -3 -14 0 q-9 3 -16 0 q-7 -3 -14 1Z"
      fill={`rgb(${mix(222, 158, crisp)} ${mix(136, 70, crisp)} ${mix(127, 48, crisp)})`}
      stroke="#884a39"
      stroke-width="1.4"
    />
    <path
      d="M-28 -2 q7 -3 13 0 q8 3 15 -1 q8 -3 15 0 q7 2 13 -1 M-22 3 q4 -2 10 0 m17 -2 q5 -2 10 0"
      fill="none"
      stroke={crisp > 0.65 ? "#dfac77" : "#f5d6b7"}
      stroke-width="2.3"
    />
  </g>
{/snippet}
{#snippet breast(cooked: boolean)}<g transform="scale(.48) translate(-153 -122)"
    ><ChickenBreast {cooked} /></g
  >{/snippet}
{#snippet pea()}<circle
    r="3.8"
    fill="#83a34d"
    stroke="#54743c"
    stroke-width=".9"
  /><path
    d="M-2 -1 q.5 -1.5 2 -1.4"
    fill="none"
    stroke="#bbd680"
    stroke-width="1.1"
  />{/snippet}
{#snippet spinach(wilt: number)}
  <g transform="scale({1 - 0.3 * wilt} {1 - 0.53 * wilt})"
    ><path
      d="M-14 3 Q-17 -2 -12 -7 Q-13 -13 -6 -14 Q4 -18 13 -10 Q21 -4 18 2 Q12 11 3 11 Q-6 13 -14 3Z"
      fill={wilt > 0.5 ? "#567a44" : "#7ba856"}
      stroke="#45683d"
      stroke-width="1.4"
    /><path
      d="M-19 6 Q-9 2 13 -7 M-3 1 l1 -7 M1 -1 l8 3"
      fill="none"
      stroke="#bcce86"
      stroke-width="1.2"
    /></g
  >
{/snippet}
{#snippet helping()}
  <path
    d="M-26 -7 L11 -13 L28 -5 L21 10 L-19 13 L-29 5Z"
    fill="#d6b378"
    stroke="#997044"
  />
  <path
    d="M-26 -6 Q-10 -2 25 -6 M-23 0 Q-8 5 20 -1 M-21 6 Q-6 10 18 4"
    fill="none"
    stroke="#f2dca6"
    stroke-width="3"
  />
  <path
    d="M-28 -6 q-4 -5 5 -7 q8 -6 17 -4 q10 -6 19 -3 q9 -3 14 3 q7 3 1 8 q-9 5 -17 3 q-10 5 -18 2 q-11 5 -21 -2Z"
    fill="#dfac61"
    stroke="#aa7e48"
  />
  <path
    d="M-21 -10 l7 -2 m6 3 l8 -3 m7 -4 l6 1 m6 -2 l3 2"
    stroke="#a9743d"
    fill="none"
    stroke-width="2.5"
  />
{/snippet}
