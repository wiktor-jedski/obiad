<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oilBottle, thermometer, steam } from './ChickenCouscousTools.svelte';
  import { pistoOil } from './PistoPan.svelte';
  import { stirring } from './ChiliConCarneFood.svelte';
  import { timer } from './PadThai.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { cookedDie } from './MeatCroquettesFood.svelte';
  import { mince } from './CabbageRollFood.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { season } from './EggplantAdoboFood.svelte';
  import { cupPour } from './OssobucoFood.svelte';
  import { part,mix,ease,spoon } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const onions=sites(39),bits=sites(11),garlic=sites(15);
  const groups=[[109,109],[173,108],[109,129],[176,130]];
  const oil=$derived(step===15?.30*part(p,.12,.90):.30);
  const heat=$derived(.86*(step===15?ease(p,.01,.28):step===18?1-ease(p,.53,.60):1));
  const onion=$derived(step===16?part(p,0,.33):1);
  const stir=$derived(step===16?part(p,.30,.96):step===18?part(p,.24,.53):0);
  const angle=$derived(4*Math.PI*ease(stir,.10,.9));
  const soft=$derived(step===16?ease(p,.30,.95):1);
  const load=$derived(step===17?part(p,0,.27):1);
  const addGarlic=$derived(step===17?part(p,.255,.38):1);
  const crush=$derived(step===17?4*part(p,.535,.83):4);
  const soy=$derived(step===18?part(p,0,.27):0);
  const glazed=$derived(ease(stir,.06,.88)*Number(step===18));
</script>
{@render burner(146,169,heat)}<Skillet metalHandle/>
<g opacity={step===15?1:1-.63*soft}>{@render pistoOil(ease(oil,.051,.205))}</g>
{#if step===15}
  {@render oilBottle(oil)}
  {#if p>.62}<g fill="none" stroke="#fff0ad" stroke-width="1.2" opacity={ease(p,.62,.84)*(.7+.24*Math.cos(23*p))}><path d="M109 116q6 -3 13 -3m39 8q9 0 17 -2"/></g>{/if}
{:else}
  {#if step===16 && onion<1}{@render feeder(onion)}{/if}
  {#each onions as s (s.i)}
    {@const x=146+77*(s.x*Math.cos(angle)-s.y*Math.sin(angle))}
    {@const y=119+19*(s.y*Math.cos(angle)+s.x*Math.sin(angle))}
    <g transform={transfer(onion,s.i,onions.length,x,y,s.angle+20*soft,1)}><g transform="scale({1-.04*soft} {1-.23*soft})" opacity={1-.18*soft}>{@render cookedDie(.55*soft)}</g></g>
  {/each}
  {#if step>=17}
    {#if step===17 && load<1}{@render feeder(load)}{/if}
    {#if soy>0}<ellipse cx="156" cy="120" rx={37*Math.sqrt(ease(soy,.23,.8))+24*glazed} ry={9*ease(soy,.23,.8)+5*glazed} fill="#563d28" stroke="none" opacity={.88-.64*glazed}/>{/if}
    {#each groups as loc,j (loc)}
      {@const broken=ease(crush,j+.40,j+.78)}
      {@const done=step===18?1:.27*ease(p,.36,.60)+.73*ease(crush,j+.40,j+.98)}
      {#each bits as s (s.i)}
        {@const dx=loc[0]-146+s.x*mix(10,31,broken)}
        {@const dy=loc[1]-120+s.y*mix(4,8.2,broken)}
        {@const x=146+dx*Math.cos(angle)-dy*3.1*Math.sin(angle)}
        {@const y=120+dy*Math.cos(angle)+dx/3.1*Math.sin(angle)}
        <g transform={transfer(load,11*j+s.i,44,x,y,s.angle+28*broken,.94)} style:filter={'brightness('+(1-.16*glazed)+')'}>{@render mince(done)}
          {#if glazed>0 && s.i%3===0}<path d="M-4 -.6q2 -2 4 -1.6" stroke="#e9b97c" fill="none" stroke-width="1.2" opacity={glazed}/>{/if}
        </g>
      {/each}
    {/each}
    {#if step===18 || p>=.255}
      {#if addGarlic<1}{@render feeder(addGarlic)}{/if}
      {#each garlic as s (s.i)}<g transform={transfer(addGarlic,s.i,garlic.length,146+57*s.x+5*Math.sin(angle),117+13*s.y,s.angle,.76)}><path d="m-3 -.5 .7 -2.2 3.2 -.3 2 2.4 -1.5 2 -3.2 .3Z" fill={crush>2?'#d2b37d':'#f1deb2'} stroke="#b59d72" stroke-width=".8"/></g>{/each}
    {/if}
  {/if}
  <g opacity={.45*soft}>{@render steam(141,88,p)}</g>
  {#if step===16}{@render stirring(stir)}<g opacity={ease(p,.30,.40)}>{@render timer('4–5 min',part(p,.34,.95))}</g>
  {:else if step===17}
    {@render season('sugar',part(p,.37,.46),151,115)}{@render season('sugar',part(p,.455,.55),162,126)}
    {#if crush>0 && crush<4}
      {@const k=Math.min(3,Math.floor(crush))}
      {@const f=crush-k}
      {@const travel=ease(f,.76,1)}
      {@const press=ease(f,.03,.40)-ease(f,.60,.83)}
      <WoodenSpoon x={mix(groups[k][0],groups[Math.min(3,k+1)][0],travel)+3*press} y={mix(groups[k][1],groups[Math.min(3,k+1)][1],travel)-23+23*press} angle={17+16*press}/>
    {/if}
    <g opacity={ease(p,.51,.56)}>{@render timer('4–5 min',part(p,.53,.84))}</g>
    <g transform="translate(5 -4)">{@render thermometer(part(p,.43,.98),'71°C')}</g>
  {:else if step===18}
    {#if soy<1}<g opacity={1-ease(soy,.89,1)}>{@render cupPour(soy,161,65,156,120,'#523826',.54,.66)}</g>{/if}
    {@render stirring(stir)}
    {#if p>.57 && p<.75}
      {@const taste=part(p,.57,.75)}
      {@const reach=ease(taste,0,.31)}
      {@const lift=ease(taste,.40,.96)}
      <g transform="translate({155+62*(1-reach)+96*lift} {119-27*(1-reach)-91*lift}) scale(.65)" opacity={reach*(1-ease(taste,.78,1))}>{@render spoon()}{#if taste>.36}<g transform="scale(.73)">{@render mince(1)}</g>{/if}</g>
    {/if}
    {@render season('salt',part(p,.72,.85),137,118)}{@render season('pepper',part(p,.845,.98),170,121)}
  {/if}
{/if}
