<svelte:options namespace="svg" />
<script module lang="ts">
  import type { Snippet } from 'svelte';
  import KitchenOven from './KitchenOven.svelte';
  import ChickenBreast, { breastOutline } from './ChickenBreast.svelte';
  import { roastingPan } from './BakedChickenDrumsticksWithPotatoesFood.svelte';
  import { broccoli } from './BeefAndBroccoliStirFryFood.svelte';
  import { coin } from './BeefStewFood.svelte';
  import { peaPod } from './EggDropBroth.svelte';
  import { chickenStrip } from './AjiFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { mix, ease } from './ZucchiniKitchen.svelte';

  export { prepared, breast, strand, vegetable, riceCluster, assembled, oven };
  export const teriyaki='#754024';
  export const breasts=[[112,108],[205,112]];
  export const cuts=[214,172,137,93];
  export const bites=breasts.flatMap(([cx],b)=>Array.from({length:18},(_,i)=>{
    const group=Math.floor(i/6), row=i%6, seed=i+18*b;
    return {i:seed,b,group,row,x:cx+30-31*group+(seed*13%25)-12,y:94+row*6.7+(seed*5%7)-3,angle:(seed*53%77)-32};
  }));
  const sparse=sites(18);
  export const veg=sparse.map(s=>({...s,groupX:111+45*s.x, groupY:111+22*s.y, endX:157+91*s.x, endY:108+24*s.y}));
  export const rice=sites(36).map(s=>({...s,groupX:201+48*s.x,groupY:111+20*s.y,endX:157+96*s.x,endY:111+23*s.y}));
  const grainSites=[[-7,1,-17],[-2,2,30],[3,2,-30],[6,-1,12],[-4,-2,32],[1,-3,-18],[4,-4,18]];
  const oilDots=Array.from({length:34},(_,i)=>({x:57+i*73%197,y:86+i*31%49}));
  const basin='M62 82H248L268 138H47Z';
</script>

{#snippet prepared(id:string, oil:number, left=0, right=0)}
  {@render roastingPan(0)}
  <clipPath id="{id}-basin"><path d={basin}/></clipPath>
  <g clip-path="url(#{id}-basin)">
    <path d="M47 82h{226*oil}v56H47Z" fill="#efd594" opacity=".27" stroke="none"/>
    {#each oilDots as d,i (d)}
      {@const wet=ease(oil,(d.x-57)/223,(d.x-57)/223+.10)}
      {#if wet>0}<ellipse cx={d.x} cy={d.y} rx={(2.2+i%4)*wet} ry={1.04*wet} fill="#f9edc3" stroke="#bcaa76" stroke-width=".6"/>{/if}
    {/each}
    {#if left>0 || right>0}
      <clipPath id="{id}-poured">
        <ellipse cx="96" cy="104" rx={89*Math.sqrt(left)} ry={58*Math.sqrt(left)}/>
        <ellipse cx="189" cy="108" rx={89*Math.sqrt(right)} ry={58*Math.sqrt(right)}/>
      </clipPath>
      <g clip-path="url(#{id}-poured)">
        <path d="M63 98Q66 87 90 89Q154 84 207 88Q246 85 250 98L259 125Q262 136 235 135Q159 132 92 135Q52 138 54 127Z" fill="#945f3c" stroke="#875534" stroke-width="1"/>
        <path d="M59 126q2 5 17 5m116-40q23-1 35 1m0 39q19 1 25-2" stroke="#cc9b68" stroke-width="1.5" fill="none"/>
      </g>
    {/if}
  </g>
{/snippet}

<!-- Geometry is in the shared breast's original coordinates, including when a fork pulls a section off. -->
{#snippet breast(id:string, glazed:number, roast:number)}
  {#if roast<1}<ChickenBreast/>{/if}
  {#if roast>0}<g opacity={roast}><ChickenBreast cooked/></g>{/if}
  {#if glazed>0}
    <clipPath id="{id}-skin"><path d={breastOutline}/></clipPath>
    <g clip-path="url(#{id}-skin)">
      <g transform="translate(133 114) scale({Math.sqrt(glazed)}) translate(-133 -114)">
        <path d="M90 118Q113 99 138 97Q158 97 174 111Q182 119 197 119L216 138Q199 142 184 134Q163 124 148 130Q133 138 123 135Q111 132 99 141Z" fill={roast>.65?'#9c532c':teriyaki} fill-opacity=".85" stroke="#b37b4c" stroke-width="1"/>
        <path d="M109 116q12 -10 24 -13m-13 25q17 -9 30 -10m24 8 12 4" stroke="#ebbf8e" stroke-width="2.3" fill="none"/>
      </g>
    </g>
  {/if}
{/snippet}

{#snippet strand(coat:number)}
  {@render chickenStrip()}
  <path d="M-14 3l6 -5 11 -2 6 -2 -1.5 2 7 -1 -7 5 -10 2 -7 3 2 -2Z" fill="#a96b40" stroke="none" opacity={.22+.56*coat}/>
  <path d="M-10 3l9 -3 8 -3" stroke="#fbdeb7" stroke-width="1.2" fill="none"/>
{/snippet}
{#snippet vegetable(i:number,cooked:number,coat=0)}
  {#if i%3===0}<g transform="scale(.86)">{@render broccoli(cooked,coat)}</g>
  {:else if i%3===1}<g transform="rotate(-10) scale(.8 .76)">{@render coin()}{#if coat>0}<path d="M-8 1q8 6 18 -1" stroke="#a76234" stroke-width="2.1" fill="none" opacity={coat}/>{/if}</g>
  {:else}<g transform="scale(.74 .71)">{@render peaPod()}{#if coat>0}<path d="M-10 3q11 0 17 -6" stroke="#977740" stroke-width="2" opacity={coat} fill="none"/>{/if}</g>{/if}
{/snippet}
{#snippet riceCluster(i:number, coat:number, baked:number)}
  {#each grainSites as g,j (g)}
    <g transform="translate({g[0]} {g[1]}) rotate({g[2]+(i%4)*11})">
      <path d="M-4.8 .5q2.2 -2.6 6.1 -2.2l3.6 .8q-2.8 2.8 -6.3 2.6Z" fill={`hsl(${35-7*coat} ${49+3*coat}% ${72-(j%3)*5-14*coat-3*baked}%)`} stroke="#a27b50" stroke-width=".68"/>
      <path d="M-2.5 .2l3.3 -.8" stroke="#f6d7a2" stroke-width=".8"/>
    </g>
  {/each}
{/snippet}
{#snippet assembled(turn:number,coat:number,baked:number)}
  {#each bites as s (s.i)}
    {@const spin=Math.sin(turn*Math.PI*2+s.i)*Math.sin(turn*Math.PI)}
    <g transform="translate({mix(s.x,66+(s.i*37)%179,turn)+6*spin} {mix(s.y,88+(s.i*17)%47,turn)-6*Math.abs(spin)}) rotate({s.angle+spin*18}) scale(.78)">{@render strand(coat)}</g>
  {/each}
  {#each rice as s (s.i)}
    {@const drift=Math.sin(turn*Math.PI*2+s.i)*Math.sin(turn*Math.PI)}
    <g transform="translate({mix(s.groupX,s.endX,turn)+7*drift} {mix(s.groupY,s.endY,turn)-7*Math.abs(drift)}) rotate({s.angle*.33+12*drift}) scale(1.08)">{@render riceCluster(s.i,coat,baked)}</g>
  {/each}
  {#each veg as s (s.i)}
    {@const swing=Math.sin(turn*Math.PI*2+s.i)*Math.sin(turn*Math.PI)}
    <g transform="translate({mix(s.groupX,s.endX,turn)+7*swing} {mix(s.groupY,s.endY,turn)-8*Math.abs(swing)}) rotate({s.angle*.28+16*swing}) scale(.80)">{@render vegetable(s.i,1,coat)}</g>
  {/each}
{/snippet}

<!-- At full insertion the base of the dish is at y=123 on the shared oven rack. -->
{#snippet oven(load:number, door:number, time:string, contents:Snippet)}
  {#snippet loaded()}
    <g transform="translate(160 {mix(118,99,load)}) scale({mix(1,.52,load)}) translate(-160 -118)">{@render contents()}</g>
  {/snippet}
  {#if load>0}<g opacity={ease(load,0,.68)}>
    <KitchenOven setting="175°C" timing={time} heat={1} {door}>
      {#if load===1}{@render loaded()}{/if}
    </KitchenOven>
  </g>{/if}
  {#if load<1}{@render loaded()}{/if}
{/snippet}
