<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Tomatoes from './GigantesPlakiTomatoes.svelte';
  import Coriander from './LaksaKingPrawnNoodlesPrep.svelte';
  import { chili } from './LambBiryaniFood.svelte';
  import { ring } from './ChickenHandiFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const rows=[1,0], columns=[0,1,2,3], seams=[1,2,3];
  const strips=[-42,-29,-23,-17,-11,-5,1,7,13,19,25,34];
  const sections=strips.slice(0,-1), cuts=strips.slice(1,-1);
</script>

{#snippet cheese()}
  {@const lengthwise=ease(p,.23,.32)}
  {@const time=6*part(p,.34,.96)}
  {@render board()}
  <defs>
    <g id="{id}-top">
      <path d="M0 0H116l18 -22H18Z" fill="#fff7de" stroke="#c6b895" stroke-width="1.3"/>
      <path d="M12 -4q11 .7 17 -.7m48 -10q7 -1 12 -.3m11 10 5 -.8" stroke="#e9ddbd" fill="none" stroke-width="1.6"/>
      <path d="m42 -14 3 -.6m14 7 2 -.8m49 -7 2 -.8" stroke="#dacda9" stroke-width="1.3"/>
    </g>
    <g id="{id}-front"><path d="M0 0H116V21Q72 23 0 21Z" fill="#f0e2bd" stroke="#baa985" stroke-width="1.3"/><path d="M5 5q8 1 11 .1m7 8 2 -1m18 -4 3 -.4m16 7 2 -1m17 -9 3 -1m22 8 3 -.6" stroke="#d7c6a1" fill="none" stroke-width="1.4"/></g>
    <g id="{id}-end"><path d="M116 0l18 -22v21l-18 22Z" fill="#dccea9" stroke="#b4a07c" stroke-width="1.3"/></g>
  </defs>
  <g transform="translate(111 115)">
    {#each rows as row (row)}
      {@const offset=(row?-17:13)*lengthwise}
      {@const base=(1-row)*3}
      {#each columns as c (c)}
        {@const x=29*c+9*row}
        {@const y=-11*row}
        {@const gap=seams.reduce((v,j)=>v-(c<j?14*ease(time,base+j-1+.64,base+j-1+.98):0),0)}
        {@const right=c===3?1:ease(time,base+c+.64,base+c+.98)}
        {@const left=c===0?1:ease(time,base+c-1+.64,base+c-1+.98)}
        <clipPath id="{id}-top-{row}-{c}"><path d="M{x} {y}h29l9 -11h-29Z"/></clipPath>
        <clipPath id="{id}-front-{row}-{c}"><rect {x} {y} width="29" height="23"/></clipPath>
        <clipPath id="{id}-right-{row}-{c}"><path d="M{x+29} {y}l9 -11v22l-9 11Z"/></clipPath>
        <g transform="translate({gap} {offset})">
          {#if row===0}<use href="#{id}-front" clip-path="url(#{id}-front-{row}-{c})"/>
          {:else if lengthwise>0}<path d="M{x} {y}h29v21h-29Z" fill="#f0e3c2" stroke="none"/><path d="M{x+3} {y+5}l4 -.6m11 9 2 -.8" stroke="#d6c5a2" stroke-width="1.2"/>{/if}
          {#if c===3}<use href="#{id}-end" clip-path="url(#{id}-right-{row}-{c})"/>
          {:else if right>0}<path d="M{x+29} {y}l9 -11v21l-9 11Z" fill="#e2d4b0" stroke="#baa985" stroke-width="1.1"/>{/if}
          <use href="#{id}-top" clip-path="url(#{id}-top-{row}-{c})"/>
          <path d="M{x} {y}l9 -11" stroke="#c4b390" stroke-width="1.1" opacity={left}/>
          {#if row===0 || lengthwise>0}<path d="M{x} {y+21}v-21" stroke="#b9a784" opacity={left} stroke-width="1.1"/>{/if}
          <path d="M{x} {y}h29" stroke="#c3b292" stroke-width="1.1" opacity={row?lengthwise:1}/>
        </g>
      {/each}
    {/each}
    {#if p<.33}
      {@const sweep=ease(p,.065,.23)}
      {@const up=1-ease(p,.012,.065)+ease(p,.25,.32)}
      <g opacity={1-ease(p,.27,.325)}><ChefKnife transform="translate({mix(126,8,sweep)} {-11-23*up}) rotate(-14) scale(.80) translate(48 22)"/></g>
    {:else if p<.98}
      {@const n=Math.min(5,Math.floor(time))}
      {@const row=rows[Math.floor(n/3)]}
      {@const f=time-n}
      {@const down=ease(f,.07,.64)}
      {@const lift=ease(f,.70,.99)}
      <g opacity={ease(f,.0,.08)-ease(f,.75,1)}><ChefKnife transform="translate({29*(1+n%3)+9*row+9*(1-down)} {-11*row+(row?-17:13)-20+41*down-36*lift}) rotate(-91) scale(.62) translate(48 22)"/></g>
    {/if}
  </g>
{/snippet}

{#snippet slicedChilli()}
  {@const time=cuts.length*part(p,.035,.94)}
  {@const n=Math.min(cuts.length-1,Math.floor(time))}
  {@const f=time-n}
  {@const done=Math.min(cuts.length,Math.floor(time+.42))}
  {@render board()}
  <defs><g id="{id}-pod">{@render chili(0)}</g></defs>
  <g transform="translate(169 125) scale(1.76)">
    {#if done<cuts.length}
      <clipPath id="{id}-uncut"><rect x={strips[done]} y="-15" width={35-strips[done]} height="30"/></clipPath>
      <use href="#{id}-pod" clip-path="url(#{id}-uncut)"/>
    {/if}
    {#each sections as x,i (x)}
      {#if i<done || done===cuts.length}
        {@const at=Math.min(i,cuts.length-1)+.58}
        {@const free=ease(time,at,at+.32)}
        {@const mid=(x+strips[i+1])/2}
        {@const cy=mid<0?mix(-3,4,(mid+29)/29):mix(4,0,mid/32)}
        {@const dx=i===cuts.length?3*free:-2.2*(free+Math.max(0,time-at-.32))}
        <clipPath id="{id}-ring-{i}"><rect {x} y="-15" width={strips[i+1]-x} height="30"/></clipPath>
        <g transform="translate({dx} {(i===0?-8:((i%3)-1)*2)*free})">
          {#if i===0 || i===cuts.length || free<1}<use href="#{id}-pod" clip-path="url(#{id}-ring-{i})" opacity={i===0||i===cuts.length?1:1-free}/>{/if}
          {#if i>0 && i<cuts.length}<g transform="translate({mid} {cy}) rotate({-10*free}) scale({.37+.24*free} {1.13-.035*Math.max(0,mid-3)})" opacity={free}>{@render ring(i)}</g>{/if}
        </g>
      {/if}
    {/each}
  </g>
  {@const x=mix(cuts[n],cuts[Math.min(n+1,cuts.length-1)],ease(f,.82,1))}
  {@const down=ease(f,.075,.58)-ease(f,.64,.82)}
  {#if p<.99}<g opacity={1-ease(p,.94,.99)}><ChefKnife transform="translate({169+x*1.76} {95+43*down}) rotate(-97) scale(.72) translate(48 22)"/></g>{/if}
{/snippet}

{#if step===1}{@render cheese()}
{:else if step===3}{@render slicedChilli()}
{:else if step===5}
  {@const switchBoard=ease(p,.52,.65)}
  {@const present=ease(p,.92,.995)}
  <g transform="translate({mix(160,63,switchBoard)+16*present} {mix(120,98,switchBoard)+12*present}) scale({1-.59*switchBoard+.11*present}) translate(-160 -120)"><Tomatoes step={9} progress={part(p,.015,.52)}/></g>
  <g transform="translate({mix(399,216,switchBoard)+22*present} {mix(157,129,switchBoard)-19*present}) scale({.42+.32*switchBoard-.22*present}) translate(-160 -120)"><Coriander step={2} progress={part(p,.65,.92)}/></g>
{/if}
