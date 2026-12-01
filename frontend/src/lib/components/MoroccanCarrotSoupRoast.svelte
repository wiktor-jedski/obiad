<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import Mitts from './FrenchOnionSoupMitts.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { seasoning } from './ChickenHandiFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { metalTray } from './WarmRoastAsparagusSaladFood.svelte';
  import { hotPad } from './LambTagineFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { bits, morsel, roastedTray } from './MoroccanCarrotSoupFood.svelte';
  let { step, progress:p }: { step:number; progress:number } = $props();
  const bowlSize=1.28;
</script>

{#snippet toss()}
  {@const t=part(p,.55,.95)}
  {@const jump=Math.abs(Math.sin(t*2*Math.PI))}
  {@const angle=2*Math.PI*t}
  {@const coat=ease(p,.405,.505)}
  {@const gather=ease(t,0,.8)}
  <g transform="translate({5*Math.sin(angle)} {-7*jump}) rotate({-6*Math.sin(angle)} 160 121)">
    <g transform="translate(160 121) scale({bowlSize})">{@render bowl()}
      {#each bits as b (b.i)}
        {@const garlic=b.kind==='garlic'}
        {@const onion=b.kind==='onion'}
        {@const baseX=garlic?30+11*(Math.floor(b.i/12)%2):onion?19+b.x*24:-16+b.x*35}
        {@const baseY=garlic?-6+8*Math.floor(b.i/24):b.y*9.5}
        {@const x=mix(baseX,55*(b.x*Math.cos(angle)-b.y*Math.sin(angle)),gather)}
        {@const y=mix(baseY,10*(b.y*Math.cos(angle)+b.x*Math.sin(angle)),gather)}
        <g transform="translate({x} {y-(7+b.i%6*2.7)*jump}) rotate({b.angle+360*t}) scale(.82)">{@render morsel(b,0,coat*(gather+.25*(1-gather)))}</g>
      {/each}
    </g>
    <g transform="translate(14 0)" opacity={1-gather}>
      {@render seasoning('cumin',part(p,.005,.21),110,118,gather)}
      {#if p>=.095}{@render seasoning('coriander',part(p,.095,.30),177,120,gather)}{/if}
      {#if p>=.245}{@render seasoning('salt',part(p,.245,.414),147,124,gather)}{/if}
    </g>
    <path d="M145 118q6 -3 13 -.5t18 -.8m-21 6q6 2 12 .2" stroke="#e7b74e" stroke-width="2.5" fill="none" opacity={coat*(1-gather)}/>
  </g>
  {#if p>=.386 && p<.58}<g opacity={ease(p,.386,.402)}>{@render oilBottle(.32*part(p,.389,.58))}</g>{/if}
{/snippet}

{#snippet spread()}
  {@const lift=ease(p,.025,.22)}
  {@const away=ease(p,.44,.53)}
  {@const angle=52*ease(p,.11,.31)}
  {@const a=angle*Math.PI/180}
  {@const lipX=mix(160+71*bowlSize,145,lift)-63*away}
  {@const lipY=mix(121,69,lift)-49*away}
  {@const size=mix(bowlSize,.75,lift)}
  {@const time=2*part(p,.52,.946)}
  {@const stroke=Math.min(1,Math.floor(time))}
  {@const f=time-stroke}
  <g transform="translate(0 {135*(1-lift)})">{@render metalTray()}</g>
  {#if away<1}<g transform="translate({lipX} {lipY}) rotate({angle}) scale({size}) translate(-71 0)" opacity={1-away}>{@render bowl()}</g>{/if}
  {#each bits as b (b.i)}
    {@const at=.185+.0036*((b.i*17)%46)}
    {@const slide=ease(p,at-.075,at)}
    {@const fall=part(p,at,at+.096)}
    {@const u=(55*b.x-71)*size*(1-slide)}
    {@const v=10*b.y*size*(1-slide)}
    {@const group=b.tx<155?0:1}
    {@const push=ease(time,group+.15+.15*Math.abs(b.x),group+.72+.13*Math.abs(b.x))}
    {@const tx=mix(155+29*b.x,b.tx,push)}
    {@const ty=mix(121+9*b.y,b.ty,push)}
    <g transform="translate({mix(lipX+u*Math.cos(a)-v*Math.sin(a),tx,fall)} {mix(lipY+v*Math.cos(a)+u*Math.sin(a),ty,fall*fall)}) rotate({b.angle+(1-fall)*angle}) scale({mix(.82*size,1,fall)})">{@render morsel(b,0,1)}</g>
  {/each}
  {#if p>=.5 && p<.985}
    {@const reach=ease(f,.15,.78)}
    {@const returnToPile=ease(f,.80,1)}
    {@const down=ease(f,0,.13)-ease(f,.77,.94)}
    <g opacity={ease(p,.50,.53)-ease(p,.94,.985)}><WoodenSpoon x={155+(stroke?96:-92)*reach*(1-returnToPile)} y={122-18*(1-down)-7*Math.sin(reach*Math.PI)} angle={22+(stroke?-21:21)*reach}/></g>
  {/if}
{/snippet}

{#snippet oven()}
  {@const loading=step===6}
  {@const insert=loading?ease(p,.13,.37):1-ease(p,.24,.53)}
  {@const ovenIn=loading?ease(p,0,.15):1-ease(p,.53,.73)}
  {@const door=loading?1-ease(p,.39,.55):ease(p,.035,.23)}
  {@const roast=loading?ease(p,.50,.94):1}
  {@const front=loading?ease(p,.015,.15):1-ease(p,.53,.73)}
  {@const cx=160}
  {@const cy=mix(115+31*front,114,insert)}
  {@const sx=mix(1,.67,insert)}
  {@const sy=mix(1-.24*front,.29,insert)}
  {@const grip=loading?ease(p,.014,.095)-ease(p,.33,.382):ease(p,.18,.241)-ease(p,.69,.79)}
  {#snippet load()}
    <g transform="translate({cx} {cy}) scale({sx} {sy}) translate(-160 -115)">{@render roastedTray(roast)}</g>
    <g transform="translate({cx} {cy}) scale({1.22*sx} {.88*sx})"><Mitts {grip}/></g>
  {/snippet}
  <g transform="translate(0 {-12*(1-ovenIn)})" opacity={ovenIn}>
    <KitchenOven heat={1} {door} setting="180°C" timing="10–12 min">
      {#if insert>=1}{@render load()}{/if}
    </KitchenOven>
  </g>
  {#if insert<1}
    {#if !loading}<g transform="translate(160 166) scale(1.46)" opacity={1-insert}>{@render hotPad()}</g>{/if}
    {@render load()}
  {/if}
  {#if !loading}<g transform="translate(160 {cy-18})">{@render steam(p,(1-insert)*(1-ease(p,.60,.96)))}</g>{/if}
{/snippet}

{#if step===4}{@render toss()}{:else if step===5}{@render spread()}{:else}{@render oven()}{/if}
