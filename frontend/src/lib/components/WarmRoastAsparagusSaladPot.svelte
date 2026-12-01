<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { whole } from './PotatoSaladFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { bubbles } from './PierogiFood.svelte';
  import { mix, part, ease, sieve } from './ZucchiniKitchen.svelte';
  import { metalTray, spear, tomatoHalf, roll, spears, tomatoes, rolls } from './WarmRoastAsparagusSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const potatoes=[3,5,5,3].flatMap((count,row)=>Array.from({length:count},(_,col)=>({
    row,col,x:(col-(count-1)/2)*20+2*(row%2),y:(row-1.5)*6.7,a:(row*31+col*13)%31-15
  })));
</script>

{#if step===12}
  {@const hot=ease(p,.08,.51)}
  {@const probe=ease(p,.63,.79)}
  {@const lift=ease(p,.81,.95)}
  <g transform="translate(71 68) scale(.51) translate(-160 -92)"><KitchenOven heat={1} setting="200°C" door={0}>
    <g transform="translate(160 109) scale(.63 .25) translate(-160 -115)">{@render metalTray()}
      {#each spears as s (s)}<g transform="translate({s[0]} {s[1]}) rotate({s[2]}) scale(.7)">{@render spear(.5)}</g>{/each}
      {#each tomatoes as s (s)}<g transform="translate({s[0]} {s[1]}) scale(.85)">{@render tomatoHalf(.5)}</g>{/each}
      {#each rolls as s (s)}<g transform="translate({s[0]} {s[1]}) scale(.7)">{@render roll(.5)}</g>{/each}
    </g>
  </KitchenOven></g>
  <g transform="translate(42 4)">
    {@render burner(160,172,hot)}<SoupVessel fill="#a7cdd0"/>
    {#each potatoes as v,i (v)}
      <g transform="translate({160+v.x} {111+v.y+hot*Math.sin(24*p+i)*1.1-(i===7?29*lift:0)}) rotate({v.a}) scale(.40)">{@render whole()}</g>
    {/each}
    <ellipse cx="160" cy="113.8" rx="60" ry="13" fill="#badfdf" opacity=".24" stroke="none"/>
    {@render bubbles(p,hot)}<g opacity={hot}>{@render steam(141,88,p)}</g>
    {#if p>.54}<g transform="translate({160+potatoes[7].x} {111+potatoes[7].y-44*(1-probe)-29*lift}) scale(.78)" opacity={ease(p,.54,.65)}>{@render fork()}</g>{/if}
  </g>
{:else if step===16}
  {@const tip=ease(p,.04,.32)}
  {@const away=ease(p,.78,.96)}
  {@const angle=53*tip}
  {@const a=angle*Math.PI/180}
  {@const lipX=129-163*away}
  {@const lipY=76-32*away}
  {@const flow=ease(p,.18,.31)-ease(p,.65,.79)}
  {@const water=1-ease(p,.20,.77)}
  <path d="M61 169 h45 q7 16 22 16 h105 q17 0 24 -16 h22" fill="none" stroke="#839b9e" stroke-width="3"/>
  <g transform="translate(195 128)">{@render sieve()}</g>
  {#if flow>0}<path d="M{lipX} {lipY} Q154 79 175 {mix(lipY+2,126,flow)}" fill="none" stroke="#80bdcc" stroke-width={9*flow}/><path d="M{lipX} {lipY} Q154 79 176 {mix(lipY+2,125,flow)}" fill="none" stroke="#cce6e4" stroke-width={2.8*flow}/>{/if}
  <g transform="translate({lipX} {lipY}) rotate({angle}) scale(.72) translate(-223 -112)">
    <SoupVessel fill="#a2a8a2"/>
    {#if water>0}<ellipse cx={160+61*(1-water)} cy="112" rx={61*water} ry={15.5*Math.sqrt(water)} fill="#9cc6cc" stroke="none"/>{/if}
  </g>
  {#each potatoes as v,i (v)}
    {@const at=.24+i*.024}
    {@const slide=ease(p,at-.14,at)}
    {@const drop=part(p,at,at+.19)}
    {@const x=.72*(-63+v.x)*(1-slide)}
    {@const y=.72*(v.y-1)*(1-slide)}
    {@const startX=lipX+x*Math.cos(a)-y*Math.sin(a)}
    {@const startY=lipY+x*Math.sin(a)+y*Math.cos(a)}
    <g transform="translate({mix(startX,195+v.x*.95,drop)} {mix(startY,124+v.y*.79,drop*drop)}) rotate({v.a+angle*(1-drop)}) scale({mix(.30,.39,drop)})">{@render whole()}</g>
  {/each}
  <g opacity={ease(p,.26,.38)-ease(p,.76,.98)} fill="#a8d7dc" stroke="none">
    {#each [-27,-15,-3,11,23] as x,i (x)}
      {@const fall=(p*4+i*.23)%1}
      <ellipse cx={195+x} cy={159+23*fall} rx="1.7" ry="3.3" opacity={Math.sin(Math.PI*fall)}/>
    {/each}
  </g>
  <g opacity={ease(p,.42,.8)*.72}>{@render steam(191,109,p)}</g>
{/if}
