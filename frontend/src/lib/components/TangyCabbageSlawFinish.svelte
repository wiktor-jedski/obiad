<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { onionBit } from './RadishPieFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { cover } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { dressingSurface } from './TangyCabbageSlawDressing.svelte';
  import { celeryFace } from './TangyCabbageSlawSlice.svelte';

  let { step, progress:p }: {step:number; progress:number} = $props();
  const id=$props.id();
  const groups=[-48,48,0];
  const land=[13,-16,6];
  const layers=sites(28);
  const salad=sites(84).map(s=>{
    const group=s.i%3;
    const local=layers[Math.floor(s.i/3)];
    const k=local.i%7;
    const kind=group<2?group:k<3?2:k<5?3:4;
    return {...s, group, kind, u:22*local.x, v:11*local.y-7*(1-local.x*local.x), dx:73*s.x, dy:15*s.y-8*(1-s.x*s.x)};
  }).sort((a,b)=>a.dy-b.dy);
  const strand=[
    'M-15 2Q-10 -2 -5 -.5Q1 2 6 -1.5Q11 -4 15 -2',
    'M-13 -2Q-9 -4 -3 .4T7 1Q11 -1 14 0',
    'M-15 1.5Q-11 0 -7 .8Q-4 1 0 -2T8 -3Q12 -1 15 -2',
  ];
  const tossing=$derived(step===8);
  const pour=$derived(part(p,.015,.43));
  const folds=$derived(tossing?3*part(p,.40,.96):3);
  const into=$derived(tossing?0:ease(p,.155,.31));
  const retrieve=$derived(tossing?0:ease(p,.584,.722));
  const appliance=$derived(tossing?0:ease(p,.05,.19)-ease(p,.638,.74));
  const fridgeX=$derived(147*(1-appliance));
  const shut=$derived(ease(p,.316,.39)-ease(p,.51,.584));
  const doorWidth=$derived(mix(34,-116,shut));
  const bx=$derived(mix(mix(160,218,into),76,retrieve));
  const by=$derived(mix(mix(128,120,into),132,retrieve));
  const size=$derived(mix(mix(1,.38,into),.67,retrieve));
  const carry=$derived(tossing?0:ease(p,.79,.927));
  const unload=$derived(tossing?0:ease(p,.884,.95));
  const sx=$derived(mix(bx,218,carry));
  const sy=$derived(mix(by-7*size,133,carry)-45*Math.sin(carry*Math.PI));
</script>

{#snippet bit(k:number,i:number,coat:number)}
  {#if k<2}
    {@const d=strand[i%3]}
    <path {d} stroke={k===0?'#99ac77':'#88476d'} stroke-width="4.3" />
    <path {d} stroke={k===0?`hsl(${71-17*coat} 42% ${76+8*coat}%)`:`hsl(325 ${41-8*coat}% ${53+14*coat}%)`} stroke-width="2.75"/>
    <path d="M-7 0q3 -.5 5 .4" stroke={k===0?'#f7f2ce':'#f0bed5'} stroke-width="1"/>
  {:else if k===2}
    <path d="M-13 .1l25 -3.2 1.5 2.8 -25.7 3.5Z" fill={`hsl(29 86% ${57+13*coat}%)`} stroke="#bf803f" stroke-width=".95"/>
    <path d="m-10 .7 18 -2.2" stroke="#ffce90" stroke-width=".95"/>
  {:else if k===3}
    <g transform="scale(.93)">{@render celeryFace()}</g>
  {:else}
    <g transform="scale(.9)">{@render onionBit()}</g>
  {/if}
  {#if coat>0}<path d={k<3?'M-8 .6q3 -1.4 6 -.7':'M-2 -.8l2.4 .3'} stroke="#fff4d6" stroke-width={k<3?1.4:1.05} opacity={coat*.89}/>{/if}
{/snippet}
{#snippet bed(scale:number)}
  <path transform="scale({scale})" d="M-75 3q-4 -5 5 -8q1 -6 11 -7q7 -5 15 -5q9 -8 19 -6q9 -6 18 -3q12 -6 23 -.4q12 -3 20 3q12 -2 17 4q10 -.5 14 6q12 2 11 8q-8 9 -34 11q-34 7 -73 2q-35 -1 -46 -5Z" fill="#d5c6a9" stroke="#b6ab8e" stroke-width="1.05"/>
{/snippet}
{#snippet fridgeDoor()}
  <g transform="translate({276+fridgeX} 60)" opacity={appliance}>
    {#if doorWidth>0}
      <g transform="scale({doorWidth/34} 1) translate(-276 -60)"><use href="#{id}-fridge" clip-path="url(#{id}-door)"/></g>
    {:else}
      <path d="M0 0l{doorWidth} {4*(1-shut)}v111l{-doorWidth} {-4*(1-shut)}Z" fill="#d7e2d7" stroke="#8ba29c" />
      <path d="M{doorWidth*.9} 14l{-.17*doorWidth} -.6" stroke="#778d8d" stroke-width="4.3" />
    {/if}
  </g>
{/snippet}

{#if !tossing}
  <defs>
    <g id="{id}-fridge">{@render fridge()}</g>
    <clipPath id="{id}-body"><rect width="276" height="200"/></clipPath>
    <clipPath id="{id}-door"><rect x="276" y="60" width="37" height="127"/></clipPath>
  </defs>
  {#if appliance>0}<g transform="translate({fridgeX} 0)" opacity={appliance}><use href="#{id}-fridge" clip-path="url(#{id}-body)"/></g>{/if}
  {#if retrieve>0}<g transform="translate({218+123*(1-retrieve)} 139) scale(1.03 1.5)" opacity={retrieve}>{@render plate()}</g>{/if}
{/if}
<g transform="translate({bx} {by}) scale({size})">
  <g transform="scale(1.32 1.03)">{@render bowl()}</g>
  {#if folds>0}<g opacity={ease(folds,1.9,2.95)} transform="translate(0 -2) scale(1 .82)">{@render bed(.98)}</g>{/if}
</g>
{#if !tossing && unload>0}<g transform="translate(218 132) scale(.71 .63)" opacity={unload}>{@render bed(1)}</g>{/if}
{#if !tossing && p>.715 && p<.993}
  {@const dip=ease(p,.715,.79)}
  {@const leave=ease(p,.93,.993)}
  <g transform="translate({sx+18*(1-dip)+19*leave} {sy+6-39*(1-dip)-43*leave}) rotate({-31*unload}) scale(1.65 1.31)" opacity={dip*(1-leave)}>{@render spoon()}</g>
{/if}
{#each salad as s (s.i)}
  {@const f=part(folds,s.group,s.group+1)}
  {@const sweep=ease(f,.17,.76)}
  {@const spread=ease(f,.53,.88)}
  {@const lift=Math.sin(sweep*Math.PI)}
  {@const x=mix(mix(groups[s.group],land[s.group],sweep)+s.u*(1-.54*lift),s.dx,spread)}
  {@const y=mix(s.v-35*lift,s.dy,spread)}
  {@const coat=ease(f,.20,.87)}
  {@const loaded=!tossing && s.i<28}
  {@const xx=loaded?sx+mix(size*x,s.dx*1.22,unload)*(1-.52*Math.sin(Math.PI*carry)):bx+size*x}
  {@const yy=loaded?sy+mix(size*(y+7),s.dy*1.54+5,unload)*(1-.46*Math.sin(Math.PI*carry)):by+size*y}
  <g transform="translate({xx} {yy}) rotate({s.angle*(.65+.35*spread)+24*lift}) scale({loaded?mix(size,.99,unload):size})">{@render bit(s.kind,s.i,coat)}</g>
{/each}
{#if tossing}
  {@const tip=ease(pour,.08,.28)-ease(pour,.72,.90)}
  {@const lip=mix(105,158,ease(pour,0,.24))}
  {@const y=mix(77,67,ease(pour,0,.24))}
  {@const empty=ease(pour,.28,.69)}
  {@const away=ease(pour,.76,1)}
  {@const pool=empty*(1-ease(folds,0,2.10))}
  {@const head=part(pour,.24,.35)}
  {@const tail=part(pour,.64,.75)}
  {#if away<1}
    <g transform="translate({lip-86*away} {y-34*away}) rotate({57*tip}) scale(.61 .51) translate(-71 0)" opacity={1-away}>
      {@render bowl()}<g transform="translate({53*empty} 0)">{@render dressingSurface(1-empty,true)}</g>
    </g>
  {/if}
  {#if head>tail}
    <path d="M158 67q10 20 2 51" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} stroke="#bba780" stroke-width="8.7"/>
    <path d="M158 67q10 20 2 51" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} stroke="#f4e5be" stroke-width="6.7"/>
  {/if}
  {#if pool>0}<g transform="translate(160 118) scale(.57 .56)" opacity={Math.min(1,pool*3)}>{@render dressingSurface(pool,true)}</g>{/if}
  {#if folds>0 && folds<3}
    {@const j=Math.floor(folds)}
    {@const f=folds-j}
    {@const dip=ease(f,0,.14)-ease(f,.83,1)}
    {@const sweep=ease(f,.17,.76)}
    {@const grip=ease(f,.08,.23)-ease(f,.52,.76)}
    <g transform="translate({160+mix(groups[j],land[j],sweep)+19*(1-dip)} {122-35*Math.sin(Math.PI*sweep)-34*(1-dip)}) rotate({8-12*sweep}) scale(.95)" opacity={Math.min(1,dip*3)}>{@render tongs(1-grip)}</g>
  {/if}
{:else}
  <g transform="translate({bx} {by}) scale({size}) scale(.98 .63) translate(-146 -120)">{@render cover(1-ease(p,.015,.15)+ease(p,.706,.782),0)}</g>
  {#if appliance>0}{@render fridgeDoor()}{/if}
  {#if p>.38 && p<.55}<g opacity={ease(p,.38,.406)-ease(p,.502,.55)}>{@render clock(100,77,'≤ 24 h',part(p,.39,.52))}</g>{/if}
{/if}
