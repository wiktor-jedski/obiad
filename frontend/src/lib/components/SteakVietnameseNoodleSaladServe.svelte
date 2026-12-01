<svelte:options namespace="svg" />
<script lang="ts">
  import { board,bowl,ease,mix,part } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { tipPose,feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { salad,specks,veg,ingredient,dressing,starts,edges,sliceDefs,steakSlice } from './SteakVietnameseNoodleSaladFood.svelte';
  import type { Bit } from './SteakVietnameseNoodleSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const sides=[0,1];
  const bx=(i:number)=>80+i*160;
  const base=(b:Bit)=>b.kind==='noodle'?.81:b.kind==='onion'?.87:.95;
  const vegX=(b:Bit)=>b.kind==='carrot'?-.56+b.x*.28:b.kind==='onion'?.59+b.x*.25:b.x*.30;
  const garnishRelease=(i:number)=>i%2+.25+.35*Math.floor(i/2)/7;
</script>

{#if step===12}
  {@const load=part(p,.012,.22)}
  {@const add=part(p,.21,.45)}
  {@const pour=part(p,.44,.62)}
  {@const toss=2*part(p,.62,.97)}
  <g transform="translate(161 133) scale(1.49 1.01)">{@render bowl()}</g>
  {#if load<1}<g transform={tipPose(load,136,68,44,60)}>{@render colander()}</g>{/if}
  {#if p>=.21 && add<1}<g transform={tipPose(add,136,65,57,88)} opacity={ease(p,.21,.23)}>{@render plate()}</g>{/if}
  {#each salad as b (b.key)}
    {@const layer=b.kind==='noodle'?load:b.kind==='chilli'?pour:add}
    {@const group=b.x>0?1:0}
    {@const fold=ease(toss-group,.15,.84)}
    {@const lift=Math.sin(fold*Math.PI)}
    {@const x=161+b.x*(b.kind==='noodle'?53:75)*mix(1,-.87,fold)}
    {@const y=129+b.y*12-(24+9*b.y)*lift}
    {@const order=b.kind==='noodle'?b.i/7:b.kind==='chilli'?b.i/7:veg.indexOf(b)/(veg.length-1)}
    {@const land=ease(layer,.24+.36*order,.43+.36*order)}
    {#if b.kind==='noodle' || (b.kind==='chilli'?p>=.44:p>=.21)}
      {@const pose=b.kind==='noodle'?feedPose(load,136,68,44,b.x*.66,b.y*.63,order,x,y):b.kind==='chilli'?`translate(${mix(202,x,land)} ${mix(77,y,land*land)})`:feedPose(add,136,65,57,vegX(b),b.y*.56,order,x,y)}
      <g transform="{pose} rotate({(b.a+(b.i%2?17:-17)*fold)*(b.kind==='noodle'?.36:1)-19*lift}) scale({base(b)*(.60+.54*land)})" opacity={b.kind==='noodle'?1:b.kind==='chilli'?ease(layer,.24+.36*order,.29+.36*order):ease(p,.21,.23)}>{@render ingredient(b)}</g>
    {/if}
  {/each}
  {#if p>=.44 && pour<1}
    {@const tilt=ease(pour,.03,.24)-ease(pour,.81,.97)}
    {@const out=ease(pour,.81,1)}
    {@render stream(202,77,183,130,'#baa15a',4.4,ease(pour,.20,.31)-ease(pour,.72,.81))}
    <g transform="translate({202+78*out} {77-31*out}) rotate({-41*tilt}) scale(.64) translate(71 0)" opacity={ease(p,.44,.46)*(1-out)}>{@render dressing(1,1,1,1,1-ease(pour,.23,.78))}</g>
  {/if}
  {#if pour>.25}<path d="M174 127q7 -3 13 -1t11 -.5m-29 6q8 2 17 0" fill="none" stroke="#c6a463" stroke-width="2.3" opacity={ease(pour,.25,.65)*(1-.91*ease(toss,.05,1.8))}/>{/if}
  {#if toss>0 && toss<2}
    {@const k=Math.floor(toss)}
    {@const f=toss-k}
    {@const fold=ease(f,.15,.84)}
    {@const contact=ease(f,0,.13)-ease(f,.85,1)}
    <g transform="translate({161+(k?1:-1)*mix(38,-33,fold)} {128-27*Math.sin(Math.PI*fold)-22*(1-contact)}) rotate({(k?-1:1)*12*Math.sin(fold*Math.PI)}) scale(.85)" opacity={contact}>{@render tongs(1-ease(f,.06,.16)+ease(f,.76,.87))}</g>
  {/if}
{:else if step===18 || step===19}
  {@const portion=step===19?4:4*part(p,.025,.78)}
  {@const zoom=step===19?1:ease(p,.80,.98)}
  {@const garnish=step===18?0:2*part(p,.025,.96)}
  {@render sliceDefs(id)}
  {#if zoom<1}
    <g transform="translate(84 {69-118*zoom}) scale(.92 .76)">{@render bowl()}</g>
    <g transform="translate(228 {72-118*zoom}) scale(.53 .47) translate(-159 -122)">{@render board()}</g>
  {/if}
  {#each sides as s (s)}
    <g transform="translate({bx(s)+(s?-5:5)*zoom} {143-16*zoom}) scale({.91+.14*zoom} {.81+.17*zoom})">{@render bowl()}</g>
  {/each}
  {#each salad as b (b.key)}
    {@const s=b.i%2}
    {@const f=part(portion-s)}
    {@const move=ease(f,.20,.77)}
    {@const tight=ease(f,.07,.20)-ease(f,.77,.89)}
    {@const x=mix(84-.87*b.x*(b.kind==='noodle'?34:48)*(1-.75*tight),bx(s)+(s?-5:5)*zoom+b.x*(b.kind==='noodle'?31:43)*(1-.75*tight)*(1+.18*zoom),move)}
    {@const y=mix(67+b.y*9*(1-.5*tight),139-16*zoom+b.y*9*(1-.5*tight),move)-33*Math.sin(move*Math.PI)}
    <g transform="translate({x} {y}) rotate({(b.a+(b.i%2?17:-17))*(b.kind==='noodle'?.36:1)+8*Math.sin(move*Math.PI)}) scale({base(b)*(.78+.12*zoom)})">{@render ingredient(b)}</g>
  {/each}
  {#each sides as s (s)}
    {@const f=part(portion-2-s)}
    {@const move=ease(f,.23,.78)}
    {@const x=mix(204+45*s,bx(s)+(s?-5:5)*zoom,move)}
    {@const y=mix(71,137-16*zoom,move)-29*Math.sin(Math.PI*move)}
    {#if f>0 && f<1}<g transform="translate({x+15+17*(1-ease(f,0,.2))+18*ease(f,.80,1)} {y+5}) scale(.64)" opacity={ease(f,0,.19)-ease(f,.80,1)}>{@render spatula()}</g>{/if}
    {#each starts as left,i (left)}
      {#if s===(i<4?0:1)}
        {@const center=(left+edges[i+1])/2}
        {@const j=s?i-4:i}
        {@const dx=mix(228+.79*(center+(i-8)*4.9),bx(s)+(s?-5:5)*zoom+(j-(s?2:1.5))*(10.2+zoom)+6,move)}
        <g transform="translate({dx} {y+move*((s?2:1.5)-j)*1.3}) rotate({-7*move}) scale({.79+.08*move+.09*zoom} {.66+.10*move+.03*zoom}) translate({-center} 0)">{@render steakSlice(id,i,1)}</g>
      {/if}
    {/each}
  {/each}
  {#if portion<2}
    {@const k=Math.floor(portion)}
    {@const f=portion-k}
    {@const move=ease(f,.20,.77)}
    {@const contact=ease(f,0,.11)-ease(f,.87,1)}
    <g transform="translate({mix(84,bx(k),move)} {mix(65,137,move)-33*Math.sin(move*Math.PI)-21*(1-contact)}) scale(.75)" opacity={contact}>{@render tongs(1-ease(f,.07,.20)+ease(f,.77,.89))}</g>
  {/if}
  {#if step===19}
    {@const drift=ease(garnish,.87,1.09)}
    {@const away=ease(garnish,1.84,2)}
    {@const cx=mix(bx(0)+12,bx(1)-8,drift)}
    {@const f=garnish-Math.min(1,Math.floor(garnish))}
    {@const tilt=ease(f,.12,.29)-ease(f,.76,.91)}
    {#if away<1}
      <g transform="translate({cx+50*away} {64-53*away}) rotate({35*tilt}) scale(.49) translate(-71 0)" opacity={1-away}>
        {@render bowl()}
        {#each specks as b (b.i)}
          {@const release=garnishRelease(b.i)}
          {#if garnish<release}
            {@const slide=ease(garnish,release-.16,release)}
            <g transform="translate({mix(45*b.x,71,slide)} {9*b.y*(1-slide)}) rotate({b.a}) scale(1.29)">{@render chopped()}</g>
          {/if}
        {/each}
      </g>
    {/if}
    {#each specks as b (b.i)}
      {@const s=b.i%2}
      {@const release=garnishRelease(b.i)}
      {@const drop=part(garnish,release,release+.22)}
      {#if drop>0}<g transform="translate({mix(bx(s)+(s?-8:12),bx(s)+(s?-5:5)+51*b.x,drop)} {mix(64,123+11*b.y,drop*drop)}) rotate({b.a+150*drop}) scale(.9)">{@render chopped()}</g>{/if}
    {/each}
  {/if}
{/if}
