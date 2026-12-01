<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { whole as garlic } from './RatatouilleFood.svelte';
  import { whole as potato } from './PotatoSaladFood.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { slice, type Veg } from './BeefCalderetaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const garlicX=[201,233,260];
  const cloves=[[0,128],[1,128],[2,128],[0,152],[1,152]];
  const edges=[-34,-18,-5,8,21,34];
  const produce:{kind:Veg;x:number;y:number}[]=[
    {kind:'potato',x:110,y:87},{kind:'carrot',x:242,y:87},
    {kind:'red',x:110,y:153},{kind:'green',x:242,y:153}
  ];
</script>

{#snippet chop()}
  {@const t=6*part(p,.50,.96)}
  {@const k=Math.min(5,Math.floor(t))}
  {@const f=t-k}
  <g class="onion" style:--knife={1-ease(p,.465,.50)}><OnionPrep action="dice" progress={part(p,.01,.465)}/></g>
  {#each cloves as c,i (c)}
    {@const at=.08+.59*(c[1]+6-103)/59}
    {@const start=2*c[0]}
    {@const done=Math.max(0,Math.min(2,Math.floor(t-start-at)+1))}
    <g transform="translate({garlicX[c[0]]} {c[1]})">
      {#if done<2}
        <clipPath id="{id}-bulb{i}"><rect x={done?-3:-12} y="-17" width="26" height="28"/></clipPath>
        <g clip-path="url(#{id}-bulb{i})"><g transform="scale(.47)">{@render garlic('garlic')}</g></g>
      {/if}
      {#each [0,1,2] as piece (piece)}
        {#if piece<done || done===2}
          {@const sep=ease(t,start+Math.min(piece,1)+at,start+Math.min(piece,1)+at+.22)}
          {#each [0,1,2] as bit (bit)}
            <path transform="translate({-7+piece*7+(piece-1)*3*sep+bit%2*1.6} {-8+bit*6+(bit-1)*1.5*sep}) rotate({bit*27+piece*33})" d="M-2.6 -.9l2 -1.9 2.8 .8 .6 2.5 -3 1.1 -2.2 -.9Z" fill="#fff0c9" stroke="#b09870" stroke-width=".9"/>
          {/each}
        {/if}
      {/each}
    </g>
  {/each}
  {#if p>=.49 && p<.99}
    {@const nx=(j:number)=>garlicX[Math.floor(j/2)]+(j%2?4:-3)}
    <g opacity={ease(p,.49,.51)-ease(p,.96,.99)}><ChefKnife transform="translate({mix(nx(k),nx(Math.min(k+1,5)),ease(f,.84,1))} {103+59*(part(f,.08,.67)-ease(f,.69,.84))}) rotate(-100) scale(.47) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet unsliced(kind:Veg)}
  {#if kind==='potato'}<g transform="scale(1.47 1.12)">{@render potato()}</g>
  {:else if kind==='carrot'}<g transform="translate(-32 0) scale(.46 .92)">{@render carrot()}</g>
  {:else}
    {@const red=kind==='red'}
    <!-- A cored bell pepper rests on its side; the open end shows the hollow lobes. -->
    <path d="M-25 -14Q-19 -18 -12 -15Q7 -18 23 -13Q34 -14 32 -2Q35 8 25 12Q18 20 4 14Q-11 19 -23 13Q-34 8 -32 -2Q-34 -12 -25 -14Z" fill={red?'#cf5947':'#6d9852'} stroke={red?'#9b4537':'#4c6b3b'} stroke-width="1.7"/>
    <path d="M-18 -9Q-1 -13 16 -10q8 -1 11 2M-17 8q18 5 31 1" fill="none" stroke={red?'#f29874':'#a7c783'} stroke-width="2.3"/>
    <g transform="translate(-24 0) scale(.54 1.66)"><path d="M-12 -2q0 -5 6 -5q4 -4 8 -1q6 -2 8 2q6 2 3 6q.4 5 -5 5q-5 4 -10 1q-6 2 -8 -2q-6 -.4 -2 -6Z" fill={red?'#8f4635':'#4c693c'} stroke="none"/>{@render slice(kind)}</g>
  {/if}
{/snippet}

{#snippet slicing()}
  {@const clock=19*part(p,.025,.94)}
  {@const which=Math.min(3,Math.floor(clock/5))}
  {@const local=clock-5*which}
  {@const k=Math.min(3,Math.floor(local))}
  {@const f=Math.min(1,local-k)}
  {@const current=produce[which]}
  <!-- Peppers stay on their own board after cutting; only the roots go to the frying pan. -->
  <g transform="translate(0 9) scale(1 .60)">{@render board()}</g>
  <g transform="translate(0 75) scale(1 .60)">{@render board()}</g>
  <defs>
    {#each produce as v (v.kind)}<g id="{id}-{v.kind}">{@render unsliced(v.kind)}</g>{/each}
    {#each edges.slice(1) as right,i (right)}<clipPath id="{id}-slice{i}"><rect x={edges[i]} y="-24" width={right-edges[i]} height="48"/></clipPath>{/each}
  </defs>
  {#each produce as v,n (v.kind)}
    {@const hit=.56}
    {@const t=clock-5*n}
    {@const done=Math.max(0,Math.min(4,Math.floor(t-hit)+1))}
    <g transform="translate({v.x} {v.y})">
      {#if done<4}
        <clipPath id="{id}-rest{v.kind}"><rect x={edges[done]} y="-24" width={34-edges[done]} height="48"/></clipPath>
        <use href="#{id}-{v.kind}" clip-path="url(#{id}-rest{v.kind})"/>
      {/if}
      {#each edges.slice(1) as right,i (right)}
        {#if i<done || done===4}
          {@const out=ease(t,Math.min(i,3)+hit,Math.min(i,3)+hit+.23)}
          {@const mid=(edges[i]+right)/2}
          {@const size=v.kind==='carrot'?.42+.125*i:(i===0||i===4?.70:.86)}
          <g transform="translate({mix(mid,-60+i*22,out)} {(i%2?2:-2)*out})">
            {#if out<1}<g transform="translate({-mid} 0)" opacity={1-out}><use href="#{id}-{v.kind}" clip-path="url(#{id}-slice{i})"/></g>{/if}
            <g opacity={out} transform="rotate({mix(80,-8+i*3,out)}) scale({size*(.35+.65*out)} {size})">{@render slice(v.kind,0,i)}</g>
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if p<.99}
    {@const travel=ease(local,4,5)}
    {@const next=produce[Math.min(3,which+1)]}
    {@const site=current.x+mix(edges[k+1],edges[Math.min(k+2,4)],ease(f,.8,1))}
    {@const raised=mix(current.y,next.y,travel)-12}
    <g opacity={1-ease(p,.94,.99)}><ChefKnife transform="translate({mix(site,next.x+edges[1],travel)} {raised+25*(ease(f,.06,.56)-ease(f,.6,.8))}) rotate(-99) scale(.50) translate(48 22)"/></g>
  {/if}
{/snippet}

{#if step===1}{@render chop()}{:else if step===2}{@render slicing()}{/if}

<style>
  .onion > :global(g:last-child) { opacity: var(--knife); }
</style>
