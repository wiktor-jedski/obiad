<svelte:options namespace="svg" />

<script module lang="ts">
  import { round } from "./ChickenGratinFood.svelte";
  import { piece } from "./ChickenParmentierFood.svelte";
  import { grated } from "./FrenchOnionSoupFood.svelte";
  import { part } from "./ZucchiniKitchen.svelte";
  export { frond, bulb, sliver, vegetable, panBed, ramekin };
  const pinnae = [7, 15, 23, 31, 39];
  const sides = [-1, 1];
  const flutes = [-4, -3, -2, -1, 0, 1, 2, 3, 4];
  function sites(n: number) {
    return Array.from({ length: n }, (_, i) => {
      const a = i * 2.39996,
        r = Math.sqrt((i + 0.5) / n);
      return {
        i,
        x: r * Math.cos(a),
        y: r * Math.sin(a),
        a: ((i * 41) % 64) - 32,
      };
    });
  }
  export const cheese = sites(37);
  export const seasoning = sites(36);
  const top = sites(11);
  export const vegetables = [0, 1, 2].flatMap((kind) =>
    sites(kind === 0 ? 10 : kind === 1 ? 9 : 15).map((s) => ({
      ...s,
      kind,
      x: (kind === 1 ? -1 : 1) * s.x * 75,
      y: s.y * 23,
      a: s.a + (kind === 1 ? 7 : 0),
    })),
  );
  function leftInPan(x: number, y: number, scoops: number) {
    const batch = (x >= 0 ? 1 : 0) + (y >= 0 ? 2 : 0);
    return 1 - part(scoops, batch, batch + 1);
  }
  export const butterPath = Array.from({ length: 77 }, (_, i) => {
    const angle = (i * Math.PI) / 12,
      r = 1 - (0.9 * i) / 76;
    return [36 * Math.cos(angle) * r, 11.8 * Math.sin(angle) * r + 2 * (1 - r)];
  });
  const swirl = butterPath
    .map(([x, y], i) => `${i ? "L" : "M"}${x.toFixed(2)} ${y.toFixed(2)}`)
    .join(" ");
</script>

<!-- One of the fine compound leaves reserved from the stalks. Base at (0,0). -->
{#snippet frond()}
  <path
    d="M0 0 Q16 1 32 -1 Q43 -2 50 -4"
    stroke="#587a40"
    fill="none"
    stroke-width="2.1"
  />
  {#each pinnae as x, i (x)}
    {#each sides as sign (sign)}
      <g
        transform="translate({x} {-i * 0.55}) scale({1 - i * 0.11} {sign *
          (1 - i * 0.11)})"
        fill="none"
        stroke={i % 2 ? "#4b7953" : "#59874f"}
        stroke-width="1.7"
      >
        <path
          d="M0 0 Q7 -3 13 -15 M4 -2 Q5 -8 3 -12 M6 -5 Q12 -6 15 -10 M8 -7 Q8 -13 7 -16 M10 -10 Q14 -12 16 -16"
        />
      </g>
    {/each}
  {/each}
{/snippet}

{#snippet bulb()}
  <g stroke="#77845d" stroke-width="1.55">
    <path
      d="M-11 -7 Q-16 -23 -23 -34 l6 -3 Q-7 -26 -4 -16 L-7 -36 l7 -1 4 22 3 -20 7 1 Q13 -21 12 -13 Q15 -7 25 0 C37 10 34 25 18 30 Q1 36 -20 28 Q-39 18 -33 6 Q-30 -2 -22 -5Z"
      fill="#cfdbac"
    />
    <path
      d="M-19 -30 Q-10 -14 -9 -9 Q-13 -2 -21 5 Q-31 16 -19 25 Q-12 30 -1 30 Q-21 22 -12 9 Q-3 -3 -5 -12"
      fill="#e6eac9"
    />
    <path
      d="M-3 -30 Q-1 -16 2 -12 Q7 -4 1 3 Q-11 17 0 29 Q13 34 26 23 Q35 14 26 5 Q18 -2 13 -10 Q10 -16 12 -27"
      fill="#f2f1d7"
    />
    <path
      d="M4 28 Q-1 19 8 8 Q16 -1 11 -10 M15 26 Q21 19 18 12 M-22 21 Q-27 13 -20 7"
      fill="none"
      stroke="#b4c391"
      stroke-width="1.9"
    />
    <path d="M-8 30 Q0 32 8 31 L6 34 Q0 36 -7 33Z" fill="#c2b483" />
    <path
      d="m-23 -34 6 -3 m10 1 7 -1 m7 2 7 1"
      stroke="#94a76f"
      stroke-width="2.6"
    />
  </g>
{/snippet}

{#snippet sliver()}
  <path
    d="M-18 -4 Q-14 -7 -10 -5 Q-7 1 1 4 Q10 6 19 -2 Q17 5 9 8 Q1 12 -8 8 Q-14 4 -18 -4Z"
    fill="#edefce"
    stroke="#9aa77a"
    stroke-width="1.4"
  />
  <path
    d="M-13 -3 Q-5 12 10 6"
    stroke="#b7c894"
    stroke-width="1.55"
    fill="none"
  />
{/snippet}

{#snippet vegetable(kind: number)}
  {#if kind === 0}{@render round()}{:else if kind === 1}{@render sliver()}{:else}{@render piece(
      "garlic",
    )}{/if}
{/snippet}

<!-- Local coordinates: the shared skillet's working surface, centred on (146,120). -->
{#snippet panBed(
  milk: number,
  cream: number,
  spice: number,
  angle = 0,
  remaining = 1,
)}
  {@const liquid = (3 * milk + 4 * cream) / 7}
  {@const scoops = 4 * (1 - remaining)}
  {@const pool = `translate(${-21 * (1 - liquid) + 32 * (1 - remaining)} ${9 * (1 - remaining)}) scale(${Math.sqrt(liquid * remaining)})`}
  {#if remaining > 0}
    {#if liquid > 0}
      <g transform={pool}>
        <ellipse
          rx="94"
          ry="30"
          fill={cream > 0.1 ? "#f4e3bf" : "#f9f0d7"}
          stroke="#d7c6a5"
          stroke-width="1.4"
        />
      </g>
    {/if}
    {#each vegetables as v (v)}
      {@const amount = leftInPan(v.x, v.y, scoops)}
      {#if amount > 0}<g
          opacity={amount}
          transform="translate({v.x * Math.cos(angle) -
            2.9 * v.y * Math.sin(angle)} {v.y * Math.cos(angle) +
            (v.x * Math.sin(angle)) / 3.3}) rotate({v.a * 0.48 +
            15 * Math.sin(angle)}) scale({v.kind === 0
            ? 0.97
            : v.kind === 1
              ? 0.74
              : 0.81})"
        >
          {@render vegetable(v.kind)}
        </g>{/if}
    {/each}
    {#if liquid > 0}<g
        transform={pool}
        opacity={liquid * 0.68}
        stroke="#f9ebce"
        stroke-width="2.2"
        fill="none"
        ><path
          d="M-69 7 q11 4 20 1 m22 12 q12 3 21 0 m29 -31 q11 -1 19 1 m4 23 q10 2 16 -2"
        /></g
      >{/if}
    {#each seasoning as s (s.i)}
      {#if s.i < spice * seasoning.length}<ellipse
          cx={80 * s.x}
          cy={s.y * 24}
          rx={s.i < 18 ? 1.4 : 1.35}
          ry="1"
          opacity={leftInPan(s.x, s.y, scoops)}
          fill={s.i < 18 ? "#fff9e7" : "#58493a"}
          stroke={s.i < 18 ? "#c5b495" : "none"}
          stroke-width=".45"
        />{/if}
    {/each}
  {/if}
{/snippet}

<!-- Fluted 150 ml ceramic dish; (0,0) is the centre of its opening. -->
{#snippet ramekin(grease: number, fill: number, parmesan: number, gold = 0)}
  <path
    d="M-49 -1 L-43 31 Q-39 42 0 43 Q38 43 43 31 L49 -1Z"
    fill="#a8c9cc"
    stroke="#506c72"
    stroke-width="2"
  />
  {#each flutes as k (k)}
    {@const h = 1 - (k / 5) ** 2}
    <path
      d="M{k * 9.8} {8 + 8 * h} l{-k * 0.95} {18 + 3 * h}"
      fill="none"
      stroke="#779aa2"
      stroke-width="3.5"
    />
    <path
      d="M{k * 9.8 + 2.7} {8 + 8 * h} l{-k * 0.95} {17 + 3 * h}"
      fill="none"
      stroke="#d9e8e4"
      stroke-width="1.9"
    />
  {/each}
  <ellipse rx="50" ry="20" fill="#d9e7e2" stroke="#58757b" stroke-width="2.1" />
  <ellipse
    rx="45"
    ry="16.8"
    fill="#abc2c0"
    stroke="#8ca6a6"
    stroke-width="1.25"
  />
  <path
    d="M-38 4 Q-14 -11 17 -8 Q29 -7 37 -3"
    fill="none"
    stroke="#d2dfd8"
    stroke-width="2.1"
  />
  {#if grease > 0 && fill < 1}
    <path
      d={swirl}
      pathLength="1"
      stroke-dasharray="{grease} 2"
      fill="none"
      stroke="#f7dc8d"
      stroke-width="3.3"
      opacity=".8"
    />
    <path
      d={swirl}
      pathLength="1"
      stroke-dasharray="{grease} 2"
      fill="none"
      stroke="#ffebac"
      stroke-width="1.1"
    />
  {/if}
  {#if fill > 0}
    {@const spread = `scale(${0.27 + 0.73 * Math.sqrt(fill)} ${0.31 + 0.69 * Math.sqrt(fill)})`}
    <g transform="translate(0 {3.5 * (1 - fill)})">
      <ellipse
        transform={spread}
        rx="45"
        ry="16.8"
        fill="#f4e3bf"
        stroke="#d6bc8d"
        stroke-width="1.3"
      />
      {#each top as s (s.i)}
        {#if s.i < fill * top.length}<g
            opacity={Math.min(1, fill * top.length - s.i)}
            transform="translate({s.x * 31} {s.y * 10}) rotate({s.a *
              0.5}) scale(.70 .49)"
            >{@render vegetable(s.i % 3 === 0 ? 1 : 0)}</g
          >{/if}
      {/each}
      <g transform={spread}
        >{#each seasoning.slice(18, 30) as s (s.i)}<circle
            cx={s.x * 35}
            cy={s.y * 12}
            r=".77"
            fill="#63503e"
            stroke="none"
          />{/each}</g
      >
    </g>
  {/if}
  {#if parmesan > 0 && gold < 1}
    <g opacity={1 - gold}>
      {#each cheese as s (s.i)}{#if s.i < parmesan * cheese.length}<g
            transform="translate({s.x * 40} {s.y * 13.4 -
              1}) rotate({s.a}) scale(.78)">{@render grated(s.i)}</g
          >{/if}{/each}
    </g>
  {/if}
  {#if gold > 0}
    <g opacity={gold}>
      <path
        d="M-45 0 Q-44 -9 -28 -13 Q-17 -20 -6 -16 Q6 -20 18 -16 Q31 -16 35 -11 Q47 -8 45 0 Q46 8 32 11 Q18 18 7 16 Q-7 19 -19 14 Q-39 14 -45 4Z"
        fill="#e5b461"
        stroke="#ab7943"
        stroke-width="1.6"
      />
      {#each top as s (s.i)}
        <g transform="translate({s.x * 31} {s.y * 10 - 1}) rotate({s.a * 0.4})">
          <path
            d="M-11 -1 Q-9 -5 -3 -5 Q5 -6 11 -2 Q12 1 5 3 Q-5 5 -11 1Z"
            fill={s.i % 3 === 0 ? "#d89f51" : "#ebc57c"}
            stroke="#c69657"
            stroke-width=".8"
          />
          <path
            d="M-7 -1 q3 -3 8 -2"
            fill="none"
            stroke="#f7dca1"
            stroke-width="1.2"
          />
        </g>
      {/each}
      {#each cheese as s (s.i)}
        <ellipse
          cx={s.x * 39}
          cy={s.y * 13}
          rx={1.2 + (s.i % 3) * 0.65}
          ry={0.8 + (s.i % 2) * 0.47}
          fill={s.i % 3 ? "#ae763a" : "#f6d395"}
          opacity={0.55 + 0.45 * part(gold, 0.4, 1)}
          stroke="none"
        />
      {/each}
    </g>
  {/if}
{/snippet}
