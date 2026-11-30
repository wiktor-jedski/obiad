<svelte:options namespace="svg" />

<script module lang="ts">
  import { mix } from "./ZucchiniKitchen.svelte";

  const face =
    "M-28 10 L-30 -4 Q-36 -6 -32 -11 Q-28 -17 -16 -16 Q-9 -18 -1 -16 Q8 -18 17 -16 Q28 -17 32 -12 Q35 -7 29 -5 L32 9 Q32 12 27 13 L-23 14 Q-27 14 -28 10Z";
  const crumb =
    "M-25 9 L-27 -6 Q-33 -8 -28 -11 Q-24 -14 -15 -13 Q-8 -15 0 -13 Q8 -15 16 -13 Q23 -14 28 -11 Q32 -8 26 -6 L28 8 Q29 10 24 10 L-21 11 Q-25 12 -25 9Z";
  const sliceX = [-37, 37];
  const pores = [
    [-18, -6],
    [-8, 4],
    [4, -8],
    [11, 6],
    [20, -3],
    [-21, 5],
    [0, 0],
  ];

  export { bread, plate, probe, steam };
</script>

<script lang="ts">
  let {
    wet = 1,
    sweep = 1,
    set = 1,
    portion = false,
  }: {
    wet?: number;
    sweep?: number;
    set?: number;
    portion?: boolean;
  } = $props();
  const id = $props.id();
  let r = $derived(49 * wet);
  let h = $derived(24 * wet);
  let front = $derived(mix(-37, 37, sweep));
</script>

{#snippet bread()}
  <path
    d={face}
    transform="translate(0 3)"
    fill="#b47943"
    stroke="#67462f"
    stroke-width="1.6"
  />
  <path d={face} fill="#deb070" stroke="#95643d" stroke-width="1.5" />
  <path d={crumb} fill="#faecd0" stroke="none" />
  <g fill="#d3b288" stroke="none">
    {#each pores as p (p)}<ellipse
        cx={p[0]}
        cy={p[1]}
        rx="1.8"
        ry=".95"
      />{/each}
  </g>
{/snippet}

{#snippet plate()}
  <ellipse cy="4" rx="85" ry="23" fill="#92a9ac" />
  <ellipse rx="86" ry="23" fill="#e2e8de" />
  <ellipse
    rx="68"
    ry="15.5"
    fill="#c7d7cc"
    stroke="#a4b9b0"
    stroke-width="1.4"
  />
  <path
    d="M-74 5 Q-55 18 -25 18"
    fill="none"
    stroke="#f9f8e9"
    stroke-width="2.7"
  />
{/snippet}

{#snippet probe(value: number, measured: boolean)}
  <!-- The pointed end is the sampling tip, not the end of the handle. -->
  <path
    d="M0 0 L3 -6 L33 -42 L36 -39 L5 -3Z"
    fill="#dce4df"
    stroke="#677b7c"
    stroke-width="1.3"
  />
  <path d="M29 -43 L35 -50 L45 -43 L38 -35Z" fill="#adb9b4" />
  <rect x="28" y="-72" width="56" height="30" rx="7" fill="#558382" />
  <rect
    x="33"
    y="-67"
    width="46"
    height="19"
    rx="3"
    fill="#e5edcd"
    stroke-width="1.3"
  />
  <text
    x="56"
    y="-53"
    text-anchor="middle"
    font-family="system-ui,sans-serif"
    font-size="13"
    font-weight="700"
    fill="#294139"
    stroke="none">{measured ? `${value}°C` : "—"}</text
  >
{/snippet}

{#snippet steam(t: number)}
  <g fill="none" stroke="#eee7ce" stroke-width="2" opacity=".8">
    {#each [-18, 3, 22] as dx, i (dx)}
      {@const wave = Math.sin(t * Math.PI * 4 + i) * 2.4}
      <path d="M{dx} -4 q{-5 + wave} -5 0 -10 t{wave + 1} -12" />
    {/each}
  </g>
{/snippet}

<defs>
  <clipPath id="{id}-pool"
    ><path
      d="M-37 {-h} H{front} A{r} {h} 0 0 1 {front} {h} H-37 A{r} {h} 0 0 1 -37 {-h}Z"
    /></clipPath
  >
  {#if portion}<clipPath id="{id}-portion"
      ><path
        d="M-90 -28 H-3 L1 -16 L-2 -8 L1 0 L-2 8 L1 17 L-2 25 H-90Z"
      /></clipPath
    >{/if}
</defs>

<g transform="translate({portion ? 39 : 0} 0)">
  <g clip-path={portion ? `url(#${id}-portion)` : undefined}>
    {#if wet > 0}
      <g clip-path="url(#{id}-pool)">
        <path
          d="M-83 -1 Q-78 -17 -52 -20 Q-35 -22 -21 -19 Q-4 -24 13 -21 Q41 -24 63 -18 Q86 -13 84 1 Q83 14 67 18 Q43 24 20 21 Q1 24 -19 20 Q-37 24 -56 19 Q-80 17 -83 5Z"
          fill="#f2bd43"
          stroke="#c59036"
          stroke-width="1.4"
        />
        <path
          d="M-82 5 Q-80 17 -55 20 Q-37 24 -18 20 Q3 24 21 21 Q45 24 67 18 Q81 14 84 4"
          fill="none"
          stroke="#e2953d"
          stroke-width={1 + set * 3}
        />
      </g>
    {/if}
    {#each sliceX as x (x)}<g transform="translate({x} 0)">{@render bread()}</g
      >{/each}
    {#if wet > 0}
      <g clip-path="url(#{id}-pool)">
        {#each sliceX as x (x)}
          <g transform="translate({x} 0)" stroke="none">
            <path d={crumb} fill="#f0b834" opacity=".79" />
            <path d={crumb} fill="#f6ca63" opacity={set} />
            <path
              d="M-24 -5 Q-17 -10 -10 -9 M-2 7 Q7 9 19 5"
              fill="none"
              stroke="#fff0ad"
              stroke-width="2.3"
              opacity={1 - set}
            />
            <g opacity={set}>
              <path
                d="M-22 -8 q7 -5 14 -1 m8 9 q9 -4 17 -1 m-38 7 q4 -2 9 -1"
                stroke="#d5a248"
                fill="none"
                stroke-width="1.8"
              />
              {#each pores as p (p)}<ellipse
                  cx={p[0] + 1}
                  cy={p[1]}
                  rx="1.55"
                  ry="1"
                  fill="#c7944c"
                />{/each}
            </g>
          </g>
        {/each}
        <path
          d="M-74 10 q7 5 18 5 M-12 -17 q7 -2 14 -1 M14 16 q12 3 21 1"
          fill="none"
          stroke="#fff0a5"
          stroke-width="2"
          opacity={1 - set}
        />
        <path
          d="M-73 12 q4 4 12 4 m45 -29 q6 -5 13 -2 m7 26 q7 3 14 1 m38 4 q6 0 12 -4"
          fill="none"
          stroke="#d6a049"
          stroke-width="1.8"
          opacity={set}
        />
      </g>
    {/if}
  </g>
</g>
