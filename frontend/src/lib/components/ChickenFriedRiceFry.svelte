<svelte:options namespace="svg" />
<script lang="ts">
  import { burner,wok,bowl as smallBowl } from './KitchenWok.svelte';
  import { bowl,ease,part,mix } from './ZucchiniKitchen.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { eggSurface } from './CabbageAndMincedMeatCasseroleFood.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { timer } from './PadThai.svelte';
  import { eggs,chicken,piece,orbit,brownBits,crumbs,stirrer } from './ChickenFriedRiceFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
</script>

{#snippet heatOil()}
  {@const add=part(p,.19,.54)}
  {@const swirl=part(p,.54,.91)}
  {@const wave=Math.sin(swirl*2*Math.PI)}
  {@render burner(.81*ease(p,.025,.18))}
  <g transform="translate({144+6*wave} {120-7*Math.sin(Math.PI*swirl)}) rotate({-7*wave})">
    {@render wok(0)}
    <g transform="translate({15*(1-ease(p,.50,.9))-20*wave} 0) scale({ease(add,.15,.65)*mix(.34,1,ease(p,.52,.9))} {ease(add,.15,.65)*mix(.57,1,ease(p,.52,.9))})"><path d="M-67 2 Q-64 -7 -28 -8 Q-12 -13 14 -8 Q49 -12 64 -3 Q76 5 54 9 Q35 12 23 10 Q-6 15 -31 10 Q-56 12 -67 2Z" fill="#b19654" stroke="#877347" stroke-width="1.2"/><path d="M-51 1 q12 -4 22 -4 M27 6 l11 -1" stroke="#ffe59c" stroke-width="2" fill="none"/></g>
  </g>
  {#if p>=.17&&add<1}{@render oilBottle(add*.31)}{/if}
{/snippet}
{#snippet scramble()}
  {@const tip=ease(p,.025,.15)-ease(p,.33,.44)}
  {@const pour=ease(p,.13,.34)}
  {@const retreat=ease(p,.35,.47)}
  {@const head=part(p,.12,.17)}
  {@const tail=part(p,.31,.36)}
  {@const stir=part(p,.36,.95)}
  {@const swing=Math.sin(stir*4*Math.PI)}
  {@const cooked=ease(p,.42,.88)}
  {@render burner(.81)}<g transform="translate(144 120)">{@render wok(1)}</g>
  {#if pour>0 && cooked<1}<g transform="translate({mix(122,144,pour)} 119) scale({Math.sqrt(pour)})" opacity={1-cooked}>
    <path d="M-77 -1 Q-78 -9 -56 -13 Q-36 -18 -14 -18 Q25 -22 51 -13 Q78 -11 79 -1 Q77 10 54 14 Q18 23 -19 18 Q-62 16 -77 3Z" fill="#e9b64d" stroke="#c49442" stroke-width="1.35"/>
    <path d="M-54 1 q9 -6 22 -6 M14 8 q17 -1 24 -5" stroke="#ffdf8a" stroke-width="1.7" fill="none"/>
  </g>{/if}
  {#if head>tail}<path d="M122 {mix(62,119,tail)} Q125 {mix(62,119,(head+tail)/2)} 122 {mix(62,119,head)}" stroke="#f2bf57" stroke-width="5.6" fill="none"/>{/if}
  {#if retreat<1}<g transform="translate({122-125*retreat} {62-24*retreat}) rotate({39*tip}) scale(.59) translate(-71 0)">{@render bowl()}{@render eggSurface(1-pour)}</g>{/if}
  {#each eggs as s (s.i)}
    {@const set=ease(p,.425+.10*(s.x/76),.78+.08*(s.x/76))}
    {@const pos=orbit(s.x,s.y,swing*.39*set)}
    {#if set>0}<g transform="translate({144+pos.x} {120+pos.y-2*set}) rotate({s.angle+swing*13}) scale({s.size*set} {s.size*set})">{@render piece('egg',s.i,1)}</g>{/if}
  {/each}
  {@render stirrer(stir,145-47*Math.cos(stir*3*Math.PI),118+6*swing,18*swing)}
{/snippet}
{#snippet fryChicken()}
  {@const add=part(p,.015,.25)}
  {@const load=part(p,.245,.55)}
  {@const stir=part(p,.50,.96)}
  {@const cooked=ease(p,.54,.91)}
  {@const swing=Math.sin(4*Math.PI*stir)*Math.sin(Math.PI*stir)}
  {@render burner(.81)}
  <g transform="translate(144 120)">{@render wok(.18+.82*ease(add,.16,.68))}{@render crumbs(cooked*.96)}</g>
  {#if p<.252}{@render oilBottle(add*.31)}{/if}
  {#if p>=.236}
    {#if load<1}{@render feeder(load)}{/if}
    {#each chicken as s (s.i)}
      {@const pos=orbit(s.x,s.y,swing*.67)}
      <g transform={transfer(load,s.i,chicken.length,144+pos.x,120+pos.y,s.angle+swing*13,s.size)}>{@render piece('chicken',s.i,cooked)}</g>
    {/each}
  {/if}
  {@render stirrer(stir,147+41*swing,117+7*Math.cos(stir*4*Math.PI),14*swing)}
  {#if load===1}<g opacity={ease(p,.55,.60)}>{@render timer('4–5 min',cooked)}</g>{/if}
{/snippet}
{#snippet scrape()}
  {@const approach=ease(p,.04,.16)}
  {@const sweep=part(p,.17,.57)}
  {@const carry=ease(p,.58,.82)}
  {@const dump=ease(p,.82,.92)}
  {@const away=ease(p,.92,1)}
  {@const bx=mix(mix(211,77,sweep),51,carry)}
  {@const by=mix(118-38*(1-approach),56,carry)-11*Math.sin(Math.PI*carry)}
  {@render burner(0)}<g transform="translate(144 120)">{@render wok(.17)}</g>
  <g transform="translate(49 86) scale(.93)">{@render smallBowl()}</g>
  <g transform="translate({bx+72*away} {by-43*away}) rotate({-11-44*dump}) scale(.80)" opacity={1-away}>{@render spatula()}</g>
  {#each brownBits as xy,i (xy)}
    {@const take=ease(sweep,(211-(144+xy[0])-8)/134,(211-(144+xy[0])+4)/134)}
    {@const drop=part(p,.82+.003*i,.92+.003*i)}
    <path d="M-3.6 -.4 l2.1 -1.8 2.9 .8 2.2 -.3 .5 2.3 -2.3 .8 -4.6 -.5Z" transform="translate({mix(mix(144+xy[0],bx-5+(i%3)*3,take),43+(i%4)*4,drop)} {mix(mix(120+xy[1],by+((i%3)-1)*2,take),86+(i%3)-2,drop*drop)}) rotate({i*21})" fill="#a16e44" stroke="#6e4b38" stroke-width=".8"/>
  {/each}
{/snippet}
{#if step===8}{@render heatOil()}
{:else if step===9}{@render scramble()}
{:else if step===11}{@render fryChicken()}
{:else if step===13}{@render scrape()}{/if}
