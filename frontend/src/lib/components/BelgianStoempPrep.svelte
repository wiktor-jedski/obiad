<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep, { peeledOnion } from './OnionPrep.svelte';
  import { onionHalf } from './MejadraOnion.svelte';
  import SavoyCuts from './PorkChopsInMustardCreamSauceCabbage.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { potato } from './PierogiFood.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { shower, whole } from './RatatouilleFood.svelte';
  import { head } from './CabbageRollFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { piece, onion } from './BelgianStoempFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const tubers=[[69,106],[135,115]];
  const cloves=[[57,146],[96,144],[135,147]];
  const lanes=[-24,0,24];
  const food=[[93,105,.90],[154,138,.80],[199,100,.48],[244,119,.49],[211,151,.50]];
  const cols=[-40,-11,11,40];
  const rows=[-34,0,26];
  const cloveCols=[-29,-7,7,28], cloveRows=[-34,-4,26];
  const halves=[73,184], slices=[-2,10,23,37,51,64,77];
  function blade(stroke:number,f:number) {
    const i=Math.floor(stroke/3), pass=stroke%3, [x,y,size]=food[i];
    const xs=i<2?cols:cloveCols, ys=i<2?rows:cloveRows;
    const down=ease(f,.04,.55)-ease(f,.63,.86);
    return pass===0
      ? [x+size*mix(xs[3],xs[0],ease(f,.04,.55)),y+size*ys[1]-14*(1-down),-13]
      : [x+size*xs[pass],y+size*mix(-28,ys[2],down),-95];
  }
</script>

{#snippet peel()}
  {@const passes=6*part(p,.015,.35)}
  {@const n=Math.min(5,Math.floor(passes))}
  {@const f=passes-n}
  {@const sweep=ease(f,.04,.68)}
  {@const reset=ease(f,.74,1)}
  <g transform="translate(-5 10) scale(.67 .92)">{@render board()}</g>
  <g transform="translate(174 47) scale(.43 .65)"><OnionPrep action="peel" progress={part(p,.70,.97)} /></g>
  {#each tubers as c,i (c)}
    <g transform="translate({c[0]} {c[1]}) scale(.78)">
      {@render potato()}
      {#each lanes as x,k (x)}
        {@const stripped=ease(passes-i*3-k,.04,.68)}
        {@const drop=ease(passes-i*3-k,.68,.99)}
        <clipPath id="{id}-skin{i}-{k}"><rect x={x-12.1} y={-25+51*stripped} width="24.2" height="52" /></clipPath>
        <g clip-path="url(#{id}-skin{i}-{k})">{@render potato(true)}</g>
        {#if stripped>0}<path transform="translate({x+6*drop} {-24+50*stripped+5*drop}) rotate({-24*drop})" d="M0 0 q-6 -4 -4 -10 t-6 -7" pathLength="1" stroke-dasharray="{stripped} 2" stroke="#b48254" stroke-width="3.8" fill="none" />{/if}
      {/each}
    </g>
  {/each}
  {#if p<.38}
    {@const now=tubers[Math.floor(n/3)]}
    {@const next=tubers[Math.floor(Math.min(5,n+1)/3)]}
    <g transform="translate({mix(now[0]+.78*lanes[n%3],next[0]+.78*lanes[Math.min(5,n+1)%3],reset)} {mix(now[1]+.78*(-27+53*sweep),next[1]-21,reset)-8*Math.sin(Math.PI*reset)}) scale(1.05)" opacity={1-ease(p,.35,.38)}>{@render peeler()}</g>
  {/if}
  {#each cloves as c,i (c)}
    {@const t=part(p,.36+i*.108,.467+i*.108)}
    {@const lift=ease(t,.15,.86)}
    <g transform="translate({c[0]} {c[1]}) scale(.54)" stroke="#a78b63">
      {@render whole('garlic')}
      <g transform="translate({19*lift} {8*lift-22*Math.sin(Math.PI*lift)}) rotate({46*lift} 9 10) scale(1 {1-.50*lift})">
        <path d="M-5 -29 Q12 -24 19 -12 Q28 2 17 11 Q6 20 -12 15 Q-17 11 -19 6 Q-9 5 -10 -4 Q-14 -14 -5 -29Z" fill="#d5b29d" stroke="#a17d6b" />
        <path d="M-1 -21 Q15 -10 12 4 M-5 -12 Q3 -3 0 8" fill="none" stroke="#f8ddc4" stroke-width="1.7" />
      </g>
      {#if t>0 && t<1}<g opacity={ease(t,0,.12)-ease(t,.87,1)}><ChefKnife transform="translate({4+21*lift} {-2+6*lift-20*Math.sin(Math.PI*lift)}) rotate(-39) scale(.69) translate(48 22)" /></g>{/if}
    </g>
  {/each}
{/snippet}

{#snippet cut()}
  {@const strokes=part(p,.035,.94)*15}
  {@const active=Math.min(14,Math.floor(strokes))}
  {@const f=strokes-active}
  {@const transit=ease(f,.86,1)}
  {@const here=blade(active,f)}
  {@const next=blade(Math.min(active+1,14),0)}
  {@render board()}
  {#each food as c,i (c)}
    {@const potatoCut=i<2}
    {@const ys=potatoCut?rows:cloveRows}
    {@const xs=potatoCut?cols:cloveCols}
    {@const t=strokes-i*3}
    <g transform="translate({c[0]} {c[1]}) scale({c[2]})">
      <defs><g id="{id}-base{i}">{#if potatoCut}{@render potato()}{:else}{@render whole('garlic')}{/if}</g></defs>
      {#each ys.slice(0,-1) as y,r (y)}
        {@const dy=(r===0?-2:3)*ease(t,.55,.88)}
        {#each xs.slice(0,-1) as x,k (x)}
          {@const release=ease(t,1+Math.min(1,k)+.55,1+Math.min(1,k)+.91)}
          {@const dx=((k-1)*6+(r===0?-3:3))*release}
          {@const cx=potatoCut?(k-1)*23:(k-1)*14}
          {@const cy=(r===0?-1:1)*(potatoCut?10:9)}
          <clipPath id="{id}-cell{i}-{r}-{k}"><rect {x} {y} width={xs[k+1]-x} height={ys[r+1]-y}/></clipPath>
          <g transform="translate({dx} {dy+release*(r===0?-2:2)}) rotate({(k*19+r*31-25)*release} {cx} {cy})">
            {#if release<1}<g clip-path="url(#{id}-cell{i}-{r}-{k})" opacity={1-release}><use href="#{id}-base{i}" /></g>{/if}
            {#if release>0}<g transform="translate({cx} {cy})" opacity={release}>{@render piece(potatoCut?k:11)}</g>{/if}
          </g>
        {/each}
      {/each}
    </g>
  {/each}
  {#if p<.99}<g opacity={1-ease(p,.94,.99)}>
    <ChefKnife transform="translate({mix(here[0],next[0],transit)} {mix(here[1],next[1],transit)-10*ease(p,.94,.99)}) rotate({mix(here[2],next[2],transit)}) scale(.46) translate(48 22)" />
  </g>{/if}
{/snippet}

{#snippet sliceOnion(t:number)}
  {@const open=ease(t,.12,.25)}
  {@const settle=ease(open,.50,1)}
  {@const chops=10*part(t,.26,.95)}
  {@const active=Math.min(9,Math.floor(chops))}
  {@const f=chops-active}
  {@const down=ease(f,.04,.54)-ease(f,.63,.88)}
  {@const site=(n:number)=>halves[Math.floor(n/5)]+slices[n%5+1]}
  {@render board()}
  {#each halves as x,h (x)}
    {#if settle<1}
      <clipPath id="{id}-bulb{h}"><rect x={h?148:98} y="74" width="50" height="81" /></clipPath>
      <g transform="translate({mix(148,x+36,open)} 115) rotate({(h?-68:68)*open}) translate(-148 -115)" opacity={1-settle}>
        <g clip-path="url(#{id}-bulb{h})">{@render peeledOnion()}</g>
      </g>
    {/if}
    {#if settle>0}
      {@const time=chops-5*h}
      {@const done=Math.max(0,Math.min(5,Math.floor(time+.46)))}
      <g transform="translate({x} 135)" opacity={settle}>
        {#if done<5}
          <clipPath id="{id}-half{h}"><rect x={slices[done]} y="-52" width="81" height="60" /></clipPath>
          <g clip-path="url(#{id}-half{h})">{@render onionHalf()}</g>
        {/if}
        {#each slices.slice(1) as right,k (right)}
          {#if k<done || done===5}
            {@const turn=ease(time,Math.min(k,4)+.54,Math.min(k,4)+.94)}
            {@const cx=(slices[k]+right)/2}
            {@const dx=(-14+k*2)*turn}
            {#if turn<1}
              <clipPath id="{id}-slice{h}-{k}"><rect x={slices[k]} y="-52" width={right-slices[k]} height="60" /></clipPath>
              <g transform="translate({dx} {3*turn})" opacity={1-turn}><g clip-path="url(#{id}-slice{h}-{k})">{@render onionHalf()}</g></g>
            {/if}
            <g transform="translate({cx+dx} {k%2?7:-9}) rotate({(k%3-1)*22}) scale({.9+.3*Math.sin(k*Math.PI/5)})" opacity={turn}>{@render onion(0,0)}</g>
          {/if}
        {/each}
      </g>
    {/if}
  {/each}
  {#if t>0 && t<1}
    {@const travel=ease(t,.18,.26)}
    <g opacity={ease(t,0,.03)-ease(t,.95,1)}>
      <ChefKnife transform="translate({mix(148,mix(site(active),site(Math.min(active+1,9)),ease(f,.86,1)),travel)} {mix(78+70*(ease(t,.03,.12)-ease(t,.14,.22)),82+58*down,travel)}) rotate(-89) scale(.57) translate(48 22)" />
    </g>
  {/if}
{/snippet}

{#snippet rinse()}
  {@const flow=ease(p,.035,.14)-ease(p,.61,.72)}
  {@const lift=ease(p,.66,.80)}
  {@const swing=13*Math.sin(2*Math.PI*part(p,.10,.65))+3*Math.sin(3*Math.PI*part(p,.78,.96))}
  {@render basin()}
  <g transform="translate({160+swing} {136-14*lift})">
    <g transform="scale(1.3 .86)">{@render colander()}</g>
    <g transform="translate(0 -20) rotate({-11+16*ease(p,.15,.59)}) scale(.88 .78)">
      {@render head()}
      <path d="M-18 6 Q-11 -.5 0 -.5 Q11 -1 18 5 Q14 11 5 13 L3 18 Q-2 20 -7 17 L-7 12 Q-13 12 -18 6Z" fill="#d6dba9" stroke="#94a672" />
      <path d="M-38 -19 q4 -4 7 -3 m37 -8 q4 -2 6 0 m17 30 q4 -4 7 -3" fill="none" stroke="#d5e8ce" stroke-width="2.8" opacity={ease(p,.14,.42)} />
    </g>
  </g>
  {@render shower(148,39,41,flow)}
  {#each [-34,-12,6,25,40] as x,i (x)}
    {@const q=(p*6+i*.21)%1}
    <path d="M0 -3 q-4 5 -1 6 q3.5 .4 1 -6Z" transform="translate({160+swing+x} {161-14*lift+q*(14+12*lift)})" fill="#97c7cf" stroke="#6b9ba8" stroke-width=".65" opacity={(ease(p,.12,.23)-ease(p,.84,.99))*Math.sin(q*Math.PI)} />
  {/each}
{/snippet}

{#if step===1}{@render peel()}
{:else if step===2}{@render cut()}
{:else if step===5}{@render rinse()}
{:else if step===6}
  {@const change=ease(p,.45,.57)}
  {@const rest=ease(p,.90,.99)}
  {@const focus=mix(change,.5,rest)}
  <g transform="translate({mix(112,80,focus)} {mix(120,126,focus)}) scale({mix(.78,.51,focus)}) translate(-160 -117)"><SavoyCuts step={16} progress={part(p,.015,.46)} /></g>
  <g transform="translate({mix(258,211,focus)} {mix(126,120,focus)}) scale({mix(.43,.75,focus)}) translate(-160 -117)">{@render sliceOnion(part(p,.50,.96))}</g>
{/if}
