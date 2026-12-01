<svelte:options namespace="svg" />

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { dish } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { portions } from './MeatballsInTomatoSauceWithMozzarellaFood.svelte';
  import { butter } from './PaprikaCreamPorkStewFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { bubbles, cupPour, stream } from './OssobucoFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { hob, fat, fond, onions, sauce, leaf, boule, sidePlate, spoonPour, syrupCrock, balls, restX, restY, mustardColor, syrupColor } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';

  let {step,progress:p}: {step:number;progress:number}=$props();
  const crystals=sites(36);
</script>

{#snippet carry(f:number,sx:number,sy:number,tx:number,ty:number,from:number,to:number,wet=false)}
  {@const move=ease(f,.17,.80)}
  {@const size=mix(from,to,move)}
  {@const x=mix(sx,tx,move)}
  {@const y=mix(sy,ty,move)-29*Math.sin(Math.PI*move)}
  <g transform="translate({x} {y}) scale({size})">{@render boule(1,wet?.66*ease(f,.77,.94):0)}</g>
  {#if f>0 && f<1}
    {@const hold=ease(f,.015,.17)-ease(f,.81,.98)}
    {@const jawY=y-23*(1-hold)}
    <g transform="translate({x} {jawY}) scale({size}) rotate({mix(-117,-9,ease(jawY,45,95))})" opacity={Math.min(1,hold*4)}>{@render tongs(.5+.7*(1-hold))}</g>
  {/if}
{/snippet}

{#snippet stir(t:number,cycles=2)}
  {@const down=ease(t,0,.10)-ease(t,.90,1)}
  {@const a=2*cycles*Math.PI*part(t,.10,.9)}
  {#if down>0}<g opacity={Math.min(1,4*down)}><WoodenSpoon x={146+50*Math.cos(a)} y={120+12*Math.sin(a)-38*(1-down)} angle={26+15*Math.cos(a)} /></g>{/if}
{/snippet}

{#snippet brownAndReserve()}
  {@const loading=part(p,.02,.28)}
  {@const tilt=24*(ease(loading,.02,.29)-ease(loading,.78,1))}
  {@const phi=tilt*Math.PI/180}
  {@const leave=ease(loading,.78,1)}
  {@const bx=79-65*leave}
  {@const by=52-30*leave}
  {@const turning=7*part(p,.28,.63)}
  {@const taking=7*part(p,.65,.975)}
  {@render hob(.94)}{@render fat(0)}{@render fond(0,ease(p,.29,.64))}
  {#if leave<1}<g transform="translate({bx} {by}) rotate({tilt}) scale(.57) translate(-160 -122)" opacity={1-leave}>{@render dish()}</g>{/if}
  <g opacity={ease(p,.54,.64)}>{@render sidePlate(false)}</g>
  {@render bubbles(p,146,120,80,23,.64*ease(p,.08,.28)*(1-ease(p,.78,.96)))}
  {#each balls as xy,i (xy)}
    {#if p<.65}
      {@const start=.06+.27*(1-(portions[i][0]-82)/155)}
      {@const slide=ease(loading,start,start+.18)}
      {@const land=ease(loading,start+.15,start+.46)}
      {@const landedAt=mix(.02,.28,start+.46)}
      {@const sx=mix(.57*(portions[i][0]-160),59,slide)}
      {@const sy=mix(.57*(portions[i][1]-122),4,slide)}
      {@const roll=ease(turning-i,.13,.81)}
      {@const lift=Math.sin(roll*Math.PI)}
      {@const x=mix(bx+sx*Math.cos(phi)-sy*Math.sin(phi),xy[0],land)+4*lift}
      {@const y=mix(by+sx*Math.sin(phi)+sy*Math.cos(phi),xy[1],land*land)-6*lift}
      <g transform="translate({x} {y}) scale({mix(.57,.93,land)}) rotate({tilt*(1-land)+360*roll})">{@render boule(.25*ease(p,landedAt,landedAt+.09)+.75*ease(roll,.08,.78))}</g>
      {#if turning>i && turning<i+1}
        {@const grip=ease(turning-i,0,.14)-ease(turning-i,.82,1)}
        <g transform="translate({x} {y-20*(1-grip)}) rotate({-14+22*lift}) scale(.9)" opacity={Math.min(1,4*grip)}>{@render tongs(.6+.65*(1-grip))}</g>
      {/if}
    {:else}
      {@render carry(taking-i,xy[0],xy[1],restX(xy[0]),restY(xy[1]),.93,.61)}
    {/if}
  {/each}
{/snippet}

{#snippet meltButter()}
  {@const tip=ease(p,.08,.3)}
  {@const drop=ease(p,.27,.46)}
  {@const melt=ease(p,.46,.94)}
  {@const away=ease(p,.34,.52)}
  {@render hob(.6)}{@render fat(melt)}{@render fond()}
  {#if away<1}<g transform="translate({121-34*away} {74-30*away}) rotate({34*tip}) scale(.91)" opacity={1-away}>{@render spoon()}</g>{/if}
  {#if melt<1}<g transform="translate({121+10*drop} {mix(71,119,drop)}) rotate({17*drop}) scale({.78*(1-melt)} {.83*(1-melt)})">{@render butter()}</g>{/if}
  {@render bubbles(p,146,120,75,22,.55*melt)}
{/snippet}

{#snippet soften()}
  {@const enter=part(p,.015,.40)}
  {@const stirring=part(p,.35,.96)}
  {@const spin=4*Math.PI*part(stirring,.1,.9)}
  {@const soft=ease(p,.43,.89)}
  {@render hob(.58)}{@render fat(1,.26*soft)}{@render fond()}
  {@render onions(soft,.75*soft,spin,0,enter)}
  <g transform="translate(137 87)">{@render steam(p,.52*soft)}</g>
  {@render stir(stirring)}
{/snippet}

{#snippet sugar()}
  {@const t=part(p,.04,.68)}
  {@const leave=ease(p,.57,.72)}
  {@const tip=43*ease(t,.06,.36)}
  {@const spoonX=106+65*ease(t,.19,.82)}
  {@const amber=ease(p,.59,.95)}
  {@render hob(.55)}{@render fat(1,.26+.61*amber)}{@render fond()}{@render onions(1,.75)}
  {#each crystals as v (v.i)}
    {@const start=.15+.47*v.i/crystals.length}
    {@const drop=ease(t,start,start+.26)}
    {@const gone=ease(p,.58+.18*v.i/crystals.length,.77+.18*v.i/crystals.length)}
    {@const dx=106+65*ease(start,.19,.82)+7}
    {#if drop>0 && gone<1}<path d="M-1.6 -1.7 l3 -.4 1 2.4 -1.4 1.4 -2.6 -.7Z" fill={v.i%2?'#a96735':'#c2894f'} stroke="#80532e" stroke-width=".6" transform="translate({mix(dx,dx+18*v.x,drop)} {mix(66,119+13*v.y,drop*drop)}) rotate({v.angle+90*drop}) scale({1-.8*gone})" opacity={1-gone} />{/if}
  {/each}
  {#if leave<1}<g transform="translate({spoonX+18*leave} {62-26*leave}) rotate({tip}) scale(.88)" opacity={1-leave}>
    {@render spoon()}
    <g transform="scale({1-ease(t,.17,.75)})"><path d="M-12 0 q0 -6 6 -7 q4 -4 9 -3 q6 -.5 9 4 q-4 5 -19 8Z" fill="#b67a46" stroke="#926038" stroke-width="1" /><path d="m-7 -4 1 -1 m4 0 2 -1 m2 2 1 -1" stroke="#e1ab6b" /></g>
  </g>{/if}
  {@render bubbles(p,146,121,71,20,.43*amber)}
{/snippet}

{#snippet deglaze()}
  {@const pour=part(p,.02,.42)}
  {@const wet=ease(pour,.25,.79)}
  {@const scrub=part(p,.39,.94)}
  {@const sweep=part(scrub,.09,.91)}
  {@const reach=ease(scrub,0,.10)-ease(scrub,.90,1)}
  {@render hob(.58)}{@render fat(1,.87)}
  {#if wet>0}<ellipse cx={mix(115,146,wet)} cy="120" rx={86*Math.sqrt(wet)} ry={26*Math.sqrt(wet)} fill={`hsl(${41-6*sweep} 47% ${72-18*sweep}%)`} fill-opacity={.69+.31*sweep} stroke="none" />{/if}
  {@render fond(sweep)}{@render onions(1,.75,.30*Math.sin(4*Math.PI*sweep))}
  {#if pour<1}<g opacity={1-ease(pour,.82,1)}>{@render cupPour(pour,108,68,115,120,'#e6dcaa',.125,.78)}</g>{/if}
  {#if reach>0}
    {@const x=62+168*sweep}
    <path d="M{x-21*reach} {120+7*Math.sin(6*Math.PI*sweep)} q11 4 19 0" stroke="#e4c386" fill="none" opacity={.8*reach} />
    <g opacity={Math.min(1,3*reach)}><WoodenSpoon {x} y={122+7*Math.sin(6*Math.PI*sweep)-30*(1-reach)} angle={42-15*sweep} /></g>
  {/if}
  <g transform="translate(123 96)">{@render steam(p,.65*wet)}</g>
{/snippet}

{#snippet addCondiments()}
  {@const mustard=part(p,.01,.34)}
  {@const syrup=part(p,.31,.67)}
  {@const load=ease(syrup,.015,.19)}
  {@const carry=ease(syrup,.19,.52)}
  {@const ribbon=part(syrup,.52,1)}
  {@const fold=part(p,.63,.97)}
  {@render hob(.56)}
  {@render sauce(0,0,0,2*Math.PI*part(fold,.1,.9),ease(mustard,.38,.77),ease(ribbon,.38,.77),ease(fold,.1,.9))}
  {#if mustard<1}{@render spoonPour(mustard,120,114,mustardColor,false)}{/if}
  {#if p>=.31 && syrup<1}
    <g transform="translate(78 52) scale(.86)" opacity={1-ease(syrup,.79,.99)}>{@render syrupCrock(1-.24*load)}</g>
    {#if syrup<.52}
      <g transform="translate({mix(78,167,carry)} {mix(39+13*load,76,carry)-17*Math.sin(Math.PI*carry)}) scale(.84) translate(12 -3)">
        {@render spoon()}<ellipse rx={11*load} ry={4.6*load} fill={syrupColor} stroke="none" transform="rotate(-21)" />
      </g>
    {:else}{@render spoonPour(ribbon,167,125,syrupColor,true)}{/if}
  {/if}
  {@render stir(fold,1)}
{/snippet}

{#snippet addStock()}
  {@const stock=part(p,.01,.47)}
  {@const beer=part(p,.45,.77)}
  {@const drop=ease(p,.77,.94)}
  {@const tip=ease(beer,.05,.22)-ease(beer,.80,.97)}
  {@const flow=ease(beer,.22,.33)-ease(beer,.71,.83)}
  {@const level=.20*(1-ease(beer,.23,.80))}
  {@render hob(.56)}{@render sauce(.85*ease(stock,.24,.8)+.15*ease(beer,.23,.80),0)}
  {#if stock<1}<g opacity={1-ease(stock,.82,1)}>{@render cupPour(stock,110,66,119,120,'#a97345',1,.84)}</g>{/if}
  {#if p>=.45 && beer<1}<g opacity={1-ease(beer,.83,1)}>
    {@render stream(128,70,133,123,'#dca748',4.4,flow)}
    <g transform="translate(128 70) rotate({-59*tip}) scale(.72) translate(27 25)">
      {@render measuringCup(level,'#dbad4b')}
      {#if level>0}<path d="M-15 {18-38*level} q3 -4 7 -1 q4 -3 8 .1 q4 -2 9 .6" fill="none" stroke="#f9edc9" stroke-width={3*(1-ease(beer,.50,.80))} />{/if}
    </g>
  </g>{/if}
  {#if p>=.73}
    {@const x=mix(156,196,drop)}
    {@const y=mix(57,134,drop*drop)}
    {@render leaf(x,y,18-30*drop)}
    {#if drop<.86}<g transform="translate({x-4-20*drop} {y-2-41*drop}) rotate(-41) scale(.66)" opacity={1-ease(drop,.02,.62)}>{@render tongs(.14+.8*drop)}</g>{/if}
  {/if}
{/snippet}

{#snippet dissolve()}
  {@const t=part(p,.02,.97)}
  {@const spin=4*Math.PI*part(t,.10,.9)}
  {@render hob(.55)}{@render sauce(1,ease(t,.17,.89),0,spin)}
  {@render leaf(196+4*Math.sin(spin),134-5*Math.sin(spin),-12+18*Math.sin(spin))}
  {@render stir(t)}
{/snippet}

{#snippet returnBalls()}
  {@const moving=7*part(p,.02,.90)}
  {@const exit=ease(p,.91,.99)}
  {@render hob(.50)}{@render sauce(1,1)}{@render leaf()}
  <g transform="translate({45*exit} {-35*exit})" opacity={1-exit}>{@render sidePlate(false)}</g>
  {#each balls as xy,i (xy)}
    {@render carry(moving-i,restX(xy[0]),restY(xy[1]),xy[0],xy[1],.61,.93,true)}
  {/each}
{/snippet}

{#if step>=8 && step<=14}{@render sidePlate()}{/if}
{#if step===7}{@render brownAndReserve()}
{:else if step===8}{@render meltButter()}
{:else if step===9}{@render soften()}
{:else if step===10}{@render sugar()}
{:else if step===11}{@render deglaze()}
{:else if step===12}{@render addCondiments()}
{:else if step===13}{@render addStock()}
{:else if step===14}{@render dissolve()}
{:else if step===15}{@render returnBalls()}{/if}
