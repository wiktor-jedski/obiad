<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { cupPour, bubbles, lid } from './OssobucoFood.svelte';
  import { steam } from './BreadOmeletteFood.svelte';
  import { timer } from './PadThai.svelte';
  import { panBed, vegetable, vegetables, seasoning } from './FennelDauphinoiseFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const start=[.11,.40,.66];
  const duration=[.18,.16,.17];
  const counts=[10,9,15];
  function source(kind:number,i:number){
    if(kind===0)return [80+(i%5)*15,37+Math.floor(i/5)*7];
    if(kind===1)return [169+(i%5)*14,39+Math.floor(i/5)*7];
    return [144+(i%5)*4,54+Math.floor(i/5)*2.8];
  }
  const shakerX=(t:number)=>96+105*t;
  const panY=7;
</script>

{#snippet fillPan()}
  {@const retreat=ease(p,.91,1)}
  {@const current=p<.37?0:p<.635?1:2}
  {@const swish=part(p,start[current]-.04,start[current]+duration[current]+.03)}
  {@const from=source(current,0)}
  {@const to=source(current,counts[current]-1)}
  {#if retreat<1}<g transform="translate({155-24*retreat} {44-16*retreat}) scale(.70 .43) translate(-160 -120)" opacity={1-retreat}>{@render board()}</g>{/if}
  <g transform="translate(0 {panY})"><Skillet/></g>
  {#each vegetables as v (v)}
    {@const s=source(v.kind,v.i)}
    {@const drop=start[v.kind]+duration[v.kind]*v.i/(counts[v.kind]-1)}
    {@const a=ease(p,drop,drop+.08)}
    <g transform="translate({mix(s[0],146+v.x,a)} {mix(s[1],120+panY+v.y,a*a)-3*Math.sin(Math.PI*a)}) rotate({mix(v.kind===2?v.a:-45,v.a*.48,a)}) scale({mix(v.kind===2?.66:.59,v.kind===0?.97:v.kind===1?.74:.81,a)})">
      {@render vegetable(v.kind)}
    </g>
  {/each}
  {#if p<.91}
    {@const lift=Math.sin(Math.PI*swish)}
    {@const appear=ease(p,start[current]-.083,start[current]-.04)-ease(p,start[current]+duration[current]+.036,start[current]+duration[current]+.079)}
    <g opacity={appear}><WoodenSpoon x={mix(from[0]-7,to[0]+3,swish)} y={mix(from[1]-3,to[1]+13,swish)-3*lift} angle={-72+6*swish}/></g>
  {/if}
{/snippet}

{#snippet dairy()}
  {@const milk=part(p,.035,.444)}
  {@const cream=part(p,.50,.925)}
  <g transform="translate(0 {panY})"><Skillet/><g transform="translate(146 120)">{@render panBed(part(milk,.22,.79),part(cream,.22,.79),0)}</g></g>
  {#if p<.49}<g opacity={1-ease(p,.44,.49)}>{@render cupPour(milk,114,64,125,124,'#fffae9',.60,.91)}</g>{/if}
  {#if p>.455 && p<.99}<g opacity={ease(p,.455,.50)-ease(p,.925,.99)}>{@render cupPour(cream,172,62,167,122,'#f4dfb2',.80,.96)}</g>{/if}
{/snippet}

{#snippet season()}
  {@const salt=part(p,.064,.43)}
  {@const pepper=part(p,.53,.90)}
  {@const landed=(part(salt,.25,.97)+part(pepper,.25,.97))/2}
  <g transform="translate(0 {panY})"><Skillet/><g transform="translate(146 120)">{@render panBed(1,1,landed)}</g></g>
  {#each seasoning as s (s.i)}
    {@const black=s.i>=18}
    {@const k=s.i%18}
    {@const t=black?pepper:salt}
    {@const release=.09+k*.72/18}
    {@const f=part(t,release,release+.16)}
    {@const x=shakerX(release)+5*Math.sin(release*7*Math.PI)}
    {#if f>0 && f<1}<circle cx={mix(x,146+s.x*80,f)} cy={mix(64+3*Math.sin(release*9*Math.PI),120+panY+24*s.y,f*f)} r="1.6" fill={black?'#675341':'#fff8dd'} stroke={black?'none':'#d0baa0'} stroke-width=".65"/>{/if}
  {/each}
  {#if p<.478}<g opacity={1-ease(p,.435,.478)}>{@render shaker(shakerX(salt),false,salt)}</g>
  {:else if p<.97}<g opacity={ease(p,.478,.525)-ease(p,.90,.97)}>{@render shaker(shakerX(pepper),true,pepper)}</g>{/if}
{/snippet}

{#snippet simmer()}
  {@const time=part(p,.16,.88)}
  {@const settle=ease(p,.035,.17)}
  {@const lift=1-settle+ease(p,.39,.45)-ease(p,.59,.65)+ease(p,.89,.97)}
  {@const stir=part(p,.46,.575)}
  {@const spoon=ease(p,.43,.465)-ease(p,.575,.605)}
  {@const heat=ease(p,.08,.23)}
  {@const angle=stir*2*Math.PI}
  {@render burner(146,174,.65*heat)}
  <g transform="translate(0 {panY})">
    <Skillet/>
    <g transform="translate(146 120)">{@render panBed(1,1,1,angle)}</g>
    {@render bubbles(p,146,120,85,24,heat*.85)}
  </g>
  {#if heat>0}<g transform="translate(153 99)" opacity={heat*(.15+.68*lift)}>{@render steam(time)}</g>{/if}
  {#if p<.975}<g transform="translate({146-22*lift} {125-63*lift}) rotate({-8*lift}) scale({1.01-.18*lift} {1.53-.51*lift})" opacity={1-ease(p,.94,.975)}>{@render lid()}</g>{/if}
  {#if spoon>0}<g opacity={spoon}><WoodenSpoon x={150+43*Math.cos(angle)} y={125+13*Math.sin(angle)-30*(1-spoon)} angle={33+17*Math.sin(angle)}/></g>{/if}
  <g transform="translate(225 2) scale(.93)">{@render timer('10 min',time)}</g>
{/snippet}

{#if step===5}{@render fillPan()}
{:else if step===6}{@render dairy()}
{:else if step===7}{@render season()}
{:else if step===8}{@render simmer()}{/if}
