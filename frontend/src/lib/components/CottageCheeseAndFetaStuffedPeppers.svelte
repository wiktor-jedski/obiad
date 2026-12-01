<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import FetaPrep from './CheeseBurekPrep.svelte';
  import HerbPrep from './CottageCheeseAndFetaStuffedPeppersHerbs.svelte';
  import MixFilling, { herb, mound } from './CottageCheeseAndFetaStuffedPeppersFilling.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { core, pepperHalf, spoon as scoop } from './StuffedPepperFood.svelte';
  import { board, bowl, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { bowl as prepBowl } from './KitchenWok.svelte';
  import { plate } from './PierogiFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const peppers = [[80,73],[184,73],[80,148],[184,148]];
  const halves = peppers.flatMap(([x,y],i) => [-1,1].map((side,h) => ({x,y:y+side*18.6,h,i:2*i+h})));
  const servings = [[-34,-25,-4],[32,-25,4],[-87,0,-6],[-29,0,2],[29,0,-3],[87,0,6],[-34,25,5],[32,25,-5]];
  const garnish = [[-10,-2],[7,-4],[12,2],[-3,3]];
  const cut = $derived(4*part(p,.025,.97));
  const remove = $derived(8*part(p,.015,.97));
  const trips = $derived(8*part(p,.015,.95));
  const serve = $derived(step===7 ? ease(p,.79,.97) : 0);
</script>

{#snippet pepperDrawings()}
  <defs>
    <!-- Preserve the shared pepper wall, rim and ridges, using sweet red flesh instead of green. -->
    <filter id="{id}-red" color-interpolation-filters="sRGB">
      <feColorMatrix type="matrix" values="0 1.53 0 0 .025  0 .81 0 0 -.095  0 .64 0 0 -.095  0 0 0 1 0" />
    </filter>
    <g id="{id}-whole">{@render whole('pepper',1)}</g>
    <g id="{id}-half" filter="url(#{id}-red)">{@render pepperHalf(id)}</g>
    <g id="{id}-core">{@render core()}</g>
    <clipPath id="{id}-no-stem"><rect x="-36" y="-19" width="55" height="39" /></clipPath>
  </defs>
{/snippet}

{#snippet prepBoard()}
  <g transform="translate(160 109) scale(1.055 1.62) translate(-159 -125)">{@render board()}</g>
{/snippet}

{#snippet halving()}
  {@render prepBoard()}
  {#each peppers as loc,i (loc)}
    {@const f = part(cut-i)}
    {@const score = ease(f,.13,.59)}
    {@const blade = 54-102*score}
    {@const open = ease(f,.60,.94)}
    <g transform="translate({loc[0]} {loc[1]})">
      <clipPath id="{id}-rest-{i}"><rect x="-48" y="-38" width={102*(1-score)} height="76" /></clipPath>
      {#if score<1}
        <g transform="scale(.85 .80)"><use href="#{id}-whole" clip-path="url(#{id}-rest-{i})" /></g>
      {/if}
      {#each [-1,1] as side,h (side)}
        <g transform="translate(0 {side*(.6*score+18*open)})">
          {#if score>0 && open<1}
            <clipPath id="{id}-cut-{i}-{h}"><rect x={blade} y={h?0:-38} width={102*score} height="38" /></clipPath>
            <g transform="scale(.85 {.80*(1-open)})"><use href="#{id}-whole" clip-path="url(#{id}-cut-{i}-{h})" /></g>
          {/if}
          {#if open>0}
            <g transform="scale(.80 {.57*open})"><use href="#{id}-half" /><use href="#{id}-core" clip-path={h?`url(#${id}-no-stem)`:undefined} /></g>
          {/if}
        </g>
      {/each}
    </g>
  {/each}
  {#if cut<4}
    {@const n = Math.min(3,Math.floor(cut))}
    {@const f = cut-n}
    {@const x = peppers[n][0]+.85*(54-102*ease(f,.13,.59))}
    {@const y = peppers[n][1]-22*(1-ease(f,0,.13))-24*ease(f,.60,.87)}
    <g opacity={(n?ease(f,0,.10):1)-ease(f,.64,.87)}><ChefKnife transform="translate({x} {y}) scale(.57) translate(48 22)" /></g>
  {/if}
{/snippet}

{#snippet seedRemoval()}
  {@render prepBoard()}
  <g transform="translate(263 106) scale(.51 .62)">{@render bowl()}</g>
  {#each halves as h (h.i)}
    <g transform="translate({h.x} {h.y}) scale(.80 .57)"><use href="#{id}-half" /></g>
  {/each}
  {#each halves as h (h.i)}
    {@const t = part(remove-h.i)}
    {@const take = ease(t,.27,.68)}
    {@const release = ease(t,.68,.81)}
    {@const x = mix(h.x,269+(h.i%4-1.5)*7,take)}
    {@const y = mix(h.y,100+Math.floor(h.i/4)*4,take)-23*Math.sin(Math.PI*take)+6*release}
    {@const size = .8-.36*take}
    {@const angle = ((h.i%4)-1.5)*10*take}
    {#if t>0 && t<1}
      {@const approach = 1-ease(t,0,.27)}
      {@const depart = ease(t,.7,.98)}
      <g transform="translate({x-20*size+11*approach-6*depart} {y+4-27*approach-29*depart-6*release}) rotate({-10*release}) scale(.63)" opacity={ease(t,0,.09)-ease(t,.81,.98)}>{@render scoop()}</g>
    {/if}
    <g transform="translate({x} {y}) rotate({angle}) scale({size} {.57-.18*take})"><use href="#{id}-core" clip-path={h.h?`url(#${id}-no-stem)`:undefined} /></g>
  {/each}
{/snippet}

{#snippet servingDish()}
  <g transform="translate(160 {140-31*serve}) scale({1+.09*serve})">
    <g transform="scale(2.035 2.23)">{@render plate()}</g>
    {#each servings as b,i (b)}
      {@const filling = step===7 ? 1 : ease(trips-i,.54,.73)}
      <g transform="translate({b[0]} {b[1]}) rotate({b[2]}) scale(.49 .382)">
        <use href="#{id}-half" />
        {#if filling>0}<g transform="translate({-8*(1-filling)} -2) scale({.99*Math.sqrt(filling)} {1.15*Math.sqrt(filling)})">{@render mound()}</g>{/if}
      </g>
    {/each}
  </g>
{/snippet}

{#snippet stuffing()}
  {@const n = Math.min(7,Math.floor(trips))}
  {@const t = trips-n}
  {@const pick = ease(t,.025,.17)}
  {@const empty = ease(t,.54,.73)}
  {@const travel = ease(t,.17,.54)-ease(t,.75,.99)}
  {@const remain = 1-(n+pick)/8}
  <g transform="translate(98 51) scale(.66)">
    {@render bowl()}
    {#if remain>0}<g transform="translate(0 -2) scale({1.47*Math.sqrt(remain)} {.99*Math.sqrt(remain)})">{@render mound()}</g>{/if}
  </g>
  {@render servingDish()}
  {#if p<.98}
    {@const x = mix(98,160+servings[n][0]-2,travel)}
    {@const y = mix(49,138+servings[n][1],travel)-16*Math.sin(Math.PI*travel)-7*(1-pick)-16*ease(p,.95,.98)}
    <g transform="translate({x} {y}) rotate({-27*empty*(1-ease(t,.75,.94))}) scale(.74)" opacity={1-ease(p,.95,.98)}>
      {@render spoon()}
      {#if pick>empty}<g transform="translate(0 -3) scale({.48*(pick-empty)} {.68*(pick-empty)})">{@render mound()}</g>{/if}
    </g>
  {/if}
{/snippet}

{#snippet finish()}
  {@const sweep = part(p,.095,.64)}
  {@const exit = ease(p,.72,.83)}
  {@const startX = 64}
  {@const endX = 256}
  {@const lipX = mix(startX,endX,sweep)}
  {@const tip = ease(p,.025,.12)-ease(p,.69,.78)}
  {@const angle = -48*tip}
  {@const rad = angle*Math.PI/180}
  {@render servingDish()}
  {#if exit<1}
    <g transform="translate({lipX+28*exit} {64-37*exit}) rotate({angle}) translate(18 0) scale(.66)" opacity={1-exit}>{@render prepBowl()}</g>
  {/if}
  {#each servings as b,k (b)}
    {#each garnish as bit,j (bit)}
      {@const x = 160+b[0]+bit[0]}
      {@const y = 138+b[1]+bit[1]}
      {@const start = .095+.545*part((x-startX)/(endX-startX)) + .005*(j%2)}
      {@const slide = ease(p,start-.060,start)}
      {@const fall = part(p,start,start+.101)}
      {@const dx = (18+(k%4-1.5)*5)*(1-slide)}
      {@const dy = ((j-1.5)*1.3)*(1-slide)}
      {@const sourceX = lipX+dx*Math.cos(rad)-dy*Math.sin(rad)}
      {@const sourceY = 64+dx*Math.sin(rad)+dy*Math.cos(rad)}
      {@const releaseX = mix(startX,endX,part(start,.095,.64))}
      {@const fx = fall ? mix(releaseX,x,fall) : sourceX}
      {@const fy = fall ? mix(64,y,fall*fall) : sourceY}
      <g transform="translate({160+(fx-160)*(1+.09*serve)} {140-31*serve+(fy-140)*(1+.09*serve)}) rotate({angle*(1-fall)+((j*23+k*15)%91-45)*fall}) scale({(.53+.12*fall)*(1+.09*serve)})">{@render herb(j+k)}</g>
    {/each}
  {/each}
{/snippet}

<g stroke="#493c33" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2 || step===6 || step===7}{@render pepperDrawings()}{/if}
  {#if step===1}{@render halving()}
  {:else if step===2}{@render seedRemoval()}
  {:else if step===3}<HerbPrep progress={p} />
  {:else if step===4}<FetaPrep step={4} progress={p} />
  {:else if step===5}<MixFilling progress={p} />
  {:else if step===6}{@render stuffing()}
  {:else if step===7}{@render finish()}{/if}
</g>
