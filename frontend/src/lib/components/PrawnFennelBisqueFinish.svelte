<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl, ease, mix, part, sieve, spoon } from './ZucchiniKitchen.svelte';
  import { jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { snowflake } from './CurryRiceWithChickenFood.svelte';
  import { blended, coldCabinet, crumbs, grit, liddedBowl, pot, soupBowl, stock, strained, surface } from './PrawnFennelBisqueFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const fragments=crumbs.slice(0,12);
  const ice=[[-55,-2,-18],[-37,-11,15],[-9,-13,4],[32,-10,24],[56,-3,-12],[47,9,10],[13,13,-21],[-20,12,16],[-50,6,-6]];
</script>

{#snippet fragment(i:number)}
  <path d={i%2?'M-4 0 Q-2 -3 1 -2 L4 -.5 1 1 -2 1.5Z':'M-4 -1 L-1 -2 3 0 2 2 -1 .7 -4 1Z'} fill={i%2?'#aa5437':'#d48255'} stroke="#884a32" stroke-width=".8"/>
{/snippet}
{#snippet strain()}
  {@const feed=part(p,.035,.33)}
  {@const poured=ease(feed,.20,.83)}
  {@const press=part(p,.31,.73)}
  {@const passed=ease(press,.02,.94)}
  {@const liquid=.34*poured+.66*passed}
  {@const carry=ease(p,.745,.86)}
  {@const tip=ease(p,.855,.94)}
  {@const sx=mix(164,81,carry)}
  {@const sy=mix(89,101,carry)-12*Math.sin(carry*Math.PI)}
  {@const angle=-57*tip}
  {@const radians=angle*Math.PI/180}
  <g transform="translate(164 150) scale(1.04 .84)">{@render soupBowl(liquid,strained)}</g>
  {#if feed<1}
    <g transform="translate(132 69) rotate({42*ease(feed,.01,.25)}) scale(.49) translate(-237 -109)" opacity={1-ease(feed,.83,1)}>
      {@render pot()}{@render surface(stock,1-poured)}<g opacity={1-poured}>{@render grit(0,1)}</g>
    </g>
  {/if}
  {#if carry>0}<g transform="translate(61 152)" opacity={ease(carry,0,.4)}>
    <path d="M-30 0 H30 L24 34 Q0 41 -24 34Z" fill="#869591" stroke="#596b65"/>
    <ellipse rx="30" ry="8" fill="#41534f" stroke="#bcc8bc" stroke-width="3"/>
    <path d="M-14 10 l2 18 M0 12 v19 M14 10 l-2 18" fill="none" stroke="#bcc8bc" stroke-width="2"/>
  </g>{/if}
  {@const draining=ease(p,.083,.15)-ease(p,.705,.755)}
  {#if draining>0}{#each [-13,-4,8,16] as dx,i (dx)}
    {@const f=(p*12+.23*i)%1}
    <path d="M{164+dx} {117-2*Math.abs(dx)/16+26*f} l-.5 {3.3+2.7*f}" fill="none" stroke={strained} stroke-width="2.3" opacity={draining*Math.sin(Math.PI*f)}/>
  {/each}{/if}
  <g transform="translate({sx} {sy}) rotate({angle}) scale(.90 .82)">
    {@render sieve()}
    {#if poured>0 && passed<1}<g transform="scale({Math.sqrt(poured)})" opacity={1-passed}><ellipse rx="52" ry="8.5" fill={stock} stroke="none"/>
      {#each crumbs as s (s.i)}<circle cx={46*s.x} cy={6*s.y} r={1.3+s.i%2*.6} fill={s.i%3?'#eda66a':'#967447'} stroke="none"/>{/each}</g>{/if}
  </g>
  {@render jet(feed,.12,.76,132,69,153,88,stock,5.6)}
  {#each fragments as s (s.i)}
    {@const land=part(feed,.15+.034*s.i,.38+.034*s.i)}
    {@const fall=part(p,.893+.003*s.i,.949+.003*s.i)}
    {@const u=.90*(35*s.x-20*tip)}
    {@const v=.82*5*s.y}
    {@const x=sx+u*Math.cos(radians)-v*Math.sin(radians)}
    {@const y=sy+u*Math.sin(radians)+v*Math.cos(radians)}
    {#if land>0 && fall<1}<g transform="translate({mix(mix(132,x,land),61+16*s.x,fall)} {mix(mix(69,y,land*land),153+2*s.y,fall*fall)}) rotate({s.angle+angle+13*fall})" opacity={1-ease(fall,.90,1)}>{@render fragment(s.i)}</g>{/if}
  {/each}
  {#if press>0 && press<1}
    {@const phase=3*press}
    {@const f=phase%1}
    {@const pressDown=ease(f,.01,.23)-ease(f,.72,.95)}
    {@const x=164+22*Math.sin(phase*2*Math.PI-.7)}
    <g transform="translate({x} {67+22*pressDown}) rotate({7+15*pressDown}) scale(.82)" opacity={Math.min(1,press*8)*(1-ease(press,.94,1))}>{@render spoon()}
      <path d="M-10 2 q4 -7 12 -6" stroke="#eff2de" stroke-width="2" fill="none"/>
    </g>
  {/if}
{/snippet}
{#snippet iceBath()}
  <g transform="translate(85 147) scale(1.13 .81)">{@render bowl()}<ellipse rx="64" ry="14" fill="#93c4cd" stroke="none"/>
    {#each ice as c (c)}<g transform="translate({c[0]} {c[1]}) rotate({c[2]})"><path d="m-6 -4 8 -2 5 4 -1 5 -9 2 -5 -4Z" fill="#daeee8" stroke="#82adb4" stroke-width="1"/><path d="m-4 -3 6 -1 3 2" stroke="#fffdf3" fill="none" stroke-width="1.3"/></g>{/each}
  </g>
{/snippet}
{#snippet store()}
  {@const lower=ease(p,.025,.21)}
  {@const cool=ease(p,.20,.51)}
  {@const seal=ease(p,.50,.625)}
  {@render coldCabinet()}{@render iceBath()}
  {#each [0,1] as i (i)}
    {@const move=ease(p,.625+i*.09,.86+i*.09)}
    {@const x=mix(47+75*i,216-i*3,move)}
    {@const y=mix(99+i*8+32*lower,i?38:123,move)-29*Math.sin(Math.PI*move)}
    <g transform="translate({x} {y}) scale({mix(.49,i?.34:.53,move)})">{@render liddedBowl(blended,seal,i?move:0)}</g>
    {#if cool<1}<g opacity={.88*(1-cool)}>{@render steam(x,y-7,p+i)}</g>{/if}
    {#if move>0}<g opacity={move}>{@render clock(107,i?42:93,i?'≤1 mo':'≤1 d',move)}</g>{/if}
  {/each}
{/snippet}
{#snippet thaw()}
  {@const out=ease(p,.02,.19)}
  {@const down=ease(p,.18,.35)}
  {@const inside=ease(p,.34,.51)}
  {@const melt=ease(p,.51,.95)}
  {@const x=213-64*out+67*inside}
  {@const y=38+85*down}
  {@render coldCabinet()}
  <g transform="translate({x} {y}) scale({mix(.34,.55,down)})">{@render liddedBowl(melt<.55?'#c98669':blended,1,1-melt)}
    {#if melt<1}<g transform="translate(-13 1) scale(.86)" opacity={1-melt}>{@render snowflake()}</g>{/if}
  </g>
  <!-- Night yields to morning while the covered soup stays on its refrigerator shelf. -->
  <g transform="translate(33 55)"><rect width="82" height="68" rx="6" fill="#c6a37c" stroke="#806f5d"/><rect x="5" y="5" width="72" height="56" rx="2" fill="#4e6078"/>
    <rect x="5" y="5" width="72" height="56" fill="#ecd899" opacity={melt} stroke="none"/>
    <g fill="#f7edc4" stroke="none" opacity={1-melt}><path d="M37 11 Q26 19 34 29 Q39 34 46 32 Q40 40 30 36 Q20 31 22 21 Q25 13 37 11Z"/><circle cx="58" cy="16" r="1.4"/><circle cx="53" cy="32" r="1"/></g>
    <g transform="translate(53 {49-20*melt})" opacity={melt}><circle r="8" fill="#efb35c" stroke="#e1a650"/><path d="M0 -12 v-4 m0 28 v4 m12 -16 h4 m-28 0 h-4 m3 -12 3 3 m18 18 3 3" fill="none" stroke="#edb25c"/></g>
    <path d="M5 53 Q23 39 38 49 Q56 35 77 48 V61 H5Z" fill="#8b9b81" stroke="none"/><path d="M40 5 v55 M5 40 h72" stroke="#ceb089" stroke-width="3.5"/>
  </g>
{/snippet}
{#if step===10}{@render strain()}{:else if step===13}{@render store()}{:else if step===14}{@render thaw()}{/if}
