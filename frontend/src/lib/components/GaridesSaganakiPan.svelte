<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { counterBase, panToCounter } from './CarbonaraFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { bubbles, stream } from './OssobucoFood.svelte';
  import { pour } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { anatomy, body, cheese, cubes, fish, oilSpoon, orbit, red, sauce, stock, vegetable, vegetables } from './GaridesSaganakiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const oil1=$derived(part(p,0,.112)),oil2=$derived(part(p,.115,.23));
  const onions=$derived(step===5?part(p,.29,.59):1);
  const herbs=$derived(step===6?part(p,0,.21):1);
  const wine=$derived(step===6?part(p,.22,.426):1);
  const tin=$derived(step===6?part(p,.427,.705):1);
  const oil3=$derived(part(p,.708,.83));
  const addingFish=$derived(step===10?part(p,.035,.43):1);
  const addingFeta=$derived(step===11?part(p,.03,.43):1);
  const off=$derived(step===13?1:step===11?ease(p,.46,.72):0);
  const melt=$derived(step===13?1:step===11?ease(p,.73,.98):0);
  const thick=$derived(step===7?ease(p,.1,.91):step>=10?1:0);
  const soft=$derived(step===5?ease(p,.57,.97):1);
  const simmer=$derived(step===7?.74:step===10?ease(p,.57,.72)*.75:step===11?.72*(1-off):0);
  const dose=$derived(part(p,.04,.69)*3);
  const scoop=$derived(Math.min(2,Math.floor(dose)));
  const dosePhase=$derived(dose-scoop);
  const thin=$derived(step===13?(scoop+ease(dosePhase,.59,.79))/3:0);
  // Each turn ends at the original ingredient sites, including the pause between stirs.
  const turn=$derived(step===5?2*ease(p,.59,.94):step===6?ease(p,.81,.97):step===7?ease(p,.095,.33)+ease(p,.64,.84):step===10?ease(p,.42,.66):step===13?ease(p,.70,.96):0);
  const reach=$derived(step===5?ease(p,.54,.60)-ease(p,.94,.99):step===6?ease(p,.79,.83)-ease(p,.96,1):step===7?ease(p,.07,.10)-ease(p,.32,.38)+ease(p,.605,.65)-ease(p,.83,.88):step===10?ease(p,.38,.43)-ease(p,.65,.71):step===13?ease(p,.66,.72)-ease(p,.96,1):0);
  const heat=$derived(step===13?0:step===5?.77*ease(p,.015,.24):step===11?.52*(1-ease(p,.50,.66)):.58);
</script>

{#snippet tippedDish(t:number,x:number,y:number,r:number,flat=false)}
  {#if t<1}<g transform={tipPose(t,x,y,r,flat?86:71)} opacity={1-ease(t,.81,1)}>{#if flat}{@render plate()}{:else}{@render bowl()}{/if}</g>{/if}
{/snippet}
{#snippet spoonfuls()}
  {@const lift=ease(dosePhase,.14,.51)}
  {@const back=ease(dosePhase,.79,1)}
  {@const pourOut=ease(dosePhase,.53,.80)}
  {@const x=mix(-76,-13,lift-back)}
  {@const y=mix(-37,-28,lift-back)-16*Math.sin(Math.PI*(lift-back))}
  <g transform="translate(-76 -36) scale(.43)">{@render bowl()}<ellipse rx={61-12*thin} ry={13-4*thin} fill={stock} stroke="none"/></g>
  {#if p<.73}
    {@render stream(x-8,y+1,x-10,1,stock,3.8,ease(dosePhase,.56,.63)-ease(dosePhase,.73,.80))}
    <g transform="translate({x} {y}) rotate({-43*(pourOut-back)}) scale(.70)" opacity={1-ease(p,.69,.73)}>
      {@render spoon()}<ellipse transform="rotate(-20)" rx={10*(1-pourOut)*ease(dosePhase,0,.13)} ry={4.5*(1-pourOut)*ease(dosePhase,0,.13)} fill={stock} stroke="none"/>
    </g>
  {/if}
{/snippet}

{@render anatomy(id)}
{#if step!==13}{@render counterBase(off,heat)}{:else}{@render counterBase(1,0)}{/if}
<g transform={panToCounter(off)}>
  <g transform="translate({146+146*off} {107-14*Math.sin(Math.PI*off)}) scale(1.21)">
    {@render saucepan(id,0,'#837367')}
    {#if step===5 || step===6}
      {@const oil=step===6?1:(ease(oil1,.28,.7)+ease(oil2,.28,.7))*.5}
      {#if oil>0}<g transform="scale({Math.sqrt(oil)})"><ellipse rx="50" ry="10.8" cy="1.7" fill="#d5b04d" stroke="#b08f46" stroke-width=".8"/><path d="M-36 0q8 -5 16 -4m19 11q10 1 17 -1" fill="none" stroke="#f7df8a" stroke-width="1.6"/></g>{/if}
      {#if step===6}
        {@const liquid=ease(wine,.27,.76)}
        {@const tomato=ease(tin,.23,.74)}
        {#if liquid>0}<ellipse rx={58*Math.sqrt(liquid)} ry={13.6*Math.sqrt(liquid)} fill="#ddc885" fill-opacity=".87" stroke="none"/>{/if}
        {#if tomato>0}<g transform="translate({15*(1-tomato)} 0)">{@render sauce(0,0,tomato)}</g>{/if}
      {/if}
    {:else}{@render sauce(thick,thin)}{/if}

    {#if step===5 && p>=.29}{@render tippedDish(onions,-11,-42,29)}{/if}
    {#if step===6}{@render tippedDish(herbs,-17,-37,22)}{/if}
    {#if step===10}{@render tippedDish(addingFish,-9,-47,45,true)}{/if}
    {#if step===11}{@render tippedDish(addingFeta,5,-45,32,true)}{/if}

    {#each vegetables as s (s.i)}
      {@const [dx,dy]=orbit(s.x*(52-4*thick+2*thin),s.y*(11.7-1.6*thick)+1.2*thick,turn)}
      {#if s.kind==='onion' && (step!==5 || p>=.29)}
        <g transform="{feedPose(onions,-11,-42,29,s.x,s.y,s.i/17,dx,dy)} rotate({s.angle+turn*360})">{@render vegetable(s.kind,s.i,soft)}</g>
      {:else if step!==5 && s.kind!=='onion'}
        {#if s.kind==='tomato'}
          {@const fall=part(tin,.23+(s.i-31)*.025,.40+(s.i-31)*.025)}
          {#if fall>0}<g transform="translate({mix(18,dx,fall)} {mix(-39,dy,fall*fall)}) rotate({s.angle+37*fall+turn*360}) scale({1-.23*thick})">{@render vegetable(s.kind,s.i,thick)}</g>{/if}
        {:else}<g transform="{feedPose(herbs,-17,-37,22,s.x,s.y,(s.i-17)/14,dx,dy)} rotate({s.angle+turn*360})">{@render vegetable(s.kind,s.i)}</g>{/if}
      {/if}
    {/each}
    {#if step>=10}
      {#each fish as [x,y,a],i (x)}
        {@const [dx,dy]=orbit(x,y,turn)}
        <g transform="{feedPose(addingFish,-9,-47,45,x/42,y/11,i/4,dx,dy)} rotate({a+6*Math.sin(turn*2*Math.PI)}) scale(.405) translate(18 -2)">{@render body(id)}</g>
      {/each}
    {/if}
    {#if step===11 || step===13}
      {#each cubes as [x,y,a],i (x)}
        {@const [dx,dy]=orbit(x,y,turn)}
        <g transform="{feedPose(addingFeta,5,-45,32,x/40,y/12,i/8,dx,dy)} rotate({a}) scale(.84)">{@render cheese(melt)}</g>
      {/each}
    {/if}
    {#if step===5}
      {#if p<.115}{@render oilSpoon(oil1,-10,-26,1)}{:else if oil2<1}{@render oilSpoon(oil2,-2,-26,1)}{/if}
      {#if p>.23 && p<.95}
        <g opacity={ease(p,.23,.29)-ease(p,.89,.95)}><path d="M-29 1 q6 -3 13 -.5 m31 -1 q5 -2 9 -1" transform="translate({Math.sin(39*p)*2} 0)" stroke="#f6df92" stroke-width="1.3" fill="none"/></g>
      {/if}
    {:else if step===6}
      {#if wine>0 && wine<1}{@render pour(wine,1,-37,1,'#e6dba9',.64)}{/if}
      {#if tin>0 && tin<1}
        {@const tip=ease(tin,.025,.22)-ease(tin,.81,.97)}
        {@const exit=ease(tin,.8,1)}
        {@render stream(18,-39,18,1,red(0),6.8,ease(tin,.21,.29)-ease(tin,.73,.82))}
        <g transform="translate({18-39*exit} {-39-17*exit}) rotate({113*tip}) scale(.76) translate(-19 0)" opacity={1-exit}>{@render openedCan('tomato',1-ease(tin,.21,.78))}</g>
      {/if}
      {#if oil3>0 && oil3<1}{@render oilSpoon(oil3,14,-26,1)}{/if}
      {#if oil3>.28}<path d="M12 .2q6 -3 14 -.6t14 -1" fill="none" stroke="#e9b55e" stroke-width="1.8" pathLength="1" stroke-dasharray="{ease(oil3,.28,.7)} 2" opacity={1-ease(p,.82,.95)}/>{/if}
    {:else if step===13}{@render spoonfuls()}{/if}
    {#if simmer>0}{@render bubbles(p,0,1,48,9,simmer)}{/if}
    {#if reach>0}
      {@const a=turn*2*Math.PI}
      <g opacity={reach}><WoodenSpoon x={35*Math.cos(a)} y={8.5*Math.sin(a)-33*(1-reach)} angle={26+19*Math.cos(a)}/></g>
    {/if}
    {#if step>=7}<g opacity={step===11?.7-.45*melt:step===13?.21:.65}>{@render steam(-11,-17,p)}</g>{/if}
  </g>
</g>
{#if step===7}{@render clock(247,46,'30 min',thick)}{:else if step===10 && p>.61}<g opacity={ease(p,.61,.72)}>{@render clock(247,46,'5 min',ease(p,.66,.99))}</g>{/if}
