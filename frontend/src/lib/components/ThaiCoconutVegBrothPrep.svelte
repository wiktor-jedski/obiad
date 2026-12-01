<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { carrot, carrotShape } from './BeefStewFood.svelte';
  import { napa } from './CabbageKimchiFood.svelte';

  let { step, progress: p }: {step: number; progress: number} = $props();
  const id = $props.id();
  const onion = $derived(step === 4);
  const rows = $derived(onion ? [103,129,155] : [107,150]);
  const lanes = $derived(onion ? [0,1,2] : [0,1,2,3,4]);
  const halves = [0,1];
  const x0 = 84;
  const xMid = 70;
  const cabbageEdges = [-4,9,22,35,48,61,74,87,100,113,126];
  const cabbageSlices = cabbageEdges.slice(0,-1);

  // Parallel cuts leave even matchsticks and shorter pieces at the tapered tip.
  function edge(i:number) {
    return (2*i/lanes.length-1)*(onion ? 6.7 : 14) - (onion ? .6 : 0);
  }
</script>

{#snippet scallion()}
  <path d="M0 0 Q1 -8 12 -7 Q21 -6 33 -4 Q58 -3 80 -5 L138 -6 L142 -5 Q116 -1 81 1 L51 3 Q29 3 19 6 Q1 12 0 0Z" fill="url(#{id}-shaft)" stroke="#799062" stroke-width="1.15"/>
  <path d="M66 -1 Q101 -1 143 5 Q131 7 110 5 L74 3Z" fill="#6b9b58" stroke="#527847" stroke-width="1.1"/>
  <path d="M4 -2 Q7 -5 12 -4 M20 -2 L50 -.7" stroke="#fff6d8" fill="none" stroke-width="1.6"/>
{/snippet}

{#snippet sticks()}
  {@const cross = part(p,.025,.22)}
  {@const crossY = mix(82,174,cross)}
  {@const cuts = rows.length*(lanes.length-1)}
  {@const time = cuts*part(p,.28,.96)}
  {@const current = Math.min(cuts-1,Math.floor(time))}
  {@const f = time-current}
  {@const next = Math.min(cuts-1,current+1)}
  {@const returnStroke = ease(f,.77,1)}
  {@const tip = mix(mix(154,-12,part(f,.08,.70)),154,returnStroke)}
  <defs>
    <linearGradient id="{id}-shaft"><stop stop-color="#f9efce"/><stop offset=".25" stop-color="#e1e9be"/><stop offset=".55" stop-color="#99bb72"/><stop offset="1" stop-color="#437c49"/></linearGradient>
    <g id="{id}-whole">{#if onion}{@render scallion()}{:else}{@render carrot()}{/if}</g>
    {#if !onion}<clipPath id="{id}-carrot"><path d={carrotShape}/></clipPath>{/if}
    {#each halves as h (h)}<clipPath id="{id}-half{h}"><rect x={h ? xMid : -3} y="-23" width={h ? 76 : xMid+3} height="46"/></clipPath>{/each}
    {#each lanes as i (i)}
      {@const top = i===0 ? -23 : edge(i)}
      <clipPath id="{id}-stick{i}"><rect x="-3" y={top} width="149" height={(i===lanes.length-1 ? 23 : edge(i+1))-top}/></clipPath>
      <clipPath id="{id}-remaining{i}"><rect x="-3" y={top} width="149" height={23-top}/></clipPath>
    {/each}
  </defs>
  {#each rows as y,r (y)}
    {@const opened = ease(crossY,y+(onion?7:13),y+(onion?18:24))}
    {#each halves as h (h)}
      {@const atContact = .08+.62*(154-(h ? xMid+9 : -12))/166}
      {@const local = time-r*(lanes.length-1)}
      {@const done = Math.max(0,Math.min(lanes.length-1,Math.floor(local+1-atContact)))}
      <g transform="translate({x0+(h?9:-9)*opened} {y})">
        {#if done<lanes.length-1}
          <g clip-path="url(#{id}-half{h})"><use href="#{id}-whole" clip-path="url(#{id}-remaining{done})"/></g>
        {/if}
        {#each lanes as i (i)}
          {#if i<done || done===lanes.length-1}
            {@const release = ease(local,Math.min(i,lanes.length-2)+atContact,Math.min(i,lanes.length-2)+atContact+.23)}
            {@const dy = (i===lanes.length-1 ? 2 : -(lanes.length-1-i)*(onion?3.7:2.65))*release}
            <g transform="translate({(i%2?1:-1)*(onion?1.3:4)*release} {dy})"><g clip-path="url(#{id}-half{h})"><g clip-path="url(#{id}-stick{i})">
              <use href="#{id}-whole"/>
              {#if !onion}
                <g clip-path="url(#{id}-carrot)" opacity={release}>
                  {#if i>0}<path d="M-3 {edge(i)+.7}h149" stroke="#ffd28a" stroke-width="1.5"/>{/if}
                  {#if i<lanes.length-1}<path d="M-3 {edge(i+1)-.55}h149" stroke="#c67537" stroke-width="1.1"/>{/if}
                </g>
              {/if}
            </g></g></g>
          {/if}
        {/each}
      </g>
    {/each}
  {/each}
  {#if p<.28}
    {@const lift = ease(p,.22,.28)}
    <g opacity={1-lift}><ChefKnife transform="translate({x0+xMid} {crossY-33*lift}) rotate(-105) scale(.60) translate(48 22)"/></g>
  {:else if p<.997}
    {@const r = Math.floor(current/(lanes.length-1))}
    {@const n = Math.floor(next/(lanes.length-1))}
    {@const boundary = current%(lanes.length-1)+1}
    {@const nextBoundary = next%(lanes.length-1)+1}
    {@const yy = mix(rows[r]+edge(boundary),rows[n]+edge(nextBoundary),returnStroke)}
    {@const hover = 1-ease(f,0,.08)+Math.sin(Math.PI*returnStroke)}
    <g opacity={1-ease(p,.96,.997)}><ChefKnife transform="translate({x0+tip} {yy-16*hover}) rotate(-16) scale(.6) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet cabbage()}
  {@const time = (cabbageSlices.length-1)*part(p,.03,.95)}
  {@const n = Math.min(cabbageSlices.length-2,Math.floor(time))}
  {@const f = time-n}
  {@const done = Math.min(cabbageSlices.length-1,Math.floor(time+.45))}
  <defs>
    <g id="{id}-napa">{@render napa(0,.52)}</g>
    <clipPath id="{id}-head"><rect x={cabbageEdges[done]} y="-54" width="145" height="106"/></clipPath>
  </defs>
  <g transform="translate(119 125) scale(1.1 .98)">
    {#if done<cabbageSlices.length-1}<use href="#{id}-napa" clip-path="url(#{id}-head)"/>{/if}
    {#each cabbageSlices as left,i (left)}
      {#if i<done || done===cabbageSlices.length-1}
        {@const released = ease(time,Math.min(i,cabbageSlices.length-2)+.55,Math.min(i,cabbageSlices.length-2)+.88)}
        <clipPath id="{id}-cross{i}"><rect x={left} y="-54" width={cabbageEdges[i+1]-left} height="106"/></clipPath>
        <g transform="translate({(i===cabbageSlices.length-1?3:(i-cabbageSlices.length)*4.5)*released} {(i%3-1)*2.3*released})"><use href="#{id}-napa" clip-path="url(#{id}-cross{i})"/></g>
      {/if}
    {/each}
  </g>
  {#if p<.99}
    {@const depth = part(f,.08,.55)-ease(f,.63,.85)}
    {@const x = mix(cabbageEdges[n+1],cabbageEdges[Math.min(cabbageSlices.length-1,n+2)],ease(f,.82,1))}
    <g opacity={1-ease(p,.95,.99)}><ChefKnife transform="translate({119+1.1*x} {86+72*depth}) rotate(-105) scale(.63) translate(48 22)"/></g>
  {/if}
{/snippet}

{@render board()}
{#if step===2}{@render cabbage()}{:else}{@render sticks()}{/if}
