<svelte:options namespace="svg" />
<script lang="ts">
  import StickBlender from './CannelloniWithPumpkinAndBechamelBlender.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { bowl, sieve, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { metalTray } from './WarmRoastAsparagusSaladFood.svelte';
  import { hotPad } from './LambTagineFood.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { stream } from './CarbonaraFood.svelte';
  import { bits, morsel, puree, surface, soupBowl } from './MoroccanCarrotSoupFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const water='#a6cbce';
</script>

{#snippet blend()}
  {@const lift=ease(p,.018,.185)}
  {@const tilt=32*ease(p,.12,.246)}
  {@const a=tilt*Math.PI/180}
  {@const leave=ease(p,.348,.417)}
  {@const sx=mix(1,.56,lift)}
  {@const sy=mix(1,.48,lift)}
  {@const lipX=mix(277,162,lift)-70*leave}
  {@const lipY=mix(115,82,lift)-42*leave}
  {@const waterT=part(p,.364,.56)}
  {@const wet=ease(waterT,.25,.74)}
  {@const down=ease(p,.508,.608)-ease(p,.894,.985)}
  {@const motor=part(p,.60,.902)}
  {@const spin=2*Math.PI*1.6*motor}
  {@const smooth=ease(p,.60,.892)}
  {@const bx=175+34*(1-lift)}
  {@const by=125}
  {@const toolX=bx+33*Math.sin(spin)}
  {#if lift<1}<g transform="translate(160 166) scale(1.46)" opacity={1-lift}>{@render hotPad()}</g>{/if}
  <g transform="translate({bx} {by}) scale(1.24)" opacity={lift}>{@render bowl()}
    {@render surface(id+'-water',wet*.71,water)}
    {@render surface(id+'-smooth',smooth*.94,puree)}
  </g>
  {#if leave<1}<g transform="translate({lipX} {lipY}) rotate({tilt}) scale({sx} {sy}) translate(-277 -115)" opacity={1-leave}>{@render metalTray()}</g>{/if}
  {#each bits as b (b.i)}
    {@const at=.136+.0036*((b.i*17)%46)}
    {@const slide=ease(p,at-.075,at)}
    {@const drop=part(p,at,at+.076)}
    {@const u=(b.tx-277)*sx*(1-slide)}
    {@const v=(b.ty-115)*sy*(1-slide)}
    {@const grind=ease(p,.600+.00175*(b.i%35),.74+.0032*b.i)}
    {@const x=bx+59*(b.x*Math.cos(spin)-b.y*Math.sin(spin))*(1-grind)}
    {@const y=by+10*(b.y*Math.cos(spin)+b.x*Math.sin(spin))*(1-grind)}
    {#if grind<1}<g transform="translate({mix(lipX+u*Math.cos(a)-v*Math.sin(a),x,drop)} {mix(lipY+v*Math.cos(a)+u*Math.sin(a),y,drop*drop)}) rotate({b.angle+tilt*(1-drop)+spin*12}) scale({mix(sx,.97,drop)*(1-grind)})">{@render morsel(b,1,1)}</g>{/if}
  {/each}
  {#if p>=.354 && waterT<1}<g opacity={ease(p,.354,.369)}>{@render cupPour(waterT,193,124,water,.42,48)}</g>{/if}
  {#if down>0}
    <clipPath id="{id}-immersion"><rect width="320" height={by+8-6*smooth}/></clipPath>
    <g clip-path="url(#{id}-immersion)"><g transform="translate({toolX} {89+52*down+2*Math.sin(spin)}) rotate({9+6*Math.cos(spin)}) scale(.98)" opacity={ease(down,0,.32)}><StickBlender/></g></g>
    <path d="M{toolX-11} {by+8-6*smooth}q8 3 19 -.5 m-28 3q11 5 25 0" fill="none" stroke="#fbc17e" stroke-width="2.3" opacity={ease(down,.76,1)*(.5+.45*Math.sin(spin*3))}/>
  {/if}
{/snippet}

{#snippet strain()}
  {@const set=ease(p,.025,.211)}
  {@const tip=28*ease(p,.15,.315)}
  {@const out=ease(p,.44,.53)}
  {@const lipX=mix(175+71*1.24,166,set)-24*out}
  {@const lipY=mix(125,57,set)-5*out}
  {@const size=mix(1.24,.68,set)}
  {@const feed=ease(p,.247,.454)}
  {@const drain=.32*ease(p,.274,.51)+.68*ease(p,.51,.925)}
  {@const press=part(p,.508,.91)}
  {@const sweep=3*Math.PI*press}
  {@const clear=ease(p,.929,.995)}
  {@const bowlX=175+25*(1-set)}
  {@const meshX=bowlX+20*clear}
  {@const meshY=82-36*clear}
  <g transform="translate({bowlX} 136) scale(1.16)" opacity={set}>{@render soupBowl(id+'-filtered',.94*drain,puree)}</g>
  {#each [-18,-5,9,20] as dx,i (dx)}
    {@const flow=(ease(p,.266+i*.007,.318+i*.007)-ease(p,.84+i*.014,.913+i*.008))}
    {#if flow>0}<path d="M{bowlX+dx} {meshY+33-Math.abs(dx)*.08} q{dx*.09} 11 {dx*.15} {20+(1-drain)*10+Math.abs(dx)*.08}" fill="none" stroke={puree} stroke-width={(1.7+(1+.4*Math.sin(sweep*2))*1.4)*flow}/>{/if}
  {/each}
  <g transform="translate({meshX} {meshY}) scale(.89)" opacity={set*(1-clear)}>
    {@render sieve()}
    {#if feed>0}
      {@const pulp=Math.max(0,feed-.96*drain)}
      <ellipse cx={3*Math.sin(sweep)*(1-drain)} cy=".3" rx={53*Math.sqrt(pulp)} ry={9*Math.sqrt(pulp)} fill={puree} stroke="#b56230" stroke-width="1"/>
      {#each bits.slice(0,13) as b (b.i)}<path d="M-1.6 .8q-.3 -2 2.8 -1.7" transform="translate({b.x*37*Math.sqrt(pulp)+4*drain} {b.y*5+Math.sin(sweep)*2}) rotate({b.angle})" fill="none" stroke="#a66538" stroke-width="1.6" opacity={feed}/>{/each}
    {/if}
  </g>
  {#if out<1}<g transform="translate({lipX} {lipY}) rotate({tip}) scale({size}) translate(-71 0)" opacity={1-out}>
    {@render soupBowl(id+'-pour',.94*(1-feed),puree)}
  </g>{/if}
  {@render stream(`M${lipX} ${lipY} Q${lipX+4} ${lipY+6} ${bowlX+2} ${meshY}`, .215,.475,p,puree,7.2)}
  {#if p>=.49 && p<.949}
    {@const touch=ease(p,.49,.539)-ease(p,.903,.949)}
    <g opacity={touch}><WoodenSpoon x={175+28*Math.sin(sweep)} y={79-18*(1-touch)+2.6*Math.cos(sweep)} angle={22+8*Math.sin(sweep)}/></g>
  {/if}
{/snippet}

{#if step===8}{@render blend()}{:else}{@render strain()}{/if}
