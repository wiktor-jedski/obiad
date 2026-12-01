<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { pot } from './OssobucoFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { bowl, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { cream } from './PotatoAndCarrotPancakesFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { all, layer, liquid, bit, color, dill } from './CabbageSoupShchiFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const trips=$derived(2*part(p,.012,.53));
  const k=$derived(Math.min(1,Math.floor(trips)));
  const f=$derived(trips-k);
  const frame=$derived(ease(p,.53,.635));
  const bx=$derived(mix(226,160,frame));
  const by=$derived(mix(126,115,frame));
  const bs=$derived(mix(.96,1.30,frame));
  const poured=$derived(ease(f,.63,.87));
  const portion=$derived((k+poured)/2);
  const stock=color(1);
</script>

{#snippet soup()}
  {@render liquid(1,1)}
  {#each all as kind (kind)}{@render layer(kind,1,1)}{/each}
  {@render seasoning(1,'salt',-25,0,35)}{@render seasoning(1,'pepper',24,1,34)}
{/snippet}

<defs><clipPath id="{id}-rim"><ellipse rx="94.5" ry="23.4"/></clipPath></defs>
{#if frame<1}
  {@const drawn=k+ease(f,.14,.22)}
  <g transform="translate({83-191*frame} 105) scale(.56) translate(-160 -93)">
    {@render pot('#886d51')}
    <g transform="translate(160 93)">
      <g clip-path="url(#{id}-rim)"><g transform="translate(0 {drawn*4.3})">{@render soup()}</g></g>
      <g transform="translate(0 -14)">{@render steam(p,.82)}</g>
    </g>
  </g>
{/if}
<g transform="translate({bx} {by}) scale({bs})">
  <g transform="translate(0 41) scale(1.02 .69)">{@render plate()}</g>
  {@render bowl()}
  {#if portion>0}
    <g transform="scale(.676 .614)" clip-path="url(#{id}-rim)"><g transform="translate(0 {46.2*(1-portion)})">{@render soup()}</g></g>
    <g transform="translate(0 -12)">{@render steam(p,.87*portion)}</g>
  {/if}
</g>

{#if p<=.53}
  {@const dip=ease(f,.01,.15)}
  {@const fill=ease(f,.14,.21)}
  {@const lift=ease(f,.22,.38)}
  {@const carry=ease(f,.34,.61)}
  {@const back=ease(f,.87,.99)}
  {@const lx=mix(mix(91-8*dip,bx-10,carry),k?248:91,back)}
  {@const ly=mix(mix(mix(68,105+2.4*k,dip)-42*lift,by-34,carry),k?46:68,back)}
  {@const tilt=55*(ease(f,.58,.73)-ease(f,.82,.95))}
  {@const a=tilt*Math.PI/180}
  {@const tx=lx+13*Math.cos(a)}
  {@const ty=ly+13*Math.sin(a)}
  {@const targetY=by+10*(1-portion)}
  {@const flow=ease(f,.615,.68)-ease(f,.82,.88)}
  {#if flow>0}<path d="M{tx} {ty} Q{tx+2} {ty+7} {bx+1} {targetY}" fill="none" stroke={stock} stroke-width={5.8*flow}/>
    <ellipse cx={bx+1} cy={targetY} rx={6*flow} ry={1.8*flow} fill="none" stroke="#eed396" stroke-width="1.25"/>
  {/if}
  <g transform="translate({lx} {ly}) rotate({tilt}) scale(.98) translate(11 1)" opacity={k?1-back:1}>
    <KitchenLadle full={fill*(1-poured)} liquid={stock}/>
    {#if fill>0 && f<.708}<g transform="translate(-12 -2) scale(.58)" opacity={fill}>{@render bit(k?'cabbage':'potato',3,1,1)}</g>{/if}
  </g>
  {#if f>=.708 && f<.85}
    {@const drop=part(f,.708,.85)}
    <g transform="translate({mix(lx,bx,drop)} {mix(ly,targetY,drop*drop)}) rotate({tilt+37*drop}) scale(.58)">{@render bit(k?'cabbage':'potato',3,1,1)}</g>
  {/if}
{/if}

{#if p>=.59}
  {@const move=ease(p,.59,.72)}
  {@const tip=ease(p,.717,.765)}
  {@const drop=part(p,.735,.79)}
  {@const away=ease(p,.77,.835)}
  {@const sx=mix(59,154,move)}
  {@const sy=mix(61,89,move)-17*Math.sin(Math.PI*move)}
  {#if away<1}<g transform="translate({sx-54*away} {sy-33*away}) rotate({-72+29*tip}) scale(.94)" opacity={ease(p,.59,.62)-away}>{@render spoon()}</g>{/if}
  <g transform="translate({mix(sx,153,drop)} {mix(sy-4,by-2,drop*drop)}) rotate({-8*(1-drop)}) scale({1+.34*drop} {1.1-.12*drop})" opacity={ease(p,.59,.62)}>{@render cream()}</g>
{/if}
{#if p>=.79}
  {@const move=ease(p,.79,.904)}
  {@const release=ease(p,.90,.946)}
  {@const away=ease(p,.932,.995)}
  {@const x=mix(246,175,move)}
  {@const y=mix(62,107,move)-12*Math.sin(Math.PI*move)}
  <g transform="translate({x} {y+4*release}) rotate({-13+9*release}) scale(1.18)" opacity={ease(p,.79,.812)}>{@render dill()}</g>
  {#if away<1}<g transform="translate({x+32*away} {y-2-26*away}) scale(.62)" opacity={ease(p,.79,.812)-away}>{@render tongs(release)}</g>{/if}
{/if}
