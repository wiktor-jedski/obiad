<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { filmWrap } from './BeefWellingtonFood.svelte';
  import { roll, block, face, platter, soyDish } from './SushiFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const maki=$derived(step===16 || step===17);
  const serve=$derived(step===17 || step===24);
  const count=$derived(maki?5:6);
  const left=$derived(maki?-84:-80);
  const width=$derived((80-left)/count);
  const passes=$derived(serve?count-1:part(p,.045,.93)*(count-1));
  const beat=$derived(Math.min(count-2,Math.floor(passes)));
  const f=$derived(passes-beat);
  const remainder=$derived(count-1-Math.min(count-1,Math.floor(passes+.45)));
  const spacing=$derived(beat+ease(f,.55,.88));
  const portions=[0,1,2,3,4,5];
  const table=$derived(serve?ease(p,.60,.90):0);
  const base=143, y=121;
</script>

{#snippet plastic()}
  {#if maki}<g transform="translate(-2 0) scale(1.09 .78)">{@render filmWrap(1)}</g>
  {:else}<path d="M-82 -9 L-70 -25 L76 -25 L82 -10 L82 18 H-82Z" fill="#d1e5e4" fill-opacity=".27" stroke="#b9d1d1" stroke-width="1.7"/><path d="M-72 -12 l10 -8 34 -1 m-13 30 23 -4 20 1 m18 -20 11 2 17 -3 m-2 26 12 -3 9 -1" fill="none" stroke="#eff9f4" stroke-width="2"/>{/if}
{/snippet}
{#snippet cutFace(x:number,amount:number)}
  {#if amount>0}
    {#if maki}<g transform="translate({x} 0) scale({.34*amount} .96)">{@render face(id)}</g>
    {:else}<g transform="translate({x} 0) scale({amount} 1)"><path d="M0 -9 L4 -22 L4 3 L0 16Z" fill="url(#{id}-rice)" stroke="#b5aa90" stroke-width="1"/><path d="M0 -9 L4 -22 V-16 L0 -3Z" fill="#e49479" stroke="#b97d61" stroke-width=".8"/></g>{/if}
  {/if}
{/snippet}

<defs>
  <g id="{id}-solid">{#if maki}{@render roll(id)}{:else}{@render block(id)}{/if}</g>
  <g id="{id}-film">{@render plastic()}</g>
</defs>
<g transform="translate({-340*table} 0)">{@render board()}</g>
{#if serve}<g transform="translate(0 {-208*(1-table)})">{@render platter()}{@render soyDish(250,106,.86)}</g>{/if}
{#each portions as i (i)}
  {#if i<count && i>=remainder}
    {@const a=i===remainder?left:left+i*width}
    {@const b=left+(i+1)*width}
    {@const center=(a+b)/2}
    {@const clipA=i===remainder?a-30:a}
    {@const clipB=i===count-1?b+30:b}
    {@const gap=9.4*Math.max(0,spacing-(count-i-1))}
    {@const faceOpen=i===count-1?0:ease(passes,count-2-i+.55,count-2-i+.84)}
    {@const peel=serve?ease(p,.035+i*.060,.25+i*.060):0}
    {@const place=serve?ease(p,.57+i*.024,.86+i*.023):0}
    {@const lifted=serve?ease(p,.54+i*.023,.66+i*.022)-ease(p,.79+i*.023,.88+i*.022):0}
    {@const destX=i<3?87+i*55:(maki?113:90)+(i-3)*55}
    {@const destY=i<3?119:144}
    {@const cx=mix(base+center+gap,destX,place)}
    {@const cy=mix(y,destY,place)-28*lifted}
    {@const stand=maki?ease(place,.13,.86):0}
    <clipPath id="{id}-section-{i}"><rect x={clipA} y="-35" width={clipB-clipA} height="71"/></clipPath>
    <clipPath id="{id}-attached-{i}"><rect x={mix(clipA,clipB,peel)} y="-35" width={(clipB-clipA)*(1-peel)} height="71"/></clipPath>
    <g transform="translate({cx} {cy}) rotate({(maki?-9:9)*place}) scale({1-.10*place} {1-.30*place}) translate({-center} 0)">
      <g opacity={1-stand}>
        <use href="#{id}-solid" clip-path="url(#{id}-section-{i})"/>
        {@render cutFace(b,faceOpen)}
      </g>
      {#if stand>0}
        <g transform="translate({mix(b-2,center,stand)} 0)" opacity={stand}>
          <path d="M-18 -6 Q0 -24 18 -6 V8 Q18 18 0 20 Q-18 20 -18 8Z" fill="url(#{id}-seaweed)" stroke="#21382d" stroke-width="1.7"/>
          <g transform="translate(0 -5) scale(1 .81)">{@render face(id)}</g>
        </g>
      {/if}
      {#if peel<1}<use href="#{id}-film" clip-path="url(#{id}-attached-{i})"/>{/if}
      {#if peel>0 && peel<1}
        {@const edge=mix(clipA,clipB,peel)}
        {@const h=60*peel}
        <g opacity={1-ease(peel,.76,1)}><path d="M{edge} -20 Q{edge-8} {-21-h*.55} {edge-22*peel} {-22-h} l{16*peel} {-3*peel} l{13*peel} {6*peel} Q{edge+3} {-16-h*.4} {edge} 17Z" fill="#d4eaec" fill-opacity=".63" stroke="#abc9cc" stroke-width="1.2"/><path d="M{edge-14*peel} {-19-h*.89} l{12*peel} {14*peel} l{-2*peel} {8*peel}" fill="none" stroke="#f2faf6" stroke-width="1.3"/></g>
      {/if}
    </g>
  {/if}
{/each}
{#if !serve && p<.995}
  {@const cut=left+(count-1-beat)*width}
  {@const contact=ease(f,.065,.55)-ease(f,.6,.83)}
  {@const x=base+cut-(beat===count-2?0:width*ease(f,.82,1))}
  <g opacity={1-ease(p,.94,.995)}><ChefKnife transform="translate({x} {94+47*contact-5*ease(p,.94,.995)}) rotate(-105) scale(.62) translate(48 22)"/></g>
{/if}
