<svelte:options namespace="svg" />
<script lang="ts">
  import { burner } from './CarbonaraFood.svelte';
  import { hotPad } from './LambTagineFood.svelte';
  import { vessel } from './SamlarKariKhmerRedCurryFood.svelte';
  import { jug } from './AjiFood.svelte';
  import { jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { onion } from './FrenchOnionSoupFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { chunks, chunk, bowlful, broth, puree, liquid } from './ThaiPumpkinSoupFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const onions=sites(14);
  const jarX=161, jarY=110, scale=.83;
  const time=$derived(2*part(p,.035,.97));
  const n=$derived(Math.min(1,Math.floor(time)));
  const t=$derived(time-n);
</script>

{#snippet motor(run:number)}
  <!-- Base of the shared Aji jug blender. -->
  <path d="M-27 37h55l13 35q2 9 -7 10h-70q-9 -1 -7 -10Z" fill="#7e9c98"/>
  <path d="M-38 70h75l-2 7h-72Z" fill="#556e6a" stroke="none"/>
  <circle cx="-2" cy="58" r="9" fill="#e2d9bf"/><path d="M-2 57l{run*4} -5" stroke="#58655f" stroke-width="2.4"/>
  <circle cx="21" cy="59" r="2.5" fill={run>.05?'#efc267':'#5d6e65'} stroke="none"/>
{/snippet}
{#snippet pitcher(level:number,blend:number,spin:number,angle:number)}
  {@const slope=-Math.tan(angle*Math.PI/180)}
  {@const surface=Math.max(33-76*level,-43+37*slope)}
  {@render jug(0,0,0)}
  {#if level>0}<g clip-path="url(#{id}-inside)">
    <path d="M-40 {surface-40*slope} L30 {surface+30*slope} V360 H-40Z" fill={blend<.6?broth:puree} stroke="none"/>
    <path d="M-40 {surface-40*slope} L30 {surface+30*slope}" fill="none" stroke="#ffd393" stroke-width="2"/>
  </g>{/if}
  {#if level>0 && blend<1}<g clip-path="url(#{id}-inside)">
    {#each chunks.slice(0,6) as c (c.i)}
      {@const y=30-(31-surface)*(.13+.14*c.i)}
      <g transform="translate({(c.i%2?10:-10)*Math.cos(spin*.63)+3*Math.sin(c.i+spin)} {y}) rotate({c.a+spin*9}) scale({.72*(1-blend)*ease(level,.02,.46)})">{@render chunk(c.i,1)}</g>
    {/each}
  </g>{/if}
  {#if spin>0 && blend<1}<path d="M-15 {surface+3}q10 6 25 0m-18 6q6 3 12 -.2" fill="none" stroke="#ffd393" stroke-width="1.7"/>{/if}
  <path d="M-25 -28l4 26m36 -19h7m-8 9h6m-7 9h6m-7 9h6" fill="none" stroke="#fff7e8" stroke-width="1.35"/>
{/snippet}
<clipPath id="{id}-inside"><path d="M-37 -43 L27 -42 L20 31 Q5 37 -17 33 L-28 -32Z"/></clipPath>
{#if step===15}
  {@const load=ease(t,.155,.323)}
  {@const reach=ease(t,.014,.15)-ease(t,.35,.443)}
  {@const tilt=24*(ease(t,.085,.16)-ease(t,.33,.41))}
  {@const sourceX=mix(81+77*.66,159,reach)}
  {@const sourceY=mix(122,62,reach)-9*Math.sin(Math.PI*reach)}
  {@const rest=1-(n+load)/2}
  {@const lid=ease(t,.344,.45)-ease(t,.695,.765)}
  {@const run=ease(t,.45,.50)-ease(t,.673,.699)}
  {@const blend=ease(t,.48,.68)}
  {@const spin=part(t,.455,.69)*24}
  {@const out=n===0?ease(t,.856,.934):0}
  {@const carry=n===0?ease(t,.769,.854)-ease(t,.936,1):0}
  {@const angle=-(47+29*out)*(ease(t,.775,.855)-ease(t,.937,1))*(1-n)}
  {@const jarLipX=mix(jarX+40*scale,239,carry)}
  {@const jarLipY=mix(jarY-45*scale,96,carry)-23*Math.sin(Math.PI*carry)}
  {@const level=.52*load*(1-out)}
  <g transform="translate(81 166) scale(.71)">{@render hotPad()}</g>
  {#if p<.2}<g transform="translate(236 167) scale(.66)" opacity={1-ease(p,0,.2)}>{@render burner(0,0,0)}</g>{/if}
  <g transform="translate({sourceX} {sourceY}) rotate({tilt}) scale(.66) translate(-77 0)">
    {@render vessel('#837363')}
    <g transform="translate({76.5*(1-Math.sqrt(rest))*tilt/24} 0)">{@render liquid(rest,broth)}</g>
    {#each onions as s (s.i)}
      {#if s.i+.5<rest*14}<g transform="translate({55*s.x} {11*s.y}) rotate({s.angle*.50}) scale(.76)" opacity=".55">{@render onion(s.i,1,.43)}</g>{/if}
    {/each}
    {#each chunks as c (c.i)}
      {@const order=11-c.i}
      {@const release=order<6*n?1:order>=6*(n+1)?0:ease(t,.13+.022*(order%6),.19+.022*(order%6))}
      {#if release<1}<g transform="translate({mix(c.sx,77,release)} {mix(c.sy,0,release)}) rotate({c.a}) scale(.83 .68)">{@render chunk(c.i,1,1)}</g>{/if}
    {/each}
  </g>
  <g transform="translate(259 142) scale(.75)">{@render bowlful(n===1?1:out)}</g>
  <g transform="translate({jarX} {jarY}) scale({scale})">{@render motor(run)}</g>
  <g transform="translate({jarLipX+run*Math.sin(p*183)*.70} {jarLipY}) scale({-scale} {scale}) rotate({angle}) translate(40 45)">
    {@render pitcher(level,blend,spin,angle)}
  </g>
  {#if lid>0}<g transform="translate({jarX+56*(1-lid)} {jarY-45*scale-36*(1-lid)}) scale({scale})" opacity={lid}>
    <path d="M-33 -2 Q-6 -10 39 -2 L36 4 Q3 -1 -31 4Z" fill="#556362" stroke="#3e5150"/>
    <ellipse cx="2" cy="-4" rx="8.5" ry="2.6" fill="#243b3c" stroke="#93a9a2" stroke-width="1.3"/>
  </g>{/if}
  {@render jet(part(t,.15,.336),0,.92,sourceX,sourceY,162,jarY+(33-76*level)*scale,broth,5.5)}
  {#each chunks.slice(0,6) as c (c.i)}
    {@const at=.19+.022*c.i}
    {@const fall=part(t,at,at+.075)}
    {#if fall>0 && fall<1}<g transform="translate({mix(sourceX,160+(c.col%2?4:-4),fall)} {mix(sourceY,jarY+scale*(32-76*level),fall*fall)}) rotate({65*fall}) scale(.55)">{@render chunk(11-n*6-c.i,1)}</g>{/if}
  {/each}
  {#if n===0}{@render jet(part(t,.851,.943),0,.92,jarLipX,jarLipY,253,143,puree,5.4)}{/if}
{:else}
  {@const set=ease(p,.025,.225)}
  {@const slide=ease(p,.01,.27)}
  {@const panX=mix(81,160,set)}
  {@const panY=mix(122,110,set)-13*Math.sin(Math.PI*set)}
  {@const potScale=.66+.34*set}
  {@const bowlLift=ease(p,.18,.31)}
  {@const first=ease(p,.312,.447)}
  {@const dismiss=ease(p,.45,.51)}
  {@const firstLipX=mix(259-65*.75,178,bowlLift)+18*dismiss}
  {@const firstLipY=mix(142,89,bowlLift)-12*Math.sin(Math.PI*bowlLift)}
  {@const jarShift=ease(p,.475,.59)}
  {@const second=ease(p,.605,.765)}
  {@const away=ease(p,.77,.85)}
  {@const angle=-(47+29*second)*(ease(p,.539,.606)-ease(p,.767,.845))}
  {@const jarLipX=mix(jarX-77*slide+40*scale,158,jarShift)-53*away}
  {@const jarLipY=mix(jarY-45*scale,86,jarShift)-8*Math.sin(Math.PI*jarShift)-12*away}
  {@const heat=.58*ease(p,.695,.86)}
  <g transform="translate({236-76*set} {167+16*set}) scale({potScale})">{@render burner(0,0,heat)}</g>
  {#if set<1}<g transform="translate({81-42*set} 166) scale(.71)" opacity={1-set}>{@render hotPad()}</g>{/if}
  <g transform="translate({panX} {panY}) scale({potScale})">{@render vessel('#837363')}{@render liquid((first+second)/2,puree)}</g>
  <g transform="translate({jarX-77*slide} {jarY}) scale({scale})" opacity={1-ease(p,.48,.57)}>{@render motor(0)}</g>
  {#if dismiss<1}<g transform="translate({firstLipX} {firstLipY}) rotate({-43*bowlLift}) scale(.75) translate(65 0)" opacity={1-dismiss}>
    {@render bowlful(0)}
    <g transform="translate({-64*(1-Math.sqrt(1-first))} 0) scale(.839 .74)">{@render liquid(1-first,puree)}</g>
  </g>{/if}
  {@render jet(part(p,.308,.461),0,.91,firstLipX,firstLipY,167,110,puree,5.3)}
  {#if away<1}<g transform="translate({jarLipX} {jarLipY}) scale({-scale} {scale}) rotate({angle}) translate(40 45)" opacity={1-away}>
    {@render pitcher(.52*(1-second),1,0,angle)}
  </g>{/if}
  {@render jet(part(p,.601,.778),0,.92,jarLipX,jarLipY,165,111,puree,6.1)}
  <g opacity={ease(p,.78,.96)}>{@render steam(141,91,p)}{@render steam(182,89,p+.22)}</g>
{/if}
