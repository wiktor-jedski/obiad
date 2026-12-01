<svelte:options namespace="svg" />
<script lang="ts">
  import Leftovers from './BreadOmeletteLeftovers.svelte';
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { pot } from './OssobucoFood.svelte';
  import { riceMound } from './LambBiryaniFood.svelte';
  import { meat, meatSites, thickest, kerisik, ribbon, wholeSpice, spices, portion } from './BeefRendangFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const loads=[[1,2],[6,7],[8,9]];
  const served=[[-29,-8],[-14,-10],[-42,-2],[-29,3],[-13,3],[-23,10]];
</script>

{#snippet bite(i:number)}
  {@render meat(1,1)}<g transform="translate(0 -5) scale(.5)">{@render kerisik(i)}<g transform="translate(8 4)">{@render ribbon(i)}</g></g>
{/snippet}
{#snippet serve()}
  {@const clock=3*part(p,.035,.83)}
  {@const n=Math.min(2,Math.floor(clock))}
  {@const f=clock-n}
  {@const focus=ease(p,.82,.99)}
  {@const scale=1+.44*focus}
  <g transform="translate({220-60*focus} {135-15*focus}) scale({scale}) translate(-220 -135)">
    <g transform="translate({83-110*focus} 100) scale(.59) translate(-160 -93)" opacity={1-focus}>
      {@render pot('#7e6753')}
      {#each spices as s,i (s)}<g transform="translate({160+s[1]} {93+s[2]}) rotate({(i%3-1)*21}) scale(.85)">{@render wholeSpice(s[0])}</g>{/each}
      {#each meatSites as m,i (m)}
        {@const batch=loads.findIndex(l=>l.includes(i))}
        {#if batch===-1 || clock<=batch+.15}<g transform="translate({160+m[0]} {93+m[1]}) rotate({(i%3-1)*8}) scale({i===thickest?1.06:.83})">{@render bite(i)}</g>{/if}
      {/each}
    </g>
    <g transform="translate(217 139) scale(1.09 1.22)">{@render plate()}</g>
    <g transform="translate(246 133) rotate(-8)">{@render riceMound(32,13,1)}</g>
    <g transform="translate(248 119) scale(.75)">{@render steam(p,.50)}</g>
    {#each loads as batch,b (batch)}
      {@const t=part(clock-b)}
      {@const take=ease(t,.15,.25)}
      {@const across=ease(t,.25,.71)}
      {@const tip=ease(t,.70,.79)}
      {@const place=ease(t,.72,.84)}
      {@const first=meatSites[batch[0]]}
      {@const second=meatSites[batch[1]]}
      {@const sourceX=83+.59*(first[0]+second[0])/2}
      {@const sourceY=100+.59*(first[1]+second[1])/2}
      {@const dx=mix(sourceX,217+served[b*2][0]+5,across)}
      {@const dy=mix(sourceY,139+served[b*2][1]-8,across)-48*Math.sin(across*Math.PI)}
      {#if b===n && clock<3}
        {@const reach=ease(f,.01,.15)-ease(f,.85,1)}
        <g transform="translate({dx+16*(1-reach)} {dy+3-24*(1-reach)}) rotate({-21-19*tip}) scale(.9)" opacity={Math.min(1,reach*5)}>{@render spoon()}</g>
      {/if}
      {#if t>.15}{#each batch as i,j (i)}
        {@const src=meatSites[i]}
        {@const end=served[b*2+j]}
        {@const x=mix(mix(83+.59*src[0],dx+(j?5:-5),take),217+end[0],place)}
        {@const y=mix(mix(100+.59*src[1],dy+(j?1:-1),take),139+end[1],place)}
        <g transform="translate({x} {y}) rotate({(i%3-1)*8+place*(j?12:-9)}) scale({mix(.59*(i===thickest?1.06:.83),.73,across)})">{@render bite(i)}</g>
      {/each}{/if}
    {/each}
    {#if clock>.72}<g transform="translate(189 117) scale(.83)">{@render steam(p,ease(clock,.72,1.32)*.65)}</g>{/if}
  </g>
{/snippet}

{#if step===18}{@render serve()}
{:else if step===19}
  <!-- Keep the shared lidded container and refrigerator motion; this recipe does not give a storage time limit. -->
  <clipPath id="{id}-fridge"><path d="M150 0H320V200H0V101H150Z"/></clipPath>
  <g clip-path="url(#{id}-fridge)"><Leftovers step={6} progress={p} leftovers={portion}/></g>
{/if}
