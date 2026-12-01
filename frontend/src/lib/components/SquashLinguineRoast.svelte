<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { steam } from './PierogiFood.svelte';
  import { vegetable } from './RoastedPumpkinWithFetaFood.svelte';
  import { oilDish } from './SquashLinguineFood.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const sites=[[-74,-17],[-38,-15],[0,-19],[37,-14],[73,-17],[-83,0],[-45,3],[-7,-1],[30,3],[75,2],[-75,17],[-38,20],[0,16],[42,18],[83,18]]
    .map(([x,y],i)=>({x,y,i,garlic:i===3||i===6||i===12,a:(i*17)%47-23}));
  const roast=$derived(step===4?0:step===5?ease(p,.31,.76):1);
  const inside=$derived(step===5?ease(p,.04,.22)-ease(p,.82,.97):0);
  const trayY=$derived(step===5?mix(150,101,inside):136);
  const size=$derived(mix(1,.66,inside));
  function shakeTime(i:number,pass:number){ return (pass?.53:.08)+.28*(sites[i].x+85)/170; }
</script>

{#snippet loadedTray()}
  <g transform="translate(160 {trayY}) scale({size})">
    <g transform="translate(-158 -111)">{@render tray()}</g>
    {#each sites as s (s.i)}
      {@const start=.06+.18*(s.i%5)/4+.016*Math.floor(s.i/5)}
      {@const slide=step===4?ease(p,start-.06,start+.02):1}
      {@const fall=step===4?ease(p,start+.02,start+.15):1}
      {@const sx=s.x*.76}
      {@const sy=-88+s.y*.55}
      {@const dressed=step===4?ease(p,.66+.20*(s.x+88)/178,.71+.20*(s.x+88)/178):1}
      <g transform="translate({mix(sx,s.x,fall)} {mix(sy*(1-.38*slide),s.y,fall*fall)}) rotate({s.a*(.4+.6*fall)}) scale({(.87+.22*fall)*(1-.05*roast)} {(.87+.22*fall)*(1-.12*roast)})">
        {@render vegetable(s.garlic?2:0,roast)}
        <path d="M-5 -2 q1.5 -2 5 -2.6" fill="none" stroke="#ffe49b" stroke-width="1.7" opacity={dressed*.84}/>
        {#if step===6}
          {#each [0,1] as pass (pass)}
            {@const at=shakeTime(s.i,pass)}
            {#if p>=at+.10}<path d="m-1 -3 1 .2 m3 1.1 .8 -.5" transform="translate({pass*1.6} {pass*.8})" stroke={pass?'#5e4936':'#fff4d8'} stroke-width="1.7"/>{/if}
          {/each}
        {/if}
      </g>
    {/each}
  </g>
{/snippet}

{#if step===5}
  {@const door=1-ease(p,.23,.32)+ease(p,.74,.82)}
  <KitchenOven heat={1} {door} setting="200°C" timing="35–40 min">{@render loadedTray()}</KitchenOven>
  {#if p>.80}<g transform="translate(163 {trayY-13})">{@render steam(p,ease(p,.80,.95))}</g>{/if}
{:else}
  {#if step===4 && p<.48}
    {@const leave=ease(p,.365,.48)}
    <g transform="translate({160-170*leave} {59-14*leave}) scale(.79 {.57+.22*ease(p,0,.2)}) translate(-160 -117)" opacity={1-leave}>{@render board()}</g>
  {/if}
  {@render loadedTray()}
  {#if step===4}
    {@const reserve=part(p,.40,.62)}
    {@const dress=part(p,.60,.995)}
    {@const across=part(dress,.18,.64)}
    {#if p>.39}<g transform="translate(48 77) scale(.81)" opacity={ease(p,.39,.44)}>{@render oilDish(ease(reserve,.17,.69))}</g>{/if}
    {#if p>.40 && reserve<1}<g transform="translate(48 77) scale(.77) translate(-159 -120)" opacity={ease(reserve,0,.1)}>{@render oilBottle(.30*reserve)}</g>{/if}
    {#if dress>0}<g transform="translate({mix(75,245,across)} {137+9*Math.sin(across*Math.PI*2)}) translate(-159 -120)" opacity={ease(dress,0,.075)}>{@render oilBottle(.30*dress)}</g>{/if}
  {:else if step===6}
    {#each [0,1] as pass (pass)}
      {@const start=pass?.53:.08}
      {@const x=mix(75,245,part(p,start,start+.28))}
      {#if p>=start-.07 && p<start+.38}<g opacity={ease(p,start-.07,start)-ease(p,start+.30,start+.38)}>{@render shaker(x,pass===1,part(p,start,start+.32))}</g>{/if}
      {#each sites as s (s.i)}
        {@const at=shakeTime(s.i,pass)}
        {@const fall=part(p,at,at+.10)}
        {#if fall>0 && fall<1}<path d="m0 0 .6 .8 m2.3 -2.3 .8 .6" transform="translate({160+s.x} {mix(64,trayY+s.y-3,fall*fall)})" stroke={pass?'#584637':'#fff0d6'} stroke-width="1.8"/>{/if}
      {/each}
    {/each}
    <g transform="translate(171 110)">{@render steam(p,.55)}</g>
  {/if}
{/if}
