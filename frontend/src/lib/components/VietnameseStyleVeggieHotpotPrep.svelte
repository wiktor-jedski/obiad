<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Aromatics from './LemongrassBeefStewWithNoodlesPrep.svelte';
  import SquashChunks from './SquashLinguinePrep.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { half, contour } from './PorotosGranadosChileanBeanStewFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const lanes=[[-36,-17,0,66],[-17,-2,-65,70],[-2,14,-65,70],[14,36,-57,66]];
  const beanRows=[98,111,125,139,152];
  const upperRows=[84,98,112,126,140],onionRows=[154,164,174,184];
  const edges=Array.from({length:15},(_,i)=>-70+i*10);
  const sliceEnds=edges.slice(1);
  const windows=[[-90,-70],[-70,70],[70,92]];
  const bend=(r:number)=>r%2?3.7:-4.7;
  const arc=(r:number,x:number)=>bend(r)*(1-(x/76)**2);
</script>

{#snippet peelHalf()}
  {@const t=4*part(p,.035,.83)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@const flip=ease(p,.85,.98)}
  {@render board()}
  <g transform="translate(170 120) scale(1.25 1)">
    <defs><clipPath id="{id}-skin">
      {#each lanes as lane,j (lane)}
        {@const pass=ease(t,j+.07,j+.72)}
        {@const x=pass===0?-76:pass===1?73:mix(lane[2],lane[3],pass)}
        <rect {x} y={lane[0]} width={76-x} height={lane[1]-lane[0]}/>
      {/each}
    </clipPath></defs>
    <!-- Show the flat cut face below the rounded skin, then turn the half face-up. -->
    <g transform="translate(0 {mix(15,0,flip)}) scale(1 {mix(.45,1,flip)})">{@render half()}</g>
    {#if flip<1}
      <g transform="translate(0 {-5-15*flip}) scale(1 {.85*(1-flip)})">
        <path d={contour} fill="#f7a940" stroke="#c57e34"/>
        <path d="M-54 -12Q-28 -16 -8 -9M13 -14Q32 -32 49 -20 M9 15Q29 28 46 22" fill="none" stroke="#ffcc68" stroke-width="2.3"/>
        <g clip-path="url(#{id}-skin)"><path d={contour} fill="#cda56e" stroke="#977148"/><path d="M-54 -11C-32 -17 -12 -3 8 -14 Q34 -31 49 -22 M-50 9Q-19 4 2 13Q39 39 61 12" stroke="#e9ca94" stroke-width="3" fill="none"/></g>
      </g>
    {/if}
    {#each lanes as lane,j (lane)}
      {@const pull=ease(t,j+.07,j+.72)}
      {@const drop=ease(t,j+.72,j+.97)}
      {@const x=mix(lane[2],lane[3],pull)}
      {@const y=-5+.85*(lane[0]+lane[1])/2}
      {#if pull>0}<g transform="translate({mix(x,-69+j*36,drop)} {mix(y,38+j%2*4,drop)}) rotate({-17+34*drop}) scale({pull})">
        <path d="M0 0Q-8 -12 -16 -6T-29 -6L-31 -1Q-23 5 -16 -2T0 2Z" fill="#d5b17d" stroke="#96764e" stroke-width="1.3"/><path d="M-28 -3Q-22 2 -17 -3" fill="none" stroke="#f3d09a" stroke-width="1.2"/>
      </g>{/if}
    {/each}
    {#if p<.85}
      {@const lane=lanes[k]}
      {@const next=lanes[Math.min(3,k+1)]}
      {@const advance=ease(f,.07,.72)}
      {@const lift=ease(f,.73,1)}
      {@const nx=k===3?lane[3]:next[2]}
      <g transform="translate({mix(mix(lane[2],lane[3],advance),nx,lift)} {-5+.85*mix((lane[0]+lane[1])/2,(next[0]+next[1])/2,lift)-12*Math.sin(lift*Math.PI)-15*(1-ease(p,0,.035))}) rotate(-88) scale(1.18) translate(0 -3)" opacity={1-ease(p,.81,.85)}>{@render peeler()}</g>
    {/if}
  </g>
{/snippet}

{#snippet pod(r:number)}
  {@const b=bend(r)}
  <path d="M-79 -1q-6 -1 -7 -6l2 -1q3 4 8 4Z" fill="#94965a" stroke="#5d713d" stroke-width="1.1"/>
  <path d="M-79 -.5Q-78 -4 -74 -4Q0 {2*b-4} 73 -4Q80 -4 86 -8Q83 -1 75 2Q0 {2*b+5} -73 4Q-78 3 -79 -.5Z" fill={r%2?'#68994d':'#54894b'} stroke="#3c663c" stroke-width="1.5"/>
  <path d="M-73 -1Q0 {2*b-2} 74 -1" stroke="#a8c878" stroke-width="1.25" fill="none"/>
  {#each [-47,-20,9,38,61] as x (x)}<path d="M{x-3} {arc(r,x)+1}q3 1 6 -.3" fill="none" stroke="#76a55e" stroke-width="1.15"/>{/each}
{/snippet}

{#snippet springOnion()}
  <path d="M-70 0Q-69 -6 -61 -5L-40 -2Q-10 -4 68 -5L70 -4Q37 0 1 1L-41 2Q-62 7 -68 4Z" fill="url(#{id}-spring)" stroke="#63804c" stroke-width="1.2"/>
  <path d="M-8 -.6Q23 -1 69 2L66 3.8Q26 2.4 -8 2Z" fill="#709653" stroke="#527b48" stroke-width="1"/>
  <path d="M-66 -1.2q3 -2 7 -1.8" fill="none" stroke="#fff4d3" stroke-width="1.3"/>
{/snippet}

{#snippet cutRows(t:number,slice:boolean,rows:number[],onions=false,showKnife=true)}
  {@const cuts=slice?edges.length-2:2}
  {@const time=cuts*part(t,.035,.93)}
  {@const k=Math.min(cuts-1,Math.floor(time))}
  {@const f=time-k}
  {@const fx=slice?edges[k+1]:k===0?-70:70}
  {@const nx=slice?edges[Math.min(k+2,cuts)]:70}
  {@const top=onions?142:72}
  {@const travel=onions?52:94}
  {#each rows as y,r (y)}
    <defs><g id="{id}-stalk{y}">{#if onions}{@render springOnion()}{:else}{@render pod(r)}{/if}</g></defs>
    <g transform="translate(163 {y})">
      {#if !slice}
        {#each windows as bounds,i (bounds)}
          {@const contact=.08+.59*(y+arc(r,i===0?-70:70)+4-72)/94}
          {@const release=i===1?0:ease(time,(i===0?0:1)+contact,(i===0?0:1)+contact+.18)}
          <clipPath id="{id}-trim{r}-{i}"><rect x={bounds[0]} y="-14" width={bounds[1]-bounds[0]} height="30"/></clipPath>
          <g transform="translate({(i===0?-12:12)*release} {1.5*release}) rotate({(i===0?-18:18)*release} {(bounds[0]+bounds[1])/2} 0)"><use href="#{id}-stalk{y}" clip-path="url(#{id}-trim{r}-{i})"/></g>
        {/each}
        {#each [-70,70] as x,j (x)}
          {@const contact=j+.08+.59*(y+arc(r,x)+4-72)/94}
          {@const done=ease(time,contact,contact+.18)}
          {#if done>0}<ellipse cx={x} cy={arc(r,x)} rx={1.8*done} ry="3.8" fill="#c3d592" stroke="#587a45" stroke-width=".9"/>{/if}
        {/each}
      {:else}
        {#each sliceEnds as end,i (end)}
          {@const boundary=Math.min(i,cuts-1)}
          {@const hit=.08+.59*(y+(onions?0:arc(r,edges[boundary+1]))+4-top)/travel}
          {@const release=ease(time,boundary+hit,boundary+hit+.16)}
          {@const gap=i===cuts?2*release:-2.7*Math.min(cuts-i,Math.max(0,time-i-hit)*2.1)}
          {@const center=end-5}
          {@const middle=onions?0:arc(r,center)}
          {@const faceY=onions?0:arc(r,end)}
          <clipPath id="{id}-slice{y}-{i}"><rect x={edges[i]} y="-13" width="10" height="27"/></clipPath>
          <g transform="translate({gap} {(i%2?1:-1)*.8*release}) rotate({(i%3-1)*9*release} {center} {middle})">
            <use href="#{id}-stalk{y}" clip-path="url(#{id}-slice{y}-{i})"/>
            {#if release>0}<g transform="translate({end-1} {faceY}) scale({release} 1)"><ellipse rx="2.3" ry="3.65" fill={onions&&i<4?'#eee5b9':'#c7da9c'} stroke="#5c8241" stroke-width=".9"/><ellipse rx={onions?1.2:.85} ry={onions?1.9:1.35} fill={onions?'#709654':'#e6e9bd'} stroke="none"/></g>{/if}
          </g>
        {/each}
      {/if}
    </g>
  {/each}
  {#if showKnife && t<.98}
    {@const sweep=part(f,.08,.67)-ease(f,.72,.86)}
    <g opacity={1-ease(t,.93,.98)}><ChefKnife transform="translate({163+mix(fx,nx,ease(f,.86,1))} {top+travel*sweep}) rotate(-105) scale(.5) translate(48 22)"/></g>
  {/if}
{/snippet}

{#if step===1}
  <!-- Finish at the last garlic cut, before the other recipe measures a spoonful. -->
  <Aromatics step={1} progress={.785*part(p,0,.96)}/>
{:else if step===2}{@render peelHalf()}
{:else if step===3}<SquashChunks step={2} progress={p}/>
{:else if step===4}{@render board()}{@render cutRows(p,false,beanRows)}
{:else if step===5}
  <defs><linearGradient id="{id}-spring" x1="0%" x2="100%"><stop stop-color="#f6ecd2"/><stop offset=".37" stop-color="#ceda9f"/><stop offset="1" stop-color="#5a884a"/></linearGradient></defs>
  <g transform="translate(0 -35) scale(1 1.33)">{@render board()}</g>
  {@render cutRows(part(p,0,.50),true,upperRows)}
  {@render cutRows(part(p,.50,1),true,onionRows,true,p>=.50)}
{/if}
