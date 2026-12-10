<svelte:options namespace="svg" />

<script module lang="ts">
  // The valve and float sit on the back of the lid. Also used for the close-up.
  export { fittings };
</script>

<script lang="ts">
  import type { Snippet } from "svelte";
  import { ease, mix } from "./ZucchiniKitchen.svelte";

  let {
    children,
    lid = 0,
    lock = 0,
    valve = 0,
    pin = 0,
    display = "",
  }: {
    children?: Snippet;
    lid?: number;
    lock?: number;
    valve?: number;
    pin?: number;
    display?: string;
  } = $props();
  const id = $props.id();
  const lift = $derived(1 - lid);
  const angle = $derived((lock - 1) * 0.32);
  const carry = $derived(ease(lift, 0.19, 1));
  const tilt = $derived(ease(lift, 0, 0.39) * (1 - carry));
</script>

{#snippet fittings(valve: number, pin: number)}
  <ellipse
    cx="-17"
    cy="2"
    rx="4.8"
    ry="2.4"
    fill="#253339"
    stroke="#aab7b3"
    stroke-width="1"
  />
  <path
    d="M-20 1 v{-7.4 * pin} q2.9 -2.7 5.8 0 v{7.4 * pin} q-2.9 2.1 -5.8 0Z"
    fill="#c6654d"
    stroke="#512f30"
    stroke-width="1"
  />
  <ellipse
    cx="-17.1"
    cy={1 - 7.4 * pin}
    rx="2.9"
    ry="1.25"
    fill="#f2a582"
    stroke="none"
  />
  <ellipse
    cy="1"
    rx="10"
    ry="4.6"
    fill="#273237"
    stroke="#a6b0a7"
    stroke-width="1.1"
  />
  <g transform="rotate({-51 * valve})">
    <path
      d="M-5 0 v-4 q5 -6 10 -1 l9 2 q3 1 1 4 l-9 -.5 q-5 3 -11 -.5Z"
      fill="#465153"
      stroke="#182327"
      stroke-width="1.25"
    />
    <ellipse
      cy="-4.1"
      rx="4.4"
      ry="2.3"
      fill="#627170"
      stroke="#293539"
      stroke-width="1"
    />
    <ellipse cy="-4.2" rx="2" ry=".85" fill="#202b2e" stroke="none" />
    <path d="M7 -2 l4 .9" fill="none" stroke="#e9d8a4" stroke-width="1.5" />
  </g>
{/snippet}

<defs>
  <linearGradient id="{id}-steel"
    ><stop stop-color="#809492" /><stop
      offset=".13"
      stop-color="#dbe4db"
    /><stop offset=".36" stop-color="#afbeb9" /><stop
      offset=".69"
      stop-color="#edf0e3"
    /><stop offset="1" stop-color="#849695" /></linearGradient
  >
  <clipPath id="{id}-inside"
    ><ellipse cx="160" cy="96" rx="73" ry="17" /></clipPath
  >
</defs>
<g
  stroke="#35454a"
  stroke-width="2"
  stroke-linejoin="round"
  stroke-linecap="round"
>
  <path
    d="M241 165 q22 -1 23 9 t22 5"
    fill="none"
    stroke="#566261"
    stroke-width="3.4"
  />
  <path
    d="M96 170 l.5 9 q0 4 14 4 l3 -7 M207 175 l3 8 q14 0 14 -4 l1 -9"
    fill="#384246"
  />
  <path
    d="M76 96 L80 152 Q80 178 122 179 Q163 186 205 178 Q238 173 240 154 L244 96Z"
    fill="url(#{id}-steel)"
  />
  <path
    d="M81 153 Q86 167 119 171 Q176 180 216 168 Q232 164 239 154 L237 165 Q231 182 173 183 Q99 185 85 169Z"
    fill="#3b484c"
  />
  <path
    d="M80 98 H64 q-7 0 -7 5 t8 8 h15 M240 98 h16 q7 0 7 5 t-8 8 h-15"
    fill="#414e51"
  />
  <path
    d="M73 94 Q75 78 151 75 Q231 74 246 90 Q254 106 209 115 Q139 126 86 110 Q71 105 73 94Z"
    fill="#506061"
  />
  <ellipse cx="160" cy="95" rx="80" ry="20" fill="url(#{id}-steel)" />
  <ellipse cx="160" cy="96" rx="73" ry="17" fill="#576967" stroke="#718782" />
  <path
    d="M96 97 q28 -17 104 -12"
    fill="none"
    stroke="#8e9c90"
    stroke-width="2"
  />
  <g clip-path="url(#{id}-inside)">{@render children?.()}</g>
  <path
    d="M82 100 Q112 119 175 114 Q222 112 239 101"
    fill="none"
    stroke="#dee6d9"
    stroke-width="1.5"
  />
  <path
    d="M124 124 Q160 119 196 124 L193 157 Q162 166 127 158Z"
    fill="#48585b"
    stroke="#354346"
  />
  <rect
    x="133"
    y="126"
    width="54"
    height="16"
    rx="3"
    fill="#283936"
    stroke="#899a8c"
    stroke-width="1.1"
  />
  <text
    x="160"
    y="137.5"
    fill="#d3eebb"
    font-size={display.length > 8 ? 8.5 : 10.1}
    text-anchor="middle"
    stroke="none"
    font-weight="bold"
    font-family="ui-monospace,monospace">{display}</text
  >
  {#each [140, 160, 180] as x (x)}<rect
      x={x - 5.5}
      y="147"
      width="11"
      height="5"
      rx="2.5"
      fill={x === 160 ? "#c2af85" : "#acbab4"}
      stroke="#344548"
      stroke-width="1"
    />{/each}
  <path
    d="M94 118 q0 17 2 28 M226 114 q0 15 -2 31"
    fill="none"
    stroke="#edf2e8"
    stroke-width="2"
  />
  {#if lid > 0}
    <!-- The far edge rises first, with the near lip shielding the cook. -->
    <g
      transform="translate({46 * carry} {-44 *
        carry}) translate(160 110) scale({mix(1, 0.79, carry)} {1 +
        0.55 * tilt -
        0.18 * carry}) translate(-160 -110)"
      opacity={1 - ease(lift, 0.75, 1)}
    >
      <path
        d="M75 90 Q75 68 159 66 Q234 65 245 86 L246 96 Q239 111 164 113 Q87 112 74 98Z"
        fill="#364447"
      />
      <ellipse cx="160" cy="87" rx="84" ry="19" fill="#879794" />
      <ellipse
        cx="160"
        cy="86"
        rx="73"
        ry="15.5"
        fill="url(#{id}-steel)"
        stroke="#7c8e8b"
        stroke-width="1.45"
      />
      <g
        transform="translate(160 86) matrix({Math.cos(angle)} {0.3 *
          Math.sin(angle)} {-Math.sin(angle) / 0.8} {Math.cos(
          angle,
        )} 0 0) translate(-160 -86)"
      >
        <path
          d="M114 85 Q116 63 137 60 L161 58 Q169 58 171 64 L172 72 L160 73 L158 67 L137 69 Q128 70 127 85Z"
          fill="#394648"
          stroke="#27363a"
        />
        <path
          d="M117 78 q5 -15 20 -15 l24 -2"
          fill="none"
          stroke="#6e7c7b"
          stroke-width="2.2"
        />
        <g transform="translate(199 73)">{@render fittings(valve, pin)}</g>
      </g>
      <path
        d="M{132 + 28 * lock} 105 l4 -4 4 4Z"
        fill="#f2c578"
        stroke="none"
      />
    </g>
  {/if}
  <path
    d="M160 116 l4 -4 4 4"
    fill="none"
    stroke="#d7b77d"
    stroke-width="1.8"
  />
</g>
