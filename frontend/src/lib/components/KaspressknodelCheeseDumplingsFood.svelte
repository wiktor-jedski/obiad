<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { mix, onionDie } from "./ZucchiniKitchen.svelte";
  import { breadCube } from "./TiroleanDumplingsFood.svelte";
  import { ribbon as potatoRibbon } from "./PotatoAndCarrotPancakesFood.svelte";

  export { cheese, ribbon, crumbMix, dumpling, onions, flecks, powder };
  const disk = sites(52);
  export const shreds = disk.map((_, i) => ({ ...disk[(i * 19) % 52], i }));
  export const dice = sites(24);
  export const crumbSites = sites(27);
  const markings = sites(24);
  export const boardPlaces = [
    [175, 96],
    [220, 130],
    [144, 147],
  ];
  export const panPlaces = [
    [109, 109],
    [178, 111],
    [144, 135],
  ];
  const skin =
    "M-17 1 C-19 -5 -15 -14 -9 -17 C-4 -21 3 -20 9 -17 Q18 -13 18 -5 Q21 3 16 9 Q12 16 4 17 Q-5 20 -12 14 Q-18 10 -17 1Z";
</script>

{#snippet cheese()}
  <path
    d="M-31 -5 L8 -21 Q23 -21 31 -15 L31 8 L-30 20Z"
    fill="#edc76c"
    stroke="#9b763d"
    stroke-width="2"
  />
  <path
    d="M-31 -5 L8 -21 Q23 -21 31 -15 L-5 0Z"
    fill="#ffe6a1"
    stroke="#bc9553"
    stroke-width="1.4"
  />
  <path
    d="M-31 -5 L-5 0 L31 -15 V8 L-30 20Z"
    fill="#efcc78"
    stroke="#b39153"
    stroke-width="1.2"
  />
  <path d="M-29 17 L31 5 V9 L-30 21Z" fill="#bf923e" stroke="none" />
  <g fill="#d5ab56" stroke="#c69d4e" stroke-width=".7"
    ><ellipse cx="-19" cy="7" rx="3.6" ry="2.6" /><ellipse
      cx="4"
      cy="4"
      rx="2.9"
      ry="2.1"
    /><ellipse cx="21" cy="-4" rx="2.4" ry="2.2" /></g
  >
{/snippet}

{#snippet ribbon(i: number)}
  {#if i < 30}{@render potatoRibbon(i)}{:else}
    <path
      d="M-9 1 q3 1 6 -2 t6 -.3 t6 -1.7"
      stroke="#c49447"
      fill="none"
      stroke-width="3.6"
    />
    <path
      d="M-9 .6 q3 1 6 -2 t6 -.3 t6 -1.7"
      stroke={i % 3 ? "#edc460" : "#ffdc7e"}
      fill="none"
      stroke-width="2.3"
    />
  {/if}
{/snippet}

{#snippet onions(brown: number)}
  {@render onionDie()}
  <g opacity={brown}>
    <path
      d="M-4 -2 L0 -5 L5 -3 V3 L1 5 L-4 3Z"
      fill="#c68c42"
      stroke="#98672e"
      stroke-width="1.1"
    />
    <path
      d="M-4 -2 L1 0 L5 -3 M1 0 V4"
      fill="none"
      stroke="#edc16d"
      stroke-width="1.1"
    />
  </g>
{/snippet}

{#snippet flecks(i: number, onion: number)}
  {#if i % 6 === 0 || i % 6 === 4}<path
      d="M-3 -1 l2 -2 1.5 1 1.5 -.8 1.5 2 -2 2 -1 -.8 -2 1Z"
      fill={i % 2 ? "#567e41" : "#658843"}
      stroke="none"
    />
  {:else if i % 6 === 1}<path
      d="M-4 0 q2 -2 5 -1 l3 -1"
      stroke="#e9b64d"
      stroke-width="2.1"
      fill="none"
    />
  {:else if i % 6 === 2}<path
      d="M-3 -1 l3 -2 3 1 -1 3 -3 1Z"
      fill="#c49558"
      stroke="#b98647"
      stroke-width=".6"
    />
  {:else if i % 6 === 3}<path
      d="M-2.6 -1.6 l4.4 -.8 .8 3 -4 1Z"
      fill="#ad732e"
      stroke="none"
      opacity={onion}
    />
  {:else}<path
      d="M-3 -1.5 l3 -1.6 3.2 2 -2 2 -3.4 .2Z"
      fill="#fff0c4"
      stroke="none"
    />{/if}
{/snippet}

<!-- Rough soaked bread becomes cohesive under the spoon; the embedded crust, cheese and parsley remain. -->
{#snippet crumbMix(smooth: number, onion: number)}
  <g transform="scale({1 - 0.23 * smooth} {1 + 0.49 * smooth})">
    <path
      d="M-57 2 Q-62 -6 -49 -11 Q-43 -17 -31 -15 Q-22 -22 -12 -19 Q-4 -23 5 -20 Q18 -24 28 -17 Q39 -18 44 -13 Q57 -13 59 -5 Q68 4 54 9 Q42 16 28 12 Q14 18 -2 14 Q-15 17 -29 12 Q-47 15 -57 2Z"
      fill="#e2c689"
      stroke="#a88b58"
      stroke-width="1.6"
    />
    <path
      d="M-40 -9 q12 -7 25 -6 m33 25 q16 1 25 -5"
      stroke="#f9e3b1"
      fill="none"
      stroke-width="2.2"
    />
    {#each crumbSites as s (s.i)}
      <g transform="translate({54 * s.x} {13 * s.y - 3}) rotate({s.angle})">
        {#if s.i % 4 === 0}<g
            transform="scale({0.55 - 0.24 * smooth} {0.5 - 0.22 * smooth})"
            >{@render breadCube(s.i, 1)}</g
          >
        {:else}{@render flecks(s.i, onion)}{/if}
      </g>
    {/each}
  </g>
{/snippet}

{#snippet dumpling(flat: number, gold = 0, edge = gold, face = 0)}
  <!-- Flatten about the contact surface, then keep the same contour when the patty turns. -->
  <g
    transform="translate(0 {-17 + 9 * flat}) scale({1 + 0.49 * flat} {1 -
      0.56 * flat})"
  >
    <path
      d={skin}
      transform="translate(0 {1 + 4 * flat})"
      fill={`hsl(${41 - 10 * edge} 53% ${65 - 29 * edge}%)`}
      stroke="#9b743f"
      stroke-width="1.7"
    />
    <path
      d={skin}
      fill={`hsl(${43 - 7 * gold} ${63 + 7 * gold}% ${78 - 21 * gold}%)`}
      stroke={gold > 0.55 ? "#a36734" : "#ad915d"}
      stroke-width="1.55"
    />
    <path
      d="M-12 -7 q2 -6 8 -7 m10 25 q5 -2 7 -6"
      stroke={gold > 0.4 ? "#f1bf6d" : "#fff0c3"}
      fill="none"
      stroke-width="1.8"
    />
    {#each markings as s (s.i)}
      <g
        transform="translate({s.x * 15.3 * (face ? -1 : 1)} {s.y *
          14.8}) rotate({s.angle}) scale(.72)"
      >
        {#if s.i % 3 !== 0}<path
            d="M-3 -1.5 q2 -2.4 4.5 -1.6 l1.8 1.5 -2.7 .6 -1.1 2.2 -3 -.8Z"
            fill={s.i % 3 === 1 ? "#9a552b" : "#b26b2f"}
            stroke="none"
            opacity={gold * 0.95}
          />{/if}
        <g opacity={mix(1, 0.7, gold)}>{@render flecks(s.i, 1)}</g>
      </g>
    {/each}
  </g>
{/snippet}

{#snippet powder()}
  <path
    d="M-35 3 q5 -6 12 -8 q8 -10 15 -10 q10 -10 18 -2 q7 0 15 9 l11 8 q-9 8 -36 7 q-22 0 -35 -4Z"
    fill="#f7edda"
    stroke="#bbad91"
    stroke-width="1.3"
  />
  <path
    d="M-21 -3 l9 -5 m15 -4 6 2 m5 9 7 2"
    stroke="#ded0b6"
    stroke-width="1.4"
    fill="none"
  />
{/snippet}
