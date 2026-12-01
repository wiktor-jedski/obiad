<svelte:options namespace="svg" />
<script lang="ts">
  import { spoon, bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { tippedBowl } from './EggDropBroth.svelte';
  import { garnish } from './PotatoSaladFood.svelte';
  import { zest } from './ChickenQuinoaGreekSaladFood.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { shreds } from './BeetrootLatkesFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  let {progress:p}:{progress:number}=$props();
  const ingredients=[{kind:'garlic',x:129,start:.12},{kind:'zest',x:175,start:.20},{kind:'flour',x:147,start:.30},{kind:'caraway',x:193,start:.39},{kind:'cumin',x:118,start:.47}];
  const grains=sites(15);
  const stirred=$derived(ease(p,.62,.92));
  const phase=$derived(part(p,.62,.92)*Math.PI*5);
</script>

{#snippet grain(kind:string,i:number)}
  {#if kind==='garlic'}<g transform="scale(.48)">{@render garnish(0)}</g>
  {:else if kind==='zest'}{@render zest(i)}
  {:else if kind==='caraway'}<path d="M-2.7 .9q1 -3 4.7 -2.1Q1.5 1 -2.7 .9Z" fill="#71503b" stroke="#50382c" stroke-width=".6"/><path d="M-1.6 .35l2.4 -1.1" stroke="#c09160" stroke-width=".6"/>
  {:else}<ellipse rx={i%3?2.3:3} ry={i%3?1.4:2.1} fill={kind==='flour'?'#fbf0d7':'#bd843b'} stroke="none"/>{/if}
{/snippet}

<g transform="translate(160 144) scale(1.08 .89)">{@render bowl()}</g>
<g transform="translate(160 144)">
  <ellipse cx="9" cy="-2" rx={57*ease(p,.04,.16)} ry={11*ease(p,.04,.16)} fill="#dfaa45" opacity={1-stirred} stroke="none"/>
  {@render shreds(1,stirred,ease(p,.045,.18))}
</g>
{#if p<.21}{@render tippedBowl(part(p,0,.21),208,62,171,140,'#edbc4f')}{/if}
{#each ingredients as ing (ing.kind)}
  {@const t=part(p,ing.start,ing.start+.157)}
  {@const reach=ease(t,0,.19)}
  {@const tip=ease(t,.20,.63)}
  {@const exit=ease(t,.68,1)}
  {@const sx=ing.x+10+24*(1-reach)+19*exit}
  {@const sy=80+15*reach-31*exit}
  {@const powder=ing.kind==='flour'||ing.kind==='cumin'}
  {#if t>0 && t<1}
    <g transform="translate({sx} {sy}) rotate({-44*tip}) scale(.94)" opacity={reach-exit}>{@render spoon()}
      {#if powder}<path d="M-13 3q4 -10 14 -11q8 1 11 4Q4 1 -13 3Z" fill={ing.kind==='flour'?'#fff5dc':'#c89149'} stroke={ing.kind==='flour'?'#d1c5a5':'#967143'} stroke-width="1" opacity={1-tip}/>{/if}
      {#each grains as g (g.i)}
        {#if t<.24+.20*g.i/15}<g transform="translate({9*g.x} {-3+3*g.y}) rotate({g.angle-18})">{@render grain(ing.kind,g.i)}</g>{/if}
      {/each}
    </g>
  {/if}
  {#each grains as g (g.i)}
    {@const at=.24+.20*g.i/15}
    {@const fall=part(t,at,at+.24)}
    {#if fall>0}
      {@const x=mix(ing.x+10+6*g.x,ing.x+9*g.x,fall)}
      {@const y=mix(94+2*g.y,139+4*g.y,fall*fall)}
      <g transform="translate({mix(x,160+55*g.x,stirred)} {mix(y,140+10*g.y,stirred)}) rotate({g.angle+26*stirred})" opacity={1-stirred*(powder?1:ing.kind==='zest'?.45:.27)}>{@render grain(ing.kind,g.i)}</g>
    {/if}
  {/each}
{/each}
{#if p>.58 && p<.98}
  {@const dip=ease(p,.58,.635)-ease(p,.916,.98)}
  <g opacity={Math.min(1,dip*3)}><WoodenSpoon x={161+32*Math.sin(phase)} y={102+38*dip+4*dip*Math.cos(phase)} angle={24+15*Math.sin(phase)}/></g>
{/if}
