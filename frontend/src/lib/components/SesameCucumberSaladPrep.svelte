<svelte:options namespace="svg" />

<script lang="ts">
  import type { Snippet } from 'svelte';
  import ChefKnife from './ChefKnife.svelte';
  import { board, bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { cucumber } from './FalafelPitaFood.svelte';
  import { half, quarter, pulp } from './SesameCucumberSaladFood.svelte';

  let {step, progress:p}: {step:number; progress:number} = $props();
  const id = $props.id();
  const columns = [96,222];
  const strips = [-10.7,-5.7,-.7,4.3,9.3];
  const sides = [-1,1];
  const cuts = Array.from({length:11}, (_,i)=> -41 + 82*(i+1)/11);
  const fleshOutline = 'M-37 -11 Q-43 -6 -39 7 Q-37 13 -28 13 L32 10 Q41 9 40 0 Q40 -10 32 -12 Q0 -15 -37 -11Z';
</script>

{#snippet peel()}
  {@const t = part(p,.03,.94)*10}
  <defs><clipPath id="{id}-skin"><path d={fleshOutline}/></clipPath></defs>
  {#each columns as x,c (x)}
    {@const local = Math.min(5,Math.max(0,t-c*5))}
    {@const n = Math.min(4,Math.floor(local))}
    {@const f = local-n}
    {@const returning = ease(f,.65,.99)}
    <g transform="translate({x} 122) scale(1.34 1.06)">
      {@render cucumber()}
      {#each strips as y,i (y)}
        {@const drag = ease(local,i+.055,i+.62)}
        {@const edge = mix(-42,42,drag)}
        {#if drag<1}
          <g clip-path="url(#{id}-skin)">
            <rect x={edge} y={i===0?-14:y-2.6} width={43-edge} height={i===4?8:i===0?5.9:5.2} fill={['#537a48','#58834e','#4c7a46','#608851','#567e46'][i]} stroke="none" />
            <path d="M{edge} {y} Q{(edge+38)/2} {y-1.6} 42 {y-.5}" stroke="#82a462" stroke-width=".8" fill="none"/>
          </g>
        {/if}
        {#if drag>0}
          {@const settle = ease(local,i+.62,i+.94)}
          <g transform="translate({mix(edge,31-i*2.7,settle)} {mix(y,22+i*2.8,settle)}) scale({drag} {drag})">
            <path d="M0 0 Q-8 -7 -16 -4 T-31 2 Q-38 0 -43 4 T-64 4" fill="none" stroke="#507641" stroke-width="3.4"/>
            <path d="M0 -.6 Q-9 -6 -16 -4 T-31 1.4 Q-38 -.6 -43 3.4 T-64 3.4" fill="none" stroke="#86a860" stroke-width="1.3"/>
          </g>
        {/if}
      {/each}
      {#if t>=c*5 && (t<(c+1)*5 || c===1)}
        {@const drag = ease(f,.055,.62)}
        {@const lift = Math.sin(Math.PI*returning)}
        <g transform="translate({mix(-41,40,drag*(1-returning))} {strips[n]+(n<4?5*returning:0)-13*lift-22*ease(p,.94,1)}) rotate(-61) scale(.98) translate(-2 -3.4)" opacity={1-ease(p,.94,1)}>{@render peeler()}</g>
      {/if}
    </g>
  {/each}
{/snippet}

{#snippet spear()}{@render quarter()}{@render pulp()}{/snippet}

<!-- Only the length already traversed by the tip has a seam. The two clipped
     portions turn cut-face-up after the blade passes the far end. -->
{#snippet split(f:number, tag:string, before:Snippet, after:Snippet, radius:number, offset:number, reverse:boolean)}
  {@const travel=ease(f,.09,.65)}
  {@const edge=mix(43,-43,travel)}
  {@const open=ease(f,.65,.93)}
  {@const turn=ease(f,.71,.96)}
  <defs>
    <clipPath id="{id}-{tag}-intact"><rect x="-44" y="-15" width={44+edge} height="30" /></clipPath>
    <clipPath id="{id}-{tag}-cut"><rect x={edge} y="-15" width={44-edge} height="30" /></clipPath>
    {#each sides as s (s)}<clipPath id="{id}-{tag}-{s}"><rect x="-44" y={s<0?-15:0} width="88" height="15" /></clipPath>{/each}
  </defs>
  <g transform="scale({reverse?-1:1} 1)">
    {#if travel<1}<g clip-path="url(#{id}-{tag}-intact)">{@render before()}</g>{/if}
    {#if travel>0}
      {#each sides as s (s)}
        {#if turn<1}<g transform="translate(0 {s*(offset-radius/2)*open})" opacity={1-turn}>
          <g clip-path="url(#{id}-{tag}-cut)"><g clip-path="url(#{id}-{tag}-{s})">{@render before()}</g></g>
        </g>{/if}
        {#if turn>0}<g transform="translate(0 {s*(radius/2+(offset-radius/2)*open)})" opacity={turn}>{@render after()}</g>{/if}
      {/each}
      {#if open<1}<path d="M{Math.max(-39,edge)} 0 H39" stroke="#7c9b60" fill="none" stroke-width="1.1" opacity={1-open}/>{/if}
    {/if}
    {#if f<1}<g opacity={1-ease(f,.85,1)}><ChefKnife transform="translate({edge} {-16*(1-ease(f,.005,.09))-19*ease(f,.66,1)}) rotate(-22) scale(.52) translate(48 22)"/></g>{/if}
  </g>
{/snippet}

{#snippet longCuts()}
  {@const t=part(p,.035,.965)*6}
  {#each columns as x,c (x)}
    {@const local=Math.max(0,Math.min(3,t-c*3))}
    <g transform="translate({x} 122) scale(1.34 1.06)">
      {#if c===1 && t<3}{@render cucumber()}
      {:else if local<1}{@render split(local,`whole${c}`,cucumber,half,13,17,c===1)}
      {:else}
        {#each sides as s,j (s)}
          {@const f=local-1-j}
          <g transform="translate(0 {s*17})">
            {#if f<0}{@render half()}
            {:else if f<1}{@render split(f,`half${c}-${j}`,half,spear,9,8.4,c===1)}
            {:else}{#each sides as side (side)}<g transform="translate(0 {side*8.4})">{@render spear()}</g>{/each}{/if}
          </g>
        {/each}
      {/if}
    </g>
  {/each}
{/snippet}

{#snippet spoonful(fill:number)}
  {#if fill>0}<g transform="scale({Math.sqrt(fill)} {Math.sqrt(fill)})">
    <path d="M-10 -.3 Q-12 -4 -7.5 -5 Q-8 -8 -2.5 -7 Q1 -9 3.5 -7 Q10 -8 10.6 -3.7 Q13 -.4 7 1 Q-2 4 -8 2Z" fill="#d5e0a5" stroke="#adc285" stroke-width=".9" />
    {#each [-6,-2,2,6] as x,i (x)}<ellipse cx={x} cy={-2-i%2*2} rx="2.35" ry="1.3" transform="rotate({i*21-25} {x} -2)" fill="#fff4bc" stroke="#c2c391" stroke-width=".55"/>{/each}
  </g>{/if}
{/snippet}

{#snippet scrape()}
  {@const scoop=ease(p,.16,.61)}
  {@const carry=ease(p,.62,.80)}
  {@const drop=part(p,.8,.90)}
  {@const sx=mix(65+149*scoop,263,carry)}
  {@const sy=mix(119,88,carry)-24*(1-ease(p,.025,.16))-5*Math.sin(Math.PI*carry)}
  <g transform="translate(139 123) scale(2.04 2.45)">
    {@render quarter()}
    <clipPath id="{id}-seeds"><rect x={mix(-38,38,scoop)} y="-9" width="78" height="14"/></clipPath>
    <g clip-path="url(#{id}-seeds)">{@render pulp()}</g>
  </g>
  <g transform="translate(262 124) scale(.40 .45)">{@render bowl()}</g>
  {#if p<1}<g transform="translate({sx+32*ease(p,.9,1)} {sy-29*ease(p,.9,1)}) rotate({-17-40*ease(p,.77,.84)}) scale(.89)" opacity={1-ease(p,.9,1)}>{@render spoon()}</g>{/if}
  <g transform="translate({mix(sx,261,drop)} {mix(sy-1,122,drop*drop)}) rotate({-13+31*drop})">{@render spoonful(scoop)}</g>
{/snippet}

{#snippet crosscut()}
  {@const t=part(p,.035,.94)*10}
  {@const n=Math.min(9,Math.floor(t))}
  {@const f=t-n}
  {@const done=Math.min(10,Math.floor(t+.45))}
  {@const edge=done===0?-43:cuts[done-1]}
  {@const spread=n+ease(f,.55,.86)}
  <g transform="translate(173 123) scale(1.95 2.4)">
    {#if done<10}<clipPath id="{id}-uncut"><rect x={edge} y="-10" width={44-edge} height="22" /></clipPath><g clip-path="url(#{id}-uncut)">{@render quarter()}</g>{/if}
    {#each cuts as right,j (right)}
      {#if j<done || done===10}
        {@const left=j===0?-42:cuts[j-1]}
        {@const k=Math.min(j,9)}
        {@const freed=ease(t,k+.55,k+.86)}
        {@const dx=j===10?1.9*freed:-2.3*Math.max(0,spread-j)}
        <g transform="translate({dx} {(j%3-1)*.84*freed})">
          <clipPath id="{id}-bite{j}"><rect x={left} y="-10" width={right-left+(j===10?.7:0)} height="22" /></clipPath>
          <g clip-path="url(#{id}-bite{j})">{@render quarter()}</g>
          {#if j<10}<path d="M{right} -5.3 L{right} 1.65 Q{right-.4*freed} 5 {right-2.1*freed} 5.9 L{right-3.1*freed} 6.05 L{right-2.75*freed} .65 Q{right-1.4*freed} .7 {right-1.3*freed} -.8Z" fill="#deebb5" stroke="#93ac71" stroke-width=".55" />{/if}
        </g>
      {/if}
    {/each}
  </g>
  {#if p<1}
    {@const xx=173+1.95*mix(cuts[n],cuts[Math.min(n+1,9)],ease(f,.81,1))}
    {@const yy=mix(104,137,part(f,.08,.55))-33*ease(f,.61,.82)-19*ease(p,.94,1)}
    <g opacity={1-ease(p,.94,1)}><ChefKnife transform="translate({xx} {yy}) rotate(-106) scale(.73) translate(48 22)"/></g>
  {/if}
{/snippet}

{@render board()}
{#if step===1}{@render peel()}{:else if step===2}{@render longCuts()}{:else if step===3}{@render scrape()}{:else if step===4}{@render crosscut()}{/if}
