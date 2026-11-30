<svelte:options namespace="svg" />

<script lang="ts">
  import { board, bowl, sieve, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { sites, pourWater } from './MejadraKitchen.svelte';
  import { basin, kraut, krautBits } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { burner, stream, ripples } from './CarbonaraFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const fungi = sites(8).sort((a,b)=>a.y-b.y);
  const cols=[-24,-13,-4,4,13,24], rows=[-23,-14,-7,0,7,14,21];
  const chips=[[-8,0,8],[-18,-9,0,9,18],[-18,-9,0,9,18],[-4,3],[-5,3],[-6,1,7]];
</script>

{#snippet porcini(soft:number)}
  <g transform="scale({.79+.21*soft} {.69+.31*soft})" stroke-width="1.2" stroke="#634530">
    <path d="M-6 -6 Q-9 -2 -7 2 L-9 10 Q-11 17 -6 18 Q2 21 9 16 Q10 12 6 7 Q4 4 5 -5Z" fill="#be9967" />
    <path d="M-6 14 l2 -5 -1 -4 m5 11 2 -4 -2 -6" stroke="#8d6946" fill="none" />
    <path d="M-21 -5 Q-21 -12 -15 -14 Q-11 -15 -10 -18 Q-3 -23 2 -19 Q8 -18 13 -15 Q19 -14 22 -6 Q19 -1 11 -2 Q4 1 -3 -1 Q-12 2 -17 -2Z" fill={soft>.5?'#865638':'#996d48'} />
    <path d="M-20 -5 Q-12 -7 -8 -4 Q-3 -2 4 -5 Q12 -7 21 -6 Q19 -2 11 -2 Q5 1 -3 -1 Q-13 2 -20 -3Z" fill="#c5a06c" />
    <path d="m-15 -9 3 -2 2 -3 m10 -1 3 2 3 -.5 m-18 10 2 .3 m12 -.6 2 -.6" stroke="#d7b384" fill="none" />
  </g>
{/snippet}

{#snippet drainDrops(x:number,y:number,t:number,strength:number,color:string)}
  {#each [-21,-7,5,20] as dx,i (dx)}
    {@const f=(t*4+.24*i)%1}
    <path transform="translate({x+dx} {y+15*f*f})" d="M0 -3 q-3 4 -1 5 q4 1 1 -5Z" fill={color} stroke="none" opacity={strength*(1-.5*f)} />
  {/each}
{/snippet}

{#snippet potVeg(fungus:boolean, water:number, soft:number, heat:number)}
  <SoupVessel fill="#816e58" />
  {@const liquid=fungus?`hsl(${mix(181,31,soft)} ${mix(25,34,soft)}% ${mix(72,54,soft)}%)`:'#bdc7a6'}
  <ellipse cx="160" cy="112" rx={60*Math.sqrt(water)} ry={15*Math.sqrt(water)} fill={liquid} stroke="none" />
  <clipPath id="{id}-rim"><ellipse cx="160" cy="112" rx={68-8*water} ry={38-23*water} /></clipPath>
  {#if fungus}
    <g clip-path="url(#{id}-rim)">{#each fungi as s (s.i)}
      <g transform="translate({160+44*s.x} {111+7*s.y+2*water}) rotate({s.angle-8}) scale({.48+.08*soft} {.36+.07*soft})">{@render porcini(soft)}</g>
    {/each}</g>
  {:else}
    <g clip-path="url(#{id}-rim)">{#each krautBits as s (s.key)}<g transform="translate({160+43*s.x} {109+6*s.y+5*water-3*(1-s.x*s.x)}) rotate({s.angle}) scale(.94)">{@render kraut(s.i,false,soft)}</g>{/each}</g>
  {/if}
  <ellipse cx="160" cy="112" rx={60*Math.sqrt(water)} ry={15*Math.sqrt(water)} fill={liquid} opacity={.55*water} stroke="none" />
  <path d="M116 112 q5 -2 12 -1 m16 6 q9 2 17 0 m20 -11 q8 -1 13 1" stroke="#f1ead4" stroke-width="1.6" fill="none" opacity={.76*water} />
  <g transform="translate(160 111)">{@render ripples(p,heat)}</g>
{/snippet}

{#snippet strain(fungus:boolean)}
  {@const t=part(p,.02,fungus?.81:.59)}
  {@const empty=ease(t,.21,.76)}
  {@const press= fungus ? 0 : ease(p,.59,.72)-ease(p,.79,.96)}
  {@const squeezed=fungus ? 0 : ease(p,.62,.78)}
  {@const runoff=ease(t,.25,.43)-ease(t,.78,1)+.67*press}
  {@const liquid=fungus?'#a7855e':'#c3ba8e'}
  {#if fungus}
    <g transform="translate(169 151) scale(.96 .79)">{@render bowl()}<ellipse rx={62*Math.sqrt(empty)} ry={12*Math.sqrt(empty)} fill="#a17b51" stroke="none" /></g>
  {:else}{@render basin()}{/if}
  {#if t<1}
    <g transform="{tipPose(t,139,62,47,65)} translate(-160 -112)">
      <SoupVessel fill="#816e58" />
      <clipPath id="{id}-water"><ellipse cx="160" cy="112" rx="60" ry="15" /></clipPath>
      <rect x={99+123*empty} y="96" width="124" height="32" fill={liquid} stroke="none" clip-path="url(#{id}-water)" />
    </g>
  {/if}
  {@render stream('M139 62 Q153 70 163 103',.18,.79,t,liquid,6)}
  {@render stream('M139 62 Q151 72 162 103',.18,.79,t,'#e1ceb0',1.5)}
  <g transform="translate(169 104)">{@render sieve()}</g>
  {@render drainDrops(169,142,p,Math.min(1,runoff),liquid)}
  {#if fungus}
    {#each fungi as s (s.i)}
      <g transform="{feedPose(t,139,62,47,s.x,s.y,s.i/7,169+41*s.x,101+7*s.y)} rotate({s.angle-8}) scale(.55 .44)">{@render porcini(1)}</g>
    {/each}
  {:else}
    {#each krautBits as s (s.key)}<g transform="{feedPose(t,139,62,47,s.x,s.y,s.order,169+s.x*(44+3*squeezed),100+(9*s.y-6*(1-s.x*s.x))*(1-.5*squeezed)+3*press)} rotate({s.angle}) scale(.94)">{@render kraut(s.i,false,1)}</g>{/each}
    {#if p>.53}<g opacity={ease(p,.53,.6)-ease(p,.92,1)} transform="translate(169 {65+33*press}) scale(1.3)"><WoodenSpoon x={0} y={0} angle={43} /></g>{/if}
  {/if}
{/snippet}

{#snippet chop()}
  {@const a=part(p,.025,.40)*4}
  {@const b=part(p,.51,.96)*5}
  {@const turn=ease(p,.40,.51)}
  {@const cross=p>=.51}
  {@const n=Math.min(cross?4:3,Math.floor(cross?b:a))}
  {@const f=(cross?b:a)-n}
  {@const done=cross?n+Number(f>=.52):0}
  {@const down=ease(f,.04,.52)-ease(f,.59,.84)}
  {@const cuts=cross?rows:cols}
  {@const line=mix(cuts[n+1],cuts[Math.min(cuts.length-2,n+2)],ease(f,.84,1))}
  {@render board()}
  <defs><g id="{id}-mushroom">{@render porcini(1)}</g></defs>
  <g transform="translate(154 122) rotate({-90*turn}) scale(1.42)">
    {#if done<5}
      <clipPath id="{id}-remaining"><rect x="-40" y={rows[done]} width="80" height="48" /></clipPath>
      <g clip-path="url(#{id}-remaining)">
        {#each cols.slice(0,-1) as left,i (left)}
          {@const dx=i<4?-(4-i)*1.2*ease(a,i+.52,i+.92):0}
          <clipPath id="{id}-strip{i}"><rect x={left} y="-24" width={cols[i+1]-left} height="48" /></clipPath>
          <g transform="translate({dx} 0)"><use href="#{id}-mushroom" clip-path="url(#{id}-strip{i})" /></g>
        {/each}
      </g>
    {/if}
    {#each chips as row,j (row)}
      {#if j<done || done===5}
        {@const scatter=ease(b,Math.min(j,4)+.52,Math.min(j,4)+.96)}
        {#each row as x,i (x)}
          {@const k=i*7+j*11}
          <g transform="translate({x-2+((k%11)-5)*scatter} {(rows[j]+rows[j+1])/2+((j-2.5)*3+(k%7)-3)*scatter}) rotate({((k*17)%90-45)*scatter})">
            <path d="M-4.1 -2.6 l4.7 -1.6 3.8 1.9 -.4 4.5 -4.1 1.5 -4 -2Z" fill={j<3?['#8e6040','#a4764e','#795139'][k%3]:'#b18a5e'} stroke="#704e37" stroke-width=".8" />
            <path d="m-2.5 -1.5 2.8 -1 1.8 .7" fill="none" stroke="#d4ae7e" stroke-width=".9" />
          </g>
        {/each}
      {/if}
    {/each}
  </g>
  <g opacity={(1-ease(p,.40,.43)+ease(p,.48,.51))*(1-ease(p,.96,1))}>
    <ChefKnife transform="translate({154+1.42*line} {mix(82,157,down)}) rotate({-42-49*down}) scale(.74) translate(48 22)" />
  </g>
{/snippet}

{#if step===1}
  {@const flow=ease(p,.05,.18)-ease(p,.7,.86)}
  {@render basin()}
  <g transform="translate(155 111)">{@render sieve()}</g>
  {#each fungi as s (s.i)}<g transform="translate({155+42*s.x+flow*Math.sin(p*29+s.i)*1.5} {105+s.y*9}) rotate({s.angle}) scale(.64 .54)">{@render porcini(0)}</g>{/each}
  {@render shower(148,39,50*ease(p,.05,.18),flow)}
  {@render drainDrops(155,150,p,ease(p,.16,.3)-ease(p,.79,.97),'#92c4cc')}
{:else if step===2}
  {@const t=part(p,0,.49)}
  {@const soak=ease(p,.48,.97)}
  {@render potVeg(true,ease(t,.20,.74),soak,0)}
  {#if t<1}{@render pourWater(t,183,112)}{/if}
  <g opacity={ease(p,.41,.53)} transform="translate(28 9)">
    {@render timer('',soak)}
    <path d="M70 31 Q66 47 83 48 Q74 58 65 50 Q58 39 70 31Z" fill="#edda9e" stroke="#9f9274" />
    <path d="m86 30 1.3 2.8 3 .9 -3 1 -1.3 2.5 -1 -2.5 -3 -1 3 -.9Z" fill="#e9deb5" stroke="none" />
  </g>
{:else if step===3}
  {@const heat=ease(p,.18,.57)}
  {@render burner(160,168,heat*.65)}
  {@render potVeg(true,1,1,.6*heat)}
  <g transform="translate(160 112) scale(.67 .62) translate(-146 -120)">{@render cover(1-ease(p,.03,.35),heat)}</g>
  <g opacity={heat}>{@render steam(200,94,p)}</g>
{:else if step===4 || step===8}{@render strain(step===4)}
{:else if step===5}{@render chop()}
{:else if step===7}
  {@const t=part(p,0,.48)}
  {@const cook=ease(p,.42,.94)}
  {@render burner(160,168,.48*ease(p,.32,.55))}
  {@render potVeg(false,ease(t,.20,.74),cook,.46*cook)}
  {#if t<1}{@render pourWater(t,183,112)}{/if}
  <g opacity={cook}>{@render steam(167,93,p)}{@render timer('≈1 h',part(p,.5,.98))}</g>
{/if}
