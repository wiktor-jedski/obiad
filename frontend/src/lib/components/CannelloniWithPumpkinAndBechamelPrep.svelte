<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import PumpkinPrep from './RoastedPumpkinWithFetaPrep.svelte';
  import PastaWithMincedMeatAndSpinach from './PastaWithMincedMeatAndSpinach.svelte';
  import { pumpkin, half, pulp, cube } from './RoastedPumpkinWithFetaFood.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { board, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';

  let {step, progress:p}: {step:number;progress:number}=$props();
  const id=$props.id();
  const halves=[89,231];
  const sides=[-1,1];
  const quarters=halves.flatMap((h,hi)=>sides.map((s,si)=>({h,s,i:hi*2+si,x:h+8*s,mid:h+29*s})));
  const rows=[-39,-11,11,40];
  const skins=['M-6 -30 Q-5 -23 -17 -16 Q-32 -2 -17 13 Q-9 19 -5 14 Q-15 0 -7 -12Z','M-6 -30 Q9 -28 18 -13 Q26 2 17 10 Q7 18 -4 15 Q-16 0 -6 -15Z'];
</script>

<defs>
  <g id="{id}-whole">{@render pumpkin()}</g>
  <g id="{id}-half">{@render half()}</g>
  <clipPath id="{id}-notch"><path d="M-60 -66H59V-6H46Q37 -4 30 3Q24 10 34 15L44 19H59V50H-60Z" /></clipPath>
  <clipPath id="{id}-patch"><path d="M59 -6H46Q37 -4 30 3Q24 10 34 15L44 19H59Z" /></clipPath>
  {#each sides as s (s)}<clipPath id="{id}-side{s}"><rect x={s<0?-57:0} y="-68" width="57" height="115" /></clipPath>{/each}
</defs>

{#snippet trimmed()}
  <use href="#{id}-whole" clip-path="url(#{id}-notch)" />
  <path d="M46 -6Q37 -4 30 3Q24 10 34 15L44 19Q35 11 33 8Q34 3 46 -6Z" fill="#ffb84f" stroke="#b45b2a" stroke-width="1.3" />
{/snippet}

{#snippet blemish(t:number)}
  {@const approach=ease(t,.06,.36)}
  {@const slice=ease(t,.36,.63)}
  {@const free=ease(t,.63,.94)}
  {@render board()}
  <g transform="translate(153 115)">
    {#if t<.63}<use href="#{id}-whole" />{:else}{@render trimmed()}
      <g transform="translate({39*free} {22*free}) rotate({48*free} 36 7)"><use href="#{id}-whole" clip-path="url(#{id}-patch)" /></g>
    {/if}
  </g>
  <g opacity={1-ease(t,.72,.95)}><ChefKnife transform="translate({220-29*approach-7*Math.sin(Math.PI*slice)} {67+45*approach+19*slice-18*free}) rotate({-46+16*slice}) scale(.69) translate(48 22)" /></g>
{/snippet}

{#snippet quartering()}
  {@const open=ease(p,.16,.28)}
  {@const t=2*part(p,.28,.56)}
  {@const scoop=4*part(p,.56,.98)}
  {@render board()}
  {#each halves as h,i (h)}
    {@const s=sides[i]}
    {@const apart=ease(t,i+.46,i+.77)}
    {#if open<1}<g transform="translate({160+(h-160)*open} 112) scale({.96-.10*open})" opacity={1-open}><g clip-path="url(#{id}-side{s})">{@render trimmed()}</g></g>{/if}
    {#each sides as sign,j (sign)}
      {@const f=part(scoop-i*2-j)}
      {@const lift=ease(f,.32,.78)}
      {@const x=mix(160,h,open)+8*sign*apart}
      {@const seedX=x+sign*11}
      {@const seedY=111}
      {@const dx=mix(seedX,126+20*(i*2+j),lift)}
      {@const dy=mix(seedY,156+(j%2)*4,lift)-29*Math.sin(Math.PI*lift)}
      <g transform="translate({x} 112) scale(.91)" clip-path="url(#{id}-side{sign})" opacity={open}><use href="#{id}-half" />{#if lift===0}{@render pulp()}{/if}</g>
      {#if scoop>=i*2+j && scoop<i*2+j+1}
        {@const entry=ease(f,.02,.32)}
        <g transform="translate({dx+18*(1-entry)+18*ease(f,.8,.99)} {dy-33*(1-entry)-24*ease(f,.8,.99)}) scale(.8)" opacity={entry*(1-ease(f,.8,1))}>{@render spoon()}</g>
      {/if}
      {#if lift>0}<g transform="translate({dx} {dy}) scale({.91-.28*lift}) translate({-sign*12} 0)"><g clip-path="url(#{id}-side{sign})">{@render pulp()}</g></g>{/if}
    {/each}
  {/each}
  {#if p<.27}
    <g opacity={1-ease(p,.16,.27)}><ChefKnife transform="translate(160 {65+81*ease(p,.03,.16)-55*open}) rotate(-116) scale(.50) translate(48 22)" /></g>
  {:else if p<.56}
    {@const k=Math.min(1,Math.floor(t))}
    {@const f=t-k}
    <g opacity={ease(t,0,.1)-ease(t,1.79,1.99)}><ChefKnife transform="translate({mix(halves[k],halves[1],ease(f,.76,1))} {76+69*(ease(f,.04,.46)-ease(f,.52,.76))}) rotate(-104) scale(.53) translate(48 22)" /></g>
  {/if}
{/snippet}

{#snippet dicing()}
  {@const longs=4*part(p,.025,.5)}
  {@const cross=2*part(p,.51,.96)}
  {@render board()}
  {#each quarters as q (q.i)}
    {@const split=ease(longs,q.i+.50,q.i+.83)}
    {#each [0,1] as col (col)}
      {@const left=(q.s<0?-48:0)+24*col}
      {@const offset=(col?3:-3)*split}
      {@const x=q.x+offset+.91*(left+12)}
      {#each [0,1,2] as r (r)}
        {@const pass=.1+.66*(r===0?284-x:x-35)/249}
        {@const detach=ease(cross,(r===0?0:1)+pass,(r===0?0:1)+pass+.07)}
        {@const dy=(r-1)*6*detach}
        <clipPath id="{id}-cell{q.i}{col}{r}"><rect x={left} y={rows[r]} width="24" height={rows[r+1]-rows[r]} /></clipPath>
        {#if detach<1}
          <g transform="translate({q.x+offset} {112+dy}) scale(.91)" opacity={1-detach}><use href="#{id}-half" clip-path="url(#{id}-cell{q.i}{col}{r})" /></g>
        {/if}
        {#if detach>0}
          <g transform="translate({x} {112+.455*(rows[r]+rows[r+1])+dy}) rotate({(q.i%2*4-2)*detach}) scale(1.13)" opacity={detach}>{@render cube()}</g>
        {/if}
      {/each}
    {/each}
  {/each}
  {#if p<=.5}
    {@const k=Math.min(3,Math.floor(longs))}
    {@const f=longs-k}
    <ChefKnife transform="translate({mix(quarters[k].mid,quarters[Math.min(3,k+1)].mid,ease(f,.78,1))} {78+68*(ease(f,.06,.50)-ease(f,.55,.78))}) rotate(-104) scale(.55) translate(48 22)" />
  {:else if p<.99}
    {@const k=Math.min(1,Math.floor(cross))}
    {@const f=cross-k}
    {@const sweep=part(f,.10,.76)}
    {@const x=k?35+249*sweep:mix(quarters[3].mid,284,ease(f,0,.1))-249*sweep}
    {@const angle=k?-111:mix(-104,-71,ease(f,0,.1))-40*ease(f,.81,1)}
    <g opacity={1-ease(p,.95,.99)}><ChefKnife transform="translate({x} {112+.91*rows[k+1]-18*(1-ease(f,.01,.1))-22*ease(f,.81,1)}) rotate({angle}) scale(.54) translate(48 22)" /></g>
  {/if}
{/snippet}

{#snippet clovePeel(t:number)}
  {@render board()}
  {#each [78,157,236] as x,i (x)}
    {@const f=part(t*3-i)}
    <g transform="translate({x} 124) scale(.90)">
      {@render whole('garlic')}
      {#each skins as d,k (d)}
        {@const curl=ease(f,.08+.36*k,.52+.36*k)}
        <g transform="translate({(k?20:-20)*curl} {-29*curl}) rotate({(k?46:-43)*curl}) scale(1 {1-.38*curl})"><path {d} fill={k?'#d9bdab':'#c6a592'} stroke="#9b7866" stroke-width="1.3" /><path d={k?'M-1 -24Q14 -10 12 4':'M-10 -15Q-22 -1 -14 10'} fill="none" stroke="#f2d8be" stroke-width="1.5" /></g>
      {/each}
      {#if f>0 && f<1}<ChefKnife transform="translate({-9+25*ease(f,0,.68)} {-5-29*ease(f,.16,.86)}) rotate(-39) scale(.52) translate(48 22)" />{/if}
    </g>
  {/each}
{/snippet}

{#if step===1}
  {@const change=ease(p,.40,.48)}
  {#if change<1}<g opacity={1-change}><PumpkinPrep step={2} progress={part(p,0,.40)} /></g>{/if}
  {#if change>0}<g opacity={change}>{@render blemish(part(p,.48,1))}</g>{/if}
{:else if step===2}{@render quartering()}
{:else if step===3}{@render dicing()}
{:else if step===4}<OnionPrep action={p<.34?'peel':'dice'} progress={p<.34?part(p,0,.34):part(p,.34,.98)} />
{:else if step===5}
  {@const change=ease(p,.36,.44)}
  {#if change<1}<g opacity={1-change}>{@render clovePeel(part(p,0,.36))}</g>{/if}
  {#if change>0}<g opacity={change}><PastaWithMincedMeatAndSpinach step={6} progress={part(p,.44,.98)} /></g>{/if}
{/if}
