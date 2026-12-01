<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { paste } from './ChickenCouscousFood.svelte';
  import { pot, jet, swirl } from './LaksaKingPrawnNoodlesFood.svelte';
  import { timer } from './PadThai.svelte';
  import { pour } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { tin } from './SamlarKariKhmerRedCurryFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate } from './PierogiFood.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { broth, sides, pieces, liquid, morsel } from './ThaiCoconutVegBrothFood.svelte';

  let { step, progress:p }: {step:number; progress:number} = $props();
  const grains = sites(18);
  const oilTime = $derived(.31*part(p,0,.24));
  const oil = $derived(step===6 ? ease(oilTime,.065,.201) : 1);
  const spread = $derived(step===6 ? ease(p,.46,.88) : 1);
  const stockTime = $derived(part(p,0,.245));
  const milkTime = $derived(part(p,.245,.47));
  const stock = $derived(step===7 ? ease(stockTime,.34,.78) : Number(step>7));
  const milk = $derived(step===7 ? ease(milkTime,.29,.76) : Number(step>7));
  const stir = $derived(step===6 ? part(p,.45,.90) : step===7 ? part(p,.68,.85) : step===9 ? part(p,.53,.80) : 0);
  const soft = $derived(step===8 ? ease(p,.32,.94) : Number(step>8));
  const noodleDrop = $derived(step===8 ? ease(p,.025,.25) : 1);
  const vegTime = $derived(step===8 ? part(p,.28,.66) : 1);
  const sproutTime = $derived(step===9 ? part(p,0,.28) : 1);
  const tomatoTime = $derived(step===9 ? part(p,.28,.53) : 1);
  const simmer = $derived(step===6 ? .39*ease(p,.52,.71) : step===7 ? ease(p,.76,.87) : step===9 ? .74-.42*ease(p,.10,.46)+.68*ease(p,.58,.90) : .74);
  const lipX=153, lipY=64, rim=47;
</script>

{#snippet frying()}
  {#if step===6}<g transform="translate(0 -8)">{@render oilBottle(oilTime)}</g>{/if}
  {#each [0,1] as i (i)}
    {@const start = .184+.125*i}
    {@const t = step===6 ? part(p,start,start+.155) : 1}
    {@const tip = ease(t,.06,.36)}
    {@const fall = part(t,.33,.72)}
    {@const away = ease(t,.69,.97)}
    {@const x = 151+22*i}
    {#if p>=start && away<1}
      <g transform="translate({x+32*away} {57-17*away}) rotate({-41*tip}) scale(.83)" opacity={1-away}>{@render spoon()}</g>
    {/if}
    {#if step===7 || p>=start}
      <g transform="translate({x-6*tip+16*spread*Math.sin(stir*4*Math.PI)} {mix(55,111+2*i,fall*fall)}) scale({(1.18-.38*i)*(1+.48*spread)} {(1.18-.38*i)*(1-.60*spread)})">{@render paste()}</g>
    {/if}
  {/each}
{/snippet}

{#snippet sugar(i:number)}
  {@const start = .47+.105*i}
  {@const t = part(p,start,start+.12)}
  {@const turn = ease(t,.04,.32)}
  {@const ang = -.67*turn}
  {@const leave = ease(t,.74,1)}
  {@const x = 151+16*i}
  {#if p>=start && leave<1}
    <g transform="translate({x+29*leave} {65-18*leave}) rotate({ang*180/Math.PI}) scale(.74)" opacity={1-leave}>{@render spoon()}</g>
  {/if}
  {#if p>=start && stir<.75}
    {#each grains as g (g.i)}
      {@const release = .24+.019*g.i}
      {@const slide = ease(t,release-.14,release)}
      {@const fall = part(t,release,release+.27)}
      {@const dx = mix(7.7*g.x,-8,slide)}
      {@const dy = mix(2.6*g.y-2,1.8,slide)}
      <path d="m-1.6 -.4 1.4 -1.5 2 .6 .2 1.6 -2.1 .7Z" transform="translate({mix(x+dx*Math.cos(ang)-dy*Math.sin(ang),x-5+.62*g.x*14,fall)+7*stir} {mix(65+dx*Math.sin(ang)+dy*Math.cos(ang),110+g.y*3,fall*fall)}) rotate({g.angle})" fill={g.i%3?'#ac7748':'#cea070'} stroke="#916138" stroke-width=".45" opacity={1-ease(stir,0,.75)}/>
    {/each}
  {/if}
{/snippet}

{#snippet liquids()}
  {#if p<.245}{@render pour(stockTime,170,59,110,'#d7ad69',.97)}{/if}
  {#if p>=.245 && p<.47}
    {@const tilt = ease(milkTime,.02,.19)-ease(milkTime,.69,.88)}
    {@const away = ease(milkTime,.74,.98)}
    {@render jet(milkTime,.20,.63,174,56,169,110,'#fff4d8',7)}
    <g transform="translate({174+42*away} {56-18*away}) rotate({-105*tilt}) scale(.96) translate(18 0)" opacity={1-away}>{@render tin('coconut',1-ease(milkTime,.22,.71))}</g>
  {/if}
  {@render sugar(0)}{@render sugar(1)}
{/snippet}

{#snippet ingredients()}
  {@const addingTomatoes = step===9 && p>=.28}
  {@const feed = step===9 ? (addingTomatoes ? tomatoTime : sproutTime) : vegTime}
  {@const entry = step===8 ? ease(p,.268,.30) : addingTomatoes ? ease(p,.28,.30) : 1}
  {#if (step===8 || step===9) && entry>0 && feed<1}
    <g transform={tipPose(feed,lipX,lipY,rim,71)} opacity={entry*(1-ease(feed,.83,.98))}>{@render bowl()}</g>
  {/if}
  {#each sides as side,j (side)}
    {#each pieces as piece (piece)}
      {@const late = piece.kind==='sprout' || piece.kind==='tomato'}
      {@const noodle = piece.kind==='noodle'}
      {@const a = step===9 ? 2*Math.PI*stir : 0}
      {@const dx = side*(33+piece.x)}
      {@const dy = piece.y}
      {@const tx = 160+dx*Math.cos(a)-dy*4.4*Math.sin(a)}
      {@const ty = 110+dy*Math.cos(a)+dx/4.4*Math.sin(a)}
      {#if !late || step>=9}
        {#if noodle && step===8}
          <g transform="translate({mix(160+side*7,tx,noodleDrop)} {mix(49+side*3,ty,noodleDrop)}) rotate({mix(-18,0,noodleDrop)})">{@render morsel(piece,side,soft)}</g>
        {:else}
          {@const load = noodle ? 1 : piece.kind==='sprout' ? sproutTime : late ? tomatoTime : vegTime}
          {@const show = step===8 ? entry : step===9 && piece.kind==='tomato' ? ease(p,.28,.30) : 1}
          <g transform={feedPose(load,lipX,lipY,rim,dx/68,dy/10,.78*piece.order+.20*j,tx,ty)} opacity={show}>
            <g transform="rotate({22*(1-ease(load,.36,.83))})">{@render morsel(piece,side,soft)}</g>
          </g>
        {/if}
      {/if}
    {/each}
  {/each}
  {#if step===8 && p<.30}
    {@const away = ease(p,.235,.30)}
    <g transform="translate({160+38*away} {mix(47,108,noodleDrop)-27*away}) rotate(13) scale(.87)" opacity={1-away}>{@render tongs(.13+.84*away)}</g>
  {/if}
{/snippet}

{#snippet limeJuice()}
  {@const clear = ease(p,.72,.81)}
  {#if clear<1}<g transform="translate({72-42*clear} {62-6*clear}) scale(.68 .83)" opacity={1-clear}>{@render plate()}</g>{/if}
  {#each sides as side,i (side)}
    {@const t = part(p,.01+.351*i,.356+.351*i)}
    {@const up = ease(t,.04,.28)}
    {@const down = ease(t,.69,.97)}
    {@const carry = up-down}
    {@const pinch = ease(t,.29,.47)-.70*ease(t,.57,.68)}
    {@const x = mix(71+side*18,160+side*15,carry)-42*clear}
    {@const y = mix(60+side*2,62,carry)-13*Math.sin(carry*Math.PI)-6*clear}
    {#if clear<1}<g transform="translate({x} {y}) rotate({side*10+(155-side*10)*carry}) scale({.78-.24*pinch} {.71+.09*pinch-.20*down})" opacity={1-clear}>{@render limeHalf()}</g>{/if}
    {#if t>0 && t<1}
      {@const engaged = ease(t,0,.07)-ease(t,.92,1)}
      <g transform="translate({x} {y-2-9*(1-engaged)}) rotate(16) scale(.90)" opacity={engaged}>{@render tongs(.93-.78*pinch)}</g>
    {/if}
    {#each [0,1,2,3,4,5] as n (n)}
      {@const f = part(t,.34+.032*n,.48+.032*n)}
      {@const hit = ease(t,.48+.032*n,.67+.032*n)}
      {@const dx = 160+side*15+(n%3-1)*4.3}
      {#if f>0 && f<1}<path d="M0 -3.4 q4 4 2.2 5.2 q-2.8 2.5 -4.4 -.1 Q-3 1 0 -3.4Z" transform="translate({dx} {mix(69,110,f*f)})" fill="#e6ee9b" stroke="#b3c074" stroke-width=".9"/>{/if}
      {#if hit>0 && hit<1}<ellipse cx={dx} cy="110" rx={1+10*hit} ry={.7+2.6*hit} fill="none" opacity={1-hit} stroke="#ffe2a8" stroke-width="1.3"/>{/if}
    {/each}
  {/each}
  {#if p>.77}<g opacity={ease(p,.77,.795)*(1-ease(p,.94,.995))}>{@render seasoning(part(p,.78,.96),'salt',174,109,22)}</g>{/if}
{/snippet}

{@render burner(160,182,step===6?.75*ease(p,.025,.17):.5)}
{@render pot('#897665')}
{#if oil>0 && stock<1}
  <g transform="translate(159 112) scale({Math.sqrt(oil)})">
    <path d="M-41 0 Q-38 -8 -13 -8 Q3 -10 17 -6 Q41 -6 43 -.5 Q45 5 18 7 Q-5 10 -24 6 Q-43 5 -41 0Z" fill="#d8af54" stroke="#b98f48" stroke-width="1.1"/>
    <path d="M-35 -.6 q6 -5 19 -5.3 M17 4.7 q9 -.3 16 -2.7" fill="none" stroke="#f7d985" stroke-width="1.5"/>
  </g>
{/if}
{#if spread>0 && stock<1}
  <g transform="translate(159 112) scale({.3+.7*spread} {.45+.55*spread})" opacity={spread}>
    <path d="M-38 0 Q-32 -6 -16 -6 Q-28 -4 -26 -2 Q-13 -6 1 -4 Q8 -7 25 -4 Q38 -2 32 1 Q26 4 11 4 Q22 2 22 1 Q2 7 -16 5 Q-20 3 -12 2 Q-30 5 -38 2Z" fill="#b1472c" stroke="#98412a" stroke-width="1"/>
    <path d="M-31 0q8 -3 14 -3 M3 2q9 -1 16 -4 M-16 4q6 0 11 -1" fill="none" stroke="#e38045" stroke-width="1.2"/>
  </g>
{/if}
{#if step===6 || (step===7 && stock<1)}{@render frying()}{/if}
{#if stock>0}
  {@const color = step>7 ? broth : `rgb(${mix(186,233,milk)} ${mix(115,179,milk)} ${mix(61,119,milk)})`}
  {@render liquid(160,111-milk,(73+4*milk)*Math.sqrt(stock),(16.4+3*milk)*Math.sqrt(stock),color,stock)}
  {#if step===7 && milkTime>.23 && stir<.93}{@render swirl(.4*milk+stir,'#fff0cc',.89*milk*(1-ease(stir,.1,.93)),163,110)}{/if}
{/if}
{#if step>=8}{@render ingredients()}{/if}
{@render bubbles(p,160,step===6?112:110,step===6?35:69,step===6?5:15,simmer)}
{#if simmer>0}<g opacity={.75*simmer}>{@render steam(123,89,p)}{@render steam(193,85,p+.3)}</g>{/if}
{#if step===7}{@render liquids()}{:else if step===10}{@render limeJuice()}{/if}
{#if step===6 || step===7 || step===9}
  {@const reach = ease(stir,0,.07)-ease(stir,.9,1)}
  {#if reach>0}
    {#if step!==6}{@render swirl(stir,'#ffe0ab',.66*Math.sin(stir*Math.PI))}{/if}
    <g opacity={Math.min(1,reach*4)}><WoodenSpoon x={160+39*Math.sin(4*Math.PI*stir)+12*(1-reach)} y={110-8*Math.cos(4*Math.PI*stir)-26*(1-reach)} angle={19+15*Math.sin(4*Math.PI*stir)}/></g>
  {/if}
{/if}
{#if step===6 || step===7 || step===8}
  {@const start = step===6 ? .51 : step===7 ? .82 : .64}
  {#if p>start}<g opacity={ease(p,start,start+.05)}>{@render timer(step===6?'1 min':step===7?'3 min':'4–6 min',part(p,start,.98))}</g>{/if}
{/if}
