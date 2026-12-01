<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import PeelRoot from './KidneyBeanCurryPrep.svelte';
  import { board, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { peeledGinger } from './KidneyBeanCurryFood.svelte';
  import { peeledOnion } from './OnionPrep.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { shallot,shallotFace } from './ChickenParmentierFood.svelte';
  import { cucumberSlice } from './BulgarianGreenSaladPrep.svelte';
  import { gingerDisc } from './NasiLemakFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  type Food='cucumber'|'ginger'|'onion'|'garlic'|'shallot';
  const bulbs:{food:Food;x:number;y:number;s:number}[]=[
    {food:'onion',x:100,y:117,s:.77},
    ...[154,203,251].map(x=>({food:'garlic' as const,x,y:98,s:.46})),
    ...[154,203,251].map(x=>({food:'shallot' as const,x,y:143,s:.49})),
  ];
</script>

{#snippet intact(kind:Food)}
  {#if kind==='ginger'}{@render peeledGinger()}
  {:else if kind==='onion'}<g transform="translate(-148 -115)">{@render peeledOnion()}</g>
  {:else if kind==='garlic'}<g transform="scale(1.67 1.12) rotate(90) translate(0 4)">{@render whole('garlic')}</g>
  {:else if kind==='shallot'}<g transform="scale(1.64 1.75)">{@render shallot()}</g>
  {:else}<path d="M-40 1Q-41 -8 -34 -10Q-18 -14 12 -12L31 -11Q40 -11 40 -1Q41 8 32 10Q11 14 -16 12L-33 11Q-41 10 -40 1Z" fill="#507d49" stroke="#3f653c"/>
    <path d="M-33 -5Q-4 -11 32 -7 M-26 7Q-5 9 23 5" fill="none" stroke="#8eaf65" stroke-width="2"/>
    <path d="m-22 -1 1.3 -.5m11 -4 1.4 -.8m10 7 1.4 -.6m12 -4 1.3 -1" stroke="#b6c887" stroke-width="1.5"/>{/if}
{/snippet}
{#snippet face(kind:Food)}
  {#if kind==='ginger'}{@render gingerDisc()}
  {:else if kind==='cucumber'}{@render cucumberSlice()}
  {:else if kind==='shallot'}<g transform="rotate(-87) scale(.93 .90)">{@render shallotFace()}</g>
  {:else if kind==='garlic'}<path d="M-5 9Q-9 -4 -2 -17Q1 -20 5 -10Q10 .5 5 10Q-1 18 -5 9Z" fill="#fff2d4" stroke="#bda57b" stroke-width="1.05"/><path d="M-2 8q-2 -10 1 -18" stroke="#ddc89b" fill="none" stroke-width="1.25"/>
  {:else}<ellipse rx="7.8" ry="28" fill="#f8edc8" stroke="#c2ac82" stroke-width="1.05"/><ellipse rx="5.1" ry="21.4" fill="none" stroke="#d7c69c" stroke-width="1.1"/><ellipse rx="2.3" ry="13.6" fill="none" stroke="#ddcea4" stroke-width="1.1"/>{/if}
{/snippet}
<!-- Cut from left to right. At the bottom of the stroke, the severed strip pivots
     from its narrow cross-section to its face. Previous pieces slide out of its way. -->
{#snippet cuts(kind:Food,t:number,tag:string,knife:boolean,ks:number)}
  {@const n=kind==='cucumber'?10:kind==='onion'?8:kind==='ginger'?7:4}
  {@const lo=kind==='ginger'?-36:-41}
  {@const hi=kind==='ginger'?38:41}
  {@const w=(hi-lo)/(n+1)}
  {@const clock=part(t,.02,.94)*n}
  {@const k=Math.min(n-1,Math.floor(clock))}
  {@const f=clock-k}
  {@const hit=.56}
  {@const done=Math.min(n,Math.floor(clock+1-hit))}
  {@const gap=kind==='cucumber'?3.3:kind==='onion'?2.4:5}
  {@const width=kind==='cucumber'?15.5:kind==='onion'?8.1:kind==='shallot'?9:8}
  {@const height=kind==='onion'?34:kind==='cucumber'?14:kind==='ginger'?24:20}
  {#if done<n}
    <clipPath id="{id}-{tag}"><rect x={done?lo+w*done:lo-5} y="-50" width="96" height="100"/></clipPath>
    <g clip-path="url(#{id}-{tag})">{@render intact(kind)}</g>
  {/if}
  {#each Array(n+1) as _,j (j)}
    {#if j<done || done===n}
      {@const release=ease(clock,Math.min(j,n-1)+hit,Math.min(j,n-1)+.89)}
      {@const travel=j===n?gap*release:-gap*Math.max(0,k+ease(f,hit,.89)-j)}
      {@const body=.70+.30*Math.sin(Math.PI*(j+.5)/(n+1))}
      <g transform="translate({lo+(j+.5)*w+travel} {(j%2?1:-1)*.7*release}) scale({body*(w*.43+gap*.36*release)/width} {body*(kind==='cucumber'?.79:1)})">{@render face(kind)}</g>
    {/if}
  {/each}
  {#if knife && t<1}
    {@const move=ease(f,.80,1)}
    {@const down=ease(f,.06,hit)-ease(f,.59,.79)}
    {@const edge=lo+w*(1+k+(k===n-1?0:move))}
    <g opacity={1-ease(t,.94,1)}><ChefKnife transform="translate({edge} {-height-6+(2*height+7)*down}) rotate(-107) scale({ks}) translate(48 22)"/></g>
  {/if}
{/snippet}

{#if step===2}
  {#if p>=.44}
    {@render board()}
    <clipPath id="{id}-peels"><rect x="75" y="144" width="150" height="24"/></clipPath>
  {/if}
  <g clip-path={p>=.44?`url(#${id}-peels)`:undefined}><PeelRoot step={1} progress={part(p,0,.44)}/></g>
  {#if p>=.44}
    <g transform="translate(148 119) scale(1.32)">{@render cuts('ginger',part(p,.44,1),'ginger',true,.5)}</g>
  {/if}
{:else if step===11}
  {@render board()}
  <g transform="translate(184 119) scale(1.75)">{@render cuts('cucumber',p,'cucumber',true,.45)}</g>
{:else if step===18}
  {@render board()}
  {#each bulbs as b,i (b)}
    {@const a=i===0?0:.24+(i-1)*.125}
    {@const t=part(p,a,i===0?.24:a+.125)}
    <g transform="translate({b.x} {b.y}) scale({b.s})">{@render cuts(b.food,t,'bulb'+i,p>=a,.51/b.s)}</g>
  {/each}
{/if}
