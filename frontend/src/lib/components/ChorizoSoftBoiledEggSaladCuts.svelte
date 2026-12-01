<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Slices from './GratinPitaSlices.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { pod, tip } from './LiegeoiseSaladFood.svelte';
  import { garlic as clove } from './FalafelPitaFood.svelte';
  import { whole, half } from './PotatoSaladFood.svelte';
  import { egg } from './MushroomCroquetteFood.svelte';
  import { eggs } from './TunaNicoiseFood.svelte';
  import { coin, garlic, eggFace, quarter } from './ChorizoSoftBoiledEggSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const tubers=[[84,105],[155,103],[226,105],[93,143],[165,143],[235,143]];
  const rows=[88,98,108,118,128,138,148,158];
  const deg=Math.PI/180;
  const ringX=113,ringY=117;
  const radial=(r:number,a:number)=>`${r*Math.cos(a*deg)},${r*Math.sin(a*deg)}`;
  const angles=Array.from({length:11},(_,i)=>-57+29.4*i);
  const sectors=angles.slice(1).map((end,i)=>({i,end,mid:(end+angles[i])/2,points:`0,0 ${radial(55,angles[i])} ${radial(55,end)}`}));
  const ring=`M${radial(30,angles[0])} A30 30 0 1 1 ${radial(30,angles[10])}`;
  const sides=[-1,1];
  const halfSpacing=20.5;
  const strokes=eggs.flatMap(([x,y])=>[0,-1,1].map(side=>({x:x+side*halfSpacing,y})));
</script>
{#snippet blade(x:number,y:number,a:number,s:number)}<ChefKnife transform="translate({x} {y}) rotate({a}) scale({s}) translate(48 22)"/>{/snippet}
{#snippet garlicClove()}<g transform="scale(2.15 1.65) rotate(60) translate(0 6)">{@render clove()}</g>{/snippet}
{#snippet garlicSlice(i:number)}<g transform="rotate(87) scale(2.5 1.78)">{@render garlic(i)}</g>{/snippet}

{#if step===1}
  {@const t=tubers.length*part(p,.035,.92)}
  {@const k=Math.min(tubers.length-1,Math.floor(t))}
  {@const f=t-k}
  {@const move=ease(f,.79,1)}
  {@const next=tubers[Math.min(k+1,tubers.length-1)]}
  {@render board()}
  {#each tubers as pos,i (pos)}
    {@const open=ease(t,i+.54,i+.83)}
    <g transform="translate({pos[0]} {pos[1]}) scale(.91)">
      {#if open===0}{@render whole()}{:else}
        {#each sides as s (s)}
          <g transform="translate({s*12*open} 0) rotate({s*10*open}) scale({-s} 1)">{@render half(open,0)}</g>
        {/each}
      {/if}
    </g>
  {/each}
  {#if p<.975}<g opacity={1-ease(p,.92,.975)}>{@render blade(mix(tubers[k][0],next[0],move),mix(tubers[k][1],next[1],move)-24+39*(ease(f,.04,.54)-ease(f,.60,.79)),-102,.54)}</g>{/if}
{:else if step===2}
  {@const t=2*part(p,.035,.92)}
  {@const pass=Math.min(1,Math.floor(t))}
  {@const f=t-pass}
  {@const bladeY=63+109*(part(f,.055,.70)-ease(f,.77,.94))}
  {@render board()}
  <defs>
    <g id="{id}-pod">{@render pod()}{@render tip()}</g>
    <clipPath id="{id}-stem"><rect x="-57" y="-21" width="19" height="34"/></clipPath>
    <clipPath id="{id}-body"><rect x="-38" y="-21" width="72" height="34"/></clipPath>
    <clipPath id="{id}-tail"><rect x="34" y="-21" width="14" height="34"/></clipPath>
  </defs>
  {#each rows as row,i (row)}
    {@const left=.055+.645*(row+2-63)/109}
    {@const right=1+.055+.645*(row-7-63)/109}
    {@const cutStem=ease(t,left,left+.10)}
    {@const cutTail=ease(t,right,right+.10)}
    <g transform="translate(164 {row}) scale(1.65 .91)">
      <g transform="translate({-16*cutStem} {cutStem}) rotate({(i%2?7:-7)*cutStem} -42 -2)"><use href="#{id}-pod" clip-path="url(#{id}-stem)"/></g>
      <use href="#{id}-pod" clip-path="url(#{id}-body)"/>
      <g transform="translate({14*cutTail} {-cutTail}) rotate({8*cutTail} 34 -9)"><use href="#{id}-pod" clip-path="url(#{id}-tail)"/></g>
    </g>
  {/each}
  {#if p<.975}<g opacity={1-ease(p,.92,.975)}>{@render blade(164+1.65*mix(pass?34:-38,34,ease(f,.80,1)),bladeY,-102,.44)}</g>{/if}
{:else if step===3}
  {@const t=9*part(p,.025,.59)}
  {@const k=Math.min(8,Math.floor(t))}
  {@const f=t-k}
  {@const angle=mix(angles[k+1],angles[Math.min(k+2,9)],ease(f,.78,1))}
  {@const r=46-28*(ease(f,.08,.56)-ease(f,.61,.80))}
  {@render board()}
  <defs><g id="{id}-ring" fill="none" stroke-linecap="butt"><path d={ring} stroke="#743d2b" stroke-width="18"/><path d={ring} stroke="#ac4d36" stroke-width="15.4"/><path d={ring} stroke="#d17a50" stroke-width="2.3" stroke-dasharray="7 6 3 10"/></g></defs>
  <g transform="translate({ringX} {ringY}) scale(1.06 .86)">
    {#each sectors as s (s.i)}
      {@const release=ease(t,Math.min(s.i,8)+.56,Math.min(s.i,8)+.93)}
      {@const x=Math.cos(s.mid*deg)}
      {@const y=Math.sin(s.mid*deg)}
      <clipPath id="{id}-arc{s.i}"><polygon points={s.points}/></clipPath>
      {#if release<1}<g transform="translate({x*18*release} {y*18*release})" opacity={1-release}><use href="#{id}-ring" clip-path="url(#{id}-arc{s.i})"/></g>{/if}
      {#if release>0}<g transform="translate({x*(30+21*release)} {y*(30+17*release)}) rotate({s.mid+60}) scale(1.16 1.28)" opacity={release}>{@render coin(s.i)}</g>{/if}
    {/each}
  </g>
  <g transform="translate(228 127) scale(.69)"><Slices progress={part(p,.60,.97)} whole={garlicClove} section={garlicSlice} count={5} knife={p>=.60}/></g>
  {#if p<.605}<g opacity={1-ease(p,.58,.605)}>{@render blade(ringX+1.06*r*Math.cos(angle*deg),ringY+.86*r*Math.sin(angle*deg),angle,.30)}</g>{/if}
{:else if step===16}
  {@const t=12*part(p,.035,.945)}
  {@const k=Math.min(11,Math.floor(t))}
  {@const f=t-k}
  {@const next=Math.min(11,k+1)}
  {@const move=ease(f,.80,1)}
  {@render board()}
  <defs>
    {#each sides as s (s)}<clipPath id="{id}-side{s}"><rect x={s<0?-21:0} y="-26" width="21" height="54"/></clipPath>{/each}
    <g id="{id}-egg">{@render egg(false)}</g><g id="{id}-face">{@render eggFace()}</g>
  </defs>
  {#each eggs as pos,i (pos)}
    {@const h=ease(t,3*i+.59,3*i+.95)}
    <g transform="translate({pos[0]} {pos[1]})">
      {#each sides as s,j (s)}
        <g transform="translate({s*halfSpacing*h} 0) scale(.78)">
          {#if h<1}<use href="#{id}-egg" clip-path="url(#{id}-side{s})" opacity={1-h}/>{/if}
          {#if h>0}
            {@const open=ease(t,3*i+1+j+.59,3*i+1+j+.95)}
            <g opacity={h} transform="scale({.52+.48*h} 1)">
              {#each sides as q (q)}<g transform="translate({q*7.7*open} {q*1.6*open}) rotate({q*7*open})">
                {#if open<1}<use href="#{id}-face" clip-path="url(#{id}-side{q})" opacity={1-open}/>{/if}
                {#if open>0}<g opacity={open}>{@render quarter(q,open)}</g>{/if}
              </g>{/each}
            </g>
          {/if}
        </g>
      {/each}
    </g>
  {/each}
  {#if p<.99}<g opacity={1-ease(p,.945,.99)}>{@render blade(mix(strokes[k].x,strokes[next].x,move),mix(strokes[k].y,strokes[next].y,move)-29+48*(ease(f,.055,.59)-ease(f,.63,.81)),-104,.48)}</g>{/if}
{/if}
