<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { oil, fond } from './BeefBourguignonFood.svelte';
  import { oilMeasure } from './BakedWhiteSausageWithSauerkrautFood.svelte';
  import { butter } from './BeefStroganoffFood.svelte';
  import { cupPour, lid } from './OssobucoFood.svelte';
  import { timer } from './PadThai.svelte';
  import { plate, steam, bubbles } from './PierogiFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { broth, positions, vegetables, stockSurface } from './BroccoliStiltonSoupFood.svelte';
  import { ease, part } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const oilTime=$derived(2*part(p,.015,.69));
  const measure=$derived(Math.min(1,Math.floor(oilTime)));
  const oily=$derived(step===5?(measure+ease(oilTime-measure,.65,.82))/2:1);
  const medium=$derived(step===5?.58*ease(p,.04,.68):.58);
  const feeds=$derived([
    step<6?-1:step===6?part(p,0,.39):1,
    step<7?-1:step===7?part(p,0,.51):1,
    step<9 || (step===9 && p<.54)?-1:step===9?part(p,.56,.98):1,
    step<11?-1:step===11?part(p,0,.53):1
  ]);
  const waterTime=$derived(part(p,.54,.79));
  const stockTime=$derived(part(p,.17,.62));
  const stock=$derived(step<9?0:step===9?ease(stockTime,.24,.8):1);
  const wilt=$derived(step<6?0:step===6?ease(p,.34,.92):1);
  const soft=$derived(step<8?0:step===8?.35*ease(p,.36,.95):step===9?.35:step===10?.35+.65*ease(p,.04,.90):1);
  const cook=$derived(step===11?ease(p,.37,.93):0);
  const activeStir=$derived(step===6?part(p,.30,.57)+part(p,.72,.95):step===7?part(p,.31,.94)*2:0);
  const angle=$derived(.7*Math.sin(activeStir*2*Math.PI));
  const melt=$derived(step===7?ease(p,.47,.89):step>7?1:0);
  const simmer=$derived(step===9?.23*stock:step===10?.5:step===11?.50+.2*cook:0);
  const forkLift=$derived(step===10?13*(ease(p,.74,.82)-ease(p,.84,.93)):0);
</script>

{#snippet mound(feed:number,x:number,appear=1)}
  {#if feed>=0 && feed<1}<g opacity={appear*(1-ease(feed,.81,1))} transform={tipPose(Math.min(feed,.81),x,75,45,67)}>{@render plate()}</g>{/if}
{/snippet}

{#snippet stirring()}
  {@const enter=ease(p,step===6?.29:.30,step===6?.38:.40)}
  {@const leave=ease(p,.925,.99)}
  {@const dy=1-enter+leave}
  {#if enter>0 && leave<1}
    <g opacity={enter*(1-leave)}><WoodenSpoon x={162+32*Math.sin(activeStir*2*Math.PI)+26*dy} y={114-6*Math.cos(activeStir*2*Math.PI)-39*dy} angle={23+15*Math.cos(activeStir*2*Math.PI)}/></g>
  {/if}
{/snippet}

<g transform="translate(160 109) scale(1.16) translate(-160 -112)">
  {@render burner(160,172,medium)}
  <SoupVessel fill="#816f5d"/>
  <g transform="translate(160 114) scale(.46 .40)" opacity={1-stock}>{@render oil(oily)}</g>
  {#if step===5}
    <g transform="translate(160 114) scale(.80) translate(-160 -112)">{@render oilMeasure(oilTime-measure,160,112)}</g>
    <g opacity={ease(p,.57,.88)} fill="none" stroke="#f7dd8e" stroke-width="1.3"><path d="M135 114q6 -3 13 -3m19 7q9 .4 16 -2" transform="translate({1.7*Math.sin(p*24)} 0)"/></g>
  {:else}
    {#if step===6}
      <g transform="translate(160 114) scale(.5 .44)">{@render fond(ease(p,.43,.57)-ease(p,.62,.75))}</g>
    {/if}
    {@render stockSurface(stock)}
    {#if step===6}{@render mound(feeds[0],148)}
    {:else if step===7}{@render mound(feeds[1],148)}
    {:else if step===9}{@render mound(feeds[2],156,ease(p,.54,.56))}
    {:else if step===11}{@render mound(feeds[3],148)}{/if}
    {#if step>=7 && stock<1}
      <g transform="translate(157 114)" opacity={melt*.72*(1-stock)}><ellipse rx={13+28*melt} ry={3.5+4*melt} fill="#e6bd52" stroke="none"/><path d="M-24 0q8 -3 13 -3m22 6q6 0 11 -2" fill="none" stroke="#f9e3a1" stroke-width="1.8"/></g>
    {/if}
    {@render vegetables(feeds,wilt,soft,cook,angle,simmer,p,1,forkLift)}
    {#if step===7 && melt<1}
      <g transform="{feedPose(feeds[1],148,75,45,.4,-.54,.71,155+6*Math.sin(activeStir*6),114)} scale({.78*(1-melt)})">{@render butter()}</g>
    {/if}
    {#if stock>0}
      <ellipse cx="160" cy="112" rx={60*Math.sqrt(stock)} ry={14.9*Math.sqrt(stock)} fill={broth} opacity={.16*stock} stroke="none"/>
      {@render bubbles(p,simmer)}
    {/if}
    {#if step===6 || step===7}{@render stirring()}{/if}
    {#if step===10 && p>.59 && p<.99}
      {@const above=1-ease(p,.6,.73)+ease(p,.93,.99)}
      {@const v=positions[11]}
      <g transform="translate({160+50*v.x+simmer*Math.sin(p*16+11)+19*above} {113+9*v.y+simmer*.8*Math.cos(p*16+11)-forkLift-29*above}) scale(.83)" opacity={1-above}>{@render fork()}</g>
    {/if}
    {#if step===6 && p>.53 && p<.81}
      <g opacity={ease(p,.53,.55)-ease(p,.78,.81)}>{@render cupPour(waterTime,186,75,179,114,'#a4ced4',.25,.62)}</g>
    {:else if step===9 && p>.15 && p<.64}
      <g opacity={ease(p,.15,.18)-ease(p,.60,.64)}>{@render cupPour(stockTime,174,79,167,113,broth,1,.96)}
        <g transform="translate(182 63) scale(.6 .68)">{@render steam(p,.72*(1-stock))}</g>
      </g>
    {/if}
    {#if step===8 || step===9}
      {@const up=step===8?1-ease(p,.035,.40):ease(p,.015,.22)}
      <g transform="translate(199 91) scale(.65 .75)" opacity={1-up}>{@render steam(p,.63)}</g>
      {#if up<1}<g transform="translate({160+39*up} {111-59*up}) rotate({16*up}) scale(.65 .94)" opacity={1-ease(up,.70,1)}>{@render lid()}</g>{/if}
    {/if}
    {#if step===6 || step===7 || step>=9}
      <g transform="translate(156 88)">{@render steam(p,step>=9?.62*stock:step===7?.31:.28*wilt)}</g>
    {/if}
  {/if}
</g>
{#if step===8 || step===10 || step===11}
  {@const start=step===8?.4:step===10?0:.50}
  <g opacity={ease(p,start,start+.09)}>{@render timer(step===10?'10–15 min':'5 min',part(p,start+.05,.96))}</g>
{/if}
