<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, ease, mix } from './ZucchiniKitchen.svelte';
  import { shower, towel } from './RatatouilleFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const caps = [105, 211];
  const edges = [-38, -23, -12, -1, 10, 21, 36];
  const cutY = 10;
  // The gills run down into a short, off-centre stalk instead of meeting a round cap.
  const outline = 'M8 28 Q3 29 1 26 Q3 16 -1 9 Q-5 5 -17 1 Q-30 -3 -34 -11 Q-39 -19 -33 -23 Q-29 -27 -22 -26 Q-18 -34 -7 -31 Q0 -36 8 -31 Q18 -33 24 -25 Q36 -23 33 -14 Q32 -8 23 -4 Q11 3 10 10 Q10 18 14 24 Q15 27 8 28Z';
  const t = $derived(part(p, .035, .95) * (step === 2 ? 2 : 10));
  const stroke = $derived(Math.min(step === 2 ? 1 : 9, Math.floor(t)));
  const beat = $derived(t - stroke);
  const down = $derived(ease(beat,.07,.55) - ease(beat,.65,.90));
  const shift = $derived(ease(beat,.77,1));
</script>

<defs>
  <clipPath id="{id}-outline"><path d={outline}/></clipPath>
  <clipPath id="{id}-cap"><rect x="-38" y="-36" width="75" height={36+cutY}/></clipPath>
  <clipPath id="{id}-stem"><rect x="-38" y={cutY} width="75" height="22"/></clipPath>
  <g id="{id}-oyster">
    <path d={outline} fill="#dfcfb7" stroke="#735d4e" stroke-width="1.7"/>
    <path d="M-34 -11 Q-39 -19 -33 -23 Q-29 -27 -22 -26 Q-18 -34 -7 -31 Q0 -36 8 -31 Q18 -33 24 -25 Q36 -23 33 -14 Q28 -19 20 -17 Q11 -24 3 -21 Q-8 -25 -15 -19 Q-27 -20 -34 -11Z" fill="#9c887b" stroke="#736456" stroke-width="1.25"/>
    <path d="M-29 -22 q5 -2 9 -1 m5 -4 q5 -3 10 -2 m7 1 q6 -2 10 1" fill="none" stroke="#c0afa0" stroke-width="2"/>
    <g fill="none" stroke="#b19b7e" stroke-width="1.15">
      <path d="M-29 -12 Q-20 -7 -11 -4 T4 10 M-22 -16 Q-10 -10 -3 -3 T5 10 M-14 -17 Q-4 -11 1 -2 T6 10 M-6 -19 Q2 -10 4 -2 T7 10 M3 -19 Q8 -8 8 0 M12 -18 Q12 -10 9 -4 M20 -15 Q14 -10 11 -4 M28 -13 Q18 -9 14 -5 M5 13 q1 7 0 11 M8 16 l2 8"/>
    </g>
    <path d="M3 26 q4 -2 9 -1" stroke="#b29778" fill="none" stroke-width="1.4"/>
  </g>
  {#each edges.slice(0,-1) as left,i (left)}
    <clipPath id="{id}-strip-{i}"><rect x={left} y="-36" width={edges[i+1]-left} height={36+cutY}/></clipPath>
  {/each}
</defs>

{#snippet cap()}
  <g clip-path="url(#{id}-cap)"><use href="#{id}-oyster"/></g>
  <path d="M-.5 9.7 Q4.5 10.8 10.3 9.7" stroke="#a88b6d" stroke-width="1.15" fill="none"/>
{/snippet}

{#if step === 1}
  {@const rinse = ease(p,.04,.14) - ease(p,.38,.46)}
  {@const move = ease(p,.45,.65)}
  {@const pat = ease(p,.66,.76) - ease(p,.80,.85) + ease(p,.85,.90) - ease(p,.92,.99)}
  {@const wet = ease(p,.12,.33)*(1-ease(p,.75,.91))}
  {@const sway = 8*Math.sin(2*Math.PI*part(p,.06,.42))}
  <g transform="translate(-5 39) scale(.64 .71)">{@render basin()}</g>
  <g transform="translate({94+sway} 117) scale(.88)">{@render colander()}</g>
  <g transform="translate(230 141) scale(1.13 .96)">{@render towel(0)}</g>
  {#each caps as cx,i (cx)}
    <g transform="translate({mix(77+i*32+sway,203+i*54,move)} {mix(107+i*4,123+i*4,move)-29*Math.sin(Math.PI*move)}) rotate({(i?12:-12)*(1-.55*move)}) scale({.72+.05*move})">
      <use href="#{id}-oyster"/>
      <g fill="#a8d1d2" stroke="#749da3" stroke-width="1" opacity={wet}><path d="M-17 -23q-4 5 -1 6q5 1 1 -6Z M3 -12q-4 5 -1 6q5 1 1 -6Z M14 -24q-3 4 -.6 5q4 1 .6 -5Z"/></g>
    </g>
  {/each}
  {@render shower(96,34,52*ease(p,.04,.14),rinse)}
  {#if rinse>0}
    {#each [-21,-7,11,26] as dx (dx)}
      {@const f=(p*7+(dx+27)*.11)%1}
      <path d="M{94+sway+dx} {145+19*f}l-.7 3" fill="none" stroke="#94c2c6" stroke-width="2.3" opacity={rinse*(1-f)}/>
    {/each}
  {/if}
  {#if p>.58}
    <g transform="translate({229+11*(1-pat)} {76+41*pat-14*ease(p,.93,1)}) rotate({-4+4*pat}) scale(.96 {.94-.13*pat})" opacity={ease(p,.58,.67)-ease(p,.93,1)}>{@render towel(ease(p,.74,.92))}</g>
  {/if}
{:else if step === 2}
  {@render board()}
  {#each caps as x,i (x)}
    {@const cut=t-i>=.55}
    {@const separate=ease(t-i,.55,.88)}
    <g transform="translate({x} 122) scale(1.07)">
      {#if !cut}<use href="#{id}-oyster"/>
      {:else}
        {@render cap()}
        <g transform="translate({5*separate} {10*separate}) rotate({13*separate} 4 10)">
          <g clip-path="url(#{id}-stem)"><use href="#{id}-oyster"/></g>
          <path d="M0 10.4 Q5 8.5 10 10.3" stroke="#ad9174" stroke-width="1.4" fill="none"/>
        </g>
      {/if}
    </g>
  {/each}
  <g opacity={1-ease(p,.95,1)}>
    <ChefKnife transform={`translate(${mix(caps[stroke],caps[Math.min(1,stroke+1)],shift)+5} ${102+33*down}) rotate(-4) scale(.73)`}/>
  </g>
{:else if step === 3}
  {@render board()}
  {#each caps as x,c (x)}
    {@const count=Math.min(5,Math.max(0,Math.floor(t-c*5+.45)))}
    <g transform="translate({x} 122) scale(1.07)">
      {#each edges.slice(0,-1) as left,i (left)}
        {#if i<count || (count===5 && i===5)}
          {@const offset=i===5?2.3*ease(t-c*5-4,.55,.87):-3.6*(count-i-1+ease(t-c*5-count+1,.55,.87))}
          <g transform="translate({offset} 0)" clip-path="url(#{id}-strip-{i})">
            {@render cap()}
            <g clip-path="url(#{id}-outline)"><path d="M{edges[i+1]-.65} -34V10 M{left+.55} -34V10" fill="none" stroke="#b89b78" stroke-width="1.2"/></g>
          </g>
        {/if}
      {/each}
      {#if count<5}
        <clipPath id="{id}-rest-{c}"><rect x={edges[count]} y="-36" width={37-edges[count]} height="47"/></clipPath>
        <g clip-path="url(#{id}-rest-{c})">{@render cap()}</g>
      {/if}
    </g>
  {/each}
  {@const here=caps[Math.floor(stroke/5)]+1.07*edges[stroke%5+1]}
  {@const next=Math.min(9,stroke+1)}
  {@const there=caps[Math.floor(next/5)]+1.07*edges[next%5+1]}
  <g opacity={1-ease(p,.95,1)}><ChefKnife transform={`translate(${mix(here,there,shift)} ${82+52*down}) rotate(-106) scale(.60) translate(48 22)`}/></g>
{/if}
