<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import Leftovers from './BreadOmeletteLeftovers.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { batch, batchClock, shallowDish, rackSites, rackTray, joint } from './TandooriChickenFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const snake=(i:number)=>Math.floor(i/4)%2 ? 4*Math.floor(i/4)+3-i%4 : i;
  const serveFrom=[5,6,9,10];
  const plated=[[-24,-8,-14],[24,-9,10],[-25,12,10],[25,12,-8]];
</script>

{#snippet ovenCoil(heat:number)}
  <path d="M83 94q8 -7 16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0" fill="none" stroke="#ff9b53" stroke-width="3.5" opacity={heat}/>
{/snippet}

{#snippet transfer()}
  {@const t=batchClock(part(p,.02,.85),batch.length)}
  {@const zoom=ease(p,.85,.98)}
  {@const toX=mix(199,160,zoom)}
  {@const toY=mix(146,125,zoom)}
  {@const k=mix(.85,1,zoom)}
  <g transform="translate({108-223*zoom} {73-24*zoom}) scale(.72 .68)">{@render shallowDish(1,1,1,1)}</g>
  <g transform="translate({toX} {toY}) scale({k} {.72+.28*zoom})">{@render rackTray()}</g>
  {#each batch as s,i (s)}
    {@const f=part(t-i)}
    {@const carry=ease(f,.16,.79)}
    {@const target=rackSites[i]}
    {@const x=mix(108+s.x*.72,toX+target.x*k,carry)}
    {@const y=mix(73+s.y*.68,toY+target.y*(.72+.28*zoom),carry)-34*Math.sin(carry*Math.PI)}
    <g transform="translate({x} {y}) rotate({s.angle*(1-.5*carry)}) scale({mix(.57,.84*k,carry)} {mix(.45,.75*(.72+.28*zoom),carry)})">{@render joint(3,1,1)}</g>
    {#if f>0 && f<1}<g transform="translate({x} {y-2-12*(1-ease(f,0,.16))-17*ease(f,.8,1)}) scale(.64)" opacity={ease(f,0,.08)-ease(f,.92,1)}>{@render tongs(1-ease(f,.04,.16)+ease(f,.8,.93))}</g>{/if}
  {/each}
{/snippet}

{#snippet oilBrush()}
  {@const t=batchClock(part(p,.04,.94),16)}
  {@const n=Math.min(15,Math.floor(t))}
  {@const f=t-n}
  {@const i=snake(n)}
  {@const s=rackSites[i]}
  {@const prev=rackSites[snake(Math.max(0,n-1))]}
  {@const approach=ease(f,0,.30)}
  {@const sweep=ease(f,.31,.78)}
  {@const dir=Math.floor(n/4)%2===0?1:-1}
  {@const startX=n?160+prev.x+(Math.floor((n-1)/4)%2===0?1:-1)*10:65}
  {@const startY=n?125+prev.y:49}
  <g transform="translate(160 125)">{@render rackTray()}
    {#each rackSites as r,j (r)}<g transform="translate({r.x} {r.y}) rotate({batch[j].angle*.5}) scale(.84 .75)">{@render joint(3,1,1,ease(t,snake(j)+.32,snake(j)+.76))}</g>{/each}
  </g>
  <g transform="translate(65 49) scale(.43 .46)">{@render bowl()}<ellipse rx="63" ry="13" fill="#dfc262" stroke="#b49b4c"/><path d="M-48 0q8 -4 17 -4m39 11 15 -2" fill="none" stroke="#ffeb9c" stroke-width="2.3"/></g>
  {#if p<.99}
    {@const x=mix(startX,160+s.x+dir*(-11+21*sweep),approach)}
    {@const y=mix(startY,125+s.y,approach)-16*Math.sin(approach*Math.PI)-3.4-31*ease(p,.94,.99)}
    <g transform="translate({x} {y}) rotate({24-32*sweep}) scale(.82)" opacity={1-ease(p,.94,.99)}>{@render brushHead()}</g>
  {/if}
{/snippet}

{#snippet broil()}
  {@const load=ease(p,.025,.14)}
  {@const pull=ease(p,.285,.36)-ease(p,.57,.64)}
  {@const remove=ease(p,.755,.835)}
  {@const near=1-load+pull+remove}
  {@const door=1-ease(p,.145,.195)+ease(p,.24,.286)-ease(p,.645,.681)+ease(p,.705,.755)}
  {@const first=ease(p,.14,.278)}
  {@const second=ease(p,.645,.75)}
  {@const clock=batchClock(part(p,.355,.572),16)}
  {@const cx=160}
  {@const cy=mix(110,125,near)}
  {@const kx=mix(.61,1,near)}
  {@const ky=mix(.32,1,near)}
  {#snippet loadedTray()}
    {@render rackTray()}
    {#each rackSites as s,i (s)}
      {@const f=part(clock-snake(i))}
      {@const flip=ease(f,.19,.78)}
      {@const lift=Math.sin(flip*Math.PI)}
      {@const y=s.y-16*lift}
      {@const brown=flip<.5?first:second}
      <g transform="translate({s.x} {y}) rotate({batch[i].angle*.5}) scale(.84 {.75*(1-.82*lift)}) scale(1 {flip<.5?1:-1})">{@render joint(flip<.5?3:0,1,1,1,brown,1)}</g>
      {#if f>0 && f<1}<g transform="translate({s.x} {y-1-12*(1-ease(f,0,.17))-10*ease(f,.81,1)}) scale(.63)" opacity={ease(f,0,.09)-ease(f,.90,1)}>{@render tongs(1-ease(f,.04,.17)+ease(f,.81,.93))}</g>{/if}
    {/each}
  {/snippet}
  <g opacity={1-.86*near}>
    <KitchenOven heat={1} {door} setting="Grill" timing="≈ 8 min / side">
      {@render ovenCoil(1)}
      {#if near===0}<g transform="translate({cx} {cy}) scale({kx} {ky})">{@render loadedTray()}</g>{/if}
    </KitchenOven>
  </g>
  {#if near>0}<g transform="translate({cx} {cy}) scale({kx} {ky})">{@render loadedTray()}</g>{/if}
  {#if remove>.95}
    {@const check=batchClock(part(p,.832,.993),16)}
    {@const n=Math.min(15,Math.floor(check))}
    {@const f=check-n}
    {@const s=rackSites[snake(n)]}
    {@const next=rackSites[snake(Math.min(15,n+1))]}
    {@const travel=n===15?0:ease(f,.50,.96)}
    {@const reading=n===0 && f<.34?.679+.25*ease(f,0,.32):travel===0 || travel===1?.93:.842}
    <g transform="translate({163+mix(s.x,next.x,travel)} {123+mix(s.y,next.y,travel)-12*Math.sin(Math.PI*travel)}) scale(.83) translate(-171 -134)">{@render thermometer(reading)}</g>
  {/if}
{/snippet}

{#snippet serve()}
  {@const t=4*part(p,.045,.78)}
  {@const zoom=ease(p,.78,.97)}
  {@const px=mix(225,160,zoom)}
  {@const py=mix(129,123,zoom)}
  {@const scale=mix(.95,1.43,zoom)}
  <g transform="translate({78-202*zoom} 88) scale(.59)">{@render rackTray()}
    {#each rackSites as s,i (s)}{#if !serveFrom.includes(i)}<g transform="translate({s.x} {s.y}) rotate({batch[i].angle*.5}) scale(.84 -.75)">{@render joint(0,1,1,1,1,1)}</g>{/if}{/each}
  </g>
  <g transform="translate({px} {py}) scale({scale} {scale*1.52})">{@render plate()}</g>
  {#each serveFrom as source,j (source)}
    {@const f=part(t-j)}
    {@const carry=ease(f,.15,.80)}
    {@const dst=plated[j]}
    {@const s=rackSites[source]}
    {@const x=mix(78+.59*s.x,px+dst[0]*scale,carry)}
    {@const y=mix(88+.59*s.y,py+dst[1]*scale,carry)-32*Math.sin(carry*Math.PI)}
    {@const plateTurn=ease(f,.69,.81)}
    {#if f>0 && f<1}
      {@const slide=1-ease(f,.02,.15)+ease(f,.81,.97)}
      <g transform="translate({x+15*slide} {y+3-6*slide}) rotate({-10*Math.sin(Math.PI*plateTurn)}) scale(.68)" opacity={ease(f,0,.08)-ease(f,.92,1)}>{@render spatula()}</g>
    {/if}
    <g transform="translate({x} {y}) rotate({mix(batch[source].angle*.5,dst[2],carry)}) scale({mix(.50,scale,carry)} {mix(.44,.9*scale,carry)*(plateTurn<.5?-1:1)*(1-.83*Math.sin(plateTurn*Math.PI))})">{@render joint(plateTurn<.5?0:3,1,1,1,1,1)}</g>
    {#if carry>.92 && j%2===0}<g opacity={.8*ease(carry,.92,1)}>{@render steam(x,y-11*scale,p+.24*j)}</g>{/if}
  {/each}
{/snippet}

{#if step===12}
  {@const heat=ease(p,.035,.79)}
  <KitchenOven {heat} setting="Grill">{@render ovenCoil(ease(p,.28,.90))}</KitchenOven>
{:else if step===13}{@render transfer()}{:else if step===14}{@render oilBrush()}{:else if step===15}{@render broil()}{:else if step===16}{@render serve()}
{:else if step===17}
  <clipPath id="{id}-fridge-view"><path d="M0 0H320V200H0V101H138V81H0Z"/></clipPath>
  <g clip-path="url(#{id}-fridge-view)"><Leftovers step={6} progress={p}>
    {#snippet leftovers()}{#each [-18,18] as x,i (x)}<g transform="translate({x} {-1+i*3}) rotate({i?7:-9}) scale(.79 .72)">{@render joint(3,1,1,1,1,1)}</g>{/each}{/snippet}
  </Leftovers></g>
{/if}
