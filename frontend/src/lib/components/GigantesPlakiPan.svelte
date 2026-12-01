<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, fat } from './CarbonaraFood.svelte';
  import { bubbles, paste, stream } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { stirring } from './ChiliConCarneFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { dish, seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { point } from './MolassesBakedBeansFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { ease, part, mix, spoon, sieve } from './ZucchiniKitchen.svelte';
  import { gigante, beans, tomatoChunk, tomatoes, seasoningBit, red, tomatoJuice, sauceFlecks, sauce, alliums } from './GigantesPlakiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const grains=sites(13);
  const additions=[0,1,2,3,3];
  const smear='M-65 3 C-65 -9 -34 -13 -14 -12 C28 -16 62 -8 62 1 C61 12 30 18 -1 16 C-29 17 -38 5 -11 1 Q15 -5 33 0';
</script>

{#snippet panBase(heat:number)}{@render burner(146,175,heat)}<Skillet />{/snippet}
{#snippet pasteBase(stir:number)}
  <g transform="translate(146 120) scale(1.35 1.8) translate(-146 -120)" opacity=".57">{@render fat(1)}</g>
  <g transform="translate(146 120)">
    {#if stir>0}<path d="M-76 -1C-70 -12 -36 -18 -14 -16Q17 -22 52 -12C86 -8 87 5 61 12Q18 22 -21 19C-52 20 -79 12 -76 -1Z" fill="#b65234" stroke="none" opacity={.84*stir} />{/if}
    {@render alliums(.60*Math.sin(stir*Math.PI*4)*Math.sin(Math.PI*stir),stir)}
    {#if stir>0 && stir<1}<g fill="none" opacity={.91*(1-ease(stir,.42,1))}><path d={smear} pathLength="1" stroke="#b44a30" stroke-width={5+5*stir} stroke-dasharray="1" stroke-dashoffset={1-stir} /><path d={smear} pathLength="1" stroke="#dc7049" stroke-width="2.1" stroke-dasharray="1" stroke-dashoffset={1-stir} /></g>{/if}
  </g>
{/snippet}

{#snippet puree()}
  {@const stirred=ease(p,.40,.89)}
  {@render panBase(.52)}{@render pasteBase(stirred)}
  {#each [0,1] as i (i)}
    {@const f=part(p,.01+.185*i,.205+.185*i)}
    {@const present=ease(f,0,.24)-ease(f,.72,1)}
    {@const drop=part(f,.42,.67)}
    {@const x=118+35*i}
    {@const y=65-25*(1-present)}
    {#if f>0 && f<1}<g transform="translate({x} {y}) rotate({48*ease(f,.19,.53)}) scale(.83)" opacity={present}>{@render spoon()}{#if drop===0}<g transform="translate(0 -3) scale(.71 .63)">{@render paste()}</g>{/if}</g>{/if}
    {#if drop>0 && stirred<1}
      <g transform="translate({mix(x,x-4,drop)} {mix(y,122-i*5,drop*drop)}) scale({.59*(1+.87*stirred)} {.55*(1-.69*stirred)})" opacity={1-stirred}>{@render paste()}</g>
    {/if}
  {/each}
  {@render stirring(part(p,.37,.93))}
  {#if stirred>0}<g opacity={stirred}>{@render steam(170,91,p)}{@render clock(246,46,'1 min',stirred)}</g>{/if}
{/snippet}

{#snippet spices(k:number,t:number,soft:number)}
  {@const x=95+32*k}
  {@const arrive=ease(t,0,.17)}
  {@const leave=ease(t,.71,.98)}
  {@const xx=x+10*(1-arrive)+13*leave}
  {@const yy=66-14*(1-arrive)-25*leave}
  {@const tilt=41*ease(t,.18,.47)}
  {#if t>0 && leave<1}
    <g transform="translate({xx} {yy}) rotate({tilt}) scale({k===2?.54:.77})" opacity={arrive*(1-leave)}>
      {@render spoon()}
      {#each grains as d (d.i)}
        {@const at=.30+.30*d.i/(grains.length-1)}
        {#if t<at}<g transform="translate({d.x*9} {-3+d.y*4}) rotate({d.angle})">{@render seasoningBit(k,d.i)}</g>{/if}
      {/each}
    </g>
  {/if}
  {#each grains as d (d.i)}
    {@const at=.30+.30*d.i/(grains.length-1)}
    {@const drop=part(t,at,at+.18)}
    {#if drop>0 && soft<1}<g transform="translate({mix(x+5+d.x*3,x+d.x*16,drop)} {mix(66,120+d.y*8,drop*drop)}) rotate({d.angle+58*drop})" opacity={1-soft}>{@render seasoningBit(k,d.i)}</g>{/if}
  {/each}
{/snippet}

{#snippet addTomatoes()}
  {@const tilt=29*ease(p,.045,.125)}
  {@const away=ease(p,.24,.335)}
  {@const soft=ease(p,.70,.96)}
  {@const pooled=ease(p,.12,.32)*.27+.73*soft}
  {@render panBase(.37)}{@render pasteBase(1)}
  <g transform="translate({mix(126,146,pooled)} 120) scale({Math.sqrt(pooled)})" opacity={pooled}>{@render tomatoJuice()}</g>
  {#if away<1}<g transform="translate({132-105*away} {65-47*away}) rotate({tilt}) scale(.69) translate(-84 0)" opacity={1-away}>{@render plate()}</g>{/if}
  {#each tomatoes as d (d.i)}
    {@const at=.094+.113*d.i/(tomatoes.length-1)}
    {@const slide=ease(p,at-.075,at)}
    {@const drop=part(p,at,at+.075)}
    {@const start=point(132,65,.69,tilt,(-84+58*d.x)*(1-slide),11*d.y*(1-slide))}
    <g transform="translate({mix(start[0],146+77*d.x,drop)} {mix(start[1],120+21*d.y,drop*drop)}) rotate({d.angle+tilt*(1-drop)}) scale({.72+.13*drop})">{@render tomatoChunk(d.i,soft)}</g>
  {/each}
  {#each additions as kind,i (i)}{@render spices(kind,part(p,.235+.104*i,.402+.104*i),soft)}{/each}
  {#if soft>0}<g opacity={soft}><g transform="translate(146 120)">{@render sauceFlecks()}</g>{@render bubbles(p,146,119,82,22,.86)}{@render steam(124,92,p)}{@render clock(250,47,'2–3 min',soft)}</g>{/if}
{/snippet}

{#snippet foldBeans()}
  {@const tilt=37*ease(p,.035,.16)}
  {@const away=ease(p,.36,.48)}
  {@const stir=part(p,.40,.96)}
  {@const phase=stir*Math.PI*4}
  {@const sweep=Math.sin(Math.PI*stir)}
  {@const angle=.80*Math.sin(phase)*sweep}
  {@const folded=ease(stir,.08,.92)}
  {@render panBase(.23)}<g transform="translate(146 120)">{@render sauce(0,angle)}</g>
  {#if away<1}<g transform="translate({135-112*away} {66-46*away}) rotate({tilt}) scale(.73) translate(-60 0)" opacity={1-away}>{@render sieve()}</g>{/if}
  {#each beans as b (b.i)}
    {@const at=.12+.18*b.i/(beans.length-1)}
    {@const slide=ease(p,at-.075,at)}
    {@const drop=part(p,at,at+.1)}
    {@const start=point(135,66,.73,tilt,(-60+50*b.x)*(1-slide),7*b.y*(1-slide))}
    {@const tx=mix(133+36*b.x,146+81*(b.x*Math.cos(angle)-b.y*Math.sin(angle)),folded)}
    {@const ty=mix(121+13*b.y,120+21*(b.y*Math.cos(angle)+b.x*Math.sin(angle)),folded)-4*sweep*Math.max(0,Math.sin(phase+b.i*.16))}
    <g transform="translate({mix(start[0],tx,drop)} {mix(start[1],ty,drop*drop)}) rotate({b.angle+tilt*(1-drop)+angle*21}) scale({.63+.37*drop})">{@render gigante(b.i,1,folded*.85+.15*drop)}</g>
  {/each}
  {#if stir>0 && stir<1}
    {@const reach=ease(stir,0,.1)-ease(stir,.88,1)}
    <g opacity={reach}><WoodenSpoon x={144+48*Math.cos(phase)} y={122+12*Math.sin(phase)-25*(1-reach)} angle={33+23*Math.sin(phase)} /></g>
  {/if}
{/snippet}

{#snippet transfer()}
  {@const tilt=-25*(ease(p,.065,.30)-ease(p,.79,.96))}
  {@const empty=ease(p,.24,.78)}
  {@const leave=ease(p,.79,.96)}
  {@const lipX=115+17*leave}
  {@const lipY=96-9*leave}
  {@const dx=162}
  {@const dy=137}
  <g transform="translate({dx-160} {dy-123})">{@render dish()}</g>
  <clipPath id="{id}-pool"><ellipse cx={mix(116,dx,empty)} cy={dy} rx={130*Math.sqrt(empty)} ry={40*Math.sqrt(empty)} /></clipPath>
  <g clip-path="url(#{id}-pool)"><g transform="translate({dx} {dy}) scale(1.25 1.04)">{@render sauce()}</g></g>
  {#if leave<1}<g transform="translate({lipX} {lipY}) rotate({tilt}) scale(.57) translate(-44 -120)" opacity={1-leave}>
    <Skillet /><g transform="translate({146-92*empty} 120) scale({1-empty})">{@render sauce()}</g>
  </g>{/if}
  {@render stream(lipX,lipY,116,dy,red,8,ease(p,.19,.27)-ease(p,.74,.82))}
  {#each beans as b (b.i)}
    {@const at=.22+.43*(1+b.x)/2}
    {@const roll=ease(p,at-.14,at)}
    {@const drop=part(p,at,at+.14)}
    {@const start=point(lipX,lipY,.57,tilt,(102+81*b.x)*(1-roll),21*b.y*(1-roll))}
    <g transform="translate({mix(start[0],dx+101.25*b.x,drop)} {mix(start[1],dy+21.84*b.y,drop*drop)}) rotate({b.angle+tilt*(1-drop)}) scale({mix(.57,1.25,drop)} {mix(.57,1.04,drop)})">{@render gigante(b.i,1,1)}</g>
  {/each}
{/snippet}

{#if step===12}{@render puree()}
{:else if step===13}{@render addTomatoes()}
{:else if step===14}
  {@render panBase(.25)}<g transform="translate(146 120)">{@render sauce()}</g>
  {@render bubbles(p,146,119,82,22,.36)}{@render seasoning(part(p,0,.51),'salt',119,122,41)}
  {#if p>.45}{@render seasoning(part(p,.45,.98),'pepper',170,120,41)}{/if}
{:else if step===15}{@render foldBeans()}
{:else if step===16}{@render transfer()}{/if}
