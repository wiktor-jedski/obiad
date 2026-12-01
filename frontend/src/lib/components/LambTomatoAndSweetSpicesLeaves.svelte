<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { board, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { bubbles } from './PierogiFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { vine, stalk } from './LambTomatoAndSweetSpicesFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cuts=[[-37,45,38,45],[-19,27,19,27],[-33,-50,-33,41],[33,-50,33,41],[-36,-33,36,-33],[-36,33,36,33]];
  const fragments=[[-55,-52,22,93,-16,1],[33,-52,23,93,15,2],[-33,-52,66,19,58,8],[-33,33,66,9,6,9]];
  const beds=[[163,102],[218,102],[257,113],[162,143],[214,146],[261,154]];
</script>

{#snippet trimmed()}
  {@const set=ease(p,.12,.32)}
  {@const lift=ease(p,.005,.12)}
  {@const beat=part(p,.34,.95)*6}
  {@const k=Math.min(5,Math.floor(beat))}
  {@const phase=beat-k}
  {@const line=cuts[k]}
  {@render board()}
  <g transform="translate({54-29*set} {87-13*lift-22*set}) scale(.57)" opacity={1-set}>
    {@render sieve()}
    {#each [-13,-5,9] as a (a)}<g transform="translate({a} {-5+a*.21}) rotate({2*a}) scale(.56 .32)">{@render vine(false)}{@render stalk()}</g>{/each}
  </g>
  {#each [-10,2,11] as d,i (d)}{@const q=(p*13+i*.31)%1}<path d="M0 -3 q-4 5 0 6 q4 -1 0 -6Z" transform="translate({54+d} {103-12*lift+26*q})" fill="#b7d7d4" stroke="#7aa9aa" stroke-width=".8" opacity={(1-ease(p,.14,.23))*Math.sin(Math.PI*q)}/>{/each}
  {#each [0,1] as a (a)}
    {@const cx=mix(55,a===0?102:209,set)}
    {@const cy=mix(82-13*lift,a===0?114:122,set)-23*Math.sin(set*Math.PI)}
    {@const s=mix(.35,a===0?.68:.82,set)}
    {@const hit=ease(beat,a+.46,a+.83)}
    <g transform="translate({cx} {cy}) scale({s} {s*mix(.56,1,set)})">
      {#if a===0}{@render vine()}{:else}
        <defs><g id="{id}-whole">{@render vine()}</g><clipPath id="{id}-centre"><rect x="-33" y="-33" width="66" height="66"/></clipPath></defs>
        <use href="#{id}-whole" clip-path="url(#{id}-centre)"/>
        {#each fragments as v,j (v)}{@const fly=ease(beat,2+j+.65,2+j+.97)}<clipPath id="{id}-off-{j}"><rect x={v[0]} y={v[1]} width={v[2]} height={v[3]}/></clipPath><g transform="translate({v[4]*fly} {v[5]*fly})"><use href="#{id}-whole" clip-path="url(#{id}-off-{j})"/></g>{/each}
      {/if}
      <g transform="translate({(a===0?-14:-54)*hit} {(a===0?23:12)*hit}) rotate({-79*hit} 0 25)">{@render stalk()}</g>
    </g>
  {/each}
  {#if p>=.32 && p<.99}
    {@const cx=k===0?102:209}
    {@const cy=k===0?114:122}
    {@const s=k===0?.68:.82}
    {@const travel=part(phase,.12,.79)}
    {@const x=k===0?mix(-20,20,travel):mix(line[0],line[2],travel)}
    {@const y=k<2?25:mix(line[1],line[3],travel)}
    <g opacity={ease(p,.32,.34)*(1-ease(phase,.80,.99))*ease(phase,0,.1)}><ChefKnife transform="translate({cx+s*x} {cy+s*y-10*(1-ease(phase,.02,.12))}) rotate({k===2||k===3?-101:-147}) scale(.54) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet blanch()}
  {@const into=ease(p,.08,.51)}
  {@const dip=ease(p,.50,.67)}
  {@const out=ease(p,.68,.88)}
  {@const x=mix(65,160,into)}
  {@const y=mix(93,101,into)-27*Math.sin(into*Math.PI)+10*dip}
  {@render burner(160,172,.83)}<SoupVessel fill="#98bbbb"/>
  <g transform="translate({x+40*out} {y-51*out}) scale(.91)" opacity={1-out}>{@render slotted()}</g>
  {#each [-13,-5,4,13] as a,i (a)}<g transform="translate({x+a*(.52+1.6*dip)} {y+a*.30-4+i*.8}) rotate({a*2}) scale(.49 {.29-.12*dip})">{@render vine(false,dip)}</g>{/each}
  <ellipse cx="160" cy="112" rx="60" ry="15" fill="#a2c9c4" stroke="none" opacity={.50*dip}/>
  {@render bubbles(p,.86)}{@render steam(170,91,p)}
  {#if dip>0}<g opacity={dip}>{@render clock(251,63,'10 min',part(p,.56,.98))}</g>{/if}
{/snippet}

{#snippet drying()}
  {@const run=part(p,.02,.95)*beds.length}
  {@const index=Math.min(beds.length-1,Math.floor(run))}
  {@const f=run-index}
  {@const swing=ease(f,.16,.68)}
  {@const back=ease(f,.75,1)}
  {@const x=mix(76,beds[index][0],swing*(1-back))}
  {@const y=mix(111,beds[index][1],swing*(1-back))-32*(Math.sin(swing*Math.PI)+Math.sin(back*Math.PI))}
  <g transform="translate(75 110) scale(.72 .83) translate(-160 -112)"><SoupVessel fill="#9cbbad"/>{@render bubbles(p,.28)}</g>
  <g transform="translate(208 126) scale(1.47 2.45)">{@render towel(.53*ease(p,.12,.82))}</g>
  <g transform="translate({x} {y}) scale(.65)" opacity={1-ease(p,.93,1)}>{@render slotted()}</g>
  {#each beds as b,i (b)}
    {@const u=run-i}
    {@const carry=ease(u,.16,.68)}
    {@const cx=mix(73+(i%3)*3,b[0],carry)}
    {@const cy=mix(109+(i%2)*2,b[1],carry)-32*Math.sin(carry*Math.PI)}
    <g transform="translate({cx} {cy}) rotate({(i%3-1)*11}) scale({.37+.1*carry} {.17+.25*carry})">{@render vine(false,1)}<path d="M-23 4 q7 -5 14 -5 m15 -9 6 -4" stroke="#dedba6" opacity={1-ease(u,.64,1.3)} stroke-width="3"/></g>
  {/each}
{/snippet}
{#if step===1}{@render trimmed()}{:else if step===2}{@render blanch()}{:else if step===3}{@render drying()}{/if}
