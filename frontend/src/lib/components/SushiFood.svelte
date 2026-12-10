<svelte:options namespace="svg" />

<script module lang="ts">
  import { bowl } from "./ZucchiniKitchen.svelte";
  import { plate } from "./PierogiFood.svelte";
  export {
    defs,
    grain,
    mound,
    paddle,
    mat,
    nori,
    riceSheet,
    stripe,
    stick,
    tuna,
    face,
    roll,
    smoked,
    coin,
    tin,
    block,
    soyDish,
    platter,
    waterBowl,
  };
  const grainSpots = Array.from({ length: 34 }, (_, i) => {
    const a = i * 2.39996,
      r = Math.sqrt((i + 0.4) / 34);
    return [r * Math.cos(a), r * Math.sin(a), ((i * 41) % 138) - 69];
  });
  const bamboo = Array.from({ length: 19 }, (_, i) => i);
</script>

{#snippet grain()}
  <path
    d="M-2.8 .2 C-3 -1.6 -.8 -2.2 1.4 -1.6 C3.8 -.8 3.2 1.4 1 1.7 Q-1.6 2.2 -2.8 .2Z"
    fill="#fffae5"
    stroke="#c6bfa6"
    stroke-width=".65"
  />
{/snippet}
{#snippet defs(id: string)}
  <defs>
    <pattern id="{id}-rice" width="19" height="12" patternUnits="userSpaceOnUse"
      ><rect width="19" height="12" fill="#f2ead3" stroke="none" /><g
        transform="translate(4 4) rotate(-23)">{@render grain()}</g
      ><g transform="translate(14 8) rotate(34)">{@render grain()}</g><path
        d="M1 10 l3 -.4 M11 2 l2 1"
        stroke="#d7cdb5"
        stroke-width="1"
      /></pattern
    >
    <pattern
      id="{id}-seaweed"
      width="31"
      height="17"
      patternUnits="userSpaceOnUse"
      ><rect width="31" height="17" fill="#2c413a" stroke="none" /><path
        d="m1 4 6 -1 4 1 m5 7 9 -3 m-23 6 4 -1 m13 -11 4 1"
        fill="none"
        stroke="#496054"
        stroke-width="1.3"
      /><path
        d="m8 8 7 -2 m7 9 5 -1"
        stroke="#1c3431"
        stroke-width="1.2"
      /></pattern
    >
    <linearGradient
      id="{id}-shine"
      x2="1"
      y2=".7"
      gradientUnits="objectBoundingBox"
      ><stop stop-color="#29443d" /><stop
        offset=".48"
        stop-color="#80968a"
      /><stop offset=".62" stop-color="#455f53" /><stop
        offset="1"
        stop-color="#213d33"
      /></linearGradient
    >
  </defs>
{/snippet}
{#snippet mound(x: number, y: number, rx: number, ry: number)}
  <g transform="translate({x} {y})"
    ><ellipse {rx} {ry} fill="#eee5ca" stroke="#b6ab8f" stroke-width="1.2" />
    {#each grainSpots as s (s)}<g
        transform="translate({s[0] * rx * 0.92} {s[1] *
          ry *
          0.86}) rotate({s[2]})">{@render grain()}</g
      >{/each}
  </g>
{/snippet}
{#snippet paddle()}
  <path
    d="M-4 -14 L-3 -54 Q0 -60 4 -54 L4 -14 Q14 -10 14 2 Q14 13 1 14 Q-15 14 -14 2 Q-15 -9 -4 -14Z"
    fill="#d5b080"
    stroke="#805e43"
    stroke-width="1.8"
  />
  <path
    d="M-9 5 Q-11 -3 -5 -8 M-4 9 Q-7 0 -2 -5 M4 8 Q7 4 7 0"
    fill="none"
    stroke="#ad855d"
    stroke-width="1.4"
  />
{/snippet}
{#snippet mat()}
  <g stroke-width="1.1"
    ><rect
      x="55"
      y="55"
      width="210"
      height="111"
      rx="4"
      fill="#a27e4b"
      stroke="#806742"
    />
    {#each bamboo as i (i)}<rect
        x={54 + (i % 3) * 0.65}
        y={55 + i * 5.9}
        width={211 - (i % 4) * 0.6}
        height="5.1"
        rx="2.4"
        fill={i % 3 === 0 ? "#d8b576" : "#caa869"}
        stroke="#977849"
      /><path
        d="M{65 + ((i * 19) % 120)} {56 + i * 5.9} h{26 + (i % 6)}"
        stroke="#e9cb94"
      />{/each}
    {#each [68, 113, 207, 250] as x (x)}<path
        d="M{x} 54 v114"
        stroke="#756748"
        stroke-width="2.7"
      /><path
        d="M{x + 0.6} 54 v114"
        stroke="#f2e4c3"
        stroke-width="1.25"
        stroke-dasharray="3 2.9"
      />{/each}
  </g>
{/snippet}
{#snippet nori(id: string, shiny = false)}
  <path
    d="M78 70 L111 71 L145 70 L180 71 L211 70 L242 71 L241 95 L243 121 L242 149 L208 148 L171 149 L137 148 L103 150 L78 149 L79 123 L77 96Z"
    fill="url(#{id}-{shiny ? 'shine' : 'seaweed'})"
    stroke="#192e29"
    stroke-width="1.7"
  />
{/snippet}
{#snippet riceSheet(id: string)}
  <path
    d="M82 86 Q88 82 96 85 Q109 82 117 84 Q129 82 137 84 Q146 82 158 85 Q170 82 181 84 Q193 82 203 85 Q215 83 227 85 Q238 82 238 88 L238 143 Q231 148 221 145 Q202 148 191 146 Q177 149 161 146 Q144 148 133 146 Q121 149 108 146 Q95 148 82 145Z"
    fill="url(#{id}-rice)"
    stroke="#d9cfb4"
    stroke-width="1.4"
  />
{/snippet}
{#snippet stripe()}
  <path
    d="M88 116 Q104 113 122 115 T158 114 Q171 112 192 115 T232 114"
    stroke="#be9e72"
    stroke-width="7.8"
    fill="none"
  /><path
    d="M88 115 Q104 112 122 114 T158 113 Q171 111 192 114 T232 113"
    stroke="#f5dfb2"
    stroke-width="5.9"
    fill="none"
  />
{/snippet}
{#snippet stick(w: number)}
  <path
    d="M0 -3 L{w - 3} -3 L{w} -1 L{w - 1} 3 L1 3Z"
    fill="#bcd98e"
    stroke="#5d884e"
    stroke-width="1.15"
  /><path d="M1 2 L{w - 1} 2" stroke="#44784a" stroke-width="1.9" /><path
    d="M4 -1 L{w - 6} -1.4"
    stroke="#e3ecc0"
    stroke-width="1.25"
  />
{/snippet}
{#snippet tuna(i: number)}
  <path
    d="M-6 1 l2 -4 5 -.8 5 2 1.5 3 -5 1.9 -6 -.4Z"
    fill={i % 2 ? "#cfaba0" : "#d9b6a6"}
    stroke="#966e64"
    stroke-width="1"
  /><path d="m-3 -.5 4 -1 m-1 2 3 -.6" stroke="#efcfc0" stroke-width=".9" />
{/snippet}
{#snippet face(id: string)}
  <ellipse
    rx="18"
    ry="18.7"
    fill="url(#{id}-seaweed)"
    stroke="#24382e"
    stroke-width="1.7"
  /><ellipse
    rx="15.4"
    ry="15.8"
    fill="url(#{id}-rice)"
    stroke="#aaa486"
    stroke-width=".8"
  /><path
    d="M-8 -3 L1 -7 L6 -2 L-2 2Z"
    fill="#abcc78"
    stroke="#49774b"
    stroke-width="1.4"
  /><path
    d="M-5 2 L2 -2 L8 2 L1 7 L-5 5Z"
    fill="#d9b5a2"
    stroke="#a07a65"
    stroke-width="1"
  />
{/snippet}
{#snippet roll(id: string)}
  <path
    d="M-72 -18 Q-84 -18 -84 0 Q-84 18 -72 18 H73 V-18Z"
    fill="url(#{id}-seaweed)"
    stroke="#1d332a"
    stroke-width="2"
  /><path
    d="M-73 -14 Q-29 -17 22 -14 m17 0 25 -.5"
    stroke="#76897b"
    stroke-width="2"
    fill="none"
  /><path d="M-75 11 Q-6 14 62 12" stroke="#1e332b" fill="none" />
  <g transform="translate(73 0) scale(.42 1)">{@render face(id)}</g>
{/snippet}
{#snippet smoked(w: number, h: number, i = 0)}
  <g transform="scale({w / 48} {h / 25})"
    ><path
      d="M-24 -6 Q-21 -12 -13 -10 Q-3 -15 5 -10 Q14 -11 23 -6 Q24 0 20 9 Q14 13 5 10 Q-4 15 -13 9 Q-20 11 -24 6Z"
      fill={i % 2 ? "#ed9377" : "#f3a286"}
      stroke="#ba7059"
      stroke-width="1.35"
    />
    <path
      d="M-16 -9 Q-19 -3 -10 3 L-7 10 M-5 -10 Q-8 -2 0 2 L4 10 M7 -8 Q4 -3 13 2 L17 8"
      stroke="#ffe0bd"
      fill="none"
      stroke-width="2.2"
    /></g
  >
{/snippet}
{#snippet coin()}
  <ellipse
    rx="18"
    ry="13"
    fill="#8eb16c"
    stroke="#50744a"
    stroke-width="1.7"
  /><ellipse
    cy="-1.6"
    rx="17.6"
    ry="12.1"
    fill="#cfe2a4"
    stroke="#5e884f"
    stroke-width="1.3"
  />
  {#each [0, 118, 237] as a (a)}<g
      transform="translate(0 -1) scale(1 .72) rotate({a})"
      ><path
        d="M-2 -2 Q-8 -8 -4 -9 Q0 -9 0 -3 M1 -2 Q0 -9 4 -9 Q7 -7 2 -2"
        fill="#faf2be"
        stroke="#b0c486"
        stroke-width=".75"
      /></g
    >{/each}
{/snippet}
{#snippet tin()}
  <path
    d="M-88 -23 L74 -23 L89 21 L80 48 L-73 48 L-89 21Z"
    fill="#849da1"
    stroke="#455758"
  />
  <path
    d="M-87 -22 L74 -22 L88 21 L-88 21Z"
    fill="#dce6e0"
    stroke="#55686c"
  /><path
    d="M-81 -17 L70 -17 L81 15 L-80 15Z"
    fill="#94a9a9"
    stroke="#748b8b"
    stroke-width="1.5"
  /><path
    d="M-81 -17 L-71 7 L65 7 L70 -17 M-71 7 l-9 8 M65 7 l16 8"
    fill="none"
    stroke="#c2d1ca"
    stroke-width="1.3"
  />
  <path d="M-80 25 l11 17 h131" fill="none" stroke="#b9cbca" stroke-width="2" />
{/snippet}
{#snippet block(id: string)}
  <path
    d="M-80 -9 L-68 -23 H76 L80 -8 V16 L-80 16Z"
    fill="url(#{id}-rice)"
    stroke="#a89f86"
    stroke-width="1.7"
  />
  <path
    d="M-80 -9 L-68 -23 H76 L80 -9 L77 -4 Q62 -3 47 -5 Q30 -1 14 -4 Q-5 -2 -22 -5 Q-40 -2 -58 -5 Q-72 -2 -80 -5Z"
    fill="#ed987d"
    stroke="#b57560"
    stroke-width="1.3"
  />
  <path
    d="M-59 -21 q-8 9 -1 14 M-38 -21 q-7 8 1 15 M-16 -21 q-6 7 2 14 M8 -21 q-5 7 3 14 M33 -21 q-4 8 5 14 M57 -21 q-4 7 5 14"
    stroke="#ffdab9"
    stroke-width="2.7"
    fill="none"
  />
{/snippet}
{#snippet soyDish(x: number, y: number, s: number)}
  <g transform="translate({x} {y}) scale({s})"
    ><path
      d="M-24 0 Q-21 17 0 17 Q22 17 24 0Z"
      fill="#9eaca5"
      stroke="#5e706d"
      stroke-width="1.6"
    /><ellipse
      rx="24"
      ry="10"
      fill="#edf0e3"
      stroke="#798e86"
      stroke-width="1.6"
    /><ellipse
      cy=".5"
      rx="19.6"
      ry="6.8"
      fill="#493026"
      stroke="#594031"
      stroke-width="1.1"
    /><path
      d="M-14 -.8 q5 -2.4 9 -2.4"
      stroke="#9b7557"
      stroke-width="1.3"
      fill="none"
    /></g
  >
{/snippet}
{#snippet platter()}
  <g transform="translate(153 127) scale(1.81 1.97)">{@render plate()}</g>
{/snippet}
{#snippet waterBowl(x: number, y: number, s: number)}
  <g transform="translate({x} {y}) scale({s})"
    >{@render bowl()}<ellipse
      rx="61"
      ry="12"
      fill="#b8d5ca"
      stroke="#9fbeb7"
      stroke-width="1.1"
    /><path
      d="M-50 0 Q-34 -8 -13 -7 m43 10 14 -3"
      fill="none"
      stroke="#eef8e8"
      stroke-width="2"
    /></g
  >
{/snippet}
