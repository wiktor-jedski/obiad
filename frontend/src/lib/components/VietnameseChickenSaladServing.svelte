<svelte:options namespace="svg" />
<script lang="ts">
  import { mix, part, ease } from './ZucchiniKitchen.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { dressing, aromatics, noodles, toppings, ingredient, grain, crumbs } from './VietnameseChickenSaladFood.svelte';
  import type { Topping } from './VietnameseChickenSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const sides=[-1,1];
  const angle=(a:number)=>a*Math.PI/180;
  const cluster={carrot:[-.63,-.43],cucumber:[-.59,.55],radish:[.07,-.54],onion:[-.03,.46],chicken:[.61,-.3],mint:[.59,.67]};
  const fold=(clock:number,x:number)=>ease(clock-(x<0?0:1),.18,.79);
  const tx=(b:Topping)=>-b.x*67;
  const ty=(b:Topping)=>-6+b.y*12;
  const ta=(b:Topping)=>b.angle+(b.i%2?17:-15);
</script>

{#snippet base()}{@render dressing(1,1,1,1)}{@render aromatics(1,1)}{/snippet}

{#if step===7}
  {@const lift=ease(p,.02,.285)}
  {@const pour=part(p,.285,.96)}
  {@const rim=mix(72,44,lift)}
  {@const x=mix(247,131,lift)}
  {@const y=mix(112,66,lift)}
  {#if lift<1}<g opacity={1-lift}>{@render basin()}</g>{/if}
  <g transform="translate({310*(1-lift)} 0)">{@render base()}</g>
  {#if pour<1}<g transform={tipPose(pour,x,y,rim,60)}><g transform="scale(1 {mix(.89/1.2,1,lift)})">{@render colander()}</g></g>{/if}
  {#each sides as s,i (s)}
    {@const arrival=ease(pour,.24+.36*i,.43+.36*i)}
    <g transform="{feedPose(pour,x,y,rim,s*25/(72*.76),s*1.5/(72*.22),i,161+s*32,132+s*1.65)} rotate({s*6+31*ease(pour,.04,.24)*(1-arrival)}) scale({mix(.83*rim/72,1.08,arrival)} {mix(.76*rim/72,.85,arrival)})">{@render noodles()}</g>
  {/each}
{:else if step===13}
  {@const load=part(p,.015,.44)}
  {@const turn=2*part(p,.45,.97)}
  {@render base()}
  {#if load<1}<g transform={tipPose(load,151,66,63,86)}>{@render plate()}</g>{/if}
  {#each sides as s (s)}
    {@const f=fold(turn,s)}
    <g transform="translate({161+s*mix(32,-33,f)} {132+s*1.65-22*Math.sin(Math.PI*f)}) rotate({s*6+18*Math.sin(Math.PI*f)}) scale(1.08 .85)">{@render noodles(f)}</g>
  {/each}
  {#each toppings as b,i (b.key)}
    {@const sort=i/(toppings.length-1)}
    {@const src=cluster[b.kind]}
    {@const fall=ease(load,.24+.36*sort,.43+.36*sort)}
    {@const f=fold(turn,b.x)}
    {@const lift=Math.sin(f*Math.PI)}
    <g transform="{feedPose(load,151,66,63,src[0]+b.x*.24,src[1]+b.y*.31,sort,161+b.x*mix(72,-67,f),132+ty(b)-(25+8*b.y)*lift)} rotate({b.angle+(b.i%2?17:-15)*f-19*lift+24*(1-fall)*ease(load,.04,.24)}) scale({mix(.56,1,fall)})">{@render ingredient(b,f)}</g>
  {/each}
  {#if turn>0 && turn<2}
    {@const k=Math.floor(turn)}
    {@const f=turn-k}
    {@const swap=ease(f,.18,.79)}
    {@const contact=ease(f,0,.12)-ease(f,.85,1)}
    <g transform="translate({161+(k?1:-1)*mix(38,-35,swap)} {129-27*Math.sin(swap*Math.PI)-24*(1-contact)}) rotate({(k?-1:1)*12*Math.sin(swap*Math.PI)}) scale(.83)" opacity={contact}>{@render tongs(1-ease(f,.08,.19)+ease(f,.77,.88))}</g>
  {/if}
{:else if step===16}
  {@const garnish=part(p,.015,.39)}
  {@const frame=ease(p,.395,.57)}
  {@const portion=part(p,.565,.865)}
  {@const press=ease(portion,.11,.25)-ease(portion,.78,.92)}
  {@const carry=ease(portion,.26,.78)}
  {@const hero=ease(p,.872,.985)}
  {@const bx=mix(161,82,frame)-158*hero}
  {@const by=mix(132,104,frame)}
  {@const bs=mix(1,.70,frame)}
  {@const px=mix(362,225,frame)-65*hero}
  {@const py=mix(147,131,hero)}
  {@const ps=.91+.51*hero}
  {@const sourceX=bx+bs*34}
  {@const gripY=mix(by,py-5,carry)-36*Math.sin(Math.PI*carry)}
  <g transform="translate({bx} {by}) scale({bs}) translate(-161 -132)">{@render base()}</g>
  {#if frame>0}<g transform="translate({px} {py}) scale({ps} {ps*1.04})">{@render plate()}</g>{/if}
  {#each sides as s (s)}
    {@const served=s<0}
    {@const move=served?carry:0}
    {@const g=served?press:0}
    {@const x=mix(bx-s*33*bs,px,move)}
    {@const y=mix(by+s*1.65*bs,py-2,move)-36*Math.sin(move*Math.PI)}
    <g transform="translate({x} {y}) rotate({s*6-7*Math.sin(move*Math.PI)}) scale({mix(bs*1.08,ps*1.14,move)*(1-.29*g)} {mix(bs*.85,ps*.98,move)})">{@render noodles(1)}</g>
  {/each}
  {#each toppings as b (b.key)}
    {@const portioned=tx(b)>0}
    {@const g=portioned?press:0}
    {@const move=portioned?carry:0}
    {@const x=mix(bx+bs*mix(tx(b),34+b.x*7,g),px+ps*(tx(b)-30)*1.48*(1-.83*g),move)}
    {@const y=mix(by+bs*ty(b)*(1-.55*g),py+ps*(ty(b)-1)*(1-.55*g),move)-36*Math.sin(Math.PI*move)}
    <g transform="translate({x} {y}) rotate({ta(b)+angle(b.angle)*10*move}) scale({mix(bs,ps*1.04,move)})">{@render ingredient(b,1)}</g>
  {/each}
  {#if garnish<1}<g transform={tipPose(garnish,149,67,35,86)}>{@render plate()}</g>{/if}
  {#each crumbs as b (b.i)}
    {@const order=(b.x+1)*.5}
    {@const mx=b.x*71}
    {@const my=-7+b.y*11}
    {@const g=mx>0?press:0}
    {@const move=mx>0?carry:0}
    {@const x=mix(bx+bs*mix(mx,34+b.x*6,g),px+ps*(mx-33)*1.43*(1-.83*g),move)}
    {@const y=mix(by+bs*my*(1-.55*g),py+ps*(my-2)*(1-.55*g),move)-36*Math.sin(Math.PI*move)}
    <g transform="{feedPose(garnish,149,67,35,b.x,b.y,order,x,y)} rotate({b.angle+63*ease(garnish,.24+.36*order,.43+.36*order)}) scale({mix(bs,.98*ps,move)*.83})">{@render grain(b.i)}</g>
  {/each}
  {#if portion>0 && portion<1}
    {@const contact=ease(portion,0,.10)-ease(portion,.89,1)}
    <g transform="translate({mix(sourceX,px,carry)} {gripY-22*(1-contact)}) rotate({9+8*Math.sin(carry*Math.PI)}) scale(.75)" opacity={contact}>{@render tongs(1-press)}</g>
  {/if}
{/if}
