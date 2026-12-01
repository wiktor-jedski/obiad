<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, counterBase, panToCounter, fork } from './CarbonaraFood.svelte';
  import { pot, lid, bubbles } from './OssobucoFood.svelte';
  import { oilBottle, steam, thermometer } from './ChickenCouscousTools.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { pour } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { timer } from './PadThai.svelte';
  import { ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { sauce, aromatic, chicken, root, herbs, meat, spuds } from './JamaicanCurryChickenRecipeFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const off=$derived(step===14?ease(p,.04,.35):0);
  const heat=$derived(step===7?.83*ease(p,0,.24):step<10?.83:step===10?.83-.38*ease(p,.73,.92):.45*(1-off));
  const oil=$derived(step===7?ease(p,.12,.52):1);
  const spice=$derived(step===8?ease(p,.46,.88):+(step>8));
  const vegLoad=$derived(step===9?part(p,0,.32):1);
  const meatLoad=$derived(step===10?part(p,0,.46):1);
  const rootLoad=$derived(step===13?part(p,.12,.39):1);
  const soft=$derived(step===9?ease(p,.34,.92):+(step>9));
  const water=$derived(step===10?ease(p,.55,.71):+(step>10));
  const cook=$derived(step===11?.64*ease(p,.07,.95):step===13?.64+.36*ease(p,.53,.77):+(step>11));
  const open=$derived(step===10?1-ease(p,.75,.93):step===11?ease(p,.10,.20)-ease(p,.34,.45)+ease(p,.57,.67)-ease(p,.81,.92):step===13?ease(p,.01,.12)-ease(p,.48,.56)+ease(p,.74,.83):1);
  const stir=$derived(step===8?part(p,.44,.95):step===9?(p<.55?part(p,.27,.54):part(p,.72,.96)):step===11?(p<.55?part(p,.18,.36):part(p,.65,.83)):step===13?part(p,.33,.495):0);
  const wave=$derived(Math.sin(2*Math.PI*part(stir,.1,.87))*Math.sin(Math.PI*stir));
  const turn=$derived(.85*wave);
  const wobble=(x:number,y:number,r:number)=>({x:160+x*Math.cos(r)-3.4*y*Math.sin(r),y:93+y*Math.cos(r)+x*Math.sin(r)/3.4});
  const timerByStep: Record<number,string>={8:'20–30 s',9:'3–5 min',11:'30–35 min',13:'15 min'};
</script>

{#snippet oilPool()}
  {#if oil>0}
    <g transform="translate(160 93) scale({Math.sqrt(oil)})">
      <path d="M-80 -1 Q-78 -12 -51 -14 Q-33 -20 -10 -16 Q23 -21 48 -13 Q73 -10 78 -3 Q90 5 62 12 Q31 20 -3 16 Q-32 21 -58 12 Q-80 10 -80 -1Z" fill="#d4b852" stroke="#b59d41" stroke-width="1.3"/>
      <path d="M-63 -5 q10 -5 25 -6 m49 23 q18 .5 34 -5" fill="none" stroke="#f7e297" stroke-width="2"/>
      {#if step===7 && p>.49}
        <g opacity={ease(p,.49,.79)} stroke="#f1d777" stroke-width="1.6" fill="none"><path d="M-36 0 q10 {-4+Math.sin(22*p)} 21 -2 t17 -2 M14 7 q9 -4 19 -3 t13 -1"/></g>
      {/if}
      {#if spice>0}<g opacity={spice}>{@render sauce(water,step>=10?.6:1)}</g>{/if}
      {#if step===8 && stir>0 && stir<1}
        <g transform="scale(1 .26) rotate({stir*400})" opacity={Math.sin(Math.PI*stir)} fill="none" stroke="#e9b33b" stroke-width="4">
          <path d="M-59 -15 C-42 -53 36 -55 48 -16 S6 38 -17 22 Q-35 5 -10 -4 M-37 34 q22 15 47 7"/>
        </g>
      {:else if step===9 && p>.59}
        <g transform="translate(13 1)" opacity={ease(p,.59,.70)-ease(p,.73,.96)} fill="none" stroke="#f4d284" stroke-width="1.5">
          <ellipse rx={3+19*part(p,.59,.74)} ry={1+4*part(p,.59,.74)}/><path d="M-31 6 q8 -4 17 -2"/>
        </g>
      {/if}
    </g>
  {/if}
{/snippet}

{#snippet contents()}
  {#if step>=9}
    {#if vegLoad<1}{@render feeder(vegLoad)}{/if}
    {#each herbs as s (s.i)}
      {@const pos=wobble(82*s.x,17*s.y,turn)}
      <g transform={transfer(vegLoad,s.i,herbs.length,pos.x,pos.y,s.angle+20*wave,step>=10?.81:1.04)}>{@render aromatic(s.i,soft)}</g>
    {/each}
  {/if}
  {#if step>=10}
    {#if meatLoad<1}{@render feeder(meatLoad)}{/if}
    {#each meat as v,i (v)}
      {@const pos=wobble(v[0],v[1],turn*.65)}
      <g transform={transfer(meatLoad,i,meat.length,pos.x,pos.y,(i%4-1.5)*9+18*wave,i===meat.length-1?1.23:.98)}>{@render chicken(cook,1)}</g>
    {/each}
  {/if}
  {#if step>=13 && (step>13 || p>=.12)}
    {#if rootLoad<1}{@render feeder(rootLoad)}{/if}
    {#each spuds as v,i (v)}
      {@const pos=wobble(v[0],v[1],turn)}
      <g transform={transfer(rootLoad,i,spuds.length,pos.x,pos.y,(i%3-1)*13+20*wave,.88)}>{@render root(step===13?ease(p,.49,.82):1)}</g>
    {/each}
  {/if}
{/snippet}

{#snippet stirSpoon()}
  {@const reach=ease(stir,.005,.14)-ease(stir,.86,1)}
  {#if reach>0}
    <g opacity={Math.min(1,reach*5)}><WoodenSpoon x={166+47*wave+15*(1-reach)} y={93+9*Math.cos(stir*2*Math.PI)-39*(1-reach)} angle={35+14*wave}/></g>
  {/if}
{/snippet}

{#snippet drops()}
  {@const t=part(p,.52,.73)}
  {@const tip=ease(t,.05,.35)-ease(t,.78,1)}
  {#if t>0 && t<1}
    <g transform="translate(180 {59-10*(1-tip)}) rotate({-43*tip}) scale(.68)" opacity={ease(t,0,.09)-ease(t,.85,1)}>{@render spoon()}<ellipse rx={10*(1-ease(t,.26,.61))} ry={4*(1-ease(t,.26,.61))} fill="#b7d6cf" stroke="none"/></g>
    {#each [0,1,2,3,4] as j (j)}
      {@const fall=part(t,.23+.06*j,.50+.06*j)}
      {#if fall>0 && fall<1}<path transform="translate({173+(j-2)*1.6} {mix(62,95,fall*fall)})" d="M0 -3 q4 5 1 6 q-4 0 -1 -6Z" fill="#c6e4de" stroke="#7caaa8" stroke-width=".7"/>{/if}
    {/each}
  {/if}
{/snippet}

{#snippet seasoning()}
  {#each [0,1] as kind (kind)}
    {@const start=.36+kind*.26}
    {@const t=part(p,start,start+.29)}
    {@const x=142+35*kind}
    {#if t>0 && t<1}<g opacity={ease(t,0,.12)-ease(t,.83,1)}>{@render shaker(x,!!kind,t)}</g>{/if}
    {#each herbs.slice(0,20) as s (s.i)}
      {@const fall=part(t,.10+.029*s.i,.38+.029*s.i)}
      {#if fall>0}<circle cx={x+mix(4*Math.sin((.1+.029*s.i)*7*Math.PI),32*s.x,fall)} cy={mix(64,94+13*s.y,fall*fall)} r={kind?1.1:1.25} fill={kind?'#544136':'#fff4cf'} stroke="none"/>{/if}
    {/each}
  {/each}
{/snippet}

{#if step===14}{@render counterBase(off,heat)}{:else}{@render burner(146,177,heat)}{/if}
<g transform={panToCounter(off)}>
  <g transform="translate({-14+146*off} {-9*Math.sin(off*Math.PI)})">
    {@render pot('#776a57')}{@render oilPool()}{@render contents()}
    {#if step>=9 && step<14}{@render bubbles(p,160,93,78,17,step===9?.43*soft:.48)}{/if}
    {#if step===7}<g transform="translate(0 -27)">{@render oilBottle(.32*part(p,0,.65))}</g>
    {:else if step===8}
      {#each [0,1] as j (j)}{@const start=.015+j*.19}
        {#if p>=start && spice<1}<g opacity={1-spice}>{@render powder(part(p,start,start+.235),151+22*j,94,'#cc9424',!!j)}</g>{/if}
      {/each}
    {:else if step===9}{@render drops()}
    {:else if step===10 && p>=.445 && p<.75}{@render pour(part(p,.445,.75),180,59,94,'#b4d7d2',.61)}{/if}
    {@render stirSpoon()}
    {#if step===10 || step===11 || step===13}
      <g transform="translate({160+38*open} {93-47*open}) rotate({8*open}) scale({1-.28*open} {1.24-.4*open})" opacity={1-ease(open,.52,.94)}>{@render lid()}</g>
    {/if}
    {#if step>=11}<g opacity={.38+.32*open}>{@render steam(open>.8?141:85,open>.8?72:83,p)}</g>{/if}
    {#if step===13 && p>.815}
      {@const test=ease(p,.822,.857)-ease(p,.886,.922)}
      {#if test>0}<g transform="translate(124 {80-23*(1-test)}) rotate(-55) scale(.8)" opacity={Math.min(1,test*4)}>{@render fork()}</g>{/if}
      <g transform="translate(37 -32)">{@render thermometer(part(p,.64,.98))}</g>
    {:else if step===14}{@render seasoning()}{/if}
  </g>
</g>
{#if timerByStep[step]}
  {@const start=step===8?.47:step===9?.36:step===13?.54:.01}
  <g opacity={ease(p,start,start+.065)*(step===13?1-ease(p,.77,.84):1)} transform="translate(0 -2)">{@render timer(timerByStep[step],part(p,start,step===13?.75:.96)*(step===11?.53:1))}</g>
{/if}
