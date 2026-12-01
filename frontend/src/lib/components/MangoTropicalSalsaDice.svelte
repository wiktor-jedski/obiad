<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { tomatoFace } from './WarmRoastAsparagusSaladFood.svelte';
  import { mango } from './MangoChowFood.svelte';

  let { progress }: { progress: number } = $props();
  const id = $props.id();
  const centers = [61, 110, 159, 208, 257];
  const xs = [-25, -6, 6, 25];
  const ys = [-25, -5, 6, 25];
  const cells = [0, 1, 2];
  const sweep = $derived(part(progress, .06, .43) * 2);
  const stroke = $derived(part(progress, .47, .95) * 10);
  const cutX = (n: number) => centers[Math.floor(n / 2)] + xs[1 + n % 2];
  // The tip travels through each row in turn. Start opening that seam only once it exits the food.
  const horizontalTip = (t: number) => mix(285, 33, part(t, .15, .81));
  const verticalTip = (t: number) => mix(89, 150, part(t, .08, .58));
</script>

{#snippet produce(i: number)}
  {#if i === 0}
    <!-- The cut face shows the red onion's nested purple and white layers. -->
    <path d="M-20 1 C-21 -10 -11 -17 -2 -19 Q1 -19 3 -22 L6 -20 Q6 -17 12 -14 C23 -9 25 6 16 15 Q5 24 -7 18 Q-20 16 -20 1Z" fill="#914a73" stroke="#653954" stroke-width="1.4"/>
    <path d="M-17 1 C-18 -9 -9 -15 2 -17 Q18 -16 19 -2 C22 10 13 16 3 16 C-8 17 -16 12 -17 1Z" fill="#f2d9e3" stroke="#c1789b" stroke-width="1.5"/>
    <g fill="none" stroke="#bf799e" stroke-width="1.6">
      <path d="M0 -14 C-12 -11 -17 1 -10 8 Q0 19 13 9 C20 1 11 -10 3 -13 M0 -10 C-9 -6 -11 1 -6 7 Q2 14 10 6 C13 1 8 -6 2 -9 M1 -5 Q-7 0 -2 5 Q6 10 6 2Z"/>
    </g>
  {:else if i === 1}
    <!-- A flat, seeded-out wall of red bell pepper, cut side up. -->
    <path d="M-19 -9 Q-16 -19 -8 -15 Q-2 -18 3 -14 Q11 -18 18 -10 Q22 -4 19 6 Q20 16 11 15 Q4 18 -2 14 Q-12 18 -17 11 Q-22 4 -19 -9Z" fill="#d94a35" stroke="#98432f" stroke-width="1.6"/>
    <path d="M-15 -8 Q-12 -14 -7 -11 Q-3 -14 2 -10 Q10 -14 15 -8 L15 4 Q12 11 6 9 Q1 12 -5 9 Q-12 13 -15 6Z" fill="#f17451" stroke="none"/>
    <path d="M-9 -10 Q-6 -6 -7 0 M5 10 Q7 7 11 6" fill="none" stroke="#ffc28a" stroke-width="2.2"/>
  {:else if i === 2}
    <ellipse cy="2" rx="21.4" ry="19.4" fill="#c74a36" stroke="#943b2b" stroke-width="1.3"/>
    <g transform="translate(0 -1) scale(1.38 1.18)">{@render tomatoFace()}</g>
  {:else if i === 3}
    <g transform="rotate(-17) scale(.38 .52)">{@render mango()}</g>
  {:else}
    <!-- Peeled, pitted avocado half, with the hollow facing up. -->
    <path d="M-5 -19 Q1 -24 7 -18 Q10 -15 11 -8 C14 -3 20 1 18 10 C16 22 -6 23 -15 13 C-22 5 -14 -6 -10 -12Z" fill="#86a84f" stroke="#607e3f" stroke-width="1.5"/>
    <path d="M-4 -17 Q2 -22 6 -16 Q8 -13 9 -7 C11 -1 16 2 15 9 C12 18 -4 19 -12 11 C-17 4 -11 -6 -7 -12Z" fill="#d5dc87" stroke="#baca71" stroke-width="1.4"/>
    <path d="M-8 4 Q-4 -7 4 -5 C13 -4 15 8 6 12 Q-6 16 -8 8Z" fill="#aebb62" stroke="#95a356" stroke-width="1.2"/>
    <path d="M-6 8 Q-1 13 5 10 M-5 -11 l3 -4" stroke="#e9e9a1" fill="none" stroke-width="1.5"/>
  {/if}
{/snippet}

{@render board()}
<defs>
  {#each centers as cx, i (cx)}<g id="{id}-food-{i}">{@render produce(i)}</g>{/each}
</defs>
{#each centers as cx, i (cx)}
  {@const exit = .15 + .66 * (285 - cx + 21) / 252}
  {@const upper = ease(sweep, exit, exit + .10)}
  {@const lower = ease(sweep, 1 + exit, 1.1 + exit)}
  <g transform="translate({cx} 119)">
    {#each cells as row (row)}
      {#if row === 0 || (row === 1 ? upper : lower) > 0}
        {@const rowEnd = upper === 0 || (row === 1 && lower === 0) ? 3 : row+1}
        {@const stripY = row === 0 ? -4 * upper : row === 2 ? 4 * lower : 0}
        {@const contact = .08 + .50 * (119 + stripY + ys[rowEnd] - 89) / 61}
        {@const left = ease(stroke, 2*i + contact, 2*i + contact + .20)}
        {@const right = ease(stroke, 2*i + 1 + contact, 2*i + 1 + contact + .20)}
        {#each cells as col (col)}
          {#if col === 0 || (col === 1 ? left : right) > 0}
            {@const colEnd = left === 0 || (col === 1 && right === 0) ? 3 : col+1}
            {@const free = col === 0 ? left : right}
            {@const dx = ((col-1)*3 + ((row+i)%3-1)*2.5)*free}
            {@const dy = stripY + ((col===0 ? 13 : col===1 ? -5 : 6) + (row*7+col*3+i*5)%9-4)*free}
            {@const angle = ((row+col+i)%2 ? 1 : -1)*(18+(row*11+col*7+i*13)%31)*free}
            {@const wall = 1.4*(row===0 ? upper : lower) + 1.9*free}
            {@const cellId = `${id}-cell-${i}-${row}-${col}`}
            <clipPath id={cellId}><rect x={xs[col]} y={ys[row]} width={xs[colEnd]-xs[col]} height={ys[rowEnd]-ys[row]}/></clipPath>
            <g transform="translate({dx} {dy}) rotate({angle} {(xs[col]+xs[colEnd])/2} {(ys[row]+ys[rowEnd])/2})">
              {#if wall>0}<g transform="translate({.26*wall} {wall})" style:filter="brightness(.69)" clip-path="url(#{cellId})"><use href="#{id}-food-{i}"/></g>{/if}
              <g clip-path="url(#{cellId})"><use href="#{id}-food-{i}"/></g>
            </g>
          {/if}
        {/each}
      {/if}
    {/each}
  </g>
{/each}
{#if progress < .45}
  {@const n = Math.min(1, Math.floor(sweep))}
  {@const f = sweep - n}
  {@const reset = ease(f, .82, 1)}
  {@const startY = 119 + ys[n+1]}
  {@const tipX = mix(horizontalTip(f),285,reset)}
  <g opacity={1-ease(progress,.425,.45)}>
    <ChefKnife transform={`translate(${tipX} ${startY-16*(1-ease(f,0,.15))-27*Math.sin(Math.PI*reset)-5*reset}) rotate(${-16-57*ease(tipX,209,279)}) scale(.65) translate(48 22)`}/>
  </g>
{:else if progress < .985}
  {@const n = Math.min(9, Math.floor(stroke))}
  {@const f = stroke - n}
  {@const lift = ease(f,.58,.89)}
  <g opacity={ease(progress,.45,.47)-ease(progress,.95,.985)}>
    <ChefKnife transform={`translate(${mix(cutX(n),cutX(Math.min(n+1,9)),ease(f,.72,1))} ${mix(verticalTip(f),89,lift)}) rotate(-105) scale(.67) translate(48 22)`}/>
  </g>
{/if}
