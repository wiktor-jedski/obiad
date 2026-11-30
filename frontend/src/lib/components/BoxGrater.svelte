<svelte:options namespace="svg" />

<script lang="ts"></script>

<g
  stroke="#37372d"
  stroke-width="2"
  stroke-linejoin="round"
  stroke-linecap="round"
>
  <path d="M153 43 L211 47 L226 140 L195 153 L125 143Z" fill="#708487" />
  <path d="M153 43 L211 47 L195 153 L125 143Z" fill="#bdcacc" />
  <path
    d="M165 44 L168 31 Q169 25 178 25 L189 26 Q198 26 197 34 L196 46"
    fill="none"
    stroke="#788d90"
    stroke-width="7"
  />
  {#each [0, 1, 2, 3, 4, 5] as row (row)}
    {#each [0, 1, 2, 3] as col (col)}
      <g
        transform="translate({157 - row * 3.7 + col * 13 + (row % 2) * 2} {57 +
          row * 14 +
          col * 0.8}) rotate(7)"
      >
        <path
          d="M-4 2 Q-3 -5 1 -5 Q6 -4 5 2Z"
          fill="#536268"
          stroke-width="1.2"
        />
        <path
          d="M-4 2 Q0 5 5 2"
          stroke="#f4f4e2"
          fill="none"
          stroke-width="2.3"
        />
      </g>
    {/each}
  {/each}
</g>
