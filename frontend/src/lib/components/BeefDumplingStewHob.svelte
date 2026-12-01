<svelte:options namespace="svg" />
<script lang="ts">
  import SearBeef from './BrunLapskausNorwegianBeefVegetableStew.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oilMeasure } from './BakedWhiteSausageWithSauerkrautFood.svelte';
  import { butter } from './BeefStroganoffFood.svelte';
  import { bubbles,cupPour } from './OssobucoFood.svelte';
  import { drizzle } from './ChickenFriedRiceFood.svelte';
  import { crystals,mill } from './IrishStewFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { quantity } from './MolassesBakedBeansFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { part,ease,mix,spoon } from './ZucchiniKitchen.svelte';
  import { base, gravy, meat, veg, leafBits, bayLeaf, meats,vegSites,leaves,specks } from './BeefDumplingStewFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const vegTray=sites(vegSites.length);
  const flour=sites(32);
  const oilRun=$derived(2*part(p,.01,.46));
  const measure=$derived(Math.min(1,Math.floor(oilRun)));
  const drop=$derived(ease(p,.53,.66));
  const melt=$derived(ease(p,.66,.94));
  const sprinkle=$derived(2*part(p,.02,.56));
  const addVeg=$derived(step===11?part(p,.015,.59):1);
  const herbs=$derived(step===12?part(p,.49,.79):1);
  const wine=$derived(step===12?part(p,.01,.24):1);
  const stock=$derived(step===12?part(p,.245,.49):1);
  const liquid=$derived(step>=12?.28*ease(wine,.24,.8)+.72*ease(stock,.24,.8):0);
  const stir=$derived(step===10?part(p,.55,.94):step===11?part(p,.56,.94):step===12?part(p,.76,.98):0);
  const phase=$derived(stir*4*Math.PI);
  const shift=$derived(Math.sin(phase));
</script>

{#snippet fats()}
  {@const fat=.38*(measure+ease(oilRun-measure,.65,.82))+.23*melt}
  {@render burner(160,180,.85*ease(p,.015,.62))}{@render base(fat)}
  {#if p<.47}{@render oilMeasure(oilRun-measure,160,94)}{/if}
  {#if p>=.46 && p<.76}
    {@const tip=ease(p,.48,.56)}
    {@const away=ease(p,.62,.75)}
    <g transform="translate({155+41*away} {51-18*away}) rotate({-37*tip}) scale(.89)" opacity={ease(p,.46,.49)-away}>{@render spoon()}</g>
  {/if}
  {#if p>.455 && melt<1}<g transform="translate({155-5*drop} {47+46*drop}) scale({.97*(1-melt)})" opacity={ease(p,.455,.49)}>{@render butter()}</g>{/if}
  {@render bubbles(p,160,94,77,14,.58*melt)}
{/snippet}

{#snippet flourPass(t:number,side:number)}
  {@const advance=ease(t,.06,.75)}
  {@const x=93+side*66+66*advance}
  {@const retire=ease(t,.82,1)}
  <g transform="translate({x+22*retire} {50-19*retire+2*Math.sin(t*23)}) rotate({-29*advance}) scale(.83)" opacity={1-retire}>
    {@render spoon()}
    <path d="M-13 1Q-9 -5 -5 -5Q0 -12 7 -6Q11 -7 12 -3Q4 3 -12 4Z" fill="#fff4d8" stroke="#b5a284" opacity={1-ease(t,.11,.73)}/>
  </g>
  {#each flour as s (s.i)}
    {@const start=.11+s.i*.018}
    {@const fall=part(t,start,start+.18)}
    {#if fall>0 && fall<1}<circle cx={93+side*66+66*ease(start,.06,.75)+s.x*8*fall} cy={mix(53,91+8*s.y,fall*fall)} r="1.5" fill="#fff7e2" stroke="#cabb9d" stroke-width=".45"/>{/if}
  {/each}
{/snippet}

{#snippet contents()}
  {@render base(.96,1)}
  {#if step>=12}{@render gravy(ease(wine,.24,.8),ease(stock,.24,.8))}{/if}
  {#each meats as m,i (m)}
    {@const at=.18+(m[0]-90)/72}
    {@const coating=step===10?ease(sprinkle,at,at+.18)*(1-.83*ease(stir,.08,.91)):step===11?.17*(1-stir):0}
    <g transform="translate({m[0]+shift*4*Math.sin(i+1)} {m[1]+2*shift*Math.cos(i)})">{@render meat(i,1,coating,liquid)}</g>
  {/each}
  {#if step>=11}
    {#if addVeg<1}<g transform={tipPose(Math.min(.81,addVeg),165,65,57,67)} opacity={1-ease(addVeg,.81,1)}>{@render plate()}</g>{/if}
    {#each vegSites as v,i (v)}
      {@const b=vegTray[i]}
      <g transform={feedPose(addVeg,165,65,57,b.x,b.y,i/(vegSites.length-1),v[0]+shift*4*Math.cos(i),v[1]+shift*1.6*Math.sin(i))}>{@render veg(i,step===11?.40*stir:.40)}</g>
    {/each}
  {/if}
  {#if step===13 || (step===12 && p>=.49)}
    {#if herbs<1}<g transform={tipPose(Math.min(.81,herbs),177,63,38,67)} opacity={ease(p,.49,.505)*(1-ease(herbs,.81,1))}>{@render plate()}</g>{/if}
    {#each leaves as l,i (l)}<g transform={feedPose(herbs,177,63,38,-.50+i*.66,-.15,i*.40,l[0]+4*shift,l[1]+shift)} opacity={step===13?1:ease(p,.49,.505)}>{@render bayLeaf(i)}</g>{/each}
    {#each specks as s (s.i)}<g transform={feedPose(herbs,177,63,38,s.x,s.y,s.i/specks.length,160+84*s.x+3*shift,94+18*s.y)} opacity={step===13?1:ease(p,.49,.505)}><g transform="rotate({s.angle}) scale(.79)">{@render leafBits(s.i)}</g></g>{/each}
  {/if}
{/snippet}

{#if step===8}{@render fats()}
{:else if step===9}<SearBeef step={3} progress={p}/>
{:else}
  {@render burner(160,180,.84)}{@render contents()}
  {@render bubbles(p,160,94,80,16,step===12?.43*(1-liquid)+.15:.40)}
  {#if step===10}
    {#if sprinkle<2}{@render flourPass(sprinkle%1,Math.min(1,Math.floor(sprinkle)))}{/if}
    {#if stir>0}<g opacity={Math.min(1,6*stir)}>{@render clock(59,42,'2–3 min',stir)}</g>{/if}
  {:else if step===11 && stir>0}<g opacity={Math.min(1,6*stir)}>{@render clock(59,42,'1–2 min',stir)}</g>
  {:else if step===12}
    {#if p<.245}<g opacity={1-ease(wine,.86,1)}>{@render cupPour(wine,165,48,153,95,'#854751',.65,.80)}{@render quantity(247,51,'150 ml')}</g>
    {:else if p<.49}<g opacity={1-ease(stock,.87,1)}>{@render cupPour(stock,168,47,157,94,'#af784d',1,.94)}{@render quantity(254,50,'500 ml')}</g>{/if}
  {:else if step===13}
    {@const wc=part(p,.01,.25)}
    {@const bv=part(p,.25,.49)}
    {#if p<.25}{@render drizzle(wc,122,90,'#73452d',40)}{:else if p<.49}{@render drizzle(bv,188,98,'#48332e',-39)}{/if}
    {#if wc>0}<path d="M125 90q13 -2 22 1t18 0" pathLength="1" stroke-dasharray="{ease(wc,.25,.71)} 2" fill="none" stroke="#73452d" stroke-width="2.6"/>{/if}
    {#if bv>0}<path d="M191 98q-12 -2 -22 1t-17 -1" pathLength="1" stroke-dasharray="{ease(bv,.25,.71)} 2" fill="none" stroke="#49332a" stroke-width="2.3"/>{/if}
    {#if p>=.49}{@render crystals(part(p,.49,.71),139,47,94,33,false,meats)}{/if}
    {#if p>=.71}{@render mill(part(p,.71,.97),171,57,94,40,meats)}{/if}
  {/if}
  {#if stir>0 && stir<1}
    {@const inPan=ease(stir,0,.10)-ease(stir,.88,1)}
    <g opacity={inPan}><WoodenSpoon x={160-52*Math.cos(phase)} y={94+11*shift-25*(1-inPan)} angle={22+14*shift}/></g>
  {/if}
{/if}
