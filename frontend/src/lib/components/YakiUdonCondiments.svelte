<svelte:options namespace="svg" />
<script module lang="ts">
  import { bowl } from './KitchenWok.svelte';
  import { stream } from './CarbonaraFood.svelte';
  import { ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  export { additions, seasoningMarks };
  const ingredients=[
    {name:'Mirin',measure:'4 tbsp',x:38,aim:125,color:'#ddb56b',level:1},
    {name:'Soy',measure:'2 tbsp',x:109,aim:153,color:'#50352b',level:.67},
    {name:'Sugar',measure:'1 tbsp',x:178,aim:133,color:'#f9f0d7',level:1},
    {name:'Worcestershire',measure:'1 tbsp',x:265,aim:171,color:'#805035',level:.45},
  ];
  const grains=sites(19);
  const charge=(p:number,i:number)=>part(p,.017+.235*i,.245+.235*i);
  export const amount=(p:number,i:number)=>ease(charge(p,i),.40,.74);
</script>

{#snippet additions(p:number)}
  {#each ingredients as c,i (c.name)}
    {@const grain=i===2}
    {@const t=charge(p,i)}
    {@const travel=ease(t,0,.26)}
    {@const tilt=ease(t,.22,.39)}
    {@const leave=ease(t,.79,1)}
    {@const radius=grain?8:21}
    {@const lip=mix(c.x+radius,c.aim,travel)}
    {@const y=65-14*Math.sin(Math.PI*travel)+4*travel}
    {@const targetY=grain?110:113}
    {#if t<1}
      <g opacity={1-leave}>
        <g transform="translate({lip} {y-26*leave}) rotate({(grain?54:47)*tilt}) translate({-radius} 0) scale({grain?.76:.70})">
          {#if grain}
            {@render spoon()}
            <path d="M-12 1 Q-10 -4 -7 -4 Q-3 -10 1 -7 Q7 -7 10 -3 Q3 2 -11 4Z" fill="#fff5da" stroke="#d5c7a6" stroke-width="1" opacity={1-ease(t,.38,.72)}/>
          {:else}{@render bowl(c.color,c.level*(1-ease(t,.38,.72)))}{/if}
        </g>
        {#if !grain}{@render stream(`M${lip} ${y} Q${lip+6} ${y+12} ${c.aim} ${targetY}`,.34,.78,t,c.color,i===0?5.8:4.7)}
        {:else}
          {#each grains as s (s.i)}
            {@const at=.35+s.i*.015}
            {@const f=part(t,at,at+.15)}
            {#if f>0 && f<1}<path transform="translate({lip+10*s.x*f} {mix(y,targetY+4*s.y,f*f)})" d="m-1.6 0 1.1 -1.6 2 .3 -.3 2Z" fill="#f8eed3" stroke="#c9bb9a" stroke-width=".45"/>{/if}
          {/each}
        {/if}
        <text x={c.x} y="22" text-anchor="middle" fill="#f1e4cc" stroke="none" font-size="10.8" font-weight="650">{c.name}</text>
        <text x={c.x} y="36" text-anchor="middle" fill="#dfd1b7" stroke="none" font-size="10">{c.measure}</text>
      </g>
    {/if}
  {/each}
{/snippet}

<!-- The first splashes remain local to the landing point until the cook tosses everything. -->
{#snippet seasoningMarks(p:number,mixed:number)}
  {#if mixed<1}
    <g fill="none" stroke-linecap="round" opacity={1-mixed}>
      {#each ingredients as c,i (c.name)}
        {#if i!==2}
          {@const w=amount(p,i)}
          <path d="M{c.aim-9} 111 q6 -4 13 1 t9 1" stroke={c.color} stroke-width="3.4" pathLength="1" stroke-dasharray="{w} 2" opacity={.88*w}/>
        {/if}
      {/each}
    </g>
    {#each grains as s (s.i)}
      {@const landed=charge(p,2)>.50+s.i*.015}
      {#if landed}<path d="m-1.6 0 1.1 -1.6 2 .3 -.3 2Z" transform="translate({133+10*s.x} {110+4*s.y})" fill="#fff1d2" stroke="#c4b799" stroke-width=".5" opacity={1-mixed}/>{/if}
    {/each}
  {/if}
{/snippet}
