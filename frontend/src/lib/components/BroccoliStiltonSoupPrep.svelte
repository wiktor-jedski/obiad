<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import BranchPrep from './BroccoliCreamSoupPrep.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { potato } from './PierogiFood.svelte';
  import { chunk } from './BrunLapskausNorwegianBeefVegetableStewFood.svelte';
  import { floret } from './TofuStirFryFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const rows=[-25,-7,8,25], cols=[-37,-17,0,17,37];
  const stalk='M-44 -20 L-35 -19 Q-19 -9 -6 -11 Q15 -14 48 -12 Q53 -4 49 12 Q22 15 -5 11 Q-19 9 -34 21 L-44 19 L-40 12 L-23 2 Q-32 4 -52 5 L-56 -2 L-51 -6 L-31 -5 L-46 -14Z';
  const edges=[-58,-35,-16,4,26,54];
  const crowns=[[-117,28,-12,.80],[-102,-10,-3,.94],[-57,-18,6,1.03]];
</script>

{#if step===4}
  <!-- Keep the crown-cutting scene's clip path mounted across the loop reset. -->
  <g display={p<.47?undefined:'none'}>
    <BranchPrep step={2} progress={part(p,.015,.47)}/>
  </g>
{/if}

{#if step===3}
  {@const lengthwise=2*part(p,.035,.37)}
  {@const cross=3*part(p,.40,.94)}
  {@render board()}
  <g transform="translate(157 117) scale(1.38)">
    <defs><g id="{id}-potato">{@render potato(true)}</g></defs>
    {#each rows.slice(0,-1) as y,r (y)}
      {@const dy=(r>=1?4*ease(lengthwise,.73,.96):0)+(r===2?4*ease(lengthwise,1.73,1.96):0)}
      {@const bottom=rows[r+1]}
      {@const contact=.08+.64*(bottom+dy+30)/66}
      {@const passed=Math.min(3,Math.max(0,Math.floor(cross+1-contact)))}
      {@const loose=passed===3?4:passed}
      {#if loose<4}
        <clipPath id="{id}-row{r}"><rect x={cols[loose]} {y} width={37-cols[loose]} height={bottom-y}/></clipPath>
        <g transform="translate(0 {dy})"><use href="#{id}-potato" clip-path="url(#{id}-row{r})"/></g>
      {/if}
      {#each cols.slice(0,loose) as x,c (x)}
        {@const split=ease(cross,Math.min(c,2)+contact,Math.min(c,2)+contact+.16)}
        {@const cx=(x+cols[c+1])/2}
        {@const cy=(y+bottom)/2}
        {@const scale=(c===0 || c===3) && r!==1?.63:.77}
        <g transform="translate({cx+(c-1.5)*7*split} {cy+dy+(r-1)*3*split}) rotate({(c-r)*3*split})">
          {#if split<1}
            <clipPath id="{id}-die{r}{c}"><rect {x} {y} width={cols[c+1]-x} height={bottom-y}/></clipPath>
            <g opacity={1-split} transform="translate({-cx} {-cy})"><use href="#{id}-potato" clip-path="url(#{id}-die{r}{c})"/></g>
          {/if}
          <g opacity={split} transform="scale({scale})">{@render chunk('potato',r*4+c)}</g>
        </g>
      {/each}
    {/each}
    {#if p<.39}
      {@const j=Math.min(1,Math.floor(lengthwise))}
      {@const f=lengthwise-j}
      {@const pull=part(f,.08,.73)-ease(f,.77,1)}
      <g opacity={1-ease(p,.37,.39)}><ChefKnife transform="translate({mix(38,-38,pull)} {rows[j+1]+j*4-12*(1-ease(f,.01,.08)+ease(f,.77,1))}) scale(.53) translate(48 22)"/></g>
    {:else if p<.98}
      {@const j=Math.min(2,Math.floor(cross))}
      {@const f=cross-j}
      <g opacity={ease(p,.39,.40)-ease(p,.94,.98)}><ChefKnife transform="translate({mix(cols[j+1],cols[Math.min(3,j+2)],ease(f,.82,1))} {mix(-30,36,part(f,.08,.72)-ease(f,.75,.98))}) rotate(-104) scale(.38) translate(48 22)"/></g>
    {/if}
  </g>
{:else if p>=.47}
  {@const time=4*part(p,.49,.95)}
  {@const k=Math.min(3,Math.floor(time))}
  {@const f=time-k}
  {@const released=k+Number(f>=.56)}
  {@render board()}
  <g transform="translate(186 120)">
    <clipPath id="{id}-neck"><rect x="-24" y="-26" width="48" height="35"/></clipPath>
    {#each crowns as b (b)}<g transform="translate({b[0]} {b[1]}) rotate({b[2]}) scale({b[3]}) translate(0 -9)"><g clip-path="url(#{id}-neck)">{@render floret()}</g></g>{/each}
    <defs><g id="{id}-stalk">
      <path d={stalk} fill="#91b467" stroke="#57794a" stroke-width="1.7"/>
      <path d="M-36 -14 Q-11 0 7 -5 Q27 -8 44 -6 M-47 -1 Q-30 -1 -20 1 M-35 15 Q-16 4 3 6 Q25 9 44 6" fill="none" stroke="#b8cd86" stroke-width="2.3"/>
      <path d="M-15 -4 Q13 -1 33 -4 M3 9 L19 10" fill="none" stroke="#789d55" stroke-width="1.3"/>
      <path d="M48 -12 Q42 -11 43 2 Q43 11 49 12 Q54 0 48 -12Z" fill="#d5e0ab" stroke="#8ca96b" stroke-width="1.3"/>
    </g></defs>
    {#if released<4}
      <clipPath id="{id}-remainder"><rect x="-58" y="-24" width={edges[5-released]+58} height="50"/></clipPath>
      <use href="#{id}-stalk" clip-path="url(#{id}-remainder)"/>
    {/if}
    {#each edges.slice(0,-1) as left,i (left)}
      {@const cut=Math.min(3,4-i)}
      {#if time>=cut+.56}
        {@const apart=ease(time,cut+.56,cut+.88)}
        <clipPath id="{id}-stalk{i}"><rect x={left} y="-24" width={edges[i+1]-left} height="50"/></clipPath>
        <g transform="translate({(6+8*i)*apart} {(i%2?7:13)*apart})"><use href="#{id}-stalk" clip-path="url(#{id}-stalk{i})"/>
          {#if i>0}<path d="M{left+1} -9 q4 8 0 18" fill="none" stroke="#dae4ae" stroke-width={2.7*apart}/>{/if}
        </g>
      {/if}
    {/each}
    {#if p<.98}
      {@const x=mix(edges[4-k],edges[Math.max(1,3-k)],ease(f,.79,1))}
      {@const y=mix(-22,18,ease(f,.07,.56)-ease(f,.60,.82))}
      <g opacity={ease(p,.47,.49)-ease(p,.95,.98)}><ChefKnife transform="translate({x} {y}) rotate(-102) scale(.65) translate(48 22)"/></g>
    {/if}
  </g>
{/if}
