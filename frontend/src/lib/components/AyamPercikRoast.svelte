<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { timer } from './PadThai.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { riceMound } from './LambBiryaniFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { part, mix, ease } from './ZucchiniKitchen.svelte';
  import { portions, chicken, sheet, drippings } from './AyamPercikFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const target=portions[4];
  const oilPools=[[64,143],[192,111],[238,146]];
</script>

{#snippet loaded(brown:number,shine=0)}
  {@render sheet()}{@render drippings(brown)}
  {#each portions as s,i (s)}<g transform="translate({s.x} {s.y}) rotate({s.a}) scale({s.k})">{@render chicken(1,1,brown,ease(shine-i,.47,.86))}</g>{/each}
{/snippet}
{#snippet roast()}
  {@const insert=ease(p,.02,.22)}
  {@const door=1-ease(p,.22,.33)+ease(p,.57,.67)}
  {@const brown=ease(p,.33,.62)}
  {@const remove=ease(p,.67,.835)}
  {@const x=160}
  {@const y=mix(151,108,insert)+2*remove-15*Math.sin(Math.PI*remove)}
  {@const k=mix(.92,.65,insert)+.35*remove}
  {@const ky=mix(.68,.27,insert)+.73*remove}
  {#if remove<1}<g opacity={1-remove}><KitchenOven heat={1} {door} setting="220°C" timing="35–45 min">
    {#if remove===0}<g transform="translate({x} {y}) scale({k} {ky}) translate(-160 -110)">{@render loaded(brown)}</g>{/if}
  </KitchenOven></g>{/if}
  {#if remove>0}<g transform="translate({x} {y}) scale({k} {ky}) translate(-160 -110)">{@render loaded(1)}</g>{/if}
  {#if remove>.78}<g transform="translate({target.x-171} {target.y-134})">{@render thermometer(.65+.35*part(p,.825,.98),'79°C')}</g>{/if}
{/snippet}
{#snippet rest()}
  {@const elapsed=ease(p,.065,.96)}
  {@render loaded(1)}
  <g opacity={.88-.72*elapsed}>{@render steam(141,74,p)}{@render steam(219,115,p+.2)}</g>
  <g transform="translate(-5 -3) scale(.91)">{@render timer('5 min',elapsed)}</g>
{/snippet}
{#snippet brush()}
  {@const time=6*part(p,.02,.96)}
  {@const n=Math.min(5,Math.floor(time))}
  {@const f=time-n}
  {@const pos=portions[n]}
  {@const dip=ease(f,.01,.14)-ease(f,.15,.23)}
  {@const move=ease(f,.15,.47)-(n<5?ease(f,.84,1):0)}
  {@const sweep=ease(f,.47,.85)}
  {@const end=ease(p,.96,1)}
  {@const pool=oilPools[(f<.84||n===5?n:n+1)%3]}
  {@const x=mix(pool[0],pos.x+pos.k*(-15+31*sweep),move)}
  {@const y=mix(pool[1]-13+13*dip,pos.y-3*pos.k+1.5*Math.sin(Math.PI*sweep),move)-20*Math.sin(move*Math.PI)-42*end}
  {@render loaded(1,time)}
  <g transform="translate({x} {y}) rotate({23-21*sweep}) scale(.67) translate(0 -5)" opacity={1-end}>
    {@render brushHead()}<path d="M-10 4l4 1 4 -.6 4 1 6 -1" fill="none" stroke="#e2ac57" stroke-width="2.3" opacity={ease(f,.1,.19)-.68*sweep}/>
  </g>
{/snippet}
{#snippet roastedSauce(amount:number)}
  <g transform="scale({Math.sqrt(amount)})" stroke-width="1">
    <path d="M-18 2q2 -6 9 -5q4 -5 10 -3q5 -3 8 0q8 0 11 5q-2 4 -8 3q-8 5 -16 2q-10 2 -14 -2Z" fill="#9f512f" stroke="#87452d"/>
    <path d="M-13 1l4 -2m2 3 6 -2m3 -3 4 -.6m2 5 4 -2" fill="none" stroke="#df9858" stroke-width="1.7"/>
  </g>
{/snippet}
{#snippet serve()}
  {@const tr=ease(p,.12,.43)}
  {@const loadedSpoon=ease(p,.53,.60)-ease(p,.77,.85)}
  {@const spoonMove=ease(p,.60,.77)}
  {@const sauceOnPlate=ease(p,.77,.86)}
  {@const finish=ease(p,.88,1)}
  {@const trayX=87-8*finish}
  {@const trayY=81-4*finish}
  {@const trayK=.58}
  {@const px=229-69*finish}
  {@const py=140-15*finish}
  {@const pk=.91+.33*finish}
  {@const sx=trayX+trayK*(target.x-160)}
  {@const sy=trayY+trayK*(target.y-110)}
  <g transform="translate({trayX} {trayY}) scale({trayK}) translate(-160 -110)" opacity={1-finish}>
    {@render sheet()}{@render drippings(1)}
    <g transform="translate({target.x} {target.y})">{@render roastedSauce((1-ease(p,.51,.61))*.95)}</g>
    {#each portions as s,i (s)}{#if i!==4}<g transform="translate({s.x} {s.y}) rotate({s.a}) scale({s.k})">{@render chicken(1,1,1,1)}</g>{/if}{/each}
  </g>
  <g transform="translate({px} {py}) scale({pk})">
    <g transform="scale(1 1.18)">{@render plate()}</g>
    <g transform="translate(0 -3)">{@render riceMound(63,15,1)}</g>
    <g transform="translate(23 2) scale(1.14 .96)">{@render roastedSauce(sauceOnPlate)}</g>
  </g>
  {@const cx=mix(sx,px-6*pk,tr)}
  {@const cy=mix(sy,py-10*pk,tr)-51*Math.sin(Math.PI*tr)}
  {#if p<.48}
    {@const under=ease(p,.015,.11)-ease(p,.43,.48)}
    <g transform="translate({cx+24*(1-under)} {cy+4-10*(1-under)}) scale(.61)" opacity={under}>{@render spatula()}</g>
  {/if}
  <g transform="translate({cx} {cy}) rotate({mix(target.a,-14,tr)}) scale({target.k*mix(trayK,1.15*pk,tr)})">{@render chicken(1,1,1,1)}</g>
  {#if p>.48&&p<.89}
    {@const contact=ease(p,.48,.54)-ease(p,.84,.89)}
    {@const x=mix(sx,px+23*pk,spoonMove)}
    {@const y=mix(sy,py-5*pk,spoonMove)-34*Math.sin(Math.PI*spoonMove)-18*(1-contact)}
    <g transform="translate({x} {y}) rotate({34*sauceOnPlate}) scale(.78) translate(11 1)" opacity={contact}>
      <KitchenLadle full={loadedSpoon} liquid="#9f512f"/>
    </g>
    {#if sauceOnPlate>0&&sauceOnPlate<1}
      {@const angle=34*sauceOnPlate*Math.PI/180}
      <path d="M{x+10*Math.cos(angle)} {y+10*Math.sin(angle)} Q{x+9} {py+2*pk} {x+3} {py+2*pk}" fill="none" stroke="#9f512f" stroke-width={4.5*Math.sin(Math.PI*sauceOnPlate)}/>
    {/if}
  {/if}
{/snippet}
{#if step===18}{@render roast()}{:else if step===19}{@render rest()}{:else if step===20}{@render brush()}{:else if step===21}{@render serve()}{/if}
