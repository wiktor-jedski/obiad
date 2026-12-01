<svelte:options namespace="svg" />
<script lang="ts">
  import { burner } from './CarbonaraFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { plate } from './PierogiFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { pot } from './OssobucoFood.svelte';
  import { timer } from './PadThai.svelte';
  import { part, ease, mix } from './ZucchiniKitchen.svelte';
  import { meats, beef, bits, cover, rice, stock, vegetables } from './BeefMandiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const into=$derived(step===18);
  const clock=$derived(5*part(p,into?.025:.18,into?.69:.96));
  const batch=$derived(Math.min(4,Math.floor(clock)));
  const phase=$derived(clock-batch);
  const recenter=$derived(into?ease(p,.71,.83):0);
  const closed=$derived(into?ease(p,.81,.91):1-ease(p,.005,.16));
  const potX=$derived(mix(96,160,recenter)), potY=$derived(mix(106,93,recenter)), potSize=$derived(mix(.64,1,recenter));
  const px=(i:number)=>potX+potSize*(meats[i][0]-160);
  const py=(i:number)=>potY+potSize*(meats[i][1]+(into?-3:1.6)-93);
  const tx=(i:number)=>230+.63*(meats[i][0]-160);
  const ty=(i:number)=>137+.72*(meats[i][1]-93);
  function pair(k:number,f:number){
    const go=ease(f,.21,.76), back=ease(f,.79,1), next=Math.min(4,k+1);
    const sx=(n:number)=>into?(tx(n)+tx(n+5))/2:(px(n)+px(n+5))/2;
    const sy=(n:number)=>into?(ty(n)+ty(n+5))/2:(py(n)+py(n+5))/2;
    const dx=into?(px(k)+px(k+5))/2:(tx(k)+tx(k+5))/2;
    const dy=into?(py(k)+py(k+5))/2:(ty(k)+ty(k+5))/2;
    return [mix(mix(sx(k),dx,go),sx(next),back),mix(mix(sy(k),dy,go)-44*Math.sin(Math.PI*go),sy(next),back)-27*Math.sin(Math.PI*back)];
  }
  const tool=$derived(pair(batch,phase));
</script>
<g transform="translate({potX} {potY}) scale({potSize}) translate(-160 -93)">
  {@render burner(160,180,into?.30:0)}{@render pot(into?'#ac8c55':'#8a6c45')}
  {#if into}{@render rice(1)}{:else}{@render stock(1)}
    {#each vegetables as s (s.i)}<g transform="translate({160+83*s.x} {93+17*s.y}) rotate({s.angle}) scale(.76)">{@render bits(s.i,1)}</g>{/each}
  {/if}
</g>
<g transform="translate(230 141) scale(1.02 .95)" opacity={1-recenter}>{@render plate()}</g>
{#if p>(into?.015:.15) && p<(into?.72:.98)}
  <g transform="translate({tool[0]} {tool[1]+4-23*(1-ease(p,into?.015:.15,into?.04:.195))}) scale(.73 .78) rotate({13*ease(phase,.68,.78)})" opacity={1-ease(p,into?.675:.946,into?.72:.98)}>{@render slotted()}</g>
{/if}
{#each meats as m,i (m)}
  {@const t=part(clock-i%5)}
  {@const go=ease(t,.21,.76)}
  {@const pack=.38*Math.sin(Math.PI*go)}
  {@const j=(i+5)%10}
  {@const bx=into?tx(i):px(i)}
  {@const by=into?ty(i):py(i)}
  {@const ex=into?px(i):tx(i)}
  {@const ey=into?py(i):ty(i)}
  {@const x=mix(bx,ex,go)+pack*mix((into?tx(j):px(j))-bx,(into?px(j):tx(j))-ex,go)}
  {@const y=mix(by,ey,go)-44*Math.sin(go*Math.PI)}
  <g transform="translate({x} {y}) rotate({(i%3-1)*7}) scale({into?mix(.69,.85*potSize,go):mix(.9*potSize,.69,go)} {into?mix(.62,.68*potSize,go):mix(.9*potSize,.62,go)})">
    {@render beef(i,1,1,into?0:.82*(1-ease(t,.20,.31)))}
  </g>
{/each}
<g transform="translate({potX} {potY}) scale({potSize}) translate(-160 -93)">
  {@render cover(closed,-1)}
  <g opacity={into?.22+.6*closed:.6*(1-closed)}>{@render steam(into?235:157,into?89:72,p)}</g>
</g>
{#if into && p>.88}<g opacity={ease(p,.88,.94)}>{@render timer('10 min',ease(p,.88,.99))}</g>{/if}
