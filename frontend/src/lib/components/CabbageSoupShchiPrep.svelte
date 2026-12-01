<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { peeledOnion } from './OnionPrep.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { root } from './PotatoAndCarrotPancakesFood.svelte';
  import Potato from './PaprikaCreamPorkStewPrep.svelte';
  import Tomato from './ShakshukaDice.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  let {step, progress:p}: {step:number; progress:number} = $props();
  const id=$props.id();
  const onionX=[103,134,160,193];
  const onionY=[72,107,128,154];
  const celeryX=[55,85,113,142,171,200,230,256];
  const produce=[{x:141,y:99,i:3,w:61,h:16,s:1.04,a:-5},{x:99,y:141,i:0,w:37,h:25,s:.87,a:-10},{x:218,y:134,i:1,w:37,h:25,s:.98,a:7}];
  const boards=[
    {x:0,y:0,tomato:false,start:.045,end:.212},
    {x:0,y:135,tomato:false,start:.247,end:.409},
    {x:309,y:0,tomato:true,start:.475,end:.69},
    {x:309,y:135,tomato:true,start:.73,end:.945},
  ];
</script>

{#snippet coarseOnion(t:number)}
  {@const along=2*part(t,.02,.37)}
  {@const cross=2*part(t,.40,.94)}
  {@render board()}
  <defs><g id="{id}-bulb">{@render peeledOnion()}</g></defs>
  {#each [0,1,2] as r (r)}
    {@const first=ease(along,.67,.95)}
    {@const second=ease(along,1.67,1.95)}
    {@const dy=r===0 ? -8*first : r===2 ? 10*second : 0}
    {@const contact=.08+.59*(onionY[r+1]+dy-75)/94}
    {#each [0,1,2] as c (c)}
      {@const firstGap=ease(cross,contact,contact+.22)}
      {@const lastGap=ease(cross,1+contact,1+contact+.22)}
      {@const dx=c===0 ? -13*firstGap : c===2 ? 13*lastGap : 0}
      {@const turn=(c-1)*(r-1)*7*(c===2?lastGap:firstGap)}
      <clipPath id="{id}-on-{r}-{c}"><rect x={onionX[c]} y={onionY[r]} width={onionX[c+1]-onionX[c]} height={onionY[r+1]-onionY[r]}/></clipPath>
      <g transform="translate({dx} {dy}) rotate({turn} {(onionX[c]+onionX[c+1])/2} {(onionY[r]+onionY[r+1])/2})"><use href="#{id}-bulb" clip-path="url(#{id}-on-{r}-{c})"/></g>
    {/each}
  {/each}
  {#if t>0 && t<.385}
    {@const n=Math.min(1,Math.floor(along))}
    {@const f=along-n}
    {@const back=ease(f,.71,1)}
    <g opacity={ease(t,0,.025)-ease(t,.365,.385)}><ChefKnife transform="translate({105+83*(ease(f,.04,.67)-back)} {onionY[n+1]+(n===0?21*back:0)-16*Math.sin(Math.PI*back)}) scale(-.66 .66) translate(48 22)"/></g>
  {:else if t>=.385 && t<.99}
    {@const n=Math.min(1,Math.floor(cross))}
    {@const f=cross-n}
    <g opacity={ease(t,.385,.40)-ease(t,.94,.99)}><ChefKnife transform="translate({onionX[n+1]+(n===0?26*ease(f,.85,1):0)} {75+94*(part(f,.08,.67)-ease(f,.70,.85))}) rotate(-102) scale(.52) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet coarseCelery(t:number)}
  {@const time=6*part(t,.02,.94)}
  {@const n=Math.min(5,Math.floor(time))}
  {@const phase=time-n}
  {@render board()}
  <defs><g id="{id}-rib">
    <path d="M59 128 Q128 125 202 108 Q224 103 243 100 Q249 99 251 103 L250 117 Q246 124 237 122 Q224 123 217 121 Q139 141 63 144 Q56 140 59 128Z" fill="#a8c97b" stroke="#65824f"/>
    <path d="M62 131 Q142 128 238 104 M64 140 Q141 136 238 114" fill="none" stroke="#dee9af" stroke-width="2.6"/>
    <path d="M66 135 Q144 131 231 111" fill="none" stroke="#80a55c"/>
    <path d="M240 101 q6 5 11 1 l-1 14 q-4 9 -12 4Z" fill="#d6e5ad" stroke="#8dab6c"/>
  </g></defs>
  {#each celeryX.slice(0,-1) as left,i (left)}
    {@const right=celeryX[i+1]}
    {@const hit=Math.min(i,5)+.57}
    {@const open=ease(time,hit,hit+.26)}
    {@const dx=(i===6?5:-3.8*(6-i))*open}
    <clipPath id="{id}-rib-{i}"><rect x={left} y="90" width={right-left} height="60"/></clipPath>
    <g transform="translate({dx} {(i%2?2:-2)*open})"><use href="#{id}-rib" clip-path="url(#{id}-rib-{i})"/>
      {#if i<6 && open>0}
        {@const y=139-23*((right-58)/194)**1.4}
        <path d="M{right-3} {y-10} q3 4 5 0 l1 9 q-4 5 -7 0Z" fill="#e2eab6" stroke="#8ba268" stroke-width="1" opacity={open}/>
      {/if}
    </g>
  {/each}
  {#if t>0 && t<.985}
    {@const tipY=142-21*((celeryX[n+1]-58)/194)**1.4}
    {@const lift=1-ease(phase,.07,.57)+ease(phase,.62,.86)}
    <g opacity={ease(t,0,.025)-ease(t,.94,.985)}><ChefKnife transform="translate({mix(celeryX[n+1],celeryX[Math.min(6,n+2)],ease(phase,.86,1))} {tipY-35*lift}) rotate(-101) scale(.57) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet peel()}
  {@const time=3*part(p,.035,.94)}
  {@render board()}
  {#each produce as v,k (v)}
    {@const t=part(time,k,k+1)}
    {@const work=2*part(t,.08,.85)}
    <g transform="translate({v.x} {v.y}) rotate({v.a}) scale({v.s})">
      {@render root(v.i)}
      {#each [0,1] as lane (lane)}
        {@const strip=ease(work-lane,.065,.70)}
        {@const drop=ease(work-lane,.68,.94)}
        {@const bar=mix(v.w,-v.w,strip)}
        <clipPath id="{id}-skin{k}-{lane}"><rect x={-v.w} y={lane===1?0:-v.h} width={bar+v.w} height={v.h}/></clipPath>
        {#if strip<1}<g clip-path="url(#{id}-skin{k}-{lane})">{@render root(v.i,true)}</g>{/if}
        {#if strip>0}<g transform="translate({bar+2*drop} {mix((lane?1:-1)*v.h*.38,v.h+3+lane*5,drop)}) scale({strip} {Math.sqrt(strip)})">
          <path d="M0 0 q8 -5 16 0 t17 0 q7 -5 13 -1" fill="none" stroke={k?'#a8784f':'#bd6f35'} stroke-width="4.2"/>
          <path d="M2 -1 q7 -3 14 0 t14 1" fill="none" stroke={k?'#dec08d':'#eba261'} stroke-width="1.3"/>
        </g>{/if}
      {/each}
      {#if time>=k && time<k+1}
        {@const n=Math.min(1,Math.floor(work))}
        {@const f=work-n}
        {@const back=ease(f,.76,1)}
        <g transform="translate({v.w-2*v.w*(ease(f,.065,.70)-back*(1-n))} {(n?1:-1)*v.h*.38-23*(1-ease(t,0,.08)+ease(t,.85,.98))-12*Math.sin(Math.PI*back)}) rotate(76) scale(1.05)" opacity={ease(t,0,.06)-ease(t,.9,.99)}>{@render peeler()}</g>
      {/if}
    </g>
  {/each}
{/snippet}

{#if step===1}
  {@const focus=ease(p,.005,.075)-ease(p,.925,.99)}
  {@const slide=ease(p,.375,.47)}
  <g transform="translate(160 {109+6*focus}) scale({.51+.46*focus}) translate({-mix(310,160+300*slide,focus)} -119)">
    {@render coarseOnion(part(p,.07,.372))}
    <g transform="translate(300 0)">{@render coarseCelery(part(p,.47,.925))}</g>
  </g>
{:else if step===3}{@render peel()}
{:else if step===5}
  {@const focus=ease(p,0,.043)-ease(p,.943,1)}
  {@const across=ease(p,boards[1].end,boards[2].start)}
  {@const down=ease(p,boards[0].end,boards[1].start)-across+ease(p,boards[2].end,boards[3].start)}
  <g transform="translate(160 110) scale({.49+.43*focus}) translate({-mix(314.5,160+309*across,focus)} {-mix(186.5,119+135*down,focus)})">
    {#each boards as b (b)}
      {@const t=part(p,b.start,b.end)}
      {@const visible=ease(p,b.start-.05,b.start)-ease(p,b.end,b.end+.055)}
      <g transform="translate({b.x} {b.y})" opacity={1-focus*(1-visible)}>
        {#if b.tomato}{@render board()}<g transform="translate(156 124) scale(1.16)"><Tomato kind="tomato" progress={t} knife={t>0 && t<1}/></g>
        {:else if t>0}<Potato step={16} progress={.5+.5*t}/>
        {:else}{@render board()}<g transform="translate(157 117) scale(2.06 1.08)">{@render root(0)}</g>{/if}
      </g>
    {/each}
  </g>
{/if}
