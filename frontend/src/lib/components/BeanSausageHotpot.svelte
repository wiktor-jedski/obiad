<svelte:options namespace="svg" />
<script lang="ts">
  import Beans from './BeanSausageHotpotBeans.svelte';
  import Serve from './BeanSausageHotpotServe.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { pan,clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { spoonPour } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';
  import { colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { jar } from './TarbesSaladFood.svelte';
  import { steam,thermometer } from './ChickenCouscousTools.svelte';
  import { lid,stream } from './OssobucoFood.svelte';
  import { ease,part,mix } from './ZucchiniKitchen.svelte';
  import { quantity } from './MolassesBakedBeansFood.svelte';
  import { beans,links,bedOfLinks,bedOfBeans,butterBean,tomato,sauce,roll,rise,xAt,yAt } from './BeanSausageHotpotFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const treacle='#47291e',mustard='#dab22d';
</script>

{#snippet casserole(heat:number)}
  {@render burner(0,72,heat)}{@render pan(0,0,'#846746')}
{/snippet}

{#snippet fry()}
  {@const work=8*part(p,.07,.87)}
  {@const i=Math.min(7,Math.floor(work))}
  {@const f=work-i}
  {@const reach=ease(p,.01,.067)-ease(p,.874,.96)}
  {@const grip=ease(f,.08,.23)-ease(f,.72,.84)}
  {@const travel=ease(f,.82,1)}
  {@const next=links[Math.min(7,i+1)]}
  {@render casserole(.60)}
  <ellipse rx="76" ry="17" fill="#bb8d58" stroke="none" opacity={.65*ease(p,.05,.62)}/>
  <path d="M-67 3q8 -3 13 -2m89 9 10 -2m-30 -20 11 1" stroke="#e9bb80" fill="none" opacity={ease(p,.08,.5)}/>
  {@render bedOfLinks(work)}
  {#if reach>0}
    <g transform="translate({mix(links[i][0],next[0],travel)} {mix(links[i][1]-3*Math.cos(Math.PI*roll(work,i)),next[1]-3,travel)-rise(work,i)-6*(1-grip)-25*(1-reach)}) scale(.69) rotate(-55)" opacity={reach}>{@render tongs(1-grip)}</g>
  {/if}
  {@render clock(75,-50,'10 min',work/8)}
{/snippet}

{#snippet sauceJar(t:number)}
  {@const enter=ease(t,0,.18)}
  {@const tilt=ease(t,.14,.80)}
  {@const retreat=ease(t,.82,1)}
  {@const angle=14+91*tilt-48*retreat}
  {@const x=21+18*(1-enter)+36*retreat}
  {@const y=-40-9*(1-enter)-8*retreat}
  {@const wet=1-ease(t,.26,.81)}
  {#if t<1}
    {@render stream(x,y,25,0,sauce,8.5,ease(t,.28,.36)-ease(t,.73,.815))}
    <g transform="translate({x} {y}) rotate({-angle}) scale(.62) translate(22 78)" opacity={1-retreat}>
      {@render jar(0,0,0)}
      <clipPath id="{id}-jar"><path d="M-20 -77H20v10q10 6 10 13v46q0 6 -7 6h-46q-7 0 -7 -6v-46q0 -7 10 -13Z"/></clipPath>
      {#if wet>0}<g clip-path="url(#{id}-jar)"><rect x="-145" y={-78+14*(1-ease(t,.14,.32))} width="290" height="160" fill="#b94a32" stroke="none" transform="rotate({angle} -22 -78)"/></g>{/if}
      <path d="M-28 -44q27 3 55 0v22q-27 4 -55 -1Z" fill="#eadaba" stroke="#bca480" stroke-width="1"/>
      <path d="M-10 -36q5 -5 10 -2q7 -3 12 3q4 10 -8 12q-13 2 -16 -6Z" fill="#c44c33" stroke="#963622" stroke-width="1.25"/><path d="m0 -37 -5 -3 5 .4 2 -4 .6 4.1 5 -1.6 -4 4.8Z" fill="#637743" stroke="none"/>
      <path d="M-26 -51v7m1 27v6m4 -60 40 .4" stroke="#f1edcf" stroke-width="2" fill="none"/>
    </g>
  {/if}
{/snippet}

{#snippet mixing(t:number)}
  {@const contact=ease(t,0,.15)-ease(t,.84,1)}
  {@const a=ease(t,.15,.84)*Math.PI*2}
  {#if t>0 && t<1}<g opacity={Math.min(1,contact*4)}>
    <WoodenSpoon x={37*Math.cos(a)} y={8*Math.sin(a)-18*(1-contact)} angle={22+16*Math.cos(a)}/>
  </g>{/if}
{/snippet}

{#snippet sauceAndStir()}
  {@const pour=part(p,.014,.54)}
  {@const stir=part(p,.52,.97)}
  {@const swirl=.22*Math.sin(2*Math.PI*ease(stir,.15,.84))}
  {@render casserole(.50)}
  <ellipse rx="76" ry="17" fill="#bb8d58" stroke="none"/>
  {@render tomato(ease(pour,.30,.81))}{@render bedOfLinks(8,swirl)}
  {@render sauceJar(pour)}{@render mixing(stir)}
{/snippet}

{#snippet addBeans(t:number,swirl:number)}
  {@const enter=ease(t,0,.24)}
  {@const exit=ease(t,.77,1)}
  {@const angle=25*(ease(t,.12,.43)-ease(t,.77,.95))}
  {@const x=-30-5*(1-enter)-6*exit}
  {@const y=-32-4*(1-enter)-7*exit}
  {#if t<1}<g transform="translate({x} {y}) rotate({angle}) scale(.66) translate(-60 0)" opacity={1-exit}>{@render colander()}</g>{/if}
  {#each beans as b (b.i)}
    {@const at=.24+.39*b.i/(beans.length-1)}
    {@const slide=ease(t,at-.14,at)}
    {@const fall=part(t,at,at+.18)}
    {@const dx=(-60+48*b.x)*.66*(1-slide)}
    {@const dy=7.6*b.y*.66*(1-slide)}
    {@const rad=angle*Math.PI/180}
    <g transform="translate({mix(x+xAt(dx,dy,rad),74*xAt(b.x,b.y,swirl),fall)} {mix(y+yAt(dx,dy,rad),15.7*yAt(b.x,b.y,swirl),fall*fall)}) rotate({b.angle+angle*(1-fall)+swirl*24}) scale({mix(.54,.69,fall)} {mix(.48,.61,fall)})">{@render butterBean(b.i)}</g>
  {/each}
{/snippet}

{#snippet season()}
  {@const beanTime=part(p,.005,.325)}
  {@const syrupTime=part(p,.315,.515)}
  {@const mustardTime=part(p,.51,.685)}
  {@const stir=part(p,.684,.965)}
  {@const fold=ease(stir,.15,.84)}
  {@const swirl=.32*Math.sin(2*Math.PI*fold)}
  {@render casserole(.50)}{@render tomato(1)}{@render bedOfLinks(8,swirl,0,6)}{@render addBeans(beanTime,swirl)}{@render bedOfLinks(8,swirl,6)}
  {#each [false,true] as yellow (yellow)}
    {@const t=yellow?mustardTime:syrupTime}
    {@const x=yellow?27:-15}
    {@const landing=ease(t,.35,.76)}
    {@const color=yellow?mustard:treacle}
    {#if landing>0 && fold<1}<g transform="translate({x+23*Math.sin(fold*5)} {yellow?2:-4}) scale({landing})" opacity={1-fold}>
      <path d="M-7 0q1 -3 6 -3q5 -1 8 2q2 3 -2 4q-9 2 -12 -3Z" fill={color} stroke="none" transform="scale({(yellow?.85:1.15)*(1+fold)} {1-.5*fold})"/>
      <path d="M-4 -1q3 -1.5 6 -1" stroke={yellow?'#f7d96c':'#a17554'} fill="none" stroke-width="1.2"/>
    </g>{/if}
    {#if t>0 && t<1}<g transform="translate({x} {yellow?2:-4}) scale({yellow?.53:.68})">
      {@render spoonPour(t,0,0,color,!yellow)}
    </g><g opacity={ease(t,0,.1)-ease(t,.80,1)}>{@render quantity(x-42,-51,yellow?'1 tsp':'1 tbsp')}</g>{/if}
  {/each}
  {@render mixing(stir)}
{/snippet}

{#snippet simmer(heat:number,deep=false)}
  {@render casserole(.42)}{@render tomato(1,deep)}{@render bedOfLinks(8,0,0,6)}{@render bedOfBeans()}{@render bedOfLinks(8,0,6)}
  {#if heat>0}
    {#each [[-52,-5],[44,7],[-13,14],[18,-7],[61,-4]] as site,i (i)}
      {@const f=(p*2.7+.23*i)%1}
      <ellipse cx={site[0]} cy={site[1]} rx={.6+2.6*f} ry={.4+1.1*f} fill="none" stroke="#f2ae76" stroke-width="1.1" opacity={heat*(1-f)}/>
    {/each}
    <g opacity={.79*heat}>{@render steam(-38,-22,p+.28)}{@render steam(43,-23,p)}</g>
  {/if}
{/snippet}

{#snippet covered()}
  {@const close=ease(p,.015,.24)}
  {@const elapsed=ease(p,.24,.68)}
  {@const lift=ease(p,.66,.85)}
  {@render simmer(1-.8*(close-lift),elapsed>.5)}
  {#if close>0 && lift<1}
    <g transform="translate({-16*(1-close)-23*lift} {-19*(1-close)-21*lift}) rotate({-4*(1-close)-6*lift}) scale(.85 .97)" opacity={ease(close,0,.19)*(1-ease(lift,.55,1))}>{@render lid()}</g>
  {/if}
  {#if close>.8 && lift<1}<g opacity={(1-lift)*elapsed*.75}>{@render steam(-75,-11,p)}</g>{/if}
  {@render clock(-78,-49,'30 min',elapsed)}
  <g transform="translate({links[7][0]} {links[7][1]+3}) scale(.9) translate(-171 -134)">{@render thermometer(.68+.32*part(p,.83,.97),'71°C')}</g>
{/snippet}

<g stroke="#493c33" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=4}<Beans {step} progress={p}/>
  {:else if step>=5 && step<=9}
    <g transform="translate(155 98) scale(1.15 1.18)">
      {#if step===5}{@render fry()}{:else if step===6}{@render sauceAndStir()}{:else if step===7}{@render season()}{:else if step===8}{@render simmer(ease(p,.09,.81))}{:else if step===9}{@render covered()}{/if}
    </g>
  {:else if step===10}<Serve progress={p}/>{/if}
</g>
