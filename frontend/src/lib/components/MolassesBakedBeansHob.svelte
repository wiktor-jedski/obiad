<svelte:options namespace="svg" />
<script lang="ts">
  import { burner,measuringCup } from './CarbonaraFood.svelte';
  import { pan } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { spoon,part,ease,mix } from './ZucchiniKitchen.svelte';
  import { bubbles,stream } from './OssobucoFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { beans,dice,navy,beansInPot,onionBit,onion,bacon,fat,liquid,stock,stockBowl,point,quantity } from './MolassesBakedBeansFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const cx=153,cy=105, grains=sites(20);
</script>

{#snippet stir(t:number,angle:number)}
  {@const contact=ease(t,0,.13)-ease(t,.87,1)}
  {#if contact>0}<g opacity={Math.min(1,contact*4)}><WoodenSpoon x={cx+48*Math.cos(angle)} y={cy+10*Math.sin(angle)-27*(1-contact)} angle={24+15*Math.cos(angle)} /></g>{/if}
{/snippet}
{#snippet renderBacon()}
  {@const heat=ease(p,.02,.22)}
  {@const fatOut=ease(p,.18,.79)}
  {@const brown=ease(p,.42,.95)}
  {@const t=part(p,.19,.91)}
  {@const angle=4*Math.PI*ease(t,.10,.9)}
  {@render burner(cx,177,.92*heat)}
  <g transform="translate({cx} {cy})">{@render pan(0,0,'#846e5d')}{@render fat(fatOut)}{@render bacon(brown,angle)}</g>
  {@render bubbles(p,cx,cy,71,13,.63*fatOut)}{@render stir(t,angle)}
  <g opacity={brown*.64}>{@render steam(103,82,p)}</g>
{/snippet}
{#snippet softenOnion()}
  {@const tip=31*(ease(p,.04,.16)-ease(p,.36,.48))}
  {@const leave=ease(p,.36,.50)}
  {@const x=78-15*leave}
  {@const y=53-6*leave}
  {@const soft=ease(p,.49,.94)}
  {@const t=part(p,.41,.97)}
  {@const a=4*Math.PI*ease(t,.10,.9)}
  {@render burner(cx,177,.78)}
  <g transform="translate({cx} {cy})">{@render pan(0,0,'#846e5d')}{@render fat(1)}{@render bacon(1,a)}</g>
  {#if leave<1}<g opacity={1-leave} transform="translate({x} {y}) rotate({tip}) scale(.57 .58)">{@render plate()}</g>{/if}
  {#each dice as d (d.i)}
    {@const at=.14+.127*(1-d.x)/2}
    {@const slide=ease(p,at-.075,at)}
    {@const fall=part(p,at,at+.135)}
    {@const src=point(x,y,1,tip,mix(33*d.x,43,slide),mix(6*d.y-4,0,slide))}
    <g transform="translate({mix(src[0],cx+71*(d.x*Math.cos(a)-d.y*Math.sin(a)),fall)} {mix(src[1],cy+14*(d.y*Math.cos(a)+d.x*Math.sin(a)),fall*fall)}) rotate({d.angle})">{@render onionBit(soft)}</g>
  {/each}
  {@render bubbles(p,cx,cy,68,13,.46)}{@render stir(t,a)}<g opacity={.63*soft}>{@render steam(109,83,p)}</g>
{/snippet}
{#snippet returnBeans()}
  {@const tip=28*(ease(p,.035,.15)-ease(p,.42,.54))}
  {@const away=ease(p,.42,.54)}
  {@const sx=134-13*away}
  {@const sy=56-5*away}
  {@const pour=part(p,.50,.96)}
  {@const bowlTip= -34*(ease(pour,.03,.24)-ease(pour,.76,.96))}
  {@const level=ease(pour,.245,.78)}
  {@const approach=ease(p,.47,.59)}
  {@const leave=ease(p,.88,1)}
  {@const bx=205-19*approach+14*leave}
  {@const by=52+6*approach-4*leave}
  {@render burner(cx,177,.35)}
  <g transform="translate({cx} {cy})">{@render pan(0,0,'#846e5d')}{@render fat(1)}{@render bacon(1)}{@render onion(1)}{@render liquid(level,stock,.78,29)}</g>
  {#if away<1}<g opacity={1-away} transform="translate({sx} {sy}) rotate({tip}) scale(.76) translate(-60 0)">{@render colander()}</g>{/if}
  {#each beans as b (b.i)}
    {@const at=.13+.17*(1-b.x)/2}
    {@const slide=ease(p,at-.08,at)}
    {@const fall=part(p,at,at+.14)}
    {@const src=point(sx,sy,.76,tip,(-60+51*b.x)*(1-slide),8*b.y*(1-slide))}
    <g transform="translate({mix(src[0],cx+74*b.x,fall)} {mix(src[1],cy+15*b.y,fall*fall)}) rotate({b.angle+tip*(1-fall)}) scale({mix(.60,.79,fall)} {mix(.54,.70,fall)})">{@render navy(b.i)}</g>
  {/each}
  {#if level>0}<g transform="translate({cx} {cy})">{@render liquid(level,stock,.22,29)}</g>{/if}
  {#if leave<1}
    {@render stream(bx,by,182,cy,stock,6.6,ease(pour,.22,.29)-ease(pour,.72,.81))}
    <g opacity={1-leave}>
      <g transform="translate({bx} {by}) rotate({bowlTip}) scale(.64) translate(68 0)">{@render stockBowl(1-level)}</g>
      <g opacity={1-ease(pour,0,.20)}>{@render quantity(251,27,'750 mL')}</g>
    </g>
  {/if}
{/snippet}

{#snippet molasses(t:number)}
  {@const tipped=ease(t,.06,.24)-ease(t,.80,.99)}
  {@const poured=ease(t,.25,.78)}
  {@const flow=ease(t,.21,.33)-ease(t,.72,.84)}
  {#if t<1}<g opacity={1-ease(t,.83,1)}>
    <g transform="translate(131 53) rotate({-62*tipped}) scale(.84) translate(27 25)">{@render measuringCup(.50*(1-poured),'#4d2819')}</g>
    {#if flow>0}<path d="M131 53Q127 65 130 78T130 104" fill="none" stroke="#482317" stroke-width={7.8*flow} /><path d="M129.8 54q-2.7 12 -.8 23t.1 22" fill="none" stroke="#a3693c" stroke-width={1.4*flow} />{/if}
  </g>{/if}
{/snippet}
{#snippet packedSugar(t:number, stirred:number)}
  {@const turn=-105*ease(t,.07,.45)}
  {@const fall=ease(t,.39,.66)}
  {@const exit=ease(t,.64,.97)}
  {@const sx=163}
  {@const sy=52}
  {#if t>0 && exit<1}<g transform="translate({sx+54*exit} {sy-32*exit}) rotate({turn}) scale(.72) translate(27 25)" opacity={1-exit}>
    {@render measuringCup(fall>0?0:.28,'#a87142')}
  </g>{/if}
  {#if fall>0 && stirred<1}
    <g transform="translate({sx-4*fall} {mix(53,104,fall*fall)}) scale({1-.8*stirred} {1-.30*fall-.6*stirred})" opacity={1-stirred}>
      <path d="M-11 -7q2 -4 10 -4t12 4l-1 9q-2 4 -11 4t-11 -4Z" fill="#a96e3e" stroke="#85522e" stroke-width="1.2" />
      <path d="M-7 -7q3 -2 9 -1m-8 7 1 -.8m4 -2 2 1m3 -3 .8 -.8" stroke="#dfae72" stroke-width="1.5" fill="none" />
    </g>
    {#each grains as g (g.i)}<circle cx={sx-4+19*g.x*fall} cy={105+6*g.y} r="1.15" fill="#b57c44" stroke="none" opacity={fall*(1-stirred)} />{/each}
  {/if}
{/snippet}
{#snippet spoonMeasure(t:number, mustard:boolean, x:number)}
  {@const tip=ease(t,.05,.33)-ease(t,.78,1)}
  {@const size=mustard?.66:.83}
  {#if t>0 && t<1}
    <g transform="translate({x} 65) rotate({-44*tip}) scale({size})" opacity={ease(t,0,.08)-ease(t,.84,1)}>
      {@render spoon()}
      <ellipse cx="-1" cy="-1.6" rx={11*(1-ease(t,.28,.69))} ry={4.9*(1-ease(t,.28,.69))} transform="rotate(-22)" fill={mustard?'#c2973c':'#d99b48'} stroke="none" />
    </g>
    {#if !mustard}{@render stream(x-3,66,x-4,cy,'#d7a665',3,ease(t,.24,.35)-ease(t,.61,.75))}{/if}
  {/if}
{/snippet}
{#snippet seasoningPot()}
  {@const syrup=part(p,0,.16)}
  {@const sugar=part(p,.16,.30)}
  {@const vinegar=2*part(p,.30,.49)}
  {@const mustard=part(p,.49,.61)}
  {@const stirTime=part(p,.61,.83)}
  {@const stirred=ease(stirTime,.08,.92)}
  {@const a=4*Math.PI*stirred}
  {@const ink=ease(syrup,.25,.80)}
  {@const poolWidth=23*ink+56*stirred}
  {@const mixColor=`color-mix(in srgb, ${stock}, hsl(22 53% 34%) ${100*stirred}%)`}
  {@render burner(cx,177,.35)}
  <g transform="translate({cx} {cy})">
    {@render pan(0,0,'#846e5d')}{@render fat(1)}
    {#if stirred>0}{@render liquid(1,mixColor,Math.min(1,2*stirred))}{/if}
    {@render bacon(1,a)}{@render onion(1,a)}
    {#if stirred<1}{@render liquid(1,mixColor,.78*(1-stirred))}{/if}
    {#if ink>0}<g transform="translate({-22*(1-stirred)} 0)"><ellipse rx={poolWidth} ry={7*ink+10*stirred} fill="#56301c" stroke="none" opacity={1-stirred} /></g>{/if}
    {@render beansInPot(1,stirred,0,a)}
    {#if stirred<1}{@render liquid(1,stock,.22*(1-stirred),29)}{/if}
    {#if ink>0}<path d="M-24 0q6 -3 13 -.5t11 .4" pathLength="1" stroke-dasharray="{ink} 2" stroke="#57311d" fill="none" stroke-width={4*(1-stirred)} />{/if}
  </g>
  {@render molasses(syrup)}{@render packedSugar(sugar,stirred)}
  {@render spoonMeasure(vinegar-Math.min(1,Math.floor(vinegar)),false,187)}
  {@render spoonMeasure(mustard,true,169)}
  {#if mustard>0 && stirred<1}
    {#each grains as g (g.i)}
      {@const fall=part(mustard,.29+.012*g.i,.57+.012*g.i)}
      {#if fall>0}<circle cx={168+14*g.x*fall} cy={mix(66,106+5*g.y,fall*fall)} r={1.3-.45*stirred} opacity={1-stirred} fill="#c79c45" stroke="#aa7e36" stroke-width=".45" />{/if}
    {/each}
  {/if}
  {#if p>.83}{@render seasoning(part(p,.83,.94),'salt',133,105,24)}{/if}
  {#if p>.89}{@render seasoning(part(p,.89,1),'pepper',178,105,22)}{/if}
  {@render stir(stirTime,a)}
{/snippet}

{#if step===8}{@render renderBacon()}{:else if step===9}{@render softenOnion()}{:else if step===10}{@render returnBeans()}{:else if step===11}{@render seasoningPot()}{/if}
