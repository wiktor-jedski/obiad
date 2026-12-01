<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { timer } from './PadThai.svelte';
  import { pot, bubbles, stream } from './OssobucoFood.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { cuts, portion, chopped, bits, milk } from './BrownStewChickenFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const served=[2,4];
  const color=(cream:number,cook:number)=>`rgb(${128+53*cream-10*cook} ${81+43*cream-9*cook} ${57+29*cream-7*cook})`;
</script>

{#snippet base(cream:number,cook:number,heat:number,orbit:number,swirling=0)}
  {@render burner(160,180,heat)}
  {@render pot(color(cream,cook))}
  <path d="M77 91 q12 -8 34 -9 m70 28 q27 -1 42 -8" fill="none" stroke={cream>.44?'#dfb387':'#ba8359'} stroke-width="2"/>
  {#each bits as b (b.i)}
    {@const theta=.33*orbit}
    <g transform="translate({160+85*(b.u*Math.cos(theta)-b.v*Math.sin(theta))} {93+18*(b.v*Math.cos(theta)+b.u*Math.sin(theta))}) rotate({b.a+orbit*13}) scale({.73-.09*cook})">{@render chopped(b.k,b.i)}</g>
  {/each}
  {#if swirling>0}<g fill="none" opacity={swirling} stroke-linecap="round">
    <path d="M119 92 q7 -5 26 -6 q31 -2 48 4 q20 7 -8 12 q-27 4 -55 -2" stroke="#e9d4ad" stroke-width={3+2*swirling}/>
    <path d="M128 94 q22 6 46 -.5 q7 -2 -5 -4 m-38 10 q9 2 17 2" stroke="#f2e3c3" stroke-width="2"/>
  </g>{/if}
{/snippet}
{#snippet meat(i:number,cook:number,orbit=0)}
  {@const c=cuts[i]}
  <g transform="translate({160+1.33*c.x+4*orbit} {93+1.12*c.y+(i%2?1:-1)*1.3*orbit}) rotate({c.a+(i%2?5:-5)*orbit}) scale(.82)">
    {@render portion(id,i,.81+.12*cook,.83)}
    <path d="M-15 2 q5 -6 11 -4 m1 0 2 -.4" fill="none" stroke={cook>.4?'#dca571':'#b77b53'} stroke-width={1.2+cook*.6}/>
  </g>
{/snippet}

{#snippet cookAndStir()}
  {@const clock=part(p,.12,.92)}
  {@const cycle=part(p,.06,.915)*3*Math.PI*2}
  {@const wave=Math.sin(cycle)}
  {@render base(0,.35*clock,.54,wave)}
  {#each cuts as c,i (c)}{@render meat(i,.35*clock,wave)}{/each}
  {@render bubbles(p,160,94,83,17,.19+.60*clock)}
  <g opacity={.65*ease(p,.12,.51)}>{@render steam(170,72,p)}</g>
  <g opacity={ease(p,.02,.08)-ease(p,.92,.99)}><WoodenSpoon x={158+52*wave} y={91+8*Math.cos(cycle)-29*(1-ease(p,.02,.08))-36*ease(p,.91,.99)} angle={33+13*wave}/></g>
  <g opacity={ease(p,.045,.15)}>{@render timer('10 min',clock)}</g>
{/snippet}

{#snippet addCoconut()}
  {@const lower=ease(p,.015,.11)-ease(p,.76,.93)}
  {@const tip=ease(p,.07,.20)-ease(p,.74,.87)}
  {@const cream=ease(p,.185,.76)}
  {@const flow=ease(p,.17,.22)-ease(p,.725,.782)}
  {@const spin=part(p,.04,.94)*4*Math.PI*2}
  {@const wave=Math.sin(spin)}
  {@const blend=ease(p,.19,.32)-ease(p,.72,.95)}
  {@render base(cream,.35,.54,wave,blend)}
  {#each cuts as c,i (c)}{@render meat(i,.35,wave)}{/each}
  {@render bubbles(p,162,94,81,18,.38)}
  {#if p<.94}
    <g transform="translate({104-14*(1-lower)} {53-18*(1-lower)}) rotate({48*tip}) scale(.61) translate(-71 0)" opacity={1-ease(p,.80,.94)}>
      {@render bowl()}
      {#if cream<1}<ellipse cx={50*cream} rx={63*(1-cream)} ry={13*Math.sqrt(1-cream)} fill={milk} stroke="#ddd1b7" stroke-width=".8"/>{/if}
    </g>
    {@render stream(104,53,121,93,milk,7,flow)}
  {/if}
  <g opacity={ease(p,0,.05)-ease(p,.95,.998)}><WoodenSpoon x={167+37*wave} y={92+7*Math.cos(spin)-20*(1-ease(p,0,.06))-30*ease(p,.94,.998)} angle={28+11*wave}/></g>
{/snippet}

{#snippet finish()}
  {@const simmer=part(p,.09,.43)}
  {@const camera=ease(p,.54,.645)}
  {@const focus=ease(p,.944,.995)}
  {@const s=mix(1,.57,camera)}
  {@const px=mix(160,85,camera)-181*focus}
  {@const py=mix(93,92,camera)}
  {@const plateX=mix(405,232,camera)-72*focus}
  {@const plateY=136-13*focus}
  {@const plateScale=.90+.42*focus}
  {@const thick=.35+.65*simmer}
  {@const stock=color(1,thick)}
  {@const scoop=ease(p,.813,.844)}
  {@const carry=ease(p,.847,.896)}
  {@const tip=ease(p,.898,.921)}
  {@const gravy=ease(p,.907,.943)}
  <g transform="translate({px} {py}) scale({s}) translate(-160 -93)">
    {@render base(1,thick,.54-.34*ease(p,.014,.112),0)}
    {#each cuts as c,i (c)}{#if !served.includes(i)}{@render meat(i,thick)}{/if}{/each}
    {@render bubbles(p,158,94,76,15,.31+.19*Math.sin(p*15)**2)}
    <g opacity=".61">{@render steam(149,73,p)}</g>
  </g>
  <g transform="translate({plateX} {plateY}) scale({plateScale} {plateScale*1.14})">
    {@render plate()}
    <ellipse rx="77" ry="19" fill="none" stroke="#547b94" stroke-width="2.1"/>
    {#if gravy>0}<g transform="translate({-5*(1-gravy)} 0) scale({Math.sqrt(gravy)})">
      <path d="M-51 -1 Q-51 -8 -33 -9 Q-11 -15 5 -11 Q24 -14 42 -7 Q59 -5 55 2 Q52 11 31 11 Q9 16 -12 12 Q-35 15 -47 7 Q-56 4 -51 -1Z" fill={stock} stroke="#94633f" stroke-width="1"/>
      <path d="M-41 -2 q8 -5 18 -5 m49 15 q9 -1 13 -4" stroke="#e3b27e" stroke-width="1.7" fill="none"/>
      {#each bits.slice(0,20) as b (b.i)}<g transform="translate({70*b.u} {19*b.v}) rotate({b.a}) scale(.65)">{@render chopped(b.k,b.i)}</g>{/each}
    </g>{/if}
  </g>
  {#each served as i,j (i)}
    {@const f=part(p,.64+j*.083,.723+j*.083)}
    {@const transfer=ease(f,.11,.84)}
    {@const c=cuts[i]}
    {@const x=mix(px+s*1.33*c.x,plateX+(j===0?-19:22)*plateScale,transfer)}
    {@const y=mix(py+s*1.12*c.y,plateY+(j===0?-4:1)*plateScale,transfer)-27*Math.sin(transfer*Math.PI)}
    {@const scale=mix(s*.82,plateScale*.97,transfer)}
    <g transform="translate({x} {y}) rotate({mix(c.a,j===0?-19:12,transfer)}) scale({scale})">{@render portion(id,i,.81+.12*thick,.83)}<path d="M-15 2 q5 -6 11 -4" stroke="#dda777" stroke-width="1.7" fill="none"/></g>
    {#if f>0 && f<1}<g transform="translate({x} {y-2-9*(1-ease(f,0,.11))-13*ease(f,.84,1)}) scale(.58)" opacity={ease(f,0,.09)-ease(f,.87,1)}>{@render tongs(1-ease(f,0,.11)+ease(f,.84,.97))}</g>{/if}
  {/each}
  {#if p<.55}<g opacity={ease(p,.044,.11)-ease(p,.45,.55)}>{@render timer('≈ 20 min',simmer)}</g>{/if}
  {#if p>.38 && p<.55}
    {@const probe=ease(p,.38,.454)}
    <g transform="translate({160+1.33*cuts[4].x-171+13*ease(p,.507,.55)} {93+1.12*cuts[4].y-134-23*ease(p,.507,.55)})" opacity={1-ease(p,.507,.55)}>{@render thermometer(.68+.22*probe,'74°C')}</g>
  {/if}
  {#if p>.805 && p<.96}
    {@const x=mix(94,plateX-19,carry)}
    {@const y=mix(94,plateY-32,carry)-28*Math.sin(carry*Math.PI)-18*(1-scoop)-23*ease(p,.94,.96)}
    {@const angle=39*tip*Math.PI/180}
    {@const originX=x+12*Math.cos(angle)}
    {@const originY=y+12*Math.sin(angle)}
    <g transform="translate({x} {y}) rotate({39*tip}) scale(.96) translate(11 1)" opacity={ease(p,.805,.819)-ease(p,.94,.96)}>
      <KitchenLadle full={scoop*(1-gravy)} liquid={stock}/>
      {#if scoop>0 && gravy<1}<g transform="translate(-12 -2) scale({.43*scoop*(1-gravy)})">{@render chopped(5,1)}</g>{/if}
    </g>
    {@render stream(originX,originY,plateX-5,plateY,stock,4.4,ease(p,.899,.91)-ease(p,.932,.946))}
  {/if}
  {#if gravy>.65}<g opacity={ease(gravy,.65,1)}>{@render steam(plateX,plateY-14,p)}</g>{/if}
{/snippet}

{#if step===11}{@render cookAndStir()}{:else if step===13}{@render addCoconut()}{:else if step===14}{@render finish()}{/if}
