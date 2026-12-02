<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Onion from './ThaiRiceNoodleSaladPrep.svelte';
  import { sprig } from './ChickenCouscousFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { ring } from './PotatoSaladFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const fine=[-44,-29,-23,-17,-11,-5,1,7,13,19,25,31,44], rough=[-44,-17,-1,15,44];
  const cuts=[-48,-37,-30,-23,-16,-9,-2,5,12,19,26,33,40,48];
  const ys=[101,114,127,140], herbs=[[-3,-7,-13],[4,1,13],[-4,8,-8]];
  const bands=[-34,-15,-6,3,12,34];
  const flakes=sites((fine.length-1)*(bands.length-1)).sort((a,b)=>a.x-b.x);
</script>

{#snippet chopping(x:number,y:number,t:number,edges:number[],size=.51)}
  {@const k=Math.min(edges.length-3,Math.floor(t))}
  {@const f=t-k}
  <g opacity={ease(t,0,.1)-ease(t,edges.length-2-.13,edges.length-2)}>
    <ChefKnife transform="translate({x+mix(edges[k+1],edges[Math.min(k+2,edges.length-2)],ease(f,.85,1))} {y+60*(part(f,.08,.68)-ease(f,.70,.85))}) rotate(-103) scale({size}) translate(48 22)"/>
  </g>
{/snippet}
{#snippet parsley(coarse:boolean,t:number)}
  {@const cross=coarse?0:(bands.length-2)*part(p,.825,.967)}
  {@const x=coarse?136:224}
  {@const e=coarse?rough:fine}
  {@const count=e.length-2}
  {@const setAside=coarse?ease(p,.72,.95):0}
  <defs><g id="{id}-bunch">
    {#if coarse}{@render sprig()}{:else}{#each herbs as s (s)}<g transform="translate({s[0]} {s[1]}) rotate({s[2]})">{@render sprig()}</g>{/each}{/if}
  </g></defs>
  {#each e.slice(1) as right,c (right)}
    {@const at=Math.min(c,count-1)+.65}
    {@const open=ease(t,at,at+.30)}
    {@const dx=(c-(count/2))*(coarse?6.6:1.55)*open}
    {@const dy=coarse?(c%2?2.4:-2.4)*open:0}
    {@const shift=ease(setAside,c*.06,.72+c*.06)}
    <clipPath id="{id}-piece{c}"><rect x={e[c]} y="-32" width={right-e[c]} height="63"/></clipPath>
    <g transform="translate({x+dx+95*shift} {126+dy-23*shift-16*Math.sin(shift*Math.PI)})">
      {#if coarse}
        <g transform="rotate({((c%3)-1)*12*open} {(right+e[c])/2} 0)" clip-path="url(#{id}-piece{c})"><use href="#{id}-bunch"/></g>
      {:else}
        {#each bands.slice(0,-1) as top,r (top)}
          {@const contact=Math.min(r,bands.length-3)+.09+.57*(right+dx+60)/120}
          {@const free=ease(cross,contact,contact+.20)}
          {@const cx=(e[c]+right)/2}
          {@const cy=(top+bands[r+1])/2}
          {@const flake=flakes[c*(bands.length-1)+r]}
          <clipPath id="{id}-herb{r}-{c}"><rect x="-45" y={top} width="90" height={bands[r+1]-top}/></clipPath>
          <g transform="translate({mix(cx,42*flake.x-dx,free)} {mix(cy,24*flake.y,free)}) rotate({2*flake.angle*free}) translate({-cx} {-cy})" clip-path="url(#{id}-herb{r}-{c})"><use href="#{id}-bunch" clip-path="url(#{id}-piece{c})"/></g>
        {/each}
      {/if}
    </g>
  {/each}
  {#if t>0 && t<count}{@render chopping(x,91,t,e)}{/if}
  {#if cross>0 && cross<bands.length-2}
    {@const k=Math.floor(cross)}
    {@const f=cross-k}
    <g opacity={ease(f,0,.09)-ease(f,.73,1)}><ChefKnife transform="translate({x-60+120*part(f,.09,.66)} {126+bands[k+1]-13*(1-ease(f,0,.09)+ease(f,.72,1))}) rotate(174) scale(.54) translate(48 22)"/></g>
  {/if}
{/snippet}
{#if step===16}
  {@const reserve=ease(p,.82,.98)}
  <g transform="translate({41*reserve} {-12*reserve}) scale({1-.18*reserve})"><Onion step={7} progress={part(p,0,.82)}/></g>
{:else if step===15}
  {@render board()}
  <g transform="translate(231 104) scale(.74 .86)">{@render plate()}</g>
  {@render parsley(true,3*part(p,.035,.68))}
{:else if step===14}
  {@const time=(cuts.length-2)*part(p,.018,.50)}
  {@render board()}
  <!-- Keep one intact sprig away from the three being minced. -->
  <g transform="translate(247 54) scale(.57)">{@render plate()}<g transform="rotate(-8)">{@render sprig()}</g></g>
  <defs><linearGradient id="{id}-stalk" x1="0" x2="1"><stop stop-color="#f9efce"/><stop offset=".35" stop-color="#dce7aa"/><stop offset=".65" stop-color="#70a75e"/><stop offset="1" stop-color="#3f7746"/></linearGradient>
    <g id="{id}-onion"><path d="M-45 0Q-45 -5 -36 -5Q-25 -5 -19 -3Q7 -4 45 -4Q32 -.8 12 .2L43 2Q25 5 5 3L-23 3Q-34 7 -41 5Z" fill="url(#{id}-stalk)" stroke="#74865a" stroke-width="1.15"/><path d="M-40 0l11 -2 M14 0l21 -2" fill="none" stroke="#b6c998" stroke-width="1.1"/></g>
  </defs>
  {#each ys as y,r (y)}
    {@const hit=.08+.60*(y+4-88)/60}
    {#each cuts.slice(1) as right,c (right)}
      {@const split=ease(time,Math.min(c,cuts.length-3)+hit,Math.min(c,cuts.length-3)+hit+.23)}
      {@const center=(cuts[c]+right)/2}
      <clipPath id="{id}-sc{r}-{c}"><rect x={cuts[c]} y="-8" width={right-cuts[c]} height="16"/></clipPath>
      <g transform="translate({115+(c-6)*2*split} {y+(c%2-.5)*1.8*split})">
        {#if split<1}<g clip-path="url(#{id}-sc{r}-{c})" opacity={1-split}><use href="#{id}-onion"/></g>{/if}
        {#if split>0}<g transform="translate({center} 0) rotate({(c%3-1)*11}) scale(.70 .83)" opacity={split}>{@render ring(c<5?0:1)}</g>{/if}
      </g>
    {/each}
  {/each}
  {@render parsley(false,(fine.length-2)*part(p,.51,.815))}
  {#if time>0 && time<cuts.length-2}{@render chopping(115,88,time,cuts,.54)}{/if}
{/if}
