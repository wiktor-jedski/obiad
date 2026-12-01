<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { dill } from './CabbageSoupShchiFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { ingredient, bite, dillBits, type Dice } from './PotatoSaladOlivierSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  type Lane={kind:Dice; x:number; w:number; h:number; scale:number; n:number; ys:number[]};
  const rootRows=[97,132,164], proteinRows=[101,146];
  const roots:Lane[]=[
    {kind:'potato',x:72,w:48,h:32,scale:.66,n:3,ys:rootRows.slice(0,2)},
    {kind:'potato',x:139,w:48,h:32,scale:.66,n:3,ys:rootRows.slice(0,2)},
    {kind:'carrot',x:221,w:100,h:25,scale:.69,n:6,ys:rootRows}
  ];
  const proteins:Lane[]=[
    {kind:'egg',x:66,w:40,h:30,scale:.85,n:3,ys:proteinRows},
    {kind:'egg',x:119,w:40,h:30,scale:.85,n:3,ys:proteinRows},
    {kind:'sausage',x:215,w:102,h:38,scale:1.21,n:7,ys:[101]},
    {kind:'pickle',x:215,w:102,h:39,scale:1.13,n:7,ys:[146]},
  ];
  // The log and pickle share the same column boundaries so the crosscut passes through both.
  const seam=(lane:Lane,k:number)=>lane.x-lane.w/2+k*lane.w/lane.n;
  const lanes=$derived(step===3?roots:proteins);
  const rows=$derived(step===3?rootRows:proteinRows);
  const stations=$derived([...new Set(lanes.flatMap(l=>Array.from({length:l.n-1},(_,i)=>seam(l,i+1))))].sort((a,b)=>a-b));
  const total=$derived(rows.length+stations.length);
  const watch=$derived(part(p,.02,.97)*total);
  const beat=$derived(Math.min(total-1,Math.floor(watch)));
  const f=$derived(watch-beat);
  const left=35, right=281, top=73, bottom=184;
  const onionEdges=[46,58,70,82,94,106,118,130,142];
  const onionRows=[107,118,129,140];
  const herbCuts=[-20,-12,-4,4,12,20];
  const fronds=[[-6,-8,-6],[2,1,-2],[6,9,10]];
</script>

{#snippet cubes()}
  <g transform="translate(-16 -29) scale(1.1 1.3)">{@render board()}</g>
  {#each lanes as l (l)}
    {@const cell=l.w/l.n}
    <defs><g id="{id}-{l.kind}-{l.x}" transform="scale({l.scale})">{@render ingredient(l.kind)}</g></defs>
    {#each l.ys as y,r (y)}
      {@const slitBeat=rows.indexOf(y)}
      {@const opened=ease(watch-slitBeat,.05+.61*(right-seam(l,0))/(right-left),.15+.61*(right-seam(l,0))/(right-left))}
      <g transform="translate({l.x} {y})">
        {#if opened===0}
          <use href="#{id}-{l.kind}-{l.x}"/>
        {:else}
          {#each [-1,1] as side (side)}
            {@const gap=side*2*opened}
            {@const contact=.05+.61*(y+gap+(side<0?0:l.h*.5)-top)/(bottom-top)}
            {@const lastStation=Math.floor(watch-rows.length-contact)}
            {@const edge=stations[Math.min(lastStation,stations.length-1)]??-Infinity}
            {@const cut=Math.max(0,Math.floor((edge-seam(l,0))/cell+.0001))}
            {@const freed=cut>=l.n-1?l.n:cut}
            {#if freed<l.n}
              {@const start=-l.w/2+cell*freed}
              <clipPath id="{id}-{l.kind}-{l.x}-{r}-{side}"><rect x={start} y={side<0?-l.h/2:0} width={l.w/2-start} height={l.h/2}/></clipPath>
              <g transform="translate(0 {gap})"><use href="#{id}-{l.kind}-{l.x}" clip-path="url(#{id}-{l.kind}-{l.x}-{r}-{side})"/></g>
            {/if}
            {#each Array.from({length:freed},(_,i)=>i) as k (k)}
              {@const pass=rows.length+stations.indexOf(seam(l,Math.min(l.n-1,k+1)))}
              {@const apart=ease(watch-pass,contact,contact+.13)}
              {@const size=l.kind==='carrot'&&k===0?.73:.91}
              {@const x=-l.w/2+(k+.5)*cell-1.6*(l.n-1-k)*apart}
              <g transform="translate({x} {gap+side*(l.h*.19+2*apart)}) scale({size})">{@render bite(l.kind,k+r+(side>0?1:0))}</g>
            {/each}
          {/each}
        {/if}
      </g>
    {/each}
  {/each}
  {#if p<.975}
    {@const traverse=part(f,.05,.66)}
    {@const reset=ease(f,.69,1)}
    {@const along=beat<rows.length}
    {@const lastRow=beat===rows.length-1}
    {@const k=Math.max(0,beat-rows.length)}
    {@const x=along?mix(mix(right,left,traverse),lastRow?stations[0]:right,reset):mix(stations[k],stations[Math.min(k+1,stations.length-1)],reset)}
    {@const y=along?mix(rows[beat],lastRow?top:rows[Math.min(beat+1,rows.length-1)],reset):mix(mix(top,bottom,traverse),top,reset)}
    <g opacity={1-ease(p,.945,.975)}><ChefKnife transform="translate({x} {y-10*Math.sin(Math.PI*reset)}) rotate({along?-65-35*(lastRow?reset:0):-100}) scale(.48) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet herbs()}
  <g transform="translate(-5 17) scale(.66 .86)">{@render board()}</g>
  <defs>
    <linearGradient id="{id}-green"><stop stop-color="#f8efd5"/><stop offset=".38" stop-color="#b2cc89"/><stop offset="1" stop-color="#598749"/></linearGradient>
    <g id="{id}-stalk">
      <path d="M47 0q1 -5 10 -4l35 2 47 -3 -12 5 -34 3 -36 2q-10 1 -10 -5Z" fill="url(#{id}-green)" stroke="#66824e" stroke-width="1.25"/>
      <path d="m93 -1 46 -6 -11 4 -34 5" fill="#709a53" stroke="#5d8248" stroke-width="1"/>
    </g>
  </defs>
  {@const onions=7*part(p,.035,.49)}
  {@const station=Math.min(6,Math.floor(onions))}
  {@const chop=onions-station}
  {#each onionRows as y,r (y)}
    {@const contact=.06+.53*(y+5-92)/61}
    {@const cuts=Math.max(0,Math.floor(onions-contact)+1)}
    {@const freed=cuts>=7?8:cuts}
    {#if freed<8}
      <clipPath id="{id}-onions-{r}"><rect x={onionEdges[freed]} y="-9" width={142-onionEdges[freed]} height="18"/></clipPath>
      <g transform="translate(0 {y})"><use href="#{id}-stalk" clip-path="url(#{id}-onions-{r})"/></g>
    {/if}
    {#each onionEdges.slice(0,freed) as x,k (x)}
      {@const apart=ease(onions-Math.min(k,6),contact,contact+.15)}
      <g transform="translate({x+6-1.2*(7-k)*apart} {y+((r+k)%3-1)*2*apart}) rotate({(k%3-1)*19*apart})">{@render bite('onion',k<2?0:1)}</g>
    {/each}
  {/each}
  {#if p<.515}
    {@const down=part(chop,.06,.59)-ease(chop,.69,1)}
    {@const x=mix(onionEdges[station+1],onionEdges[Math.min(7,station+2)],ease(chop,.74,1))}
    <g opacity={1-ease(p,.49,.515)}><ChefKnife transform="translate({x} {92+61*down}) rotate(-100) scale(.44) translate(48 22)"/></g>
  {/if}
  <g transform="translate(161 20) scale(.48 .85)">{@render board()}</g>
  {@const t=herbCuts.length*part(p,.51,.95)}
  {@const stroke=Math.min(herbCuts.length-1,Math.floor(t))}
  {@const phase=t-stroke}
  <g transform="translate(236 126) scale(1.27)">
    <defs><g id="{id}-fronds">{#each fronds as h (h)}<g transform="translate({h[0]} {h[1]}) rotate({h[2]})">{@render dill()}</g>{/each}</g></defs>
    {#each [-32,...herbCuts] as start,j (start)}
      {@const end=herbCuts[j]??33}
      {@const done=ease(t-Math.min(j,herbCuts.length-1),.59,.85)}
      <clipPath id="{id}-dill{j}"><rect x={start} y="-31" width={end-start} height="60"/></clipPath>
      {#if done<1}
        <g opacity={1-done}><use href="#{id}-fronds" clip-path="url(#{id}-dill{j})"/></g>
      {/if}
      {#if done>0}
        {#each [-8,-2,4,10] as dy,i (dy)}
          <g opacity={done} transform="translate({(start+end)/2+((j+i)%3-1)*2.5*done} {dy-(start+end)*.17+(j%3-1)*2.4*done}) scale(1.23)">{@render dillBits(j*4+i)}</g>
        {/each}
      {/if}
    {/each}
    {#if p>.49 && p<.98}
      {@const draw=part(phase,.06,.59)}
      {@const reset=ease(phase,.67,.99)}
      <g opacity={ease(p,.49,.51)*(1-ease(p,.95,.98))}><ChefKnife transform="translate({mix(herbCuts[stroke],herbCuts[Math.min(herbCuts.length-1,stroke+1)],reset)} {-24+44*(draw-reset)}) rotate(-105) scale(.39) translate(48 22)"/></g>
    {/if}
  </g>
{/snippet}
{#if step===11}{@render herbs()}{:else}{@render cubes()}{/if}
