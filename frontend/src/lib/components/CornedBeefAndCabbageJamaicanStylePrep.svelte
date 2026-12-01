<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep, { peeledOnion } from './OnionPrep.svelte';
  import Dice from './ShakshukaDice.svelte';
  import { half } from './JamaicanSteamedCabbageFood.svelte';
  import { ribbon } from './CabbageAndMincedMeatCasseroleFood.svelte';
  import { plum } from './MediterraneanPastaSaladFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  let {step, progress:p}: {step:number; progress:number} = $props();
  const id = $props.id();
  const bands = Array.from({length:16}, (_,i) => -72+i*9);
  const plums = [113,201];
  const rows = [-24,-7,7,24];
</script>

{#snippet shred()}
  {@const t = 15*part(p,.035,.94)}
  {@const k = Math.min(14,Math.floor(t))}
  {@const f = t-k}
  {@const done = k+Number(f>=.53)}
  {@render board()}
  <g transform="translate(161 119)">
    <defs><g id="{id}-head">{@render half()}</g></defs>
    {#if done<15}
      <clipPath id="{id}-head-rest"><rect x={bands[done]} y="-50" width={74-bands[done]} height="99" /></clipPath>
      <use href="#{id}-head" clip-path="url(#{id}-head-rest)" />
    {/if}
    {#each bands as left,i (left)}
      {#if i<done || done===15}
        {@const released = ease(t,Math.min(i,14)+.53,Math.min(i,14)+.94)}
        {@const x = left+4.5-2.85*(15-i)*released+4*Number(i===15)*released}
        {@const length = .52+1.98*Math.sqrt(Math.max(0,1-((left+4.5)/71)**2))}
        {#if released<1}
          <clipPath id="{id}-sliver-{i}"><rect x={left} y="-50" width="9" height="99" /></clipPath>
          <g transform="translate({x-left-4.5} 0)" opacity={1-released}><use href="#{id}-head" clip-path="url(#{id}-sliver-{i})" /></g>
        {/if}
        {#if released>0}
          {#each [-1,1] as side (side)}
            <g opacity={released} transform="translate({x+2.7*side*released} {2*Math.sin(i)+3*side*released}) rotate({-84+5*Math.sin(i*2)+4*side}) scale({length*(1+.045*side)} .90)">{@render ribbon(i+(side+1)/2)}</g>
          {/each}
        {/if}
      {/if}
    {/each}
    {#if p<.982}
      {@const down = ease(f,.06,.53)-ease(f,.59,.83)}
      <g opacity={1-ease(p,.94,.982)}><ChefKnife transform="translate({bands[k+1]+(k<14?9*ease(f,.83,1):0)} {-47+91*down}) rotate(-92) scale(.46) translate(48 22)" /></g>
    {/if}
  </g>
{/snippet}

{#snippet chopTomatoes(t:number)}
  {@const score=2*part(t,.02,.49)}
  {@const cross=2*part(t,.51,.95)}
  {@const size=1.42}
  {@render board()}
  <defs><g id="{id}-plum">{@render plum()}</g></defs>
  {#each plums as cx,h (cx)}
      {@const hit=.08+.59*(cx+17*size-80)/152}
    <g transform="translate({cx} 119) scale({size})">
      {#if score<=hit}
        <use href="#{id}-plum" />
      {:else}
      {#each [0,1,2] as r (r)}
        {@const apart=ease(score,Math.min(r,1)+hit,Math.min(r,1)+hit+.23)}
        {@const dy=(r-1)*3*apart}
        {@const when=h+.06+.55*(rows[r+1]+dy+31)/62}
        {@const split=ease(cross,when,when+.23)}
        {#if split===0}
          <clipPath id="{id}-row{h}-{r}"><rect x="-20" y={rows[r]} width="40" height={rows[r+1]-rows[r]} /></clipPath>
          <g transform="translate(0 {dy})"><use href="#{id}-plum" clip-path="url(#{id}-row{h}-{r})" /></g>
        {:else}
        {#each [-1,1] as side (side)}
          <clipPath id="{id}-plum{h}-{r}-{side}"><rect x={side===1?0:-20} y={rows[r]} width="20" height={rows[r+1]-rows[r]} /></clipPath>
          <g transform="translate({(side*(8.5+3*(r%2))+(r-1)*2)*split} {dy+(r-1)*1.5*split}) rotate({side*(r===1?17:-14)*split} {side*7} {(rows[r]+rows[r+1])/2})">
            <g clip-path="url(#{id}-plum{h}-{r}-{side})"><use href="#{id}-plum"/>
              <g transform="scale({side} 1)" opacity={split}>
                <path d="M0 -20 Q9 -17 10 -4 Q12 11 1 20 L0 20Z" fill="#ef9369" stroke="#c8553d" stroke-width="1" />
                <path d="M2 -14 q6 4 5 9 l-3 -1z M4 -1 q5 4 1 9 l-2 -1Z M2 11 l3 2 -3 3Z" fill="#c75837" stroke="none" />
                <path d="m4 -9 1 1 m0 12 1 1 m-3 9 1 .8" stroke="#ffe0a2" stroke-width="1.7" />
              </g>
            </g>
          </g>
        {/each}
        {/if}
      {/each}
      {/if}
    </g>
  {/each}
  {#if t>0 && t<.50}
    {@const cut=Math.min(1,Math.floor(score))}
    {@const f=score-cut}
    {@const back=ease(f,.72,1)}
    <g opacity={ease(t,0,.02)-ease(t,.49,.50)}><ChefKnife transform="translate({80+152*(part(f,.08,.67)-back)} {119+size*(rows[cut+1]+(cut===0?14*back:0))-19*Math.sin(Math.PI*back)}) scale(-.53 .53) translate(48 22)" /></g>
  {:else if t>=.50 && t<.98}
    {@const k=Math.min(1,Math.floor(cross))}
    {@const f=cross-k}
    <g opacity={ease(t,.50,.51)-ease(t,.95,.98)}><ChefKnife transform="translate({plums[k]+(k===0?88*ease(f,.83,1):0)} {119+size*(-31+62*(part(f,.06,.61)-ease(f,.66,.83)))}) rotate(-99) scale(.44) translate(48 22)" /></g>
  {/if}
{/snippet}

{#if step===1}{@render shred()}
{:else}
  <!-- Return to the wide view: the two chopped plum tomatoes stay on their own board. -->
  {@const focus=ease(p,0,.055)-ease(p,.937,.995)}
  {@const first=ease(p,.305,.36)}
  {@const second=ease(p,.565,.618)}
  {@const x=80+160*first-80*second}
  {@const y=65+82*second}
  <g transform="translate(160 105) scale({1+(1-.40*second)*focus}) translate({-mix(160,x,focus)} {-mix(105,y,focus)})">
    <g transform="translate(80 65) scale(.55) translate(-160 -119)">
      {@render board()}
      {#each [100,212] as cx,i (cx)}
        {@const t=part(p,.048+i*.131,.178+i*.131)}
        <g transform="translate({cx} 119) scale({i===1?-.98:.98} .98)"><Dice kind="pepper" progress={t} knife={t>0 && t<1}/></g>
      {/each}
    </g>
    <g transform="translate(240 65) scale(.55) translate(-160 -119)">
      {#if p<=.36}{@render board()}{@render peeledOnion()}
      {:else}<OnionPrep action="dice" progress={part(p,.36,.565)} />{/if}
    </g>
    <g transform="translate(160 147) scale(.62) translate(-160 -119)">{@render chopTomatoes(part(p,.618,.937))}</g>
  </g>
{/if}
