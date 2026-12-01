<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { plate, mash } from './PierogiFood.svelte';
  import { riceMound } from './LambBiryaniFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { part, ease, mix } from './ZucchiniKitchen.svelte';
  import { pan, food, patch, gravy, onions, veg, tomatoes, discs, lentils, type Kind } from './VegetarianCasseroleFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const sides=[[57,143],[160,156],[263,143]];
  const px=160,py=65,s=.73;
  const background=[...onions.slice(0,12),...veg.slice(0,13),...tomatoes.slice(0,9),...discs.slice(0,3),...lentils.slice(0,24)];
  const grains=sites(31),wild=sites(15);
  const kinds:Kind[]=['courgette','red','carrot','tomato','yellow','celery','lentil','lentil','lentil','lentil','lentil','lentil','lentil','lentil'];
  const serving=sites(kinds.length).map(s=>({...s,kind:kinds[s.i]}));
  const time=$derived(3*part(p,.035,.94));
  const current=$derived(Math.min(2,Math.floor(time)));
  const t=$derived(time-current);
  const mouthX=(i:number)=>px-24+24*i;
  const mouthY=(i:number)=>py+(i%2?3:-2);
  function path(i:number,f:number){
    const lift=ease(f,.26,.60), drip=ease(f,.60,.84), back=ease(f,.84,1);
    const next=Math.min(2,i+1);
    const x=mix(mix(mouthX(i),sides[i][0]+14,lift),mouthX(next),back);
    const y=mix(mix(mouthY(i)-17*(1-ease(f,0,.15)),sides[i][1]-27,lift)-40*Math.sin(lift*Math.PI),mouthY(next)-17,back)-20*Math.sin(back*Math.PI);
    return {x,y,lift,drip,back,tilt:55*(ease(f,.55,.69)-ease(f,.82,.94))};
  }
  const ladle=$derived(path(current,t));
</script>

{#snippet side(i:number)}
  {#if i===0}
    {@render riceMound(20,9,1)}
    {#each wild as q (q.i)}<path transform="translate({18*q.x} {7*q.y-2}) rotate({q.angle*1.6})" d="M-2.8 .7q1.5 -2.4 5.9 -1.6Q1.5 1 -2.8 .7Z" fill="#664e3e" stroke="#544037" stroke-width=".45"/>{/each}
  {:else if i===1}<g transform="scale(.60 .81)">{@render mash()}</g>
  {:else}
    <path d="M-19 2Q-22 -3 -17 -5q2 -5 7 -5q5 -5 10 -3q8 -1 11 4q6 0 7 5q6 6 -.5 9q-20 8 -36 -1Z" fill="#d5b57a" stroke="#ac8c56" stroke-width="1.1"/>
    {#each grains as q (q.i)}<g transform="translate({18*q.x} {8*q.y-2}) rotate({q.angle})"><ellipse rx="1.8" ry="1.45" fill={q.i%3?'#e7ce92':'#c6a565'} stroke="#b09866" stroke-width=".52"/><path d="M-1.6 -.2q-.2 2 2 1.4l.7 -.8" stroke="#fff0c8" stroke-width=".72" fill="none"/></g>{/each}
  {/if}
{/snippet}

<g transform="translate({px} {py}) scale({s}) translate(-160 -110)">
  {@render pan(-1)}{@render patch(1,1)}
  {#each background as q (q.kind+q.i)}<g transform="translate({160+q.x} {110+q.y}) rotate({q.a}) scale({q.kind==='lentil'?.55:.63} .51)">{@render food(q.kind,q.i,1)}</g>{/each}
</g>
<g opacity=".55">{@render steam(px,py-10,p)}</g>
{#each sides as pos,i (pos)}
  <g transform="translate({pos[0]} {pos[1]}) scale(.74 1.02)">{@render plate()}</g>
  <g transform="translate({pos[0]-15} {pos[1]-1})">{@render side(i)}</g>
  {@const fill=ease(time,i+.64,i+.85)}
  {#if fill>0}<g transform="translate({pos[0]+15} {pos[1]}) scale({Math.sqrt(fill)})">
    <path d="M-21 0q1 -7 8 -7q7 -5 16 -3q9 -1 13 3q8 2 6 8q-2 7 -13 7q-10 4 -19 0q-10 0 -11 -8Z" fill={gravy} stroke="#91402d" stroke-width="1"/>
  </g>{/if}
{/each}

<!-- Keep the footprint of each scoop visible until the ladle dips to that patch. -->
{#if p<.997}
  {@const full=ease(t,.11,.25)-ease(t,.61,.82)}
  <g transform="translate({ladle.x} {ladle.y}) rotate({ladle.tilt}) scale({mix(.78,.97,ladle.lift)-.19*ladle.back}) translate(11 1)" opacity={1-ease(p,.94,.997)}>
    <KitchenLadle {full} liquid={gravy}/>
  </g>
{/if}
{#each sides as pos,i (pos)}
  {@const f=part(time-i)}
  {@const spoon=path(i,f)}
  {@const loaded=ease(f,.12,.25)}
  {#if f>.59 && f<.84}
    {@const head=ease(f,.595,.65)}
    {@const tail=ease(f,.77,.84)}
    <path d="M{spoon.x+8} {mix(spoon.y+7,pos[1],tail)} Q{spoon.x+10} {mix(spoon.y+8,pos[1],(head+tail)/2)} {mix(spoon.x+8,pos[0]+15,head)} {mix(spoon.y+7,pos[1],head)}" stroke={gravy} stroke-width="4.7" fill="none"/>
  {/if}
  {#each serving as q (q.i)}
    {@const falling=part(f,.601+.009*q.i,.702+.009*q.i)}
    {@const dx=mix(q.x*10,q.x*8,loaded)}
    {@const x=mix(mix(mouthX(i)+dx,spoon.x+dx+5*ease(f,.58,.68),loaded),pos[0]+16+17*q.x,falling)}
    {@const y=mix(mix(mouthY(i)+4*q.y,spoon.y+q.y*2-2+4*ease(f,.58,.68),loaded),pos[1]-2+6*q.y,falling*falling)}
    {@const scale=(q.kind==='lentil'?.40:q.kind==='courgette'?.47:.42)*mix(.82,1.22,falling)}
    <g transform="translate({x} {y}) rotate({q.angle*.53}) scale({scale} {scale*.86})">{@render food(q.kind,q.i,1)}</g>
  {/each}
{/each}
