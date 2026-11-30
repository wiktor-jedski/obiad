<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import { board, ease, part, mix } from "./ZucchiniKitchen.svelte";
  let { step, progress }: { step: number; progress: number } = $props();
  const id = $props.id();
  const cloves = [91, 123, 155, 187, 219];
  const carrotCuts = [96, 108, 120, 132, 144, 156, 168, 180, 192, 204];
  const garlicCuts = cloves.flatMap((x) => [x - 2, x + 7]);
  const isCarrot = $derived(step === 2),
    cuts = $derived(isCarrot ? carrotCuts : garlicCuts);
  const time = $derived(part(progress, 0.035, 0.92) * cuts.length),
    k = $derived(Math.min(cuts.length - 1, Math.floor(time))),
    t = $derived(time - k);
  const down = $derived(ease(t, 0.06, 0.5) - ease(t, 0.57, 0.84)),
    done = $derived(Math.min(cuts.length, Math.floor(time + 0.5)));
  const edge = $derived(done ? cuts[done - 1] : 75),
    x = $derived(
      mix(cuts[k], cuts[Math.min(k + 1, cuts.length - 1)], ease(t, 0.84, 1)),
    );
  const pieces = [0, 1, 2, 3, 4, 5];
</script>

{@render board()}
<clipPath id="{id}-tail"
  ><rect x={edge} y="84" width="188" height="68" /></clipPath
>
{#if isCarrot}
  {#if done < cuts.length}<g clip-path="url(#{id}-tail)">
      <path
        d="M80 128 Q89 123 109 118 Q155 103 199 104 Q216 102 217 118 Q218 131 203 134 Q143 133 106 131 Q89 130 80 128Z"
        fill="#e29142"
        stroke="#a95d31"
      />
      <path
        d="M96 125 Q152 106 199 108 M150 115 l2 6 M181 111 l1 7 M198 129 l4 -5"
        fill="none"
        stroke="#f8b86b"
        stroke-width="2.3"
      />
      <ellipse cx="207" cy="119" rx="8" ry="14" fill="#e88a39" /><ellipse
        cx="208"
        cy="119"
        rx="3.5"
        ry="8"
        fill="#f2a452"
      />
    </g>{/if}
  {#each [...carrotCuts, 216] as cut, i (cut)}
    {#if i < done || done === cuts.length}
      {@const sc = ease(
        time,
        Math.min(i, cuts.length - 1) + 0.5,
        Math.min(i, cuts.length - 1) + 0.85,
      )}{@const r = 4 + i * 0.94}
      <g
        transform="translate({cut -
          6 -
          (i < cuts.length ? (10 - i * 0.65) * sc : -4 * sc)} {127 -
          i * 0.67 +
          (i % 2 === 0 ? 4 : -2) * sc}) rotate({-14 + 21 * sc})"
      >
        <ellipse
          rx={3 + r * 0.38}
          ry={r}
          fill="#e28a3c"
          stroke="#a55d32"
          stroke-width="1.5"
        /><ellipse
          cx="-2"
          rx={r * 0.45}
          ry={r * 0.94}
          fill="#f4a24e"
          stroke-width="1"
        /><ellipse
          cx="-2"
          rx={r * 0.22}
          ry={r * 0.54}
          fill="#e2883a"
          stroke="none"
        />
      </g>
    {/if}
  {/each}
{:else}
  {#each cloves as cx, j (cx)}
    {#if done < j * 2 + 2}<g clip-path="url(#{id}-tail)"
        ><g transform="translate({cx} 131)">
          <path
            d="M-13 0 Q-17 -12 -6 -21 Q1 -26 2 -31 Q14 -23 13 -11 Q12 1 1 4 Q-9 5 -13 0Z"
            fill="#f8eaca"
          /><path
            d="M-8 -2 q1 -10 11 -21"
            fill="none"
            stroke="#c6a985"
            stroke-width="1.5"
          />
        </g></g
      >{/if}
  {/each}
  {#each cuts as c, j (c)}
    {#if j < done}{@const spread = ease(time, j + 0.5, j + 0.9)}
      {#each pieces as n (n)}<path
          d="M-2.8 -1.6 l2.6 -1.8 3.2 1.5 -.2 3.2 -3.4 .6Z"
          transform="translate({c -
            4 +
            ((n % 3) - 1) * 4.7 * spread -
            3 * spread} {114 +
            Math.floor(n / 3) * 8 +
            ((n * 3 + j) % 7) * spread}) rotate({(n * 39 + j * 11) * spread})"
          fill="#f9ebc8"
          stroke="#bb9c78"
          stroke-width=".9"
        />{/each}
    {/if}
  {/each}
{/if}
{#if progress < 0.99}<ChefKnife
    transform={`translate(${x + 5 + 12 * ease(progress, 0.91, 0.99)} ${122 - 36 * (1 - down) - 45 * ease(progress, 0.91, 0.99)}) rotate(-98) scale(.83)`}
  />{/if}
