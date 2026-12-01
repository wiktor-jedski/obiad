<svelte:options namespace="svg" />
<script lang="ts">
  import { burner, measuringCup } from './CarbonaraFood.svelte';
  import { jug } from './AjiFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { pot, bubbles, stream } from './OssobucoFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { part, ease, mix, sieve } from './ZucchiniKitchen.svelte';
  import { bits, brothColor, cover, rice, stock, vegetables } from './BeefMandiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
</script>

{#snippet strain()}
  {@const tilt=ease(p,.02,.22)}
  {@const pour=part(p,.19,.68)}
  {@const retreat=ease(p,.68,.85)}
  {@const remove=ease(p,.80,.98)}
  {@const size=.50}
  {@const a=30*tilt*Math.PI/180}
  {@const sx=149-5*retreat}
  {@const sy=76-4*retreat}
  {@const level=ease(p,.26,.76)}
  <g transform="translate(176 157) scale(.91)">
    {@render jug(level,1,0)}
    <path d="M16 -21 h6 m-10 9 h9 m-6 9 h5 m-9 9 h8" fill="none" stroke="#526765" stroke-width="1.8"/>
  </g>
  {@render stream(176,121,176,157+.91*(31-54*level),brothColor,5.3,ease(p,.245,.32)-ease(p,.71,.79))}
  <g transform="translate({176+14*remove} {94-14*remove}) scale(.78 .73)" opacity={1-remove}>{@render sieve()}</g>
  {#if retreat<1}
    <g transform="translate({sx} {sy}) rotate({30*tilt}) scale({size}) translate(-260 -93)" opacity={1-retreat}>
      {@render pot('#776451')}
      {#if pour<1}<g transform="translate({90*(1-Math.sqrt(1-pour))} 0)">{@render stock(1-pour)}</g>{/if}
    </g>
    {@render stream(sx,sy,161,94,brothColor,6.2,ease(p,.15,.23)-ease(p,.62,.70))}
  {/if}
  {#each vegetables as s (s.i)}
    {@const delay=(s.i%15)*.027}
    {@const slide=1-ease(pour,delay,delay+.27)}
    {@const fall=part(pour,delay+.27,delay+.57)}
    {@const dx=(-100+82*s.x)*size*slide}
    {@const dy=15*s.y*size*slide}
    <g opacity={1-remove} transform="translate({mix(sx+dx*Math.cos(a)-dy*Math.sin(a),176+36*s.x+14*remove,fall)} {mix(sy+dx*Math.sin(a)+dy*Math.cos(a),94+4.9*s.y-14*remove,fall*fall)}) rotate({s.angle}) scale({.59+.20*fall})">{@render bits(s.i,1)}</g>
  {/each}
{/snippet}
{#snippet returnBroth()}
  {@const first=part(p,.02,.40)}
  {@const second=part(p,.52,.96)}
  {@const more=ease(p,.38,.53)}
  {@const flow1=ease(first,.19,.29)-ease(first,.64,.76)}
  {@const flow2=ease(second,.19,.29)-ease(second,.68,.78)}
  {@const filled=ease(first,.22,.71)}
  {@const filled2=ease(second,.22,.73)}
  {@const move=ease(p,.30,.42)}
  {@render pot('#827061')}{@render stock(.56*filled+.44*filled2)}
  <!-- First full cup; a second measure is short and receives a splash of water before it also goes into the pot. -->
  {#if first<1}
    <g transform="translate({124-94*ease(first,.76,1)} {49-37*ease(first,.76,1)}) rotate({-64*(ease(first,.035,.20)-ease(first,.76,.96))}) scale(.89) translate(27 25)" opacity={1-ease(first,.77,1)}>{@render measuringCup(1-filled,brothColor)}</g>
  {/if}
  {@render stream(124,49,139,94,brothColor,5.6,flow1)}
  <g transform="translate({213+12*(1-move)+12*ease(second,.80,1)} {52-6*ease(second,.80,1)}) rotate({-66*(ease(second,.04,.22)-ease(second,.80,.98))}) scale(.91) translate(27 25)" opacity={move*(1-ease(second,.82,1))}>
    {@render measuringCup((.39+.34*more)*(1-filled2),'#bf975e')}
  </g>
  {@render stream(213,52,185,93,'#bf975e',4.8,flow2)}
  {#if p>.30 && p<.58}
    {@const water=part(p,.30,.58)}
    <g opacity={ease(water,0,.17)-ease(water,.82,1)} transform="translate(249 31) rotate({-63*ease(water,.1,.29)}) scale(.41) translate(27 25)">{@render measuringCup(.7*(1-more),'#aacfd1')}</g>
    {@render stream(249,31,237,80-9*more,'#a4ced2',3.3,ease(p,.38,.411)-ease(p,.50,.53))}
  {/if}
{/snippet}
{#snippet rollingBoil(strength:number)}
  <g opacity={strength} fill="none" stroke="#ffe3aa" stroke-width="2">
    {#each [[104,91],[126,100],[146,81],[167,108],[189,87],[217,96]] as b,i (b)}
      {@const f=(p*7+i*.41)%1}
      <ellipse cx={b[0]} cy={b[1]-2*f} rx={2.6+4*f} ry={1.6+2.6*f} opacity={1-.58*f}/>
    {/each}
  </g>
{/snippet}
{#snippet saltBoil()}
  {@const hot=ease(p,.36,.91)}
  {@render burner(160,180,.35+.65*hot)}{@render pot()}{@render stock(1)}{@render rice(0,0,.08*hot*Math.sin(p*24))}
  {#if p<.53}<g opacity={1-ease(p,.40,.53)}>{@render shaker(153,false,part(p,0,.50))}</g>{/if}
  {#each vegetables as s (s.i)}
    {@const f=part(p,.045+s.i*.006,.15+s.i*.006)}
    {#if f>0 && f<1}<path d="m-1 0 1.1 -1.3 1.4 1.1 -1.1 1.2Z" fill="#fff2d6" stroke="none" transform="translate({mix(153+4*Math.sin(p*39),155+41*s.x,f)} {mix(62,94+s.y*11,f*f)})" />{/if}
  {/each}
  {@render bubbles(p,160,93,82,17,hot)}
  {@render rollingBoil(hot)}
  <g opacity={hot}>{@render steam(130,73,p)}{@render steam(175,70,p+.24)}{@render steam(204,73,p+.4)}</g>
{/snippet}
{#snippet lowCovered()}
  {@const low=ease(p,.035,.25)}
  {@const closed=ease(p,.19,.42)-ease(p,.75,.93)}
  {@const cook=ease(p,.40,.77)}
  {@render burner(160,180,1-.70*low)}{@render pot('#b48746')}{@render stock(1-.99*cook)}{@render rice(cook)}
  {#if cook<1}{@render bubbles(p,160,93,82,17,(1-.67*low)*(1-closed))}{/if}
  {@render rollingBoil((1-low)*(1-closed))}
  <g opacity={(1-closed)*(.55+.35*cook)}>{@render steam(135,70,p)}{@render steam(188,69,p+.31)}</g>
  {@render cover(closed,-1)}<g opacity={.69*closed}>{@render steam(241,89,p)}</g>
{/snippet}
{#if step===13}{@render strain()}{:else if step===14}{@render returnBroth()}{:else if step===16}{@render saltBoil()}{:else if step===17}{@render lowCovered()}{/if}
