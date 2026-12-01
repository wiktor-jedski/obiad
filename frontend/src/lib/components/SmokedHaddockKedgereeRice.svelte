<svelte:options namespace="svg" />
<script lang="ts">
  import { pot, cupPour, bubbles } from './OssobucoFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { stir } from './LambBiryaniFood.svelte';
  import { butterPool } from './TiroleanDumplingsFood.svelte';
  import { longGrain, grains, powder } from './CurryRiceWithChickenFood.svelte';
  import { bowl, ease, mix, onionDie, part } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { spices, spice, riceLid } from './SmokedHaddockKedgereeFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const onions=sites(39);
  const stockColor='#cda765';
  const stirT=$derived(step===4?part(p,.32,.94):step===5?part(p,.49,.93):step===6?part(p,.36,.95):step===7?part(p,.70,.99):0);
  const theta=$derived(ease(stirT,.09,.9)*Math.PI*2*(step===7?1:2));
  const stock=$derived(step===7?ease(p,.12,.38):Number(step===8));
  const hot=$derived(step===7?ease(p,.51,.75):Number(step===8));
  const heat=$derived(step===8?.83-.58*ease(p,.25,.5):step===7?.65+.18*hot:.66);
</script>

{#snippet onionLayer()}
  {@const load=step===4?part(p,.02,.43):1}
  {@const soft=step===4?ease(p,.33,.94):1}
  {#if load<1}<g transform={tipPose(load,142,58,40,67)}>{@render plate()}</g>{/if}
  {#each onions as s (s.i)}
    {@const x=160+75*(s.x*Math.cos(theta)-s.y*Math.sin(theta))}
    {@const y=93+16*(s.y*Math.cos(theta)+s.x*Math.sin(theta))}
    <g transform={feedPose(load,142,58,40,s.x,s.y,s.i/38,x,y)}><g opacity={1-.24*soft} transform="rotate({s.angle+soft*19}) scale({.95-.17*soft} {.9-.30*soft})">{@render onionDie()}</g></g>
  {/each}
{/snippet}
{#snippet wholeSpices()}
  {@const load=step===5?part(p,0,.43):1}
  {#if load<1}<g transform={tipPose(load,154,54,45,67)}>{@render plate()}</g>{/if}
  {#each spices as v,i (v)}
    {@const dx=v[0]*Math.cos(theta)-4*v[1]*Math.sin(theta)}
    {@const dy=v[1]*Math.cos(theta)+v[0]*.23*Math.sin(theta)}
    <g transform={feedPose(load,154,54,45,v[0]/75,v[1]/13,i/5,160+dx,93+dy)}><g transform="rotate({v[2]+9*Math.sin(theta)})">{@render spice(i)}</g></g>
  {/each}
{/snippet}
{#snippet riceLayer()}
  {@const load=step===6?part(p,0,.48):1}
  {@const coat=step===6?ease(p,.38,.9):1}
  {#if load<1}<g transform={tipPose(load,152,55,47,71)}>{@render bowl()}</g>{/if}
  <ellipse cx="160" cy="93" rx={86*ease(load,.31,.8)} ry={18*ease(load,.31,.8)} fill="#d5af59" stroke="none" opacity={.88*coat}/>
  {#each grains as s (s.i)}
    {@const x=160+84*(s.x*Math.cos(theta)-s.y*Math.sin(theta))}
    {@const y=93+17*(s.y*Math.cos(theta)+s.x*Math.sin(theta))}
    <g transform={feedPose(load,152,55,47,s.x,s.y,s.i/85,x,y)}><g transform="rotate({s.angle+12*Math.sin(theta)})">{@render longGrain(s.i,0,coat)}</g></g>
  {/each}
{/snippet}
{#snippet broth()}
  {#if stock>0}<g transform="translate({mix(145,160,stock)} 93) scale({Math.sqrt(stock)})">
    <ellipse rx="94" ry="22.8" fill={stockColor} opacity={.77*stock} stroke="none"/>
    <path d="M-76 -5q12 -6 22 -6m69 25q22 0 42 -6" stroke="#ebce8a" fill="none" stroke-width="2"/>
  </g>{/if}
{/snippet}

{@render burner(160,179,heat)}{@render pot('#886d51')}
<g transform="translate(160 93)">{@render butterPool(1,0)}</g>
{@render onionLayer()}
{#if step>=5}<ellipse cx="160" cy="93" rx="80" ry="18" fill="#d79725" opacity={step===5?.49*ease(p,.35,.82):.49} stroke="none"/>{/if}
{#if step>=6}{@render riceLayer()}{/if}
{#if step>=7}{@render broth()}{/if}
{#if step>=5}{@render wholeSpices()}{/if}
{#if step===5 && p>.26 && p<.85}<g opacity={1-ease(p,.53,.85)}>{@render powder(part(p,.26,.56),177,94,'#cc8d15',true)}</g>{/if}
{#if step===7}
  {#if p<.49}<g opacity={1-ease(p,.42,.49)}>{@render cupPour(part(p,0,.49),137,49,145,93,stockColor,1,.95)}</g>{/if}
  {#if p>.38 && p<.69}<g opacity={1-ease(p,.61,.69)}>{@render powder(part(p,.38,.62),182,94,'#fff9e2',true)}</g>{/if}
{/if}
{#if step>=7}{@render bubbles(p,160,93,86,17,hot)}{/if}
{#if step<8}
  {@render stir(stirT,step===7?1:2,58)}
  <g transform="translate(164 79)">{@render steam(p,step===7?.2+.75*hot:.46*ease(p,0,.38))}</g>
  {#if step===4 || step===5}<g opacity={ease(p,.48,.61)}>{@render clock(263,43,step===4?'5 min':'1 min',part(p,.54,.97))}</g>{/if}
{:else}
  {@const seat=ease(p,.035,.38)}
  {#if seat<1}<g transform="translate(160 79)">{@render steam(p,.9*(1-seat))}</g>{/if}
  {@render riceLid(seat)}
  <g transform="translate(244 88) scale(.5)">{@render steam(p,.39*seat)}</g>
  <g opacity={ease(p,.39,.55)}>{@render clock(267,41,'12 min',part(p,.39,.96))}</g>
{/if}
