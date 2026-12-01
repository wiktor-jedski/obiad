<svelte:options namespace="svg" />
<script module lang="ts">
  import { spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { bowl } from './KitchenWok.svelte';
  import { tin } from './SamlarKariKhmerRedCurryFood.svelte';
  import { jet, swirl } from './LaksaKingPrawnNoodlesFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { curryPaste } from './ThaiGreenCurryFood.svelte';
  export { pasteMeasures, coconut, season };
  const dollops=[[-28,3],[-9,-4],[15,5],[35,-3]];
  const crystals=sites(18);
  const amber='#986039';
</script>

{#snippet pasteMeasures(p:number,spread:number)}
  {@const t=4*part(p,.01,.58)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@const carry=ease(f,.06,.45)}
  {@const back=ease(f,.72,1)}
  {@const leave=ease(p,.57,.65)}
  {@const spot=dollops[k]}
  {@const x=mix(mix(68,144+spot[0],carry),68,k===3?0:back)}
  {@const y=65-14*Math.sin(Math.PI*carry)-10*Math.sin(Math.PI*back)}
  {#if leave<1}<g opacity={1-leave}>
    <g transform="translate(68 68) scale(.86)">{@render bowl()}
      {#each dollops as _,i (i)}{#if t<i+.08}<g transform="translate({(i-1.5)*7} {-3+i%2}) scale(.72)">{@render curryPaste()}</g>{/if}{/each}
    </g>
    <g transform="translate({x+32*leave} {y-12*leave}) rotate({-37*(ease(f,.46,.58)-ease(f,.67,.81))}) scale(.80)">{@render spoon()}
      {#if f<.53}<g transform="translate(0 -3)">{@render curryPaste()}</g>{/if}
    </g>
  </g>{/if}
  {#each dollops as d,i (d)}
    {@const drop=part(t-i,.53,.73)}
    {#if t>=i+.53 && spread<1}
      <g transform="translate({144+d[0]+16*spread*Math.sin(i+3*spread)} {mix(64,120+d[1],drop*drop)}) scale({.80+.90*spread} {.80-.55*spread})" opacity={1-spread}>{@render curryPaste()}</g>
    {/if}
  {/each}
{/snippet}

{#snippet coconut(p:number,milk:number)}
  {@const tilt=ease(p,.03,.19)-ease(p,.57,.73)}
  {@const away=ease(p,.60,.77)}
  {#if away<1}
    {@render jet(p,.17,.55,163,61,152,120,'#fff5df',7.4)}
    <g transform="translate({163+42*away} {61-20*away}) rotate({-105*tilt}) scale(1.05) translate(18 0)" opacity={1-away}>{@render tin('coconut',1-ease(p,.18,.60))}</g>
  {/if}
  {#if milk>0 && p<.85}
    <g transform="translate(152 120) scale({Math.sqrt(milk)}) translate(-152 -120)">{@render swirl(part(p,.24,.84),'#fff4cf',1-ease(p,.60,.85),152,120)}</g>
  {/if}
{/snippet}

{#snippet season(p:number,stir:number)}
  {@const fish=2*part(p,.01,.45)}
  {@const k=Math.min(1,Math.floor(fish))}
  {@const f=fish-k}
  {@const get=ease(f,0,.15)}
  {@const carry=ease(f,.18,.48)}
  {@const tip=ease(f,.48,.61)-ease(f,.80,.95)}
  {@const empty=ease(f,.58,.76)}
  {@const back=ease(f,.79,1)}
  {@const fx=mix(mix(73,134+21*k,carry),73,k?0:back)}
  {@const fy=66-16*(1-get)-17*Math.sin(Math.PI*carry)-12*Math.sin(Math.PI*back)}
  {@const leave=ease(p,.44,.49)}
  {#if leave<1}<g opacity={1-leave}>
    <g transform="translate(73 66)">{@render bowl(amber,1-.28*k-.28*empty)}
      <path d="M-12 11l-5 -3 1 7 4 -1q6 5 15 0l3 -3q-9 -6 -18 0Z" fill="#e6dfbb" stroke="#58796f" stroke-width=".8"/><circle cx="2" cy="11" r=".9" fill="#58796f" stroke="none"/>
    </g>
    <g transform="translate({fx+14*leave} {fy-16*leave}) rotate({-41*tip}) scale(.79)">{@render spoon()}
      <ellipse rx={10.8*get*(1-empty)} ry={4.6*get*(1-empty)} cy="-1.3" transform="rotate(-20)" fill={amber} stroke="none"/>
    </g>
    {@render jet(f,.55,.72,fx-5,fy+2,fx-6,119,amber,3)}
  </g>{/if}
  {#each [0,1] as i (i)}
    {@const pool=ease(fish-i,.62,.77)}
    <ellipse cx={128+21*i} cy="119" rx={10*pool*(1+stir)} ry={3.3*pool} fill={amber} opacity={.78*(1-ease(stir,.05,.74))} stroke="none"/>
  {/each}
  {@const sugar=part(p,.42,.71)}
  {@const tipSugar=ease(sugar,.14,.41)-ease(sugar,.75,.93)}
  {@const leaveSugar=ease(sugar,.75,1)}
  {#if p>=.42 && sugar<1}<g transform="translate({172+38*leaveSugar} {68-15*leaveSugar}) rotate({-47*tipSugar}) scale(.82)" opacity={ease(sugar,0,.12)-leaveSugar}>
    {@render spoon()}
    <g transform="scale({1-ease(sugar,.28,.66)})">
      <path d="M-12 1q-2 -3 1 -6 3.4 -1.6 5 -4 5 -3 8 -.5 8 -1 10 5.5Q6 2 -12 1Z" fill="#fff7de" stroke="#c5af89" stroke-width="1"/>
      <path d="m-7 -4 1 -1 m4 .3 1.5 -1 m3 .2 1 -1 m2 2 1 -.7" stroke="#d5c9ab" fill="none" stroke-width="1.1"/>
    </g>
  </g>{/if}
  {#each crystals as s (s.i)}
    {@const fall=part(sugar,.27+.018*s.i,.57+.018*s.i)}
    {#if fall>0 && stir<.75}<path d="m-1.4 -.8 1.4 -.8 1.3 .7 -.4 1.8 -1.7 .1Z" transform="translate({169+s.x*(4+10*fall)} {69+(51+s.y*3)*fall*fall})" fill="#fff8df" stroke="#c5b88b" stroke-width=".5" opacity={1-ease(stir,.03,.75)}/>{/if}
  {/each}
{/snippet}
