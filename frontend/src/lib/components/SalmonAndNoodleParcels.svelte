<svelte:options namespace="svg" />

<script lang="ts">
  import NoodleNest from "./NoodleNest.svelte";
  import RiceNoodlePrep from "./RiceNoodlePrep.svelte";
  import SalmonButter from "./SalmonButter.svelte";
  import SalmonCuttingBoard from "./SalmonCuttingBoard.svelte";
  import SalmonOven from "./SalmonOven.svelte";
  import SalmonParcel from "./SalmonParcel.svelte";
  import SalmonSeasonButter from "./SalmonSeasonButter.svelte";

  let { step, progress }: { step: number; progress: number } = $props();
  const portions = [0, 1];
  const peas = [
    [-30, 5],
    [-21, -9],
    [-11, 7],
    [8, -8],
    [19, 6],
    [31, -3],
  ];
  const onions = [
    [-32, -4],
    [-17, 3],
    [0, -7],
    [12, 6],
    [27, 2],
  ];
  const specks = [
    [-27, 0],
    [-14, -6],
    [-8, 3],
    [1, -4],
    [5, 7],
    [14, 2],
    [24, -7],
    [29, 4],
  ];
  const tau = Math.PI * 2;

  function part(t: number, start: number, end: number) {
    return Math.max(0, Math.min(1, (t - start) / (end - start)));
  }
  function ease(t: number, start: number, end: number) {
    const f = part(t, start, end);
    return f * f * (3 - 2 * f);
  }
  function blend(a: number, b: number, t: number) {
    return a + (b - a) * t;
  }
</script>

{#snippet pea(x: number, y: number)}
  <circle
    cx={x}
    cy={y}
    r="3.7"
    fill="#91ac5f"
    stroke="#536242"
    stroke-width="1.25"
  />
  <path
    d="M{x - 1.8} {y - 0.7} q0 -1.6 2 -1.6"
    fill="none"
    stroke="#c9d78e"
    stroke-width="1.1"
  />
{/snippet}

{#snippet onion(x: number, y: number)}
  <g transform="translate({x} {y}) rotate(-14)">
    <ellipse
      rx="4.2"
      ry="2.9"
      fill="#d2dbae"
      stroke="#72815b"
      stroke-width="1.1"
    />
    <ellipse rx="2.3" ry="1.25" fill="#839667" stroke="none" />
  </g>
{/snippet}

{#snippet mixture(mixed = 1)}
  <NoodleNest />
  {#each peas as [x, y], i (x)}
    {@render pea(
      blend(-22 + (i % 3) * 3.8, x, mixed),
      blend(-6 + Math.floor(i / 3) * 4, y, mixed),
    )}
  {/each}
  {#each onions as [x, y], i (x)}
    {@render onion(
      blend(17 + (i % 3) * 3, x, mixed),
      blend(-5 + Math.floor(i / 3) * 4, y, mixed),
    )}
  {/each}
  {#each specks as [x, y], i (x)}
    <ellipse
      cx={blend(-2 + (i % 4) * 2, x, mixed)}
      cy={blend(-6 + Math.floor(i / 4) * 2, y, mixed)}
      rx="1.1"
      ry="0.85"
      fill={i % 2 ? "#674f42" : "#fff9e5"}
      stroke="none"
    />
  {/each}
  <g stroke="none" opacity={mixed}>
    <path d="M-26 7 l3 -2 1 2 -3 2Z M14 -5 l3 -2 1 2 -3 2Z" fill="#bb4f37" />
    <path d="M-10 -10 q0 -3 5 -3 q-1 3 -5 3Z M9 8 q1 -4 5 -3 q-1 3 -5 3Z" fill="#517747" />
  </g>
{/snippet}

{#snippet fillet(baked = false)}
  <!-- Broad shoulder on the left, tapering to the tail on the right. -->
  <path
    d="M-35 -7 Q-32 -17 -21 -17 L-9 -17 Q4 -15 14 -10 L32 -4 Q37 -1 32 3 C19 9 -7 7 -26 3 Q-35 2 -35 -7Z"
    fill={baked ? "#cf8460" : "#df755b"}
    stroke="#714d3e"
    stroke-width="1.7"
  />
  <path
    d="M-35 -7 Q-33 -18 -20 -20 Q-5 -20 9 -14 L32 -6 Q36 -3 32 -1 C12 4 -8 1 -26 -2 Q-33 -3 -35 -7Z"
    fill={baked ? "#efad88" : "#f59274"}
    stroke="#965f49"
    stroke-width="1.4"
  />
  <path
    d="M-25 -17 Q-26 -11 -19 -5 M-14 -17 Q-17 -11 -9 -4 M-3 -15 Q-5 -8 3 -3 M8 -12 Q7 -6 15 -3 M19 -9 q-1 4 5 6"
    fill="none"
    stroke={baked ? "#ffdbb1" : "#ffccad"}
    stroke-width="2.1"
  />
  <path
    d="M-27 0 Q-14 4 2 4"
    fill="none"
    stroke={baked ? "#aa6b50" : "#bf5e4b"}
    stroke-width="1.3"
  />
  {#if baked}
    <g stroke="none">
      <path d="M-28 -12 q8 -5 18 -2 l-4 3 q-6 -1 -13 1Z M2 -8 q8 -2 15 2 l-3 1 q-7 -2 -13 0Z" fill="#edc46f" />
      <path d="M-21 -12 l2 -2 2 1 -2 2Z M8 -7 l2 -1 1 2 -2 1Z" fill="#bb4f37" />
      <path d="M-12 -13 q0 -3 4 -2 q-1 3 -4 2Z M2 -6 l2 -2 2 1 -3 2Z" fill="#517747" />
    </g>
  {/if}
{/snippet}

{#snippet pats()}
  {#each [-14, 10] as x (x)}
    <g
      transform="translate({x - 6} -1) rotate({x < 0 ? -7 : 10}) scale(.48 .24)"
      stroke-width="2.5"
      stroke="#94703c"
    >
      <SalmonButter />
    </g>
  {/each}
{/snippet}

{#snippet filledPaper(baked: boolean)}
  {@render mixture()}{@render fillet(baked)}
  {#if !baked}<g transform="translate(0 -11)">{@render pats()}</g>{/if}
{/snippet}

{#snippet bowlBack()}
  <path d="M-88 0 Q-80 50 -40 61 Q0 72 40 61 Q80 49 88 0Z" fill="#739498" />
  <ellipse rx="88" ry="24" fill="#d0dbcd" />
  <ellipse
    rx="79"
    ry="18.7"
    fill="#9aafaa"
    stroke="#6c8784"
    stroke-width="1.5"
  />
{/snippet}

{#snippet bowlLip()}
  <path
    d="M-88 0 Q-86 34 -52 53 Q-2 82 49 55 Q81 39 88 0 C77 33 -75 34 -88 0Z"
    fill="#83a3a5"
  />
  <path
    d="M-73 25 Q-61 44 -43 49 M-65 21 q3 5 6 7"
    fill="none"
    stroke="#bed3c9"
    stroke-width="2.6"
  />
{/snippet}

{#snippet mix()}
  {@const add = ease(progress, 0.04, 0.31)}
  {@const stir = ease(progress, 0.31, 0.88)}
  {@const withdraw = ease(progress, 0.87, 1)}
  {@const lap = stir * tau * 1.55}
  {@const butter = 1 - ease(progress, 0.32, 0.85)}
  {@const x = blend(83.76, 158 + 24 * Math.cos(lap), add)}
  {@const y = blend(54, 107 + 5 * Math.sin(lap), add) - 17 * Math.sin(Math.PI * add)}
  {@render plate(60, 50, 0.63)}
  <g transform="translate(14 43) scale(.64 .48)">
    <SalmonButter slices={4} />
  </g>
  <g transform="translate(158 107)">
    {@render bowlBack()}
    <g
      transform="translate({4 * Math.sin(lap)} {-1 +
        3 * Math.sin(2 * lap)}) rotate({5 * Math.sin(lap)}) scale(1.85 1.44)"
    >
      {@render mixture(stir)}
    </g>
    <g
      transform="translate({x - 158 + 60 * withdraw} {y - 107 - 64 * withdraw}) rotate({42 * (1 - add) + 10 * Math.cos(lap) * add})"
      opacity={1 - withdraw}
      stroke-width="2"
    >
      <path d="M0 -1 L50 -71 q5 -7 10 -2 q3 3 -1 8 L7 3Z" fill="#aa7350" />
      <ellipse rx="13" ry="7.7" transform="rotate(-24)" fill="#c18b59" />
      <path d="M-8 2 q5 -6 13 -5" fill="none" stroke="#dfb684" stroke-width="1.5" />
    </g>
    {#if butter > 0}
      <g transform="translate({x - 174} {y - 118}) scale(.64 {0.48 * butter})">
        <SalmonButter first={4} slices={2} />
      </g>
    {/if}
    {@render bowlLip()}
  </g>
{/snippet}

{#snippet plate(x: number, y: number, size: number)}
  <g transform="translate({x} {y}) scale({size})">
    <ellipse cy="3" rx="83" ry="40" fill="#89a9a8" />
    <ellipse rx="83" ry="40" fill="#e2e5d9" />
    <ellipse
      rx="70"
      ry="31"
      fill="#d1dbcf"
      stroke="#9daf9e"
      stroke-width="1.4"
    />
    <path
      d="M-73 -7 Q-64 -24 -39 -29"
      fill="none"
      stroke="#f7f4e7"
      stroke-width="2.3"
    />
  </g>
{/snippet}

{#snippet fishSlice()}
  <path d="M6 2 L63 -34 q4 -2 6 2 l1 3 -58 38Z" fill="#afbec0" />
  <path d="M48 -26 l26 -17 q4 -3 7 2 l2 3 q1 3 -3 5 L55 -16Z" fill="#926247" />
  <path d="M-34 -1 l43 -8 9 11 -9 8 -38 2 q-8 -2 -5 -13Z" fill="#bfcfd0" />
  <path
    d="M-24 1 l23 -3 M-21 6 l24 -3"
    fill="none"
    stroke="#758c90"
    stroke-width="1.5"
  />
{/snippet}


{#snippet steam(x: number, y: number, amount: number)}
  <g
    transform="translate({x} {y})"
    fill="none"
    stroke="#e8e2cb"
    stroke-width="1.8"
    opacity={amount * 0.75}
  >
    {#each [-9, 7] as dx (dx)}
      {@const drift = 3 * Math.sin(progress * tau + dx)}
      <path d="M{dx} -1 q{5 + drift} -5 0 -11 q-4 -5 {drift} -10" />
    {/each}
  </g>
{/snippet}

{#snippet transfer(item: "noodles" | "salmon" | "butter" | "serve")}
  {@const serving = item === "serve"}
  {@const retreat = serving ? ease(progress, 0.94, 1) : 0}
  {#if serving}
    <g transform="translate(0 {-100 * retreat})">
      {#each portions as i (i)}
        {@const tuck = i ? 0 : 1 - ease(progress, 0.01, 0.09)}
        {@const front = i ? 0 : 1 - ease(progress, 0.08, 0.19)}
        {@const back = i ? 0 : 1 - ease(progress, 0.17, 0.29)}
        <g transform="translate({91 + i * 138} 51) scale(.65)">
          <SalmonParcel baked left={tuck} right={tuck} {front} {back}>
            {#if progress <= 0.31 + i * 0.31}
              {@render filledPaper(true)}
              {@render steam(1, -22, 0.6 * (1 - back))}
            {/if}
          </SalmonParcel>
        </g>
      {/each}
    </g>
  {:else if item === "noodles"}
    <g transform="translate(160 43) scale(.69 .57)"
      >{@render bowlBack()}{@render bowlLip()}</g
    >
  {:else}
    <g transform="translate(160 49) scale(.82 .49)">{@render plate(0, 0, 1)}</g>
  {/if}
  {#each portions as i (i)}
    {@const endX = 81 + i * 158}
    {#if serving}
      {@render plate(endX, 138, 0.91)}
    {:else}
      <g transform="translate({endX} 127) scale(.89)">
        <SalmonParcel>
          {#if item !== "noodles"}{@render mixture()}{/if}
          {#if item === "butter"}{@render fillet()}{/if}
        </SalmonParcel>
      </g>
    {/if}
  {/each}
  <!-- Lift each portion on a broad slice, lower it, then slide the blade out from underneath. -->
  {#each portions as i (i)}
    {@const u = serving
      ? part(progress, 0.31 + i * 0.31, 0.65 + i * 0.31)
      : part(progress, 0.01 + i * 0.44, 0.49 + i * 0.44)}
    {@const slideIn = ease(u, 0, 0.13)}
    {@const move = ease(u, 0.23, 0.7)}
    {@const lift = ease(u, 0.13, 0.24) - ease(u, 0.7, 0.82)}
    {@const withdraw = ease(u, 0.82, 0.99)}
    {@const x = blend(
      serving ? 91 + i * 138 : 138 + i * 44,
      81 + i * 158,
      move,
    )}
    {@const y =
      blend(
        serving ? 51 : item === "salmon" ? 53 : 43,
        serving ? 130 : item === "butter" ? 117.2 : 127,
        move,
      ) -
      20 * lift}
    {@const size = blend(serving ? 0.65 : 0.59, serving ? 1.06 : 0.89, move)}
    <g transform="translate({x} {y}) scale({size})">
      {#if u > 0 && u < 1}
        <g
          transform="translate({(1 - slideIn + withdraw) * 40} {-(
            1 -
            slideIn +
            withdraw
          ) * 21})"
          opacity={Math.min(slideIn * 3, (1 - withdraw) * 3, 1)}
        >
          {@render fishSlice()}
        </g>
      {/if}
      {#if item === "noodles"}
        {@render mixture()}
      {:else if item === "salmon"}
        {@render fillet()}
      {:else if item === "butter"}
        {@render pats()}
      {:else if u > 0}
        {@render filledPaper(true)}
        {@render steam(1, -22, 0.6 + 0.4 * move)}
      {/if}
    </g>
  {/each}
{/snippet}

{#snippet folding(tuck: boolean)}
  <!-- The front parcel is enlarged; the second one repeats the same operation just behind it. -->
  {#each [1, 0] as i (i)}
    {@const t = part(progress, i * 0.1, 0.9 + i * 0.1)}
    {@const back = tuck ? 1 : ease(t, 0.02, 0.46)}
    {@const front = tuck ? 1 : ease(t, 0.48, 0.96)}
    {@const left = tuck ? ease(t, 0.09, 0.48) : 0}
    {@const right = tuck ? ease(t, 0.48, 0.89) : 0}
    {@const lift = tuck ? ease(t, 0.02, 0.16) - ease(t, 0.85, 0.98) : 0}
    <g
      transform="translate({i ? 249 : 117} {i ? 67 : 131}) scale({i
        ? 0.78
        : 1.34})"
    >
      <ellipse
        cy="12"
        rx={66 - (18 * (left + right)) / 2}
        ry="8"
        fill="#191b1c"
        stroke="none"
      />
      <g transform="translate(0 {-8 * lift})">
        <SalmonParcel {back} {front} {left} {right}
          >{@render filledPaper(false)}</SalmonParcel
        >
      </g>
    </g>
  {/each}
{/snippet}

{#snippet thermometer(t: number)}
  <g transform="translate({29 * (1 - t)} {-38 * (1 - t)})" stroke-width="1.5">
    <path d="M0 0 L27 -34" stroke="#526164" stroke-width="3.5" />
    <path d="M1 -1 L27 -34" stroke="#e1e8df" stroke-width="1.4" />
    <path d="M20 -33 l10 -12 8 9 -11 10Z" fill="#5f7578" />
    <rect x="23" y="-66" width="48" height="34" rx="5" fill="#8ca2a2" />
    <rect x="27" y="-62" width="40" height="26" rx="2" fill="#dce5c9" />
    <g
      fill="#384a41"
      stroke="none"
      text-anchor="middle"
      font-family="system-ui,sans-serif"
      font-weight="700"
    >
      <text x="47" y="-50" font-size="11">{t === 1 ? "63°C" : "––"}</text>
      <text x="47" y="-40" font-size="9">{t === 1 ? "145°F" : ""}</text>
    </g>
  </g>
{/snippet}

{#snippet bake()}
  {@const door = 1 - ease(progress, 0.19, 0.32) + ease(progress, 0.48, 0.6)}
  {@const outside = 1 - ease(progress, 0.02, 0.18) + ease(progress, 0.61, 0.73)}
  {@const cooked = progress >= 0.46}
  {@const tuck = 1 - ease(progress, 0.73, 0.77)}
  {@const front = 1 - ease(progress, 0.77, 0.82)}
  {@const back = 1 - ease(progress, 0.82, 0.87)}
  {@const probe = ease(progress, 0.87, 0.96)}
  <SalmonOven heat={1} {door} bake>
    <g
      transform="translate(160 {110 + 41 * outside}) scale({0.73 +
        0.27 * outside})"
    >
      <path
        d="M-110 -29 H110 l20 53 q2 6 -6 7 H-124 q-8 0 -6 -7Z"
        fill="#78868b"
      />
      <path
        d="M-107 -26 H107 l17 48 H-124Z"
        fill="#acb7b7"
        stroke="#637378"
        stroke-width="1.6"
      />
      {#each portions as i (i)}
        <g transform="translate({i ? 52 : -54} -1) scale(.77)">
          <SalmonParcel
            back={i ? back : 1}
            front={i ? front : 1}
            left={i ? tuck : 1}
            right={i ? tuck : 1}
            baked={cooked}
          >
            {@render filledPaper(cooked)}
          </SalmonParcel>
        </g>
      {/each}
      {#if progress >= 0.87}
        {@render steam(38, -22, 0.55)}
        <g transform="translate(39 -10)" opacity={ease(progress, 0.87, 0.9)}
          >{@render thermometer(probe)}</g
        >
      {/if}
    </g>
  </SalmonOven>
{/snippet}

<g
  stroke="#342d27"
  stroke-width="2.2"
  stroke-linejoin="round"
  stroke-linecap="round"
>
  {#if step === 1}
    <g transform="translate(-10 -4) scale(1.06 1.16)"
      ><SalmonOven heat={ease(progress, 0.09, 0.86)} /></g
    >
  {:else if step === 2 || step === 3}
    <RiceNoodlePrep
      action={step === 2 ? "soak" : "drain"}
      minutes={2}
      {progress}
    />
  {:else if step === 4 || step === 9}
    <SalmonCuttingBoard {step} {progress} />
  {:else if step === 5}
    <SalmonSeasonButter {progress} />
  {:else if step === 6}
    {@render mix()}
  {:else if step === 7}
    {@render transfer("noodles")}
  {:else if step === 8}
    {@render transfer("salmon")}
  {:else if step === 10}
    {@render transfer("butter")}
  {:else if step === 11 || step === 12}
    {@render folding(step === 12)}
  {:else if step === 13}
    {@render bake()}
  {:else if step === 14}
    {@render transfer("serve")}
  {/if}
</g>
