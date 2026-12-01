<svelte:options namespace="svg" />
<script lang="ts">
  import Cooker, { fittings } from './BlackBeansHotpotCooker.svelte';
  import { food, grains, spiceX, spice, raw, cooked, morsel, water } from './BlackBeansHotpotFood.svelte';
  import { bowl } from './KitchenWok.svelte';
  import { pitcher } from './CreamyCornSoupRecipeFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const groups=[0,1,2].map(k=>food.filter(s=>s.group===k));
  const starts=[.025,.235,.45];
  const ends=[.33,.55,.69];
  const startX=[65,158,246];
  const pourX=[121,153,172];
  const two=(v:number)=>String(v).padStart(2,'0');
</script>

{#snippet loading()}
  {@const jug=part(p,.61,.985)}
  {@const tilt=ease(jug,.07,.29)-ease(jug,.75,.93)}
  {@const liquid=ease(jug,.31,.76)}
  {@const enter=ease(jug,0,.14)}
  {@const out=ease(jug,.83,1)}
  {@const lipX=189+56*(1-enter+out)}
  {@const lipY=56+5*(1-enter+out)}
  <Cooker />
  {#each groups as group,k (k)}
    {@const t=part(p,starts[k],ends[k])}
    {@const leave=ease(t,.83,1)}
    {@const angle=44*(ease(t,.02,.26)-ease(t,.81,.97))}
    {@const rad=angle*Math.PI/180}
    {@const x=mix(startX[k],pourX[k],ease(t,.015,.25))-(k===0?62:-53)*leave}
    {@const y=35+9*k-3*leave}
    {@const radius=k===2?11:27}
    {#if leave<1}<g transform="translate({x} {y}) rotate({angle})" opacity={1-leave}>
      {#if k===2}<g transform="scale(.86)">{@render spoon()}</g>{:else}{@render bowl()}{/if}
    </g>{/if}
    {#each group as s (s.i)}
      {@const when=.13+.22*(1-s.x)/2}
      {@const slide=ease(t,when,when+.15)}
      {@const drop=part(t,when+.15,when+.45)}
      {@const sx=mix(radius*.83*s.x,radius,slide)}
      {@const sy=mix(s.y*3.1-2,0,slide)}
      <g transform="translate({mix(x+sx*Math.cos(rad)-sy*Math.sin(rad),160+64*s.x,drop)} {mix(y+sx*Math.sin(rad)+sy*Math.cos(rad),96+12*s.y,drop*drop)}) rotate({s.angle+angle*(1-drop)}) scale({mix(k===2?.8:.73,1,drop)})">{@render morsel(s)}</g>
    {/each}
  {/each}
  <g transform="translate(160 96)">{@render water(liquid)}</g>
  {#if jug>0 && jug<1}
    <g transform="translate({lipX} {lipY}) rotate({-60*tilt}) scale(.61) translate(40 45)" opacity={enter*(1-out)}>{@render pitcher(id,1-ease(jug,.24,.70),0,0,-60*tilt,true)}</g>
    {@const head=part(jug,.22,.31)}
    {@const tail=part(jug,.69,.76)}
    {#if head>tail}
      <path d="M{lipX-4*tail} {lipY+(96-lipY)*tail} Q{lipX-4*head} {lipY+(96-lipY)*(head+tail)/2} {lipX-4*head} {lipY+(96-lipY)*head}" fill="none" stroke="#9ac8d0" stroke-width="5.1" />
      <path d="M{lipX+1-4*tail} {lipY+(96-lipY)*tail} l{-4*(head-tail)} {(96-lipY)*(head-tail)}" fill="none" stroke="#d7eeec" stroke-width="1.55" />
      {#if head===1}<ellipse cx={lipX-4} cy="96" rx={3+4*Math.sin(jug*26)**2} ry="1.8" fill="none" stroke="#d2e8df" stroke-width="1.2" />{/if}
    {/if}
  {/if}
{/snippet}

{#snippet seasoning()}
  <Cooker><g transform="translate(160 96)">{@render raw()}</g></Cooker>
  {#each spiceX as dest,k (dest)}
    {@const t=part(p,.015+k*.179,.425+k*.179)}
    {@const out=ease(t,.76,.98)}
    {@const angle=43*(ease(t,.04,.26)-ease(t,.72,.92))}
    {@const rad=angle*Math.PI/180}
    {@const scale=k===1?.92:.69}
    {@const x=57+54*k+(160+dest-57-54*k)*ease(t,.01,.25)+out*30}
    {@const y=56-2*out}
    {#if out<1}<g transform="translate({x} {y}) rotate({angle}) scale({scale})" opacity={1-out}>{@render spoon()}</g>{/if}
    {#each grains as s (s.i)}
      {@const when=.18+(1-s.x)*.09}
      {@const slip=ease(t,when,when+.11)}
      {@const fall=part(t,when+.11,when+.43)}
      {@const dx=mix(s.x*9,11,slip)*scale}
      {@const dy=mix(s.y*2.7-2,0,slip)*scale}
      <g transform="translate({mix(x+dx*Math.cos(rad)-dy*Math.sin(rad),160+dest+10*s.x,fall)} {mix(y+dy*Math.cos(rad)+dx*Math.sin(rad),96+(k%2?3:-3)+4*s.y,fall*fall)}) rotate({s.angle})">{@render spice(k,s.i)}</g>
    {/each}
  {/each}
{/snippet}

{#snippet closeup(pin:number,valve:number,visible=1)}
  <g opacity={visible}>
    <path d="M86 46 L132 42 L189 72" fill="none" stroke="#8c9c99" stroke-width="1.4" stroke-dasharray="3 3" />
    <ellipse cx="57" cy="43" rx="33" ry="24" fill="#c6d1c6" stroke="#7a908d" stroke-width="2" />
    <g transform="translate(64 45) scale(1.7)">{@render fittings(valve,pin)}</g>
  </g>
{/snippet}
{#snippet jet(strength:number,t:number)}
  {#if strength>0}
    <g transform="translate(199 69)" fill="none" stroke-linecap="round">
      {#each [-1,0,1] as side (side)}
        <path d="M0 0 Q{4+side*2} -13 {15+side*6} -23 T{32+side*11+4*Math.sin(t*21+side)} {-46+side*3}" stroke="#e9eee4" stroke-width={2.2+(1-Math.abs(side))*1.6} opacity={strength*(.75+.13*Math.cos(t*28+side))} pathLength="1" stroke-dasharray="{.29+strength*.71} 1.1" />
      {/each}
    </g>
  {/if}
{/snippet}

{#if step===3}{@render loading()}
{:else if step===4}{@render seasoning()}
{:else if step===5}
  {@const lid=ease(p,.025,.31)}
  {@const lock=ease(p,.32,.49)}
  {@const pin=ease(p,.5,.61)}
  {@const elapsed=ease(p,.63,.97)}
  <Cooker {lid} {lock} {pin} display={p<.48?'':`HI ${two(Math.ceil(35*(1-elapsed)))}:00`}><g transform="translate(160 96)">{@render raw(true)}</g></Cooker>
  {#if p>.45}<g opacity={ease(p,.45,.54)}>{@render clock(57,42,'35 min',elapsed)}</g>{/if}
{:else if step===6}
  {@const rest=ease(p,.035,.965)}
  {@render closeup(1,0)}
  <Cooker lid={1} lock={1} pin={1} display={`${two(Math.floor(20*rest))}:00`} />
  {@render clock(257,40,'20 min',rest)}
{:else if step===7}
  {@const valve=ease(p,.12,.33)}
  {@const pressure=(ease(p,.25,.41)-.9*ease(p,.66,.97))}
  {@render closeup(1,valve)}
  <Cooker lid={1} lock={1} pin={1} {valve} display="20:00" />
  {@render jet(pressure,p)}
{:else if step===8}
  {@const pin=1-ease(p,.11,.32)}
  {@const lock=1-ease(p,.42,.55)}
  {@const lid=1-ease(p,.57,.97)}
  {@render closeup(pin,1,1-ease(p,.35,.47))}
  {#if lid<1}<g opacity={ease(1-lid,.04,.5)*.8} transform="translate(142 82) rotate(-23)">{@render steam(0,0,p)}</g>{/if}
  <Cooker {lid} {lock} {pin} valve={1} display="20:00"><g transform="translate(160 96)">{@render cooked()}</g></Cooker>
  {@render jet(.1*(1-ease(p,.015,.14)),p)}
{/if}
