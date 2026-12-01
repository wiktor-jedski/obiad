<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import Slices from './SnertDutchSplitPeaSoupSlices.svelte';
  import { board,bowl,part,ease,mix } from './ZucchiniKitchen.svelte';
  import { whole,chunk } from './BrunLapskausNorwegianBeefVegetableStewFood.svelte';
  import { peeler,slotted } from './BeefStewTools.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { leaf } from './SnertDutchSplitPeaSoupFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const produce=[{k:'carrot',x:61,y:90,s:.82,l:-2,r:143,h:16},{k:'carrot',x:65,y:121,s:.79,l:-2,r:143,h:16},{k:'potato',x:113,y:159,s:.82,l:-37,r:37,h:25},{k:'celeriac',x:222,y:127,s:.94,l:-52,r:52,h:42}] as const;
  const tubers=[{k:'potato',x:87,y:132,s:.99,xs:[-37,-12,12,37],ys:[-25,0,25]},{k:'celeriac',x:187,y:127,s:.85,xs:[-52,-26,0,26,52],ys:[-42,-14,14,42]}] as const;
  const leafEdges=[-29,-20,-9,3,14,27];
  const cupX=269,cupY=120;
  const intoCup=[0,1,4,5,2,3,6,7];
</script>

{#snippet peelOne(v:typeof produce[number],index:number,t:number)}
  {@const lanes=v.k==='carrot'?2:4}
  {@const clock=lanes*t}
  {@render whole(v.k,false)}
  {#each Array(lanes) as _,j (j)}
    {@const f=clock-j}
    {@const peel=ease(f,.08,.72)}
    {@const put=ease(f,.73,.96)}
    {@const y=-v.h+(j+.5)*2*v.h/lanes}
    {@const x=mix(v.r,v.l,peel)}
    {@const follow=v.k==='carrot'?y*Math.min(1,.08+Math.max(0,x)/78):y}
    {#if peel<1}
      <clipPath id="{id}-skin-{index}-{j}"><rect x={v.l} y={y-v.h/lanes-.04} width={Math.max(0,x-v.l)} height={2*v.h/lanes+.08}/></clipPath>
      <g clip-path="url(#{id}-skin-{index}-{j})">{@render whole(v.k,true)}</g>
    {/if}
    {#if peel>0}<g transform="translate({mix(x,v.l+7+(j%2)*18,put)} {mix(follow,v.h+4+(j%2)*5,put)}) scale({peel*(v.k==='carrot'?1:.68)} {peel})" fill="none">
      <path d="M0 0 q7 -5 16 -1 t17 0 q7 -5 12 -1" stroke={v.k==='carrot'?'#c37838':v.k==='potato'?'#a7774b':'#ac936d'} stroke-width="3.6"/>
      <path d="M1 -.7 q6 -4 13 -1" stroke="#ecd1a0" stroke-width="1"/>
    </g>{/if}
    {#if f>0 && f<1}<g transform="translate({x} {follow-16*(1-ease(f,0,.08)+ease(f,.76,.98))}) rotate(77) scale(.93)" opacity={ease(f,0,.055)-ease(f,.85,1)}>{@render peeler()}</g>{/if}
  {/each}
{/snippet}

{#snippet diced(v:typeof tubers[number],t:number)}
  {@const rows=v.ys.length-1}
  {@const cols=v.xs.length-1}
  {@const along=(rows-1)*part(t,0,.34)}
  {@const cross=(cols-1)*part(t,.37,.98)}
  {@const upper=v.ys[0]-7}
  {@const lower=v.ys[rows]+(rows-1)*5+3}
  <defs><g id="{id}-{v.k}">{@render whole(v.k,false)}</g></defs>
  {#each v.ys.slice(0,-1) as y,r (y)}
    {@const dy=Array.from({length:r},(_,j)=>5*ease(along,j+.71,j+.96)).reduce((a,b)=>a+b,0)}
    {@const height=v.ys[r+1]-y}
    {@const contact=.08+.64*(v.ys[r+1]+dy-upper)/(lower-upper)}
    {@const done=Math.max(0,Math.floor(cross+1-contact))}
    {@const freeCols=done>=cols-1?cols:done}
    {#if freeCols<cols}
      <clipPath id="{id}-{v.k}-{r}"><rect x={v.xs[freeCols]} {y} width={v.xs[cols]-v.xs[freeCols]} height={height}/></clipPath>
      <g transform="translate({v.x} {v.y+dy*v.s}) scale({v.s})"><use href="#{id}-{v.k}" clip-path="url(#{id}-{v.k}-{r})"/></g>
    {/if}
    {#each v.xs.slice(0,freeCols) as left,c (left)}
      {@const i=r*cols+c}
      {@const free=ease(cross,Math.min(c,cols-2)+contact,Math.min(c,cols-2)+contact+.20)}
      {@const sx=v.x+v.s*((left+v.xs[c+1])/2+(c-cols+1)*3*free)}
      {@const sy=v.y+v.s*(y+height/2+dy)}
      {@const at=intoCup.indexOf(i)}
      {@const load=at<4?0:1}
      {@const measured=v.k==='celeriac' && at>=0}
      {@const carry=measured?ease(p,.798+load*.101,.848+load*.101):0}
      {@const drop=measured?ease(p,.848+load*.101,.879+load*.101):0}
      {@const x=mix(sx,cupX+(at%2-.5)*12,carry)}
      {@const carryY=mix(sy,cupY-25+((at%4)<2?-3:3),carry)-26*Math.sin(Math.PI*carry)}
      {@const ty=cupY+11-Math.floor(at/2)*7.5}
      {@const small=(r===0||r===rows-1)&&(c===0||c===cols-1)?.77:1}
      <g transform="translate({x} {mix(carryY,ty,drop)}) scale({mix(v.s*small,.61,carry)})">{@render chunk(v.k,i)}</g>
    {/each}
  {/each}
  {#if t>0 && t<.355}
    {@const j=Math.min(rows-2,Math.floor(along))}
    {@const f=along-j}
    {@const swing=ease(f,.78,1)}
    {@const sweep=ease(f,.07,.71)-swing}
    {@const reverse=v.k==='potato'}
    <g transform="translate({v.x} {v.y}) scale({v.s})" opacity={ease(t,0,.016)-ease(t,.335,.355)}><ChefKnife transform="translate({mix(v.xs[0]-1,v.xs[cols]+1,reverse?1-sweep:sweep)} {v.ys[j+1]+5*j-19*(1-ease(f,0,.07)+swing)}) scale({reverse?.52:-.52} .52) translate(48 22)"/></g>
  {:else if t>=.355 && t<1}
    {@const j=Math.min(cols-2,Math.floor(cross))}
    {@const f=cross-j}
    <g transform="translate({v.x} {v.y}) scale({v.s})" opacity={ease(t,.355,.37)-ease(t,.97,1)}><ChefKnife transform="translate({mix(v.xs[j+1],v.xs[Math.min(j+2,cols-1)],ease(f,.82,1))} {mix(upper,lower,part(f,.08,.72)-ease(f,.73,.94))}) rotate(-104) scale(.52) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet greens()}
  {@const time=4*part(p,.61,.842)}
  {@const k=Math.min(3,Math.floor(time))}
  {@const f=time-k}
  {@const hit=k+Number(f>=.52)}
  {@const done=hit===4?5:hit}
  {@const move=ease(p,.85,.958)}
  <g transform="translate(258 157) scale(.39 .48)">{@render bowl()}</g>
  <defs><g id={id+'-tops'}>
    <path d="M-24 6Q-1 0 23 -4 M-16 5l11 -12 m8 8 9 -10" stroke="#829858" stroke-width="1.7"/>
    {#each [-21,-13,-6,2,10,19] as x,i (x)}<g transform="translate({x} {i%2?-6:2}) rotate({-17+6*i}) scale(1.22)">{@render leaf(i)}</g>{/each}
  </g></defs>
  {#if done<5}<clipPath id={id+'-leaves'}><rect x={leafEdges[done]} y="-17" width={27-leafEdges[done]} height="34"/></clipPath>
    <g transform="translate(177 145)"><use href="#{id}-tops" clip-path="url(#{id}-leaves)"/></g>{/if}
  {#if move>0 && move<1}<g transform="translate({mix(174,258,move)} {mix(148,151,move)-29*Math.sin(Math.PI*move)}) scale(.79)">{@render slotted()}</g>{/if}
  {#each leafEdges.slice(0,done) as left,i (left)}
    {@const release=ease(time,Math.min(i,3)+.52,Math.min(i,3)+.80)}
    {#each [-1,1] as side (side)}
      <g transform="translate({mix(177+(left+leafEdges[i+1])/2+(i-4)*1.7*release,248+i*4.4,move)} {mix(144+side*4.7,155+side*2,move)-29*Math.sin(Math.PI*move)}) rotate({i*32+side*18}) scale({mix(.62,.44,move)})">{@render leaf(i+2+(side+1))}</g>
    {/each}
  {/each}
  {#if p>=.609 && p<.85}<g opacity={ease(p,.609,.619)-ease(p,.837,.85)}><ChefKnife transform="translate({177+mix(leafEdges[k+1],leafEdges[Math.min(4,k+2)],ease(f,.82,1))} {152-29*(1-ease(f,.05,.52)+ease(f,.61,.82))}) rotate(-104) scale(.46) translate(48 22)"/></g>{/if}
{/snippet}

{#if step===4}
  <g transform="translate(-5 -28) scale(1.03 1.29)">{@render board()}</g>
  {@const active=Math.min(3,Math.max(0,Math.floor((p-.012)/.24)))}
  {#each produce as v,i (v)}{#if i!==active}<g transform="translate({v.x} {v.y}) scale({v.s})">{@render peelOne(v,i,i<active?1:0)}</g>{/if}{/each}
  {@const v=produce[active]}
  <g transform="translate({v.x} {v.y}) scale({v.s})">{@render peelOne(v,active,part(p,.012+active*.24,.252+active*.24))}</g>
{:else if step===5}
  <g transform="translate(-5 -30) scale(1.03 1.29)">{@render board()}</g>
  <g transform="translate(64 91) scale(.84)"><Slices kind="carrot" progress={part(p,.012,.31)}/></g>
  <g transform="translate(68 132) scale(.81)"><Slices kind="carrot" progress={part(p,.31,.61)}/></g>
  <g transform="translate(191 116) scale(.92)"><Slices kind="leek" progress={part(p,.61,.974)}/></g>
{:else if step===6}
  {@render board()}
  <g transform="translate({cupX} {cupY}) scale(.81)">{@render measuringCup(0)}</g>
  {#each [0,1] as j (j)}
    {@const approach=ease(p,.776+j*.101,.798+j*.101)}
    {@const carry=ease(p,.798+j*.101,.848+j*.101)}
    {@const drop=ease(p,.848+j*.101,.879+j*.101)}
    {@const away=ease(p,.875+j*.101,.898+j*.101)}
    {#if approach>0 && away<1}<g transform="translate({mix(158+50*j,cupX,carry)+12*away} {mix(120+20*(1-approach),cupY-20,carry)-26*Math.sin(Math.PI*carry)-20*away}) rotate({-17*ease(carry,.45,.9)-19*drop}) scale(.94 {1.38-.50*carry})" opacity={approach-away}>{@render slotted()}</g>{/if}
  {/each}
  {#each tubers as v,i (v)}{@render diced(v,part(p,i?.374:.01,i?.774:.368))}{/each}
  <path d="M{cupX+6} {cupY-15}h8 m-6 8h5 m-7 8h7 m-5 8h5" fill="none" stroke="#526a69" stroke-width="1.3"/>
  <rect x={cupX-18} y={cupY+21} width="36" height="16" rx="4" fill="#f7ecd5" stroke="#997e59" stroke-width="1"/>
  <text x={cupX} y={cupY+33} text-anchor="middle" stroke="none" fill="#584936" font-size="11" font-weight="bold">1 cup</text>
{:else if step===7}
  <g transform="translate(-12 35) scale(.52 .72)"><OnionPrep action="dice" progress={part(p,.013,.284)}/></g>
  <g transform="translate(114 14) scale(.66 .93)">{@render board()}</g>
  <g transform="translate(164 94) scale(.79)"><Slices kind="celery" progress={part(p,.29,.444)}/></g>
  <g transform="translate(166 121) scale(.79)"><Slices kind="celery" progress={part(p,.448,.605)}/></g>
  {@render greens()}
{/if}
