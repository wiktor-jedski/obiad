<svelte:options namespace="svg" />
<script lang="ts">
  import { broth, bean, herbs, mash, onion, pepper, flesh, skin, soupColor } from './EasyWhiteBeanSoupFood.svelte';
  import { board, part, mix, ease, bowl, spoon } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { pan, herbs as parsley } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const xs=[93,176];
  const edges=[-13,8,24,44];
</script>

{#snippet mashOnion()}
  {@const t=part(p,.045,.93)*4}
  {@const i=Math.min(3,Math.floor(t))}
  {@const f=t-i}
  {@const press=ease(f,.04,.47)-ease(f,.63,.88)}
  {@const spread=(i+ease(f,.32,.56))/4}
  {@const x=143+mix([-9,7,-14,9][i],[-9,7,-14,9][Math.min(3,i+1)],ease(f,.76,1))}
  {@const y=108+24*spread}
  <g transform="translate(153 127) scale(1.40 1.75)">{@render plate()}</g>
  <g transform="translate(212 102) rotate(47) scale(.71)">{@render pepper(1)}</g>
  <g transform="translate(242 120) rotate(58) scale(.69)">{@render pepper(1)}</g>
  <g transform="translate(139 {128+3*spread}) scale({1+.49*spread} {.44+.47*spread})" opacity={Math.min(1,2.7*spread)}>{@render mash()}</g>
  {#if spread<1}<g transform="translate(139 {111+19*spread}) scale({1.17+.28*spread} {1.18*(1-spread)})" opacity={1-ease(spread,.60,1)}>{@render onion(1)}</g>{/if}
  {#if p<.99}<g transform="translate({x+7*press} {y-23*(1-press)-39*ease(p,.925,.99)}) scale(1.10)" opacity={1-ease(p,.94,.99)}>{@render fork()}</g>{/if}
{/snippet}

{#snippet peelPeppers()}
  {@const time=part(p,.015,.965)*4}
  {@render board()}
  <g transform="translate(256 138) scale(.45 .72)">{@render plate()}</g>
  {#each xs as x,n (x)}
    <g transform="translate({x} 104) scale(1.12 .95)">{@render flesh()}</g>
    {#each [-1,1] as side,col (side)}
      {@const t=part(time,2*n+col,2*n+col+1)}
      {@const peel=ease(t,.12,.58)}
      {@const edge=44-58*peel}
      {@const left=col===0?-32:0}
      {@const foldX=side*13+.73*Math.max(0,39-edge)}
      {@const foldY=39-1.32*Math.max(0,39-edge)}
      {@const move=ease(t,.60,.85)}
      {@const targetX=237+n*18+col*8}
      {@const targetY=131+col*9+n*2}
      {@const dx=mix(0,targetX-(x+1.12*(side*13+.73*(14-edge))),move)}
      {@const dy=mix(0,targetY-(104+.95*(edge-.32*(14-edge))),move)-19*Math.sin(Math.PI*move)}
      <g transform="translate({x} 104) scale(1.12 .95)">
        <clipPath id="{id}-attached-{n}-{col}"><rect x={left} y="-14" width="32" height={edge+14} /></clipPath>
        <clipPath id="{id}-flap-{n}-{col}"><rect x={left} y={edge} width="32" height={44-edge} /></clipPath>
        {#if peel<1}<g clip-path="url(#{id}-attached-{n}-{col})">{@render skin()}</g>{/if}
        {#if peel>0}<g transform="translate({dx/1.12} {dy/.95}) matrix(1,0,.73,-.32,{-edge*.73},{edge*1.32})"><g clip-path="url(#{id}-flap-{n}-{col})">{@render skin()}</g></g>{/if}
      </g>
      {#if t>0 && t<.98}
        <g transform="translate({x+1.12*foldX+dx+13*(1-ease(t,0,.12))} {104+.95*foldY+dy-19*(1-ease(t,0,.12))-25*ease(t,.86,.98)}) scale(.57)" opacity={ease(t,0,.07)-ease(t,.90,.98)}>{@render tongs(1-ease(t,.05,.13)+ease(t,.84,.92))}</g>
      {/if}
    {/each}
  {/each}
{/snippet}

{#snippet chopPeppers()}
  {@const t=part(p,.025,.955)*6}
  {@const idx=Math.min(5,Math.floor(t))}
  {@const hit=idx+Number(t-idx>=.52)}
  {@render board()}
  {#each xs as x,i (x)}
    {@const first=i*3}
    {@const vertical=ease(t,first+.52,first+.84)}
    {@const across=Math.min(2,Math.max(0,hit-first-1))}
    <g transform="translate({x+13*i} 107) scale(1.12 .95)">
      {#each [-1,1] as side (side)}
        <g transform="translate({5*side*vertical} 0)">
          {#each edges.slice(0,-1) as top,row (top)}
            {#if row<=across}
              {@const bottom=row===across?44:edges[row+1]}
              {@const shift1=ease(t,first+1.52,first+1.86)}
              {@const shift2=ease(t,first+2.52,first+2.86)}
              <clipPath id="{id}-chop-{i}-{side}-{row}"><rect x={side===-1?-32:0} y={top} width="32" height={bottom-top} /></clipPath>
              <g transform="translate(0 {(row===0?-6*shift1:1.6*shift1)+(row===2?5*shift2:-1.6*shift2)})"><g clip-path="url(#{id}-chop-{i}-{side}-{row})">{@render flesh()}</g></g>
            {/if}
          {/each}
        </g>
      {/each}
    </g>
  {/each}
  {#if p<.995}
    {@const f=t-idx}
    {@const i=Math.floor(idx/3)}
    {@const across=idx%3}
    {@const cut=ease(f,.07,.52)}
    {@const next=ease(f,.80,1)}
    {@const bx=xs[i]+13*i}
    {@const x=across?bx+mix(26,-38,cut):bx}
    {@const y=across?107+.95*edges[across]:mix(87,149,cut)}
    {@const nextVertical=across===2 && i===0}
    {@const nx=idx===5?x:nextVertical?xs[1]+13:bx+26}
    {@const ny=idx===5?y:nextVertical?87:107+.95*edges[across+1]}
    {@const angle=mix(across?-15:-105,nextVertical?-105:-15,next)}
    {@const size=mix(across?.78:.60,nextVertical?.60:.78,next)}
    <g opacity={1-ease(p,.95,.995)}><ChefKnife transform={`translate(${mix(x,nx,next)} ${mix(y,ny,next)-21*(ease(f,.55,.72)-ease(f,.81,1))-25*ease(p,.95,.995)}) rotate(${angle}) scale(${size}) translate(48 22)`} /></g>
  {/if}
{/snippet}

{#snippet serve()}
  {@const t=2*part(p,.02,.61)}
  {@const i=Math.min(1,Math.floor(t))}
  {@const f=t-i}
  {@const zoom=ease(p,.62,.78)}
  {@const px=83-185*zoom}
  {@const bx=213-55*zoom}
  {@const by=125-10*zoom}
  {@const size=.86+.44*zoom}
  {@const fill=(i+ease(f,.56,.77))/2}
  <g transform="translate({px} 80) scale(.63)">{@render pan(0,0,'#a7774c')}
    <g transform="translate(0 {2.3*fill}) scale({1-.05*fill} {1-.11*fill})">{@render broth(0,1,1)}</g>{@render steam(9,-15,p)}
  </g>
  <g transform="translate({bx} {by}) scale({size})">
    {@render bowl()}
    {#if fill>0}<g transform="translate(0 {2*(1-fill)}) scale({.786*Math.sqrt(fill)} {.72*Math.sqrt(fill)})">{@render broth(0,1,1)}</g>{/if}
    {#if p>.72}
      {@const sprinkle=part(p,.73,.975)}
      {@const dip=ease(sprinkle,.03,.24)-ease(sprinkle,.76,.98)}
      <g transform="translate({17+21*(1-dip)} {-38-19*(1-dip)}) rotate({-27*dip}) scale(.54)" opacity={dip}>{@render spoon()}
        {#if sprinkle<.7}<g opacity={1-ease(sprinkle,.30,.70)}>{#each herbs.slice(0,6) as h (h.i)}<g transform="translate({8*h.x} {3*h.y}) scale(.7)">{@render parsley(h.i)}</g>{/each}</g>{/if}
      </g>
      {#each herbs.slice(0,22) as h (h.i)}
        {@const drop=ease(sprinkle,.23+h.i*.016,.49+h.i*.016)}
        {#if drop>0}<g transform="translate({mix(14,32*h.x,drop)} {mix(-38,9*h.y,drop*drop)}) rotate({h.angle}) scale(.71)">{@render parsley(h.i)}</g>{/if}
      {/each}
    {/if}
  </g>
  {#if p<.626}
    {@const go=ease(f,.18,.50)-ease(f,.80,1)*(i===0?1:0)}
    {@const dx=mix(px,bx-7,go)}
    {@const dy=mix(79,by-26,go)-28*Math.sin(go*Math.PI)-32*(1-ease(f,.025,.13))*(i===0?1:0)-37*ease(f,.78,1)*(i===1?1:0)}
    {@const tip=51*(ease(f,.49,.59)-ease(f,.76,.85))}
    {@const full=ease(f,.115,.18)-ease(f,.57,.76)}
    {@const flow=ease(f,.55,.60)-ease(f,.72,.78)}
    {#if flow>0}<path d="M{dx+8} {dy+6}Q{bx+6} {dy+13} {bx+1} {by+1}" fill="none" stroke={soupColor} stroke-width={5.5*flow} />{/if}
    <g transform="translate({dx} {dy}) rotate({tip}) scale(.85) translate(11 1)" opacity={1-ease(p,.59,.626)}><KitchenLadle {full} liquid={soupColor}/>
      {#if full>0}<g transform="translate(-12 -2) scale(.59)" opacity={full}>{@render bean(i)}</g>{/if}
    </g>
  {/if}
  {#if fill>.5}<g opacity={.7*fill}>{@render steam(bx-19,by-16,p)}</g>{/if}
{/snippet}

{#if step===10}{@render mashOnion()}{:else if step===11}{@render peelPeppers()}{:else if step===12}{@render chopPeppers()}{:else if step===15}{@render serve()}{/if}
