<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { liquid } from './ThaiCoconutVegBrothFood.svelte';
  import { pot, swirl } from './LaksaKingPrawnNoodlesFood.svelte';
  import { bubbling } from './ThaiCurryNoodleSoupFood.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { paste } from './ChickenCouscousFood.svelte';
  import { spoonPour } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';
  import { pour } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { broth, sides, bite, foodDefs, courses, limes, fish, panX, type Piece } from './ThaiStyleFishBrothWithGreensFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const phase=(start:number,end:number)=>part(p,start,end);
  const fishCook=$derived(step===7?.50*ease(p,.63,.94):step===8?.50:step===9?.50+.50*ease(p,.03,.45):0);
  const cooked=$derived(step===9?ease(p,.06,.47):0);
  const flake=$derived(step===9?ease(p,.46,.54):0);
  const stir=$derived(step===4?phase(.70,.94):step===8?phase(.66,.93):0);
  const brothMix=$derived(step===4?ease(stir,.01,.88):1);
  const simmer=$derived(step===5?ease(p,.09,.43):step===7?.85-.70*ease(p,.07,.30)+.74*ease(p,.54,.73):step===8?.86-.44*ease(p,.08,.56):step===9?.42+.48*ease(p,0,.24):0);
  const reach=$derived(step===4?ease(p,.65,.71)-ease(p,.94,.995):step===8?ease(p,.62,.68)-ease(p,.93,.995):0);
  const lipX=157,lipY=63,rim=44;
  const feedTime=(kind:string)=>kind==='noodle'?phase(.01,.25):kind==='prawn'?phase(.24,.45):phase(.44,.67);
  const feedEnter=(kind:string)=>kind==='noodle'?1:kind==='prawn'?ease(p,.217,.24):ease(p,.417,.44);
  function surfacePos(b:Piece,s:number) {
    const dx=panX(b,s),dy=b.y,angle=stir*2*Math.PI;
    return {x:160+dx*Math.cos(angle)-dy*4.5*Math.sin(angle),y:110+dx/4.5*Math.sin(angle)+dy*Math.cos(angle)};
  }
  function fishSpoon(j:number) {
    const t=part(p,j*.285,.32+j*.285),side=sides[j];
    const down=ease(t,.06,.46),tip=ease(t,.40,.66)-ease(t,.75,.98),exit=ease(t,.73,1);
    return {t,tip,enter:j?ease(p,.268,.298):1,x:mix(215,160+side*27,down)+51*exit,y:mix(70,110,down)-7*Math.sin(Math.PI*down)-47*exit};
  }
</script>

{#snippet liquidBase()}
  {@const water=step===4?ease(phase(.50,.70),.30,.76):1}
  {@const color=step===4?`rgb(${mix(220,214,brothMix)} ${mix(180,141,brothMix)} ${mix(107,76,brothMix)})`:broth}
  {@render burner(160,182,step===4?0:step===5?.20+.48*ease(p,.02,.22):.62)}
  {@render pot('#897665')}
  {@render liquid(160,110+2*(1-water),72+5*water,16.9+2.5*water,color,.15+.85*brothMix)}
{/snippet}

{#snippet assemble()}
  {@const pasteT=phase(0,.18)}
  {@const tip=ease(pasteT,.07,.34)}
  {@const fall=part(pasteT,.29,.69)}
  {@const away=ease(pasteT,.68,.99)}
  {@const change=ease(stir,.02,.82)}
  {#if pasteT<1}<g transform="translate({139+23*away} {57-17*away}) rotate({-42*tip}) scale(.89)" opacity={1-away}>{@render spoon()}</g>{/if}
  {#if change<1}<g transform="translate({mix(139-4*tip,135+36*change,fall)} {mix(53,112,fall*fall)}) scale({1+.89*change} {1-.59*change})" opacity={1-change}>{@render paste()}</g>{/if}
  {#if p>=.16 && p<.35}
    {@const t=phase(.17,.35)}
    <g transform="translate(149 61) rotate({35*ease(t,.04,.24)}) translate(-34 0) scale({34/71})" opacity={ease(p,.16,.18)-ease(t,.81,1)}>{@render bowl()}</g>
  {/if}
  {#if p>=.335 && p<.52}
    {@const t=phase(.35,.52)}
    <g opacity={ease(p,.335,.35)-ease(t,.80,1)}>
      <g transform="translate(73 66) scale(.44)">
        {@render bowl()}<ellipse rx="63" ry="13.6" fill="#936137" stroke="none"/>
        <path d="M-23 27l9 -7 -1 5Q2 12 20 24Q5 37 -15 29L-22 34Z" fill="#d5e0bb" stroke="#517977" stroke-width="2"/><circle cx="12" cy="23" r="1.7" fill="#517977" stroke="none"/>
      </g>
      {@render spoonPour(t,175,111,'#98592e',false)}
    </g>
  {/if}
  {#if p>=.35 && change<1}<ellipse cx="175" cy="111" rx={11*ease(p,.39,.48)} ry={3.5*ease(p,.39,.48)} fill="#975d35" stroke="none" opacity={.88*(1-change)}/>{/if}
  {#if p>=.495 && p<.70}<g opacity={ease(p,.495,.515)}>{@render pour(phase(.50,.70),185,57,110,'#a6d8dd',.87)}</g>{/if}
  {#if stir>0 && stir<1}{@render swirl(stir,'#b2542f',.78*Math.sin(Math.PI*stir))}{/if}
{/snippet}

{#snippet limeLeaves()}
  {@const t=step===4?phase(.17,.35):1}
  {#if step!==4 || p>=.16}
    {#each sides as s,j (s)}
      {#each limes as b (b)}
        {@const dest=surfacePos(b,s)}
        {@const order=(j*2+b.n)/3}
        <g transform="{feedPose(t,149,61,34,s*(.42+.18*b.n),(b.n-.5)*.8,order,dest.x,dest.y)} rotate({16*(1-ease(t,.24+.36*order,.43+.36*order))})" opacity={step===4?ease(p,.16,.18):1}>{@render bite(id,b,s,0,0,0)}</g>
      {/each}
    {/each}
  {/if}
{/snippet}

{#snippet lowerFish()}
  {#each sides as s,j (s)}
    {@const a=fishSpoon(j)}
    {#if a.enter>0}
      {#if a.t<1}<g transform="translate({a.x} {a.y}) rotate({27*a.tip}) scale(1.15) translate(11 1)" opacity={a.enter*(1-ease(a.t,.88,1))}><KitchenLadle full={.38*ease(a.t,.40,.55)*(1-ease(a.t,.60,.82))} liquid={broth}/></g>{/if}
      {#each fish as b (b)}
        {@const release=ease(a.t,.46+.03*b.n,.68+.03*b.n)}
        {@const bx=a.x+(b.n%2?7:-7)+4*a.tip}
        {@const by=a.y-4+3.1*Math.floor(b.n/2)}
        <g transform="translate({mix(bx,160+panX(b,s),release)} {mix(by,110+b.y,release)}) scale({mix(.65,1,release)})" opacity={a.enter}>{@render bite(id,b,s,fishCook,0,0)}</g>
      {/each}
    {/if}
  {/each}
{/snippet}

{#snippet seafoodGreens()}
  {#if step===8}
    {#each ['noodle','prawn','pak'] as kind (kind)}
      {@const t=feedTime(kind)}
      {@const enter=feedEnter(kind)}
      {#if enter>0 && t<1}<g transform={tipPose(t,lipX,lipY,rim,kind==='noodle'?60:71)} opacity={enter*(1-ease(t,.81,1))}>
        {#if kind==='noodle'}{@render colander()}{:else}{@render bowl()}{/if}
      </g>{/if}
    {/each}
  {/if}
  {#each courses as b (b)}
    {#each sides as s,j (s)}
      {@const dest=surfacePos(b,s)}
      {@const fixed=b.kind==='fish' || step===9}
      {@const t=fixed?1:feedTime(b.kind)}
      {@const enter=fixed?1:feedEnter(b.kind)}
      {@const order=b.kind==='noodle'?j:b.kind==='prawn'?(j+2*b.n)/3:(j+2*b.n)/7}
      {#if enter>0}
        <g transform={fixed?`translate(${dest.x} ${dest.y})`:feedPose(t,lipX,lipY,rim,s*(.43+.012*b.x),b.y/13,order,dest.x,dest.y)} opacity={enter}>
          {@render bite(id,b,s,fishCook,step===9?.31+.69*cooked:.31*stir,flake)}
        </g>
      {/if}
    {/each}
  {/each}
{/snippet}

{#snippet checkSeafood()}
  {@const reach=ease(p,.34,.45)-ease(p,.54,.62)}
  {#if reach>0}
    <g transform="translate({188+14*(1-reach)+4*flake} {119-28*(1-reach)}) rotate({-8+13*flake}) scale(.73)" opacity={reach}>{@render fork()}</g>
  {/if}
  {#if p>=.57 && p<.81}
    {@const insertion=ease(p,.57,.67)-ease(p,.742,.81)}
    <g transform="translate(187 119) scale(.91) translate(-171 -134)">{@render thermometer(.68+.32*insertion,'63°C')}</g>
  {:else if p>=.80}
    <g transform="translate(110 111) scale(.91) translate(-171 -134)">{@render thermometer(.68+.32*ease(p,.80,.923),'63°C')}</g>
  {/if}
{/snippet}

{#if step>=8}{@render foodDefs(id,cooked)}{/if}
{@render liquidBase()}
{#if step===4}{@render assemble()}{/if}
{@render limeLeaves()}
{#if step===7}{@render lowerFish()}{:else if step===8 || step===9}{@render seafoodGreens()}{/if}
{#if reach>0}
  <g opacity={Math.min(1,reach*3)}><WoodenSpoon x={160+41*Math.sin(stir*4*Math.PI)+18*(1-reach)} y={110-8*Math.cos(stir*4*Math.PI)-39*(1-reach)} angle={22+16*Math.sin(stir*4*Math.PI)}/></g>
{/if}
{#if simmer>0}
  {@render bubbling(p*3.2,.18,simmer)}
  <g opacity={.58*simmer}>{@render steam(126,89,p)}{@render steam(194,90,p+.27)}</g>
{/if}
{#if step===5 || step===7 || step===9}
  {@const start=step===5?.38:step===7?.65:.035}
  <g opacity={ease(p,start,start+.08)}>{@render timer(step===5?'5 min':step===7?'2 min':'2–3 min',phase(start,step===9?.48:.98))}</g>
{/if}
{#if step===9}{@render checkSeafood()}{/if}
