<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { counterBase, panToCounter, stream } from './CarbonaraFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { openedCan, seasoningBit, stirring } from './ChiliConCarneFood.svelte';
  import { pistoOil, pistoBite } from './PistoPan.svelte';
  import { cutPiece, sauce } from './SpaghettiAllaPuttanescaFood.svelte';
  import { basilBit } from './PorotosGranadosChileanBeanStewFood.svelte';
  import { bite as leaf } from './SamlarKariKhmerRedCurryFood.svelte';
  import { salt } from './RatatouilleFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { tubes, penne, feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { timer } from './PadThai.svelte';
  import { spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cloves=sites(24), tomatoes=sites(18), herbs=sites(30), flecks=sites(11), garnish=sites(12);
  const spices=['chilli','italian','salt','pepper'] as const;
  const sources=[123,174,113,183];
  const oil= $derived(step===4?ease(p,.053,.21):1);
  const heat= $derived(step===4 ? ease(p,.20,.89) : 1);
  const garlic= $derived(step===5 ? part(p,.02,.46) : 1);
  const tomato= $derived(step===6 ? part(p,0,.395) : 1);
  const spice= $derived(step===6 ? part(p,.325,.815) : 1);
  const cook= $derived(step===7 ? ease(p,.30,.96) : step>7 ? 1 : 0);
  const off= $derived(step===8 ? ease(p,.015,.34) : step>8 ? 1 : 0);
  const basil= $derived(step===8 ? part(p,.31,.74) : 1);
  const stir= $derived(step===5 ? part(p,.42,.98) : step===6 ? part(p,.77,.99) : step===8 ? part(p,.68,.99) : 0);
  const theta= $derived(.54*Math.sin(ease(stir,.1,.9)*4*Math.PI));
  function toolTime(j:number){return part(spice,j*.237,j*.237+.287);}
  function swirl(x:number,y:number){return [x*Math.cos(theta)-y*Math.sin(theta), x*Math.sin(theta)+y*Math.cos(theta)];}
  function panCoord(x:number,y:number,rx=73,ry=19){const [u,v]=swirl(x,y);return [146+rx*u,120+ry*v];}
</script>

{#snippet oilSurface()}
  {#if oil>0}
    <g transform="translate({159-13*oil} 120) scale({.65+.70*heat} {1.05+1.20*heat}) translate({-140-13*oil} -115)">{@render pistoOil(oil)}</g>
    <g transform="translate({2*Math.sin(p*22)} 0)" opacity={heat} stroke="#f7e197" fill="none" stroke-width="1.7">
      <path d="M80 119q8 -5 16 -3t14 -2 M150 105q9 -3 15 0t14 0 M156 133q10 -4 17 -2t15 -2" />
    </g>
  {/if}
{/snippet}

{#snippet donor(t:number,x:number,y:number,r:number)}
  {#if t<1}<g transform={tipPose(t,x,y,r,67)}>{@render plate()}</g>{/if}
{/snippet}

{#snippet garlicBits(t:number)}
  {#each cloves as s (s.i)}
    {@const xy=panCoord(s.x,s.y,69,16)}
    <g transform="{feedPose(t,132,64,42,s.x,s.y,s.i/23,xy[0],xy[1])} rotate({s.angle+theta*35}) scale(1.09)">{@render cutPiece('garlic',s.i)}</g>
  {/each}
{/snippet}

{#snippet tomatoBase(t:number,c:number)}
  {@const reached=ease(t,.23,.74)}
  {#if reached>0}
    <g transform="translate({mix(139,146,reached)} 120) scale({Math.sqrt(reached)})">{@render sauce(c,0,false)}</g>
  {/if}
{/snippet}

{#snippet chunks(t:number,c:number)}
  {#each tomatoes as s (s.i)}
    {@const f=part(t,.23+.020*s.i,.38+.020*s.i)}
    {@const xy=panCoord(s.x,s.y)}
    {#if f>0}
      <g transform="translate({mix(131,xy[0],f)} {mix(61,xy[1],f*f)}) rotate({s.angle+theta*30}) scale({.79-.09*c} {.78-.19*c})">{@render pistoBite('tomato')}</g>
    {/if}
  {/each}
{/snippet}

{#snippet canPour()}
  {@const tilt=ease(tomato,.025,.21)-ease(tomato,.71,.88)}
  {@const leave=ease(tomato,.76,1)}
  {@render stream('M131 61 Q132 83 139 120',.175,.756,tomato,'#cf593c',8.4)}
  {#if tomato<1}<g transform="translate({131-91*leave} {61-51*leave}) rotate({123*tilt}) scale(.98) translate(-19 0)" opacity={1-leave}>{@render openedCan('tomato',1-ease(tomato,.20,.70))}</g>{/if}
{/snippet}

{#snippet seasonings(tools:boolean)}
  {#each spices as k,j (k)}
    {@const t=toolTime(j)}
    {@const x=sources[j]}
    {@const tip=ease(t,.12,.43)}
    {@const reach=ease(t,0,.11)-ease(t,.81,1)}
    {#if t>0}
      {#if tools && t<1}
        {#if j<2}
          <g transform="translate({x} 62) rotate({-36*tip}) scale(.78)" opacity={reach}>{@render spoon()}</g>
        {:else}{@render salt(x,62,t,j===3)}{/if}
      {/if}
      {#each flecks as s (s.i)}
        {@const at=.17+s.i*.041}
        {@const f=part(t,at,at+.23)}
        {@const slip=ease(t,at-.11,at)}
        {@const xy=panCoord(j%2?-s.y:s.x,j%2?s.x:-s.y,71,20)}
        {#if f>0 || j<2}
          <g transform="translate({mix(x+(j<2?mix(7*s.x,-7,slip):1.6*s.x),xy[0],f)} {mix(62+(j<2?mix(2*s.y,3,slip):1.4*s.y),xy[1],f*f)}) rotate({s.angle+theta*36}) scale({j===0?.73:j===1?1.15:1})" opacity={Math.max(f,reach)*(1-(j===2?.86:.08)*f)}>
            {#if j===0}{@render cutPiece('chilli',s.i)}{:else}{@render seasoningBit(j===1?2:j===2?0:1)}{/if}
          </g>
        {/if}
      {/each}
    {/if}
  {/each}
{/snippet}

{#snippet basilBits(t:number)}
  {#each herbs as s (s.i)}
    {@const xy=panCoord(-s.y,s.x,73,19)}
    <g transform="{feedPose(t,139,62,43,s.x,s.y,s.i/29,xy[0],xy[1])} rotate({s.angle+theta*35}) scale(.87)">{@render basilBit(s.i)}</g>
  {/each}
{/snippet}

{#snippet finishedSauce()}
  {@render tomatoBase(1,1)}{@render chunks(1,1)}{@render seasonings(false)}{@render basilBits(1)}
{/snippet}

{#snippet onHob()}
  {@const boil=step===7?ease(p,.025,.33):step===8?1-ease(p,0,.39):0}
  {@render counterBase(off,.84*(1-off))}
  <g transform="{panToCounter(off)} translate({146*off} {-14*Math.sin(Math.PI*off)})">
    <Skillet />
    {#if step<=6}{@render oilSurface()}{/if}
    {#if step>=5 && step<=6}
      {#if step===5}{@render donor(garlic,132,64,42)}{/if}
      {@render garlicBits(garlic)}
    {/if}
    {#if step===4}{@render oilBottle(p)}{/if}
    {#if step===5}{@render bubbles(p,146,120,67,14,.60*ease(garlic,.40,.82))}{/if}
    {#if step>=6}
      {@render tomatoBase(tomato,cook)}
      {#if step===6}{@render canPour()}{/if}
      {@render chunks(tomato,cook)}{@render seasonings(step===6)}
      {#if step===8 && p>.24}
        <g transform="translate({-211*(1-ease(p,.24,.34))} 0)">{@render donor(basil,139,62,43)}{@render basilBits(basil)}</g>
      {/if}
      {@render bubbles(p,146,120,72,19,boil)}
      {#if boil>0}
        {#each [-51,-19,7,43] as dx,i (dx)}
          {@const wave=(4*p+i*.37)%1}
          <ellipse cx={146+dx} cy={118+(i%3)*4} rx={(2+4*wave)*boil} ry={(1+2.6*wave)*boil} fill="#dc7050" stroke="#f0a368" stroke-width="1.25" opacity={boil*(1-wave)} />
        {/each}
        <g transform="translate(161 94)">{@render steam(p,boil)}</g>
      {/if}
    {/if}
    {#if step===5 || step===6 || step===8}{@render stirring(stir)}{/if}
  </g>
  {#if step===5}<g opacity={ease(stir,0,.19)}>{@render timer('1–2 min',stir)}</g>
  {:else if step===7}<g opacity={ease(p,.24,.37)}>{@render timer('5 min',cook)}</g>{/if}
{/snippet}

{#snippet tube(i:number, coat:number)}
  <use href="#{id}-penne" />
  {#if coat>0}
    <g opacity={coat}>
      <use href="#{id}-penne" filter="url(#{id}-glaze)" />
      {#if i%3!==1}
        <path d="M-7 1q2 -2 5 -1t5 -1" stroke="#ba4a2d" stroke-width="1.8" fill="none" />
        <g transform="translate({i%5-3} -.8) rotate({i*27}) scale(.34)">{@render basilBit(i)}</g>
      {/if}
    </g>
  {/if}
{/snippet}

{#snippet toss()}
  {@const add=part(p,0,.48)}
  {@const turn=part(p,.44,.95)}
  {@const flip=Math.sin(turn*4*Math.PI)}
  {@const leap=Math.max(0,flip)}
  {@const coat=ease(turn,.07,.87)}
  {@render counterBase(1,0)}
  <g transform="{panToCounter(1)} translate(146 0)">
    <g transform="translate({146+12*flip} {120-9*leap}) rotate({-8*flip}) translate(-146 -120)">
      <Skillet />{@render finishedSauce()}
      {#if add<1}<g transform={tipPose(add,135,58,48,60)}>{@render colander()}</g>{/if}
      {#each tubes as s (s.i)}
        {@const tx=146+66*s.x+leap*(9+11*s.x)}
        {@const ty=117+15*s.y-3*(1-s.x*s.x)-leap*(23+12*s.x)}
        <g transform="{feedPose(add,135,58,48,s.x,s.y,s.i/26,tx,ty)} rotate({s.angle+leap*(20+20*s.y)}) scale(.90)">{@render tube(s.i,coat)}</g>
      {/each}
    </g>
    <g transform="translate(161 93)">{@render steam(p,.59)}</g>
  </g>
{/snippet}

{#snippet parmesan(i:number)}
  <path d={i%2?'M-8 1l4 -4 4 1 6 -2 1.4 3.8 -4 3 -5 -1 -4.5 2Z':'M-7 -1l4 -2 3 .6 5 -2 3 2 -3.2 4.5 -4.8 -.8 -5.2 1.5Z'} fill={i%3?'#fff0c4':'#f1dea3'} stroke="#b19763" stroke-width=".95" />
  <path d="M-4.8 .8l4 -1 3.7 -.6" fill="none" stroke="#d7c18e" stroke-width=".9" />
{/snippet}

{#snippet serve()}
  {@const pour=part(p,0,.50)}
  {@const slide=ease(pour,.10,.79)}
  {@const leave=ease(pour,.80,1)}
  {@const panScale=.60}
  {@const angle=-22*ease(pour,.015,.26)*Math.PI/180}
  {@const lipX=157+148*leave}
  {@const lipY=89-44*leave}
  {@const center=108+52*ease(p,.43,.57)}
  {@const top=144-6*ease(p,.43,.57)}
  {@const received=ease(pour,.23,.78)}
  {@const sprinkle=part(p,.53,.98)}
  <g transform="translate({center} {top+3}) scale(1.44 1.36)">{@render plate()}</g>
  {#if received>0}<g transform="translate({mix(140,center,received)} {top}) scale({.74*Math.sqrt(received)} {.67*Math.sqrt(received)}) translate(-146 -120)">{@render finishedSauce()}</g>{/if}
  {@render stream('M157 89Q160 113 140 144',.17,.77,pour,'#b34c31',4.9)}
  {#if leave<1}
    <g transform="translate({lipX} {lipY}) rotate({angle*180/Math.PI}) scale({panScale}) translate(-43 -120)">
      <Skillet />
      {#if slide<1}<g transform="translate({146-103*slide} 120) scale({1-slide} {Math.sqrt(1-slide)}) translate(-146 -120)">{@render finishedSauce()}</g>{/if}
    </g>
  {/if}
  {#each tubes as s (s.i)}
    {@const at=.23+.38*s.i/26}
    {@const slip=ease(pour,at-.20,at)}
    {@const f=part(pour,at,at+.18)}
    {@const dx=(103+66*s.x)*panScale*(1-slip)}
    {@const dy=(-3+15*s.y-3*(1-s.x*s.x))*panScale*(1-slip)}
    <g transform="translate({mix(lipX+dx*Math.cos(angle)-dy*Math.sin(angle),center+60*s.x,f)} {mix(lipY+dx*Math.sin(angle)+dy*Math.cos(angle),top-4+12*s.y-5*(1-s.x*s.x),f*f)}) rotate({s.angle+angle*180/Math.PI*(1-f)}) scale({mix(.90*panScale,.95,f)})">{@render tube(s.i,1)}</g>
  {/each}
  {#if p>.47}
    {@const sourceX=146-220*(1-ease(p,.47,.54))}
    {@render donor(sprinkle,sourceX,72,42)}
    {#each garnish as s (s.i)}
      {@const green=s.i>=9}
      <g transform="{feedPose(sprinkle,sourceX,72,42,s.x,s.y,s.i/11,green?183+10*(s.i-10):center+52*s.x,top-11+(green?-1:10*s.y))} rotate({green?50*(s.i-10)-13:s.angle}) scale({green?.72:.90})">
        {#if green}{@render leaf('basil',s.i,0)}{:else}{@render parmesan(s.i)}{/if}
      </g>
    {/each}
  {/if}
  <g transform="translate({center} {top-19})">{@render steam(p,.8*received)}</g>
{/snippet}

{#if step===10 || step===11}
  <defs>
    <g id="{id}-penne">{@render penne(1)}</g>
    <filter id="{id}-glaze" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="1.03 0 0 0 -.046 0 .76 0 0 -.10 0 0 .67 0 -.074 0 0 0 1 0" /></filter>
  </defs>
  {#if step===10}{@render toss()}{:else}{@render serve()}{/if}
{:else}{@render onHob()}{/if}
