<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, stream } from './CarbonaraFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { bowl, sieve, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { head, shell, stockColor, stockJug, pourJug } from './FishStewWithRouilleFood.svelte';
  import { stirAt } from './JamaicanPepperShrimpFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const shells=[[96,121,-13],[130,109,14],[175,111,135],[200,124,3],[149,134,156],[107,135,-18]];
  const dish={x:132,y:77,r:67,s:.75};
</script>

{#snippet scrap(i:number,brown:number)}{#if i%2===0}{@render head(brown)}{:else}{@render shell(brown)}{/if}{/snippet}
{#if step>=3 && step<=5}
  {@const load=step===3?part(p,.19,.53):1}
  {@const oil=step===3?ease(p,.04,.16):1}
  {@const brown=step===3?ease(p,.48,.92):1}
  {@const wine=step===4?ease(p,.17,.39):Number(step>4)}
  {@const reduce=step===4?ease(p,.43,.93):Number(step>4)}
  {@const stock=step===5?ease(p,.33,.74):0}
  {@const volume=wine*(1-2*reduce/3)+stock*1.3}
  {@const swirl=step===3?part(p,.48,.91):0}
  {@render burner(146,174,step===4?.94:.72)}<Skillet/>
  {#if oil>0}<ellipse cx="155" cy="120" rx={73*Math.sqrt(oil)} ry={22*Math.sqrt(oil)} fill="#bb9a53" stroke="#dcc36c" stroke-width="1.3"/>{/if}
  {#if volume>0}<ellipse cx="146" cy={121+2*reduce-3*stock} rx={Math.min(91,86*Math.sqrt(volume))} ry={Math.min(28,26*Math.sqrt(volume))} fill={`color-mix(in srgb,#edd49b,${stockColor} ${70*reduce}%)`} stroke="#b89058" stroke-width="1.4"/>{/if}
  {#if step===3 && load<1}<g transform={tipped(load,dish)} opacity={1-ease(load,.80,1)}>{@render plate()}</g>{/if}
  {#each shells as s,i (s)}
    {@const at=stirAt(s[0],s[1],swirl)}
    {@const pos=transfer(load,dish,(i%3-1)*34,(Math.floor(i/3)-.5)*15,at.x,at.y,i)}
    <g transform="translate({pos.x} {pos.y}) rotate({s[2]+pos.turn+360*swirl}) scale({.48+.13*pos.fall})">{@render scrap(i,brown)}</g>
  {/each}
  {#if step===3}
    {@render oilBottle(.30*part(p,0,.19))}
    {@render bubbles(p,146,120,68,17,.62*brown)}
    {#if p>.44 && p<.98}
      {@const dip=ease(p,.44,.49)-ease(p,.92,.98)}
      <g opacity={Math.min(1,dip*3)}><WoodenSpoon x={146+44*Math.cos(swirl*Math.PI*2)} y={120+12*Math.sin(swirl*Math.PI*2)-41*(1-dip)} angle={24+15*Math.cos(swirl*Math.PI*2)}/></g>
    {/if}
    <g opacity={ease(p,.51,.61)}>{@render clock(264,52,'5 min',swirl)}</g>
  {:else if step===4}
    {#if p<.53}{@render pourJug(part(p,0,.53),167,62,'#e9d39f',.60)}{/if}
    {@render bubbles(p,146,120,65-24*reduce,18-6*reduce,ease(p,.38,.48))}
    <g opacity={ease(p,.36,.52)}>{@render steam(141,88,p)}</g>
  {:else}
    {@render pourJug(p,164,62,stockColor,.80)}
    <g opacity=".55">{@render steam(136,91,p)}</g>
  {/if}
{:else if step===6}
  {@const tip=ease(p,.03,.19)-ease(p,.49,.59)}
  {@const wet=ease(p,.22,.52)}
  {@const exit=ease(p,.51,.65)}
  {@const lift=ease(p,.56,.74)}
  {@const tipOut=ease(p,.72,.83)}
  {@const stow=ease(p,.90,.98)}
  {@const sx=mix(166,246,lift)+43*stow}
  {@const sy=mix(88,87,lift)-29*Math.sin(Math.PI*lift)-18*stow}
  <g transform="translate(166 152) scale(1.47)">{@render stockJug(.97*wet,stockColor)}</g>
  <g transform="translate(262 143) scale(.61 .74)">{@render bowl()}</g>
  {@render stream('M166 107 Q165 124 163 145',.22,.55,p,stockColor,4.7)}
  <g transform="translate({sx} {sy}) rotate({57*tipOut}) scale(-.61 .61)" opacity={1-stow}>{@render sieve()}</g>
  <g transform="translate({138-6*exit} {77-6*exit}) rotate({24*tip}) scale(.48) translate(-97 0) scale(-1 1) translate(-146 -120)" opacity={1-exit}>
    <Skillet/>{#if wet<1}<ellipse cx={146-64*wet} cy="121" rx={90*(1-wet)} ry={27*(1-wet)} fill={stockColor} stroke="none"/>{/if}
  </g>
  {@render stream('M138 77 Q148 76 159 88',.16,.52,p,stockColor,6.1)}
  {#each shells as s,i (s)}
    {@const at=.21+i*.032}
    {@const slide=1-ease(p,at-.105,at)}
    {@const fall=part(p,at,at+.10)}
    {@const drop=part(p,.77+i*.016,.85+i*.016)}
    {@const a=24*Math.PI/180*tip}
    {@const dx=(-97+s[0]-146)*.48*slide}
    {@const dy=(s[1]-120)*.48*slide}
    {@const slip=ease(p,.71+i*.016,.77+i*.016)}
    {@const u=mix((s[0]-146)*.39,34,slip)}
    {@const v=(s[1]-120)*.28*(1-slip)}
    {@const angle=tipOut*57*Math.PI/180}
    {@const bx=sx+u*Math.cos(angle)-v*Math.sin(angle)}
    {@const by=sy+u*Math.sin(angle)+v*Math.cos(angle)}
    <g transform="translate({mix(mix(138+dx*Math.cos(a)-dy*Math.sin(a),bx,fall),262+(i%3-1)*14,drop)} {mix(mix(77+dx*Math.sin(a)+dy*Math.cos(a),by,fall*fall),141+(i%2)*4,drop*drop)}) rotate({s[2]+tip*24+tipOut*57}) scale(.39)">{@render scrap(i,1)}</g>
  {/each}
{/if}
