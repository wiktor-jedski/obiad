<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { thigh } from './PolloEnSalsaFood.svelte';
  let {step, progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const rows=[-14,0,14];
  const greenEdges=[-46,-36,-27,-18,-9,0,9,18,27,36,46];
  const whiteEdges=[-50,-34,-18,-2,14,30,50];
  const cloves=[[98,99],[212,99],[98,144],[212,144]];
  const wafers=[-19,-12,-5,2,9,16,23,32];
  const meatX=[-51,-35,-21,-7,7,21,35,55], meatY=[-29,-11,0,11,30];
</script>

{#snippet stalk(white:boolean)}
  {#if white}
    <path d="M-48 -3q12 -4 30 -2 29 2 65 1l2 7Q15 6 -19 5q-20 3 -30 -1Z" fill="#eff0d0" stroke="#99ab79" stroke-width="1.5"/>
    <path d="M-44 -2q12 -2 29 -1l58 1" stroke="#fff9df" fill="none" stroke-width="2"/>
    <path d="M24 3q11 .1 22 -1" stroke="#bbcc9a" fill="none" stroke-width="1.6"/>
  {:else}
    <path d="M-45 -4q24 2 48 .4Q24 -6 45 -4Q24 .6 3 3q-24 2 -48 1Z" fill="#55935c" stroke="#365d41" stroke-width="1.45"/>
    <path d="M-41 -1q34 3 76 -3" fill="none" stroke="#a4c67f" stroke-width="1.5"/>
  {/if}
{/snippet}

{#snippet stalks(white:boolean,t:number,active=true)}
  {@const edges=white?whiteEdges:greenEdges}
  {@const cuts=edges.length-2}
  {@const time=cuts*part(t,.025,.92)}
  {@const k=Math.min(cuts-1,Math.floor(time))}
  {@const f=time-k}
  {@const skew=white?-.52:0}
  <defs><g id="{id}-stalk">{@render stalk(white)}</g></defs>
  <g transform="matrix(1 0 {skew} 1 0 0)">
    {#each rows as row,r (row)}
      {@const hit=.08+.59*(row+5+27)/57}
      {@const count=Math.min(cuts,Math.max(0,Math.floor(time+1-hit)))}
      {#each edges.slice(0,count+1) as left,j (left)}
        {@const right=j<count?edges[j+1]:edges.at(-1)!}
        {@const free=j<count || count===cuts}
        {@const split=free?ease(time,Math.min(j,cuts-1)+hit,Math.min(j,cuts-1)+hit+.14):0}
        {@const dx=(j===cuts?3:-(cuts-j)*(white?6:3))*split}
        <g transform="translate({dx} {row})">
          <clipPath id="{id}-tube-{r}-{j}"><rect x={left} y="-8" width={right-left} height="17"/></clipPath>
          <use href="#{id}-stalk" clip-path="url(#{id}-tube-{r}-{j})"/>
          {#if split>0 && (white || j<cuts)}
            {@const x=j===cuts?left:right-1}
            {@const cy=white?0:1.5-.00115*Math.max(0,x+20)**2}
            {@const radius=white?4.5:Math.max(.7,3.8-.047*Math.max(0,x))}
            <ellipse cx={x} cy={cy} rx={(white?2.9:1.55)*split} ry={radius} fill={white?'#f9f4d0':'#b0d38b'} stroke={white?'#aab98a':'#58804b'} stroke-width=".95"/>
            <ellipse cx={x} cy={cy} rx={(white?1.35:.65)*split} ry={radius*.52} fill={white?'#becb96':'#54814c'} stroke="none"/>
          {/if}
        </g>
      {/each}
    {/each}
  </g>
  {#if active && t<.985}
    {@const y=-27+57*(part(f,.08,.67)-ease(f,.70,.87))}
    {@const x=mix(edges[k+1],edges[Math.min(k+2,cuts)],ease(f,.87,1))+skew*y}
    <g opacity={1-ease(t,.925,.985)}><ChefKnife transform="translate({x} {y}) rotate({white?-76:-104}) scale({white?.46:.59}) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet garlic()}
  {@const run=4*part(p,.02,.96)}
  <defs><g id="{id}-clove" transform="scale(1.05 .56) rotate(90)">{@render whole('garlic')}</g></defs>
  {@render board()}
  {#each cloves as xy,i (xy)}
    {@const t=part(run-i)}
    {@const cuts=wafers.length-2}
    {@const beat=cuts*part(t,.025,.94)}
    {@const n=Math.min(cuts-1,Math.floor(beat))}
    {@const f=beat-n}
    {@const hit=.59}
    {@const count=Math.min(cuts,Math.floor(beat+1-hit))}
    <g transform="translate({xy[0]} {xy[1]})">
      {#each wafers.slice(0,count+1) as left,j (left)}
        {@const right=j<count?wafers[j+1]:32}
        {@const free=j<count || count===cuts}
        {@const a=free?ease(beat,Math.min(j,cuts-1)+hit,Math.min(j,cuts-1)+hit+.17):0}
        {@const rx=j===cuts?2.1:2.7}
        <g transform="translate({(j===cuts?3:-(cuts-j)*4.2)*a} {1.5*a})">
          <clipPath id="{id}-clove-{i}-{j}"><rect x={left} y="-18" width={right-left} height="36"/></clipPath>
          <use href="#{id}-clove" clip-path="url(#{id}-clove-{i}-{j})"/>
          {#if a>0}
            {@const x=j===cuts?left:right-.5}
            {@const r=[8.5,11.8,12.2,10.8,8.2,4.1,4.1][j]}
            <g transform="translate({x} {x>10?-2.8:0}) scale({a} 1)"><ellipse {rx} ry={r} fill="#fff2cd" stroke="#bc9d74" stroke-width=".85"/><path d="M-.6 {-r*.57}q2.1 {r*.48} .2 {r}" stroke="#dcc49a" stroke-width="1.1" fill="none"/></g>
          {/if}
        </g>
      {/each}
      {#if run>=i && run<i+1}
        <g opacity={1-ease(t,.94,1)}><ChefKnife transform="translate({mix(wafers[n+1],wafers[Math.min(cuts,n+2)],ease(f,.82,1))} {-19+34*(part(f,.06,hit)-ease(f,.67,.86))}) rotate(-104) scale(.48) translate(48 22)"/></g>
      {/if}
    </g>
  {/each}
{/snippet}

{#snippet chicken(t:number,i:number)}
  {@const H=3*part(t,.03,.38)}
  {@const V=6*part(t,.42,.94)}
  {@const hDone=Math.min(3,Math.floor(H+.32))}
  <defs>
    <g id="{id}-thigh-{i}" transform="scale(2.16 2.08)">{@render thigh(0)}</g>
    <mask id="{id}-silhouette-{i}" maskUnits="userSpaceOnUse" x="-54" y="-33" width="111" height="68" style="mask-type:alpha"><use href="#{id}-thigh-{i}"/></mask>
  </defs>
  {#each meatY.slice(0,hDone+1) as top,r (top)}
    {@const bottom=r<hDone?meatY[r+1]:30}
    {@const dy=-(3-r)*3.2*(r<hDone || r===3?ease(H,Math.min(r,2)+.68,Math.min(r,2)+.86):0)}
    {@const hit=.08+.57*(bottom+dy+44)/82}
    {@const n=Math.min(6,Math.max(0,Math.floor(V+1-hit)))}
    {#each meatX.slice(0,n+1) as left,c (left)}
      {@const right=c<n?meatX[c+1]:55}
      {@const s=c<n || n===6?ease(V,Math.min(c,5)+hit,Math.min(c,5)+hit+.16):0}
      {@const dx=(c===6?3:-(6-c)*2.8)+(r%2?6:-1)}
      {@const spread=(r-1.5)*2.4+((c*3+r)%5-2)*1.25}
      {@const angle=((c*3+r*5)%9-4)*4}
      <g transform="translate({dx*s} {dy+spread*s}) rotate({angle*s} {(left+right)/2} {(top+bottom)/2})">
        <clipPath id="{id}-meat-{i}-{r}-{c}"><rect x={left} y={top} width={right-left} height={bottom-top}/></clipPath>
        <g clip-path="url(#{id}-meat-{i}-{r}-{c})"><use href="#{id}-thigh-{i}"/>
          <g mask="url(#{id}-silhouette-{i})" fill="none" stroke="#b5756b" stroke-width="1.4">
            {#if hDone>0 && r>0}<path d="M-55 {top+.65}h113"/>{/if}
            {#if c>0}<path d="M{left+.7} -33v67"/>{/if}
          </g>
        </g>
      </g>
    {/each}
  {/each}
  {#if t>0 && t<.405}
    {@const n=Math.min(2,Math.floor(H))}
    {@const f=H-n}
    <g opacity={1-ease(t,.38,.405)}><ChefKnife transform="translate({58-116*(part(f,.08,.68)-ease(f,.74,.98))} {mix(meatY[n+1],meatY[Math.min(n+2,3)],ease(f,.75,1))-15*Math.sin(Math.PI*part(f,.68,1))}) rotate(-58) scale(.52) translate(48 22)"/></g>
  {:else if t>=.405 && t<.98}
    {@const n=Math.min(5,Math.floor(V))}
    {@const f=V-n}
    <g opacity={ease(t,.405,.42)-ease(t,.94,.98)}><ChefKnife transform="translate({mix(meatX[n+1],meatX[Math.min(n+2,6)],ease(f,.84,1))} {-44+82*(part(f,.08,.65)-ease(f,.69,.86))}) rotate(-105) scale(.52) translate(48 22)"/></g>
  {/if}
{/snippet}

{#if step===1}
  {@const onionTime=part(p,.01,.49)}
  <g transform="translate(78 119) scale(.61) translate(-154 -118)">
    {#if onionTime===1}
      {@render board()}
      <clipPath id="{id}-reserved-onion"><rect x="91" y="115" width="103" height="44"/></clipPath>
    {/if}
    <g clip-path={onionTime===1?`url(#${id}-reserved-onion)`:undefined}>
      <OnionPrep action="dice" progress={onionTime}/>
    </g>
  </g>
  <g transform="translate(239 119) scale(.58 .77) translate(-159 -118)">{@render board()}</g>
  <g transform="translate(251 122) scale(1.05)">{@render stalks(false,part(p,.495,.975),p>=.495)}</g>
{:else if step===2}
  {@const set=ease(p,.82,.98)}
  <g transform="translate({90*set} {-17*set}) scale({1-.29*set})">{@render board()}<g transform="translate(173 123) scale(1.3)">{@render stalks(true,part(p,.01,.82))}</g></g>
{:else if step===3}{@render garlic()}
{:else if step===4}
  <g style:filter="hue-rotate(153deg) saturate(.52)">{@render board()}</g>
  {#each [0,1] as i (i)}<g transform="translate({i?226:105} {i?129:119}) scale(.94)">{@render chicken(part(p,.015+i*.48,.49+i*.48),i)}</g>{/each}
{/if}
