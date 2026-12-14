<svelte:options namespace="svg" />

<script lang="ts">
  import type { Component, Snippet } from "svelte";
  import ChefKnife from "./ChefKnife.svelte";
  import BoardSlice, { release as drawRelease } from "./BoardSlice.svelte";
  import { whole } from "./BrunLapskausNorwegianBeefVegetableStewFood.svelte";
  import { leek, ring } from "./FishInGreekStyleFood.svelte";
  import { coin } from "./BeefStewFood.svelte";
  import {
    pork,
    belly,
    sausage,
    slice,
    veg,
    type Meat,
  } from "./SnertDutchSplitPeaSoupFood.svelte";
  import { part, mix, ease } from "./ZucchiniKitchen.svelte";
  type Kind = "carrot" | "leek" | "celery" | Meat;
  type Knife = Component<{
    x: number;
    back: number;
    front: number;
    phase: number;
    leave: number;
  }>;
  let {
    kind,
    progress: p,
    move = 0,
    toX = 0,
    toY = 0,
    drawKnife: DrawKnife,
    placement,
    carrier,
  }: {
    kind: Kind;
    progress: number;
    move?: number;
    toX?: number;
    toY?: number;
    drawKnife?: Knife;
    placement?: { x: number; y: number; scale: number };
    carrier?: Snippet;
  } = $props();
  const id = $props.id();
  const widths = {
    carrot: 143,
    leek: 93,
    celery: 128,
    chop: 80,
    belly: 93,
    sausage: 135,
  };
  const counts = {
    carrot: 9,
    leek: 7,
    celery: 7,
    chop: 9,
    belly: 10,
    sausage: 11,
  };
  const w = $derived(widths[kind]),
    n = $derived(counts[kind]);
  const time = $derived((n - 1) * part(p, 0.035, 0.94));
  const k = $derived(Math.min(n - 2, Math.floor(time))),
    f = $derived(time - k);
  const release = $derived(placement ? drawRelease : DrawKnife ? 0.56 : 0.53);
  const done = $derived(k + Number(f >= release));
  const visible = $derived(done === n - 1 ? n : done);
  function center(u: number) {
    return kind === "sausage"
      ? -14 + 24 * ((u - 0.5) * 2) ** 2
      : kind === "celery"
        ? 2 - 6 * u
        : 0;
  }
  function radius(u: number) {
    return kind === "carrot"
      ? 2 + 12 * Math.sqrt(u)
      : kind === "chop"
        ? 7 + 12 * Math.sin(Math.PI * u)
        : kind === "sausage"
          ? 9
          : kind === "belly"
            ? 13
            : kind === "celery"
              ? 6
              : 8;
  }
  const sites = $derived.by(() => {
    if (!placement) return;
    const { x, y, scale } = placement;
    return Array.from({ length: n - 1 }, (_, i) => {
      const u = (i + 1) / n;
      const cy = y + center(u) * scale;
      const r = radius(u) * scale;
      return { x: x + w * u * scale, back: cy - r, front: cy + r };
    });
  });
</script>

{#snippet source()}
  {#if kind === "carrot"}{@render whole("carrot", false)}
  {:else if kind === "leek"}<g transform="translate(48 0)"
      >{@render leek(0.1)}</g
    >
  {:else if kind === "celery"}
    <path
      d="M1 -.5 Q49 0 97 -6 L119 -11 Q124 -14 126 -10 L125 0 Q122 6 115 4 L104 2 Q45 14 2 9Z"
      fill="#a7c77b"
      stroke="#76944f"
      stroke-width="1.5"
    /><path
      d="M4 2 Q61 3 119 -8 M4 7 Q51 8 118 -.6"
      fill="none"
      stroke="#dce6b0"
      stroke-width="1.8"
    />
  {:else if kind === "chop"}<g transform="translate(40 0)"
      >{@render pork(1, false)}</g
    >
  {:else if kind === "belly"}<g transform="translate(47 0)">{@render belly()}</g
    >
  {:else}<g transform="translate(67 0)">{@render sausage()}</g>{/if}
{/snippet}

<g
  transform={placement &&
    `translate(${placement.x} ${placement.y}) scale(${placement.scale})`}
>
  {#if visible < n}
    <clipPath id={id + "-remainder"}
      ><rect
        x={visible ? (w * visible) / n : -2}
        y="-32"
        width={w * (1 - visible / n) + 4}
        height="63"
      /></clipPath
    >
    <g
      data-geometry={placement && p > 0 && p < 1 ? "food" : undefined}
      clip-path={"url(#" + id + "-remainder)"}>{@render source()}</g
    >
  {/if}
  {#each Array(n) as _, j (j)}
    {@const i = carrier ? (j + 3) % n : j}
    {#if carrier && i === 0 && move < 1}{@render carrier()}{/if}
    {#if i < visible}
      {@const u = (i + 0.5) / n}
      {@const opened = ease(
        time,
        Math.min(i, n - 2) + release,
        Math.min(i, n - 2) + 0.83,
      )}
      {@const shift =
        opened *
        (placement || DrawKnife
          ? i === n - 1
            ? 1.5
            : -1.5
          : (i - n + 1) * 1.7)}
      {@const reserve =
        kind === "chop" || (kind === "sausage" && i < 3) ? move : 0}
      {@const x = mix(
        w * u + shift,
        toX + i * (kind === "chop" ? 9 : 15),
        reserve,
      )}
      {@const y =
        mix(
          center(u) + (i % 2 ? 2 : -2) * opened,
          toY + (i % 2 ? 1 : -1) * 3,
          reserve,
        ) -
        17 * Math.sin(Math.PI * reserve)}
      {@const s = radius(u)}
      <g transform="translate({x} {y})">
        {#if kind === "carrot"}<g
            transform="scale({(0.21 + 0.5 * u) * (0.7 + 0.3 * opened)} {s /
              9.6})">{@render coin()}</g
          >
        {:else if kind === "leek"}<g
            transform="scale({0.44 + 0.13 * opened} .84)">{@render ring()}</g
          >
        {:else if kind === "celery"}<g transform="rotate(-8) scale(.77 .9)"
            >{@render veg(0)}</g
          >
        {:else if kind === "sausage"}<g
            transform="rotate(-8) scale({0.37 + 0.2 * opened} .97)"
            >{@render slice(kind, i)}</g
          >
        {:else}<g
            transform="scale({kind === 'belly' ? 0.87 : 0.79} {kind === 'belly'
              ? 1
              : s / 16})">{@render slice(kind, i)}</g
          >{/if}
      </g>
    {/if}
  {/each}
  {#if carrier && move === 1}{@render carrier()}{/if}
</g>
{#if sites}
  {#if p > 0 && p < 0.94}
    <g opacity={ease(p, 0, 0.035)}>
      <BoardSlice site={sites[k]} next={sites[k + 1]} phase={f} />
    </g>
  {/if}
{:else if p > 0 && p < 0.995}
  {@const boundary = (k + 1) / n}
  {@const lift = 1 - ease(f, 0.04, 0.53) + ease(f, 0.63, 0.87)}
  {@const x = w * (boundary + ease(f, 0.87, 1) * (k < n - 2 ? 1 / n : 0))}
  {@const r = radius(boundary)}
  {@const y = center(boundary) + r + 2 - (2 * r + 7) * lift}
  <g opacity={ease(p, 0, 0.035) - ease(p, 0.94, 0.995)}>
    {#if DrawKnife}<g transform="translate({x} {center(boundary)}) scale(.65)"
        ><DrawKnife
          x={0}
          back={-r / 0.65}
          front={r / 0.65}
          phase={f}
          leave={0}
        /></g
      >
    {:else}<ChefKnife
        transform="translate({x} {y}) rotate(-104) scale(.46) translate(48 22)"
      />{/if}
  </g>
{/if}
