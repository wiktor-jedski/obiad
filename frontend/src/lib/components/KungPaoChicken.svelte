<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { bowl as prepBowl } from './KitchenWok.svelte';
  import { batterBowl, beat } from './PancakeBatter.svelte';
  import { pourWater } from './MejadraKitchen.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { cover } from './ChickenCouscousTools.svelte';
  import CubeChicken from './CurryRiceWithChickenPrep.svelte';
  import Skillet from './Skillet.svelte';
  import { chickenBit, glass, marinade, meat, coating } from './KungPaoChickenFood.svelte';
  import Prep from './KungPaoChickenPrep.svelte';
  import Cook from './KungPaoChickenCook.svelte';
  let { step, progress:p }: {step:number;progress:number} = $props();
  const id=$props.id();
  const liquids=['#dddab8','#57372c','#d6a440'];
  const clumps=[[-22,1,1],[-5,-2,.78],[10,4,.63],[21,-4,.42]];
</script>

{#snippet stream(x:number,y:number,endX:number,endY:number,t:number,color:string)}
  {@const head=part(t,.2,.34)}
  {@const tail=part(t,.63,.77)}
  {#if head>tail}<path d="M{x} {y} Q{endX} {y+10} {endX} {endY}" fill="none" stroke={color} stroke-width="4.7" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} />{/if}
{/snippet}

{#snippet slurry()}
  {@const wet=ease(p,.08,.28)}
  {@const whisk=part(p,.29,.97)}
  {@const smooth=ease(whisk,.12,.87)}
  <g transform="translate(150 125) scale(1.12)">
    {@render batterBowl(`rgb(${mix(181,241,smooth)} ${mix(211,236,smooth)} ${mix(210,218,smooth)})`,wet*.70)}
    {#each clumps as c (c)}
      <g transform="translate({c[0]+Math.sin(whisk*18)*5*(1-smooth)} {c[1]+3}) scale({c[2]*(1-smooth)})">
        <path d="M-15 2 Q-13 -2 -8 -4 l5 -6 Q2 -13 7 -8 L15 -1 Q21 5 7 6 Q-9 7 -15 2Z" fill="#fff9e9" stroke="#c2b9a2" stroke-width="1.3" />
        <path d="m-7 0 3 -2 m7 -2 2 1" stroke="#d7cebb"/>
      </g>
    {/each}
  </g>
  {@render pourWater(part(p,0,.37),132,127,.56)}
  {@render beat(151,126,whisk)}
{/snippet}

{#snippet flavour()}
  {@const soy=ease(p,.251,.357)}
  {@const oil=ease(p,.444,.547)}
  {@const whisk=part(p,.54,.97)}
  {@const smooth=ease(whisk,.10,.80)}
  <g transform="translate(150 125) scale(1.12)">
    {@render batterBowl(`rgb(${241-70*soy} ${236-123*soy} ${218-138*soy})`,.50+.15*(ease(p,.055,.15)+soy+oil))}
    <g opacity={soy*(1-smooth)}><path d="M-14 -6 q19 -3 39 1 t-4 5 q-20 -3 -28 0 t-9 -4Z" fill="#69402e" stroke="none" /></g>
    <g fill="#d5a451" stroke="#ecc177" stroke-width="1" opacity={oil*(1-smooth)}><ellipse cx="39" cy="1" rx="8" ry="2.6"/><ellipse cx="24" cy="4" rx="4.3" ry="1.6"/></g>
  </g>
  {#each liquids as color,i (color)}
    {@const t=part(p,.018+i*.191,.235+i*.191)}
    {@const tilt=ease(t,.06,.24)-ease(t,.71,.88)}
    {@const out=ease(t,.78,1)}
    {@const dir=i===2?-1:1}
    {@const x=76+i*68+dir*19}
    {#if out<1}<g transform="translate({x} {67-60*out}) rotate({dir*48*tilt}) scale(.69) translate({-dir*30} 0)" opacity={1-out}>
      {@render prepBowl(color,1-ease(t,.23,.69))}
      <!-- Rice grains, soy beans and sesame seeds identify the three little prep bowls. -->
      <g transform="translate(0 13)" stroke="#776446" stroke-width=".8" fill={i===1?'#7c5235':'#f1deb0'}>
        {#each [-6,0,6] as dx (dx)}<ellipse cx={dx} cy={dx===0?-1:1} rx={i===0?3.4:i===1?2.9:1.75} ry={i===1?2.7:1.4} transform="rotate(-20 {dx} 0)" />{/each}
      </g>
    </g>{/if}
    {@render stream(x,67,x+dir*5,126,t,color)}
  {/each}
  {@render beat(150,125,whisk)}
{/snippet}

{#snippet split()}
  {@const one=part(p,.045,.45)}
  {@const two=part(p,.53,.94)}
  {@const travel=ease(p,.40,.56)}
  {@const end=ease(p,.89,.99)}
  {@const lip=mix(87,208,travel)}
  {@const levelA=ease(one,.31,.73)}
  {@const levelB=ease(two,.31,.73)}
  <g transform="translate(87 126) scale(.81)">{@render glass(levelA)}</g>
  <g transform="translate(211 138) scale(.65) translate(-146 -120)"><Skillet/>{@render coating(levelB*.78,0)}</g>
  <g transform="translate({lip} {73-16*end}) rotate({43*(ease(one,.06,.22)-ease(one,.72,.95)+ease(two,.06,.22)-ease(two,.72,.95))}) scale(.62) translate(-71 0)" opacity={1-end}>
    {@render batterBowl(marinade,1-.5*levelA-.5*levelB)}
  </g>
  {@render stream(lip,73,lip+2,126+.81*25,one,marinade)}
  {@render stream(lip,73,lip+2,138,two,marinade)}
{/snippet}

{#snippet toss()}
  {@const tip=ease(p,.045,.19)-ease(p,.37,.49)}
  {@const leave=ease(p,.38,.54)}
  {@const tossTime=2*part(p,.46,.94)}
  {@const f=tossTime-Math.min(1,Math.floor(tossTime))}
  {@const rock=Math.sin(f*2*Math.PI)}
  {@const lift=Math.sin(part(f,.13,.94)*Math.PI)}
  {@const glaze=.39*ease(tossTime,.16,1.8)}
  {@const bx=141+rock*7}
  {@const by=123-5*lift}
  <g transform="translate({bx} {by}) rotate({-10*rock})">{@render glass(1)}</g>
  {#if leave<1}<g transform="translate({199+134*leave} {71-39*leave}) rotate({-46*tip}) scale(.65) translate(71 0)">{@render bowl()}</g>{/if}
  {#each meat as pos,i (pos)}
    {@const slide=ease(p,.09+i*.012,.16+i*.012)}
    {@const fall=part(p,.16+i*.012,.285+i*.012)}
    {@const rad=-46*tip*Math.PI/180}
    {@const sx=(71+pos[0])*.65*(1-slide)}
    {@const sy=pos[1]*.65*(1-slide)}
    <g transform="translate({mix(199+sx*Math.cos(rad)-sy*Math.sin(rad),bx+pos[0]*.91+(i%2?7:-8)*lift,fall)} {mix(71+sx*Math.sin(rad)+sy*Math.cos(rad),by+16+pos[1]*.89-lift*(27+i%4*4)-rock*pos[0]*.14,fall*fall)}) rotate({i*31%53-24+rock*21}) scale({mix(.65,.94,fall)})">{@render chickenBit(i,0,glaze)}</g>
  {/each}
{/snippet}

{#snippet refrigerate()}
  {@const coverDown=ease(p,.025,.27)}
  {@const slide=ease(p,.29,.61)}
  {@const shut=ease(p,.63,.85)}
  {@const reach=mix(34,-116,shut)}
  {@const depth=12*(1-shut)+9*Math.sin(shut*Math.PI)}
  <defs><clipPath id="{id}-cabinet"><path d="M0 0H320V59H276V174H280V200H0Z"/></clipPath></defs>
  <g clip-path="url(#{id}-cabinet)">{@render fridge()}</g>
  <g transform="translate({mix(82,217,slide)} {mix(120,116,slide)-8*Math.sin(slide*Math.PI)}) scale({mix(.92,.44,slide)})">
    {@render glass(1)}
    {#each meat as pos,i (pos)}<g transform="translate({pos[0]*.91} {16+pos[1]*.89}) rotate({i*31%53-24}) scale(.94)">{@render chickenBit(i,0,.39)}</g>{/each}
    <g transform="scale(.73 .56) translate(-146 -120)">{@render cover(1-coverDown,0)}</g>
  </g>
  <g transform="translate(276 60)">
    <path d="M0 0 l{reach} {depth} v112 l{-reach} {-depth}Z" fill={reach>0?'#dbe6db':'#d5ded2'}/>
    {#if reach>0}
      {#each [40,76] as y (y)}<path d="M{.13*reach} {y+.13*depth} l{.73*reach} {.73*depth} v9 l{-.73*reach} {-.73*depth}Z" fill="#b8cec1" stroke="#96afa3" stroke-width="1.3"/>{/each}
    {:else}
      <path d="M{reach*.89} {12+.89*depth} l{-.24*reach} {-.24*depth}" stroke="#778d8d" stroke-width="4" opacity={-reach/116}/>
    {/if}
  </g>
  {#if shut>0}<g opacity={shut}>{@render clock(69,101,'30 min',ease(p,.85,.98))}</g>{/if}
{/snippet}

<g stroke="#41382d" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}{@render slurry()}
  {:else if step===2}{@render flavour()}
  {:else if step===3}{@render split()}
  {:else if step===4}<CubeChicken step={3} progress={p}/>
  {:else if step===5}{@render toss()}
  {:else if step===6}{@render refrigerate()}
  {:else if step===7 || step===8}<Prep {step} progress={p}/>
  {:else if step>=9 && step<=14}<Cook {step} progress={p}/>
  {/if}
</g>
