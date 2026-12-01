<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { part, ease, mix } from './ZucchiniKitchen.svelte';
  import { chunks, chunk } from './ThaiPumpkinSoupFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const oil=$derived(step===4?part(p,0,.27):1);
  const salt=$derived(step===4?part(p,.26,.45):1);
  const pepper=$derived(step===4?part(p,.45,.65):1);
  const toss=$derived(step===4?part(p,.645,.97):1);
  const arc=$derived(Math.sin(toss*2*Math.PI)**2);
  const trayMove=$derived(step===5?ease(p,.04,.22)-ease(p,.79,.95):0);
  const roast=$derived(step===5?ease(p,.33,.74):0);
</script>

{#snippet tin()}
  <g transform="translate({160-8*Math.sin(toss*4*Math.PI)} {mix(136,101,trayMove)-4*arc}) scale({mix(1,.68,trayMove)}) rotate({-4*Math.sin(toss*4*Math.PI)})">
    <g transform="translate(-158 -111)">{@render tray()}</g>
    {#each chunks as c (c.i)}
      {@const sweep=(c.tx+87)/174}
      {@const wet=ease(oil,.16+.36*sweep,.23+.36*sweep)}
      {@const salted=ease(salt,.15+.48*sweep,.35+.48*sweep)}
      {@const spiced=ease(pepper,.15+.48*sweep,.35+.48*sweep)}
      <g transform="translate({c.tx+12*arc} {c.ty-(14+c.i%3*3)*arc}) rotate({c.a+21*Math.sin(toss*4*Math.PI)+18*toss*(c.i%2?1:-1)}) scale(1.23 {1.23-.12*roast})">
        {@render chunk(c.i,roast,0)}
        <path d="m-6 -3 4 -2.3 2 .3" stroke="#ffe49a" stroke-width="1.7" fill="none" opacity={wet}/>
        <path d="m-2 -3 .8 -.5 m4 1 .8 -.4" stroke="#fff2cd" stroke-width="1.4" opacity={salted}/>
        <path d="m-5 .3 .9 -.4 m7 -4 .6 .2" stroke="#5d4332" stroke-width="1.5" opacity={spiced}/>
      </g>
    {/each}
  </g>
{/snippet}

{#if step===5}
  <KitchenOven heat={1} setting="200°C" timing="30 min" door={1-ease(p,.23,.32)+ease(p,.74,.79)}>{@render tin()}</KitchenOven>
  {#if p>.80}<g opacity={ease(p,.80,.95)}>{@render steam(170,mix(136,101,trayMove)-24,p)}</g>{/if}
{:else}
  {@render tin()}
  {#if oil<1}<g transform="translate({mix(72,248,part(oil,.15,.61))-159} 14)">{@render oilBottle(.30*oil)}</g>{/if}
  {#each [salt,pepper] as t,j (j)}
    {#if t>0 && t<1}
      {@const x=mix(73,247,part(t,.08,.71))}
      <g opacity={ease(t,0,.09)-ease(t,.81,.99)}>{@render shaker(x,j===1,t)}</g>
      {#each chunks as c (c.i)}
        {@const at=.08+.59*(c.tx+87)/174}
        {@const fall=part(t,at,at+.18)}
        {#if fall>0 && fall<1}<path d="m-2 0 1 .5 m4 -5 1 -.3 m-1 3 .6 -.4" transform="translate({160+c.tx} {mix(63,134+c.ty,fall*fall)})" stroke={j?'#5c4535':'#fff3de'} stroke-width="1.7"/>{/if}
      {/each}
    {/if}
  {/each}
{/if}
