<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep, { peeledOnion } from './OnionPrep.svelte';
  import { egg } from './MushroomCroquetteFood.svelte';
  import { board, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { plate, bubbles } from './PierogiFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const eggs = [77,132,187,242];
  const xEdges = [-19,-5,6,19];
  const yEdges = [-27,0,27];
  const columns = [0,1,2], rows = [0,1];
  const stations = eggs.flatMap(x => [x-5,x+6]);
  const onions = [[78,.51,.71],[236,.73,.93]];
  const tilt = [[-53,32,57],[39,-51,28]];
  const tipX = $derived(mix(254,51,ease(p,.016,.143)));
  const cuts = $derived(part(p,.16,.47)*stations.length);
  const index = $derived(Math.min(stations.length-1,Math.floor(cuts)));
  const beat = $derived(cuts-index);
  const pan = $derived(ease(p,.461,.529));
  const across = $derived(ease(p,.704,.754));
  const overview = $derived(ease(p,.927,.995));
  const scale = $derived(mix(mix(1,1.53,pan),.99,overview));
  const cameraX = $derived(mix(mix(160,mix(78,236,across),pan),160,overview));
  const cameraY = $derived(mix(mix(61,148,pan),101,overview));
</script>

<defs>
  <g id="{id}-white">{@render egg(false)}</g>
  <g id="{id}-shell">{@render egg(true)}</g>
  <clipPath id="{id}-top-shell"><path d="M-20 -28 H20 V1 l-8 -3 -5 5 -7 -5 -6 4 -8 -4 -6 3Z" /></clipPath>
  <clipPath id="{id}-base-shell"><path d="M20 1 l-8 -3 -5 5 -7 -5 -6 4 -8 -4 -6 3 V28 H20Z" /></clipPath>
  <clipPath id="{id}-pot"><path d="M5 0 H315 V112 H221 A61 15.7 0 0 1 99 112 H5Z" /></clipPath>
  {#each rows as row (row)}
    {#each columns as col (col)}
      <clipPath id="{id}-tile-{row}-{col}"><rect x={xEdges[col]} y={yEdges[row]} width={xEdges[col+1]-xEdges[col]} height={yEdges[row+1]-yEdges[row]} /></clipPath>
    {/each}
  {/each}
  <clipPath id="{id}-onion-result"><rect x="80" y="94" width="99" height="65" /></clipPath>
</defs>

{#if step===5}
  {@const lower=ease(p,.025,.42)}
  {@const lift=ease(p,.42,.67)}
  {@const boil=ease(p,.46,.85)}
  {@render burner(160,168,.8)}<SoupVessel fill="#99bfc2" />
  <g clip-path="url(#{id}-pot)">
    {#each [-34,-11,11] as dx,i (dx)}
      <g transform="translate({160+dx} {115+(i%2)*2}) rotate({[-17,8,19][i]}) scale(.54)" opacity=".68"><use href="#{id}-shell" /></g>
    {/each}
    {#if lift<1}<g transform="translate({194+27*lift} {69+53*lower-39*lift}) rotate({-17*lower+11*lift}) scale(.64)" opacity={1-ease(lift,.58,1)}>{@render spoon()}</g>{/if}
    <g transform="translate(193 {61+54*lower}) rotate(-14) scale(.54)" opacity={1-.32*ease(lower,.78,1)}><use href="#{id}-shell" /></g>
  </g>
  <path d="M111 111 q9 3 19 1 m8 8 q17 3 29 -1 m6 -10 q10 2 22 -1" stroke="#c1dfdf" stroke-width="1.5" fill="none" />
  {@render bubbles(p,boil)}<g opacity={boil*.8}>{@render steam(158,90,p)}</g>
{:else if step===6}
  {@render board()}
  <g transform="translate(160 65) scale(.76 .69)">{@render plate()}</g>
  {#each eggs as x (x)}<g transform="translate({x} 122)"><use href="#{id}-white" /></g>{/each}
  {#each eggs as x,i (x)}
    {#each [-1,1] as side (side)}
      {@const peel=ease(p,(i*.21)+(side===1?.06:.01),(i*.21)+(side===1?.31:.24))}
      {@const lift=Math.sin(peel*Math.PI)}
      <g transform="translate({mix(x,128+i*19+side*6,peel)+side*10*lift} {mix(122,63+(i%2)*3,peel)-13*lift+side*9*lift}) rotate({side*(48+17*i)*peel})">
        <g clip-path="url(#{id}-{side<0?'top':'base'}-shell)"><use href="#{id}-shell" /></g>
      </g>
    {/each}
  {/each}
{:else}
<g transform="translate(160 {mix(120,100,pan)}) scale({scale}) translate({-cameraX} {-cameraY})">
  <g transform="translate(0 -61)" opacity={1-pan*(1-overview)}>
  {@render board()}
  {#each eggs as x,i (x)}
    {@const open=ease(x-tipX,4,19)}
    {@const first=ease(cuts,2*i+.50,2*i+.88)}
    {@const second=ease(cuts,2*i+1.50,2*i+1.88)}
    <g transform="translate({x} 122)">
      {#if open===0}<use href="#{id}-white" />
      {:else}
        <!-- Keep the untouched egg tiles fixed; tip only detached pieces away from the blade. -->
        {#each rows as row (row)}
          {#each columns as col (col)}
            {@const freed=col===0?first:second}
            {@const dx=(col-1)*(7+2*row)*freed+(row===0?-2:2)*freed}
            {@const dy=(row===0?-1:1)*(3*open+(3+((col+i)%3)*2)*freed)}
            <g transform="translate({dx} {dy}) rotate({tilt[row][col]*freed} {(xEdges[col]+xEdges[col+1])/2} {row===0?-10:11})">
              <g clip-path="url(#{id}-tile-{row}-{col})">
                <use href="#{id}-white" />
                <ellipse cy={row===0?-1:1} rx="10" ry={3*open+6*(col===2?second:first)} fill="#edbd4c" stroke="#d5a843" stroke-width=".7" opacity={open} />
              </g>
            </g>
          {/each}
        {/each}
      {/if}
    </g>
  {/each}
  {#if p<.159}
    <g opacity={1-ease(p,.145,.159)}><ChefKnife transform="translate({tipX} {122-11*(1-ease(p,0,.016))-16*ease(p,.143,.159)}) rotate(-14) scale(.50) translate(48 22)" /></g>
  {:else if p<.49}
    {@const down=ease(beat,.035,.5)-ease(beat,.55,.81)}
    {@const x=mix(stations[index],stations[Math.min(index+1,stations.length-1)],ease(beat,.81,1))}
    <g opacity={ease(p,.159,.171)-ease(p,.467,.49)}><ChefKnife transform="translate({x} {118+31*down}) rotate(-105) scale(.77) translate(48 22)" /></g>
  {/if}
  </g>

  {#each onions as [x,start,end] (x)}
    {@const t=part(p,start,end)}
    <g transform="translate({x} 148) scale(.58) translate(-160 -120)" opacity={pan}>
      {#if t===0}{@render board()}{@render peeledOnion()}
      {:else if t===1}
        {@render board()}
        <g clip-path="url(#{id}-onion-result)"><OnionPrep action="dice" progress={1} /></g>
      {:else}<OnionPrep action="dice" progress={t} />{/if}
    </g>
  {/each}
</g>
{/if}
