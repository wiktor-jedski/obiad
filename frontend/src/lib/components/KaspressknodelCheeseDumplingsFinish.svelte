<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import Skillet from './Skillet.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { burner, fat } from './CarbonaraFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { butter } from './BeefStroganoffFood.svelte';
  import { steam } from './PotatoSaladFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { board, bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { boardPlaces, panPlaces, crumbMix, dumpling } from './KaspressknodelCheeseDumplingsFood.svelte';

  let {step, progress:p}: {step:number; progress:number} = $props();
  const plated=[[-27,-2],[27,-1],[0,9]];
  const stock='#e4ba70';
</script>

{#snippet roll()}
  {@const clock=3*part(p,.015,.96)}
  {@const n=Math.min(2,Math.floor(clock))}
  {@const f=clock-n}
  {@const remaining=1-(n+ease(f,.12,.32))/3}
  {@const exit=ease(p,.94,1)}
  {@render board()}
  <g transform="translate({74-135*exit} 115) scale(.69 .74)">{@render bowl()}{#if remaining>0}<g transform="scale({.96*Math.cbrt(remaining)} {.84*Math.sqrt(remaining)})">{@render crumbMix(1,1)}</g>{/if}</g>
  {#each boardPlaces as d,i (d)}
    {@const t=part(clock-i)}
    {@const take=ease(t,.06,.22)}
    {@const onto=ease(t,.2,.44)}
    {@const roll=ease(t,.42,.95)}
    {@const round=ease(t,.43,.70)}
    {@const x=mix(75+49*onto,d[0],roll)}
    {@const y=mix(117+21*onto-20*Math.sin(Math.PI*onto),d[1],roll)}
    {#if t>0 && t<.51}
      <g transform="translate({x+19*(1-take)+19*ease(t,.41,.51)} {y-3-21*(1-take)-25*ease(t,.41,.51)}) rotate({-17+29*onto}) scale(.85)" opacity={ease(t,0,.07)-ease(t,.43,.51)}>{@render spoon()}</g>
    {/if}
    {#if take>0}
      {#if round<1}<g transform="translate({x} {y-5-7*round}) rotate({-15+39*roll}) scale({take*(.37-.05*round)} {take*(.54+.05*round)})" opacity={1-round}>{@render crumbMix(1,1)}</g>{/if}
      {#if round>0}<g transform="translate({x} {y}) rotate({(i%2?-1:1)*180*(roll-1)} 0 -17)" opacity={round}>{@render dumpling(0)}</g>{/if}
    {/if}
  {/each}
{/snippet}

{#snippet press()}
  {@const clock=3*part(p,.02,.94)}
  {@const n=Math.min(2,Math.floor(clock))}
  {@const t=clock-n}
  {@const reach=ease(t,0,.32)-ease(t,.69,.97)}
  {@const flat=ease(t,.32,.68)}
  {@render board()}
  {#each boardPlaces as d,i (d)}
    <g transform="translate({d[0]} {d[1]})">{@render dumpling(ease(clock-i,.32,.68))}</g>
  {/each}
  {#if reach>0}
    <g transform="translate({boardPlaces[n][0]+2+17*(1-reach)} {boardPlaces[n][1]-34+20*flat-24*(1-reach)}) rotate({-9+5*flat}) scale(1.02 .78)" opacity={Math.min(1,reach*3)}>{@render spatula()}</g>
  {/if}
{/snippet}

{#snippet fry()}
  {@const reframe=ease(p,.39,.5)}
  {@const size=mix(.82,1,reframe)}
  {@const cx=mix(124,146,reframe)}
  {@const cy=mix(134,120,reframe)}
  {@const melt=ease(p,.012,.16)}
  {@const bx=236+170*reframe}
  {@const by=68-21*reframe}
  {@const pickups=3*part(p,.11,.41)}
  {@const turns=3*part(p,.505,.86)}
  {#if reframe<1}<g transform="translate({bx} {by}) scale(.54) translate(-170 -125)">{@render board()}</g>{/if}
  <g transform="translate({cx} {cy}) scale({size}) translate(-146 -120)">
    {@render burner(146,173,.7)}<Skillet/>{@render fat(.44+.77*melt,.26)}
    {#if melt<1}<g transform="translate(144 119) scale({.73*(1-melt)})">{@render butter()}</g>{/if}
  </g>
  {#each panPlaces as d,i (d)}
    {@const pickup=part(pickups-i)}
    {@const move=ease(pickup,.17,.80)}
    {@const turnPhase=part(turns-i)}
    {@const turn=ease(turnPhase,.23,.78)}
    {@const arc=Math.sin(turn*Math.PI)}
    {@const x=mix(bx+.54*(boardPlaces[i][0]-170),cx+size*(d[0]-146),move)}
    {@const y=mix(by+.54*(boardPlaces[i][1]-125),cy+size*(d[1]-120)+5,move)-21*Math.sin(move*Math.PI)-24*arc}
    {@const scale=mix(.54,size*.96,move)}
    {@const gold=turn<.5?.14*ease(p,.39,.54):.95}
    {@const edge=turn<.5?.84*ease(p,.39,.55):.55+.45*ease(p,.77,.96)}
    {#if move===1}
      {#each [-21,-13,9,23] as dx,j (dx)}
        {@const b=(p*7+i*.24+j*.19)%1}
        <ellipse cx={x+dx*scale} cy={cy+size*(d[1]-120)+(j%2?7:-5)-3*b} rx={(1+2*b)*size} ry={(.7+1.3*b)*size} fill="none" stroke="#f2d998" stroke-width="1.15" opacity={(1-b)*ease(pickup,.8,1)}/>
      {/each}
    {/if}
    {#if (pickup>0 && pickup<1) || (turnPhase>0 && turnPhase<1)}
      {@const t=pickup<1?pickup:turnPhase}
      {@const under=ease(t,0,.18)-ease(t,.8,1)}
      <g transform="translate({x+17*(1-under)} {y-4-11*(1-under)}) rotate({-13*arc}) scale({scale})" opacity={Math.min(1,under*3)}>{@render spatula()}</g>
    {/if}
    <g transform="translate({x} {y-7*scale}) rotate({9*arc}) scale({scale} {scale*Math.max(.09,Math.abs(Math.cos(Math.PI*turn)))}) translate(0 7)">{@render dumpling(1,gold,edge,Number(turn>.5))}</g>
  {/each}
{/snippet}

{#snippet serve()}
  {@const load=3*part(p,.02,.49)}
  {@const swap=ease(p,.47,.59)}
  {@const ladling=2*part(p,.535,.91)}
  {@const pass=Math.min(1,Math.floor(ladling))}
  {@const t=ladling-pass}
  {@const dip=ease(t,.025,.18)}
  {@const scoop=ease(t,.18,.28)}
  {@const carry=ease(t,.28,.61)}
  {@const pour=ease(t,.67,.85)}
  {@const stream=ease(t,.60,.67)-ease(t,.84,.9)}
  {@const back=ease(t,.88,1)}
  {@const fill=(pass+pour)/2}
  {@const frame=ease(p,.91,.99)}
  {@const cx=mix(215,160,frame)}
  {@const cy=mix(135,124,frame)}
  {@const size=mix(1.07,1.42,frame)}
  {@const lipX=mix(83,158,carry-back)}
  {@const lipY=mix(59+26*dip,78,carry)-22*Math.sin(Math.PI*carry)-19*back}
  {#if swap<1}<g transform="translate({68-178*swap} 120) scale(.61) translate(-146 -120)"><Skillet/>{@render fat(.91,.32)}</g>{/if}
  {#if swap>0 && frame<1}<g transform="translate({71-145*(1-swap+frame)} 86) scale(.72) translate(-160 -112)"><SoupVessel fill={stock}/><path d="M113 111 q10 -6 22 -6 m27 17 q23 0 38 -5" stroke="#f6dba2" fill="none" stroke-width="1.9"/></g>{/if}
  <g transform="translate({cx} {cy+34*size}) scale({size*1.09} {size*.76})">{@render plate()}</g>
  <g transform="translate({cx} {cy}) scale({size} {size*.89})">
    {@render bowl()}
    {#if fill>0}<ellipse cx={-50*(1-Math.sqrt(fill))} cy={1-fill} rx={63*Math.sqrt(fill)} ry={13.6*Math.sqrt(fill)} fill={stock} stroke="#cda355" stroke-width=".9"/>
      <path d="M-54 -1 q5 -3 13 -4 m63 14 q15 -1 24 -4" stroke="#fff0bb" fill="none" stroke-width="1.6" opacity={fill}/>
    {/if}
  </g>
  {#each plated as d,i (d)}
    {@const f=part(load-i)}
    {@const move=ease(f,.17,.82)}
    {@const x=mix(68+.61*(panPlaces[i][0]-146),cx+d[0]*size,move)}
    {@const y=mix(120+.61*(panPlaces[i][1]+5-120),cy+(d[1]+4)*size,move)-29*Math.sin(Math.PI*move)+2*size*fill}
    {@const scale=mix(.61*.96,size*.79,move)}
    {#if f>0 && f<1}<g transform="translate({x+16*(1-ease(f,0,.17))+18*ease(f,.81,1)} {y-3-11*(1-ease(f,0,.17))-12*ease(f,.81,1)}) scale({scale})" opacity={ease(f,0,.13)-ease(f,.82,.99)}>{@render spatula()}</g>{/if}
    <g transform="translate({x} {y}) scale({scale})">{@render dumpling(1,.95,1,1)}
      {#if fill>0}<path d="M-19 -1 q15 8 33 2" fill="none" stroke="#f9d991" stroke-width="1.4" opacity={.8*fill}/>{/if}
    </g>
  {/each}
  {#if ladling>0 && ladling<2}
    {#if stream>0}<path d="M{lipX} {lipY} q5 15 1 {stream*(cy-lipY)}" fill="none" stroke={stock} stroke-width="4.7"/>{/if}
    <g transform="translate({lipX} {lipY}) rotate({34*pour*(1-back)}) scale(.88) translate(-2 1)" opacity={ease(ladling,0,.1)-ease(ladling,1.91,2)}><KitchenLadle full={scoop*(1-pour)} liquid={stock}/></g>
  {/if}
  <g opacity={ease(p,.31,.64)}>{@render steam(p,cx,cy-21*size)}</g>
{/snippet}

{#if step===10}{@render roll()}
{:else if step===11}{@render press()}
{:else if step===12}{@render fry()}
{:else if step===13}{@render serve()}{/if}
