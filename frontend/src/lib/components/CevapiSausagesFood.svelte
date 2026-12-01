<svelte:options namespace="svg" />

<script module lang="ts">
  import { bowl, ease, mix, onionDie } from './ZucchiniKitchen.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  export { mince, separateMeats, mixingBowl, aromatics, grated, seasoning, seasonedMeat, sausage, centre };
  export const onionBits = sites(36), herbBits = sites(24), garlicBits = sites(28);
  export const spices = [
    {x:-40,y:-3,c:'#c4502e'}, {x:-18,y:-10,c:'#f6f1dc'}, {x:5,y:-1,c:'#dcb47a'},
    {x:-6,y:5,c:'#acc7c2'}, {x:32,y:-6,c:'#a28c4e'}, {x:44,y:3,c:'#fff6e2'}, {x:18,y:7,c:'#493e33'}
  ];
  export const sprinkle = sites(17);
  const threads = sites(21);
  const flecks = sites(36);
  const marks = [-25,-9,9,24];
  export function landing(herb:boolean, x:number,y:number) {
    return [herb ? 14+32*x : -17+36*x, -3+10*y];
  }
  export function garlicLand(i:number) {const s=garlicBits[i];return [9+17*s.x,-5+5*s.y];}
  export function grainLand(k:number,i:number) { const g=sprinkle[i], s=spices[k];return [s.x+(k===2?14:7)*g.x,s.y+3.9*g.y]; }
</script>

<!-- The beef has tightly packed deep-red strands; the smaller pork mound is pale and fatty. -->
{#snippet mince(pork:boolean)}
  <path d="M-34 2 Q-38 -4 -30 -9 Q-29 -15 -19 -15 Q-13 -21 -5 -18 Q5 -24 13 -17 Q23 -18 27 -12 Q35 -11 35 -4 Q41 4 28 7 Q7 15 -13 10 Q-32 10 -34 2Z" fill={pork?'#dc9c94':'#b96560'} stroke={pork?'#ad746d':'#934c49'} stroke-width="1.7"/>
  {#each threads as g (g.i)}
    <g transform="translate({g.x*28} {g.y*11-4}) rotate({g.angle*.53})" fill="none">
      <path d="M-7 1 q3 -4 7 -2 t8 -1" stroke={pork?'#b97f77':'#a14e4d'} stroke-width="3.5"/>
      <path d="M-7 -.1 q3 -4 7 -2 t8 -1" stroke={pork?'#f0bcb2':'#df8b80'} stroke-width="2.3"/>
    </g>
  {/each}
{/snippet}
{#snippet separateMeats()}
  <g transform="translate(-18 -1) scale(1.13 .86)">{@render mince(false)}</g>
  <g transform="translate(32 1) scale(.81 .72)">{@render mince(true)}</g>
{/snippet}
{#snippet mixingBowl()}{@render bowl()}{/snippet}
{#snippet aromatics()}
  {#each [false,true] as herb (herb)}
    {#each herb?herbBits:onionBits as g (g.i)}
      {@const xy=landing(herb,g.x,g.y)}
      <g transform="translate({xy[0]} {xy[1]}) rotate({g.angle}) scale({herb?.43:.37})">{#if herb}{@render chopped()}{:else}{@render onionDie()}{/if}</g>
    {/each}
  {/each}
{/snippet}
{#snippet grated(i:number)}
  <path d={i%3?'M-2.5 0 q1.7 -2.7 3 -.9 l1.6 -.7':'M-1.6 1 q-.8 -2.2 1 -2.3 l1.3 .4'} fill="none" stroke="#e9d8a6" stroke-width="2.15"/>
{/snippet}
{#snippet seasoning(k:number,i:number)}
  <g fill={spices[k].c} stroke={k===1||k===5?'#b3a68a':'none'} stroke-width=".45">
    {#if k===4}<path d="m-2.6 -.5 1.7 -1.7 2.4 .3 1 1.8 -1.5 1.4 -2.6 -.3Z"/><path d="m-.6 -.8 1.3 .2" stroke="#cabb81" stroke-width=".8"/>
    {:else if k===2}<path d="m-2.1 0 1.3 -1.6 2 .3 .9 1.5 -1.6 1Z"/>
    {:else if k===3}<ellipse rx="3.8" ry="1.4" fill-opacity=".55"/>
    {:else}<ellipse rx={k===0?2.3:1.25} ry={k===0?1.45:.95} transform="rotate({i*38})"/>{/if}
  </g>
{/snippet}
{#snippet seasonedMeat(blend=0,spin=0)}
  {#if blend<1}<g opacity={1-blend}>{@render separateMeats()}</g>{/if}
  {#if blend>0}<g opacity={blend}>
    <path d="M-60 2 Q-62 -6 -49 -9 Q-44 -17 -30 -14 Q-15 -22 -3 -17 Q10 -22 23 -16 Q41 -18 47 -10 Q62 -11 61 -1 Q66 8 41 11 Q18 18 -6 13 Q-33 17 -54 8Z" fill="#b76c5f" stroke="#914f47" stroke-width="1.7"/>
    {#each flecks as g (g.i)}
      {@const a=.62*Math.sin(spin)*Math.sin(blend*Math.PI)}
      <g transform="translate({53*(g.x*Math.cos(a)-g.y*Math.sin(a))} {-2+12*(g.y*Math.cos(a)+g.x*Math.sin(a))}) rotate({g.angle+11*Math.sin(spin)})">
        <path d="M-3.5 .4 q3 -2.8 6 -.8" stroke={['#8d4c40','#d59681','#e6c6a9','#71814a'][g.i%4]} stroke-width={g.i%4<2?2.3:1.6} fill="none"/>
      </g>
    {/each}
  </g>{/if}
  {#if blend<1}<g opacity={1-blend} transform="scale({1-.18*blend} {1-.23*blend}) rotate({4*Math.sin(spin)*blend})">
    {@render aromatics()}
    {#each garlicBits as g (g.i)}{@const xy=garlicLand(g.i)}<g transform="translate({xy[0]} {xy[1]}) rotate({g.angle})">{@render grated(g.i)}</g>{/each}
    {#each spices as s,k (s)}{#each sprinkle as g (g.i)}{@const xy=grainLand(k,g.i)}<g transform="translate({xy[0]} {xy[1]})">{@render seasoning(k,g.i)}</g>{/each}{/each}
  </g>{/if}
{/snippet}

<!-- Uncased, blunt ends, a dimpled mince surface and parsley/fat flecks distinguish ćevapi from links. -->
{#snippet sausage(formed=1,brown=0,roll=0)}
  <g transform="scale({mix(.49,1,formed)} {mix(1.49,1,formed)})">
    <path d="M-34 -2 Q-34 -8 -29 -9 Q-22 -11 -15 -9 Q-8 -11 -1 -9 Q9 -10 15 -9 Q23 -10 29 -8 Q35 -7 35 -1 Q36 5 31 8 Q27 11 18 9 Q10 11 0 9 Q-9 10 -17 9 Q-26 10 -31 7 Q-35 5 -34 -2Z" fill={`hsl(${9+15*brown} ${42+2*brown}% ${62-23*brown}%)`} stroke={brown>.5?'#663e2c':'#9b5952'} stroke-width="1.6"/>
    <path d="M-32 2 Q-26 7 -17 6 Q-9 7 0 6 Q9 8 18 6 Q30 8 33 2 Q35 8 27 9 Q13 11 2 9 Q-11 11 -24 9 Q-32 9 -32 2Z" fill={`hsl(${9+14*brown} 41% ${51-21*brown}%)`} stroke="none"/>
    {#each threads as g (g.i)}
      {@const a=g.y*1.35+roll}
      {#if Math.cos(a)>0}<path d="M-1.8 .5 l1.6 -1.1 1.2 .3" transform="translate({g.x*29} {-1+6*Math.sin(a)}) rotate({g.angle})" fill="none" stroke={g.i%4===0?'#697744':g.i%3?'#e4b79b':'#895343'} stroke-width="1.5"/>{/if}
    {/each}
    {#if brown>0}<g opacity={ease(brown,.22,.93)} fill="none" stroke-linecap="round">
      {#each marks as x,i (x)}{@const offset=2.2*Math.sin(roll+i*.21)}
        <path d="M{x-2} {-7+offset} q-1 2.5 1.2 5.3 l2 3.5" stroke="#693e29" stroke-width={3.1+(i%2)*.7}/>
        <path d="M{x+1} {-7+offset} l1.8 3.8" stroke="#c69562" stroke-width="1.1"/>
      {/each}
    </g>{/if}
  </g>
{/snippet}
{#snippet centre()}
  <ellipse rx="4.7" ry="8.5" fill="#c6a585" stroke="#925f45" stroke-width="1.25"/>
  <path d="m-1 -5 1 1.2 m1.8 2.6 -1.4 .5 m-2 2 1.3 1.8 m.6 2.2 1 -.8" fill="none" stroke="#e6c9a7" stroke-width="1.4"/>
{/snippet}
