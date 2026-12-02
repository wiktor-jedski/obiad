<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Slices from './GratinPitaSlices.svelte';
  import Tomatoes from './ChickpeaFajitasTomatoes.svelte';
  import Onion from './OnionPrep.svelte';
  import { board, spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { onionQuarter } from './FalafelPitaFood.svelte';
  import { halfMoon } from './ThaiRiceNoodleSaladFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate } from './PierogiFood.svelte';
  import { root } from './NuttyChickenCurryFood.svelte';
  import { sprig } from './ChickenCouscousFood.svelte';
  import { pod } from './AcarajeBlackEyedPeaFrittersWithShrimpFillingFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const pods=[[98,103],[98,138],[216,103],[216,138]];
  const seedXs=[-34,-26,-17,-8,2,12,22];
  const ingredients=[{x:91,y:123,k:.70,edges:[-52,-32,-11,11,30,49]}, {x:164,y:118,k:.87,edges:[-32,-16,-2,13,33]}, {x:244,y:122,k:.86,edges:[-34,-19,-6,8,19,32]}];
  const start=[0,4,7], rows=[-29,-4,8,29];
</script>

{#snippet thinSlice()}<g transform="rotate(-58) scale(1.38 1.18)">{@render halfMoon()}</g>{/snippet}
{#snippet seeds()}
  <ellipse rx="2.35" ry="1.55" fill="#f2d89d" stroke="#b6a06b" stroke-width=".65"/>
{/snippet}
{#snippet deseed()}
  {@const t=4*part(p,.015,.76)}
  {@render board()}
  <g transform="translate(66 54) scale(.46 .48)">{@render bowl()}</g>
  <g transform="translate(241 64) scale(.90 .75)">{@render plate()}</g>
  {#each pods as a,i (a)}
    {@const f=part(t-i)}
    {@const scrape=part(f,.18,.56)}
    {@const lift=ease(f,.57,.79)}
    {@const next=ease(f,.82,1)}
    {@const sx=mix(a[0]-34+63*scrape,67,lift)}
    {@const sy=mix(a[1]-1,54,lift)-29*Math.sin(Math.PI*lift)}
    {@const transfer=part(p,.762+Math.max(0,i-2)*.108,.870+Math.max(0,i-2)*.108)}
    {@const carry=i>1?ease(transfer,.17,.80):0}
    <g transform="translate({mix(a[0],241,carry)} {mix(a[1],60+(i%2)*8,carry)-17*Math.sin(Math.PI*carry)}) rotate({-4*carry}) scale({.96-.19*carry} {.84-.12*carry})">{@render pod(i>1)}</g>
    {#if t>=i && f<1}<g transform="translate({mix(sx,pods[Math.min(i+1,3)][0]-34,next)} {mix(sy-15*(1-ease(f,.02,.18)),pods[Math.min(i+1,3)][1]-17,next)}) rotate(-18) scale(.57)" opacity={i===3?1-next:1}>{@render spoon()}</g>{/if}
    {#if i>1 && transfer>0 && transfer<1}<g transform="translate({mix(a[0],241,carry)} {mix(a[1],60+(i%2)*8,carry)-17*Math.sin(Math.PI*carry)-12*(1-ease(transfer,0,.17)+ease(transfer,.8,1))}) scale(.72)" opacity={ease(transfer,0,.10)-ease(transfer,.88,1)}>{@render tongs(1-ease(transfer,.06,.17)+ease(transfer,.80,.90))}</g>{/if}
    {#each seedXs as x,j (x)}
      {@const caught=scrape>=(x+34)/63 && f>=.18}
      {@const settled=ease(f,.79,.85)}
      {@const dx=caught?sx+(j%3-1)*3.2:x+a[0]}
      {@const dy=caught?sy+Math.floor(j/3)*1.5:a[1]+(x<0?x*.12:1)+(j%2?1:-1)*1.8}
      <g transform="translate({mix(dx,51+i*8+(j%3)*3.5,settled)} {mix(dy,52+(j%4)*1.25,settled)}) rotate({j*23})">{@render seeds()}</g>
    {/each}
  {/each}
{/snippet}
{#snippet original(g:number)}
  {#if g===0}<g transform="translate(0 -8) scale(1 .82)">{@render pod(false)}</g><g transform="translate(0 10) scale(1 .80)">{@render pod(false)}</g>
  {:else if g===1}{@render root()}
  {:else}<g transform="translate(0 -5) rotate(-6) scale(.95 .75)">{@render sprig()}</g><g transform="translate(-1 8) rotate(6) scale(.91 .70)">{@render sprig()}</g>{/if}
{/snippet}
{#snippet chop()}
  {@const t=11*part(p,.245,.96)}
  {@const scores=2*part(p,.016,.233)}
  {@render board()}
  {#each ingredients as a,g (a)}
    <defs><g id="{id}-original{g}">{@render original(g)}</g></defs>
    <g transform="translate({a.x} {a.y}) scale({a.k})">
      {#each a.edges.slice(1) as right,c (right)}
        {@const left=a.edges[c]}
        {@const bands=g===0?[-29,1,29]:rows}
        {#each bands.slice(1) as bottom,r (bottom)}
          {@const lastCut=start[g]+Math.min(c,a.edges.length-3)}
          {@const scored=.07+.61*(270-a.x-a.k*left)/139}
          {@const dy=g>0?(r===0?-3*ease(scores,scored,scored+.08):r===2?3*ease(scores,1+scored,1.08+scored):0):0}
          {@const hit=.12+.48*(bottom+dy+31)/62}
          {@const pass=ease(t,lastCut+hit,lastCut+hit+.23)}
          {@const dx=c===a.edges.length-2?4:-3.7*(a.edges.length-2-c)}
          {@const turn=g===0?5*(c%3-1):((c*3+r*5)%7-3)*6}
          <clipPath id="{id}-piece{g}-{c}-{r}"><rect x={left} y={bands[r]} width={right-left} height={bottom-bands[r]}/></clipPath>
          <g transform="translate({dx*pass} {dy+(g===0?0:(r-1)*3+((c*2+r)%3-1)*3)*pass}) rotate({turn*pass} {(left+right)/2} {(bands[r]+bottom)/2})">
            {#if g===1 && pass>0}<g transform="translate(0 {2.6*pass})" style:filter="brightness(.75)"><use href="#{id}-original{g}" clip-path="url(#{id}-piece{g}-{c}-{r})"/></g>{/if}
            <use href="#{id}-original{g}" clip-path="url(#{id}-piece{g}-{c}-{r})"/>
          </g>
        {/each}
      {/each}
    </g>
  {/each}
  {#if p<.243}
    {@const i=Math.min(1,Math.floor(scores))}
    {@const f=scores-i}
    <g opacity={1-ease(p,.233,.243)}><ChefKnife transform="translate({mix(270,131,part(f,.07,.68)-ease(f,.77,1))} {mix(122,118,part(f,.24,.53))+.86*rows[i+1]-19*(1-ease(f,.01,.07))-20*Math.sin(Math.PI*ease(f,.70,1))}) rotate(-33) scale(.43) translate(48 22)"/></g>
  {:else if p<.994}
    {@const i=Math.min(10,Math.floor(t))}
    {@const g=i<4?0:i<7?1:2}
    {@const f=t-i}
    {@const a=ingredients[g]}
    {@const n=Math.min(10,i+1)}
    {@const ng=n<4?0:n<7?1:2}
    {@const b=ingredients[ng]}
    {@const travel=ease(f,.81,1)}
    <g opacity={ease(p,.243,.252)-ease(p,.96,.994)}><ChefKnife transform="translate({mix(a.x+a.k*a.edges[i-start[g]+1],b.x+b.k*b.edges[n-start[ng]+1],travel)} {mix(a.y,b.y,travel)+a.k*(-31+62*(part(f,.12,.60)-ease(f,.65,.82)))}) rotate(-105) scale(.58) translate(48 22)"/></g>
  {/if}
{/snippet}
{#if step===1}
  {@render board()}
  {#each [104,222] as x,i (x)}<g transform="translate({x} 125) scale(1.05 1.18)"><Slices progress={part(p,.015+i*.47,.483+i*.47)} whole={onionQuarter} section={thinSlice} count={8} knife={i===0?p<.483:p>=.483}/></g>{/each}
{:else if step===2}{@render deseed()}
{:else if step===3}{@render chop()}
{:else if step===4}<g transform="translate(1 13) scale(.87)"><Tomatoes progress={p}/></g>
{:else if step===12}<g class="red-onion"><Onion action="dice" progress={p}/></g>{/if}

<style>
  .red-onion :global(path[fill="#f0e6ba"]), .red-onion :global(path[fill="#f1e5bc"]){fill:#e9cad7;stroke:#93516e}
  .red-onion :global(path[stroke="#c1b282"]), .red-onion :global(path[stroke="#a99b72"]), .red-onion :global(path[stroke="#c3b688"]){stroke:#ae7996}
</style>
