<svelte:options namespace="svg" />

<script lang="ts">
  import Roux from './CannelloniWithPumpkinAndBechamelSauce.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { yolk } from './CarbonaraEggs.svelte';
  import { fork, counterBase, panToCounter, stream } from './CarbonaraFood.svelte';
  import { beat } from './PancakeBatter.svelte';
  import { feta } from './RoastedPumpkinWithFetaFood.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { pan, clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  let {step,progress:p}: {step:number;progress:number}=$props();
  const id=$props.id();
  const curds=sites(28), foam=sites(18);
  const yolks=[[-23,-2],[18,-3],[-1,5]];
  const move=$derived(step===22?ease(p,.04,.45):step===23?1:0);
  const lift=$derived(step===22?17*Math.sin(Math.PI*move):0);
  const whip=$derived(part(p,.03,.94));
  const mixed=$derived(step===16?ease(whip,.15,.78):1);
  const incorporated=$derived(step===23?ease(p,.47,.86):0);
  const thick=$derived(step===21?ease(p,.40,.84):1);
  const sauce=$derived(`hsl(${44-2*incorporated} ${68+8*incorporated}% ${87-12*incorporated}%)`);
</script>

{#snippet crumb(i:number)}
  <path d={i%2?'M-4 -.6l2-2.7 2 .6 1.5-.8L4 .2 2 3l-2 .4-1.6-.9-1.6.1Z':'M-4 0l1.5-2.8 2.2.3L2-3l1.7 2.1-.4 3L.6 3.3l-2-.9L-3.5 2Z'} fill={i%4?'#faf2d9':'#e9dcc1'} stroke="#b6a48b" stroke-width=".8" /><path d="m-1.8-1 .9-.3M.6 1.4l1-.8" fill="none" stroke="#cabb9d" stroke-width=".8" />
{/snippet}
{#snippet beaten(amount:number)}
  {#if amount>0}<g transform="scale({Math.sqrt(amount)})"><ellipse rx="56" ry="11.8" fill="#edb449" stroke="#bb8737" stroke-width="1.15" />
    <path d="M-36 1q-4-7 18-8m26 14q18 .3 27-4" fill="none" stroke="#ffd77d" stroke-width="1.9" />
    {#each foam as s (s.i)}<ellipse cx={47*s.x} cy={8*s.y} rx={1.15+.45*(s.i%3)} ry=".89" stroke="none" fill="#f7d17c" />{/each}
  </g>{/if}
{/snippet}

{#if step===16 || step===17}
  {@const aside=step===17?ease(p,.80,.98):0}
  {@const strokes=step===17?4*part(p,.035,.76):0}
  {@const n=Math.min(3,Math.floor(strokes))}
  {@const f=strokes-n}
  {@const scrape=ease(f,.23,.70)}
  {@const retreat=ease(p,.75,.84)}
  {@const edge=38-19.2*(n+scrape)}
  <g transform="translate({155+65*aside} {131-12*aside}) scale({1.12-.32*aside})">
    {@render bowl()}{@render beaten(mixed)}
    {#if mixed<1}{#each yolks as xy (xy)}{@render yolk(xy[0]+5*mixed,xy[1],1.53*(1-mixed))}{/each}{/if}
  </g>
  {#if step===16}
    {@render beat(155,129,whip)}
  {:else}
    {#if retreat<1}<g opacity={1-retreat} transform="translate({101-74*retreat} {68-23*retreat}) rotate(10)">
      <g transform="scale(.60 .64)">{@render plate()}</g>
      <g transform="translate(9 -6) scale(.93)">
        <clipPath id="{id}-feta"><path d="M-40 -22H{edge}l-1.9 6 2 4-2.8 4 2.2 4-2.3 4 2.6 5-1.4 4 1.3 4v6H-40Z" /></clipPath>
        {#if strokes<4}<g clip-path="url(#{id}-feta)">{@render feta()}</g>{/if}
        <g transform="translate({edge-9+11*scrape} {-31+19*(ease(f,.04,.26)-ease(f,.73,.96))+8*scrape}) rotate(-9) scale(.83)">{@render fork()}</g>
      </g>
    </g>{/if}
    {#each curds as s (s.i)}
      {@const cycle=Math.floor(s.i/7)}
      {@const local=strokes-cycle}
      {@const release=.28+(s.i%7)*.055}
      {@const slip=ease(local,release,release+.16)}
      {@const drop=part(local,release+.15,release+.39)}
      {@const destX=155+65*aside+(1.12-.32*aside)*49*s.x}
      {@const destY=131-12*aside+(1.12-.32*aside)*8*s.y}
      {#if local>release}<g transform="translate({mix(mix(141-cycle*17,147,slip),destX,drop)} {mix(mix(61+s.y*4,74,slip),destY,drop*drop)}) rotate({s.angle+drop*33}) scale({.88-.15*aside})">{@render crumb(s.i)}</g>{/if}
    {/each}
  {/if}
{:else if step>=18 && step<=20}
  <Roux step={step-5} progress={p} />
  {#if step===19 && p>.40}<g opacity={ease(p,.40,.49)}>{@render clock(263,164,'3 min',part(p,.40,.96))}</g>{/if}
{:else}
  <g transform="translate(14 5)">
    {@render counterBase(move,step===21?.68:step===22?.68*(1-ease(p,.04,.19)):0)}
    <g transform={panToCounter(move)}><g transform="translate({146*move-14} {-5-lift})">
      {@render pan(160,113,'#756d60')}
      <ellipse cx="160" cy="113" rx="80.6" ry="18.4" fill={sauce} stroke="#c8ae7e" stroke-width="1" />
      <path d="M95 109q11-5 28-6m57 23q19-1 29-6" stroke="#fffae7" fill="none" stroke-width="2.2" />
      {#if thick>0}<g opacity={thick} fill="none"><path d="M104 115q19-10 42-5t40 .5q15-5 29-4m-94 15q14 5 31 1" stroke="#d7b98a" stroke-width="2.3" /><path d="M106 114q17-8 34-5m42 3 12-3" stroke="#fff5d6" stroke-width="2.3" /></g>{/if}
      <g opacity={1-.58*incorporated}>
        {@render seasoning(step===21?part(p,0,.24):1,'salt',133,113,28)}
        {#if step!==21 || p>.17}{@render seasoning(step===21?part(p,.17,.42):1,'nutmeg',179,113,40)}{/if}
      </g>
      {#if step===21}
        {@const stir=part(p,.33,.79)}
        {@const enter=ease(stir,0,.14)}
        {@const up=ease(p,.77,.88)}
        {@const x=160+40*Math.cos(4*Math.PI*stir)}
        {@const y=113+9*Math.sin(4*Math.PI*stir)-26*(1-enter)-30*up}
        {@render bubbles(p,160,113,68,13,.44*thick)}
        {#if enter>0}<g opacity={enter*(1-ease(p,.92,1))}>
          {#if up>0 && up<1}<path d="M{x-2} {y+3}Q{x-4} 108 {x-6} 113" fill="none" stroke={sauce} stroke-width={5*(1-up)} />{/if}
          <WoodenSpoon {x} {y} angle={24+14*Math.sin(4*Math.PI*stir)} />
          {#if up>0}<path transform="translate({x} {y}) rotate(24)" d="M-7 0Q-8-8-3-12Q0-16 4-11Q11 2 4 5Q-4 8-7 0Z" fill={sauce} stroke="#c6a579" stroke-width="1" opacity={up} />{/if}
        </g>{/if}
      {:else if step===23}
        {@const t=part(p,.015,.53)}
        {@const leave=ease(t,.81,1)}
        {@const tip=ease(t,.04,.25)}
        {@const liquid=1-ease(t,.25,.71)}
        {#if leave<1}<g transform="translate({134-115*leave} {53-18*leave}) rotate({35*tip}) scale(.69) translate(-71 0)">{@render bowl()}
          <g transform="translate({(71-43.68*Math.sqrt(liquid))*tip} 0) scale(.78 1)">{@render beaten(liquid)}</g>
        </g>{/if}
        {@render stream('M134 53 Q143 72 147 113',.22,.78,t,'#e5ad41',6)}
        {#if liquid<1 && incorporated<1}<ellipse cx={147+13*incorporated} cy="113" rx={(32+42*incorporated)*Math.sqrt(1-liquid)} ry={(8+7*incorporated)*Math.sqrt(1-liquid)} fill="#e9b44e" opacity={1-incorporated} stroke="none" />{/if}
        {#each curds as s (s.i)}<g transform={feedPose(t,134,53,49,s.x,s.y,s.i/27,mix(147+24*s.x,160+70*s.x,incorporated),mix(113+7*s.y,113+13*s.y,incorporated))}>
          <g transform="rotate({s.angle}) scale({.72-.13*incorporated})" opacity={1-.60*incorporated}>{@render crumb(s.i)}</g>
        </g>{/each}
        {@const stir=part(p,.40,.87)}
        {@const down=ease(stir,0,.12)-ease(stir,.85,1)}
        {#if down>0}<g opacity={Math.min(1,3*down)}><WoodenSpoon x={160+41*Math.cos(stir*4*Math.PI)} y={113+9*Math.sin(stir*4*Math.PI)-28*(1-down)} angle={19+21*Math.cos(stir*4*Math.PI)} /></g>{/if}
      {/if}
      {#if step<23}<g transform="translate(150 92)">{@render steam(p,step===21?.53:.53*(1-ease(p,.25,.94)))}</g>{/if}
    </g></g>
  </g>
  {#if step===21 && p>.38}<g opacity={ease(p,.38,.50)}>{@render clock(264,162,'3 min',part(p,.38,.94))}</g>
  {:else if step===22 && p>.35}<g opacity={ease(p,.35,.47)}>{@render clock(261,57,'5 min',part(p,.37,.98))}</g>{/if}
{/if}
