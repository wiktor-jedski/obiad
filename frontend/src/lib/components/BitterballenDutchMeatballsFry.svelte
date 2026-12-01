<svelte:options namespace="svg" />
<script lang="ts">
  import { steam } from './ChickenCouscousTools.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { mustard } from './FlemishHutsepotFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { ball, four, linedPlate } from './BitterballenDutchMeatballsFood.svelte';
  let {step,progress:p}: {step:number;progress:number}=$props();
  const id=$props.id();
  const basketSites=[[-28,-7],[12,-9],[-8,10],[32,9]];
  const served=[[-46,-11],[-8,-14],[-30,8],[9,9]];
  const seeds=sites(15);
  const foam=sites(40);
</script>

{#snippet fryer(heat:number, on:number)}
  <!-- Countertop thermostat housing, stainless oil well and insulated side handles. -->
  <path d="M65 156 l4 17 h16 l1 -13 m126 -2 1 15 h16 l3 -18" fill="#455357"/>
  <path d="M63 92 Q64 87 70 87 H225 Q231 87 232 92 L248 120 L243 156 Q241 164 233 165 H66 Q56 165 54 157 L51 120Z" fill="#a2b3b0" stroke="#526969"/>
  <path d="M52 119 H247 L243 156 Q242 164 233 165 H66 Q55 165 54 157Z" fill="#bbc7c2" stroke="#53696a"/>
  <path d="M62 132v17q0 7 8 7 h43 m51 1h55" fill="none" stroke="#dce4d9" stroke-width="2.6"/>
  <path d="M55 121 L44 120 Q37 120 37 128 Q37 132 43 132 H55 M244 121 l12 -1 q7 0 7 7 q0 5 -6 5 h-13" fill="#4c6061" stroke="#384d50"/>
  <path d="M61 91 Q62 86 69 85 H225 Q231 85 233 91 L247 114 Q253 123 241 124 H57 Q46 124 51 115Z" fill="#d5ded5" stroke="#647777"/>
  <path d="M69 94 Q70 90 76 90 H220 Q225 90 227 94 L238 113 Q242 118 234 118 H64 Q57 118 61 113Z" fill="#77663f" stroke="#53655e" stroke-width="1.7"/>
  <path d="M70 97 Q71 94 78 94 H218 Q224 94 226 99 L235 113 Q238 116 232 116 H67 Q62 116 65 112Z" fill={`hsl(${45-3*heat} ${62+9*heat}% ${63-3*heat}%)`} stroke="#ba994e" stroke-width="1.1"/>
  <path d="M66 88 V73 Q66 68 72 68 H139 Q145 68 145 74 V88Z" fill="#728c8a" stroke="#4c6566" stroke-width="1.8"/>
  <path d="M69 87h73" stroke="#c6d4c9" stroke-width="2"/>
  <circle cx="86" cy="78" r="7.1" fill="#d7ddd1" stroke="#435b59" stroke-width="1.4"/>
  <path d="M86 78l-3.7 -3.2" transform="rotate({150*on} 86 78)" stroke="#445555" stroke-width="2"/>
  <circle cx="131" cy="78" r="2.6" fill={on===0?'#687c73':heat<.997?'#f0aa50':'#a3d78b'} stroke="#516962" stroke-width=".8"/>
  <rect x="143" y="134" width="65" height="20" rx="4" fill="#485b58" stroke="#708681" stroke-width="1.2"/>
  <text x="175" y="148.6" fill="#e6eac0" stroke="none" text-anchor="middle" font-family="monospace" font-size="13" font-weight="bold">{Math.round(mix(22,190,heat))}°C</text>
{/snippet}

{#snippet shimmer(heat:number)}
  <g fill="none" stroke="#ffeb9b" stroke-width="1.7" opacity={heat}>
    {#each [0,1,2,3] as i (i)}
      {@const t=(p*2.7+.23*i)%1}
      <path d="M{73+i*38+5*t} {104+i%2*4} q8 {-2+t*2} 15 -.5" opacity={.35+.55*Math.sin(Math.PI*t)}/>
    {/each}
  </g>
{/snippet}

{#snippet basketBack()}
  <path d="M47 -12 L75 -42 82 -40 53 -8" fill="none" stroke="#7c8f90" stroke-width="2.4"/>
  <path d="M72 -41 L89 -61 Q92 -65 96 -62 L101 -58 Q104 -56 101 -52 L83 -34Z" fill="#475e60" stroke="#35494b" stroke-width="1.7"/>
  <path d="M78 -40l15 -17" stroke="#839596" stroke-width="1.8"/>
  <path d="M-59 -14 L49 -14 59 0 51 17 -49 17 -59 0Z" fill="#a6aaa0" fill-opacity=".50" stroke="#5d7374" stroke-width="1.6"/>
  {#each [-47,-34,-21,-8,5,18,31,44] as x (x)}<path d="M{x} -12l6 13 -4 13" fill="none" stroke="#708586" stroke-width="1.2"/>{/each}
  <path d="M-56 -8 h110 m-108 6 h108" fill="none" stroke="#809292" stroke-width="1.4"/>
  <path d="M-59 -14 h108 l11 14" fill="none" stroke="#c8d3cd" stroke-width="2.8"/>
{/snippet}
{#snippet basketFront()}
  <path d="M-58 0 H60 L51 17 H-48Z" fill="#a3aaa1" fill-opacity=".20" stroke="#687e7f" stroke-width="1.3"/>
  {#each [-50,-41,-32,-23,-14,-5,4,13,22,31,40,49] as x (x)}
    <path d="M{x} 1l4 15 m0 -15 -3 15" fill="none" stroke="#849797" stroke-width=".9"/>
  {/each}
  <path d="M-54 7 h108 m-105 6h101" stroke="#94a5a1" fill="none" stroke-width="1.25"/>
  <path d="M-58 0 H60" stroke="#c9d3ca" stroke-width="2.5"/>
{/snippet}

{#if step===17}
  {@const on=ease(p,.025,.18)}
  {@const heat=ease(p,.15,.93)}
  {@render fryer(heat,on)}{@render shimmer(heat)}
{:else if step===18}
  {@const lower=ease(p,.05,.35)}
  {@const lift=ease(p,.79,.96)}
  {@const depth=lower*(1-lift)}
  {@const y=69+53*depth}
  {@const cook=ease(p,.35,.80)}
  {@render fryer(1,1)}{@render shimmer(1)}
  <clipPath id="{id}-well"><rect width="320" height="116"/></clipPath>
  <g clip-path="url(#{id}-well)"><g transform="translate(150 {y})">
    {@render basketBack()}
    {#each basketSites as pos,i (pos)}<g transform="translate({pos[0]} {pos[1]*.70-2}) scale(.88)">{@render ball(3,cook,i)}</g>{/each}
    {@render basketFront()}
  </g></g>
  {#if depth>.50}
    <path d="M70 97 Q71 94 78 94 H218 Q224 94 226 99 L235 113 Q238 116 232 116 H67 Q62 116 65 112Z"
      fill="#d9b458" stroke="none" opacity={.70*ease(depth,.50,1)}/>
  {/if}
  {#if depth>.70}<g opacity={ease(depth,.70,1)}>
    {#each foam as s (s.i)}
      {@const t=(p*6+s.i*.28)%1}
      <ellipse cx={150+s.x*61} cy={105+s.y*9-t*3} rx={1+1.6*t} ry={.8+1.05*t} fill="none" stroke={s.i%3?'#fff1ad':'#f7d773'} stroke-width="1.25" opacity={1-.75*t}/>
    {/each}
  </g>{/if}
  {#if lift>.22 && lift<1}
    {#each [0,1,2,3,4] as i (i)}{@const drip=(lift*2+i*.33)%1}
      <ellipse cx={115+i*18} cy={mix(y+17,111,drip)} rx="1.4" ry="2.3" fill="#e7c56e" stroke="none" opacity={1-drip}/>
    {/each}
  {/if}
{:else if step===19}
  {@const time=4*part(p,.035,.76)}
  {@const k=Math.min(3,Math.floor(time))}
  {@const f=time-k}
  {@const move=ease(f,.11,.80)}
  {@const release=ease(f,.81,1)}
  {@const out=ease(p,.75,.91)}
  {@const sauce=ease(p,.77,.95)}
  {@const x=mix(81+four[k][0]*1.4,169+served[k][0],move)}
  {@const y=mix(69+four[k][1]*.89,136+served[k][1],move)-24*Math.sin(Math.PI*move)}
  {#if out<1}<g transform="translate({81-163*out} {78-20*out}) scale(.85 .88)">{@render linedPlate()}</g>{/if}
  <g transform="translate(168 148) scale(1.43 1.41)">{@render plate()}</g>
  {#each basketSites as pos,i (pos)}
    {#if i!==k}<g transform="translate({i<k?169+served[i][0]:81+four[i][0]*1.4} {i<k?136+served[i][1]:69+four[i][1]*.89}) scale(1.05)">{@render ball(3,1,i)}</g>{/if}
  {/each}
  <g transform="translate({x} {y}) scale(1.05)">{@render ball(3,1,k)}</g>
  {#if release<1}<g transform="translate({x+12*release} {y-2-26*(1-ease(f,0,.11)+release)}) rotate({32*(1-move)}) scale(.99)" opacity={1-release}>{@render tongs(.44+.56*(1-ease(f,0,.11)+release))}</g>{/if}
  <g transform="translate({mix(350,235,sauce)} {mix(85,134,sauce)-12*Math.sin(Math.PI*sauce)})">
    <g transform="scale(.385 .40)">{@render bowl()}</g>
    <ellipse rx="24" ry="5" fill="#c79a39" stroke="#a07a36" stroke-width="1"/>
    <g transform="translate(0 -3) scale(1.43 .85)">{@render mustard()}</g>
    {#each seeds as s (s.i)}<ellipse cx={s.x*15} cy={s.y*4.5-3} rx=".9" ry=".7" fill={s.i%3?'#886332':'#705037'} stroke="none"/>{/each}
  </g>
  {#if time>1}<g opacity={.55*ease(time,1,2)}>{@render steam(141,105,p)}</g>{/if}
{/if}
