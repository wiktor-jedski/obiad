<svelte:options namespace="svg" />
<script lang="ts">
  import Processor from './FlamicheDough.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { part, ease, mix } from './ZucchiniKitchen.svelte';
  import { leaf, openChilli, paste } from './NuttyChickenCurryFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const foods=[
    ['pod',-37,-10,-20,-6],['pod',-32,3,11,-10],['garlic',47,0,24,4],
    ['ginger',-11,-9,-34,3],['ginger',0,-2,-17,8],['ginger',-6,5,7,9],['ginger',6,6,30,-5],
    ['leaf',25,-12,-12,-6],['leaf',34,-6,5,3],['leaf',18,-3,31,-12],
    ...Array.from({length:9},(_,i)=>['stem',-34+(i%3)*10,11+Math.floor(i/3)*2,-27+(i%5)*11,Math.floor(i/3)*3])
  ].map(([kind,x,y,tx,ty],i)=>({kind:String(kind),x:Number(x),y:Number(y),tx:Number(tx),ty:Number(ty),i}));
  const pos=$derived(ease(p,.025,.17));
  const lipX=$derived(mix(123,158,pos));
  const lipY=$derived(mix(101,65,pos));
  const tilt=$derived(27*ease(p,.12,.25));
  const rack=$derived(ease(p,.34,.43));
  const lid=$derived(ease(p,.37,.45)-ease(p,.59,.65)+ease(p,.74,.80)-ease(p,.925,.99));
  const pulse=$derived(Math.sin(part(p,.45,.585)*Math.PI*6)+Math.sin(part(p,.80,.92)*Math.PI*6));
  const fine=$derived(.62*ease(p,.45,.58)+.38*ease(p,.8,.92));
  const jiggle=$derived(1.2*pulse);
</script>

<defs>
  <!-- Reuse the empty Flamiche food processor. At this pose the sieve and loading spoon
       are above the rim; the clip selects only the appliance, including its spindle. -->
  <clipPath id="{id}-machine"><rect x="90" y="72" width="155" height="106"/></clipPath>
  <clipPath id="{id}-unsliced"><rect x="-25" y="-15" width="76" height="35"/></clipPath>
</defs>
<g transform="translate({20+jiggle} 0)" clip-path="url(#{id}-machine)"><Processor step={1} progress={0}/></g>
{#if rack<1}<g transform="translate({lipX-162*rack} {lipY-10*rack}) rotate({tilt}) scale(.69 .82) translate(-84 0)">{@render plate()}</g>{/if}
{#if fine>0}<g transform="translate({181+jiggle} 129) scale({.7+1.23*fine} {.6+1.4*fine})" opacity={Math.min(1,fine*3)}>{@render paste()}</g>{/if}
{#each foods as s (s.i)}
  {@const at=.15+.095*(1-(s.x+43)/108)+.013*(s.i%3)}
  {@const slide=ease(p,at,at+.054)}
  {@const fall=part(p,at+.054,at+.133)}
  {@const a=tilt*Math.PI/180}
  {@const u=.69*(s.x-84)*(1-slide)}
  {@const v=.82*s.y*(1-slide)}
  {@const x=lipX+u*Math.cos(a)-v*Math.sin(a)}
  {@const y=lipY+u*Math.sin(a)+v*Math.cos(a)}
  {#if fine<1}<g transform="translate({mix(x,181+s.tx,fall)+pulse*(s.i%3+2)} {mix(y,122+s.ty,fall*fall)-3*Math.abs(pulse)}) rotate({tilt*(1-fall)+(s.i*13%36-18)*fall+24*pulse}) scale({(1-fine)*(.82+.07*fall)})">
    {#if s.kind==='pod'}<g transform="scale(.62 .84) translate(-12 0)" clip-path="url(#{id}-unsliced)">{@render openChilli()}</g>
    {:else if s.kind==='ginger'}<path d="m-6 -4 5 -2 6 2 2 4 -4 4 -7 -1Z" fill="#d5ad6e" stroke="#967344" stroke-width="1"/><path d="m-5 -3 5 -2 4 2 -4 3Z" fill="#f0d998" stroke="none"/>
    {:else if s.kind==='stem'}<path d="M-5 1l10 -3" stroke="#78984e" stroke-width="2.5"/>
    {:else if s.kind==='leaf'}<g transform="scale(.65)">{@render leaf()}</g>
    {:else}<g transform="scale(.85)">{@render garlic()}</g>{/if}
  </g>{/if}
{/each}
{#if Math.abs(pulse)>.02}<path d="M{149+jiggle} 128 q18 {-5*pulse} 32 -1 t31 {-2*pulse}" fill="none" stroke="#dfab72" stroke-width="2" opacity=".8"/>{/if}
<circle cx={216+jiggle} cy="160" r="7" fill="#dea952" opacity={Math.abs(pulse)} stroke="none"/>
{#if lid>0}
  <!-- Lid and feed tube from the same processor, independent of the jug while loading. -->
  <g transform="translate({181+jiggle+65*(1-lid)} {122-59*(1-lid)}) rotate({12*(1-lid)})" opacity={Math.min(1,3*lid)}>
    <rect x="-60" y="-46" width="120" height="11" rx="5" fill="#6f8887"/><path d="M-22 -46 l4 -19 h28 l3 19Z" fill="#bacac3"/><rect x="-19" y="-69" width="31" height="7" rx="2" fill="#788f8c"/>
  </g>
{/if}
{#if p>.58 && p<.81}
  {@const cup=ease(p,.59,.655)-ease(p,.744,.80)}
  {@const drain=ease(p,.66,.735)}
  {@const flow=ease(p,.658,.678)-ease(p,.725,.745)}
  <g transform="translate({209+48*(1-cup)} {58-12*(1-cup)}) rotate({-56*cup}) scale(.59) translate(27 25)" opacity={cup}>{@render measuringCup(.23*(1-drain),'#add9de')}</g>
  {#if flow>0}<path d="M209 58 Q198 65 192 122" fill="none" stroke="#aedce0" stroke-width={3*flow}/>{/if}
{/if}
