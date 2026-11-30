<svelte:options namespace="svg" />

<script lang="ts">
  import NoodleNest from "./NoodleNest.svelte";
  import RiceNoodlePrep from "./RiceNoodlePrep.svelte";
  import PadThaiBite from "./PadThaiBite.svelte";
  import PadThaiMixture from "./PadThaiMixture.svelte";

  let { step, progress }: { step: number; progress: number } = $props();

  function phase(start: number, end: number) {
    return Math.min(1, Math.max(0, (progress - start) / (end - start)));
  }
  function ease(start: number, end: number) {
    const t = phase(start, end);
    return t * t * (3 - 2 * t);
  }

  const stations = [
    { kind: "prawn", x: 51, y: 109, dx: -62, dy: -8 },
    { kind: "onion", x: 122, y: 109, dx: -18, dy: 96 },
    { kind: "noodles", x: 194, y: 109, dx: 12, dy: 100 },
    { kind: "sprout", x: 266, y: 109, dx: 62, dy: -4 },
    { kind: "peanut", x: 51, y: 160, dx: -64, dy: 14 },
    { kind: "coriander", x: 122, y: 160, dx: -34, dy: 53 },
    { kind: "lime", x: 194, y: 160, dx: 27, dy: 58 },
    { kind: "chilli", x: 266, y: 160, dx: 63, dy: 16 },
  ] as const;
</script>

{#snippet burner(heat: number)}
  <path
    d="M83 178 Q144 169 209 178 L218 184 V188 Q146 196 73 187 V184Z"
    fill="#605b58"
  />
  <path
    d="M83 184 Q144 190 208 184"
    fill="none"
    stroke="#ad9e8f"
    stroke-width="1.7"
  />
  {#if heat > 0}
    {#each [-43, -29, -15, 0, 15, 29, 43] as dx (dx)}
      <g
        transform="translate({144 + dx} {183 -
          dx * dx * 0.002}) scale(1 {heat})"
      >
        <path
          d="M-6 0 Q-8 -4 -4 -10 Q0 -14 0 -19 Q8 -12 6 -3 Q5 1 0 2Z"
          fill="#e68d48"
          stroke-width="1.4"
        />
        <path d="M-2 0 Q-3 -5 1 -10 Q5 -4 2 0Z" fill="#ffe490" stroke="none" />
      </g>
    {/each}
  {/if}
  <path d="M91 176 v-8 h9 v8 M188 176 v-8 h9 v8" fill="#736f67" />
{/snippet}

{#snippet wok(oil: number)}
  <!-- A loop on the far side and a long wooden grip on the near side. -->
  <path
    d="M-85 -5 Q-106 -16 -111 -8 Q-115 -1 -88 4"
    fill="none"
    stroke-width="7"
  />
  <path
    d="M-85 -5 Q-106 -16 -111 -8 Q-115 -1 -88 4"
    fill="none"
    stroke="#a49683"
    stroke-width="3.2"
  />
  <path d="M82 -1 L108 -14 L114 -7 L89 10Z" fill="#a6a298" />
  <path
    d="M103 -14 L148 -38 Q154 -40 157 -34 Q159 -29 153 -25 L110 -4 Q103 -6 103 -14Z"
    fill="#b9764d"
  />
  <path d="M114 -15 l32 -16" stroke="#e4ad79" fill="none" stroke-width="2" />
  <path
    d="M-94 -1 Q-88 36 -44 52 C-17 64 20 64 47 50 Q86 32 94 -1Z"
    fill="#536368"
  />
  <path
    d="M-78 18 Q-64 39 -41 44 M-32 47 l12 3"
    stroke="#91a19d"
    fill="none"
    stroke-width="3.5"
  />
  <path d="M17 56 Q50 52 68 32" stroke="#36474c" fill="none" stroke-width="2" />
  <ellipse rx="94" ry="25.5" fill="#b4b5a6" />
  <ellipse rx="89.3" ry="21.7" fill="#465154" stroke-width="1.6" />
  <path
    d="M-78 -4 Q-59 -15 -30 -15 M40 -12 q18 2 27 6"
    stroke="#728080"
    stroke-width="1.6"
    fill="none"
  />
  {#if oil > 0}
    <g transform="scale({oil} {0.5 + 0.5 * oil})" stroke-width="1.2">
      <path
        d="M-67 2 C-64 -5 -45 -6 -30 -7 Q-12 -13 10 -8 C29 -7 44 -12 61 -3 Q76 5 55 8 Q37 10 25 9 C5 15 -18 9 -29 10 Q-53 11 -67 2Z"
        fill="#b19654"
        stroke="#877347"
      />
      <path
        d="M-54 1 q12 -4 21 -4 M22 6 l12 -1 M46 -3 l7 2"
        stroke="#ffe59c"
        stroke-width="2"
        fill="none"
      />
    </g>
  {/if}
{/snippet}

{#snippet dish()}
  <path
    d="M-105 -1 Q-102 19 -50 27 Q0 35 53 26 Q98 18 105 -1Z"
    fill="#729f9a"
  />
  <ellipse rx="105" ry="28" fill="#e9e7cf" />
  <ellipse
    rx="94"
    ry="22.4"
    fill="#f8efd9"
    stroke="#8db4a3"
    stroke-width="2.2"
  />
  <path
    d="M-87 12 Q-79 17 -65 19 M57 20 q16 -3 25 -7"
    stroke="#729f9a"
    fill="none"
    stroke-width="1.5"
  />
{/snippet}

{#snippet saucer(x: number, y: number, width: number, angle = 0)}
  <g transform="translate({x} {y}) rotate({angle}) scale({width})">
    <path d="M-44 0 Q-39 13 -10 15 Q33 17 44 0Z" fill="#7aaca1" />
    <ellipse rx="44" ry="10.1" fill="#eee6cc" />
    <ellipse
      rx="38.6"
      ry="7.1"
      fill="none"
      stroke="#b3cabe"
      stroke-width="1.3"
    />
  </g>
{/snippet}

{#snippet bowl(liquid = "", amount = 1)}
  <path d="M-30 0 Q-27 17 -12 22 Q0 25 12 22 Q27 17 30 0Z" fill="#71a295" />
  <path d="M-23 7 q6 8 14 10" stroke="#b7d5b9" stroke-width="2" fill="none" />
  <ellipse rx="30" ry="8.6" fill="#e8dfbf" />
  <ellipse
    rx="25.7"
    ry="5.6"
    fill="#c8baa0"
    stroke="#aa9a7d"
    stroke-width="1.2"
  />
  {#if liquid && amount > 0}
    <g transform="scale({0.6 + 0.4 * amount} {amount})">
      <ellipse cy="0.8" rx="25" ry="4.8" fill={liquid} stroke="none" />
      <path
        d="M-16 0 q4 -2 12 -2"
        fill="none"
        stroke="#ffda99"
        stroke-width="1.1"
      />
    </g>
  {/if}
{/snippet}

{#snippet chilliSauce()}
  {@render bowl("#bc5237")}
  <g fill="#f1c279" stroke="none">
    <ellipse cx="6" cy="-1" rx="2" ry="0.9" /><ellipse
      cx="16"
      cy="1"
      rx="1.7"
      ry="0.8"
    />
    <ellipse cx="-6" cy="2" rx="1.7" ry="0.9" /><ellipse
      cx="-9"
      cy="-2"
      rx="1.4"
      ry="0.7"
    />
  </g>
{/snippet}

{#snippet paddle(x: number, y: number, angle: number)}
  <g transform="translate({x} {y}) rotate({angle})">
    <path
      d="M-8 -9 Q-11 0 -6 4 Q1 10 10 2 Q13 -1 10 -8 L4 -20 L6 -69 Q6 -75 0 -76 Q-5 -76 -5 -70 L-3 -20Z"
      fill="#bf895b"
    />
    <path
      d="M0 -65 l-1 42 M-3 -12 q-3 9 1 12 M2 -12 q4 7 2 12"
      fill="none"
      stroke="#e3b580"
      stroke-width="1.8"
    />
  </g>
{/snippet}

{#snippet wisps(x: number, y: number, strength: number)}
  <g
    transform="translate({x} {y})"
    opacity={strength}
    fill="none"
    stroke="#d2c5ae"
    stroke-width="2.3"
  >
    {#each [-24, 0, 24] as dx (dx)}
      {@const bend = 4 * Math.sin(progress * 7 + dx)}
      <path
        transform="translate({dx} {Math.abs(dx) / 5})"
        d="M0 0 C{-9 - bend} -10 {8 + bend} -16 {bend} -28"
      />
    {/each}
  </g>
{/snippet}

{#snippet timer(label: string, elapsed: number)}
  <g transform="translate(46 42)">
    <rect x="-5" y="-27" width="10" height="7" rx="2" fill="#bc9776" />
    <circle r="21" fill="#d8c5a3" />
    <circle r="16.5" fill="#f6ecd2" stroke="#9d9076" stroke-width="1.4" />
    <path
      d="M0 -14 v2 M14 0 h-2 M0 14 v-2 M-14 0 h2"
      fill="none"
      stroke="#95806b"
      stroke-width="1.5"
    />
    <path
      d="M0 1 v-11"
      transform="rotate({elapsed * 270})"
      stroke="#b65d43"
      stroke-width="2.4"
    />
    <circle r="2" fill="#785645" stroke="none" />
    <text
      y="38"
      text-anchor="middle"
      fill="#eadcc1"
      stroke="none"
      font-size="12"
      font-family="sans-serif"
      font-weight="600">{label}</text
    >
  </g>
{/snippet}

{#snippet reservedHalf()}
  {@render saucer(53, 53, 0.65)}
  <g transform="translate(53 51) scale(0.84)">
    {#each [-19, -12, -3, -17] as x, i (x)}
      <g transform="translate({x} {(i % 2) * 4 - 3}) rotate({i * 39})"
        ><PadThaiBite kind="peanut" /></g
      >
    {/each}
    {#each [7, 13, 20] as x, i (x)}
      <g transform="translate({x} {(i % 2) * 4}) rotate({i * 50})"
        ><PadThaiBite kind="coriander" /></g
      >
    {/each}
  </g>
  <text
    x="53"
    y="36"
    text-anchor="middle"
    font-family="sans-serif"
    font-size="14"
    fill="#e8dcc4"
    stroke="none">½</text
  >
{/snippet}

{#if step <= 3}
  <RiceNoodlePrep
    action={step === 1 ? "soak" : step === 2 ? "drain" : "rinse"}
    minutes={4}
    {progress}
  />
{:else}
  <g
    stroke="#352e29"
    stroke-width="2.4"
    stroke-linecap="round"
    stroke-linejoin="round"
  >
    {#if step === 4}
      {@const mix = ease(0.18, 0.82)}
      {@const sweep = Math.sin(phase(0.16, 0.84) * Math.PI * 5)}
      <g transform="translate(152 119) scale(2.18)">
        {@render bowl("#c3bb77")}
        <g opacity={1 - mix}>
          <path
            d="M-24 1 Q-19 -5 -7 -4 Q3 -4 4 -1 Q1 3 -8 4 Q-20 6 -24 1Z"
            fill="#865637"
            stroke="none"
          />
          <path
            d="M-6 0 Q-4 -5 -1 -4 Q2 -8 5 -4 Q8 -4 10 1 Q2 4 -6 0Z"
            fill="#935c3e"
            stroke="#715039"
            stroke-width="0.8"
          />
          <path
            d="M-1 -1 l1 -1 M3 -3 h1 M5 0 l1 -1"
            stroke="#dcab78"
            fill="none"
            stroke-width="0.8"
          />
          <path
            d="M10 0 q3 -5 7 -5 q4 0 6 5 q-6 2 -13 0Z"
            fill="#bc5d3b"
            stroke="none"
          />
        </g>
        <ellipse
          cy="0.7"
          rx="25.5"
          ry="5"
          fill="#995d39"
          stroke="none"
          opacity={mix}
        />
        <path
          d="M-18 1 C-12 5 9 5 16 1 C20 -3 -8 -3 -8 0 Q-7 2 3 1"
          fill="none"
          stroke="#e4a66c"
          stroke-width="1"
          opacity={mix}
        />
      </g>
      <g
        transform="translate({151 + 27 * sweep} {100 +
          19 * ease(0, 0.16) -
          20 * ease(0.84, 1)}) rotate({29 + 15 * sweep})"
      >
        <path
          d="M-3 -31 C-22 -10 -17 3 -2 4 C15 5 19 -9 3 -31Z"
          fill="none"
          stroke="#b3c2bd"
        />
        <path
          d="M-1 -30 Q-11 -5 -2 3 M1 -30 Q11 -6 0 3"
          fill="none"
          stroke="#d0d6c8"
          stroke-width="1.7"
        />
        <rect x="-4.5" y="-37" width="9" height="10" rx="2" fill="#9caaa5" />
        <rect x="-5.5" y="-78" width="11" height="44" rx="5" fill="#b97c51" />
        <path d="M-1 -71 v24" stroke="#dfad7c" stroke-width="1.8" />
      </g>
    {:else if step === 5}
      <path
        d="M17 88 Q17 83 25 82 H294 Q301 83 302 89 L310 177 Q310 185 302 186 H17 Q9 185 10 179Z"
        fill="#705744"
      />
      <path
        d="M19 174 q21 3 36 2 M213 91 h40 M208 175 q19 -2 33 0"
        fill="none"
        stroke="#967658"
        stroke-width="1.5"
      />
      <g transform="translate(151 45) scale(0.62)">{@render wok(0)}</g>
      <g transform="translate({46 - 50 * (1 - ease(0, 0.52))} 54)">
        <path
          d="M-9 -15 L-5 -20 v-7 h9 v7 L9 -15 v27 q-9 3 -18 0Z"
          fill="#e4cb78"
        />
        <path d="M-6 -7 h12 v15 h-12Z" fill="#c9a04b" stroke="none" /><rect
          x="-6"
          y="-31"
          width="11"
          height="5"
          rx="1.4"
          fill="#b88d61"
        />
      </g>
      <g
        transform="translate({266 + 56 * (1 - ease(0.06, 0.56))} 54) scale(0.8)"
        >{@render bowl("#995d39")}</g
      >
      {#each stations as station, i (station.kind)}
        {@const reach = ease(0.04 + i * 0.038, 0.6 + i * 0.046)}
        <g
          transform="translate({station.x +
            station.dx * (1 - reach)} {station.y + station.dy * (1 - reach)})"
        >
          {#if station.kind === "chilli"}
            {@render chilliSauce()}
          {:else}
            {@render bowl()}
            {#if station.kind === "noodles"}
              <g transform="translate(0 -4) scale(0.64)"><NoodleNest /></g>
            {:else}
              {#each [-12, 1, 12] as x, j (x)}
                <g
                  transform="translate({x} {-3 + (j % 2) * 4}) rotate({j * 16 -
                    18}) scale({station.kind === 'prawn' ||
                  station.kind === 'lime'
                    ? 0.7
                    : 1})"
                >
                  <PadThaiBite kind={station.kind} cooked={0} />
                </g>
              {/each}
            {/if}
          {/if}
        </g>
      {/each}
    {:else if step === 6}
      {@const heat = ease(0.08, 0.67)}
      {@render burner(heat)}
      <g transform="translate(144 121)"
        >{@render wok(0.44 + 0.56 * ease(0.22, 0.96))}</g
      >
      <g transform="translate(256 53)">
        <path
          d="M-17 10 A20 20 0 1 1 17 10"
          stroke="#b4a58e"
          stroke-width="3.4"
          fill="none"
        />
        <path
          d="M12 -15 A19 19 0 0 1 19 1"
          stroke="#e0a462"
          stroke-width="3.8"
          fill="none"
        />
        <circle r="13" fill="#6b706b" />
        <path
          d="M-8 6 L0 0"
          transform="rotate({heat * 175})"
          stroke="#fff0cf"
          stroke-width="2.8"
        />
      </g>
      <g opacity={ease(0.5, 1)} fill="none" stroke="#ebcd87" stroke-width="1.4">
        <path d="M98 121 q7 -3 13 -3 M170 118 q8 2 13 1 M135 126 l8 -1" />
      </g>
    {:else if step === 7}
      {@const cook = ease(0.11, 0.71)}
      {@const stirring = phase(0.05, 0.65)}
      {@const sweep = stirring * Math.PI * 3}
      {@const clear = ease(0.59, 0.72)}
      {@const insert = ease(0.71, 0.91)}
      {@render burner(1)}
      <g transform="translate(144 121)">
        {@render wok(1)}
        <PadThaiMixture
          cooked={cook}
          stir={stirring}
          add={-1}
          toss={0}
          dress={0}
        />
      </g>
      {@render timer("1–2 min", cook)}
      {#if clear < 1}
        <g opacity={1 - clear}>
          {@render paddle(
            138 + 39 * Math.sin(sweep),
            115 + 7 * Math.cos(sweep) - 43 * clear,
            34 - 18 * Math.sin(sweep),
          )}
        </g>
      {/if}
      {#if progress > 0.69}
        <!-- Tip pierces the thick upper curve of the largest (leftmost) prawn. -->
        <g
          transform="translate({43 * (1 - insert)} {-36 * (1 - insert)})"
          opacity={ease(0.69, 0.79)}
        >
          <path d="M98 114 L161 63" stroke="#4c4943" stroke-width="5" />
          <path d="M98 114 L161 63" stroke="#dddcd0" stroke-width="2.5" />
          <path d="M155 64 L165 50 L178 49 L180 58 L162 69Z" fill="#8e9894" />
          <g transform="rotate(-9 198 48)">
            <rect x="166" y="33" width="70" height="29" rx="9" fill="#cb8861" />
            <rect
              x="175"
              y="38.5"
              width="45"
              height="17"
              rx="3"
              fill="#d5dec0"
              stroke-width="1.5"
            />
            <text
              x="197"
              y="51.5"
              text-anchor="middle"
              font-size="13"
              font-family="monospace"
              font-weight="bold"
              fill="#394839"
              stroke="none">{insert === 1 ? "63°C" : "—"}</text
            >
            <circle cx="227" cy="48" r="2.7" fill="#845e48" stroke="none" />
          </g>
        </g>
      {/if}
    {:else if step === 8 || step === 11}
      {@const addingNoodles = step === 8}
      {@const tip = ease(0.08, 0.45) - ease(0.58, 0.84)}
      {@const away = ease(
        addingNoodles ? 0.7 : 0.56,
        addingNoodles ? 0.96 : 0.77,
      )}
      {@render burner(1)}
      <g transform="translate(144 121)">{@render wok(1)}</g>
      {#if !addingNoodles}{@render reservedHalf()}{/if}
      <g opacity={1 - away}>
        {@render saucer(202 + 39 * away, 57 - 22 * away, 1.1, -22 * tip)}
      </g>
      <g transform="translate(144 121)">
        <PadThaiMixture
          add={addingNoodles ? progress : 1}
          toss={addingNoodles ? 0 : 1}
          dress={addingNoodles ? 0 : 1}
          fold={addingNoodles ? -1 : progress}
        />
      </g>
      {#if !addingNoodles && progress > 0.39}
        {@const scoop = phase(0.48, 0.89)}
        {@const retract = ease(0.83, 1)}
        <g opacity={ease(0.39, 0.48)}>
          {@render paddle(
            100 + 73 * scoop + 9 * retract,
            113 + 13 * Math.sin(scoop * Math.PI * 2) - 21 * retract,
            34 - 38 * scoop,
          )}
        </g>
      {/if}
    {:else if step === 9}
      {@const push = ease(0, 0.19) - ease(0.19, 0.44)}
      {@const catchFood = ease(0.55, 0.79) - ease(0.83, 0.99)}
      {@render burner(1)}
      <g
        transform="translate({144 - 11 * push + 7 * catchFood} {121 -
          15 * push -
          4 * catchFood}) rotate({13 * push - 4 * catchFood})"
      >
        {@render wok(1)}
        <PadThaiMixture toss={progress} dress={0} />
      </g>
    {:else if step === 10}
      {@const tilt = ease(0.04, 0.28) - ease(0.74, 0.98)}
      {@const head = phase(0.21, 0.37)}
      {@const tail = phase(0.68, 0.84)}
      {@render burner(1)}
      <g transform="translate(144 121)">
        {@render wok(1)}
        <PadThaiMixture dress={ease(0.36, 0.87)} />
      </g>
      {#if head > tail}
        <path
          d="M186 58 C185 75 170 81 165 116"
          pathLength="1"
          stroke-dasharray="{head - tail} 1"
          stroke-dashoffset={-tail}
          stroke="#c4824a"
          stroke-width="5"
          fill="none"
        />
        <path
          d="M186 58 C185 75 170 81 165 116"
          pathLength="1"
          stroke-dasharray="{head - tail} 1"
          stroke-dashoffset={-tail}
          stroke="#e7ad6e"
          stroke-width="1.3"
          fill="none"
        />
      {/if}
      <g transform="translate(186 58) rotate({-53 * tilt}) translate(30 0)"
        >{@render bowl("#995d39", 1 - ease(0.21, 0.68))}</g
      >
    {:else if step === 12}
      {@render burner(1)}
      <g transform="translate(144 121)"
        >{@render wok(1)}<PadThaiMixture fold={1} /></g
      >
      {@render wisps(146, 95, 0.12 + 0.88 * ease(0.09, 0.94))}
      {@render timer("1 min", phase(0.04, 0.94))}
    {:else if step === 13}
      {@const tilt = ease(0.02, 0.37) - 0.5 * ease(0.75, 0.99)}
      {@const slide = ease(0.23, 0.6)}
      {@const land = ease(0.53, 0.86)}
      {@const away = ease(0.77, 1)}
      <g transform="translate(158 149)">{@render dish()}</g>
      <g
        transform="translate({192 + 22 * away} {79 - 10 * away}) rotate({-27 *
          tilt}) scale(0.7)">{@render wok(0.54)}</g
      >
      <g
        transform="translate({192 - 58 * slide + 24 * land} {79 +
          30 * slide +
          37 * land}) rotate({-27 * tilt * (1 - land)}) scale({0.7 +
          0.3 * land})"
      >
        <PadThaiMixture fold={1} />
      </g>
    {:else if step === 14}
      {@const tip = ease(0.04, 0.4) - ease(0.71, 0.97)}
      {@const away = ease(0.76, 1)}
      <g transform="translate(158 138)">{@render dish()}</g>
      <g opacity={1 - away}>
        {@render saucer(94 - 30 * away, 66 - 18 * away, 0.69, 22 * tip)}
        <text
          x="94"
          y="46"
          text-anchor="middle"
          font-family="sans-serif"
          font-size="14"
          fill="#e8dcc4"
          stroke="none">½</text
        >
      </g>
      <g transform="translate(158 138)"
        ><PadThaiMixture fold={1} garnish={progress} /></g
      >
    {:else if step === 15}
      {@const lime = ease(0.08, 0.65)}
      {@const sauce = ease(0.28, 0.9)}
      <g transform="translate(141 125)">
        {@render dish()}<PadThaiMixture fold={1} garnish={1} />
      </g>
      <g
        transform="translate({29 + 35 * lime} {63 + 63 * lime}) rotate({-31 +
          lime * 16})"><PadThaiBite kind="lime" /></g
      >
      <g
        transform="translate({46 + 26 * lime} {53 + 60 * lime}) rotate({20 +
          lime * 14})"><PadThaiBite kind="lime" /></g
      >
      <g transform="translate({272 - 19 * sauce} {70 + 76 * sauce})"
        >{@render chilliSauce()}</g
      >
    {/if}
  </g>
{/if}
