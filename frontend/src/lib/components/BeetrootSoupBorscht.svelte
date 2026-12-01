<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './BeetrootSoupBorschtPrep.svelte';
  import Serve from './BeetrootSoupBorschtServe.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, fork, measuringCup } from './CarbonaraFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { bubbles, stream } from './OssobucoFood.svelte';
  import { stockCube } from './CreamyCornSoupRecipeFood.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { oilSpoon } from './GaridesSaganakiFood.svelte';
  import { bean } from './EasyWhiteBeanSoupFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { pieces, positions, broth, morsel, oilDrops, rad, type Piece } from './BeetrootSoupBorschtFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const oilX=[-24,10,29,-2];
  const oilY=[3,-6,6,3];
  const trayTime=$derived(step===2?part(p,0,.32):part(p,0,.28));
  const jugTime=$derived(part(p,.30,.75));
  const water=$derived(step===2?ease(jugTime,.25,.76):1);
  const stockTime=$derived(part(p,.735,.985));
  const heat=$derived(step===2?0:step===3?ease(p,.025,.38):1);
  const oilTime=$derived(4*part(p,.285,.67));
  const oilIdx=$derived(Math.min(3,Math.floor(oilTime)));
  const oilPhase=$derived(oilTime-oilIdx);
  const oil=$derived(step===4?oilIdx+part(oilPhase,.28,.67):step>4?4:0);
  const boil=$derived(step===2?0:step===3?ease(p,.12,.43):step===4?1-.6*(ease(p,.03,.20)-ease(p,.63,.79)):.7);
  const extraction=$derived(step===2?.16:step===3?.16+.72*ease(p,.12,.94):step===4?.88+.12*ease(p,.62,.86):1);
  const soft=$derived(step===4?ease(p,.62,.84):step>4?1:0);
  const canTime=$derived(part(p,0,.38));
  const stirTime=$derived(part(p,.36,.72));
  const turn=$derived(step===5?Math.PI*2*ease(stirTime,.12,.83):0);
  const probes=[pieces[15],pieces[25]];
  function trayPose(t:number){
    const turn=30*(ease(t,.04,.26)-ease(t,.79,.99));
    return {x:-79-92*ease(t,.78,1),y:-47-19*ease(t,.78,1),a:turn,c:Math.cos(turn*rad),s:Math.sin(turn*rad)};
  }
  const tray=$derived(trayPose(trayTime));
  const events=(s:Piece)=>.20+.40*s.index/11;
</script>

{#snippet transfer(s:Piece,fromCan:boolean)}
  {@const t=fromCan?canTime:trayTime}
  {@const at=events(s)}
  {@const fall=part(t,at,at+.18)}
  {@const slide=ease(t,at-.14,at)}
  {@const startX=mix(s.x*23,26,slide)}
  {@const startY=mix(s.y*7-1,-1,slide)}
  {@const sx=fromCan?-30:tray.x+startX*tray.c-startY*tray.s}
  {@const sy=fromCan?-44:tray.y+startX*tray.s+startY*tray.c}
  {@const dest=positions(s,turn)}
  {#if !fromCan || t>=at}
    <g transform="translate({mix(sx,dest.x,fall)} {mix(sy,dest.y,fall*fall)}) rotate({s.angle*Math.sin(fall*Math.PI)}) scale({mix(1.13,1,fall)})">
      {@render morsel(s,s.kind==='beet'?.35:soft)}
    </g>
  {/if}
{/snippet}

{#snippet waterJug()}
  {@const enter=ease(jugTime,0,.14)}
  {@const tilt=ease(jugTime,.10,.27)-ease(jugTime,.78,.94)}
  {@const exit=ease(jugTime,.82,1)}
  {@const x=17+119*(1-enter+exit)}
  {@const y=-41-14*(1-enter+exit)}
  {#if jugTime>0 && jugTime<1}
    {@render stream(x,y,12,3,'#9cc8ce',4.2,ease(jugTime,.21,.27)-ease(jugTime,.735,.8))}
    <g class="water-jug" transform="translate({x} {y}) rotate({-61*tilt}) scale(.79) translate(27 25)">
      {@render measuringCup(1-water,'#a8cdd2')}
    </g>
    <g transform="translate(-32 -47)" opacity={enter*(1-exit)}>
      <rect x="-21" y="-8" width="42" height="16" rx="6" fill="#f3e7d0" stroke-width="1.2"/>
      <text y="3.5" text-anchor="middle" stroke="none" fill="#49372f" font-size="10" font-weight="600" font-family="system-ui,sans-serif">6 cups</text>
    </g>
  {/if}
{/snippet}

{#snippet stock()}
  {@const enter=ease(stockTime,0,.26)}
  {@const left=ease(stockTime,.69,.97)}
  {@const tilt=ease(stockTime,.27,.54)}
  {@const fall=ease(stockTime,.44,.74)}
  {@const x=38+107*(1-enter+left)}
  {@const y=-37-28*(1-enter+left)}
  {#if step===2 && stockTime>0 && left<1}<g transform="translate({x} {y}) rotate({-49*tilt})">
    <path d="M-14 3l2 -6 6 2 4 -8 5 5 9 -3 -1 8 4 4 -11 4 -10 -2Z" fill="#e6c679" stroke="#9f814a" stroke-width="1.05"/>
    <path d="M-11 0l6 4m.3 -9 3 6 10 3" fill="none" stroke="#fff0bf" stroke-width="1.2"/>
  </g>{/if}
  {#if step===2 && stockTime>0}<g transform="translate({mix(38+107*(1-enter)-8*tilt,26,fall)} {mix(-39-28*(1-enter),-3,fall*fall)}) rotate({-17*tilt}) scale({1-.23*fall})">{@render stockCube()}</g>
  {:else if step===3 && p<.48}<g transform="translate(26 -3) rotate(-17) scale({.77*(1-ease(p,.02,.48))})">{@render stockCube()}</g>{/if}
{/snippet}

{#snippet can()}
  {@const tip=ease(canTime,.02,.22)-ease(canTime,.80,.97)}
  {@const exit=ease(canTime,.80,1)}
  {@const level=1-ease(canTime,.20,.63)}
  {#if canTime<1}
    <g transform="translate({-30-96*exit} {-44-32*exit}) rotate({110*tip}) scale(.80) translate(-19 0)">
      {@render openedCan('bean',0)}
      <ellipse cy="22" rx="13" ry="9" fill="#f0d7ae" stroke="none"/>
      <g transform="translate(0 22) scale(1.25)">{@render bean(1)}</g>
      {#if level>0}<g transform="scale({level} {level*.68})"><ellipse rx="16.3" ry="5" fill="#e4cfaa" stroke="none"/>
        <g transform="translate(-5 -1) scale(.67)">{@render bean(2)}</g><g transform="translate(7 0) scale(.64)">{@render bean(1)}</g>
      </g>{/if}
    </g>
  {/if}
{/snippet}

{#snippet probe()}
  {@const u=2*part(p,.805,.986)}
  {@const i=Math.min(1,Math.floor(u))}
  {@const f=u-i}
  {@const a=positions(probes[i])}
  {@const b=positions(probes[Math.min(1,i+1)])}
  {@const dip=ease(f,.16,.51)-ease(f,.63,.93)}
  {#if u>0 && u<2}<g transform="translate({mix(a.x,b.x,ease(f,.90,1))} {a.y-15*(1-dip)}) scale(.65)" opacity={ease(u,0,.13)-ease(u,1.88,2)}>{@render fork()}</g>{/if}
{/snippet}

<g stroke="#49372f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<Prep progress={p}/>
  {:else if step>=2 && step<=5}
    <g transform="translate(160 114) scale(1.25)">
      {@render burner(0,55,.92*heat)}
      <g transform="translate(-160 -112)"><SoupVessel fill="#816e63"/></g>
      {@render broth(water,extraction)}
      {#if (step===2 || step===4) && trayTime<1}
        <g transform="translate({tray.x} {tray.y}) rotate({tray.a}) scale(.47 .55)">{@render plate()}</g>
      {/if}
      {#each pieces as s (s.i)}
        {#if (s.kind==='beet' && step===2) || (s.kind==='potato' && step===4)}
          {@render transfer(s,false)}
        {:else if s.kind==='bean' && step===5}{@render transfer(s,true)}
        {:else if s.kind==='beet' || (s.kind==='potato' && step===5)}
          {@const dest=positions(s,turn)}
          <g transform="translate({dest.x+boil*.75*Math.sin(p*27+s.i)} {dest.y+boil*.46*Math.cos(p*21+s.i)})">
            {@render morsel(s,s.kind==='beet'?.35+.65*soft:soft)}
          </g>
        {/if}
      {/each}
      {@render oilDrops(oil,turn)}
      {#if boil>0}{@render bubbles(p,0,0,53,11,boil)}<g transform="translate(0 -14)">{@render steam(p,boil*.87)}</g>{/if}
      {#if step===2}{@render waterJug()}{/if}
      {#if step===2 || step===3}{@render stock()}{/if}
      {#if step===3}<g opacity={ease(p,.17,.34)}>{@render clock(70,-48,'15 min',part(p,.34,.96))}</g>{/if}
      {#if step===4}
        {#if oilTime>0 && oilTime<4}<g opacity={ease(oilPhase,0,.06)}>{@render oilSpoon(oilPhase,oilX[oilIdx],-24,oilY[oilIdx],'#dec05c')}</g>{/if}
        {@render probe()}
      {:else if step===5}
        {@render can()}
        {#if stirTime>0 && stirTime<1}
          {@const dip=ease(stirTime,0,.14)-ease(stirTime,.83,1)}
          <g opacity={Math.min(1,dip*2)}><WoodenSpoon x={39*Math.cos(turn)} y={8*Math.sin(turn)-29*(1-dip)} angle={22+11*Math.cos(turn)}/></g>
        {/if}
        <g opacity={ease(p,.70,.78)}>{@render clock(70,-48,'5 min',part(p,.73,.975))}</g>
      {/if}
    </g>
  {:else if step===6}<Serve progress={p}/>{/if}
</g>

<style>
  .water-jug :global(text) { display: none; }
</style>
