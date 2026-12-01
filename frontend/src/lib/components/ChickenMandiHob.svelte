<svelte:options namespace="svg" />
<script lang="ts">
  import { burner } from './CarbonaraFood.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { pot, bubbles, stream } from './OssobucoFood.svelte';
  import { jug } from './AjiFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { stock, brothColor, rice, cover } from './BeefMandiFood.svelte';
  import { cuts } from './BrownStewChickenFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { friedBed } from './ChickenMandiAromatics.svelte';
  import { chicken, pieces, flock, minutes } from './ChickenMandiFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
</script>

{#snippet transfer()}
  {@const liftOut=step===11}
  {@const steaming=step===16}
  {@const split=liftOut?ease(p,.005,.14):1-ease(p,.495,.565)}
  {@const cx=mix(160,98,split)}
  {@const cy=mix(93,110,split)}
  {@const scale=1-.32*split}
  {@const sideX=247+112*(1-split)}
  {@const count=6*part(p,liftOut?.145:.02,liftOut?.97:.49)}
  {@const flip=step===9?6*part(p,.57,.97):0}
  {@const coverDown=steaming?ease(p,.572,.65)-ease(p,.81,.887):0}
  <g transform="translate({cx} {cy}) scale({scale}) translate(-160 -93)">
    {@render burner(160,180,steaming?.27:liftOut?.22:.68)}{@render pot(steaming?'#aa8a52':'#806958')}
    {#if steaming}{@render rice(1)}{:else}{@render friedBed(2)}{/if}
    {#if liftOut}{@render stock(1)}{/if}
  </g>
  {#if split>0}<g opacity={split} transform="translate({sideX} 117) scale(.91)">{#if step===9}{@render bowl()}{:else}{@render plate()}{/if}</g>{/if}
  {#each pieces as s,i (s)}
    {@const f=part(count-i)}
    {@const move=ease(f,.15,.82)}
    {@const dest=liftOut?1-move:move}
    {@const potX=cx+(s.x-160)*scale}
    {@const potY=cy+(s.y-93)*scale}
    {@const x=mix(sideX+.91*cuts[i].x,potX,dest)}
    {@const y=mix(117+.91*cuts[i].y,potY,dest)-32*Math.sin(Math.PI*move)}
    {@const turn=part(flip-i)}
    {@const rotated=ease(turn,.18,.77)}
    {@const up=Math.sin(Math.PI*rotated)}
    {@const meatK=mix(.72,.83*scale,dest)}
    <g transform="translate({x} {y-12*up}) rotate({mix(cuts[i].a,s.a,dest)+11*up}) scale({meatK} {meatK*.82*(1-.82*up)})" opacity={liftOut?.43+.57*ease(f,.15,.28):1}>
      {@render chicken(id,i,1,steaming?.85+.15*ease(p,.65,.82):liftOut?.85:.57*rotated)}
    </g>
    {#if liftOut && f>.18 && f<.68}
      {#each [0,1,2] as j (j)}
        {@const drop=part(f,.20+.085*j,.43+.085*j)}
        {#if drop>0 && drop<1}<path d="M0 -3 q-2.8 3.8 0 4.8 q2.9 -.4 0 -4.8Z" transform="translate({potX+4*j+7*drop} {mix(potY-14-.9*j,potY+1,drop*drop)})" fill="#bd8a42" stroke="none"/>{/if}
      {/each}
    {/if}
    {#if f>0 && f<1}
      {@const grab=ease(f,.025,.15)-ease(f,.82,.955)}
      <g transform="translate({x} {y-2-23*(1-grab)}) scale(.67)" opacity={ease(f,0,.085)-ease(f,.93,1)}>{@render tongs(.23+.94*(1-grab))}</g>
    {/if}
    {#if turn>0 && turn<1}
      {@const grab=ease(turn,.02,.18)-ease(turn,.77,.95)}
      <g transform="translate({x+3} {y-12*up-21*(1-grab)}) rotate({13*up}) scale(.76)" opacity={ease(turn,0,.10)-ease(turn,.90,1)}>{@render tongs(.17+.86*(1-grab))}</g>
    {/if}
  {/each}
  {#if liftOut}<g transform="translate({cx} {cy}) scale({scale}) translate(-160 -93)" opacity=".55">{@render steam(141,74,p)}{@render steam(194,74,p+.31)}</g>{/if}
  {#if steaming}
    {@render cover(coverDown,-1)}
    {#if p>.58}<g opacity={.55*coverDown}>{@render steam(235,85,p)}</g>{/if}
    {#if p>.63 && p<.9}<g opacity={ease(p,.63,.66)-ease(p,.83,.9)}>{@render minutes(45,42,'10–15 min',part(p,.65,.82),.9)}</g>{/if}
    {#if p>.865}<g transform="translate(176 103) scale(.93) translate(-171 -134)">{@render thermometer(.68+.32*part(p,.865,.98),'74°C')}</g>{/if}
  {/if}
{/snippet}

{#snippet brothJug(level:number)}
  {@render jug(level,1,0)}
  <path d="M11 -21h11 M15 -12h6 M10 -3h10 M14 6h6" fill="none" stroke="#506968" stroke-width="1.8"/>
{/snippet}

{#snippet simmer()}
  {@const tip=ease(p,.02,.15)-ease(p,.49,.59)}
  {@const fill=ease(p,.145,.49)}
  {@const leave=ease(p,.5,.61)}
  {@const cooking=ease(p,.50,.96)}
  {@const spoutX=mix(251,190,tip)}
  {@const spoutY=mix(29,63,tip)}
  {@render burner(160,180,.70-.36*cooking)}{@render pot('#806958')}{@render friedBed(2)}
  {@render stock(fill)}
  <g opacity={1-.57*fill}>{@render flock(id,.57+.28*cooking)}</g>
  {#if fill>0}<path d="M79 94 q5 -6 15 -7 m39 22 q10 2 17 1 m53 -21 q10 -1 16 1 m-45 10 q8 1 13 -.5" fill="none" stroke="#e7c084" stroke-width="1.7" opacity={fill}/>{/if}
  <g opacity={cooking}>{@render bubbles(p,160,93,78,15,.70)}{@render steam(132,71,p)}{@render steam(190,72,p+.31)}</g>
  {@render stream(spoutX,spoutY,164,92,brothColor,7,ease(p,.125,.18)-ease(p,.46,.51))}
  {#if leave<1}<g opacity={1-leave} transform="translate({spoutX} {spoutY-8*leave}) rotate({-61*tip}) scale(.71) translate(40 45)">{@render brothJug(1-.93*fill)}</g>{/if}
{/snippet}

{#snippet measure()}
  {@const lift=ease(p,.02,.13)-ease(p,.42,.53)}
  {@const tip=ease(p,.12,.19)-ease(p,.38,.47)}
  {@const measure=ease(p,.185,.40)}
  {@const carry=ease(p,.57,.70)-ease(p,.91,.99)}
  {@const tipBack=ease(p,.685,.755)-ease(p,.876,.947)}
  {@const back=ease(p,.74,.886)}
  {@const jx=177-50*carry}
  {@const jy=98-28*carry-12*Math.sin(carry*Math.PI)}
  {@const px=160+33*lift}
  {@const py=115-36*lift}
  {@const jugLevel=.94*measure*(1-back)}
  <!-- The right rim of the pot and left spout of the jug are the two pour pivots. -->
  <g transform="translate({px} {py}) rotate({29*tip}) scale(.65) translate(-260 -93)">
    {@render pot('#806958')}{@render stock(1-measure+back)}
  </g>
  {@render stream(jx,jy,107,114,brothColor,5.6,ease(p,.725,.765)-ease(p,.865,.90))}
  <g transform="translate({jx} {jy}) rotate({-60*tipBack}) scale(.91) translate(40 45)">{@render brothJug(jugLevel)}</g>
  {@render stream(px,py,211,98+.91*(76-54*jugLevel),brothColor,6.2,ease(p,.172,.208)-ease(p,.37,.407))}
  {#if p>.40 && p<.59}<g opacity={ease(p,.40,.44)-ease(p,.55,.59)}>{@render steam(213,101,p)}</g>{/if}
{/snippet}
{#if step===9 || step===11 || step===16}{@render transfer()}{:else if step===10}{@render simmer()}{:else if step===12}{@render measure()}{/if}
