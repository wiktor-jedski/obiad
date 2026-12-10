<svelte:options namespace="svg" />

<script module lang="ts">
  export { half, quarter, pulp, bite, basilRibbon, chilli, sesame };
  const seedXs = [-33, -26, -19, -12, -5, 2, 9, 16, 23, 30, 35];
</script>

{#snippet half()}
  <path
    d="M-41 -1 Q-42 -7 -34 -8 Q-1 -11 34 -8 Q41 -7 41 -2 L40 3 Q36 10 24 10 L-30 10 Q-39 9 -41 -1Z"
    fill="#b1ce86"
    stroke="#789757"
    stroke-width="1.2"
  />
  <path
    d="M-41 -1 Q-41 -7 -32 -8 Q2 -10 34 -8 Q43 -7 40 -1 Q37 4 25 4 L-28 5 Q-39 5 -41 -1Z"
    fill="#edf2ca"
    stroke="#a4bc7c"
    stroke-width=".9"
  />
  <path
    d="M-36 -1 Q-27 -6 0 -5 T36 -3 Q30 1 7 1 L-30 2Z"
    fill="#bfd28f"
    stroke="none"
  />
  {#each seedXs as x, i (x)}<g fill="#f7f1bc" stroke="none"
      ><ellipse
        cx={x}
        cy={-2.7 + (i % 2) * 0.5}
        rx="2.3"
        ry=".95"
        transform="rotate(-10 {x} -2.7)"
      /><ellipse cx={x + 1} cy="-.15" rx="1.6" ry=".75" /></g
    >{/each}
{/snippet}

<!-- The narrow trough stays visible after the watery seed core is lifted away. -->
{#snippet quarter()}
  <path
    d="M-41 -.9 Q-39 -4.6 -35 -5.2 Q-15 -6.1 33 -5.4 Q39 -5.1 41 -3.2 L40 1.4 Q38.5 5.2 34 6 L-33 6.7 Q-39 6.4 -41 2.4Z"
    fill="#c4db9d"
    stroke="#839e64"
    stroke-width=".85"
  />
  <path
    d="M-41 -.9 Q-39 -4.7 -35 -5.2 Q-14 -6.1 33 -5.4 Q39 -5.1 41 -3.2 L38.2 -.1 Q21 .2 1 1.3 L-35 2.7Z"
    fill="#e6edba"
    stroke="#a1b77a"
    stroke-width=".75"
  />
  <path
    d="M-35.4 -.8 Q-30 -3.1 -22 -3.3 L34 -3.8 Q35.7 -3.5 35 -2.8 Q28.6 -.9 13 -.8 L-33 1.1 Q-36 1.1 -35.4 -.8Z"
    fill="#b6cb8f"
    stroke="none"
  />
  <path
    d="M-34.6 .8 Q-12 -.2 4 -.6 L31 -2"
    fill="none"
    stroke="#f9f8d7"
    stroke-width=".8"
  />
  <path
    d="M-32 4.8 Q-16 5.5 -4 4.6 m12 -.2 20 -.6"
    fill="none"
    stroke="#dce8b6"
    stroke-width=".8"
  />
{/snippet}

{#snippet pulp()}
  <path
    d="M-37 -.8 Q-36 -3 -28 -3.8 Q-4 -5 26 -4.4 Q36 -4.6 37 -3.1 Q36.5 -1.1 27 -.8 L-29 1.4 Q-37 1.8 -37 -.8Z"
    stroke="#afc484"
    stroke-width=".6"
    fill="#d5e0a5"
  />
  {#each seedXs as x, i (x)}<ellipse
      cx={x}
      cy={-1.6 - i * 0.09 + (i % 2) * 0.85}
      rx={2.25 - (i % 3) * 0.15}
      ry="1.1"
      transform="rotate({i % 2 ? -14 : 12} {x} -2)"
      fill="#fff6c1"
      stroke="#b9bd7a"
      stroke-width=".48"
    />{/each}
{/snippet}

<!-- A short quarter-cylinder: two cut planes and a curved peeled outer wall. -->
{#snippet bite(i: number, coat = 0)}
  <g transform="scale({i % 3 === 0 ? -1 : 1} 1)">
    <path
      d="M-9 -.8 L-4.1 -6.7 Q-1.8 -5.1 .1 -6.7 L3.1 -7.3 L9.8 -2.8 Q9.2 3.2 3.6 6.5 L-3.1 7.3 L-8.8 3.2Z"
      fill={i % 3 === 0 ? "#beda9a" : "#c6da99"}
      stroke="#809955"
      stroke-width="1"
    />
    <path
      d="M-9 -.8 L-4.1 -6.7 Q-1.8 -5.1 .1 -6.7 L3.1 -7.3 L9.8 -2.8 L4 -1.8 Q2.2 -.2 1 -1.1 L-3.2 3.1Z"
      fill="#ebefbd"
      stroke="#a3b97a"
      stroke-width=".7"
    />
    <path
      d="M-3.2 3.1 L1 -1.1 Q2.2 -.2 4 -1.8 L9.8 -2.8 Q9.6 2.2 5.1 5.4 Q1.6 7.5 -3.1 7.3Z"
      fill="#dbe8b0"
      stroke="#a0b77b"
      stroke-width=".7"
    />
    <path
      d="M-5.8 -.8 l3.6 -3.9"
      fill="none"
      stroke="#f8f6d5"
      stroke-width="1"
    />
    {#if coat > 0}<g opacity={coat}
        ><path
          d="M-8.2 2 L-2.9 5.7 Q2 5.5 6.1 2.5 Q2.3 7.5 -3 7 L-8.2 3Z"
          fill="#c8ae58"
          stroke="none"
        /><path
          d="M-5.9 -2.2 l2 -2.25 M1.5 2.3 l2.8 -1.15"
          fill="none"
          stroke="#fffcee"
          stroke-width="1.55"
        /></g
      >{/if}
  </g>
{/snippet}

{#snippet basilRibbon(i: number)}
  <path
    d={i % 2
      ? "M-6 2 Q-7 -.7 -4 -2 Q-1.7 -3 1 -1 Q3.3 1 6 -2.4 Q5 1.8 2.4 1.7 Q.7 2 -1.2 .3 Q-4.8 -2.1 -6 2Z"
      : "M-5.8 -1.8 Q-3.3 1.4 -.4 -.4 Q3.8 -3.2 6.2 -.8 Q4.7 -1.4 2.9 .1 Q-2.7 5.1 -5.8 -1.8Z"}
    fill={i % 3 ? "#528046" : "#397244"}
    stroke="#39653a"
    stroke-width=".55"
  />
{/snippet}
{#snippet chilli(i: number)}
  <path
    d={i % 2
      ? "M-2.4 -.5 l2 -1 2.6 .9 -1 1.8 -2.5 -.2Z"
      : "M-1.9 -1.6 l2.7 .3 .9 1.5 -2.3 1Z"}
    fill={i % 4 ? "#b6432b" : "#e17b3d"}
    stroke="#923f28"
    stroke-width=".45"
  />
{/snippet}
{#snippet sesame(i: number)}
  <path
    d="M-2.9 .35 Q-2.3 -1.2 -.5 -1.45 Q1.7 -1.8 2.9 -.4 Q2.5 1 1 1.35 Q-1.4 1.9 -2.9 .35Z"
    fill={i % 4 === 0 ? "#cd9e54" : i % 3 ? "#f2d394" : "#e9bf76"}
    stroke="#ab843e"
    stroke-width=".55"
  />
{/snippet}
