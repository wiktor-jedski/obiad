<svelte:options namespace="svg" />
<script lang="ts">
  import type { Snippet } from 'svelte';
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import BonnetCore from './JamaicanSteamedCabbagePrep.svelte';
  import { pepperHalf, pepperPlug, pepperNotch } from './JamaicanSteamedCabbageFood.svelte';
  import { whole, pepperInterior } from './RatatouilleFood.svelte';
  import { onion as scallion } from './MangoChowFood.svelte';
  import { thigh } from './PolloEnSalsaFood.svelte';
  import { potato } from './PierogiFood.svelte';
  import { thymeLeaf } from './FishStewWithRouilleFood.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { pot, lid } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { chicken, root, herbs, aromatic } from './JamaicanCurryChickenRecipeFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bounds=[0,.18,.36,.53,.70,1];
  const stages=[0,1,2,3,4];
  const camera=$derived(ease(p,.167,.194)+ease(p,.347,.374)+ease(p,.517,.544)+ease(p,.687,.714));
  const col3=[-58,-18,18,58], col4=[-58,-29,0,29,58], row2=[-33,0,33], row3=[-33,-10,11,33];
  const garlicColumns=[-58,-39,-13,13,39,58];
  function rowOffset(beat:number,row:number,cuts:number) {
    let dy=0;
    for(let j=0;j<cuts;j++) dy+=(j<row?2.7:-2.7)*ease(beat,j+.66,j+.80);
    return dy;
  }
  const rings=[-54,-37,-20,-3,14,31,46,57];
</script>

{#snippet rawThigh()}<g transform="scale(2.23 2.19)">{@render thigh(0)}</g>{/snippet}
{#snippet russet()}<g transform="scale(1.54 1.31)">{@render potato(true)}</g>{/snippet}
{#snippet bell()}{@render pepperInterior(id,0,1)}{/snippet}
{#snippet cloves()}{#each [-39,-13,13,39] as x (x)}<g transform="translate({x} 3) rotate({x>0?8:-6}) scale(.57 .84)">{@render whole('garlic')}</g>{/each}{/snippet}
{#snippet bonnet()}<g transform="scale(1.8 1.66)" clip-path="url(#{id}-plugless)">{@render pepperHalf()}</g>{/snippet}

<!-- Keep adjoining, uncut material in one clip until the knife clears that cut. -->
{#snippet grid(t:number,key:string,food:Snippet,xs:number[],ys:number[],bite:'chicken'|'potato'|null=null)}
  {@const hCuts=ys.length-2}
  {@const vCuts=xs.length-2}
  {@const H=hCuts*part(t,.035,.43)}
  {@const V=vCuts*part(t,.45,.935)}
  {@const rowsCut=Math.min(hCuts,Math.floor(H+.34))}
  <defs><g id="{id}-{key}">{@render food()}</g></defs>
  {#each ys.slice(1,rowsCut+2) as boundary,r (boundary)}
    {@const top=ys[r]}
    {@const bottom=r===rowsCut?ys[ys.length-1]:boundary}
    {@const dy=rowOffset(H,r,hCuts)}
    {@const hit=.10+.56*(bottom+dy+43)/86}
    {@const colsCut=Math.min(vCuts,Math.max(0,Math.floor(V+1-hit)))}
    {#each xs.slice(1,colsCut+2) as edge,c (edge)}
      {@const left=xs[c]}
      {@const right=c===colsCut?xs[xs.length-1]:edge}
      {@const cx=(left+right)/2}
      {@const cy=(top+bottom)/2}
      {@const free=c<colsCut || colsCut===vCuts}
      {@const away=free?ease(V,Math.min(c,vCuts-1)+hit,Math.min(c,vCuts-1)+hit+.14):0}
      {@const dx=(c===vCuts?4:-4*(vCuts-c))*away}
      {@const tilt=((c*13+r*21)%33-16)*away}
      <clipPath id="{id}-{key}-{r}-{c}"><rect x={left} y={top} width={right-left} height={bottom-top}/></clipPath>
      <g transform="translate({dx} {dy+((c+r)%3-1)*3*away}) rotate({tilt} {cx} {cy})">
        {#if !bite || away<1}<g clip-path="url(#{id}-{key}-{r}-{c})" opacity={bite?1-away:1}><use href="#{id}-{key}"/></g>{/if}
        {#if bite && away>0}<g transform="translate({cx} {cy}) scale({bite==='chicken'?1.61:1.26} {bite==='chicken'?1.53:1.37})" opacity={away}>
          {#if bite==='chicken'}{@render chicken(0,0)}{:else}{@render root(0)}{/if}
        </g>{/if}
      </g>
    {/each}
  {/each}
  {#if t>0 && t<.44}
    {@const n=Math.min(ys.length-3,Math.floor(H))}
    {@const f=H-n}
    {@const lift=ease(f,.69,.86)}
    {@const back=ease(f,.73,1)}
    <g opacity={ease(t,0,.03)-ease(t,.423,.44)}><ChefKnife transform="translate({mix(58,-58,part(f,.10,.66)-back)} {mix(ys[n+1]+n*2.7,ys[Math.min(n+2,hCuts)]+Math.min(n+1,hCuts-1)*2.7,back)-10*(1-ease(f,0,.1))-9*lift*(1-back)}) rotate(-39) scale(.51) translate(48 22)"/></g>
  {:else if t>=.44 && t<.98}
    {@const n=Math.min(xs.length-3,Math.floor(V))}
    {@const f=V-n}
    {@const walk=ease(f,.80,1)}
    <g opacity={ease(t,.44,.455)-ease(t,.935,.98)}><ChefKnife transform="translate({mix(xs[n+1],xs[Math.min(n+2,vCuts)],walk)} {-43+86*(part(f,.10,.66)-ease(f,.72,.90))}) rotate(-62) scale(.46) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet chopScallions(t:number)}
  {@const n=rings.length-2}
  {@const beat=n*part(t,.04,.94)}
  {@const k=Math.min(n-1,Math.floor(beat))}
  {@const f=beat-k}
  <defs><g id="{id}-stalks">{#each [-18,0,18] as y (y)}<g transform="translate(0 {y}) scale(1 .60)">{@render scallion()}</g>{/each}</g></defs>
  {#each rings.slice(1) as right,c (right)}
    {@const left=rings[c]}
    <clipPath id="{id}-stalk-{c}"><rect x={left} y="-32" width={right-left} height="64"/></clipPath>
    {#each [-18,0,18] as y,r (y)}
      {@const cut=Math.min(c,n-1)}
      {@const at=.1+.54*(y+39)/78}
      {@const open=ease(beat,cut+at,cut+at+.17)}
      {@const dx=(c===n?4:-(n-c)*3.2)*open}
      <g transform="translate({dx} 0)"><clipPath id="{id}-row{c}-{r}"><rect x="-60" y={y-10} width="122" height="18"/></clipPath>
        <g clip-path="url(#{id}-row{c}-{r})"><use href="#{id}-stalks" clip-path="url(#{id}-stalk-{c})"/></g>
        {#if open>0}<ellipse cx={c===n?left:right} cy={y-.7} rx={1.6*open} ry={c===n?1.7:2.6} fill="#d5e0a1" stroke="#62864d" stroke-width=".8"/>{/if}
      </g>
    {/each}
  {/each}
  {#if t<.98}<g opacity={1-ease(t,.94,.98)}><ChefKnife transform="translate({mix(rings[k+1],rings[Math.min(k+2,n)],ease(f,.83,1))} {-39+78*(part(f,.10,.64)-ease(f,.66,.85))}) rotate(-69) scale(.50) translate(48 22)"/></g>{/if}
{/snippet}

{#snippet aromaticBowl(withThyme:boolean)}
  {@render bowl()}
  {#each herbs as s (s.i)}{#if withThyme || s.i%8!==7}<g transform="translate({58*s.x} {10*s.y}) rotate({s.angle}) scale(1.05)">{@render aromatic(s.i)}</g>{/if}{/each}
{/snippet}

{#if step===1}
  <defs><clipPath id="{id}-plugless"><path d={pepperNotch}/></clipPath></defs>
  {#each stages as station (station)}
    {@const x=320*(station-camera)}
    {@const t=part(p,bounds[station]+(station?.013:0),bounds[station+1]-(station===4?.008:.013))}
    <g transform="translate({x} 0)" display={Math.abs(x)<320?'inline':'none'}>
      {#if station===0}<OnionPrep action="dice" progress={t}/>
      {:else if station<4}{@render board()}
        <g transform="translate(157 122) scale(1.09)">
          {#if station===1}{@render chopScallions(t)}{:else if station===2}{@render grid(t,'bell',bell,col4,row3)}{:else}{@render grid(t,'garlic',cloves,garlicColumns,row2)}{/if}
        </g>
      {:else}
        <g display={t<.41?'inline':'none'}><BonnetCore step={5} progress={part(t,0,.41)}/></g>
        {#if t>=.41}
          {@render board()}
          <g transform="translate(84 53) scale(.64)">{@render bowl()}{#each herbs as s (s.i)}{#if s.i%8!==5 && s.i%8!==7}<g transform="translate({57*s.x} {9*s.y}) scale(1.2)">{@render aromatic(s.i)}</g>{/if}{/each}</g>
          <g transform="translate(248 96) rotate(25) scale(1.94)">{@render pepperPlug()}</g>
          <g transform="translate(165 119) scale(1.08 1.17)">{@render grid(part(t,.41,.985),'bonnet',bonnet,col4,row3)}</g>
        {/if}
      {/if}
    </g>
  {/each}
{:else if step===2}
  {@const beat=3*part(p,.035,.95)}
  <g transform="translate(157 130) scale(1.24)">{@render aromaticBowl(false)}</g>
  {#each [0,1,2] as j (j)}
    {@const f=part(beat-j)}
    {@const pull=ease(f,.15,.78)}
    {@const fy=61+13*j}
    {@const left=115-90*pull}
    <path d="M{left} {fy+1} q31 3 55 0 l43 -3" fill="none" stroke="#747447" stroke-width="2.3"/>
    {#each [0,1,2,3,4,5] as k (k)}{#each [-1,1] as side (side)}
      {@const dx=18+12*k}
      {@const fall=part(pull,(dx-8)/90,(dx-8)/90+.16)}
      {@const x=mix(Math.max(123,left+dx),132+15*j+k*3+side*2,fall)}
      {@const y=mix(fy+2*side-k*.35,127-5*j+side*3+(k%2)*2,fall*fall)}
      <g transform="translate({x} {y}) rotate({side*32+fall*(12*k-27)}) scale(1.35)">{@render thymeLeaf(0)}</g>
    {/each}{/each}
    {#if beat>=j && beat<j+1}<g transform="translate(123 {fy-19*(1-ease(f,0,.14))-22*ease(f,.83,1)}) rotate(-24) scale(.86)" opacity={ease(f,0,.10)-ease(f,.86,1)}>{@render fork()}</g>{/if}
  {/each}
{:else if step===3}
  <g style:filter="hue-rotate(155deg) saturate(.62)">{@render board()}</g>
  {#each (p<.49?[1,0]:[0,1]) as i (i)}
    <g transform="translate({i?214:101} {i?123:115}) scale(.90)">{@render grid(part(p,.01+i*.48,.49+i*.48),'meat'+i,rawThigh,col3,row2,'chicken')}</g>
  {/each}
{:else if step===12}
  <g transform="translate(53 33) scale(.34) translate(-160 -93)">
    {@render burner(160,177,.45)}{@render pot()}<g transform="translate(160 93) scale(1 1.24)">{@render lid()}</g>{@render steam(85,82,p)}
  </g>
  {@render board()}
  <g transform="translate(159 119) scale(1.17 1.07)">{@render grid(p,'russet',russet,col4,row2,'potato')}</g>
{/if}
