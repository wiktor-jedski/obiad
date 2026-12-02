<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { bowl,ease,mix,part } from './ZucchiniKitchen.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { riceMound } from './LambBiryaniFood.svelte';
  import { finished,morsel,broth,type Kind } from './VietnameseStyleVeggieHotpotFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const sourceX=85,sourceY=82,scale=.74;
  const closest=(v:typeof finished[number])=>(v.x-17)**2+(2.6*(v.y+2))**2;
  const take:Record<Kind,number>={squash:2,beans:3,onions:2,leaves:1,mince:3};
  const key=(v:typeof finished[number])=>v.kind+v.i;
  const load=(Object.keys(take) as Kind[]).flatMap(kind=>finished.filter(v=>v.kind===kind).sort((a,b)=>closest(a)-closest(b)).slice(0,take[kind]));
  const chosen=new Set(load.map(key));
  const remain=finished.filter(v=>!chosen.has(key(v)));
  const plated=finished.filter(v=>(v.kind==='squash'?v.i%2===0:v.i%3===0));
  const dip=$derived(ease(p,.02,.22));
  const gather=$derived(ease(p,.22,.35));
  const carry=$derived(ease(p,.35,.64));
  const tip=$derived(ease(p,.62,.71)-ease(p,.79,.88));
  const clear=$derived(ease(p,.81,.94));
  const frame=$derived(ease(p,.84,.99));
  const bowlX=$derived(143-29*frame),bowlY=$derived(142-20*frame);
  const lx=$derived(mix(sourceX+17*scale,bowlX+5,carry)+15*(1-dip)+49*clear);
  const ly=$derived(mix(sourceY-2*scale,bowlY-27,carry)-32*(1-dip)-41*Math.sin(carry*Math.PI)-76*clear);
  const head=$derived(part(p,.662,.708)),tail=$derived(part(p,.742,.788));
  const portion=$derived(ease(p,.708,.80));
</script>

<!-- One final ladleful tops up the serving bowl; keep the rice beside the broth. -->
<g transform="translate({sourceX-212*frame} {sourceY-13*frame}) scale({scale})">
  <g transform="scale(1.23 1.04)">{@render saucepan(id,1-.10*gather,broth)}</g>
  {#each remain as v (key(v))}
    <g transform="translate({v.x} {v.y}) rotate({v.angle*(v.kind==='squash'?.50:1)})">{@render morsel(v.kind,v.i,1)}</g>
  {/each}
  <g opacity=".42">{@render steam(-31,-8,p)}</g>
</g>

<g transform="translate({251-18*frame} {109+6*frame}) scale(.77 .85)">
  {@render bowl()}<g transform="translate(0 -3)">{@render riceMound(60,14,1)}</g>
  <g opacity=".38">{@render steam(1,-17,p+.22)}</g>
</g>
<g transform="translate({bowlX} {bowlY})">
  <g transform="scale(1.01 .93)">{@render bowl()}</g>
  <ellipse rx={57+8*portion} ry={10.9+2.6*portion} cy={1-portion} fill={broth} stroke="none"/>
  {#each plated as v (key(v))}
    <g transform="translate({-.81*v.x-6} {v.y*.84+1}) rotate({-v.angle*(v.kind==='squash'?.48:1)}) scale(.94)">{@render morsel(v.kind,v.i,1)}</g>
  {/each}
  <g opacity={.32+.25*portion}>{@render steam(-32,-13,p+.15)}{@render steam(28,-11,p+.44)}</g>
</g>

{#if clear<1}
  <g transform="translate({lx} {ly}) rotate({38*tip}) scale(.99) translate(11 1)" opacity={1-clear}>
    <KitchenLadle full={gather*(1-ease(p,.66,.752))} liquid={broth}/>
  </g>
  {#if head>tail}
    {@const sx=lx+10*Math.cos(38*tip*Math.PI/180)}
    {@const sy=ly+10*Math.sin(38*tip*Math.PI/180)}
    <path d="M{sx} {sy} Q{sx+1} {sy+8} {bowlX+16} {bowlY+1}" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} stroke={broth} stroke-width="4.7" fill="none"/>
  {/if}
{/if}
{#each load as v,j (key(v))}
  {@const fall=part(p,.65+.026*(j%3),.764+.027*(j%3))}
  {@const dx=(j%4-1.5)*4.4}
  {@const dy=-1-(j%3)*1.24}
  {@const bx=mix(sourceX+v.x*scale,lx+dx+7*tip,gather)}
  {@const by=mix(sourceY+v.y*scale,ly+dy+dx*.44*tip,gather)}
  <g transform="translate({mix(bx,bowlX+11+(j%4-1.5)*11,fall)} {mix(by,bowlY-5+Math.floor(j/4)*4.1,fall*fall)}) rotate({v.angle*.64+25*tip}) scale({mix(scale-.14*gather,1,fall)})">{@render morsel(v.kind,v.i,1)}</g>
{/each}
