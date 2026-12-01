<svelte:options namespace="svg" />

<script lang="ts">
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { beat, cupPour } from './PancakeBatter.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { egg } from './MacaroniPieFood.svelte';

  let {step, progress:p}: {step:number;progress:number}=$props();
  const grains=sites(15);
  const spices=[
    {kind:'onion',x:38,to:117,color:'#ead7b0',edge:'#bb9f75',bowl:true},
    {kind:'mustard',x:98,to:131,color:'#dca632',edge:'#a47f30',bowl:false},
    {kind:'pepper',x:150,to:157,color:'#cebf99',edge:'#a29981',bowl:false},
    {kind:'salt',x:215,to:180,color:'#fff9e7',edge:'#c4bfa8',bowl:true},
    {kind:'cayenne',x:266,to:193,color:'#bf5934',edge:'#944e34',bowl:false}
  ];
  type Spice=typeof spices[number];
  const milk = $derived(step===9?ease(p,.081,.23):0);
  const whisk = $derived(step===8?part(p,.035,.965):part(p,.18,.99));
  const beaten = $derived(step===8?ease(whisk,.135,.78):1);
</script>

{#snippet mustard()}
  <path d="M-7 1 Q-7 -1 -4 -2 Q-4 -5 0 -7 Q-1 -4 3 -3 Q8 -3 8 .5 Q6 3.8 1 4 Q-4 4.5 -7 1Z" fill="#dba32e" stroke="#9f772a" stroke-width=".9" />
  <path d="M-3 -1 q2 -2 4 -1" fill="none" stroke="#f8d45e" stroke-width="1.05" />
{/snippet}
{#snippet spiceDish(s:Spice,i:number)}
  {@const at=.292+i*.112}
  {@const appear=ease(p,.215,.297)}
  {@const aim=ease(p,at-.025,at+.035)}
  {@const tilt=ease(p,at+.01,at+.065)}
  {@const away=ease(p,at+.099,at+.157)}
  {@const direction=s.x<s.to?1:-1}
  {@const sx=mix(s.x,s.to-direction*8,aim)-direction*away*54}
  {@const sy=mix(59,76,aim)-33*(1-appear)-31*away}
  {@const scale=s.bowl?.32:.60}
  {@const radius=s.bowl?71:12}
  {@const lipX=sx+direction*scale*radius}
  {@const startY=sy}
  {#if appear>0 && away<1}
    <g transform="translate({lipX} {startY}) rotate({direction*47*tilt}) scale({scale}) translate({-direction*radius} 0)" opacity={appear*(1-away)}>
      {#if s.bowl}{@render bowl()}{:else}{@render spoon()}{/if}
      {#if s.kind==='mustard'}
        <g transform="translate({direction*9*tilt} -2) scale({1.15*(1-ease(p,at+.048,at+.069))})">{@render mustard()}</g>
      {:else}
        <g transform="translate({direction*radius*tilt} 0) scale({s.bowl?3:1})" opacity={1-ease(p,at+.032,at+.087)}>
          <path d="M-11 0 Q-9 -4 -6 -4 Q-4 -7 0 -7 Q3 -6 6 -4 Q10 -4 12 0 Q6 3 -2 3 Q-8 3 -11 0Z" fill={s.color} stroke={s.edge} stroke-width=".85" />
          {#each grains as g (g.i)}<circle cx={g.x*8} cy={g.y*2-1.6} r={s.kind==='salt'?.81:.59} fill={s.edge} stroke="none" />{/each}
        </g>
      {/if}
    </g>
  {/if}
  {#if s.kind==='mustard'}
    {@const f=part(p,at+.058,at+.115)}
    {@const dissolved=ease(p,at+.118,at+.244)}
    {#if f>0 && dissolved<1}<g transform="translate({mix(lipX,s.to,f)+dissolved*13} {mix(startY,134,f*f)}) scale({.78*(1-dissolved)})">{@render mustard()}</g>{/if}
  {:else}
    {#each grains as g (g.i)}
      {@const release=at+.041+.045*g.i/14}
      {@const f=part(p,release,release+.07)}
      {@const spread=ease(p,release+.07,release+.145)}
      {#if f>0 && spread<1}
        <g transform="translate({mix(lipX+g.x*2,s.to+g.x*(9+14*spread),f)} {mix(startY,134+g.y*(3+3*spread),f*f)}) rotate({g.angle})" opacity={1-spread}>
          <path d={s.kind==='salt'?'m-1.5 .2 1.4 -1.5 1.5 .4 -.2 1.5 -1.5 .4Z':'M-1.5 0 q.8 -1.5 1.6 -1.1 q1 -.1 1.2 1.5 q-.9 .9 -2.8 -.4Z'} fill={s.color} stroke={s.edge} stroke-width=".45" />
        </g>
      {/if}
    {/each}
  {/if}
{/snippet}

<g transform="translate(153 135) scale(1.14 1.02)">
  {@render bowl()}{@render egg(beaten,milk,step===9?ease(p,.59,.94):0)}
  {#if whisk>0 && whisk<.94}
    {@const swirl=Math.sin(Math.PI*whisk)}
    <path d="M-42 -.2 C-28 -8 12 -9 26 -4 C41 2 11 7 -14 5 Q-32 4 -13 .8" transform="translate({4*Math.sin(whisk*24)} 0)" fill="none" stroke={step===8?'#efbd58':'#fff4cd'} stroke-width="1.9" opacity={swirl} />
  {/if}
</g>
{#if step===9}
  {@const t=part(p,.018,.30)}
  {#if t<1}{@render cupPour(t,125,133,'#fffae7',1,59)}{/if}
  {#if milk>0 && p<.48}<path d="M119 133 q4 -4 11 -3 q11 4 25 3 q15 1 14 4 q-4 4 -15 3 q-12 0 -16 -3 q-11 -3 -20 -1Z" fill="#fff7de" stroke="none" opacity={milk*(1-ease(p,.23,.47))} />{/if}
  {#each spices as s,i (s.kind)}{@render spiceDish(s,i)}{/each}
{/if}
{@render beat(153,134,whisk)}
