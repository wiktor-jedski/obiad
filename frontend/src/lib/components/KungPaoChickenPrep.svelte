<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { chestnut, nutShape } from './KungPaoChickenFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const stalkRows=[101,114,127,140];
  const edges=[-1,12,24,36,48,60,72,84,96,110];
  const cloves=[184,218,252];
  const gr=[-29,-6,12], gc=[-18,-4,5,18];
  const nuts=[81,157,233], strips=[-23,-14,-5,4,13];
  const nr=[-22,0,18], nc=[-23,0,23];
</script>

{#snippet blade(x:number,y:number,angle:number,size:number)}
  <ChefKnife transform="translate({x} {y}) rotate({angle}) scale({size}) translate(48 22)" />
{/snippet}

{#snippet stalks()}
  {@const t=8*part(p,.035,.43)}
  <defs>
    <linearGradient id="{id}-green"><stop stop-color="#f9f1d2"/><stop offset=".3" stop-color="#dce6b8"/><stop offset=".67" stop-color="#81ac62"/><stop offset="1" stop-color="#477e49"/></linearGradient>
    <g id="{id}-stalk" stroke="#5d804e" stroke-width="1.15">
      <path d="M1 -1 Q1 -6 11 -5 Q23 -4 35 -3 L60 -4 Q85 -9 107 -7 Q97 -4 74 -1 Q49 3 28 3 Q12 6 6 5 Q1 4 1 -1Z" fill="url(#{id}-green)"/>
      <path d="M62 -2 Q82 -4 109 1 Q88 4 64 1Z" fill="#75a35e"/>
      <path d="M6 -1 q5 -2 10 -1" stroke="#fff8dd" fill="none"/>
    </g>
  </defs>
  {#each stalkRows as y (y)}
    {@const hit=.12+.48*(y-86)/63}
    {@const done=Math.min(8,Math.floor(t+1-hit))}
    <g transform="translate(56 {y})">
      {#if done<8}<clipPath id="{id}-remain-{y}"><rect x={edges[done]} y="-11" width="112" height="20"/></clipPath><use href="#{id}-stalk" clip-path="url(#{id}-remain-{y})" />{/if}
      {#each edges.slice(0,-1) as left,j (left)}
        {#if j<done || done===8}
          {@const release=ease(t-Math.min(j,7),hit,hit+.22)}
          {@const dy=j%2?.9:-.9}
          {@const dx=(j===8?3:-(8-j)*1.3)*release}
          <clipPath id="{id}-on-{y}-{j}"><rect x={left} y="-11" width={edges[j+1]-left} height="20"/></clipPath>
          <g transform="translate({dx} {dy*release})">
            <use href="#{id}-stalk" clip-path="url(#{id}-on-{y}-{j})"/>
            <ellipse cx={j===8?left:edges[j+1]} cy={j<4?0:-2} rx={1.3*release} ry={j<4?3.5:2.6} fill={j<3?'#e7ebc7':'#9ab982'} stroke="#648353" stroke-width=".9"/>
            <ellipse cx={j===8?left:edges[j+1]} cy={j<4?0:-2} rx={.62*release} ry="1.45" fill="#62804f" stroke="none"/>
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if p<.45}
    {@const k=Math.min(7,Math.floor(t))}
    {@const f=t-k}
    <g opacity={1-ease(p,.426,.45)}>{@render blade(56+mix(edges[k+1],edges[Math.min(k+2,8)],ease(f,.8,1)),86+63*(part(f,.12,.60)-ease(f,.64,.86)),-102,.54)}</g>
  {/if}
{/snippet}

{#snippet clovesPrep()}
  {@const rows=[108,143]}
  {@const horizontal=2*part(p,.46,.61)}
  {@const vertical=6*part(p,.62,.97)}
  <defs><g id="{id}-clove">{@render garlic()}</g></defs>
  {#each rows as y,h (y)}{#each cloves as x,k (x)}
    {@const across=ease(horizontal-h,.10+.60*(x+10-164)/104,.19+.60*(x+10-164)/104)}
    {#each gr.slice(0,-1) as top,r (top)}{#each gc.slice(0,-1) as left,c (left)}
      {@const cy=(top+gr[r+1])*.34}
      {@const dy=(r===0?-1.9:1.9)*across}
      {@const hit=.12+.48*(y+cy+dy-82)/77}
      {@const first=ease(vertical-k*2,hit,hit+.22)}
      {@const second=ease(vertical-k*2-1,hit,hit+.22)}
      {@const released=c===0?first:second}
      <clipPath id="{id}-gar-{k}-{h}-{r}-{c}"><rect x={left} y={top} width={gc[c+1]-left} height={gr[r+1]-top}/></clipPath>
      <g transform="translate({x+(c===0?-4.5*first:c===2?4.5*second:0)} {y+dy+(r===0?-1.8:1.8)*released}) scale(.68) rotate({((k+h+r+c)%2?-19:15)*released} {(left+gc[c+1])/2} {(top+gr[r+1])/2})">
        <use href="#{id}-clove" clip-path="url(#{id}-gar-{k}-{h}-{r}-{c})" />
      </g>
    {/each}{/each}
  {/each}{/each}
  {#if p>=.44 && p<.62}
    {@const k=Math.min(1,Math.floor(horizontal))}
    {@const f=horizontal-k}
    {@const back=ease(f,.77,1)}
    <g opacity={ease(p,.44,.46)-ease(p,.61,.62)}>{@render blade(mix(164,268,part(f,.10,.70)-back),mix(rows[k],rows[1],back)-4-22*Math.sin(back*Math.PI),-152,.53)}</g>
  {:else if p>=.62 && p<.996}
    {@const k=Math.min(5,Math.floor(vertical))}
    {@const f=vertical-k}
    {@const next=Math.min(5,k+1)}
    {@const x=cloves[Math.floor(k/2)]+gc[1+k%2]*.68}
    {@const nx=cloves[Math.floor(next/2)]+gc[1+next%2]*.68}
    <g opacity={ease(p,.62,.64)-ease(p,.97,.996)}>{@render blade(mix(x,nx,ease(f,.8,1)),82+77*(part(f,.12,.60)-ease(f,.65,.87)),-103,.54)}</g>
  {/if}
{/snippet}

{#snippet waterChestnuts()}
  {@const y=126}
  {@const peel=5*part(p,.035,.38)}
  {@const split=part(p,.41,.58)}
  {@const cross=3*part(p,.61,.96)}
  <defs><g id="{id}-flesh">{@render chestnut(false)}</g><g id="{id}-skin">{@render chestnut(true)}</g><clipPath id="{id}-shape"><path d={nutShape}/></clipPath></defs>
  {#each nuts as x,k (x)}
    {@const hit=(x+22-52)/210}
    {@const apart=ease(split,.11+.61*hit,.20+.61*hit)}
    {#each nr.slice(0,-1) as top,r (top)}{#each nc.slice(0,-1) as left,c (left)}
      {@const cy=(top+nr[r+1])/2}
      {@const dy=(r===0?-3:3)*apart}
      {@const contact=.12+.48*(y+cy+dy-93)/65}
      {@const loose=ease(cross-k,contact,contact+.22)}
      <clipPath id="{id}-nut-{k}-{r}-{c}"><rect x={left} y={top} width={nc[c+1]-left} height={nr[r+1]-top} /></clipPath>
      <g transform="translate({x+(c===0?-4:4)*loose} {y+dy}) scale(1.13)"><g clip-path="url(#{id}-nut-{k}-{r}-{c})">
        <use href="#{id}-flesh"/>
        <g clip-path="url(#{id}-shape)" fill="none" stroke-width="1.6">
          <path d="M-23 0 h46" stroke="#b6a281" opacity={apart}/><path d="M0 -19 v38" stroke="#b6a281" opacity={loose}/>
        </g>
      </g></g>
    {/each}{/each}
    {#if k===0 && peel<5}
      <g transform="translate({x} {y}) scale(1.13)">
        {#each strips as left,j (left)}
          {@const down=part(peel-j,.13,.68)}
          <clipPath id="{id}-skin-{j}"><rect x={left} y={-21+39*down} width={j===4?12:9} height={40*(1-down)} /></clipPath>
          <use href="#{id}-skin" clip-path="url(#{id}-skin-{j})" />
        {/each}
      </g>
    {/if}
  {/each}
  {#each strips as left,j (left)}
    {@const f=peel-j}
    {@const loosen=ease(f,.18,.69)}
    {@const fall=ease(f,.62,.96)}
    {#if loosen>0}<g transform="translate({81+(left+4)*1.13-10*fall} {mix(107+34*loosen,151+3*(j%2),fall)}) rotate({(j*13-23)*fall}) scale({loosen})">
      <path d="M-3 -3 Q-7 2 -1 4 Q5 6 1 10 Q10 6 4 2 Q-2 0 2 -4Z" fill="#78523f" stroke="#573c31" stroke-width="1" />
    </g>{/if}
  {/each}
  {#if p<.405}
    {@const k=Math.min(4,Math.floor(peel))}
    {@const f=peel-k}
    {@const back=ease(f,.7,1)}
    <g transform="translate({81+(mix(strips[k],strips[Math.min(4,k+1)],back)+4)*1.13} {102+44*(part(f,.13,.68)-back)}) rotate(-14) scale(.93)" opacity={1-ease(p,.38,.405)}>{@render peeler()}</g>
  {:else if p<.61}
    <g opacity={ease(p,.405,.42)-ease(p,.58,.61)}>{@render blade(52+210*part(split,.11,.72),y-23*ease(split,.76,1),-154,.70)}</g>
  {:else if p<.997}
    {@const k=Math.min(2,Math.floor(cross))}
    {@const f=cross-k}
    <g opacity={ease(p,.61,.63)-ease(p,.96,.997)}>{@render blade(mix(nuts[k],nuts[Math.min(k+1,2)],ease(f,.81,1)),93+65*(part(f,.12,.60)-ease(f,.65,.87)),-103,.67)}</g>
  {/if}
{/snippet}

{@render board()}
{#if step===7}{@render stalks()}{@render clovesPrep()}{:else if step===8}{@render waterChestnuts()}{/if}
