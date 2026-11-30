<svelte:options namespace="svg" />

<script module lang="ts">
  export {
    patty,
    tray,
    pattySites,
    cucumber,
    pickle,
    onionQuarter,
    onionArc,
    disc,
    lettuce,
    ribbon,
    garlic,
    tomato,
    wedgelip,
    pitaBack,
    pitaFront,
    pitaCap,
  };
  const pattySites = Array.from({ length: 12 }, (_, i) => ({
    x: 84 + 44 * (i % 4) + 3 * Math.floor(i / 4),
    y: 91 + 19 * Math.floor(i / 4),
    angle: ((i * 29) % 40) - 20,
  }));
  const specks = [
    [-9, -1],
    [-5, -6],
    [2, -7],
    [8, -3],
    [6, 2],
    [-2, 5],
    [-5, 1],
    [9, 0],
  ];
  const freckles = Array.from({ length: 38 }, (_, i) => {
    const a = i * 2.399,
      r = Math.sqrt(i / 39);
    return { x: 51 * r * Math.cos(a), y: 15 + 29 * r * Math.sin(a) };
  });
</script>

{#snippet patty()}
  <path
    d="M-15 -1 q-1 -5 3 -8 q2 -4 7 -3 q4 -4 9 -1 q6 -1 8 4 q5 4 3 10 q1 4 -4 7 q-4 5 -10 3 q-6 2 -10 -3 q-6 -2 -6 -9Z"
    fill="#986037"
    stroke="#63452e"
    stroke-width="1.7"
  />
  <path
    d="M-13 -2 q0 -6 6 -8 q6 -4 12 -1 q5 0 7 6 q1 5 -4 8 q-6 5 -13 2 q-8 0 -8 -7Z"
    fill="#b57c42"
    stroke="none"
  />
  {#each specks as s, i (s)}<path
      d="M{s[0]} {s[1]} l1.6 -.8"
      stroke={i % 3 === 0 ? "#687046" : i % 3 === 1 ? "#e3ac68" : "#875631"}
      stroke-width="1.8"
    />{/each}
{/snippet}
{#snippet tray()}
  <path
    d="M55 79 Q56 75 62 75 H249 Q255 75 256 79 L279 139 Q281 146 274 148 H42 Q34 148 37 140Z"
    fill="#7d9094"
    stroke="#46585b"
  />
  <path d="M61 81 H249 L270 139 H45Z" fill="#c0ccca" stroke="#899c9e" /><path
    d="M49 140 L65 86 H245"
    fill="none"
    stroke="#e1e8dd"
  />
{/snippet}
{#snippet cucumber()}
  <path
    d="M-37 -11 Q-43 -6 -39 7 Q-37 13 -28 13 L32 10 Q41 9 40 0 Q40 -10 32 -12 Q0 -15 -37 -11Z"
    fill="#cfdfa5"
    stroke="#89a46c"
  />
  <path
    d="M-30 -6 Q-9 -9 28 -7 m-56 13 l42 0"
    fill="none"
    stroke="#e5edc2"
    stroke-width="2.3"
  />
  <ellipse
    cx="-35"
    cy="1"
    rx="6"
    ry="10"
    fill="#dfebba"
    stroke="#9db981"
    stroke-width="1.1"
  />
{/snippet}
{#snippet pickle()}
  <path
    d="M-39 4 q-4 -9 4 -15 q6 -3 13 0 q23 6 46 0 q13 -5 16 6 q3 9 -8 13 q-27 10 -54 4 q-14 -1 -17 -8Z"
    fill="#81934d"
    stroke="#566a34"
  />
  <path
    d="M-31 -6 q12 3 19 3 m14 1 q10 -1 18 -4 M-23 5 q14 5 36 1"
    stroke="#adc173"
    fill="none"
    stroke-width="2.4"
  />
  {#each specks as s (s)}<circle
      cx={s[0] * 2.8}
      cy={s[1] * 0.83}
      r="1.2"
      fill="#637f42"
      stroke="none"
    />{/each}
{/snippet}
{#snippet disc(pickled: boolean)}
  <ellipse
    rx="12.5"
    ry="13.5"
    fill={pickled ? "#b4bd70" : "#dce9b8"}
    stroke={pickled ? "#627d42" : "#a6bf88"}
    stroke-width={pickled ? 2.5 : 1.6}
  />
  <g fill={pickled ? "#d1ce85" : "#bdcf9a"} stroke="none"
    ><ellipse cx="-2" cy="-4" rx="1.5" ry="3" transform="rotate(12)" /><ellipse
      cx="3.5"
      cy="1"
      rx="1.4"
      ry="3"
      transform="rotate(66)"
    /><ellipse cx="-4" cy="2" rx="1.4" ry="2.6" transform="rotate(42)" /></g
  >
{/snippet}
{#snippet onionQuarter()}
  <path
    d="M-39 11 Q-35 -13 -14 -24 Q8 -25 39 -5 L32 14 Q1 21 -39 11Z"
    fill="#e9cad7"
    stroke="#93516e"
  />
  <path
    d="M-34 11 Q-29 -12 -13 -20 Q6 -22 34 -4 M-25 12 Q-24 -6 -12 -16 Q2 -18 25 -3 M-15 13 Q-15 0 -9 -12 Q-2 -15 16 -1"
    stroke="#b3718b"
    fill="none"
    stroke-width="2"
  />
{/snippet}
{#snippet onionArc()}<path
    d="M-12 8 Q-9 -13 4 -14 Q11 -14 14 -11 Q-4 -10 -8 9Z"
    fill="#d699b2"
    stroke="#935776"
    stroke-width="1.2"
  />{/snippet}
{#snippet lettuce()}
  <path
    d="M-38 10 Q-46 -2 -37 -14 Q-39 -25 -29 -28 Q-22 -35 -16 -29 Q-6 -42 4 -33 Q15 -38 21 -27 Q32 -30 37 -18 Q46 -12 39 1 Q42 13 29 18 Q14 26 -2 23 Q-21 25 -38 10Z"
    fill="#9abd66"
    stroke="#628447"
  />
  <path
    d="M-30 -14 q9 -9 14 -2 q7 -11 15 -2 q6 -10 13 -10 M-37 2 q13 -7 17 2 q4 -12 15 -13 q13 -9 19 -1 q13 -11 20 -4 M-29 10 q20 10 34 -10 q4 10 13 -4 q8 6 14 2"
    fill="none"
    stroke="#c6d995"
    stroke-width="3"
  />
{/snippet}
{#snippet ribbon(n: number)}
  <path
    d="M-18 7 q8 1 11 -7 q2 -5 5 -2 q3 3 8 -6 q3 2 7 -4 l2 4 q-4 7 -8 5 q-5 10 -8 6 q-4 -1 -6 4 q-6 8 -12 4Z"
    fill={n % 2 ? "#a6c578" : "#bcd88a"}
    stroke="#779953"
    stroke-width="1.2"
  />
{/snippet}
{#snippet garlic()}
  <path
    d="M-14 3 Q-17 -5 -7 -12 Q2 -15 9 -25 Q17 -13 12 -2 Q7 9 -6 9 Q-11 9 -14 3Z"
    fill="#f1e4be"
    stroke="#a88b63"
    stroke-width="1.6"
  /><path d="M-8 3 Q3 -3 9 -16" fill="none" stroke="#c7af86" />
{/snippet}
{#snippet tomato()}
  <path
    d="M-40 1 C-43 -22 -23 -40 -3 -38 C6 -43 34 -33 39 -12 C49 10 34 31 16 38 Q-8 49 -29 30 Q-45 18 -40 1Z"
    fill="#db6348"
    stroke="#a34432"
  />
  <path
    d="M-29 -13 Q-24 -24 -11 -28"
    fill="none"
    stroke="#f59b72"
    stroke-width="4"
  /><path
    d="M-8 -8 l6 2 l6 -6 l-1 7 l7 1 l-8 3 l-5 -2Z"
    fill="#7c8c4c"
    stroke="none"
  />
{/snippet}
{#snippet wedgelip()}
  <path
    d="M-17 1 Q-9 10 11 8 L18 -12 Q2 -1 -17 1Z"
    fill="#ec8961"
    stroke="#a95036"
    stroke-width="1.4"
  /><path
    d="M-11 3 Q2 9 11 5"
    fill="none"
    stroke="#e25a43"
    stroke-width="3"
  /><path d="M0 3 l2 -.4 m3 -1 l2 -1" stroke="#f4c37e" stroke-width="1.7" />
{/snippet}
{#snippet pitaCap()}
  <path
    d="M-56 -38 Q-38 -63 -10 -66 Q20 -71 41 -56 Q51 -49 56 -38Z"
    fill="#cd9a65"
    stroke="#8f633f"
  />
  <path
    d="M-42 -45 q11 -12 20 -13 m35 1 l5 2"
    fill="none"
    stroke="#e5bd85"
    stroke-width="3"
  />
{/snippet}
{#snippet pitaBack(open: number)}
  <path
    d="M-56 -38 Q0 {-38 -
      40 * open} 56 -38 Q76 -4 56 33 Q37 65 4 65 Q-33 68 -54 39 Q-76 9 -56 -38Z"
    fill="#cda26a"
    stroke="#8d643e"
    stroke-width="2.2"
  />
  {#if open > 0}<path
      d="M-55 -38 Q-2 {-38 - 37 * open} 55 -38 Q0 {-38 + 43 * open} -55 -38Z"
      fill="#8d6743"
      stroke="#dda96c"
      stroke-width="3"
    />{/if}
{/snippet}
{#snippet pitaFront(open: number)}
  <path
    d="M-56 -38 Q0 {-38 +
      41 * open} 56 -38 Q73 -5 57 29 Q36 65 4 65 Q-33 68 -54 39 Q-73 7 -56 -38Z"
    fill="#d9ad77"
    stroke="#976c45"
    stroke-width="2"
  />
  <path
    d="M-54 -37 Q0 {-37 + 40 * open} 54 -37"
    fill="none"
    stroke="#efd0a0"
    stroke-width="3.2"
  />
  <path
    d="M-54 -7 Q-58 20 -38 39 M16 55 q18 -4 30 -19"
    fill="none"
    stroke="#eac493"
    stroke-width="3"
  />
  {#each freckles as f, i (f)}<ellipse
      cx={f.x}
      cy={f.y}
      rx={i % 4 === 0 ? 2.6 : 1.15}
      ry={i % 4 === 0 ? 1.5 : 0.85}
      fill={i % 3 === 0 ? "#b57e4c" : "#c89460"}
      stroke="none"
    />{/each}
{/snippet}
