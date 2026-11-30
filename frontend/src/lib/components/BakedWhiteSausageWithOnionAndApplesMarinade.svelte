<svelte:options namespace="svg" />

<script lang="ts">
  import { bowl, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { sites } from './MejadraKitchen.svelte';
  let {progress:p}:{progress:number}=$props();
  const ingredients=[
    {color:'#d2a73f',x:-29,y:0}, // mustard
    {color:'#d99138',x:-9,y:3}, // honey
    {color:'#e3c36a',x:0,y:0}, // oil
    {color:'#778349',x:10,y:-2}, // marjoram
    {color:'#bc5b37',x:25,y:2}, // paprika
    {color:'#fff1d2',x:-2,y:-5}, // salt
  ];
  const grains=sites(15);
  const time=$derived(part(p,.01,.675)*6);
  const adding=$derived(Math.min(5,Math.floor(time)));
  const phase=$derived(time-adding);
  const stir=$derived(part(p,.70,.965));
  const turn=$derived(stir*Math.PI*5);
</script>

{#snippet ingredient(i:number)}
  {#if i<2}
    <path d="M-12 1 Q-16 -2 -10 -4 Q-4 -5 -4 -8 Q1 -6 4 -5 Q16 -5 14 1 Q10 6 -1 5 Q-11 5 -12 1Z" fill={ingredients[i].color} stroke={i?'#ad6a30':'#ae8438'} stroke-width="1.2" />
    <path d="M-9 .5 Q-3 -3 4 -2" fill="none" stroke={i?'#ffe098':'#f8d779'} stroke-width="1.7" />
  {:else if i>=3}
    {#each grains as bit (bit.i)}
      <g transform="translate({bit.x*12} {bit.y*(i===3?5:3.4)-1}) rotate({bit.angle})">
        {#if i===3}<path d="M-2.8 1 Q-2 -2 2.8 -1.3 Q1 1.8 -2.8 1Z" fill={bit.i%2?'#697943':'#94a35c'} stroke="#5d673e" stroke-width=".65" />
        {:else if i===4}<ellipse rx="3" ry="1.7" fill={bit.i%2?'#b75030':'#ce6840'} stroke="none" />
        {:else}<path d="M0 -1.7 L1.6 0 L0 1.5 L-1.6 0Z" fill="#fff8e4" stroke="#c6b89a" stroke-width=".55" />{/if}
      </g>
    {/each}
  {/if}
{/snippet}

<g transform="translate(161 119) scale(1.13 1.04)">{@render bowl()}</g>
{#each ingredients as ing,i (ing)}
  {@const t=part(time-i)}
  {@const poured=ease(t,.27,.68)}
  {@const swirl=turn*(1-.055*i)}
  {@const x=ing.x*Math.cos(swirl)-ing.y*2*Math.sin(swirl)}
  {@const y=ing.y*Math.cos(swirl)+ing.x*.19*Math.sin(swirl)}
  {#if i===2}
    <ellipse cx="161" cy="119" rx={57*Math.sqrt(ease(t,.16,.68))} ry={10*Math.sqrt(ease(t,.16,.68))} fill={ing.color} fill-opacity=".72" stroke="none" />
  {:else if poured>0}
    <g transform="translate({161+x} {119+y}) scale({Math.sqrt(poured)*(1+stir*.7)} {Math.sqrt(poured)})" opacity={1-stir}>{@render ingredient(i)}</g>
  {/if}
{/each}
{#if p<.675}
  {@const ing=ingredients[adding]}
  {@const approach=ease(phase,.015,.25)-ease(phase,.77,.99)}
  {@const dump=ease(phase,.27,.58)}
  {@const sx=161+ing.x}
  {@const sy=69-45*(1-approach)}
  {#if adding===2}<g transform="translate(2 -1)">{@render oilBottle(phase*.30)}</g>
  {:else}
    <g transform="translate({sx} {sy}) rotate({-17+65*dump}) scale({adding===3?1.05:.89})" opacity={approach}>
      {@render spoon()}
      <g transform="scale({1-.72*dump} {1-dump})">{@render ingredient(adding)}</g>
    </g>
    {#if phase>.26 && phase<.71}
      {@const fall=part(phase,.26,.71)}
      {#if adding===1}
        <path d="M{sx} {sy+2} Q{sx+6} {sy+17} {sx+2} {mix(sy+3,119+ing.y,ease(fall,.01,.40))}" fill="none" stroke="#de9b44" stroke-width={3.2*Math.sin(Math.PI*fall)} />
      {:else if adding===0}
        <g transform="translate({sx} {mix(sy,119+ing.y,fall*fall)}) scale(.67 {1-.23*fall})" opacity={Math.sin(Math.PI*fall)}>{@render ingredient(0)}</g>
      {:else}
        {#each grains as g (g.i)}
          {@const d=part(fall,g.i*.018,.62+g.i*.018)}
          {#if d>0 && d<1}<ellipse cx={sx+g.x*(4+9*d)} cy={mix(sy,119+ing.y+g.y*3,d*d)} rx={adding===3?2.1:1.45} ry="1" fill={ing.color} stroke="none" />{/if}
        {/each}
      {/if}
    {/if}
  {/if}
{/if}
{#if stir>0}
  <ellipse cx="161" cy="119" rx={mix(43,69,stir)} ry={mix(8,13,stir)} fill="#c4934e" opacity={stir} stroke="none" />
  <g transform="translate(161 119)" opacity={stir}>
    <path d="M-51 -1 Q-28 -10 -6 -6 M14 6 Q35 5 53 -.5" fill="none" stroke="#e9b969" stroke-width="2.2" />
    {#each grains as g (g.i)}<path d="M-1.6 .8 l3.2 -1.6" transform="translate({50*g.x} {9*g.y}) rotate({g.angle+turn*12})" stroke={g.i%3?'#798147':'#9e5632'} fill="none" stroke-width="1.65" />{/each}
  </g>
{/if}
{#if p>.66 && p<1}
  {@const contact=ease(p,.66,.72)-ease(p,.946,1)}
  <g transform="translate({161+41*Math.sin(turn)} {118-7*Math.cos(turn)-31*(1-contact)}) rotate({-9+13*Math.sin(turn)}) scale(.88)" opacity={Math.min(1,contact*4)}>{@render spoon()}</g>
{/if}
