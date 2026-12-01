<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import Hob from './RosemaryBraisedRedCabbageWithKabanosHob.svelte';
  import { log, ribbon, appleChunk } from './RosemaryBraisedRedCabbageWithKabanosFood.svelte';
  import { mash, plate, steam } from './PierogiFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { part, ease, mix } from './ZucchiniKitchen.svelte';
  let {progress:p}: {progress:number} = $props();
  const scoops=[0,1];
  const leaves=sites(18).sort((a,b)=>a.y-b.y);
  const sausage=[[-7,-1,-18],[6,1,13]];
  const time=$derived(2*part(p,.012,.795));
  const k=$derived(Math.min(1,Math.floor(time)));
  const f=$derived(time-k);
  const fill=$derived(ease(f,.15,.23));
  const carry=$derived(ease(f,.32,.605));
  const back=$derived(ease(f,.84,1));
  const focus=$derived(ease(p,.80,.99));
  const px=$derived(mix(211,160,focus));
  const py=$derived(mix(139,123,focus));
  const size=$derived(mix(1.33,1.88,focus));
  const sourceX=(trip:number)=>74+trip*12;
  const dishX=(trip:number)=>px+size*(-31+17*trip);
  const dishY=(trip:number)=>py+size*(-1+4*trip);
  const lx=$derived(mix(mix(sourceX(k),dishX(k),carry),k===0?sourceX(1):285,back));
  const ly=$derived(mix(mix(51+34*ease(f,0,.15)-44*ease(f,.22,.38),dishY(k)-37,carry),k===0?51:44,back));
  const tip=$derived(57*(ease(f,.575,.74)-ease(f,.80,.93)));
</script>

{#snippet portion(t:number,i:number,x:number,y:number)}
  <!-- Each morsel slides to the bowl's lip, then leaves it and lands beside the potatoes. -->
  {#each leaves as s (s.i)}
    {@const at=.626+.053*(1-s.x)/2+.008*(s.i%3)}
    {@const slip=ease(t,at-.06,at)}
    {@const drop=part(t,at,at+.124)}
    {@const xx=x+size*(s.x*12)}
    {@const yy=y+size*(s.y*5.2-3.1*(1-s.x*s.x-s.y*s.y))}
    {@const a=tip*Math.PI/180}
    {@const dx=mix(13*s.x,14,slip)}
    {@const dy=mix(s.y*3-3,0,slip)}
    <g transform="translate({mix(lx+dx*Math.cos(a)-dy*Math.sin(a),xx,drop)} {mix(ly+dx*Math.sin(a)+dy*Math.cos(a),yy,drop*drop)}) rotate({s.angle*.72+tip*(1-drop)}) scale({mix(.49,size*.67,drop)})">
      {#if s.i===7}{@render appleChunk(i,1)}{:else}{@render ribbon(s.i+i*5,1)}{/if}
    </g>
  {/each}
  {#each sausage as v,j (v)}
    {@const at=.658+.03*j}
    {@const slip=ease(t,at-.072,at)}
    {@const drop=part(t,at,at+.115)}
    {@const a=tip*Math.PI/180}
    {@const dx=mix(v[0],14,slip)}
    {@const dy=mix(v[1]-4,.2,slip)}
    <g transform="translate({mix(lx+dx*Math.cos(a)-dy*Math.sin(a),x+v[0]*size,drop)} {mix(ly+dx*Math.sin(a)+dy*Math.cos(a),y+(v[1]-2)*size,drop*drop)}) rotate({v[2]*(i?-1:1)+tip*(1-drop)}) scale({mix(.56,size*.67,drop)})">{@render log(i+j,1)}</g>
  {/each}
{/snippet}

{#if focus<1}
  <g transform="translate({81-174*focus} 85) scale(.53) translate(-160 -93)"><Hob step={10} progress={1} serving={1+k+fill}/></g>
{/if}
<g transform="translate({px} {py}) scale({size})">
  <g transform="scale(1 1.13)">{@render plate()}</g>
  <g transform="translate(24 -1) scale(.74 .87)">{@render mash()}</g>
  {#each scoops as i (i)}
    {@const juice=ease(time-i,.75,.845)}
    {#if juice>0}<g transform="translate({-31+17*i} {-1+4*i}) scale({Math.sqrt(juice)})"><path d="M-19 2 Q-19 -5 -8 -5 Q-2 -8 6 -5 Q16 -5 19 -.5 Q21 5 10 5 Q3 9 -7 7 Q-16 7 -19 2Z" fill="#863e53" stroke="#733548" stroke-width=".8"/><path d="M-13 4q6 2 9 1" stroke="#ba7989" stroke-width=".9" fill="none"/></g>{/if}
  {/each}
</g>
{#if p<.80}
  <g transform="translate({lx} {ly}) rotate({tip}) scale(1.2) translate(11 1)" opacity={k===1?1-back:1}>
    <KitchenLadle full={fill*(1-ease(f,.64,.805))} liquid="#873e54"/>
  </g>
{/if}
{#each scoops as i (i)}
  {@const t=part(time-i)}
  {#if t>.15}<g opacity={ease(t,.15,.23)}>{@render portion(t,i,dishX(i),dishY(i))}</g>{/if}
{/each}
{#if time>.8}<g transform="translate({px-18*size} {py-10*size}) scale(.78)">{@render steam(p,.48*ease(time,.8,1.2))}</g>{/if}
