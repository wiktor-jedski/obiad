<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import BeefPrep from './BeefStewPrep.svelte';
  import { board, bowl, spoon, mix, part, ease } from './ZucchiniKitchen.svelte';
  import { roast, carrot } from './BeefStewFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { timer } from './PadThai.svelte';
  import { mustard } from './FlemishHutsepotFood.svelte';
  import { shred } from './CarrotPancakesFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { beef, beefBit } from './TraditionalCroatianGoulashFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const spiceColors=['#f6ead1','#494038','#b64b2a'];
  const doses=[-38,0,35,-22,5,28];
  const grains=sites(16);
  const shreds=sites(64);
  const sinew='M83 106 Q111 87 139 96 T186 92 Q213 83 234 95 Q212 91 190 101 Q167 108 138 102 T84 111Z';
  const edge=[[83,106],[111,87],[139,96],[167,105],[186,92],[213,83],[234,95]];
  const quadratic=(a:number,b:number,c:number,t:number)=>mix(mix(a,b,t),mix(b,c,t),t);
</script>

{#snippet trim()}
  {@const cut=ease(p,.16,.75)}
  {@const section=Math.min(2,Math.floor(cut*3))}
  {@const t=cut*3-section}
  {@const k=section*2}
  {@const x=quadratic(edge[k][0],edge[k+1][0],edge[k+2][0],t)}
  {@const y=quadratic(edge[k][1],edge[k+1][1],edge[k+2][1],t)+2}
  {@const away=ease(p,.75,.93)}
  <!-- The same raw-meat board used for the crosscuts, not the vegetable board. -->
  <path d="M56 77 H263 Q270 77 272 85 L293 156 Q297 170 283 170 H38 Q25 170 29 157 L48 84 Q50 77 56 77Z" fill="#af7064"/>
  <path d="M57 83 H260 Q264 83 266 89 L286 154 Q288 162 279 162 H42 Q35 162 37 155 L55 87Z" fill="#cb9583" stroke="#985f55" stroke-width="1.5"/>
  <rect x="255" y="146" width="18" height="6" rx="3" fill="#784c44" stroke="none"/>
  {@render roast()}
  <defs>
    <g id="{id}-tissue"><path d={sinew} fill="#e0d9ce" stroke="#bda89a" stroke-width="1.2"/><path d="M88 107 Q112 92 138 99 T188 97 Q214 86 230 94" stroke="#f7f0e2" stroke-width="2.1" fill="none"/></g>
    <clipPath id="{id}-attached"><rect x={x} y="78" width={238-x} height="40"/></clipPath>
    <clipPath id="{id}-free"><rect x="80" y="78" width={x-80} height="40"/></clipPath>
  </defs>
  {#if cut<1}<use href="#{id}-tissue" clip-path="url(#{id}-attached)"/>{/if}
  {#if cut>0}<g transform="translate({-5*away} {50*away}) rotate({10*cut*(1-away)} {x} {y})"><use href="#{id}-tissue" clip-path="url(#{id}-free)"/></g>{/if}
  {#if p<.99}<g opacity={1-ease(p,.93,.99)}><ChefKnife transform="translate({x-5*away} {y-23*(1-ease(p,.02,.16))+50*away-22*ease(p,.93,.99)}) rotate({-17+12*cut}) scale(-.61 .61) translate(48 22)"/></g>{/if}
{/snippet}

{#snippet beefBowl(coat:number,motion=0)}
  <g transform="scale(1.34 1.09)">{@render bowl()}</g>
  {#each beef as b,i (b)}
    {@const theta=motion*Math.PI*4}
    {@const u=(b[0]-160)/71}
    {@const v=(b[1]-93)/20}
    <g transform="translate({71*(u*Math.cos(theta)-v*Math.sin(theta))} {17*(u*Math.sin(theta)+v*Math.cos(theta))-4}) rotate({i%3*8-8+13*Math.sin(theta)}) scale({b[2]} {b[2]*.83})">{@render beefBit(0,coat)}</g>
  {/each}
{/snippet}
{#snippet seasoning()}
  {@const measure=6*part(p,.035,.61)}
  {@const stir=part(p,.64,.92)}
  {@const coat=ease(stir,.02,.98)}
  <g transform="translate(158 124)">{@render beefBowl(coat,stir)}</g>
  {#each doses as dx,i (dx)}
    {@const t=measure-i}
    {@const tx=158+dx}
    {@const ty=117+i%2*4}
    {@const sy=66-12*(1-ease(t,0,.2))}
    {@const size=i<4?.81:.51}
    {#if t>=0 && t<1}
      <g transform="translate({tx+28*ease(t,.78,1)} {sy-21*ease(t,.78,1)}) rotate({37*ease(t,.20,.63)}) scale({size})" opacity={1-ease(t,.78,1)}>
        {@render spoon()}
        {#if i>=3}<path d="M-13 0 q3 -4 7 -5 q4 -4 8 -4 q6 -.5 10 2 q-6 7 -16 8Z" fill={spiceColors[i-3]} stroke-width=".8" stroke="#99876b" opacity={1-ease(t,.28,.65)}/>{/if}
      </g>
    {/if}
    {#if i<3 && t>=0 && coat<1}
      {@const fall=ease(t,.30,.71)}
      <g transform="translate({tx+4*Math.sin(stir*9)} {mix(sy-1,ty,fall*fall)}) rotate({24*fall}) scale({.84+coat*.25} {.78-.27*coat})" opacity={1-coat}>{@render mustard()}</g>
    {:else if i>=3 && t>.29 && coat<1}
      {#each grains as g (g.i)}
        {@const fall=part(t,.29+g.i*.013,.53+g.i*.015)}
        {#if fall>0}<ellipse cx={tx+mix(1,18,fall)*g.x} cy={mix(65,ty+7*g.y,fall*fall)} rx={i===3?1.65:1.28} ry="1.12" fill={spiceColors[i-3]} stroke={i===3?'#c5b697':'none'} stroke-width=".5" opacity={1-coat}/>{/if}
      {/each}
    {/if}
  {/each}
  {#if p>.6 && p<.98}<g opacity={ease(p,.60,.65)-ease(p,.92,.98)}><WoodenSpoon x={158+54*Math.sin(stir*Math.PI*4)} y={124+10*Math.cos(stir*Math.PI*4)-26*(1-ease(p,.60,.65))-20*ease(p,.92,.98)} angle={26+12*Math.cos(stir*Math.PI*4)}/></g>{/if}
{/snippet}

{#snippet chill()}
  {@const cover=ease(p,.015,.19)}
  {@const slide=ease(p,.20,.53)}
  {@const close=ease(p,.56,.77)}
  <defs><clipPath id="{id}-body"><path d="M150 0 H284 V58 H276 V174 H284 V195 H150Z"/></clipPath><clipPath id="{id}-door"><path d="M276 60 L312 70 V187 L276 174Z"/></clipPath></defs>
  <g clip-path="url(#{id}-body)">{@render fridge()}</g>
  <g transform="translate({mix(83,218,slide)} {mix(128,116,slide)-15*Math.sin(Math.PI*slide)}) scale({mix(.78,.42,slide)})">
    {@render beefBowl(1)}
    <g transform="translate(0 {-28*(1-cover)})" opacity={cover}>
      <path d="M-95 0 Q-89 -25 -34 -27 Q1 -32 45 -25 Q86 -22 95 0 Q93 15 0 20 Q-78 19 -95 3Z" fill="#d2e7e2" fill-opacity=".4" stroke="#698a8b" stroke-width="2.4"/>
      <path d="M-85 0 Q-64 14 0 16 Q66 14 85 3 M-72 -9 Q-61 -17 -41 -19" fill="none" stroke="#eaf3e9" stroke-width="2.4"/>
    </g>
  </g>
  {#if close<.24}<g transform="translate(276 0) scale({1-close/.24} 1) translate(-276 0)" clip-path="url(#{id}-door)">{@render fridge()}</g>
  {:else}
    {@const open=part(close,.24,1)}
    <g transform="translate(276 0) scale({open} 1) translate(-276 0)">
      <rect x="158" y="60" width="118" height="113" rx="5" fill="#c7d7cc" stroke="#7c9691"/>
      <path d="M166 70 l97 -1 M165 74 v82" fill="none" stroke="#e7eee2" stroke-width="2.2"/><rect x="169" y="80" width="6" height="33" rx="3" fill="#839794"/>
    </g>
  {/if}
  <g opacity={ease(p,.58,.74)}>{@render timer('1 h',part(p,.74,.98))}</g>
{/snippet}

{#snippet onions()}
  {@render board()}
  {#each [0,1] as i (i)}
    {@const start=.025+i*.46}
    <g class="onion" style:--knife={ease(p,start,start+.02)-ease(p,start+.41,start+.46)} transform="translate({i?85:-14} {i?34:19}) scale(.83)"><OnionPrep action="dice" progress={part(p,start,start+.42)}/></g>
  {/each}
{/snippet}
{#snippet grate()}
  {@const work=2*part(p,.02,.935)}
  {@const leave=ease(p,.935,1)}
  {@render board()}
  <g transform="translate({23*leave} {-61*leave})" opacity={1-leave}><BoxGrater/></g>
  {#each [0,1] as i (i)}
    {@const local=part(work-i)}
    {@const clock=3*part(local,.15,.93)}
    {@const k=Math.min(2,Math.floor(clock))}
    {@const phase=clock-k}
    {@const down=ease(phase,.035,.68)}
    {@const stroke=down-ease(phase,.70,1)}
    {@const length=141*(1-(k+down)/3)}
    {@const approach=ease(local,0,.15)}
    {#if length>.01}<g transform="translate({mix(33+i*7,175-16*stroke-.76*length,approach)} {mix(106+i*30,62+55*stroke,approach)}) scale(.76)">
      <clipPath id="{id}-root{i}"><rect x="-1" y="-17" width={length+1} height="34"/></clipPath><g clip-path="url(#{id}-root{i})">{@render carrot()}</g>
    </g>{/if}
  {/each}
  {#each shreds as s (s.i)}
    {@const n=s.i%32/32*3}
    {@const release=Math.floor(s.i/32)+.15+.26*(Math.floor(n)+.07+.58*(n%1))}
    {@const fall=part(work,release,release+.13)}
    {#if fall>0}<g transform="translate({mix(168-10*(n%1),155+57*s.x,fall)} {mix(110,153+12*s.y-4*(1-Math.abs(s.x)),fall*fall)}) rotate({mix(76,s.angle,fall)}) scale(1.17)">{@render shred(s.i%44)}</g>{/if}
  {/each}
{/snippet}
{#if step===1}{@render trim()}
{:else if step===2}<BeefPrep step={2} progress={p}/>
{:else if step===3}{@render seasoning()}
{:else if step===4}{@render chill()}
{:else if step===8}{@render onions()}
{:else if step===9}<BeefPrep step={5} progress={.34+.66*p}/>
{:else if step===10}{@render grate()}{/if}
<style>
  .onion > :global(path), .onion > :global(ellipse) { display:none; }
  .onion :global(g[stroke='#342d27']) { opacity:var(--knife); }
</style>
