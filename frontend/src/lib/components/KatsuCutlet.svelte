<svelte:options namespace="svg" />

<script module lang="ts">
  const flakes = Array.from({ length: 148 }, (_, i) => ({
    i,
    x: 96 + ((i * 71) % 113),
    y: 91 + ((i * 37) % 62),
    a: i * 47,
  }));
</script>

<script lang="ts">
  import ChickenBreast, { breastOutline } from "./ChickenBreast.svelte";
  import { part } from "./ZucchiniKitchen.svelte";
  let {
    coating = 0,
    gold = 0,
    season = 0,
  }: { coating?: number; gold?: number; season?: number } = $props();
  const id = $props.id();
</script>

<g transform="translate(-153 -122)">
  <ChickenBreast />
  <clipPath {id}><path d={breastOutline} /></clipPath>
  {#if season > 0}<g clip-path="url(#{id})" opacity={season} stroke="none"
      >{#each flakes as f (f.i)}{#if f.i % 4 === 0}<circle
            cx={f.x}
            cy={f.y}
            r="1.35"
            fill={f.i % 8 === 0 ? "#554335" : "#fff4d8"}
          />{/if}{/each}</g
    >{/if}
  {#if coating > 0}<g opacity={part(coating)}
      ><path
        d={breastOutline}
        fill="#f2e7ca"
        fill-opacity=".91"
        stroke="#bd9f7c"
      />
      <g clip-path="url(#{id})" fill="#d5c2a0" stroke="none"
        >{#each flakes as f (f.i)}{#if f.i % 3 === 0}<ellipse
              cx={f.x}
              cy={f.y}
              rx="2.3"
              ry="1"
            />{/if}{/each}</g
      ></g
    >{/if}
  {#if coating > 1}<g opacity={part(coating, 1, 2)}
      ><path
        d={breastOutline}
        fill="#e4ac47"
        fill-opacity=".86"
        stroke="#b58e44"
      /><path
        d="M106 119 q8 -17 29 -20 M144 144 q25 1 39 -5"
        fill="none"
        stroke="#ffdf8a"
        stroke-width="2.2"
      /></g
    >{/if}
  {#if coating > 2}<g opacity={part(coating, 2, 3)}
      ><path d={breastOutline} fill="#e8c585" stroke="#af8d56" /><path
        d={breastOutline}
        fill="#a65922"
        opacity={gold}
        stroke="#84512d"
      />
      <g clip-path="url(#{id})" stroke-width=".6"
        >{#each flakes as f (f.i)}<path
            transform="translate({f.x} {f.y}) rotate({f.a})"
            d="M-2.6 -.8 l2.8 -1.1 2.5 1.4 -1 1.5 -3.3 .4Z"
            fill={f.i % 3 === 0
              ? "#f4d28a"
              : f.i % 3 === 1
                ? "#c89349"
                : "#e9ad5b"}
            stroke="#b87f42"
          />{/each}</g
      ></g
    >{/if}
</g>
