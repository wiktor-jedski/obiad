<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVesselPrototype from "./SoupVesselPrototype.svelte";

  let { step, progress }: { step: number; progress: number } = $props();

  const ink = "#342d27";
  const cream = "#fff1d1";
  const porcelain = "#ecf0de";
  const soup = "#d7a669";
  const clamp = (n: number) => Math.max(0, Math.min(1, n));
  const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
  function phase(start: number, end: number) {
    const t = clamp((progress - start) / (end - start));
    return t * t * (3 - 2 * t);
  }

  // Start positions on the board and resting positions on the soup.
  const parsley = [
    { start: -16, x: 178, y: 116 },
    { start: -24, x: 143, y: 106 },
    { start: -30, x: 160, y: 118 },
    { start: -39, x: 199, y: 109 },
    { start: -45, x: 122, y: 113 },
    { start: -52, x: 169, y: 105 },
  ];
</script>

{#snippet mushroom(x: number, y: number, angle: number)}
  <g transform="translate({x} {y}) rotate({angle})" stroke-width="1.4">
    <path
      d="M-8 0 Q-7 -6 0 -6 Q7 -6 8 0 Q6 2 2 1 L3 5 Q0 7 -3 5 L-2 1 Q-6 2 -8 0Z"
      fill="#e8ca99"
    />
    <path d="M-6 0 Q-2 -2 4 0" fill="none" stroke="#9b714a" />
  </g>
{/snippet}

{#snippet morsels()}
  {@render mushroom(134, 113, -10)}
  {@render mushroom(193, 113, 13)}
  <path
    d="M148 106 l3 -1 1 2 -3 1z M156 116 l3 -2 2 2 -3 1z M113 111 l3 -2 1 2 -2 1z M173 111 l3 -1 1 2 -3 1z"
    fill="#865835"
    stroke-width="0.9"
  />
{/snippet}

{#snippet herb(x: number, y: number, angle: number)}
  <path
    transform="translate({x} {y}) rotate({angle})"
    d="M-4 1 l1 -4 3 2 3 -2 -1 4 -3 2z"
    fill="#648544"
    stroke-width="1.2"
  />
{/snippet}

{#snippet herbs()}
  {#each parsley as sprig (sprig.start)}
    {@render herb(sprig.x, sprig.y, sprig.start)}
  {/each}
{/snippet}

{#snippet bay(x: number, y: number, angle: number)}
  <g transform="translate({x} {y}) rotate({angle})" stroke-width="1.4">
    <path d="M-14 0 Q-4 -10 12 -1 Q5 8 -8 4Z" fill="#859458" />
    <path d="M-12 1 Q-2 1 15 -2 M-4 1 l3 -3 M3 0 l3 2" fill="none" />
  </g>
{/snippet}

{#snippet spoon(x: number, y: number, angle: number)}
  <g transform="translate({x} {y}) rotate({angle})" stroke-width="2.4">
    <path
      d="M-3 -10 L-3 -65 Q-3 -70 1 -70 Q5 -70 5 -65 L3 -10Z"
      fill="#b77c48"
    />
    <path
      d="M-3 -16 C-12 -16 -13 1 -7 4 Q0 8 7 3 C12 -3 9 -15 3 -17Z"
      fill="#c69359"
    />
    <path
      d="M-6 0 Q-8 -7 -3 -10"
      fill="none"
      stroke="#98603c"
      stroke-width="1.5"
    />
  </g>
{/snippet}

{#snippet stream(
  d: string,
  color: string,
  width: number,
  head: number,
  tail: number,
)}
  {#if head > tail}
    <g fill="none" stroke-linecap="butt">
      <path
        {d}
        pathLength="1"
        stroke={ink}
        stroke-width={width + 2}
        stroke-dasharray="{head - tail} 2"
        stroke-dashoffset={-tail}
      />
      <path
        {d}
        pathLength="1"
        stroke={color}
        stroke-width={width}
        stroke-dasharray="{head - tail} 2"
        stroke-dashoffset={-tail}
      />
    </g>
  {/if}
{/snippet}

{#snippet steam(x: number, y: number, intensity: number)}
  <g
    transform="translate({x} {y})"
    opacity={intensity}
    stroke="#a97b60"
    stroke-width="2.8"
    fill="none"
  >
    {#each [-20, 0, 20] as dx (dx)}
      {@const bend = Math.sin(progress * 6 + dx) * 3}
      <path
        transform="translate({dx} {Math.abs(dx) / 6})"
        d="M0 -3 C{8 + bend} -12 {-8 + bend} -15 {bend} -27"
      />
    {/each}
  </g>
{/snippet}

<g
  stroke={ink}
  stroke-width="2.6"
  stroke-linejoin="round"
  stroke-linecap="round"
>
  {#if step === 11}
    {@const mixing = phase(0.2, 0.84)}
    {@const sweep = Math.sin(mixing * Math.PI * 4)}
    {@const whiskY = 100 + 21 * phase(0, 0.2) - 15 * phase(0.85, 1)}
    <ellipse cx="157" cy="169" rx="57" ry="5" fill="#d8bf9f" stroke="none" />
    <path
      d="M84 118 C90 153 111 167 144 169 H168 C197 166 221 146 226 118Z"
      fill="#75a59d"
    />
    <path
      d="M97 133 Q113 151 133 154"
      stroke="#b5d1be"
      stroke-width="4"
      fill="none"
    />
    <ellipse cx="155" cy="118" rx="71" ry="17" fill="#d4d9bf" />
    <ellipse
      cx="155"
      cy="120"
      rx="63"
      ry="11.7"
      fill={cream}
      stroke="#997b55"
      stroke-width="1.5"
    />
    <g opacity={1 - mixing}>
      <path
        d="M99 119 Q99 110 108 110 Q114 101 126 104 Q137 99 143 111 Q152 112 150 119 Q127 129 99 119Z"
        fill="#fffae7"
        stroke="#ac9672"
        stroke-width="1.8"
      />
      <path
        d="M151 119 Q157 113 164 111 Q172 101 181 107 Q193 108 202 119 Q179 125 151 119Z"
        fill="#e5ca98"
        stroke="#ae895e"
        stroke-width="1.8"
      />
      <path
        d="M167 114 l2 -1 M181 111 l2 1 M189 117 h2"
        stroke="#ac8758"
        stroke-width="1.7"
      />
    </g>
    <g opacity={mixing} stroke="#cfae74" fill="none" stroke-width="2">
      <path
        d="M113 119 C121 125 174 128 187 119 C197 112 151 112 141 117 C133 121 161 123 170 119"
      />
    </g>
    <g
      transform="translate({155 + sweep * 26} {whiskY}) rotate({27 +
        13 * sweep})"
    >
      <path
        d="M-3 -29 C-23 -5 -12 1 0 2 C13 1 18 -8 3 -29Z"
        fill="none"
        stroke-width="2.8"
      />
      <path
        d="M-1 -29 Q-10 -5 -1 2 M1 -29 Q9 -8 1 2"
        fill="none"
        stroke-width="1.8"
      />
      <path d="M-4 -32 h8 v7 h-8z" fill="#95a9a5" />
      <rect x="-5" y="-76" width="10" height="45" rx="5" fill="#bb7849" />
      <path d="M-1 -68 v25" fill="none" stroke="#daa372" stroke-width="2" />
    </g>
  {:else if step === 12}
    {@const tip = phase(0, 0.17) - phase(0.54, 0.75)}
    {@const stir = phase(0.36, 0.94)}
    {@const turn = stir * Math.PI * 3}
    {@const mix = phase(0.47, 0.93)}
    <SoupVesselPrototype
      fill={`rgb(${lerp(169, 215, mix)},${lerp(112, 166, mix)},${lerp(65, 105, mix)})`}
    />
    {@render morsels()}
    {@render bay(184, 107, -12)}
    <g
      opacity={phase(0.28, 0.42) * (1 - mix)}
      fill={cream}
      stroke="#a3784d"
      stroke-width="1.5"
    >
      <path
        d="M122 111 Q124 104 143 105 C154 104 161 112 180 109 C173 117 159 113 149 117 Q127 121 122 111Z"
      />
    </g>
    {@render stream(
      "M114 74 Q131 75 135 111",
      cream,
      5.5,
      phase(0.17, 0.28),
      phase(0.53, 0.61),
    )}
    <g
      transform="translate({105 + tip * 9} {71 + tip * 3}) rotate({tip * 43})"
      stroke-width="2.3"
    >
      <path d="M-57 0 Q-52 25 -30 26 Q-6 26 0 0Z" fill="#75a59d" />
      <ellipse cx="-28.5" cy="0" rx="28.5" ry="7" fill="#d4d9bf" />
      <ellipse
        cx="-28"
        cy="0.6"
        rx={24 * (1 - phase(0.26, 0.54))}
        ry={4 * (1 - phase(0.26, 0.54))}
        fill={cream}
        stroke="none"
      />
    </g>
    {@render spoon(
      180 - 41 * Math.sin(turn),
      110 + 3.5 * Math.sin(turn * 2),
      27 - 12 * Math.sin(turn),
    )}
  {:else if step === 13}
    {@const tilt = -3 + 21 * (phase(0, 0.25) - phase(0.71, 0.94))}
    {@const stir = phase(0.55, 0.97)}
    {@const turn = stir * 2 * Math.PI}
    <SoupVesselPrototype fill={soup} />
    {@render morsels()}
    {@render bay(184, 107, -12)}
    <g transform="translate(132 76) rotate({tilt})" stroke-width="2.3">
      <path
        d="M-75 -8 Q-76 -11 -72 -12 L-57 -12 L-55 -16 H-4 Q-1 -16 0 -12 L3 -2 Q4 2 0 2 H-55 L-60 -2 H-73 Q-76 -2 -75 -8Z"
        fill="#cf9f63"
      />
      <path
        d="M-54 -2 L0 -2 M-60 -6 h-9"
        fill="none"
        stroke="#9e7247"
        stroke-width="1.4"
      />
    </g>
    {#each parsley as sprig, i (sprig.start)}
      {@const delay = i * 0.044}
      {@const slide = phase(0.12 + delay, 0.26 + delay)}
      {@const drop = phase(0.26 + delay, 0.44 + delay)}
      {@const spread = phase(0.55 + delay * 0.55, 0.95)}
      {#if slide < 1}
        <g transform="translate(132 76) rotate({tilt})">
          {@render herb(
            sprig.start * (1 - slide),
            (-6 - (i % 2) * 4) * (1 - slide),
            i * 32,
          )}
        </g>
      {:else}
        {@render herb(
          132 + (13 + i * 1.4) * drop + (sprig.x - 145 - i * 1.4) * spread,
          76 + 35 * drop * drop + (sprig.y - 111) * spread,
          i * 32 * (1 - spread) + sprig.start * spread,
        )}
      {/if}
    {/each}
    {@render spoon(
      179 - 36 * Math.sin(turn),
      110 + 4 * Math.sin(turn * 2),
      26 - 10 * Math.sin(turn),
    )}
  {:else if step === 14}
    {@const tip = phase(0, 0.31) - phase(0.6, 0.87)}
    {@const dip = phase(0.6, 0.77)}
    {@const lift = phase(0.78, 1)}
    <SoupVesselPrototype fill={soup} />
    {@render morsels()}
    {@render herbs()}
    {@render bay(184, 107, -12)}
    <g
      transform="translate({108 + 28 * tip} {58 + 9 * tip}) rotate({-54 +
        74 * tip})"
      stroke-width="2.2"
    >
      <path
        d="M0 -4 H-17 Q-23 -4 -26 -13 Q-27 -16 -33 -16 H-68 Q-73 -16 -73 -11 V11 Q-73 16 -68 16 H-33 Q-27 16 -26 13 Q-23 4 -17 4 H0Z"
        fill="#dce7cb"
      />
      <path
        d="M-70 -7 Q-55 -3 -31 -9 L-29 -4 Q-25 1 -20 2 Q-26 3 -28 10 Q-29 13 -35 13 H-67 Q-70 13 -70 9Z"
        fill="#dec269"
        stroke="none"
      />
      <rect x="-6" y="-6" width="7" height="12" rx="1.5" fill="#9ab6a0" />
      <g transform="translate(-49 0) rotate(72)">
        <rect
          x="-10"
          y="-14"
          width="20"
          height="28"
          rx="4"
          fill="#fff1d1"
          stroke-width="1.4"
        />
        <path d="M0 -4 q-1 -5 5 -5 q0 4 -5 5" fill="#73945c" stroke-width="1" />
        <path
          d="M-5 -1 a3 3 0 1 0 6 0 a3 3 0 1 0 -6 0 M0 -1 a3 3 0 1 0 6 0 a3 3 0 1 0 -6 0 M-2 4 a3 3 0 1 0 6 0 a3 3 0 1 0 -6 0"
          fill="#ad9d50"
          stroke-width="1.1"
        />
      </g>
    </g>
    {#each [0.31, 0.44] as start (start)}
      {@const fall = phase(start, start + 0.14)}
      {@const ripple = phase(start + 0.14, start + 0.24)}
      {#if fall > 0 && fall < 1}
        <path
          transform="translate({137 + 3 * fall} {68 + 43 * fall * fall})"
          d="M0 -4 Q6 1 3 4 Q0 7 -3 4 Q-5 1 0 -4Z"
          fill="#e6cd75"
          stroke-width="1.4"
        />
      {/if}
      {#if ripple > 0 && ripple < 1}
        <ellipse
          cx="140"
          cy="112"
          rx={3 + 9 * ripple}
          ry={1 + 2.5 * ripple}
          opacity={1 - ripple}
          fill="none"
          stroke="#906338"
          stroke-width="1.5"
        />
      {/if}
    {/each}
    <g
      transform="translate({201 - 8 * dip + 17 * lift} {81 +
        31 * dip -
        37 * lift}) rotate({-23 - 9 * dip + 13 * lift})"
      stroke-width="2"
    >
      <path d="M7 -2 L59 -5 Q64 -4 61 0 L8 2Z" fill="#b8c9c0" />
      <ellipse cx="0" cy="0" rx="13" ry="6.2" fill="#dbe4d7" />
      <ellipse
        cx="-1"
        cy="1"
        rx="9"
        ry="3.3"
        fill={soup}
        stroke="none"
        opacity={phase(0.75, 0.79)}
      />
    </g>
  {:else if step === 15}
    {@const warm = phase(0.05, 0.72)}
    <rect x="102" y="173" width="116" height="6" rx="3" fill="#6e6960" />
    <g fill="#e9a356" stroke-width="1.5" opacity={phase(0, 0.18)}>
      {#each [125, 143, 161, 179, 197] as x (x)}
        <path
          d="M{x - 4} 173 Q{x - 5} 169 {x} {166 - warm * 3} Q{x + 5} 169 {x +
            4} 173Z"
        />
      {/each}
    </g>
    <SoupVesselPrototype fill={soup} />
    {@render morsels()}
    {@render herbs()}
    {@render bay(184, 107, -12)}
    <g fill="#eac58c" stroke="#926c46" stroke-width="1.5" opacity={warm}>
      <path
        d="M111 112 Q114 {111 - 7 * warm} 117 112Z M200 111 Q203 {110 -
          6 * warm} 206 111Z"
      />
    </g>
    {@render steam(158, 99, warm)}
  {:else if step === 16}
    {@const catchLeaf = phase(0.1, 0.3)}
    {@const raise = phase(0.31, 0.5)}
    {@const carry = phase(0.5, 0.7)}
    {@const lower = phase(0.69, 0.86)}
    {@const release = phase(0.86, 0.99)}
    {@const leafX = 184 + 8 * raise + 72 * carry}
    {@const leafY = 107 - 35 * raise + 66 * lower}
    {@const angle = -12 + 25 * raise - 31 * lower}
    {@const jaw = (1 - catchLeaf + release) * 6}
    <SoupVesselPrototype fill={soup} />
    {@render morsels()}
    {@render herbs()}
    <ellipse cx="264" cy="142" rx="27" ry="8" fill="#adc2b0" />
    <ellipse cx="264" cy="139" rx="27" ry="8" fill={porcelain} />
    <ellipse
      cx="264"
      cy="139"
      rx="20"
      ry="4.8"
      fill="#d5dcc7"
      stroke-width="1.2"
    />
    {@render bay(leafX, leafY, angle)}
    <g
      transform="translate({leafX + 10} {leafY -
        1 -
        25 * (1 - catchLeaf) -
        24 * release})"
      stroke-width="2.1"
    >
      <path
        d="M-12 -43 Q-15 -49 -19 -46 Q-23 -45 -21 -41 L{-8 - jaw} -7 Q{-7 -
          jaw} -3 {-2 - jaw} 0 L{-jaw} -3 L{-5 - jaw} -9Z"
        fill="#afc1b9"
      />
      <path
        d="M-20 -42 Q-21 -49 -16 -47 Q-12 -47 -12 -42 L{5 + jaw} -8 Q{7 +
          jaw} -5 {3 + jaw} 0 L{jaw} -1 L{2 + jaw} -7Z"
        fill="#d1dacf"
      />
      <circle cx="-16.5" cy="-43" r="2.1" fill="#85877a" stroke-width="1" />
    </g>
  {:else if step === 17}
    {@const scoop = phase(0.03, 0.18)}
    {@const rise = phase(0.18, 0.37)}
    {@const carry = phase(0.36, 0.55)}
    {@const tilt = phase(0.55, 0.65)}
    {@const retreat = phase(0.82, 1)}
    {@const fill = phase(0.68, 0.84)}
    <g transform="translate(-27 28) scale(.77)">
      <SoupVesselPrototype fill={soup} />
      {@render morsels()}
      {@render herbs()}
      {@render steam(157, 100, 0.8)}
    </g>
    <ellipse cx="226" cy="171" rx="44" ry="4.5" fill="#d8bf9f" stroke="none" />
    <path
      d="M171 129 Q176 157 204 167 Q212 173 239 170 Q270 162 281 129Z"
      fill={porcelain}
    />
    <path
      d="M182 145 Q195 160 211 162"
      fill="none"
      stroke="#80a69b"
      stroke-width="3"
    />
    <ellipse cx="226" cy="129" rx="55" ry="14" fill="#d2dbc8" />
    <ellipse
      cx="226"
      cy="130"
      rx="48"
      ry="9.5"
      fill="#ebe9cd"
      stroke="#9b9a7f"
      stroke-width="1.3"
    />
    {#if fill > 0}
      <ellipse
        cx={lerp(218, 226, fill)}
        cy="130"
        rx={48 * fill}
        ry={9.5 * fill}
        fill={soup}
        stroke="#9b784f"
        stroke-width="1.2"
      />
      <g opacity={phase(0.72, 0.84)}>
        {@render mushroom(223, 129, -8)}
        {@render herb(243, 131, 20)}
        {@render herb(207, 132, -8)}
      </g>
    {/if}
    {@render stream(
      "M209 81 Q220 89 218 130",
      soup,
      6,
      phase(0.6, 0.68),
      phase(0.77, 0.84),
    )}
    <g
      transform="translate({111 + 98 * carry - 36 * retreat} {99 +
        13 * scoop -
        31 * rise -
        7 * retreat}) rotate({-6 + 65 * tilt - 52 * retreat})"
      stroke-width="2.2"
    >
      <path
        d="M-23 4 L-5 -44 Q-2 -50 2 -46 Q4 -44 1 -41 L-17 6Z"
        fill="#aabbaf"
      />
      <path d="M-33 0 Q-30 16 -17 16 Q-3 16 0 0Z" fill="#9fb4ac" />
      <ellipse cx="-16.5" cy="0" rx="16.5" ry="5" fill="#d0d9cb" />
      <ellipse
        cx="-16.5"
        cy="0.5"
        rx={13.5 * (1 - phase(0.65, 0.78))}
        ry="3"
        fill={soup}
        stroke="none"
        opacity={scoop}
      />
    </g>
    {@render steam(231, 115, phase(0.77, 1))}
  {/if}
</g>
