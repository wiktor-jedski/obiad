<svelte:options namespace="svg" />

<script module lang="ts">
  export function part(t: number, start = 0, end = 1) {
    return Math.max(0, Math.min(1, (t - start) / (end - start)));
  }
  export function ease(t: number, start = 0, end = 1) {
    const p = part(t, start, end);
    return p * p * (3 - 2 * p);
  }
  export function mix(a: number, b: number, t: number) {
    return a + (b - a) * t;
  }

  // Stable landing places carry the same coarse ribbons from grater to batter.
  export const ribbons = Array.from({ length: 48 }, (_, i) => {
    const angle = i * 2.4;
    const radius = Math.sqrt(((i * 19) % 48) / 48);
    return {
      x: 47 * radius * Math.cos(angle),
      y: 13 * radius * Math.sin(angle) - 8 * (1 - radius),
      angle: ((i * 37) % 134) - 67,
      color: ["#c4db8a", "#7eab51", "#dbeaa7", "#4d873f"][i % 4],
    };
  });

  export {
    board,
    knife,
    zucchini,
    shred,
    heap,
    bowl,
    spoon,
    sieve,
    onionDie,
    batter,
  };
</script>

{#snippet board()}
  <path
    d="M51 79 H263 Q269 79 271 86 L295 160 Q298 172 285 175 H36 Q24 175 27 163 L46 85Z"
    fill="#a6774e"
  />
  <path
    d="M51 77 H263 Q269 77 271 84 L295 155 Q297 165 284 167 H38 Q26 167 28 157 L46 83Z"
    fill="#dfb889"
  />
  <path
    d="M48 153 q23 -4 52 -1 m96 9 q27 -4 49 -3 M70 87 l24 1"
    fill="none"
    stroke="#be946b"
    stroke-width="1.5"
  />
  <ellipse cx="274" cy="151" rx="6" ry="3" fill="#a37c58" />
{/snippet}

{#snippet knife()}
  <!-- The cutting edge runs from the near to the far side of the vegetable. -->
  <path d="M-1 12 Q-8 -1 -9 -26 L-7 -37 L1 -45 L7 -39 L6 -13Z" fill="#bed0d1" />
  <path
    d="M-1 10 L4 -14 L4 -34"
    fill="none"
    stroke="#f9f7de"
    stroke-width="2.7"
  />
  <path d="M-7 -37 L-6 -45 L2 -50 L8 -44 L5 -38Z" fill="#d7dfd5" />
  <path
    d="M-7 -44 L-12 -68 Q-12 -74 -4 -76 Q1 -77 3 -71 L9 -47 L4 -42Z"
    fill="#956146"
  />
  <circle cx="-4" cy="-67" r="1.8" fill="#eed2a0" stroke="none" />
{/snippet}

{#snippet zucchini()}
  <path
    d="M2 -6 L7 -7 C24 -7 53 -13 79 -11 Q91 -10 94 -3 Q98 6 89 9 C66 15 26 8 9 7 L3 5Z"
    fill="#4c824d"
  />
  <path
    d="M9 -3 C30 -2 58 -10 80 -7 Q86 -7 90 -4 M13 4 Q38 3 59 6"
    fill="none"
    stroke="#8fb56c"
    stroke-width="2.5"
  />
  <path d="M2 -6 L-4 -9 L-7 -5 L-2 4 L5 5 L7 0Z" fill="#779052" />
  <path
    d="M18 0 l2 -1 m13 -2 3 -1 m8 6 3 0 m13 -10 3 -1 m9 11 2 -1 m8 -6 2 0"
    fill="none"
    stroke="#c0ce83"
    stroke-width="1.3"
  />
{/snippet}

{#snippet shred(i: number)}
  <g fill="none" stroke-linecap="round">
    <path d="M-9 1 Q-5 -4 0 -1 T10 -2" stroke="#476039" stroke-width="4.5" />
    <path
      d="M-9 0 Q-5 -5 0 -2 T10 -3"
      stroke={ribbons[i].color}
      stroke-width="3.3"
    />
  </g>
{/snippet}

{#snippet heap()}
  {#each ribbons as ribbon, i (ribbon)}
    <g transform="translate({ribbon.x} {ribbon.y}) rotate({ribbon.angle})">
      {@render shred(i)}
    </g>
  {/each}
{/snippet}

{#snippet bowl()}
  <path d="M-71 0 Q-65 37 -30 49 Q0 57 30 49 Q65 36 71 0Z" fill="#62999a" />
  <path
    d="M-52 18 Q-44 33 -25 39"
    fill="none"
    stroke="#b9d6c7"
    stroke-width="4"
  />
  <ellipse rx="71" ry="18" fill="#c4dace" />
  <ellipse rx="65" ry="14.5" fill="#7da5a1" stroke-width="1.4" />
{/snippet}

{#snippet spoon()}
  <path
    d="M4 -6 L47 -52 Q51 -55 54 -51 Q56 -48 52 -45 L10 -2Z"
    fill="#a3bbbe"
  />
  <ellipse rx="15" ry="8.5" transform="rotate(-21)" fill="#d7e1dc" />
  <path
    d="M-10 4 Q-6 -4 7 -5"
    fill="none"
    stroke="#89a2a4"
    stroke-width="2.3"
  />
{/snippet}

{#snippet sieve()}
  <path
    d="M-59 -1 L-76 -5 Q-83 -5 -81 0 L-61 6 M55 -2 L104 -22 Q112 -25 114 -20 Q116 -16 109 -13 L62 6"
    fill="#b4c3c5"
  />
  <path d="M-60 0 Q-54 36 0 38 Q53 36 60 0Z" fill="#899a97" />
  <g fill="none" stroke="#e0e6d9" stroke-width="1.4">
    <path d="M-54 10 Q0 28 54 10 M-47 20 Q0 37 47 20 M-34 29 Q0 40 34 29" />
    <path
      d="M-49 4 Q-40 26 -23 34 M-34 6 Q-28 29 -15 36 M-18 7 Q-16 28 -6 37 M0 9 V37 M18 7 Q16 28 6 37 M34 6 Q28 29 15 36 M49 4 Q40 26 23 34"
    />
  </g>
  <ellipse rx="61" ry="13" fill="#dbe3de" />
  <ellipse rx="56" ry="9.5" fill="#7c8e87" stroke-width="1.3" />
{/snippet}

{#snippet onionDie()}
  <path
    d="M-4 -2 L0 -5 L5 -3 V3 L1 5 L-4 3Z"
    fill="#f1e5bc"
    stroke="#9b906a"
    stroke-width="1.2"
  />
  <path
    d="M-4 -2 L1 0 L5 -3 M1 0 V4"
    fill="none"
    stroke="#c3b688"
    stroke-width="1"
  />
{/snippet}

{#snippet batter()}
  <path
    d="M-56 3 Q-60 -3 -48 -9 Q-35 -17 -23 -13 Q-6 -21 9 -15 Q25 -17 35 -11 Q52 -11 58 -2 Q63 6 49 10 Q36 15 14 13 Q-4 19 -20 13 Q-44 16 -56 3Z"
    fill="#cfcc8d"
    stroke="#87834f"
  />
  {#each ribbons as ribbon, i (ribbon)}
    {#if i % 3 !== 0}
      <g
        transform="translate({ribbon.x} {ribbon.y}) rotate({ribbon.angle}) scale(.68)"
      >
        {@render shred(i)}
      </g>
    {:else if i % 2 === 0}
      <g transform="translate({ribbon.x} {ribbon.y}) scale(.65)"
        >{@render onionDie()}</g
      >
    {:else}
      <circle
        cx={ribbon.x}
        cy={ribbon.y}
        r="1.4"
        fill="#594e34"
        stroke="none"
      />
    {/if}
  {/each}
{/snippet}
