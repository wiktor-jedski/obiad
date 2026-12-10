<svelte:options namespace="svg" />

<script module lang="ts">
  import SoupVessel from "./SoupVessel.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { bowl } from "./ZucchiniKitchen.svelte";
  import { yolk } from "./EggYolk.svelte";

  export { elbow, cheddar, pot, egg, saltBowl, filling, heap, crumb };
  export const pasta = sites(38).sort((a, b) => a.y - b.y);
  export const strands = sites(51);
  export const reserved = sites(9);
  export const topping = sites(71).sort((a, b) => a.x - b.x);
  export const pats = [
    [-53, -10],
    [-5, -15],
    [45, -9],
    [-33, 8],
    [20, 6],
    [62, 5],
  ];
  const foam = sites(23);
  const salt = sites(17);
  export const custard = "#f1d395";
</script>

{#snippet elbow(soft = 1, cheese = 0, gloss = 0)}
  <g
    transform="scale({0.88 + 0.12 * soft} {0.9 + 0.1 * soft})"
    stroke-width="1.1"
    stroke="#a57637"
  >
    <path
      d="M-10.7 3.8 C-12 -3 -7.5 -9.7 -.6 -9.8 C5.3 -10.2 10.6 -6.1 11 -.8 L5.3 2 C4.4 -1.6 2.4 -3.1 .2 -2.6 C-2.5 -2.3 -4.5 .2 -4.1 4.3Z"
      fill={`hsl(${42 - 6 * cheese} 81% ${66 + 8 * soft - 7 * cheese}%)`}
    />
    <path
      d="M-8.8 1.4 C-9.4 -3.5 -5.3 -8.2 -.8 -8.2 M-6.2 .1 Q-6.3 -4.5 -2 -6"
      stroke="#fff0b3"
      fill="none"
      stroke-width="1.05"
    />
    <ellipse
      cx="-7.4"
      cy="4"
      rx="3.4"
      ry="1.8"
      transform="rotate(7 -7.4 4)"
      fill="#9c662e"
      stroke="#f2d18a"
    />
    <ellipse
      cx="8.1"
      cy=".6"
      rx="3.3"
      ry="1.6"
      transform="rotate(-25 8.1 .6)"
      fill="#ab7539"
      stroke="#fbe49a"
    />
    {#if cheese > 0}<path
        d="M-7.8 -4.9 Q-5 -9 .1 -9 Q7.2 -9.6 9 -3.8 Q7 -3.4 6.2 -2.4 Q5.1 .6 3.9 -2 Q3.8 -5.5 1 -4.8 Q-1 -5 -2.3 -4 Q-3.4 -2.2 -4.5 -3.5 Q-5 -5.2 -7.8 -4.9Z"
        fill="#efaf45"
        stroke="#c28838"
        stroke-width=".65"
        opacity={cheese}
      />{/if}
    {#if gloss > 0}<path
        d="M-5.8 -6 Q-2.5 -8.7 .6 -8 M3.1 -7.6 l1.6 .8"
        stroke="#fff4bc"
        fill="none"
        stroke-width="1.55"
        opacity={gloss}
      />{/if}
  </g>
{/snippet}

{#snippet cheddar(i: number)}
  <g fill="none" stroke-linecap="round">
    <path
      d="M-5.4 1.9 q2.9 -.4 4.4 -2.4 t5.6 -1.8"
      stroke="#b07632"
      stroke-width="3.2"
    />
    <path
      d="M-5.5 1.5 q2.9 -.4 4.4 -2.4 t5.6 -1.8"
      stroke={i % 3 === 0 ? "#ffe19a" : "#f6b94e"}
      stroke-width="2.35"
    />
  </g>
{/snippet}
{#snippet crumb(i: number)}
  <path
    d="m-2.9 -.8 1.3 -1.1 1.3 .4 .5 1.5 -1.5 .5 -1.4 -.3Z M.4 1.1 2.8 .5l1 1.2 -1.5 1.2 -1.8 -.5Z M1.8 -2.6l1.3 -.5 .9 1.2 -1.4 .6Z"
    fill={i % 3 === 0 ? "#976234" : i % 3 === 1 ? "#c7934f" : "#e9bd73"}
    stroke="#8c653b"
    stroke-width=".55"
  />
{/snippet}
{#snippet heap(small = false)}
  {#each small ? reserved : strands as s (s.i)}
    <g
      transform="translate({s.x * (small ? 30 : 42)} {s.y * (small ? 6 : 9) -
        5 * (1 - s.x * s.x)}) rotate({s.angle}) scale({small ? 1.13 : 1})"
      >{@render cheddar(s.i)}</g
    >
  {/each}
{/snippet}
{#snippet saltBowl(amount: number)}
  {@render bowl()}
  <g transform="scale({Math.sqrt(amount)})" stroke="#beb8a3" stroke-width="1">
    <path
      d="M-48 2 Q-39 -2 -33 -4 Q-23 -4 -14 -9 Q-2 -15 12 -9 Q27 -6 33 -4 Q40 -3 48 2 Q25 11 0 11 Q-31 10 -48 2Z"
      fill="#fffaf0"
    />
    {#each salt as s (s.i)}<path
        d="m{37 * s.x} {6 * s.y - 1} 2 -1.7 1.9 1 -2 1.5Z"
        fill="#dfdccb"
      />{/each}
  </g>
{/snippet}
{#snippet pot(color: string)}<g transform="translate(-160 -112)"
    ><SoupVessel fill={color} /></g
  >{/snippet}

{#snippet filling(
  angle: number,
  turning: number,
  cheese: number,
  shine: number,
  wet: number,
)}
  {#if wet > 0}<ellipse
      cx={-19 * (1 - wet)}
      rx={59 * Math.sqrt(wet)}
      ry={14 * wet}
      fill={custard}
      stroke="#c39d64"
      stroke-width=".8"
    />{/if}
  {#each pasta as s (s.i)}
    {@const theta = 0.43 * turning * Math.sin(angle)}
    {@const x = s.x * Math.cos(theta) - s.y * Math.sin(theta)}
    {@const y = s.x * Math.sin(theta) + s.y * Math.cos(theta)}
    <g
      transform="translate({50 * x} {10 * y -
        1.9 * (1 - x * x)}) rotate({s.angle +
        14 * turning * Math.sin(angle + s.i * 0.12)}) scale(.69)"
      >{@render elbow(1, cheese, shine)}</g
    >
  {/each}
{/snippet}

{#snippet egg(beaten: number, milk: number, speckles = 0)}
  <ellipse
    rx={37 + 17 * beaten + 8 * milk}
    ry={8 + 3.4 * beaten + 2 * milk}
    cy={2 * (1 - milk)}
    fill={`hsl(${47 - 5 * milk} ${44 + 35 * beaten - 16 * milk}% ${86 - 22 * beaten + 13 * milk}%)`}
    stroke="#bf9c5e"
    stroke-width="1.1"
  />
  {#if beaten < 1}<g
      transform="translate({-5 - 7 * beaten} 1) scale({1 + beaten * 0.6} {1 -
        beaten})">{@render yolk(0, 0, 1.34)}</g
    >{/if}
  {#if beaten > 0}
    <g
      opacity={beaten * (1 - 0.66 * milk)}
      fill="#fff1b7"
      stroke="#c9a158"
      stroke-width=".7"
    >
      {#each foam as s (s.i)}<ellipse
          cx={s.x * 46}
          cy={s.y * 8}
          rx={1.2 + (s.i % 3) * 0.65}
          ry={0.8 + (s.i % 3) * 0.4}
        />{/each}
    </g>
  {/if}
  {#if speckles > 0}<g opacity={speckles} stroke="none"
      >{#each salt as s (s.i)}<ellipse
          cx={52 * s.x}
          cy={9 * s.y}
          rx=".95"
          ry=".68"
          fill={s.i % 3 ? "#ae8764" : "#bc6237"}
        />{/each}</g
    >{/if}
{/snippet}
