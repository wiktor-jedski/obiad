<svelte:options namespace="svg" />
<script lang="ts">
  import Mortar from './LambBiryaniPrep.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { jar, lid } from './TarbesSaladFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { bite } from './KungPoPrawnsFood.svelte';
  import { paste, chopped } from './BeefRendangFood.svelte';
  import { aromatic } from './ThaiSteamedFishFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { rings } from './PanangChickenCurryKaengPanangGaiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const aromatics=sites(39), clusters=[-31,0,31];
  const colors=['#faf4dc','#d0bfa2','#bf9453','#996337','#896044'];
  const portions=[{x:-.68,y:-.39},{x:-.68,y:.5},{x:-.25,y:-.45},{x:.18,y:-.57},{x:.60,y:-.27},{x:-.12,y:.55},{x:.40,y:.56}];
  const spices=portions.flatMap((source,kind)=>sites(kind===0?9:kind===1?4:14).map(s=>({kind,...s,key:kind+'-'+s.i,sx:source.x+.17*s.x,sy:source.y+.28*s.y,dx:50*s.x,dy:9*s.y})));
  const zones=sites(4);
  const releases=clusters.flatMap((_,z)=>zones.filter(s=>z!==0 || s.i>=2).map(s=>.08*z+.09*s.i));
  const pose=.927, retreat=ease(pose,.85,.98);
  const grind=(x:number,t:number)=>{const zone=x<-14?0:x>14?2:1;return .60*ease(t,zone+.46,zone+.58)+.4*ease(t,zone+3.46,zone+3.59)};
</script>

{#snippet mortar()}
  <!-- Retain the approved stone vessel; replace the cashew mixture inside its well. -->
  <g transform="scale({1/1.16}) translate(-150 -121)"><Mortar step={1} progress={1}/></g>
  <ellipse rx="59.5" ry="13.2" fill="#80897e" stroke="none"/>
{/snippet}
{#snippet pestle()}
  <g transform="rotate(-26) translate({-24*retreat} {6+40*retreat})"><g clip-path="url(#{id}-raised)"><g transform="scale({1/1.16}) translate(-150 -121)"><Mortar step={1} progress={pose}/></g></g></g>
{/snippet}
{#snippet aromaticBite(i:number)}
  {#if i%6===0 || i%6===1}<g transform="scale(.72)">{@render rings(i%6===1)}</g>
  {:else if i%6===2}{@render chopped('stem',i)}
  {:else if i%6===3}<ellipse rx="5.1" ry="3.2" fill="#efd5b0" stroke="#b98f73" stroke-width="1"/>
  {:else if i%6===4}{@render chopped('garlic',i)}{:else}{@render aromatic(3)}{/if}
{/snippet}
{#snippet seasoning(kind:number,i:number)}
  {#if kind===0}{@render bite('peanut',0,0)}
  {:else if kind===1}<path d="M-5 1q-2 -3 2 -4q3 -3 6 .1q4 .6 2 3.8q-5 3 -10 .1Z" fill="#886352" stroke="#61483f" stroke-width="1"/><path d="m-1 -1 3 -.6" stroke="#b68e70"/>
  {:else}<path transform="rotate({i*31})" d="m-2.6 .8 1.2 -2.6 2.8 -.4 1.7 2.1 -1.6 1.4Z" fill={colors[kind-2]} stroke={kind===2?'#c9c4a8':colors[kind-2]} stroke-width=".65"/>{/if}
{/snippet}
{#snippet crumbled(x:number,y:number,scale:number,angle:number)}<g transform="translate({x} {y}) rotate({angle}) scale({scale})">{@render paste()}</g>{/snippet}
{#snippet mixOrCrush()}
  {@const add=step===5?part(p,.035,.55):1}
  {@const stir=step===5?part(p,.55,.95):1}
  {@const spin=Math.sin(4*Math.PI*stir)}
  {@const cx=step===5?mix(185,160,ease(p,.58,.91)):160}
  {@const plateY=76}
  {@const run=step===6?6*part(p,.09,.91):0}
  {@const n=Math.min(5,Math.floor(run))}
  {@const phase=run-n}
  {@const down=ease(phase,.12,.48)-ease(phase,.57,.90)}
  <g transform="translate({cx} 119)">{@render mortar()}</g>
  {#if add<1}<g transform={tipPose(add,143,plateY,57,67)} opacity={1-ease(add,.81,1)}>{@render plate()}</g>{/if}
  {#each clusters as x,z (x)}
    {@const mashed=grind(x,run)}
    {#if mashed>0}<g transform="translate({cx+x} 119) scale({.88*Math.sqrt(mashed)} {.91*Math.sqrt(mashed)})">{@render paste()}</g>{/if}
  {/each}
  {#each aromatics as s (s.i)}
    {@const x=48*s.x}
    {@const fine=grind(x,run)}
    {#if fine<1}<g transform="translate({cx+x+8*s.y*spin} {119+9*s.y+2*s.x*spin}) rotate({s.angle+spin*24}) scale({1-.7*fine})" opacity={1-fine}>{@render aromaticBite(s.i)}</g>{/if}
  {/each}
  {#each spices as s (s.key)}
    {@const fine=grind(s.dx,run)}
    {@const ordinal=(s.kind+s.i/(s.kind<2?10:17))/7}
    {#if fine<1}<g transform="{feedPose(add,143,plateY,57,s.sx,s.sy,ordinal,cx+s.dx,119+s.dy)} translate({9*spin*s.y} {-2*spin*s.x}) rotate({s.angle+spin*31}) scale({1-.6*fine})" opacity={1-fine}>{@render seasoning(s.kind,s.i)}</g>{/if}
  {/each}
  {#if step===5 && stir>0 && stir<1}
    {@const reach=ease(stir,0,.13)-ease(stir,.85,1)}
    <g opacity={reach}><WoodenSpoon x={cx+37*spin} y={116+6*Math.cos(4*Math.PI*stir)-23*(1-reach)} angle={30-21*spin}/></g>
  {:else if step===6 && p<.98}
    {@const leave=ease(p,.91,.98)}
    {@const lateral=mix(clusters[n%3],clusters[Math.min(5,n+1)%3],ease(phase,.70,1))}
    <clipPath id="{id}-raised"><rect x="-45" y="-112" width="118" height="91.4"/></clipPath>
    <g transform="translate({cx+lateral+28*leave} {87+33*down-29*leave}) rotate({24-7*down})" opacity={1-leave}>{@render pestle()}</g>
  {/if}
{/snippet}

{#snippet reserve()}
  {@const scoop=ease(p,.045,.135)}
  {@const take=ease(p,.14,.31)}
  {@const tilt=ease(p,.35,.47)-ease(p,.60,.69)}
  {@const pour=part(p,.42,.615)}
  {@const fill=releases.reduce((a,t)=>a+ease(pour,t+.39,t+.43),0)/releases.length}
  {@const cabinet=ease(p,.65,.79)}
  {@const close=ease(p,.63,.745)}
  {@const stow=ease(p,.78,.955)}
  {@const jy=mix(177,136,stow)-14*Math.sin(Math.PI*stow)}
  {@const js=mix(.76,.44,stow)}
  {@const mouth=177-.76*78}
  {@const lipX=192+27*tilt-210*cabinet}
  {@const lipY=117-40*tilt}
  {@const angle=36*tilt}
  {@const radians=angle*Math.PI/180}
  {#if cabinet>0}<g transform="translate({111*(1-cabinet)} 0)" opacity={cabinet}>{@render fridge()}</g>{/if}
  <g transform="translate(219 {jy}) scale({js})">
    {@render jar(0,0,0)}
    {#if fill>0}<path d="M-29 -6 Q-25 -10 -30 {-8-42*fill} Q-19 {-13-42*fill} -10 {-10-42*fill} Q2 {-15-42*fill} 12 {-11-42*fill} Q23 {-14-42*fill} 30 {-9-42*fill} V-8 Q30 -3 25 -3H-25Z" fill="#b75b3b" stroke="#956044" stroke-width="1"/>
      {#each aromatics as s (s.i)}<ellipse cx={26*s.x} cy={-7-(s.y+1)*20*fill} rx="1.7" ry="1.1" fill={s.i%2?'#da9161':'#91462f'} stroke="none"/>{/each}
    {/if}
    {#if p>.60}<g transform="translate({22*(1-close)} {-78-29*(1-close)})" opacity={ease(p,.60,.64)}>{@render lid()}</g>{/if}
  </g>
  {#if cabinet<1}<g transform="translate({lipX} {lipY}) rotate({angle}) scale(.89) translate(-60 0)" opacity={1-cabinet}>{@render mortar()}</g>{/if}
  {#each clusters as x,z (x)}
    {#each zones as s (s.i)}
      {@const local=part(pour,.08*z+.09*s.i,.42+.08*z+.09*s.i)}
      {@const slide=ease(local,0,.50)}
      {@const drop=ease(local,.50,1)}
      {@const u=(x-60+10*s.x)*(1-slide)*.89}
      {@const v=6*s.y*(1-slide)}
      {@const pickup=z===0 && s.i<2?scoop:0}
      {#if drop<1 && pickup<1}
        <g opacity={1-Math.max(pickup,drop*.95)}>{@render crumbled(mix(lipX+u*Math.cos(radians)-v*Math.sin(radians),219,drop),mix(lipY+u*Math.sin(radians)+v*Math.cos(radians),mouth+4,drop*drop),.58,10*s.y+angle)}</g>
      {/if}
    {/each}
  {/each}
  <g transform="translate(57 159) scale(.50 .55)">{@render plate()}</g>
  <g transform="translate({mix(112,54,take)} {mix(100+17*scoop,157,take)-33*Math.sin(Math.PI*take)}) rotate({-14*take}) scale(.8)">{@render spoon()}
    {#if scoop>0}<g transform="scale({.55*scoop} {.60*scoop})">{@render paste()}</g>{/if}
  </g>
  {#if stow>0}<g opacity={stow}>{@render clock(230,40,'≤ 2 wk',stow)}</g>{/if}
{/snippet}
{#if step===5 || step===6}{@render mixOrCrush()}{:else if step===7}{@render reserve()}{/if}
