<svelte:options namespace="svg" />
<script lang="ts">
  import { spoon, bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { coconut, fish, juice, paste } from './TomKhaGaiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  type Season='paste'|'sugar'|'fish'|'lime';
  const seasonings:Season[]=['sugar','fish','fish','fish','lime','lime','lime'];
  const sources:Season[]=['sugar','fish','lime'];
  const colors={paste:'#d8ba91',sugar:'#fff8df',fish,lime:juice};
  const xs={paste:86,sugar:57,fish:124,lime:193};
  const total=$derived(step===9?2:step===12?7:1);
  const run=$derived(total*(step===9?part(p,0,.26):step===12?part(p,.015,.78):part(p,.52,.9)));
  const n=$derived(Math.min(total-1,Math.floor(run)));
  const f=$derived(run-n);
  const kind=$derived(step===9?'paste':step===13?'lime':seasonings[n]);
  const show=$derived(step===9?1-ease(p,.25,.3):step===12?1-ease(p,.76,.83):ease(p,.42,.52)-ease(p,.90,.98));
</script>

{#snippet source(k:Season)}
  <g transform="translate({xs[k]} 60) scale(.43)">{@render bowl()}
    <ellipse rx="63" ry="13.5" fill={colors[k]} stroke="none"/>
    {#if k==='paste'}<g transform="scale(2.6 1.5)">{@render paste()}</g>
    {:else if k==='sugar'}<path d="M-48 1q8 -6 21 -10 8 -6 19 -8 12 -5 22 3l34 14q-45 12 -96 1Z" fill="#fff9e7" stroke="#d5ccb2"/><path d="m-23 -4 3 -2m7 -4 3 -1m16 0 3 2m4 6 3 -1m-28 1 4 -2" fill="none" stroke="#c6bba0" stroke-width="2"/>
    {:else if k==='lime'}<g transform="translate(0 26) scale(.63)">{@render limeHalf()}</g>
    {:else}<path d="M-24 26l9 -6 -1 5q16 -13 32 -.4l5 3q-16 12 -35 1l-9 5Z" fill="#e2ead7" stroke="#446e71" stroke-width="2"/><circle cx="11" cy="25.4" r="1.7" fill="#446e71" stroke="none"/>{/if}
  </g>
{/snippet}
{#if step===13 && p<.48}
  {@const dip=ease(p,.01,.11)}
  {@const fill=ease(p,.11,.16)}
  {@const lift=ease(p,.16,.37)}
  {@const exit=ease(p,.33,.475)}
  <g transform="translate({mix(148,90,lift)-44*exit} {112-36*(1-dip)-63*lift-22*exit}) rotate({-14*lift})" opacity={1-exit}>{@render spoon()}<ellipse rx={11*fill} ry={4.5*fill} transform="rotate(-20)" fill={coconut} stroke="none"/></g>
{/if}
{#if show>0}
  <g opacity={show}>
    {#if step===9}{@render source('paste')}
    {:else if step===12}{#each sources as k (k)}{@render source(k)}{/each}
    {:else}{@render source('fish')}{@render source('lime')}{/if}
    {#if step!==13 || p>=.52}
      {@const scoop=ease(f,.04,.16)}
      {@const across=ease(f,.20,.53)}
      {@const empty=ease(f,.56,.78)}
      {@const next=step===12?xs[seasonings[Math.min(6,n+1)]]:xs[kind]}
      {@const back=n<total-1?ease(f,.81,1):0}
      {@const x=mix(mix(xs[kind],159,across),next,back)}
      {@const y=mix(mix(46+14*scoop,82,across)-28*Math.sin(Math.PI*across),46,back)-19*Math.sin(Math.PI*back)}
      {@const ink=colors[kind]}
      <g transform="translate({x} {y}) rotate({-55*empty*(1-back)}) scale(.72)" opacity={1-(n===total-1?ease(f,.84,1):0)}>
        {@render spoon()}
        <g transform="scale({scoop*(1-empty)})">
          {#if kind==='paste'}{@render paste()}
          {:else if kind==='sugar'}<path d="M-12 0q1 -3 5 -4 3 -5 7 -5l12 6q-8 7 -24 3Z" fill={ink} stroke="#d6c6a9" stroke-width="1"/>
          {:else}<ellipse rx="11.5" ry="4.7" transform="rotate(-18)" fill={ink} stroke="none"/>{/if}
        </g>
      </g>
      {#if kind==='paste'}
        {@const drop=ease(f,.57,.79)}
        {#if drop>0 && drop<1}<g transform="translate({159-6*drop} {82+28*drop*drop}) scale(.72)">{@render paste()}</g>{/if}
      {:else if kind==='sugar'}
        {#each [0,1,2,3,4,5,6,7,8] as j (j)}
          {@const fall=part(f,.54+.016*j,.71+.016*j)}
          {#if fall>0 && fall<1}<circle cx={155+(j%3-1)*3*fall} cy={83+28*fall*fall} r="1.35" fill={ink} stroke="#baa98d" stroke-width=".45"/>{/if}
        {/each}
      {:else}{@render jet(f,.56,.72,155,83,151,110,ink,2.7)}{/if}
    {/if}
  </g>
{/if}
