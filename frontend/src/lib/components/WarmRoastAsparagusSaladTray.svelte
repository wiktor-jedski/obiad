<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { board, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { tongs, shaker } from './KatsuCoating.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { bacon } from './ChickenGratinFood.svelte';
  import { metalTray, spear, tomatoHalf, roll, spears, tomatoes, rolls } from './WarmRoastAsparagusSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const oilX=(u:number)=>63+180*u;
  const oilY=(u:number)=>116-27*Math.cos(4*Math.PI*u);
  const line=Array.from({length:45},(_,i)=>i/44);
  const grains=Array.from({length:30},(_,i)=>({i,u:(i+.5)/30,y:88+((i*37)%65),dx:i%3-1}));
  const oil=$derived(step>7?1:step===7?part(p,.19,.78):0);
  const honey=$derived(step>10?rolls.length:step===10?part(p,.07,.91)*rolls.length:0);
  const roast=$derived(step===11?ease(p,.39,.69):0);
  const retreat=$derived(ease(p,.925,.995));
  function amount(x:number,phase:number){return phase===0?0:phase===1?1:ease(phase,(x-63)/180-.03,(x-63)/180+.04);}
</script>

{#snippet source()}
  <g style:filter={step===9?'hue-rotate(-38deg) saturate(.72)':undefined} transform="translate(160 {34-91*retreat}) scale(.84 .51) translate(-160 -122)">{@render board()}</g>
{/snippet}
{#snippet grip(x:number,y:number,travel:number,size:number)}
  {@const reach=ease(travel,0,.14)-ease(travel,.80,1)}
  {#if reach>0}<g transform="translate({x} {y-5*(1-reach)}) rotate({48*(1-ease(y,18,80))}) scale({size})" opacity={Math.min(1,reach*3)}>{@render tongs(1-reach)}</g>{/if}
{/snippet}
{#snippet seasoning(pepper:boolean)}
  {@const time=step>6?1:part(p,pepper?.49:.015,pepper?.965:.49)}
  {#each grains as g (g.i)}
    {@const at=.1+.68*g.u}
    {@const fall=part(time,at,at+.19)}
    {#if fall>0}
      {@const x=62+179*g.u+(pepper?4:0)+5*Math.sin(at*7*Math.PI)}
      {@const y=65+3*Math.sin(at*9*Math.PI)}
      <path d="M-1.6 0 L-.5 -1.5 1.5 -.7 1.1 .9Z" transform="translate({x+g.dx*fall*2} {mix(y,g.y+(pepper?2:0),fall*fall)}) rotate({g.i*31})" fill={pepper?'#554034':'#fff6dc'} stroke={pepper?'#4d3b30':'#b8b2a1'} stroke-width=".45"/>
    {/if}
  {/each}
{/snippet}

{#snippet pan()}
  {@render metalTray()}
  {#each spears as s,i (s)}
    {@const f=step===3?part(part(p,.02,.925)*spears.length-i):1}
    {@const fly=ease(f,.11,.84)}
    {@const x=mix(165+3*(i%2),s[0],fly)}
    {@const y=mix(16+i*6.2,s[1],fly)-16*Math.sin(Math.PI*fly)}
    {@const angle=mix(-2,s[2],fly)}
    {@const size=mix(.77,.70,fly)}
    <g transform="translate({x} {y}) rotate({angle}) scale({size})">{@render spear(roast,amount(s[0],oil),step>=7?1:0)}</g>
    {#if step===3}{@render grip(x-51*size*Math.cos(angle*Math.PI/180),y-51*size*Math.sin(angle*Math.PI/180),f,.48)}{/if}
  {/each}
  {#if step>=5}
    {#each tomatoes as s,i (s)}
      {@const f=step===5?part(part(p,.02,.925)*tomatoes.length-i):1}
      {@const fly=ease(f,.12,.83)}
      {@const x=mix(70+Math.floor(i/2)*58+(i%2)*18,s[0],fly)}
      {@const y=mix(28+10*(i%2),s[1],fly)-13*Math.sin(Math.PI*fly)}
      <g transform="translate({x} {y}) rotate({(i%3-1)*8}) scale({mix(.62,.85,fly)})">{@render tomatoHalf(roast,amount(s[0],oil),step>=7?1:0)}</g>
      {#if step===5}{@render grip(x,y,f,.72)}{/if}
    {/each}
  {/if}
  {#if step>=6}{@render seasoning(false)}{@render seasoning(true)}{/if}
  {#if oil>0}
    <g stroke="#d7b65a" stroke-width="2.1" opacity={.8-.38*roast}>
      {#each line as u,i (u)}
        {#if oil>u}<line x1={oilX(u)} y1={oilY(u)} x2={oilX(Math.min(oil,line[i+1]))} y2={oilY(Math.min(oil,line[i+1]))}/>{/if}
      {/each}
    </g>
  {/if}
  {#if step>=9}
    {#each rolls as s,i (s)}
      {@const liftAt=.16+.765*i/rolls.length}
      {@const f=step===9?part(p,liftAt,liftAt+.765/rolls.length):1}
      {@const wind=step===9?ease(p,liftAt-.145,liftAt):1}
      {@const fly=ease(f,.14,.80)}
      {@const bx=i<4?160+.84*(95+(i%2?29:-29)-160):160+.84*((i%2?240:185)-160)}
      {@const by=i<4?34+.51*(107+33*Math.floor(i/2)-122):34+.51*(91+Math.floor((i-4)/2)*15.2-122)}
      {@const x=mix(bx-17+34*wind,s[0],fly)}
      {@const y=mix(by-1,s[1],fly)-16*Math.sin(Math.PI*fly)}
      {#if wind<1}
        <clipPath id="{id}-tail{i}"><rect x={-33+66*wind} y="-12" width={66*(1-wind)} height="25"/></clipPath>
        <g transform="translate({bx} {by}) scale(.54 .66)"><g clip-path="url(#{id}-tail{i})">{@render bacon(0)}</g></g>
      {/if}
      {#if wind>0}<g transform="translate({x} {y}) rotate({(i%3-1)*13*fly}) scale({(.22+.39*wind+.10*fly)*Math.sqrt(wind)})">{@render roll(roast,ease(honey-i,.04,.62))}</g>{/if}
      {#if step===9}{@render grip(x,y,f,.59)}{/if}
    {/each}
  {/if}
{/snippet}

{#if step===11}
  {@const setup=ease(p,.015,.16)}
  {@const insert=ease(p,.16,.28)}
  {@const close=ease(p,.28,.39)}
  {@const open=ease(p,.68,.79)}
  {@const pull=ease(p,.79,.91)}
  {@const leave=ease(p,.89,.985)}
  {@const inside=insert-pull}
  {@const ox=327*(1-setup+leave)}
  <g transform="translate({ox} 0)"><KitchenOven heat={1} setting="200°C" timing="20 min" door={1-close+open}>
    <g transform="translate({160-ox} {115+32*setup-44*inside-32*leave}) scale({1-.18*setup-.15*inside+.18*leave} {1-.38*setup-.34*inside+.38*leave}) translate(-160 -115)">{@render pan()}</g>
  </KitchenOven></g>
  {#if pull>0}<g opacity={pull*.85}>{@render steam(109,92,p)}{@render steam(195,83,p+.17)}</g>{/if}
{:else}
  {#if step===3 || step===5 || step===9}{@render source()}{/if}
  {@render pan()}
  {#if step===6 && p<.975}
    {@const pepper=p>=.49}
    {@const t=pepper?part(p,.49,.965):part(p,.015,.49)}
    <g opacity={1-ease(t,.87,1)}>{@render shaker(62+(pepper?4:0)+179*part(t,.10,.78),pepper,t)}</g>
  {:else if step===7 && p<.96}
    <!-- Move the approved bottle and its stream as a unit; the lip of the oil trail follows the stream's landing point. -->
    {@const phase=p<.19?.065*part(p,0,.19):p<.78?.065+.12*part(p,.19,.78):.185+.115*part(p,.78,.96)}
    <g transform="translate({oilX(oil)} {oilY(oil)}) scale(.75) translate(-159 -120)">{@render oilBottle(phase)}</g>
  {:else if step===10 && p<.995}
    {@const k=Math.min(rolls.length-1,Math.floor(honey))}
    {@const f=honey-k}
    {@const next=rolls[Math.min(rolls.length-1,k+1)]}
    {@const travel=ease(f,.61,1)}
    {@const x=mix(rolls[k][0],next[0],travel)}
    {@const y=mix(rolls[k][1],next[1],travel)-4}
    {@const lift=47+42*ease(p,.91,.995)}
    {@const flow=ease(p,.04,.085)-ease(p,.90,.96)}
    {#if flow>0}<path d="M{x} {y-lift+1} Q{x+3} {y-23} {x} {mix(y-lift+2,y,flow)}" fill="none" stroke="#e9b64d" stroke-width="2.15" opacity={flow}/>{/if}
    <g transform="translate({x+4} {y-lift}) rotate({32*flow}) scale(.72)" opacity={1-ease(p,.91,.995)}>{@render spoon()}<ellipse rx={10*(1-part(p,.06,.93))} ry="3.5" fill="#d99a37" stroke="none"/></g>
  {/if}
{/if}
