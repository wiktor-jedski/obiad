<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { steam, bubbles, plate } from './PierogiFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { skin, flesh, fleshOutline } from './SmokedHaddockKedgereeFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const edges=[-84,-54,-32,-12,9,29,50,82];
  const flakes=edges.slice(1).map((right,i)=>({left:edges[i],right,mid:(right+edges[i])/2}));
  const seam=[-1,1,-2,3,-3,1,-2,0];
  // Follow the V-shaped muscle seams, then let each layer part along the centre.
  const flakeFaces=flakes.map(({left:l,right:r},i)=>[
    `M${l+11} -30 H${r+11} L${r+2} -13 l3 5 L${r} ${seam[i+1]} L${r-6} ${seam[i+1]+1} L${l+4} ${seam[i]-1} L${l} ${seam[i]} L${l+5} -8 l-3 -5Z`,
    `M${l} ${seam[i]} L${l+4} ${seam[i]-1} L${r-6} ${seam[i+1]+1} L${r} ${seam[i+1]} L${r-4} 6 l6 5 7 17 H${l+9} l-7 -17 -6 -5Z`
  ]);
  const water='#97c1c3';
</script>

{#snippet pan(heat:number,vigor:number)}
  {@render burner(146,169,heat)}<Skillet metalHandle/>
  <ellipse cx="146" cy="120" rx="95" ry="31" fill={water} stroke="#82a7a8" stroke-width="1"/>
  <path d="M59 118Q73 104 96 103m77 40q22 -3 38 -10" stroke="#d7eae1" stroke-width="2.4" fill="none"/>
  <g transform="translate(146 120) scale(1.65 2) translate(-160 -112)">{@render bubbles(p,vigor)}</g>
{/snippet}
{#snippet fillet(cooked:number)}{@render skin()}{@render flesh(cooked)}{/snippet}
{#snippet submerged(amount:number)}
  <g opacity={amount}><ellipse cx="146" cy="120" rx="94.5" ry="30.5" fill={water} opacity=".26" stroke="none"/>
    <path d="M73 122 q11 4 25 3 m72 -14 q12 -3 25 -1 m-57 26 q14 .8 25 -2" fill="none" stroke="#d3eae4" stroke-width="1.7"/>
  </g>
{/snippet}
{#snippet poach()}
  {@const down=ease(p,.025,.32)}
  {@const clear=ease(p,.32,.49)}
  {@const opaque=ease(p,.36,.78)}
  {@const x=146-24*(1-down)}
  {@const y=120-64*(1-down)}
  {@render pan(1-.63*down,1-.67*down)}
  {#if clear<1}<g transform="translate({x+8+38*clear} {y+5-24*clear}) rotate(23) scale(.96)" opacity={1-clear}>{@render spatula()}</g>{/if}
  <g transform="translate({x} {y}) rotate({-9*(1-down)})">{@render fillet(opaque)}</g>
  {@render submerged(ease(p,.22,.33))}
  <g transform="translate(91 98)">{@render steam(p,.60)}</g>
  <g opacity={ease(p,.36,.5)}>{@render clock(59,50,'≈4 min',part(p,.35,.81))}</g>
  <g transform="translate(20 -18)">{@render thermometer(p,'63°C')}</g>
{/snippet}
{#snippet removeFish()}
  {@const setup=ease(p,0,.2)}
  {@const reach=ease(p,.17,.31)}
  {@const lift=ease(p,.32,.63)}
  {@const leave=ease(p,.65,.79)}
  {@const home=ease(p,.68,.88)}
  {@const panX=mix(146,78,setup)-147*home}
  {@const panS=mix(1,.63,setup)}
  {@const plateX=mix(408,237,setup)-79*home}
  {@const plateY=129-7*home}
  {@const size=mix(.63,1.08,home)}
  {@const x=mix(78,plateX,lift)+(146-78)*(1-setup)}
  {@const y=mix(120,plateY-3,lift)-44*Math.sin(Math.PI*lift)}
  {#if home<1}<g transform="translate({panX} 120) scale({panS}) translate(-146 -120)" opacity={1-home}>{@render pan(.36*(1-reach),.30*(1-lift))}</g>{/if}
  <g transform="translate({plateX} {plateY}) scale({1+home*.52} {1.1+home*.62})">{@render plate()}</g>
  {#if reach>0 && leave<1}<g transform="translate({x+7+31*(1-reach)+45*leave} {y+4-27*(1-reach)-38*leave}) scale({.75+.16*lift})" opacity={reach*(1-leave)}>{@render spatula()}</g>{/if}
  <g transform="translate({x} {y}) scale({mix(panS,size,lift)})">{@render fillet(1)}</g>
  {#if lift<.2}<g transform="translate({panX} 120) scale({panS}) translate(-146 -120)">{@render submerged(1-lift*5)}</g>{/if}
  {#if lift>0 && lift<.78}{#each [-18,3,20] as dx,i (dx)}{@const f=(lift*4+i*.34)%1}<path d="M0 -3q-3 4 -.5 5q3 0 .5 -5Z" transform="translate({x+dx} {y+10+15*f})" fill="#b4d8d8" stroke="none" opacity={1-f}/>{/each}{/if}
  <g transform="translate({x} {y-20})">{@render steam(p,.70*(1-ease(p,.67,.95)))}</g>
{/snippet}
{#snippet flaking()}
  {@const setup=ease(p,0,.10)}
  {@const cx=158-25*setup}
  {@const cy=119-18*setup}
  {@const t=7*part(p,.09,.62)}
  {@const k=Math.min(6,Math.floor(t))}
  {@const f=t-k}
  {@const gather=ease(p,.625,.70)}
  {@const discard=ease(p,.70,.81)}
  {@const boneT=2*part(p,.805,.99)}
  {@const scrapX=244}
  {@const scrapY=59}
  <defs>
    <g id="{id}-cooked">{@render flesh(1)}</g>
    <clipPath id="{id}-flesh"><path d={fleshOutline}/></clipPath>
  </defs>
  <g transform="translate({cx} {cy+3+13*setup}) scale({1.52+.22*setup} {1.72+.58*setup})">{@render plate()}</g>
  {#if setup>0}<g transform="translate({scrapX+10*(1-setup)} {scrapY}) scale(.94 .87)" opacity={setup}>{@render plate()}</g>{/if}
  <g transform="translate({mix(cx,scrapX,discard)} {mix(cy,scrapY,discard)-22*Math.sin(Math.PI*discard)}) rotate({-7*discard}) scale({1.08-.32*discard} {1.08-.49*discard})">{@render skin()}</g>
  {#each flakes as b,i (b)}
    {@const open=ease(t-i,.39,.80)}
    {#each flakeFaces[i] as face,row (face)}
      {@const dx=((i-3)*1.3+(row?-.9:1)*((i%3)*3+2))*open}
      {@const dy=(row?18+(i%3)*2:6+(i%2)*5)*open}
      <clipPath id="{id}-flake{i}-{row}"><path d={face}/></clipPath>
      <g transform="translate({cx} {cy}) scale(1.08) translate({dx} {dy}) rotate({(row?1:-1)*(8+i%3*8)*open} {b.mid} {row?7:-7})">
        <use href="#{id}-cooked" clip-path="url(#{id}-flake{i}-{row})"/>
        {#if open>0}<path d={face} clip-path="url(#{id}-flesh)" fill="none" stroke="#bcaa8f" stroke-width="1.4" opacity={open}/>{/if}
      </g>
    {/each}
  {/each}
  <!-- Pin bones stay put when the flakes lift, until the jaws take them to the discard dish. -->
  {#each [0,1] as i (i)}
    {@const bone=ease(boneT-i,.27,.68)}
    {@const sx=cx+9+i*24}
    {@const sy=cy+12+i*3}
    {@const bx=mix(sx,scrapX-24+i*24,bone)}
    {@const by=mix(sy,scrapY+6,bone)-17*Math.sin(Math.PI*bone)}
    {#if t>4+i}<g transform="translate({bx} {by}) rotate({-18+29*bone})" opacity={ease(t,4+i,4.7+i)}><path d="M-7 0Q-1 -3 11 -9L0 -2 -5 1Z" fill="#f2ead4" stroke="#8d8874" stroke-width="1"/></g>{/if}
    {#if boneT>i && boneT<i+1}<g transform="translate({bx+12*(1-ease(boneT-i,0,.24))} {by-22*(1-ease(boneT-i,0,.24))-15*ease(boneT-i,.73,1)}) scale(.58)" opacity={ease(boneT-i,0,.12)-ease(boneT-i,.80,1)}>{@render tongs(1-ease(boneT-i,.12,.27)+ease(boneT-i,.7,.84))}</g>{/if}
  {/each}
  {#if p>=.075 && p<.635}
    {@const draw=ease(f,.39,.80)}
    {@const travel=ease(f,.80,1)}
    {@const dx=(k-3)*1.3*draw}
    {@const dy=(13+(k%3)*2)*draw}
    <g transform="translate({cx+1.08*mix(flakes[k].mid+dx,flakes[Math.min(6,k+1)].mid,travel)} {cy+1.08*dy*(1-travel)-25*(1-ease(f,.06,.36))-16*travel}) scale(.81)" opacity={ease(p,.075,.09)-ease(p,.615,.635)}>{@render fork()}</g>
  {/if}
  {#if gather>0 && p<.817}<g transform="translate({mix(cx+39,scrapX+26,discard)} {mix(cy,scrapY,discard)-20*(1-gather)-22*Math.sin(Math.PI*discard)}) scale(.79)" opacity={gather*(1-ease(p,.795,.817))}>{@render tongs(1-gather+ease(p,.79,.815))}</g>{/if}
{/snippet}

{#if step===9}
  {@const hot=ease(p,.15,.93)}
  {@render pan(.26+.74*ease(p,.02,.28),hot)}<g transform="translate(144 96) scale(1.25)">{@render steam(p,hot)}</g>
{:else if step===10}{@render poach()}
{:else if step===11}{@render removeFish()}
{:else if step===13}{@render flaking()}{/if}
