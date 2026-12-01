<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { pieces, masala, morsel, cilantro, herbs } from './BengaliChickenCurryWithPotatoesFood.svelte';

  let {progress:p}: {progress:number}=$props();
  const scoops=[
    {ids:[10,15,11],source:[99,129],lip:-25,land:[[-46,-3],[-30,-1],[-18,-8]]},
    {ids:[18,19,14],source:[182,134],lip:24,land:[[14,-7],[36,-3],[22,4]]},
    {ids:[2,3,8],source:[180,108],lip:0,land:[[-4,-3],[2,5],[-14,4]]},
  ];
  const set=ease;
  const pullBack=$derived(set(p,0,.15));
  const present=$derived(set(p,.87,.99));
  const panSize=$derived(mix(1,.62,pullBack));
  const panX=$derived(mix(146,85,pullBack)-220*present);
  const panY=$derived(mix(120,106,pullBack));
  const bowlX=$derived(mix(400,220,pullBack)-60*present);
  const bowlY=$derived(mix(132,124,present));
  const bowlSize=$derived(mix(.92,1.40,present));
  const clock=$derived(3*part(p,.15,.87));
  const k=$derived(Math.min(2,Math.floor(clock)));
  const f=$derived(clock-k);
  const scooped=$derived(set(f,.16,.28));
  const carry=$derived(set(f,.28,.57));
  const tipped=$derived(set(f,.57,.69)-set(f,.76,.84));
  const back=$derived(set(f,.84,1));
  const dip=$derived(set(f,.04,.16));
  const pour=$derived(part(f,.625,.78));
  const near=(s:number[])=>[panX+(s[0]-146)*panSize,panY+(s[1]-120)*panSize];
  const source=$derived(near(scoops[k].source));
  const next=$derived(near(scoops[Math.min(k+1,2)].source));
  const scale=$derived(.93+.12*carry);
  const angle=$derived(43*tipped);
  const lipX=$derived(mix(mix(source[0]+13*.93,bowlX+scoops[k].lip*bowlSize,carry),k===2?310:next[0]+13*.93,back));
  const lipY=$derived(mix(mix(source[1]-22*(1-dip),bowlY-27,carry)-23*Math.sin(carry*Math.PI),k===2?26:next[1]-22,back));
  const delivered=(n:number)=>ease(clock-n,.66,.80);
  const servings=$derived(delivered(0)+delivered(1)+delivered(2));
</script>

<!-- Shrink the same skillet to make room for a deep serving bowl. The selected
     morsels physically gather in the ladle and leave the skillet with it. -->
<g transform="translate({panX} {panY}) scale({panSize}) translate(-146 -120)">
  {@render burner(146,169,.49*(1-pullBack))}<Skillet />
  <g transform="translate(146 120) scale({1-.023*servings} {1-.04*servings})">{@render masala(1,1,1)}</g>
  {#each pieces as s (s.i)}
    {@const n=scoops.findIndex(v=>v.ids.includes(s.i))}
    {#if n<0 || clock<n+.16}
      <g transform="translate({s.x} {s.y}) rotate({s.potato?-s.angle:s.angle}) scale({s.potato?-s.size:s.size} {s.size})">{@render morsel(s.potato,1,.48)}</g>
    {/if}
  {/each}
  {#each herbs as s (s.i)}
    {#if s.i>=9 || clock<Math.floor(s.i/3)+.21}<g transform="translate({146+s.x*80} {118+s.y*22}) rotate({s.angle}) scale(.94)">{@render cilantro(s.i,1)}</g>{/if}
  {/each}
  {@render steam(141,94,p)}
</g>

<g transform="translate({bowlX} {bowlY}) scale({bowlSize})">
  {@render bowl()}
  {#each scoops as batch,n (batch)}
    {@const fill=delivered(n)}
    {#if fill>0}<ellipse cx={batch.lip} cy="-1" rx={19*Math.sqrt(fill)} ry={6*Math.sqrt(fill)} fill="#a64c28" stroke="none" />{/if}
  {/each}
  {#if servings>0}
    <g transform="translate({-25*(1-ease(servings,.7,2.7))} -.6) scale({.675*Math.sqrt(servings/3)} {.44*Math.sqrt(servings/3)})">{@render masala(1,1,1)}</g>
  {/if}
  {#each scoops as batch,n (batch)}
    {#if clock>=n+.81}
      {#each batch.ids as id,j (id)}
        <g transform="translate({batch.land[j][0]} {batch.land[j][1]}) rotate({pieces[id].angle}) scale({pieces[id].size*.86})">{@render morsel(pieces[id].potato,1,.48)}</g>
        <g transform="translate({batch.land[j][0]+2} {batch.land[j][1]-3}) scale(.65)">{@render cilantro(id,1)}</g>
      {/each}
    {/if}
  {/each}
</g>

{#if p>=.15 && clock<3}
  {@const load=scooped*(1-pour)}
  {@const rad=angle*Math.PI/180}
  {@const flow=ease(f,.61,.66)-ease(f,.75,.80)}
  {#if flow>0}<path d="M{lipX} {lipY} Q{lipX+4} {lipY+10} {lipX} {mix(lipY,bowlY-1,ease(f,.61,.66))}" stroke="#b4592b" fill="none" stroke-width={5.5*flow} />{/if}
  <g transform="translate({lipX} {lipY}) rotate({angle}) scale({scale}) translate(-2 1)" opacity={ease(clock,0,.045)*(1-ease(clock,2.94,3))}><KitchenLadle full={load} liquid="#b15b2c" /></g>
  {#if f>=.16 && f<.81}
    {#each scoops[k].ids as id,j (id)}
      {@const s=pieces[id]}
      {@const start=near([s.x,s.y])}
      {@const release=part(f,.625+j*.02,.765+j*.021)}
      {@const dx=(-13+(j-1)*6)*scale}
      {@const dy=-(j%2?3:1)}
      {@const lx=lipX+dx*Math.cos(rad)-dy*Math.sin(rad)}
      {@const ly=lipY+dx*Math.sin(rad)+dy*Math.cos(rad)}
      {@const tx=bowlX+scoops[k].land[j][0]*bowlSize}
      {@const ty=bowlY+scoops[k].land[j][1]*bowlSize}
      {@const x=mix(mix(start[0],lx,scooped),tx,release)}
      {@const y=mix(mix(start[1],ly,scooped),ty,release*release)}
      {@const size=mix(mix(s.size*panSize,s.size*.62,scooped),s.size*.86*bowlSize,release)}
      <g transform="translate({x} {y}) rotate({s.angle+angle*(1-release)}) scale({size})">{@render morsel(s.potato,1,.48)}</g>
      {#if scooped>0}<g transform="translate({x+2*bowlSize} {y-3*bowlSize}) scale({.65*bowlSize})" opacity={scooped}>{@render cilantro(id,1)}</g>{/if}
    {/each}
  {/if}
{/if}
{#if servings>0}<g transform="translate({bowlX} {bowlY}) scale({bowlSize})" opacity={Math.min(1,servings)}>{@render steam(-11,-15,p)}{@render steam(20,-12,p+.18)}</g>{/if}
