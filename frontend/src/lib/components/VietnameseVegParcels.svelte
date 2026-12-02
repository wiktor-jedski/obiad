<svelte:options namespace="svg" />
<script lang="ts">
  import ChickenBreast from './ChickenBreast.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { burner, ripples } from './CarbonaraFood.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate } from './PierogiFood.svelte';
  import { part, ease, mix } from './ZucchiniKitchen.svelte';
  import Shredding from './ChickenSaladWithMushroomsAndBaconChicken.svelte';
  import PacketSoak from './DrunkenNoodlesPadKeeMaoPrep.svelte';
  import RiceNoodlePrep from './RiceNoodlePrep.svelte';
  import Prep from './VietnameseVegParcelsPrep.svelte';
  import Wrappers from './VietnameseVegParcelsWrappers.svelte';
  import Roll from './VietnameseVegParcelsRoll.svelte';
  import Serve from './VietnameseVegParcelsServe.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

<g stroke="#413d34" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}
    {@const move=ease(p,.13,.43)}
    {@const cook=ease(p,.43,.75)}
    {@const x=mix(69,191,move)}
    {@const y=mix(111,108,move)-44*Math.sin(Math.PI*move)}
    {@const grip=ease(p,.035,.13)-ease(p,.43,.54)}
    <defs><filter id="{id}-pale" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values=".74 0 0 0 .24 0 .65 0 0 .36 0 0 .59 0 .39 0 0 0 1 0"/></filter></defs>
    <g transform="translate(69 114) scale(.79 1.1)" opacity={1-ease(p,.36,.53)}>{@render plate()}</g>
    {@render burner(191,169,.62)}<g transform="translate(31 -4)"><SoupVessel fill="#a5ccd0"/></g>
    <g transform="translate({x} {y}) scale(.79 {.60-.26*move}) translate(-153 -122)">
      {#if cook<1}<ChickenBreast/>{/if}{#if cook>0}<g filter="url(#{id}-pale)" opacity={cook}><ChickenBreast cooked/></g>{/if}
    </g>
    {#if move>.91}<g opacity={ease(move,.91,1)}><ellipse cx="191" cy="108" rx="61" ry="15.4" fill="#8bbdc5" stroke="none" opacity=".25"/><g transform="translate(191 108)">{@render ripples(p,.53)}</g></g>{/if}
    {#if p<.55}<g transform="translate({x+23*ease(p,.43,.55)} {y-24*(1-grip)}) scale(.74)" opacity={1-ease(p,.44,.55)}>{@render tongs(1-grip)}</g>{/if}
    <g opacity=".66">{@render steam(200,88,p)}</g>
    <g transform="translate(174 107) scale(.91) translate(-171 -134)">{@render thermometer(.68+.32*part(p,.71,.96),'74°C')}</g>
  {:else if step===2}
    <Shredding step={4} progress={part(p,.10,.98)}/>
    <g opacity={.55*(1-ease(p,0,.11))}>{@render steam(162,91,p)}</g>
  {:else if (step>=3 && step<=5) || step===10}<Prep {step} progress={p}/>
  {:else if step===6 || step===7}<Wrappers {step} progress={p}/>
  {:else if step===8}<PacketSoak step={1} progress={p}/><text x="71" y="137" text-anchor="middle" fill="#dbc9a6" stroke="none" font-size="12">50 g</text>
  {:else if step===9}<RiceNoodlePrep action="drain" minutes={2} progress={p}/>
  {:else if step===11 || step===12}<Roll {step} progress={p}/>
  {:else if step>=13 && step<=16}<Serve {step} progress={p}/>{/if}
</g>
