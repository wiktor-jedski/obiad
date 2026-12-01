<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { pod } from './SmokedHaddockKedgereeFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const pods=[80,153,216];
  const sides=[-1,1];
</script>

{#snippet splitPods()}
  {@const t=3*part(p,.035,.94)}
  {@const n=Math.min(2,Math.floor(t))}
  {@const f=t-n}
  {@render board()}
  {#each pods as x,i (x)}<g transform="translate({x} 122) scale(1.47)">{@render pod(ease(t-i,.55,.79))}</g>{/each}
  {#if p<1}
    {@const cut=ease(f,.16,.56)}
    {@const travel=ease(f,.72,1)}
    {@const x=mix(pods[n]+21-42*cut,pods[Math.min(n+1,2)]+21,travel)}
    {@const y=122-21*(1-ease(f,0,.16))-24*ease(f,.64,.82)+3*travel}
    <g opacity={1-ease(p,.94,1)}><ChefKnife transform="translate({x} {y}) rotate(-24) scale(.64) translate(48 22)"/></g>
  {/if}
{/snippet}
{#snippet lemon()}
  <path d="M-38 -2 Q-34 -3 -32 -8 Q-20 -21 1 -21 Q22 -21 32 -9 L36 -4 Q45 -2 39 3 L33 6 Q20 21 0 20 Q-21 21 -31 9 L-37 5 Q-42 4 -38 -2Z" fill="#edc74b" stroke="#aa8c35" stroke-width="1.7"/>
  <path d="M-26 -9 Q-16 -18 -3 -17 m4 .3 5 .4" fill="none" stroke="#fff19b" stroke-width="2.7"/><path d="m14 12 1 .1m5 -2 1 .1m-4 -3 1 .1" stroke="#c2a43f" stroke-width="1.9"/>
{/snippet}
{#snippet face()}
  <path d="M-40 0Q-25 -18 -5 -18Q17 -21 32 -8L40 0Q29 14 9 17Q-14 21 -32 8Z" fill="#ecc246" stroke="#a88b39" stroke-width="1.35"/>
  <path d="M-35 0Q-16 -21 19 -12Q28 -9 35 0Q17 16 -8 13Q-26 10 -35 0Z" fill="#f5d975" stroke="#fff3ba" stroke-width="2.4"/>
  <path d="M-34 0Q-3 -2 34 0 M-25 -7l9 6 -8 7 m12 -18 7 11 -7 11 m17 -24 1 13 1 12 m13 -22 -6 11 8 7" fill="none" stroke="#fff3bd" stroke-width="1.5"/>
{/snippet}
{#snippet wedges()}
  {@const half=ease(p,.24,.42)}
  {@render board()}
  {#each sides as side,i (side)}
    {@const away=ease(p,i?.84:.59,i?.96:.71)}
    <g transform="translate({160+side*58*half} {121+side*2*half})">
      <clipPath id="{id}-outer{i}"><rect x="-43" y={side<0?-25:0} width="86" height="25"/></clipPath>
      {#if half<1}<g transform="scale(1 {1-half})" clip-path="url(#{id}-outer{i})">{@render lemon()}</g>{/if}
      {#if half>0}<g transform="scale(1 {half})">
        {#each sides as q (q)}
          <clipPath id="{id}-wedge{i}-{q}"><rect x="-42" y={q<0?-22:0} width="84" height="22"/></clipPath>
          <g transform="translate({q*5*away} {q*9*away}) rotate({q*7*away})">
            <g clip-path="url(#{id}-wedge{i}-{q})">{@render face()}</g>
            {#if away>0}<path d="M-40 0Q-17 -1 0 {-6*q*away}Q20 -1 40 0Q17 2 0 {2*q*away}Q-17 1 -40 0Z" fill="#f6e5a0" stroke="#c9aa4c" stroke-width="1.1"/>{/if}
          </g>
        {/each}
      </g>{/if}
    </g>
  {/each}
  {#each [[.035,.24,160,121],[.427,.59,102,119],[.687,.84,218,123]] as pass (pass)}
    {#if p>=pass[0]-.035 && p<pass[1]+.075}
      {@const cut=ease(p,pass[0],pass[1])}
      {@const raised=1-ease(p,pass[0]-.035,pass[0])+ease(p,pass[1]+.012,pass[1]+.07)}
      {@const direction=pass[2]>200?-1:1}
      <g opacity={1-ease(p,pass[1]+.026,pass[1]+.075)}><ChefKnife transform="translate({pass[2]+direction*(38-77*cut)} {pass[3]-20*raised}) scale({direction} 1) rotate(-18) scale(.66) translate(48 22)"/></g>
    {/if}
  {/each}
{/snippet}

{#if step===2}{@render splitPods()}{:else if step===22}{@render wedges()}{/if}
