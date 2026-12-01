<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { fork, measuringCup } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { paste as harissa } from './ChickenCouscousFood.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { onionBit } from './CarbonadaCriollaFood.svelte';
  import { base, bed, beans, chickpea, dice, garlicPaste, lid, stock } from './LeblebiSoupFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const grains=sites(13);
  const sample=beans[3];
  const sampleX=160+80*sample.x, sampleY=94+16*sample.y;
</script>

{#snippet onions(load:number,cook:number,stir=0,level=0)}
  {#each dice as d (d.i)}
    {@const theta=stir*Math.PI*2}
    {@const x=160+79*(d.x*Math.cos(theta)-d.y*Math.sin(theta))}
    {@const y=93+16*(d.y*Math.cos(theta)+d.x*Math.sin(theta))}
    <g transform={feedPose(load,153,66,47,d.x,d.y,d.i/(dice.length-1),x,y)}>
      <g transform="rotate({d.angle+stir*34}) scale({.83-.25*level} {.83-.18*cook-.13*level})" opacity={1-.58*level}>{@render onionBit(cook)}</g>
    </g>
  {/each}
{/snippet}

{#snippet saute()}
  {@const load=part(p,.035,.43)}
  {@const stir=ease(p,.405,.89)}
  {@const reach=ease(p,.35,.43)-ease(p,.89,.98)}
  {@render base(.84,0)}
  {#if load<1}<g transform={tipPose(load,153,66,47,67)} opacity={1-ease(load,.8,1)}>{@render plate()}</g>{/if}
  {@render onions(load,ease(p,.46,.91),stir)}
  {@render bubbles(p,160,93,76,15,.3*ease(p,.18,.46))}
  {#if reach>0}<g opacity={reach}><WoodenSpoon x={160+55*Math.sin(stir*2*Math.PI)} y={93+11*Math.cos(stir*2*Math.PI)-32*(1-reach)} angle={22+14*Math.sin(stir*2*Math.PI)}/></g>{/if}
{/snippet}

{#snippet stockpot()}
  {@const add=part(p,.016,.385)}
  {@const measures=2*part(p,.336,.79)}
  {@const second=Math.min(1,Math.floor(measures))}
  {@const pour=measures-second}
  {@const drained=ease(pour,.21,.79)}
  {@const capacity=second?.5:1}
  {@const level=(second+capacity*drained)/1.5}
  {@const tipping=ease(pour,.02,.22)-ease(pour,.78,.99)}
  {@const spoutY=42+20*tipping}
  {@const head=part(pour,.16,.25)}
  {@const tail=part(pour,.74,.83)}
  {@const boil=ease(p,.76,.95)}
  {@render base(.86+.14*boil,level)}
  {@render onions(1,1,1,level)}
  {#if add<1}
    <g transform={tipPose(Math.min(add,.8),150,76,34,61)} opacity={1-ease(add,.8,1)}><g transform="scale(-1 1)">{@render sieve()}</g></g>
  {/if}
  {#each beans as b (b.i)}
    <g transform={feedPose(add,150,76,34,b.x,b.y,b.i/(beans.length-1),160+80*b.x,93+16*b.y+.6*boil*Math.sin(p*12+b.i))}>
      <g transform="rotate({b.angle}) scale(.96)">{@render chickpea()}</g>
    </g>
  {/each}
  {#if measures>0 && measures<2}
    <g opacity={ease(pour,0,.09)-ease(pour,.87,1)}>
      <g transform="translate(184 {spoutY}) rotate({-61*tipping}) scale(.94) translate(27 25)">
        {@render measuringCup(capacity*(1-drained),stock)}
        <g fill="#384e50" stroke="none" font-family="sans-serif" font-size="7" font-weight="bold"><text x="1" y="-14">L</text><text x="2" y="4">L</text></g>
      </g>
      {#if head>tail}<path d="M184 {spoutY}q-7 12 -5 {94-spoutY}" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke={stock} stroke-width="6"/>{/if}
    </g>
  {/if}
  <g transform="translate(160 93) scale({1+.52*boil})">{@render bubbles(p,0,0,78/(1+.52*boil),17/(1+.52*boil),boil)}</g>
  <g opacity={boil}>{@render steam(133,75,p)}{@render steam(196,72,p+.25)}</g>
{/snippet}

{#snippet firstSimmer()}
  {@const lower=ease(p,.035,.30)}
  {@const lift=1-ease(p,.26,.54)}
  {@render base(1-.7*lower,1)}{@render onions(1,1,1,1)}{@render bed(p)}
  <g transform="translate(160 93) scale({1.52-.52*lower})">{@render bubbles(p,0,0,78/(1.52-.52*lower),16/(1.52-.52*lower),1-.62*lower)}</g>
  <g opacity={lift}>{@render steam(133,75,p)}{@render steam(196,72,p+.25)}</g>
  {@render lid(lift,ease(p,.48,.84))}
  <g opacity={1-lift} transform="translate(245 82) scale(.63)">{@render steam(0,0,p)}</g>
  <g opacity={ease(p,.51,.63)}>{@render clock(57,44,'30 min',part(p,.55,.95))}</g>
{/snippet}

{#snippet pasteSpoon(t:number,red:boolean,stir:number)}
  {@const contact=ease(t,.06,.30)}
  {@const drop=part(t,.39,.61)}
  {@const exit=ease(t,.68,.94)}
  {@const x=red?187:137}
  {@const sign=red?1:-1}
  {@const sx=x+sign*24*(1-contact+exit)}
  {@const sy=63+7*contact-9*exit}
  {#if t>0 && exit<1}<g transform="translate({sx} {sy}) rotate({-35*(ease(t,.29,.48)-exit)}) scale(.86)" opacity={ease(t,0,.07)-exit}>{@render spoon()}</g>{/if}
  {#if t>0 && stir<1}
    <g transform="translate({mix(sx,x-7,drop)} {mix(sy-2,93,drop*drop)}) rotate({-19*(1-drop)}) scale({.8+stir*1.05} {.81-.58*stir})" opacity={ease(t,0,.07)*(1-stir)}>
      {#if red}{@render harissa()}{:else}{@render garlicPaste()}{/if}
    </g>
  {/if}
{/snippet}

{#snippet seasonBase()}
  {@const stir=ease(p,.61,.955)}
  {@const a=2*Math.PI*stir}
  {@const reach=ease(p,.56,.63)-ease(p,.94,.995)}
  {@const lift=ease(p,.025,.17)}
  {@render base(.30,1,stir)}{@render onions(1,1,1+stir,1)}{@render bed(p,a)}
  {#if stir>0 && stir<1}
    <g transform="translate(160 93) scale(1 .25) rotate({a*180/Math.PI})" fill="none" stroke="#b45b34" stroke-width="5" opacity={Math.sin(Math.PI*stir)}>
      <path d="M26 3q-12 -26 -45 -16t-8 43q21 13 44 2m4 -32q26 12 11 31"/>
    </g>
  {/if}
  {@render bubbles(p,160,93,72,16,.32)}
  {@render lid(lift,.9*(1-lift))}
  {@render pasteSpoon(part(p,.135,.40),false,stir)}
  {@render pasteSpoon(part(p,.35,.62),true,stir)}
  {#if reach>0}<g opacity={reach}><WoodenSpoon x={160+48*Math.sin(a)} y={93+10*Math.cos(a)-29*(1-reach)} angle={26+18*Math.sin(a)}/></g>{/if}
{/snippet}

{#snippet tender()}
  {@const cook=ease(p,.04,.68)}
  {@const dip=ease(p,.59,.695)}
  {@const lift=ease(p,.70,.80)}
  {@const press=ease(p,.825,.91)}
  {@const sx=sampleX+3*lift}
  {@const sy=sampleY-24*lift}
  {@render base(.30,1,1,cook)}{@render onions(1,1,1,1)}{@render bed(p,0,cook,dip>.98?sample.i:-1)}
  {@render bubbles(p,160,94,78,15,.46)}
  {@render steam(203,76,p)}
  {@render clock(57,44,'30 min',part(p,.035,.70))}
  {#if p>.58}
    <g transform="translate({sx} {sy-21*(1-dip)+2}) scale(.91)" opacity={ease(p,.58,.67)}>{@render spoon()}</g>
    {#if dip>.98}
      <g transform="translate({sx} {sy-1}) rotate({sample.angle}) scale({1.06+.3*press} {1.05-.44*press})">
        {@render chickpea()}
        <path d="M-2 -3l1.5 2L-1 1l2 2" fill="none" stroke="#b18552" stroke-width="1.2" opacity={press}/>
      </g>
    {/if}
    <g transform="translate({sx} {sy-2-26*(1-press)-12*ease(p,.92,.99)}) rotate(-49) scale(.75)" opacity={ease(p,.77,.84)}>{@render fork()}</g>
  {/if}
{/snippet}

{#snippet seasoning(t:number,x:number,pepper:boolean)}
  {@const raised=ease(t,0,.12)-ease(t,.78,1)}
  {#if t<1}<g opacity={1-ease(t,.78,1)} transform="translate(0 {-12*(1-raised)})">{@render shaker(x,pepper,t)}</g>{/if}
  {#each grains as g (g.i)}
    {@const release=.18+.035*g.i}
    {@const f=part(t,release,release+.19)}
    {#if f>0}
      <ellipse cx={mix(x+5*Math.sin(release*7*Math.PI)+2*g.x,x+24*g.x,f)} cy={mix(63+3*Math.sin(release*9*Math.PI),94+10*g.y,f*f)} rx={pepper?1.45:1.55} ry="1.1" fill={pepper?'#504133':'#fff6dc'} stroke={pepper?'#4c352a':'#d7cbb0'} stroke-width=".45" opacity={pepper?1:1-.88*ease(t,release+.2,release+.44)}/>
    {/if}
  {/each}
{/snippet}

{#snippet finish()}
  {@const t=part(p,.56,.98)}
  {@const reach=ease(t,.015,.25)-ease(t,.81,1)}
  {@const flip=ease(t,.15,.42)}
  {@const squeeze=ease(t,.35,.58)-.6*ease(t,.71,.83)}
  {@render base(.30,1,1,1)}{@render onions(1,1,1,1)}{@render bed(p,0,1)}
  {@render bubbles(p,160,94,74,16,.25)}
  {@render seasoning(part(p,.02,.33),135,false)}
  {@render seasoning(part(p,.305,.60),174,true)}
  {#if t<1}
    <g transform="translate({195+33*(1-reach)} {56-16*(1-reach)}) rotate({15+159*flip}) scale({.94-.22*squeeze} {.94+.08*squeeze})" opacity={1-ease(t,.81,1)}>{@render limeHalf()}</g>
  {/if}
  {#each [0,1,2,3,4,5] as i (i)}
    {@const release=.39+.052*i}
    {@const f=part(t,release,release+.16)}
    {#if f>0 && f<1}<ellipse cx={195+((i*7)%11-5)*(1+.5*f)} cy={70+24*f*f} rx="1.7" ry="3" fill="#d4de91" stroke="#b1b767" stroke-width=".8"/>{/if}
    {@const ripple=part(t,release+.16,release+.26)}
    {#if ripple>0 && ripple<1}<ellipse cx={195+((i*7)%11-5)*1.5} cy="94" rx={1+8*ripple} ry={.6+1.6*ripple} fill="none" stroke="#f2cf8a" stroke-width="1.3" opacity={1-ripple}/>{/if}
  {/each}
{/snippet}

{#if step===4}{@render saute()}
{:else if step===6}{@render stockpot()}
{:else if step===7}{@render firstSimmer()}
{:else if step===11}{@render seasonBase()}
{:else if step===12}{@render tender()}
{:else if step===13}{@render finish()}{/if}
