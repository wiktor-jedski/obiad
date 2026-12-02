<svelte:options namespace="svg" />
<script lang="ts">
  import BalloonWhisk from './BalloonWhisk.svelte';
  import PadThaiBite from './PadThaiBite.svelte';
  import { bowl as ramekin } from './KitchenWok.svelte';
  import { lemonSqueeze } from './TarbesSaladFood.svelte';
  import { board, bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { spoonPour } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';
  import { cutPiece } from './SpaghettiAllaPuttanescaFood.svelte';
  import { shreds } from './TandooriChickenFood.svelte';
  import { definitions, base, salad, toppings, bite, saladBowl, resting, tossedFood, tossingTool, pretzel } from './NoodleBowlSaladFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const flecks=sites(22);
  const colors=['#654134','#654134','#654134','#ce9043','#f0dc91','#ddbc64'];
  const targets=[145,157,170,140,165,184];
  const cupboards=[0,3,4,5];
  const trail=[[-10,-5],[-42,-2],[-38,1],[25,-4],[38,-1],[9,4]];
</script>

{#snippet dressingBowl(volume:number,stir:number,doses:number)}
  {@const stirred=ease(stir,.03,.85)}
  {@const radius=Math.sqrt(volume)}
  {@render bowl()}
  {#if volume>0}
    <ellipse cx={-12*(1-radius)} cy="0" rx={63*radius} ry={13.6*radius} fill={`hsl(${18+10*stirred} 45% ${28+8*stirred}%)`} stroke="#704737" stroke-width="1"/>
    {#each [3,4,5] as n (n)}
      {@const amount=ease(doses,n+.3,n+.73)}
      <ellipse cx={(targets[n]-161)*(1-stirred)} cy={(n-4)*2} rx={13*amount*(1-stirred)*radius} ry={3.5*amount*(1-stirred)*radius} fill={colors[n]} opacity=".86" stroke="none"/>
    {/each}
  {/if}
  {#each flecks as b (b.i)}
    {@const garlic=b.i%2===0}
    {@const a=stir*2.5*Math.PI}
    {@const x=mix((garlic?-15:14)+10*b.x,(b.x*Math.cos(a)-b.y*Math.sin(a))*50,stirred)}
    {@const y=mix(3*b.y,(b.x*Math.sin(a)+b.y*Math.cos(a))*9,stirred)}
    <g transform="translate({x} {y}) rotate({b.angle+stir*119}) scale({garlic?.69:.64})" opacity={1-.46*volume}>{#if garlic}{@render cutPiece('garlic',b.i)}{:else}{@render shreds()}{/if}</g>
  {/each}
  <path d="M-48 -2q8 -5 19 -4m49 14q12 -.2 19 -3" fill="none" stroke="#e9b579" stroke-width="1.7" opacity={volume*stirred}/>
{/snippet}

{@render definitions(id)}
{#if step===8}
  {@const dose=6*part(p,.035,.68)}
  {@const which=Math.min(5,Math.floor(dose))}
  {@const f=dose-which}
  {@const pouring=part(f,.26,1)}
  {@const volume=(which+ease(pouring,.29,.76))/6}
  {@const whisk=part(p,.68,.96)}
  {@const orbit=whisk*4*Math.PI}
  {@render board()}
  {#each cupboards as first,n (first)}
    {@const startX=50+70*n}
    {@const left=1-part(which+ease(f,0,.26),first,first+(n===0?3:1))}
    <g transform="translate({startX} 61) scale(.8)">{@render ramekin(colors[first],left)}
      <g transform="translate(0 11)">
        {#if n===0}<g fill="#e1cd93" stroke="#87714c" stroke-width=".9"><ellipse rx="5.6" ry="3.3" transform="translate(-4 1) rotate(-23)"/><ellipse rx="5.1" ry="3.2" transform="translate(4 -1) rotate(24)"/></g>
        {:else if n===1}<path d="m-9 -2 2.5 -4h5l2.5 4 -2.5 4h-5Zm10 0 2.5 -4h5l2.5 4 -2.5 4h-5Zm-5 5 2.5 -4h5l2.5 4 -2.5 4h-5Z" fill="#ecc473" stroke="#966b3b" stroke-width="1"/>
        {:else if n===2}{@render lemonSqueeze(0,0,0,0,.38)}
        {:else}<g transform="rotate(-16) scale(1.05)"><PadThaiBite kind="peanut"/></g>{/if}
      </g>
    </g>
  {/each}
  <g transform="translate(161 133) scale(1.02 .83)">{@render dressingBowl(volume,whisk,which+pouring)}</g>
  {#if dose<6}
    {@const source=50+70*Math.max(0,which-2)}
    {@const carry=ease(f,.01,.26)}
    <g transform="translate({(source-targets[which]-10)*(1-carry)} {-22*(1-carry)-13*Math.sin(carry*Math.PI)})">{@render spoonPour(pouring,targets[which],133,colors[which],which===3)}</g>
  {/if}
  {#if whisk>0 && whisk<1}
    {@const reach=ease(whisk,0,.13)-ease(whisk,.85,1)}
    <g transform="translate({161+38*Math.cos(orbit)} {131+6*Math.sin(orbit)-32*(1-reach)}) rotate({24+11*Math.cos(orbit)})" opacity={reach}><BalloonWhisk/></g>
  {/if}
{:else if step===11}
  {@const add=3*part(p,.025,.97)}
  <g transform="translate(161 129)">{@render saladBowl()}{@render tossedFood(id,base,1,false)}</g>
  {#each toppings as load,n (load)}
    {@const f=part(add-n)}
    {@const enter=n===0?1:ease(f,0,.11)}
    {#if add>=n}
      {#if f<1}<g transform="translate({-84*(1-enter)} {-17*(1-enter)})" opacity={enter}><g transform={tipPose(f,139,70,44,67)}>{@render plate()}</g></g>{/if}
      {#each load as b (b.key)}
        {@const landed=ease(f,.24+.36*b.order,.43+.36*b.order)}
        <g transform="translate({-84*(1-enter)} {-17*(1-enter)}) {feedPose(f,139,70,44,b.x/83,b.y/20,b.order,161+b.x,129+b.y)} rotate({b.a+(1-landed)*22*ease(f,.04,.22)}) scale({mix(.78,1,landed)})" opacity={enter}>{@render bite(id,b)}</g>
      {/each}
    {/if}
  {/each}
{:else if step===12}
  {@const pour=part(p,.025,.48)}
  {@const flow=ease(pour,.19,.28)-ease(pour,.71,.80)}
  {@const wet=ease(pour,.23,.77)}
  {@const turn=part(p,.49,.965)}
  {@const segment=Math.min(trail.length-2,Math.floor(wet*(trail.length-1)))}
  {@const along=wet*(trail.length-1)-segment}
  {@const endX=mix(trail[segment][0],trail[segment+1][0],along)}
  {@const endY=mix(trail[segment][1],trail[segment+1][1],along)}
  {@const lipX=161+endX}
  {@const lipY=65}
  <g transform="translate(161 129)">
    {@render saladBowl()}
    {@render tossedFood(id,salad,turn,true,true)}
    {#if wet>0}<polyline points="{trail.slice(0,segment+1).map(s=>s.join(',')).join(' ')} {endX},{endY}" fill="none" stroke="#986036" stroke-width="3.4" opacity={.88*(1-ease(turn,0,.71))}/>{/if}
  </g>
  {#if pour<1}
    <g transform={tipPose(pour,lipX,lipY,35,71)}>
      {@render bowl()}
      {#if wet<1}<g transform="translate({wet*45} 0) scale({1-wet} {1-.75*wet})"><ellipse rx="63" ry="13" fill="#835131" stroke="#69412b"/>{#each flecks as b (b.i)}<path d="m-1 0 2 -.6" transform="translate({51*b.x} {9*b.y})" stroke="#c69662" stroke-width="2.4"/>{/each}</g>{/if}
    </g>
    {@render stream(lipX,lipY,lipX,129+endY,'#9b643a',4.6,flow)}
  {/if}
  <g transform="translate(161 129)">{@render tossingTool(turn)}</g>
{:else if step===13}
  {@const set=ease(p,.02,.22)}
  {@const bowlX=mix(161,74,set)}
  {@const bowlY=mix(129,123,set)}
  {@const size=mix(1,.65,set)}
  {@const serving=2*part(p,.225,.77)}
  {@const bread=part(p,.77,.96)}
  {@const travel=ease(bread,.04,.77)}
  <g transform="translate({bowlX} {bowlY}) scale({size})">{@render saladBowl()}</g>
  <g transform="translate({mix(413,219,set)} 139) scale(1.36 1.24)">{@render plate()}</g>
  {#each salad as b (b.key)}
    {@const pos=resting(b,true,true)}
    {@const servingGroup=pos.x<0?0:1}
    {@const f=b.i%2===0?part(serving-servingGroup):0}
    {@const gather=ease(f,.07,.27)}
    {@const carry=ease(f,.25,.71)}
    {@const drop=ease(f,.72,.92)}
    {@const grasp=bowlX+(servingGroup===0?-21:21)}
    {@const x=mix(mix(bowlX+size*pos.x,grasp+.16*pos.x,gather),mix(197+.16*pos.x,197+.49*pos.x,drop),carry)}
    {@const y=mix(mix(bowlY+size*pos.y,bowlY-4+.18*pos.y,gather),mix(132+.18*pos.y,133+.72*pos.y,drop),carry)-34*Math.sin(carry*Math.PI)}
    <g transform="translate({x} {y}) rotate({pos.a+(gather-drop)*17}) scale({mix(size,.77,carry)})">{@render bite(id,b,1,1)}</g>
  {/each}
  {#if serving>0 && serving<2}
    {@const n=Math.min(1,Math.floor(serving))}
    {@const f=serving-n}
    {@const grip=ease(f,0,.13)-ease(f,.74,.96)}
    {@const fly=ease(f,.25,.71)}
    <g transform="translate({mix(bowlX+(n===0?-21:21),197,fly)} {mix(bowlY-4,132,fly)-34*Math.sin(fly*Math.PI)-24*(1-grip)}) scale(.79)" opacity={Math.min(1,grip*3)}>{@render tongs(1-grip)}</g>
  {/if}
  {#if bread>0}
    {@const x=mix(299,262,travel)}
    {@const y=mix(59,136,travel)-12*Math.sin(travel*Math.PI)}
    <g transform="translate({x} {y}) rotate({-17+24*travel}) scale(.59 .53)" opacity={ease(bread,0,.09)}>{@render pretzel()}</g>
    {#if bread<1}<g transform="translate({x+5+12*ease(bread,.77,1)} {y-5-23*ease(bread,.77,1)}) scale(.60)" opacity={ease(bread,0,.09)-ease(bread,.79,1)}>{@render tongs(ease(bread,.75,.9))}</g>{/if}
  {/if}
{/if}
