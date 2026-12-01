<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Deseed from './ChiliConCarnePrep.svelte';
  import BreastChunks from './BengaliChickenCurryWithPotatoesPrep.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { openChilli, slice, root, leaf, gingerOutline } from './NuttyChickenCurryFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const edges=[-52,-45,-40,-35,-30,-25];
  const ginger=[-32,-16,0,15,33], stems=[0,17,34,51,68,85];
  const positions=[...ginger.slice(1,-1).map(x=>94+x),222,...stems.slice(1,-1).map(x=>137+x)];
  const stalkY=[-6,-3,0,3,6];
  const pickup=(row:number)=>part(p,.625+row*.18,.805+row*.18);
</script>

{#snippet garnishes()}
  {@const t=5*part(p,.035,.61)}
  {@const cut=Math.min(4,Math.floor(t))}
  {@const f=t-cut}
  {@const down=part(f,.08,.70)-ease(f,.72,.92)}
  {@render board()}
  <g transform="translate(83 55) scale(.56 .62)">{@render plate()}</g>
  {#each [0,1] as h (h)}
    {@const q=pickup(h)}
    {#if q>0 && q<1}
      {@const cy=h?134:98}
      {@const carry=ease(q,.25,.72)}
      {@const withdraw=ease(q,.74,.98)}
      <g opacity={ease(q,0,.13)-ease(q,.86,1)}>
        <ChefKnife transform="translate({112-18*carry+54*withdraw} {cy+4+16*(1-ease(q,.03,.24))+(50+h*10-(cy-7))*carry-12*Math.sin(Math.PI*carry)+6*withdraw}) rotate(-10) scale(.83)"/>
      </g>
    {/if}
  {/each}
  {#each [-1,1] as side,h (side)}
    {@const contact=h?.58:.30}
    {@const collect=ease(pickup(h),.25,.72)}
    {@const count=Math.min(5,Math.floor(t+1-contact))}
    {@const cy=116+side*18}
    <clipPath id="{id}-remain-{h}"><rect x={edges[count]} y="-17" width={49-edges[count]} height="34"/></clipPath>
    <g transform="translate(163 {cy}) scale(1.42 1.26)" clip-path="url(#{id}-remain-{h})">{@render openChilli()}</g>
    {#each edges.slice(0,count) as left,i (left)}
      {@const turned=ease(t,i+contact,i+contact+.28)}
      {@const mid=(left+edges[i+1])/2}
      {@const x=163+1.42*mid-4.1*(Math.min(t,5)-i)*turned}
      {@const y=cy-7+(i%2)*2}
      <clipPath id="{id}-sliver-{h}-{i}"><rect x={left} y="-18" width={edges[i+1]-left} height="38"/></clipPath>
      <g transform="translate({x-18*collect} {mix(y,50+h*10+(i%2)*2,collect)-12*Math.sin(collect*Math.PI)})">
        {#if turned<1}<g opacity={1-turned} transform="scale(1.42 1.26) translate({-mid} 5.55)" clip-path="url(#{id}-sliver-{h}-{i})">{@render openChilli()}</g>{/if}
        <g opacity={turned} transform="rotate({mix(83-5*i,side*14+i*4,collect)}) scale(.89 .83)">{@render slice()}</g>
      </g>
    {/each}
  {/each}
  {#if p<.635}
    <g opacity={1-ease(p,.61,.635)}><ChefKnife transform="translate({163+1.42*mix(edges[cut+1],edges[Math.min(5,cut+2)],ease(f,.91,1))} {70+75*down}) rotate(-106) scale(.5) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet aromatics()}
  {@const t=8*part(p,.035,.94)}
  {@const cut=Math.min(7,Math.floor(t))}
  {@const f=t-cut}
  {@const down=part(f,.07,.61)-ease(f,.66,.85)}
  {@const save=ease(t,3.61,4)}
  {@render board()}
  <g transform="translate(249 78) scale(.46 .62)">{@render plate()}</g>
  <defs>
    <g id="{id}-ginger">{@render root()}</g>
    <clipPath id="{id}-ginger-face"><path d={gingerOutline}/></clipPath>
    <g id="{id}-stems">
      {#each stalkY as y,i (y)}<path d="M0 {y*.7} Q40 {y-2} 85 {y*1.35}" stroke="#567b40" stroke-width="2.9" fill="none"/><path d="M1 {y*.7-.4} Q40 {y-2.5} 84 {y*1.35-.5}" stroke={i%2?'#9db86a':'#b5cb77'} stroke-width="1.3" fill="none"/>{/each}
    </g>
  </defs>
  {#each ginger.slice(0,-1) as left,j (left)}
    {@const gaps=ginger.slice(j+1,-1).reduce((a,_,k)=>a+ease(t,j+k+.61,j+k+.91),0)}
    <clipPath id="{id}-g-{j}"><rect x={left} y="-24" width={ginger[j+1]-left} height="45"/></clipPath>
    <g transform="translate({94-5*gaps} 125)" clip-path="url(#{id}-g-{j})">
      <use href="#{id}-ginger"/>
      {#if j>0 && t>=j-1+.61}<path d="M{left+1} -23v48" stroke="#f1d899" stroke-width="3.4" clip-path="url(#{id}-ginger-face)"/>{/if}
    </g>
  {/each}
  {#each stems.slice(0,-1) as left,j (left)}
    {@const gaps=stems.slice(j+1,-1).reduce((a,_,k)=>a+ease(t,4+j+k+.61,4+j+k+.91),0)}
    <clipPath id="{id}-s-{j}"><rect x={left-Number(j===0)*2} y="-17" width={stems[j+1]-left+Number(j===0)*2} height="34"/></clipPath>
    <g transform="translate({137-3.5*gaps} {126+2*Math.min(gaps,1)*(j%2)})" clip-path="url(#{id}-s-{j})"><use href="#{id}-stems"/></g>
  {/each}
  <g transform="translate({222+20*save} {126-49*save-12*Math.sin(Math.PI*save)})">
    {#each stalkY as y,i (y)}
      <path d="M0 {1.35*y} q9 0 15 {y*.6}" stroke="#648846" stroke-width="2" fill="none"/>
      <g transform="translate({13+i%2*4} {y*2}) rotate({51+y*5}) scale(.83)">{@render leaf()}</g>
      <g transform="translate({25+(i%2)*3} {y*1.85+1}) rotate({86+y*3}) scale(.67)">{@render leaf()}</g>
    {/each}
  </g>
  {#if p<.99}
    <g opacity={1-ease(p,.94,.99)}><ChefKnife transform="translate({mix(positions[cut],positions[Math.min(7,cut+1)],ease(f,.85,1))} {96+49*down-17*ease(p,.94,.99)}) rotate(-106) scale(.67) translate(48 22)"/></g>
  {/if}
{/snippet}

{#if step===1}
  <!-- Finish with the seeds on the discard dish, before the next recipe's rinse. -->
  <Deseed step={4} progress={.657*p}/>
{:else if step===2}{@render garnishes()}
{:else if step===3}{@render aromatics()}
{:else if step===5}
  <g transform="translate(11 25) scale(.93)"><BreastChunks step={3} progress={p}/></g>
{/if}
