<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { bowl } from './KitchenWok.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { links, sausage, dish, vegetableBed, scoreX, scoreY } from './BakedWhiteSausageWithOnionAndApplesFood.svelte';
  import Onions from './BakedWhiteSausageWithOnionAndApplesOnions.svelte';
  import Apples from './BakedWhiteSausageWithOnionAndApplesApples.svelte';
  import Pan from './BakedWhiteSausageWithOnionAndApplesPan.svelte';
  import Marinade from './BakedWhiteSausageWithOnionAndApplesMarinade.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const rawScale=.89, dishScale=.84;
  function point(cx:number,cy:number,scale:number,angle:number,x:number,y:number) {
    const a=angle*Math.PI/180;
    return [cx+scale*(x*Math.cos(a)-y*Math.sin(a)),cy+scale*(x*Math.sin(a)+y*Math.cos(a))];
  }
  function scoringTip(n:number,f:number) {
    const [x,y,a]=links[Math.floor(n/3)], sx=scoreX[n%3];
    const cut=ease(f,.22,.59);
    // Same quadratic that opens in the casing, rather than a chop through the link.
    return point(160+x*1.14,120+y*1.57,rawScale,a,sx-3+6*cut,scoreY(sx)-3+2*cut+6*cut*cut);
  }
</script>

{#snippet scoreCasings()}
  {@const t=part(p,.035,.94)*15}
  {@const k=Math.min(14,Math.floor(t))}
  {@const f=t-k}
  {@const contact=ease(f,.02,.22)-ease(f,.60,.83)}
  {@const a=scoringTip(k,f)}
  {@const b=scoringTip(Math.min(14,k+1),0)}
  {@const move=ease(f,.83,1)}
  {@render board()}
  {#each links as link,i (link)}
    {@const count=Math.max(0,Math.min(3,k-i*3+ease(f,.22,.59)))}
    <g transform="translate({160+link[0]*1.14} {120+link[1]*1.57}) rotate({link[2]}) scale({rawScale})">{@render sausage(id+'-raw-'+i,count)}</g>
  {/each}
  <g opacity={1-ease(p,.945,1)}>
    <ChefKnife transform="translate({mix(a[0],b[0],move)} {mix(a[1],b[1],move)-24*(1-contact)}) rotate({-14+9*contact-42*ease(t,11.83,12)}) scale(.59) translate(48 22)" />
  </g>
{/snippet}

{#snippet layLinks()}
  {@const setup=ease(p,.015,.17)}
  {@const exit=ease(p,.88,1)}
  {@const bs=mix(1,.68,setup)}
  {@const bx=mix(160,105,setup)-200*exit}
  {@const by=mix(120,51,setup)-61*exit}
  {@const dx=160}
  {@const dy=121}
  {@const time=part(p,.17,.89)*5}
  <g transform="translate({bx} {by}) scale({bs}) translate(-160 -120)">{@render board()}</g>
  <g transform="translate({dx} {dy})" opacity={setup}>{@render dish()}{@render vegetableBed()}</g>
  {#each links as l,i (l)}
    {@const t=time-i}
    {@const grip=ease(t,.04,.18)-ease(t,.82,.96)}
    {@const fly=ease(t,.19,.80)}
    {@const lift=Math.sin(fly*Math.PI)}
    {@const x=mix(bx+l[0]*1.14*bs,dx+l[0],fly)}
    {@const y=mix(by+l[1]*1.57*bs,dy+l[1],fly)-33*lift}
    <g transform="translate({x} {y}) rotate({l[2]+7*lift}) scale({mix(rawScale*bs,dishScale,fly)})">{@render sausage(id+'-lift-'+i,3)}</g>
    {#if t>0 && t<1}
      <g transform="translate({x} {y-4-22*(1-grip)}) rotate({45-42*fly}) scale(.67)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>
    {/if}
  {/each}
{/snippet}

{#snippet brushLinks()}
  {@const time=part(p,.03,.96)*5}
  {@const i=Math.min(4,Math.floor(time))}
  {@const f=time-i}
  {@const l=links[i]}
  {@const brush=ease(f,.37,.76)}
  {@const dip=ease(f,0,.115)-ease(f,.13,.24)}
  {@const travel=ease(f,.12,.37)-(i===4?0:ease(f,.78,1))}
  {@const sx=-36+74*brush}
  {@const a=point(160+l[0],121+l[1],dishScale,l[2],sx,-7+.004*sx*sx)}
  {@const x=mix(85,a[0],travel)}
  {@const y=mix(58-13*(1-dip),a[1],travel)-15*Math.sin(travel*Math.PI)-28*ease(p,.96,1)}
  <g transform="translate(85 58) scale(1.05)">{@render bowl('#bf8d47',1-.58*time/5)}
    <path d="M-12 -1 l2 -1 m8 3 2 -1 m8 -2 1 -1" stroke="#697642" fill="none" stroke-width="1.6" />
  </g>
  <g transform="translate(160 121)">
    {@render dish()}{@render vegetableBed()}
    {#each links as link,j (link)}
      <g transform="translate({link[0]} {link[1]}) rotate({link[2]}) scale({dishScale})">{@render sausage(id+'-brush-'+j,3,ease(time-j,.37,.76))}</g>
    {/each}
  </g>
  <g transform="translate({x} {y}) rotate({30+14*brush}) scale(.74) translate(0 -5)" opacity={1-ease(p,.96,1)}>
    {@render brushHead()}
    <path d="M-10 3 l3 1 m3 1 4 .3 m3 -1 5 .3" stroke="#b58547" fill="none" stroke-width="2.7" opacity={1-.58*brush} />
  </g>
{/snippet}

{#snippet bakedDish(color:number)}
  {@render dish()}{@render vegetableBed(color)}
  {#each links as l,i (l)}
    <g transform="translate({l[0]} {l[1]}) rotate({l[2]}) scale({dishScale})">{@render sausage(id+'-oven-'+i,3,1,color)}</g>
  {/each}
{/snippet}

{#snippet bake()}
  {@const enter=ease(p,.025,.245)}
  {@const shut=ease(p,.25,.37)}
  {@const open=ease(p,.76,.85)}
  {@const done=ease(p,.855,.98)}
  {@const brown=ease(p,.375,.77)}
  {@const door=1-shut+open}
  <g transform="translate(0 {-196*done})">
    <KitchenOven setting="180°C" timing="≈60 min" heat={1} {door}>
      <g transform="translate(160 {mix(149,108,enter)+209*done}) scale({mix(.94,.73,enter)+.27*done} {mix(.79,.43,enter)+.57*done})">
        {@render bakedDish(brown)}
        {#if done>0}<g opacity={done*.76}>{@render steam(9,-21,p)}</g>{/if}
      </g>
    </KitchenOven>
  </g>
{/snippet}

<g stroke="#42382e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<KitchenOven setting="180°C" heat={ease(p,.13,.86)} />
  {:else if step===2}<Onions progress={p} />
  {:else if step===3 || step===6 || step===7}<Pan {step} progress={p} />
  {:else if step===4 || step===5}<Apples {step} progress={p} />
  {:else if step===8}{@render scoreCasings()}
  {:else if step===9}{@render layLinks()}
  {:else if step===10}<Marinade progress={p} />
  {:else if step===11}{@render brushLinks()}
  {:else if step===12}{@render bake()}{/if}
</g>
