<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, counterBase } from './CarbonaraFood.svelte';
  import { pot, lid, cupPour, bubbles, paste, stream } from './OssobucoFood.svelte';
  import { beef, sizeOf } from './BeefMechadoFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { feeder, transfer, dishTilt, retreat } from './PotatoSaladFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { oil } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { onionBit } from './RadishPieFood.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { bowl, sieve, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { beefPiece, sauce, meat, glaze, stock, broth, beefX, beefY, servingLevel } from './KenyanBeefCurryFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const onions=sites(43), tomatoes=sites(23), garlic=sites(21), foam=sites(19);
  const spices=[{color:'#bd442b',x:111},{color:'#49413a',x:141},{color:'#c49433',x:171},{color:'#fff2d6',x:212}];
  const labels:Record<number,string>={6:'20 min',9:'5–7 min',10:'3–5 min',11:'5 min',14:'≈ 1 h'};
  const starts:Record<number,number>={5:.61,6:.48,9:.32,10:.35,11:.33,12:.65,14:.48,15:.55};
  const stirring=$derived(step in starts?part(p,starts[step],step===6?.75:.96):0);
  const orbit=$derived(part(stirring,.09,.88)*Math.PI*4);
  const spin=$derived(.72*Math.sin(orbit)*Math.sin(Math.PI*part(stirring,.09,.88)));
  const off=$derived(step===16?ease(p,.04,.32):0);
  const heat=$derived(step===4?ease(p,.23,.69):step===5?1:step===6?mix(1,.32,ease(p,.02,.15)):step===8?.64*ease(p,.02,.27):step===13?.61:step===14?.62+.38*ease(p,.02,.17)-.70*ease(p,.25,.41):step===15?.32:step===16?.32*(1-ease(p,.02,.15)):.64);
  const soft=$derived(step===9?ease(p,.37,.93):+(step>9));
  const pulp=$derived(step===10?ease(p,.42,.93):+(step>10));
  const seasoned=$derived(step===12?ease(p,.67,.95):+(step>12));
  const rich=$derived(step===14?ease(p,.34,.96):+(step>14));
  const level=$derived(step===13?.67*ease(p,.13,.43)+.33*ease(p,.60,.84):step===14?1-.84*rich:step===15?mix(.16,servingLevel,ease(p,.23,.61)):step===16?servingLevel:0);
</script>

{#snippet stir()}
  {#if stirring>0 && stirring<1}
    {@const reach=ease(stirring,0,.10)-ease(stirring,.87,1)}
    <g opacity={Math.min(1,reach*4)}><WoodenSpoon x={160+54*Math.cos(orbit)} y={94+12*Math.sin(orbit)-35*(1-reach)} angle={26+19*Math.cos(orbit)}/></g>
  {/if}
{/snippet}

{#snippet vapour(intensity:number)}
  {#if intensity>0}<g transform="translate(164 75) scale(1.38 .96)">{@render steam(p,intensity)}</g>{/if}
{/snippet}

{#snippet poach()}
  {@const load=step===5?part(p,0,.36):1}
  {@const cloves=step===5?part(p,.29,.49):1}
  {@const ginger=step===5?part(p,.46,.66):1}
  {@const cook=step===5?.40*ease(p,.15,.96):.40+.60*ease(p,.15,.82)}
  {@const dissolve=step===5?ease(p,.64,.92):1}
  {@render pot('#9bc4c8')}
  <ellipse cx="160" cy="93" rx="93" ry="23.3" fill={broth} opacity={cook*.92} stroke="none"/>
  {#if load<1}{@render feeder(load)}{/if}
  {#each beef as xy,i (xy)}
    {@const landed=ease(load,.24+.42*i/(beef.length-1),.42+.42*i/(beef.length-1))}
    <g transform={transfer(load,i,beef.length,beefX(i,spin),beefY(i,spin),(i%3-1)*8,sizeOf(i))}>{@render beefPiece(cook*landed,0,.58*landed)}</g>
  {/each}
  <ellipse cx="160" cy="93" rx="91" ry="21.8" fill={cook>.6?broth:'#a6c1b6'} opacity={.28*ease(load,.48,.95)} stroke="none"/>
  {#if step===5 && p>=.29 && cloves<1}{@render feeder(cloves)}{/if}
  {#if p>=.29 || step===6}
    {#each garlic as s (s.i)}
      <g transform={transfer(cloves,s.i,garlic.length,160+75*s.x+5*spin,93+16*s.y,s.angle,.82)} opacity={1-.43*dissolve}><path d="m-2.7 -.8 1.8 -1.7 3.2 .4 .7 2.3 -2.7 1.1 -2.4 -.8Z" fill="#f2e2ad" stroke="#b59d72" stroke-width=".8"/></g>
    {/each}
  {/if}
  {#if step===5 && p>=.46 && dissolve<1}<g opacity={1-dissolve}>{@render powder(ginger,179,93,'#c7a271')}</g>{/if}
  {@render bubbles(p,160,93,85,18,step===5?.88:.26+.62*(1-ease(p,.03,.16)))}
  {#if step===6}
    {@const froth=(.20+.80*ease(p,.10,.41))*(1-ease(p,.51,.73))}
    {#each foam as s (s.i)}<g opacity={froth*.84} fill="#ecddc2" stroke="#c4b391" stroke-width=".7" transform="translate({125+20*s.x+spin*13} {88+6*s.y})"><ellipse rx="3.6" ry="1.7"/><ellipse cx="3.3" cy="-.7" rx="2.4" ry="1.6"/></g>{/each}
  {/if}
  {@render vapour(.65)}{@render stir()}
  {#if step===6}
    {@const closed=ease(p,.09,.25)-ease(p,.37,.48)+ease(p,.76,.88)}
    {#if closed>0}<g transform="translate({160-43*(1-closed)} {93-121*(1-closed)}) rotate({-14*(1-closed)})">{@render lid()}</g>{/if}
  {/if}
{/snippet}

{#snippet vegetables()}
  {@const oilLoad=step===8?ease(p,.075,.36):1}
  {@const onionLoad=step===9?part(p,.01,.37):1}
  {@const tomatoLoad=step===10?part(p,.015,.39):1}
  {#if step<=10}<g transform="translate(14 -24)" opacity={1-pulp}>{@render oil(oilLoad,step===8?ease(p,.40,.91):1,p)}</g>{/if}
  {#if step===8}<g transform="translate(14 -24)">{@render oilBottle(.56*p)}</g>{/if}
  {#if step>=10}{@render sauce(pulp,seasoned,level,rich)}{/if}
  {#if step>=9 && step<=12}
    {#if step===9 && onionLoad<1}{@render feeder(onionLoad)}{/if}
    <g opacity={(1-.72*pulp)*(1-seasoned)}>
      {#each onions as s (s.i)}
        <g transform={transfer(onionLoad,s.i,onions.length,160+80*(s.x*Math.cos(spin)-s.y*Math.sin(spin)),96+17*(s.x*Math.sin(spin)+s.y*Math.cos(spin)),s.angle,.99)}><g transform="scale({1+.17*soft} {1-.30*soft})">{@render onionBit(soft)}</g></g>
      {/each}
    </g>
  {/if}
  {#if step>=10 && step<=12}
    {#if step===10 && tomatoLoad<1}{@render feeder(tomatoLoad)}{/if}
    <g opacity={(1-.70*pulp)*(1-seasoned)}>
      {#each tomatoes as s (s.i)}
        <g transform={transfer(tomatoLoad,s.i,tomatoes.length,160+77*(s.x*Math.cos(.6+spin)-s.y*Math.sin(.6+spin)),95+15*(s.x*Math.sin(.6+spin)+s.y*Math.cos(.6+spin)),s.angle,.93)}><g transform="scale({1+.3*pulp} {1-.68*pulp})">{@render chunk('tomato',1)}</g></g>
      {/each}
    </g>
  {/if}
{/snippet}

{#snippet addSeasonings()}
  {#each spices as s,i (s.color)}
    {@const start=i===3?.51:.015+i*.123}
    {#if p>=start && seasoned<1}<g opacity={1-seasoned} transform="translate({spin*8} 0)">{@render powder(part(p,start,start+.16),s.x,i%2?100:91,s.color,i===1 || i===3)}</g>{/if}
  {/each}
  {#if p>=.37 && seasoned<1}
    {@const t=part(p,.37,.54)}
    {@const drop=ease(t,.30,.67)}
    {@const gone=ease(t,.55,.98)}
    {#if gone<1}<g opacity={1-gone} transform="translate({183+40*gone} {48-24*gone}) rotate({-38*ease(t,.05,.30)}) scale(.83)">{@render spoon()}</g>{/if}
    <g transform="translate({183-6*drop+spin*12} {48+46*drop}) rotate({-22*(1-drop)}) scale({.63+.27*drop+.6*seasoned} {.68-.40*seasoned})" opacity={1-seasoned}>{@render paste()}</g>
  {/if}
{/snippet}

{#snippet returnStock()}
  {@const t=part(p,0,.52)}
  {@const tilt=ease(t,.06,.29)-ease(t,.74,.92)}
  {@const leave=ease(t,.79,1)}
  {@const poured=ease(t,.26,.76)}
  {@const lipY=53+15*tilt}
  {@const flow=ease(t,.25,.31)-ease(t,.72,.80)}
  {#if leave<1}
    {@render stream(137,lipY,149,94,broth,5.8,flow)}
    <g opacity={1-leave} transform="translate({137-92*leave} {lipY-55*leave}) rotate({38*tilt}) scale(.70) translate(-71 0)">
      {@render bowl()}{@render stock(1-poured,tilt)}
      {#if flow>0}<path d="M62 0h9" fill="none" stroke={broth} stroke-width={5.8*flow}/>{/if}
    </g>
  {/if}
  {#if p>=.48 && p<.98}{@const water=part(p,.48,.98)}<g opacity={1-ease(water,.81,1)}>{@render cupPour(water,196,47,181,94,'#9cc9cf',.83,.80)}</g>{/if}
{/snippet}

{#snippet taste()}
  {@const reach=ease(p,.30,.43)}
  {@const take=ease(p,.44,.67)}
  {@const x=175+34*(1-reach)+80*take}
  {@const y=95-25*(1-reach)-112*take}
  {#if p>.29 && take<1}<g opacity={Math.min(1,reach*5)} transform="translate({x} {y}) rotate(-8) scale(.71)">{@render spoon()}<ellipse rx={12*ease(p,.41,.455)} ry={4.6*ease(p,.41,.455)} transform="rotate(-20)" fill="#aa5834" stroke="none"/></g>{/if}
  {#if p>=.65}{@render powder(part(p,.65,.95),151,95,'#fff0d3',true)}{/if}
{/snippet}

{#snippet curry()}
  {@render pot('#846b54')}{@render vegetables()}
  {#if step===11}
    {@const t=part(p,.01,.40)}
    {#if t<1}<g transform="translate({125-174*retreat(t)} {67-20*retreat(t)}) rotate({dishTilt(t)}) scale(-.64 .64) translate(60 0)">{@render sieve()}</g>{/if}
    {#each beef as xy,i (xy)}<g transform={transfer(t,i,beef.length,beefX(i,spin),beefY(i,spin)+2.5,(i%3-1)*8,sizeOf(i))}>{@render beefPiece(1,.29*ease(p,.42,.90))}</g>{/each}
  {:else if step>=12}{@render meat(.29+.71*seasoned,level,spin)}{@render glaze(level,rich)}{/if}
  {#if step===12}{@render addSeasonings()}
  {:else if step===13}{@render returnStock()}
  {:else if step===14}{@render bubbles(p,160,96,79,16,.20+.80*ease(p,.03,.22)-.66*ease(p,.29,.44))}
  {:else if step===15}
    {@const water=part(p,.05,.75)}
    {#if water<1}<g opacity={1-ease(water,.81,1)}>{@render cupPour(water,183,45,171,97,'#9cc9cf',.48,.76)}</g>{/if}
    {@render bubbles(p,160,96,72,15,.29)}
  {:else if step===16}{@render taste()}{/if}
  {#if step>=9}{@render stir()}{@render vapour(step===9?.3*soft:step===14?.46+.45*ease(p,.05,.22)-.43*ease(p,.30,.46):.38)}{/if}
{/snippet}

{#if step===16}
  <g transform="translate(14 0)">{@render counterBase(off,heat)}</g>
  <g transform="translate({mix(160,198,off)} {mix(93,100,off)-12*Math.sin(off*Math.PI)}) scale({1-.23*off}) translate(-160 -93)">{@render curry()}</g>
{:else}
  {@render burner(160,177,heat)}
  {#if step===4}
    {@const measures=4*part(p,0,.60)}
    {@const measure=Math.min(3,Math.floor(measures))}
    {@const water=measures-measure}
    {@const fill=(measure+ease(water,.25,.80))/4}
    {@const boil=ease(p,.58,.91)}
    {@render pot('#817566')}
    {#if fill>0}<ellipse cx={mix(174,160,fill)} cy={mix(98,93,fill)} rx={93*Math.sqrt(fill)} ry={23*Math.sqrt(fill)} fill="#9bc4c8" stroke="none"/>{/if}
    {#if measures<4}<g opacity={(measure===0?1:ease(water,0,.08))*(1-ease(water,.84,1))}>{@render cupPour(water,194,44,174,95,'#9bc4c8',1,.98)}</g>{/if}
    {@render bubbles(p,160,93,85,18,boil)}{@render vapour(boil)}
  {:else if step===5 || step===6}{@render poach()}
  {:else}{@render curry()}{/if}
{/if}
{#if labels[step]}<g opacity={ease(p,.10,.20)}>{@render clock(45,34,labels[step],part(p,.21,.94))}</g>{/if}
