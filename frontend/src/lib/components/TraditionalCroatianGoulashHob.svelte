<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, counterBase, measuringCup, panToCounter } from './CarbonaraFood.svelte';
  import { bubbles, lid, pot, stream } from './OssobucoFood.svelte';
  import { timer } from './PadThai.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { panMarks } from './CarbonadaCriollaFood.svelte';
  import { oil } from './BeefBourguignonFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { mix, part, ease } from './ZucchiniKitchen.svelte';
  import { veg, vegetable, aromas, aromatic, beef, beefBit, broth, cookedSurface } from './TraditionalCroatianGoulashFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const stockColor='#caa16a';
  const stockClock=$derived(step===14?part(p,.035,.94):step===16?part(p,.20,.455):0);
  const poured=$derived(part(stockClock,.24,.8));
  const wineClock=$derived(part(p,.02,.46));
  const reduced=$derived(step===13?ease(p,.48,.94):step>13?1:0);
  const liquids=$derived(step<13?0:step===13?.40*part(wineClock,.24,.8)-.16*reduced:step===14?.24+.55*poured:step===15?.79:step===16?.79+.21*poured:1);
  const wine=$derived(step===13?1-.59*reduced:step===14?.41*(1-poured):0);
  const cook=$derived(step===15?.6*ease(p,.19,.95):step===16?.6+.4*ease(p,.46,.78):step>16?1:0);
  const lift=$derived(step===15?1-ease(p,.02,.20)+ease(p,.38,.48)-ease(p,.68,.80):step===16?ease(p,.025,.19):1);
  const stir=$derived(step===11?part(p,.47,.91):step===15?part(p,.49,.665):0);
  const theta=$derived(stir*4*Math.PI);
  const vegFeed=$derived(step===11?part(p,.155,.49):1);
  const vegEnter=$derived(step===11?ease(p,.11,.155):1);
  const soft=$derived(step===11?ease(p,.47,.92):1);
  const returnBeef=$derived(step===12?part(p,.025,.54):1);
  const returnHerbs=$derived(step===12?part(p,.56,.965):1);
  const herbsEnter=$derived(step===12?ease(p,.51,.56):1);
  const rolling=$derived(step===13?.46*ease(p,.40,.65):step===14?.37-.16*poured:step>=15?.32:.25*soft);
  const enterY=(f:number)=>56+17*ease(f,.04,.24);
</script>

{#snippet food()}
  {@render pot('#897561')}
  <g transform="translate(160 93)" opacity={1-Math.min(1,liquids*2)}>{@render oil(1)}</g>
  {@render panMarks((1-.80*soft)*(1-Math.min(1,liquids*2)))}
  {@render broth(liquids,wine,cook)}
  {#if step===11 && vegFeed<1}
    <g opacity={vegEnter*(1-ease(vegFeed,.81,.95))} transform="translate({-42*(1-vegEnter)} 0)"><g transform={tipPose(vegFeed,151,enterY(vegFeed),54,67)}>{@render plate()}</g></g>
  {/if}
  <g opacity={vegEnter} transform="translate({-42*(1-vegEnter)} 0)">
    {#each veg as s (s.i)}
      {@const vx=160+84*(s.x*Math.cos(theta)-s.y*Math.sin(theta))}
      {@const vy=93+17*(s.y*Math.cos(theta)+s.x*Math.sin(theta))}
      <g transform={feedPose(vegFeed,151,enterY(vegFeed),54,s.x,s.y,s.i/(veg.length-1),vx,vy)}>
        <g transform="rotate({s.angle+12*Math.sin(theta)}) scale({.94-.16*soft-.11*liquids} {.94-.23*soft-.12*liquids})" opacity={1-.39*liquids}>{@render vegetable(s.i,soft)}</g>
      </g>
    {/each}
  </g>
  {#if step>=12}
    {#if returnBeef<1}<g opacity={1-ease(returnBeef,.81,.95)} transform={tipPose(returnBeef,155,enterY(returnBeef),58,67)}>{@render plate()}</g>{/if}
    {#each beef as b,i (b)}
      {@const dx=3*Math.sin(theta)*Math.cos(i)}
      {@const dy=1.5*Math.sin(theta)*Math.sin(i)}
      <g transform={feedPose(returnBeef,155,enterY(returnBeef),58,(b[0]-160)/68,(b[1]-93)/16,i/(beef.length-1),b[0]+dx,b[1]+dy)}>
        <g transform="rotate({i%3*8-8}) scale({b[2]*(.75+.25*returnBeef)} {b[2]*.83*(.75+.25*returnBeef)})">{@render beefBit(1,1,liquids,cook)}</g>
      </g>
    {/each}
    <g opacity={herbsEnter} transform="translate({-42*(1-herbsEnter)} 0)">
      {#if returnHerbs<1}<g opacity={1-ease(returnHerbs,.81,.95)} transform={tipPose(returnHerbs,165,55,33,67)}>{@render plate()}</g>{/if}
      {#each aromas as a,i (a)}
        <g transform={feedPose(returnHerbs,165,55,33,(i%2-.5)*1.25,Math.floor(i/2)-.5,i/3,a[0],a[1])}>
          <g transform="rotate({a[2]}) scale({.87-.13*liquids} {.86-.23*liquids})" opacity={1-.15*liquids}>{@render aromatic(i)}</g>
        </g>
      {/each}
    </g>
  {/if}
{/snippet}

{#snippet seasonSalt()}
  {@const t=part(p,.45,.58)}
  {#if t>0 && t<1}<g transform="translate(12 0)" opacity={ease(t,0,.12)-ease(t,.81,1)}>{@render shaker(119,false,t)}</g>{/if}
  {#each [0,1,2,3,4,5,6,7,8] as i (i)}
    {@const f=part(t,.13+.047*i,.4+.047*i)}
    {#if f>0 && p<.74}<ellipse cx={132+(i%3-1)*(3+6*f)+16*Math.sin(theta)*f} cy={63+f*f*(27+(i%4)*2)} rx="1.3" ry=".95" fill="#fcf0d7" stroke="#b4a57b" stroke-width=".45" opacity={1-ease(p,.61,.74)}/>{/if}
  {/each}
{/snippet}
{#snippet stirring(t:number,strength:number)}
  <g opacity={strength}><WoodenSpoon x={160+55*Math.sin(t*4*Math.PI)} y={92+13*Math.cos(t*4*Math.PI)-24*(1-strength)} angle={30+14*Math.cos(t*4*Math.PI)}/></g>
{/snippet}
{#snippet pour()}
  {@const stock=step!==13}
  {@const clock=stock?stockClock:wineClock}
  {@const start=step===16?1/3:1}
  {@const amount=step===14?2/3:start}
  {@const level=start-amount*part(clock,.24,.8)}
  {@const tilt=ease(clock,.04,.23)-ease(clock,.80,.95)}
  {@const flow=ease(clock,.22,.29)-ease(clock,.73,.83)}
  {@const leave=step===14?0:ease(clock,.89,1)}
  {@const x=190+35*leave}
  {@const y=12+(56+17*(1-level))*tilt-9*leave}
  {@const color=stock?stockColor:'#882c43'}
  {#if leave<1 && (step!==16 || p>.17)}
    <g opacity={(step===16?ease(p,.17,.21):1)*(1-leave)}>
      {@render stream(x,y,176,97-4*level,color,step===14?6:4,flow)}
      <g transform="translate({x} {y}) rotate({-(58+29*(1-level))*tilt}) scale({stock?1.08:.93}) translate(27 25)">
        <g class="jug-shell">{@render measuringCup(level,color)}</g>
        <g text-anchor="middle" font-family="sans-serif" font-size="9" font-weight="bold" fill="#293d40" stroke="none">
          <text x="-4" y="-13">{stock?'2 L':'200'}</text>
          <text x="-4" y="4">{stock?'1 L':'100'}</text>
          {#if !stock}<text x="-4" y="16">ml</text>{/if}
        </g>
      </g>
    </g>
  {/if}
{/snippet}
{#snippet coveredPot()}
  {#if lift<1}
    <g transform="translate({160+154*lift} {94-70*lift}) rotate({-16*lift})" opacity={1-ease(lift,.75,1)}>{@render lid()}</g>
  {/if}
{/snippet}
{#snippet simmer()}
  {@render burner(160,177,step===12?.34:step===13?.44:.30)}{@render food()}
  {@render bubbles(p,160,93,76,15,rolling)}
  <g transform="translate(155 81) scale(.83)">{@render steam(p,.34+rolling*.52)}</g>
  {#if step===13}
    {@render pour()}
    <g opacity={ease(p,.42,.55)}>{@render timer('10–15 min',part(p,.46,.95))}</g>
  {:else if step===14}{@render pour()}
  {:else if step===15}
    {@render coveredPot()}
    {#if p>.473 && p<.694}{@render stirring(stir,ease(p,.473,.497)-ease(p,.665,.694))}{/if}
    <g opacity={ease(p,.17,.26)}>{@render timer('1 h',part(p,.20,.95))}</g>
  {:else if step===16}
    {@render coveredPot()}{@render pour()}
    <g opacity={ease(p,.43,.51)}>{@render timer('30–45 min',part(p,.45,.78))}</g>
    <g transform="translate(192 103) translate(-171 -134)">{@render thermometer(mix(.677,.91,part(p,.76,.95)),'63°C')}</g>
  {/if}
{/snippet}

{#if step===11}
  {@const move=1-ease(p,.025,.18)}
  <g transform="translate(14 0)">{@render counterBase(move,.34*(1-move))}
    <g transform={panToCounter(move)}><g transform="translate({-14+146*move} {-13*Math.sin(Math.PI*move)})">
      {@render food()}{@render seasonSalt()}
      {#if p>.46 && p<.96}{@render stirring(stir,ease(p,.46,.50)-ease(p,.91,.96))}{/if}
      <g transform="translate(152 81) scale(.82)">{@render steam(p,.58*soft)}</g>
    </g></g>
  </g>
  <g opacity={ease(p,.47,.57)}>{@render timer('15 min',part(p,.46,.93))}</g>
{:else if step>=12 && step<=16}{@render simmer()}
{:else if step===17}
  {@const move=ease(p,.15,.49)}
  {@const elapsed=part(p,.49,.96)}
  <g transform="translate(14 0)">{@render counterBase(move,.3*(1-ease(p,.10,.23)))}
    <g transform={panToCounter(move)}><g transform="translate({-14+146*move} {-13*Math.sin(Math.PI*move)})">
      {@render pot('#897561')}{@render cookedSurface(1,1)}{@render bubbles(p,160,93,76,15,.32*(1-move))}
      <g transform="translate(155 81) scale(.83)">{@render steam(p,.51-.32*elapsed)}</g>
      {#if p<.15}<g transform="translate(192 103) translate(-171 -134)">{@render thermometer(mix(.91,.679,part(p,.01,.15)),'63°C')}</g>{/if}
    </g></g>
  </g>
  <g opacity={ease(p,.46,.56)}>{@render timer('≥3 min',elapsed)}</g>
{/if}

<style>
  .jug-shell :global(text) { display:none; }
</style>
