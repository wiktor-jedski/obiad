<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Chilli from './ChiliConCarnePrep.svelte';
  import Shallots from './TiroleanDumplingsCuts.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const stalkRows = [96, 114, 132, 150];
  const lanes = [-8, -1.7, 1.7, 8];
  const steakRows = [101, 140];
  const edges = [-76, -50, -25, 0, 25, 50, 76];
  const columns = edges.slice(0, -1);
</script>

{#snippet blade(x: number, y: number, angle: number, size: number)}
  <ChefKnife transform="translate({x} {y}) rotate({angle}) scale({size}) translate(48 22)"/>
{/snippet}

{#snippet aromatics()}
  {@const chop = part(p,.23,.52)}
  {@const track = ease(p,.525,.61)}
  {@const wide = ease(p,.91,.985)}
  {@const scale = mix(1,.82,wide)}
  <clipPath id="{id}-discard"><rect x="22" y="78" width="65" height="84"/></clipPath>
  <g transform="translate({mix(160-300*track,128,wide)} {mix(115,56,wide)}) scale({scale}) translate(-160 -115)">
    <g display={p >= .23 ? 'inline' : 'none'} transform="translate({-5*(1-ease(chop,0,.13))} 0)"><Chilli step={5} progress={chop}/></g>
    <g display={chop < .19 ? 'inline' : 'none'} opacity={1-ease(chop,.05,.19)} transform="translate({-58*ease(chop,0,.19)} 0)" clip-path={p < .23 ? undefined : `url(#${id}-discard)`}><Chilli step={4} progress={.664*part(p,.007,.23)}/></g>
  </g>
  <g transform="translate({mix(460-300*track,190,wide)} {mix(115,145,wide)}) scale({scale}) translate(-160 -115)">
    <Shallots step={1} progress={.52*part(p,.61,.91)}/>
  </g>
{/snippet}

{#snippet springOnions()}
  {@const halve = part(p,.025,.225)}
  {@const trim = 8*part(p,.25,.945)}
  {@const pass = Math.min(7,Math.floor(trim))}
  {@const f = trim-pass}
  {@const tip = mix(54,263,part(f,.08,.72))}
  {@render board()}
  <defs>
    <linearGradient id="{id}-stalk" x1="0" x2="1"><stop stop-color="#fff5d5"/><stop offset=".24" stop-color="#d9e7bd"/><stop offset=".46" stop-color="#9bc67c"/><stop offset=".75" stop-color="#599649"/><stop offset="1" stop-color="#3f7946"/></linearGradient>
    <g id="{id}-onion">
      <path d="M-91 -1Q-93 -6 -85 -6Q-75 -6 -63 -3.4Q-32 -4 1 -3.2Q36 -3 87 -5L68 -1.6L90 .4Q69 3 35 3.2L-64 3.4Q-84 8.5 -90 4Z" fill="url(#{id}-stalk)" stroke="#668454" stroke-width="1.3"/>
      <path d="M-86 -2Q-80 -3 -70 -1.7M-45 -.6Q-14 -.8 15 -1M23 -.9Q47 -.7 68 -1.6" stroke="#d5e7ae" stroke-width="1.15" fill="none"/>
    </g>
  </defs>
  {#each stalkRows as y,r (y)}
    {@const separate = ease(halve,(y+5-77)/92,(y+5-77)/92+.1)}
    {#each [-1,1] as half (half)}
      {@const dx = half*6*separate}
      {#each [0,1,2] as lane (lane)}
        {@const finishX = half<0 ? 154 : 258}
        {@const contact = .08+.64*(finishX-54)/209}
        {@const moved = ease(trim,2*r+(lane===0?0:1)+contact,2*r+(lane===0?0:1)+contact+.14)}
        {@const dy = (lane===0?-3.2:lane===2?3.2:0)*moved}
        <clipPath id="{id}-s{r}-{half}-{lane}"><rect x={half<0?-94:0} y={lanes[lane]} width="94" height={lanes[lane+1]-lanes[lane]}/></clipPath>
        <g transform="translate({158+dx} {y+dy})"><use href="#{id}-onion" clip-path="url(#{id}-s{r}-{half}-{lane})"/></g>
      {/each}
    {/each}
  {/each}
  {#if p < .245}
    <g opacity={1-ease(p,.225,.245)}>{@render blade(158,77+92*halve-4*(1-ease(p,0,.025)),-104,.50)}</g>
  {:else if p < .99}
    {@const next = Math.min(pass+1,7)}
    {@const reset = ease(f,.77,1)}
    {@const y = stalkRows[Math.floor(pass/2)]+lanes[1+pass%2]}
    {@const nextY = stalkRows[Math.floor(next/2)]+lanes[1+next%2]}
    <g opacity={ease(p,.245,.255)-ease(p,.945,.99)}>{@render blade(mix(tip,54,reset),mix(y,nextY,reset)-22*Math.sin(Math.PI*reset)-14*(1-ease(f,0,.08)),-164,.37)}</g>
  {/if}
{/snippet}

{#snippet steaks()}
  {@const time = 5*part(p,.04,.925)}
  {@const pass = Math.min(4,Math.floor(time))}
  {@const f = time-pass}
  <g style="filter: hue-rotate(-32deg) saturate(.72)">{@render board()}</g>
  <defs>
    <g id="{id}-steak" stroke="#955e56" stroke-width="1.5">
      <path d="M-73 -3Q-72 -12 -51 -13Q-32 -18 -14 -13Q5 -16 22 -12Q48 -16 66 -8Q79 -2 72 8Q62 17 45 13Q25 16 6 12Q-9 16 -34 11Q-54 15 -69 8Q-76 6 -73 -3Z" fill="#ce887f"/>
      <path d="M-70 -7Q-57 -14 -40 -12Q-21 -10 -10 -12Q-26 -6 -46 -7Q-60 -9 -70 -4Z M6 7Q19 2 31 4Q45 9 61 3Q49 12 33 8Q17 5 6 10Z" fill="#f1d0bc" stroke="none"/>
      <path d="M-63 2q17 -6 33 0t35 -2q14 -6 25 -4m10 -1 18 2M-43 7q16 -5 26 -.5" fill="none" stroke="#ebb1a0" stroke-width="2"/>
      <path d="M-68 7Q-54 11 -43 9M-2 9Q13 7 19 9M47 11l13 -2" fill="none" stroke="#a65f57" stroke-width="1.4"/>
    </g>
  </defs>
  {#each steakRows as y,r (y)}
    {@const hit = .08+.57*(y+14-76)/84}
    {#each columns as left,c (left)}
      {@const cut = Math.min(4,c)+hit}
      {@const apart = ease(time,cut,cut+.20)}
      {@const right = edges[c+1]}
      <clipPath id="{id}-meat{r}-{c}"><rect x={left} y="-22" width={right-left} height="44"/></clipPath>
      <g transform="translate({160+(c===5?5:-(5-c)*4.3)*apart} {y+(c%2?1:-1)*1.5*apart})" clip-path="url(#{id}-meat{r}-{c})">
        <use href="#{id}-steak" transform="scale({r?-1:1} 1)"/>
        {#if apart>0 && c<5}<path d="M{right-1} -10v19" stroke="#9b655c" stroke-width="1.4" opacity={apart}/>{/if}
      </g>
    {/each}
  {/each}
  {#if p<.985}<g opacity={1-ease(p,.925,.985)}>{@render blade(160+mix(edges[pass+1],edges[Math.min(pass+2,5)],ease(f,.85,1)),76+84*(part(f,.08,.65)-ease(f,.68,.85)),-104,.51)}</g>{/if}
{/snippet}

{#if step===1}{@render aromatics()}{:else if step===3}{@render springOnions()}{:else if step===4}{@render steaks()}{/if}
