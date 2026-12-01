<svelte:options namespace="svg" />
<script lang="ts">
  import type { Snippet } from 'svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { lid, bubbles } from './OssobucoFood.svelte';
  import { colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { bean } from './EasyWhiteBeanSoupFood.svelte';
  import { part, mix, ease } from './ZucchiniKitchen.svelte';
  import { coveredDish, stirrer, pulses, rotateX, rotateY } from './PorkCassouletFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
</script>

{#snippet rack(near:number,door:number,setting:string,timing:string,pot:Snippet,grill=0)}
  <g opacity={1-.86*near}>
    <KitchenOven heat={1} {setting} {timing} {door}>
      {#if grill>0}<path d="M83 77q8 -7 16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0" fill="none" stroke="#ff7945" stroke-width={2.2+grill} opacity={grill}/>{/if}
      {#if near===0}<g transform="translate(160 93) scale(.47)">{@render pot()}</g>{/if}
    </KitchenOven>
  </g>
  {#if near>0}<g transform="translate({160-2*near} {93+22*near-8*Math.sin(near*Math.PI)}) scale({.47+.53*near})">{@render pot()}</g>{/if}
{/snippet}

{#snippet firstBake()}
  {@const load=ease(p,.16,.28)}
  {@const open=ease(p,.49,.56)}
  {@const pull=ease(p,.56,.63)-ease(p,.81,.87)}
  {@const near=1-load+pull}
  {@const door=1-ease(p,.28,.37)+open-ease(p,.88,.95)}
  {@const cover=ease(p,.02,.15)-ease(p,.595,.65)+ease(p,.765,.81)}
  {@const stir=part(p,.648,.77)}
  {@const a=2*Math.PI*ease(stir,.12,.87)}
  {#snippet pot()}
    {@render coveredDish(.13+.29*ease(p,.37,.96),false,a,cover)}
    {#if cover<1}<g opacity={.55*(1-cover)}>{@render steam(-31,-16,p)}</g>{/if}
    {@render stirrer(stir,2*Math.PI)}
  {/snippet}
  {@render rack(near,door,'140°C','1 h',pot)}
{/snippet}

{#snippet uncoveredBake()}
  {@const near=ease(p,.105,.23)-ease(p,.37,.45)+.82*(ease(p,.649,.71)-ease(p,.824,.881))}
  {@const door=ease(p,.015,.103)-ease(p,.455,.54)+ease(p,.584,.643)-ease(p,.885,.947)}
  {@const remove=ease(p,.196,.338)}
  {@const stir=part(p,.71,.83)}
  {@const a=2*Math.PI*ease(stir,.12,.87)}
  {#snippet pot()}
    {@render coveredDish(.42+.23*ease(p,.49,.95),false,a)}
    {#if remove<1}<g transform="translate({79*remove} {-59*remove}) rotate({-24*remove}) scale(.85 .80)" opacity={1-ease(remove,.72,1)}>{@render lid()}</g>{/if}
    {#if remove>0}<g opacity={.68*remove}>{@render steam(-24,-17,p)}{@render bubbles(p,0,0,73,14,.32)}</g>{/if}
    {@render stirrer(stir,2*Math.PI)}
  {/snippet}
  {@render rack(near,door,'140°C','30 min',pot)}
{/snippet}

{#snippet lastBake()}
  {@const near=ease(p,.08,.17)-ease(p,.48,.56)+.83*(ease(p,.721,.766)-ease(p,.862,.917))}
  {@const door=ease(p,.015,.077)-ease(p,.56,.615)+ease(p,.665,.72)-ease(p,.922,.977)}
  {@const pour=part(p,.178,.378)}
  {@const stir=part(p,.35,.486)}
  {@const again=part(p,.763,.866)}
  {@const a=2*Math.PI*(ease(stir,.12,.87)+ease(again,.12,.87))}
  {@const tilt=.70*(ease(pour,.05,.22)-ease(pour,.78,.96))}
  {@const lip=-20}
  {#snippet pot()}
    {@render coveredDish(.65+.2*ease(p,.58,.97),false,a)}
    {#if p>=.156}
      <g opacity={ease(p,.156,.178)}>
        {#if pour<1}<g transform="translate({lip-64*ease(pour,.80,1)} {-48-28*ease(pour,.8,1)}) rotate({tilt*180/Math.PI}) scale(.50) translate(-60 0)" opacity={1-ease(pour,.84,1)}>{@render colander()}</g>{/if}
        {#each pulses as s (s.i)}
          {@const at=.21+.39*s.i/(pulses.length-1)}
          {@const slide=1-ease(pour,at-.14,at)}
          {@const fall=part(pour,at,at+.18)}
          {@const dx=(-29+24*s.x)*slide}
          {@const dy=4.8*s.y*slide}
          <g transform="translate({mix(lip+rotateX(dx,dy,tilt),72*rotateX(s.x,s.y,a+.83),fall)} {mix(-48+rotateY(dx,dy,tilt),14*rotateY(s.x,s.y,a+.83),fall*fall)}) rotate({s.angle}) scale({.53+.29*fall} {.49+.24*fall})">{@render bean(s.i)}</g>
        {/each}
      </g>
    {/if}
    {@render stirrer(stir,2*Math.PI)}{@render stirrer(again,2*Math.PI)}
    <g opacity=".55">{@render steam(20,-17,p)}</g>
  {/snippet}
  {@render rack(near,door,'140°C','30 min',pot)}
{/snippet}

{#snippet switchGrill()}
  {@const door=ease(p,.04,.22)-ease(p,.71,.83)}
  {@const out=ease(p,.25,.63)}
  {@const grill=ease(p,.68,.95)}
  <KitchenOven heat={1-.59*grill} setting={grill>.15?'GRILL':'140°C'} {door}>
    <path d="M83 77q8 -7 16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0" fill="none" stroke="#ff7945" stroke-width="3.5" opacity={grill}/>
    {#if out===0}<g transform="translate(160 93) scale(.47)">{@render coveredDish(.85,true)}</g>{/if}
  </KitchenOven>
  {#if out>0}<g transform="translate({160-47*out} {93+51*out-12*Math.sin(Math.PI*out)}) scale({.47+.28*out})">{@render coveredDish(.85,true)}<g opacity={out}>{@render steam(16,-17,p)}</g></g>{/if}
{/snippet}

{#snippet gratinate()}
  {@const near=1-ease(p,.055,.27)+ease(p,.81,.96)}
  {@const door=1-ease(p,.274,.38)+ease(p,.68,.79)}
  {@const gold=ease(p,.37,.76)}
  {#snippet pot()}
    {@render coveredDish(.85+.10*gold,true,0,0,true,gold)}
    {#if gold>0}<g opacity={.53*gold}>{@render steam(18,-16,p)}</g>{/if}
  {/snippet}
  {@render rack(near,door,'GRILL','5–10 min',pot,1)}
{/snippet}

{#if step===12}{@render firstBake()}{:else if step===13}{@render uncoveredBake()}{:else if step===15}{@render lastBake()}{:else if step===16}{@render switchGrill()}{:else if step===19}{@render gratinate()}{/if}
