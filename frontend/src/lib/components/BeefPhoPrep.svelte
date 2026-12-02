<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import GingerPeel from './KidneyBeanCurryPrep.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { chilli } from './SpaghettiAllaPuttanescaFood.svelte';
  import { onion } from './SteakVietnameseNoodleSaladFood.svelte';
  import { ring } from './LaksaKingPrawnNoodlesFood.svelte';
  import { aromatic, centers, definitions, pieces, rootEdges } from './BeefPhoFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const rows=[99,121,145];
  const columns=Array.from({length:16},(_,i)=>i);
</script>

{#snippet blade(x:number,y:number,a:number,k:number)}
  <ChefKnife transform="translate({x} {y}) rotate({a}) scale({k}) translate(48 22)"/>
{/snippet}
{#if step===2}
  {@const pan=ease(p,.42,.55)}
  <g transform="translate({mix(109,79,pan)} {mix(124,101,pan)}) scale({mix(.78,.50,pan)}) translate(-148 -117)"><OnionPrep action="peel" progress={part(p,.035,.43)}/></g>
  <g transform="translate({mix(248,211,pan)} {mix(93,126,pan)}) scale({mix(.46,.79,pan)}) translate(-148 -119)"><GingerPeel step={1} progress={part(p,.54,.97)}/></g>
{:else if step===3}
  {@const halve=ease(p,.216,.32)}
  {@const across=part(p,.33,.54)}
  {@const chops=2*part(p,.60,.94)}
  {@render board()}{@render definitions(id)}
  {#each pieces as i (i)}
    {#if i<4}
      {@const side=i%2?1:-1}
      {@const depth=i<2?-1:1}
      {@const quarter=ease(across,i%2?.94:.43,i%2?1:.59)}
      {@const settle=ease(p,.54,.59)}
      <g transform="translate(100 118) scale(.91) translate({centers[i][0]+side*11*halve} {centers[i][1]+depth*(7*quarter+3*settle)}) rotate({depth*side*7*quarter})">{@render aromatic(id,i,quarter)}</g>
    {:else}
      {@const j=i-4}
      {@const away=ease(chops,Math.min(j,1)+.57,Math.min(j,1)+.91)}
      <g transform="translate(223 117) scale(.96) translate({centers[i][0]+(j-1)*11*away} {centers[i][1]+(j===1?3:-2)*away}) rotate({(j-1)*8*away})">{@render aromatic(id,i,away)}</g>
    {/if}
  {/each}
  {#if p<.316}<g opacity={1-ease(p,.24,.315)}>{@render blade(100,mix(74,149,part(p,.04,.216)),-99,.60)}</g>
  {:else if p<.595}<g opacity={ease(p,.31,.33)-ease(p,.545,.59)}>{@render blade(mix(47,152,across),118,177,.58)}</g>
  {:else if p<.985}
    {@const n=Math.min(1,Math.floor(chops))}
    {@const f=chops-n}
    <g opacity={ease(p,.594,.615)-ease(p,.94,.98)}>{@render blade(223+.96*mix(rootEdges[n+1],rootEdges[Math.min(2,n+2)],ease(f,.80,1)),85+51*(part(f,.03,.57)-ease(f,.66,.85)),-101,.59)}</g>
  {/if}
{:else if step===10}
  {@const cuts=15*part(p,.035,.95)}
  {@const n=Math.min(14,Math.floor(cuts))}
  {@const f=cuts-n}
  {@render board()}
  <defs>
    <linearGradient id="{id}-stem"><stop stop-color="#f3efd0"/><stop offset=".24" stop-color="#e1e9b9"/><stop offset=".54" stop-color="#87b46d"/><stop offset="1" stop-color="#477b43"/></linearGradient>
    <g id="{id}-scallion"><path d="M1 -2q1 -3 10 -3l27 2L116 -4l4 2L66 1l54 1l-.5 3l-67 -2l-39 1q-11 3 -13 -2Z" fill="url(#{id}-stem)" stroke="#79925b" stroke-width="1.1"/><path d="M8 -1q20 -1 36 1l65 -2.6" stroke="#d5e0a6" stroke-width="1.2" fill="none"/></g>
    <g id="{id}-chilli"><g transform="translate(65 3) scale(2.40 1.55)">{@render chilli()}</g></g>
    {#each columns as c (c)}<clipPath id="{id}-col{c}"><rect x={c*8-1} y="-15" width="8" height="30"/></clipPath>{/each}
  </defs>
  {#each rows as y,r (y)}
    {@const contact=.04+.55*(y+4-73)/81}
    {#each columns as c (c)}
      {@const at=Math.min(c,14)+contact}
      {@const fly=ease(cuts,at,at+.28)}
      {@const cap=r===2&&c<2}
      {@const dx=(c-13)*3.95*fly}
      {@const sx=108+8*c+3+dx}
      {@const end=r===2?Math.min(1,.34+.66*Math.sin(Math.PI*(c+.1)/16)):(c<4?.98:.83)}
      {#if fly===0 || cap}
        <g transform="translate({108+(cap?dx:0)} {y+(cap?4*fly:0)})"><use href="#{id}-{r===2?'chilli':'scallion'}" clip-path="url(#{id}-col{c})"/></g>
      {:else}
        <g transform="translate({sx} {y+(c%2?1.4:-1.4)*fly}) rotate({(-9+4*(c%5))*fly}) scale({end*(.30+.70*fly)} {end})">
          {#if r===2}{@render ring(c)}{:else}{@render onion(c<6)}{/if}
        </g>
      {/if}
    {/each}
  {/each}
  {#if p<.99}<g opacity={1-ease(p,.95,.99)}>{@render blade(115+8*(n+(n<14?ease(f,.80,1):0)),73+81*(part(f,.04,.59)-ease(f,.64,.83)),-102,.62)}</g>{/if}
{/if}
