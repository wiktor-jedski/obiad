<svelte:options namespace="svg" />

<script module lang="ts">
  import { ease, mix, part } from "./ZucchiniKitchen.svelte";

  export { napa, vegetable, filling, packedJar };
  const layers = [0, 1, 2, 3, 4];
  const fans = [-27, -16, -5, 6, 16];
  const greens = ["#9bae62", "#c4ce78", "#d2d782", "#b7c86d", "#88a859"];
  const lobes = [
    2, 3, 4, 5, 6.5, 7, 9.5, 8, 11, 9.5, 12, 9, 10.5, 8, 8.5, 4.5, 0,
  ];
  const samples = lobes.map((_, i) => i / (lobes.length - 1));
  const sprinkles = Array.from({ length: 44 }, (_, i) => {
    const r = Math.sqrt((i + 0.5) / 44);
    return {
      x: 57 * r * Math.cos(i * 2.4),
      y: 12 * r * Math.sin(i * 2.4),
      angle: ((i * 43) % 120) - 60,
    };
  });

  // Keep the rib length fixed as the distal leaf folds around the bundle.
  function leafPoint(
    s: number,
    side: number,
    bend: number,
    fan: number,
    layer: number,
  ) {
    const length = 111 + (layer === 3 || layer === 4 ? 9 : -layer * 3);
    const start = 0.28 + layer * 0.013,
      arc = 0.42;
    const u = Math.min(arc, Math.max(0, s - start));
    const a = (bend * u) / arc;
    const distal = Math.max(0, s - start - arc);
    const x =
      length *
      (Math.min(s, start) +
        (Math.abs(bend) < 0.001 ? u : (arc * Math.sin(a)) / bend) +
        distal * Math.cos(a));
    const y =
      length *
      ((Math.abs(bend) < 0.001 ? 0 : (arc * (Math.cos(a) - 1)) / bend) -
        distal * Math.sin(a));
    const dx = x + side * Math.sin(a),
      dy = y + side * Math.cos(a) + 1.8 * (layer - 2);
    const f = (fan * Math.PI) / 180;
    return `${(dx * Math.cos(f) - dy * Math.sin(f)).toFixed(2)},${(dx * Math.sin(f) + dy * Math.cos(f)).toFixed(2)}`;
  }
  function leafGeometry(bend: number, fan: number, layer: number) {
    const at = (s: number, w = 0) => leafPoint(s, w, bend, fan, layer);
    const band = (width: (s: number, i: number) => number) => {
      const top = samples.map((s, i) => at(s, -width(s, i)));
      const bottom = samples.map((s, i) => at(s, width(s, i))).reverse();
      return `M${top.join(" L")} L${bottom.join(" L")}Z`;
    };
    const veins = [5, 8, 11, 13]
      .map(
        (i) =>
          `M${at(samples[i])} Q${at(samples[i + 1], -3)} ${at(samples[i + 2], -lobes[i + 2] * 0.76)} M${at(samples[i] - 0.02)} Q${at(samples[i + 1], 3)} ${at(samples[i + 1] + 0.02, lobes[i + 1] * 0.8)}`,
      )
      .join(" ");
    const paste = [3, 5, 8, 10, 12, 14]
      .map((i) => at(samples[i], -lobes[i] * 0.58))
      .join(" L");
    return {
      blade: band((_, i) => lobes[i]),
      rib: band((s) => 2.6 * (1 - s) ** 1.25),
      veins,
      paste,
      carrot: `M${at(0.38, -1)} Q${at(0.5, -4)} ${at(0.61, -2)}`,
      scallion: `M${at(0.73, -4)} L${at(0.83, -5)}`,
    };
  }
</script>

{#snippet napa(soft = 0, spread = 0, seasoned = 0, fold = 0, wrap = 0)}
  {#each layers as layer (layer)}
    {@const closing =
      layer < 3
        ? fold
        : ease(wrap, layer === 3 ? 0 : 0.46, layer === 3 ? 0.55 : 1)}
    {@const bend = mix(-0.26 * soft, 2.85 + 0.09 * layer, closing)}
    {@const fan = fans[layer] * (0.28 + 0.72 * spread) * (1 - 0.84 * closing)}
    {@const shape = leafGeometry(bend, fan, layer)}
    {@const stain = part(seasoned * 5 - layer)}
    <path
      d={shape.blade}
      fill={greens[layer]}
      stroke="#526a39"
      stroke-width="1.25"
    />
    <path d={shape.veins} fill="none" stroke="#d5e19a" stroke-width="1.15" />
    <path d={shape.rib} fill="#f5ebc3" stroke="#adbb83" stroke-width=".65" />
    {#if stain > 0}
      <g opacity={stain}>
        <path
          d={shape.paste}
          fill="none"
          stroke="#b3482a"
          stroke-width="5.1"
          stroke-dasharray="18 2 11 1"
        />
        <path
          d={shape.carrot}
          fill="none"
          stroke="#f29843"
          stroke-width="2.5"
        />
        <path
          d={shape.scallion}
          fill="none"
          stroke="#476b3c"
          stroke-width="2.9"
        />
      </g>
    {/if}
  {/each}
  {#each [0, 1] as side (side)}
    {@const tuck = side ? ease(wrap, 0.72, 0.99) : ease(wrap, 0.27, 0.54)}
    {#if tuck > 0}
      <!-- As each outer leaf comes around, its broad face covers the edge-on filling. -->
      <g transform="translate({side ? 34 : 6} 1) scale({side ? -1 : 1} 1)">
        <path
          d="M0 2 Q{1 + 8 * tuck} {-18 * tuck} {5 + 23 * tuck} {-34 *
            tuck} q{6 * tuck} {-4 * tuck} {8 * tuck} {-1 * tuck} l{5 *
            tuck} {-2 * tuck} q{4 * tuck} {4 * tuck} {8 * tuck} {2 *
            tuck} Q{21 + 9 * tuck} {-15 * tuck} 12 4Z"
          fill={side ? "#b1bb6a" : "#93a858"}
          stroke="#647944"
          stroke-width="1.25"
        />
        <path
          d="M5 1 Q{9 + 7 * tuck} {-14 * tuck} {7 + 30 * tuck} {-32 * tuck}"
          fill="none"
          stroke="#e2daa0"
          stroke-width="2.6"
        />
        <path
          d="M8 3 Q{15 + 8 * tuck} {-11 * tuck} {13 + 19 * tuck} {-24 * tuck}"
          fill="none"
          stroke="#ba5c34"
          stroke-width="1.7"
          stroke-dasharray="6 3"
        />
      </g>
    {/if}
  {/each}
  <path
    d="M-2 -6 Q2 -7 5 -5 L8 6 Q4 9 0 7Z"
    fill="#e6dfaa"
    stroke="#999a6a"
    stroke-width="1.2"
  />
{/snippet}

{#snippet vegetable(kind: number, coated = 0)}
  {#if kind === 0}
    <path
      d="M-13 3 Q-3 -8 12 -3 Q-1 -3 -12 5Z"
      fill={coated > 0.6 ? "#dfab79" : "#f5e8cb"}
      stroke="#aa9468"
      stroke-width=".85"
    />
  {:else if kind === 1 || kind === 2}
    <path
      d="M-13 0 L12 -2 l.6 2.4 L-12 2.4Z"
      fill={kind === 1 ? "#ef9040" : coated > 0.6 ? "#e5b27b" : "#e8ecd2"}
      stroke={kind === 1 ? "#b7652f" : "#a2a27c"}
      stroke-width=".7"
    />
  {:else}
    <path
      d="M-7 -2.7 Q-1 -3.2 7 -2 l.2 4.3 Q1 3.2 -7 2Z"
      fill="#659453"
      stroke="#3b633d"
      stroke-width=".9"
    />
    <ellipse
      cx="-7"
      cy="-.2"
      rx="1.8"
      ry="2.4"
      fill="#98b77a"
      stroke="#4f7445"
      stroke-width=".9"
    />
  {/if}
{/snippet}

{#snippet filling(greens = 0, turn = 0, coat = 1)}
  <ellipse rx="63" ry="14" fill="#a83c25" stroke="#863b27" stroke-width="1.2" />
  {#each sprinkles as site, i (site)}
    <g
      transform="translate({site.x * Math.cos(turn) -
        3.6 * site.y * Math.sin(turn)} {site.y * Math.cos(turn) +
        site.x * 0.25 * Math.sin(turn)}) rotate({site.angle +
        6 * Math.sin(turn)})"
    >
      {#if greens > i / sprinkles.length && i % 4 !== 0}
        <g transform="scale(.7)"
          >{@render vegetable((i + Math.floor(i / 4)) % 4, coat)}</g
        >
      {:else}
        <path
          d="M-2 -1 l3 -.4 1.4 2 -3.4 .3Z"
          fill={i % 3 ? "#d76638" : "#762c21"}
          stroke="none"
        />
      {/if}
    </g>
  {/each}
{/snippet}

{#snippet packedJar(bundleId: string, count: number, lid: number, juice = 0)}
  <!-- Glass lunch box: the bundles are visible through the straight front wall. -->
  <path
    d="M-61 -37 L-50 -47 H55 L62 -37 L58 28 Q58 36 49 37 H-46 Q-56 37 -57 28Z"
    fill="#aac6b9"
    stroke="#57776f"
  />
  <path d="M-59 -36 L-49 -44 H53 L59 -36Z" fill="#d4e4cb" stroke="#7c9a8b" />
  {#each [0, 1, 2, 3] as i (i)}
    {@const d = ease(count, i, i + 1)}
    {#if d > 0}
      <g
        transform="translate({(i % 2 ? 10 : -44) + 12 * (1 - d)} {(i < 2
          ? 19
          : -8) -
          96 * (1 - d)}) rotate({i % 2 ? -5 : 6}) scale(.69)"
        ><use href={"#" + bundleId} /></g
      >
    {/if}
  {/each}
  {#if juice > 0}<path
      d="M-56 {32 - 17 * juice} Q-35 {28 - 17 * juice} -1 {31 -
        17 * juice} T57 {29 -
        17 * juice} L55 28 Q54 34 47 34 H-46 Q-54 34 -56 28Z"
      fill="#c56336"
      opacity=".77"
      stroke="#ad5936"
      stroke-width="1.3"
    />{/if}
  <path
    d="M-60 -36 L-56 29 Q-55 36 -46 36 H49 Q57 36 58 28 L61 -36 M-60 -35 H61"
    fill="none"
    stroke="#658a82"
    stroke-width="2.2"
  />
  <path
    d="M-51 -26 l2 34 m94 17 4 -8"
    fill="none"
    stroke="#e8f4e3"
    stroke-width="2.6"
  />
  {#if lid >= 0}
    <g
      transform="translate({40 * (1 - lid)} {-134 * (1 - lid)}) rotate({12 *
        (1 - lid)})"
    >
      <path
        d="M-65 -37 L-52 -49 H54 L65 -39 V-33 H-65Z"
        fill="#719d98"
        stroke="#456b68"
      />
      <path
        d="M-62 -38 L-51 -46 H53 L61 -39Z"
        fill="#a3c4b8"
        stroke="#67948c"
        stroke-width="1.2"
      />
      <path
        d="M-46 -36 h21 v7 h-21Z M27 -36 h20 v7 H27Z"
        fill="#c4d9ce"
        stroke="#688880"
        stroke-width="1.5"
      />
    </g>
  {/if}
{/snippet}
