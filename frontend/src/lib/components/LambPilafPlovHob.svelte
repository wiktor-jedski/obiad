<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon, bowl, sieve, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { butterPool } from './TiroleanDumplingsFood.svelte';
  import { vessel, bubbling, vapour } from './BeefPumpkinStewFood.svelte';
  import { cover } from './BeefMandiFood.svelte';
  import { cupPour } from './OssobucoFood.svelte';
  import { quantity } from './MolassesBakedBeansFood.svelte';
  import { timer } from './PadThai.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { clumps, onionLayer, meatLayer, riceLayer, surfaceGrains, fruitLayer, seasoned, finished } from './LambPilafPlovFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const threads=sites(13);
  const stockColor='#c99350';
</script>

{#snippet base(heat:number,liquid=0,rich=0)}
  <g transform="translate(160 93)">{@render vessel(heat)}{@render butterPool(1-.7*liquid,0)}
    {#if liquid>0}<g transform="translate(0 {2-2*liquid}) scale({Math.sqrt(liquid)})"><ellipse rx="94" ry="22.5" fill={rich>.5?'#aa7345':stockColor} stroke="#aa7a43" stroke-width="1"/><path d="M-85 0q4 -6 15 -7m16 -4 13 -2m80 28q15 0 29 -6" stroke="#e9bb78" fill="none" stroke-width="1.7"/></g>{/if}
  </g>
{/snippet}
{#snippet heatMarks(b:number,v:number)}
  <g transform="translate(160 93)">{@render bubbling(p,b)}{@render vapour(p,v)}</g>
{/snippet}
{#snippet stir(t:number,turns:number,fold=false)}
  {@const touch=ease(t,0,.1)-ease(t,.87,1)}
  {@const phase=part(t,.10,.87)*Math.PI*2*turns}
  {#if touch>0}<g opacity={touch}><WoodenSpoon x={160+58*Math.sin(phase)} y={94+12*Math.cos(phase)-(1-touch)*29-(fold?9*Math.max(0,Math.sin(phase)):0)} angle={25-19*Math.sin(phase)}/></g>{/if}
{/snippet}
{#snippet brothMeat(level:number,rich:number,wave=0)}
  {@render onionLayer(1,1,wave,level)}{@render meatLayer(1,1,1,Math.min(1,level+.07*rich),wave)}
{/snippet}
{#snippet sealed(closed:number,elapsed:number,label:string)}
  {@render cover(closed,-1)}
  {#if closed>.7}<g transform="translate(242 82) scale(.63)" opacity={closed}>{@render steam(p,.66)}</g>{/if}
  <g transform="translate(7 5) scale(.86)" opacity={ease(closed,0,.6)}>{@render timer(label,elapsed)}</g>
{/snippet}
{#snippet saffron(t:number,wave:number)}
  {@const tilt=ease(t,.05,.25)}
  {@const leave=ease(t,.72,.95)}
  {#if t>0 && leave<1}<g transform="translate({181+25*leave} {63+3*leave}) rotate({-36*tilt}) scale(.74)" opacity={ease(t,0,.08)*(1-leave)}>{@render spoon()}</g>{/if}
  {#if t>0}{#each threads as s (s.i)}
    {@const release=.23+.019*s.i}
    {@const fall=part(t,release,release+.29)}
    {@const x=mix(180+s.x*8,161+51*s.x,fall)+3*wave*Math.cos(s.i)}
    {@const y=mix(62+s.y*2,92+s.y*10,fall*fall)+1.4*wave*Math.sin(s.i)}
    <path d="M-4 -.6q2 -2 4 .3t4 -1" transform="translate({x} {y}) rotate({s.angle-20*tilt*(1-fall)})" fill="none" stroke={s.i%3?'#a53225':'#bc5521'} stroke-width="1.65" opacity={ease(t,0,.09)*(1-.55*wave*wave)}/>
  {/each}{/if}
{/snippet}

{#if step===6}
  {@const load=part(p,.02,.43)}
  {@const cook=ease(p,.37,.93)}
  {@const turn=part(p,.33,.96)}
  {@const wave=Math.sin(turn*4*Math.PI)}
  {@render base(.8)}
  {#if load<1}<g transform={tipPose(load,145,54,39,67)}>{@render plate()}</g>{/if}
  {@render onionLayer(load,cook,wave)}{@render heatMarks(.14,.28*cook)}{@render stir(turn,2)}
  {#if p>.38}<g opacity={ease(p,.38,.48)}>{@render timer('5 min',cook)}</g>{/if}
{:else if step===7}
  {@const load=part(p,.01,.46)}
  {@const loose=part(p,.37,.79)}
  {@const n=Math.min(3,Math.floor(loose*4))}
  {@const f=loose*4-n}
  {@const at=clumps[n]}
  {@const next=clumps[Math.min(3,n+1)]}
  {@const brown=ease(p,.47,.97)}
  {@const turn=part(p,.78,.99)}
  {@const wave=Math.sin(loose*8*Math.PI)*.53+Math.sin(turn*2*Math.PI)}
  {@render base(.80)}{@render onionLayer(1,1,wave)}
  {#if load<1}<g transform={tipPose(load,146,52,48,71)}>{@render bowl()}</g>{/if}
  {@render meatLayer(load,loose,brown,0,wave)}{@render heatMarks(.17,.18+.38*brown)}
  {#if p>.32 && p<.80}
    {@const contact=ease(f,.04,.22)-ease(f,.72,.91)}
    {@const travel=ease(f,.72,1)}
    <g opacity={ease(p,.32,.38)-ease(p,.78,.80)}><WoodenSpoon x={mix(at[0]-5+11*contact,next[0]-5,travel)} y={mix(at[1],next[1],travel)-16*(1-contact)} angle={25-14*contact}/></g>
  {/if}
  {@render stir(turn,1)}
  {#if p>.43}<g opacity={ease(p,.43,.50)}>{@render timer('5 min',brown)}</g>{/if}
{:else if step===8 || step===13}
  {@const again=step===13}
  {@const lid=again?1-ease(p,.015,.22):0}
  {@const pour=part(p,again?.19:.015,.70)}
  {@const amount=part(pour,.24,.8)}
  {@const level=again?.46+.54*amount:.56*amount}
  {@const boil=ease(p,.65,.95)}
  {@render base(again?.35+.60*amount:.8+.16*boil,level,again?1-amount:0)}
  {@render brothMeat(level,again?1-amount:0,.14*Math.sin(6*Math.PI*boil))}
  {@render heatMarks(.10+boil*.85,.18+.67*boil)}
  {#if lid>0}{@render cover(lid,-1)}{/if}
  {#if (!again || p>.19) && pour<1}<g opacity={(again?ease(p,.19,.235):1)*(1-ease(pour,.84,1))}>
    {@render cupPour(pour,158,56,149,93,stockColor,again?1:.36,.92)}
    {@render quantity(251,51,again?'450 ml':'150 ml')}
  </g>{/if}
{:else if step===9}
  {@const low=ease(p,.03,.24)}
  {@const lid=ease(p,.20,.53)}
  {@const wait=part(p,.5,.965)}
  {@render base(.96-.64*low,.56-.10*wait,wait)}{@render brothMeat(.56-.10*wait,wait)}
  {@render heatMarks((.94-.69*low)*(1-lid),(.83-.44*low)*(1-lid))}{@render sealed(lid,wait,'1 h')}
{:else if step===14}
  {@const load=part(p,0,.42)}
  {@const spice=part(p,.39,.69)}
  {@const stirT=part(p,.63,.985)}
  {@const wave=Math.sin(4*Math.PI*stirT)}
  {@const gold=ease(p,.56,.94)}
  {@render base(.95,1)}
  {#if load<1}<g transform={tipPose(Math.min(load,.81),146,60,38,61)} opacity={1-ease(load,.81,1)}>{@render sieve()}</g>{/if}
  {@render riceLayer(load,0,gold,wave)}{@render brothMeat(1,0,wave)}{@render saffron(spice,wave)}
  {@render heatMarks(.87,.64)}{@render stir(stirT,2)}
{:else if step===15}
  {@const low=ease(p,.02,.21)}
  {@const close=ease(p,.17,.41)}
  {@const lift=ease(p,.83,.975)}
  {@const cook=ease(p,.42,.83)}
  {@const lid=close-lift}
  {@render base(.95-.63*low,1-.94*cook)}
  {@render riceLayer(1,cook,1)}{@render brothMeat(1-.52*cook,0)}{@render surfaceGrains(cook)}
  {#if cook<1}<g opacity={1-cook}>{@render saffron(1,0)}</g>{/if}
  {@render heatMarks((.87-.67*low)*(1-cook)*(1-lid),(.65+.2*lift)*(1-lid))}
  {@render sealed(lid,cook,'15 min')}
{:else if step===16}
  {@const load=part(p,.015,.37)}
  {@const salt=part(p,.35,.525)}
  {@const pepper=part(p,.52,.70)}
  {@const fold=part(p,.68,.975)}
  {@const wave=Math.sin(4*Math.PI*fold)}
  {@render base(.32,.06)}
  {#if load<1}<g transform={tipPose(load,146,50,42,71)}>{@render bowl()}</g>{/if}
  {@render riceLayer(1,1,1,wave)}{@render brothMeat(.48,0,wave)}{@render surfaceGrains(1,wave)}{@render fruitLayer(load,ease(fold,0,1),wave)}
  {@render seasoned(salt,pepper)}
  <g transform="translate(160 93)">{@render vapour(p,.50)}</g>{@render stir(fold,2,true)}
{:else if step===17}
  {@const heat=ease(p,.03,.57)}
  {@render base(.32,.06)}{@render finished()}
  <g transform="translate(160 93)">{@render vapour(p,.37+.51*heat)}</g>
  <!-- The tip lands in the ground-lamb cluster, rather than one of the larger cubed pieces. -->
  <g transform="translate(1.2 -24.4)">{@render thermometer(p,'71°C')}</g>
{/if}
