<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import BalloonWhisk from './BalloonWhisk.svelte';
  import { board, bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { stockJug } from './FishStewWithRouilleFood.svelte';
  import { snowflake } from './CurryRiceWithChickenFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { sections, spear, dip, batter, mound, chilli, sesame, bits } from './PurpleSproutingBroccoliTempuraWithNuocChamFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const limes=[[49,112,-15],[91,112,16],[49,143,-4],[91,143,10]];
  const sprigs=[{y:100,sx:1.04,sy:.65},{y:143,sx:1.24,sy:1.07}];
  type Ingredient='chilli'|'sugar'|'fish'|'corn'|'flour'|'salt'|'sesame';
  const color={chilli:'#d74d36',sugar:'#faf4db',fish:'#9a653c',corn:'#fbf9ed',flour:'#ece1c7',salt:'#fffcef',sesame:'#484247'};
</script>

{#snippet whisk(t:number,x:number,y:number,width:number,strokes:number)}
  {@const down=ease(t,0,.13)-ease(t,.86,1)}
  {@const sweep=part(t,.13,.86)*2*Math.PI*strokes}
  {#if t>0 && t<1}<g opacity={Math.min(1,down*4)}>
    {#if t>.13 && t<.86}<g transform="translate({x} {y})" stroke="#fff6da" stroke-width="1.7" fill="none"><path d="M-36 1q8 5 19 5m29 -10q10 .3 16 3" transform="translate({3*Math.sin(sweep)} 0)"/></g>{/if}
    <g transform="translate({x+width*Math.cos(sweep)+15*(1-down)} {y+5*Math.sin(sweep)-35*(1-down)}) rotate({25+10*Math.sin(sweep)}) scale(.94)"><BalloonWhisk/></g>
  </g>{/if}
{/snippet}

{#snippet emblem(kind:Ingredient)}
  {#if kind==='fish'}<g transform="translate(0 26) scale(1.2)" fill="#dfecdf" stroke="#648382" stroke-width="1.2"><path d="M-14 0q8 -11 21 -3l7 -4 -1 13 -7 -4q-12 9 -20 -2Z"/><circle cx="-8" cy="-1.6" r="1.5" fill="#507270"/></g>
  {:else if kind==='flour'}<g transform="translate(-1 31) rotate(25)" stroke="#f3e7ad" fill="#f0d398" stroke-width="1.8"><path d="M0 5v-24"/>{#each [-13,-7,0] as h (h)}<path d="M0 {h+2}q-7 -1 -7 -8q6 .5 7 8Zm0 0q7 -1 7 -8q-6 .5 -7 8Z"/>{/each}</g>
  {:else if kind==='corn'}<g transform="translate(0 26) rotate(18)"><ellipse rx="7" ry="13" fill="#efd27b" stroke="#c5a95f"/><path d="M-4 -9v15m4 -17V9m4 -18V4M-5 -6H5m-11 5H6m-11 5H5" fill="none" stroke="#c3a055" stroke-width="1.15"/><path d="M-1 13Q-13 9 -11 -3Q-4 0 -1 9Q1 3 10 -.5Q10 10 -1 13Z" fill="#a5b88a" stroke="#788f65"/></g>{/if}
{/snippet}

<!-- Tip the lip of a little ingredient bowl (or the measuring spoon) over the mixing bowl. -->
{#snippet add(kind:Ingredient,t:number,x:number,y:number)}
  {@const small=kind==='salt'||kind==='sesame'}
  {@const scale=kind==='flour'?.61:kind==='corn'?.49:.47}
  {@const tilt=ease(t,.11,.34)-ease(t,.77,.95)}
  {@const approach=ease(t,0,.13)-ease(t,.78,1)}
  {@const used=ease(t,.31,.67)}
  {@const sy=y-50-14*(1-approach)}
  {@const sx=x-28*(1-approach)}
  {#if t>=0 && t<1}
    <g transform="translate({sx} {sy})" opacity={1-ease(t,.78,1)}>
      {#if small}
        <g transform="rotate({-47*tilt}) scale(.75) translate(12 -3)">{@render spoon()}
          {#each bits as b (b.i)}{#if (b.i+.2)/bits.length>=used}<g transform="translate({9*b.x} {3*b.y-2}) rotate({b.angle})">{#if kind==='sesame'}{@render sesame()}{:else}<path d="m-1.8 0 1.3 -2 1.7 1 -.4 1.7Z" fill={color[kind]} stroke="#c5bdb0" stroke-width=".6"/>{/if}</g>{/if}{/each}
        </g>
      {:else}
        <g transform="rotate({49*tilt}) scale({scale}) translate(-68 0)">{@render bowl()}{@render emblem(kind)}
          {#if used<1}<g transform="translate({51*used} 0) scale({Math.sqrt(1-used)})">
            {#if kind==='fish'}<ellipse rx="62" ry="12" fill={color.fish} stroke="#865731"/><path d="M-44 -4q11 -4 23 -4" stroke="#d7a968" fill="none"/>
            {:else if kind==='chilli'}{#each bits as b (b.i)}<g transform="translate({50*b.x} {10*b.y}) rotate({b.angle}) scale(1.8)">{@render chilli(b.i)}</g>{/each}
            {:else}<g transform="scale(1.59 .99)">{@render mound(color[kind])}</g>{/if}
          </g>{/if}
        </g>
      {/if}
    </g>
    {#if kind==='fish'}{@render stream(x,sy,x+3,y,color.fish,5,ease(t,.30,.39)-ease(t,.66,.76))}
    {:else}
      {#each bits as b (b.i)}
        {@const fall=part(t,.28+b.i*.015,.48+b.i*.014)}
        {#if fall>0 && fall<1}<g transform="translate({x+2+9*b.x*fall} {mix(sy,y+b.y*3,fall*fall)}) rotate({b.angle})">
          {#if kind==='chilli'}{@render chilli(b.i)}{:else if kind==='sesame'}{@render sesame()}
          {:else}<ellipse rx={small?1.2:kind==='sugar'?1.5:2.9} ry={small?1:kind==='sugar'?1.25:1.9} fill={color[kind]} stroke="#c5bba4" stroke-width=".45"/>{/if}
        </g>{/if}
      {/each}
    {/if}
  {/if}
{/snippet}

{#snippet jug(t:number,cold:boolean,x:number,y:number)}
  {@const tilt=ease(t,.08,.28)-ease(t,.75,.93)}
  {@const empty=ease(t,.27,.73)}
  {@const leave=ease(t,.80,1)}
  {@const color=cold?'#add2d7':'#bdd0c5'}
  {#if t>=0 && t<1}<g opacity={1-leave}>
    {@render stream(x,y,x-5,133,color,6,ease(t,.25,.34)-ease(t,.70,.79))}
    <g transform="translate({x+36*leave} {y-16*leave}) rotate({-56*tilt}) scale({cold?.91:.71}) translate(27 25)">
      {@render stockJug((cold?1:.3)*(1-empty),color)}
      {#if cold}
        <g transform="translate(-5 10) scale(.8)">{@render snowflake()}</g>
        {#each bits as b (b.i)}{#if b.i<7 && 3+14*b.y>19-38*(1-empty)}<circle cx={-8+9*b.x} cy={3+14*b.y} r="1.15" fill="none" stroke="#f1ffff" stroke-width="1"/>{/if}{/each}
      {:else}<g transform="translate(-4 -21) scale(.7)">{@render steam(0,0,t)}</g>{/if}
    </g>
  </g>{/if}
{/snippet}

{#if step===1}
  {@const time=4*part(p,.035,.92)}
  {@const current=Math.min(3,Math.floor(time))}
  {@const f=time-current}
  {@const level=.47*(current+ease(f,.40,.73))/4}
  {@render board()}
  <g transform="translate(70 129) scale(.60 1.37)">{@render plate()}</g>
  <g transform="translate(192 132) scale(.86)">{@render dip(level,0,0,0)}</g>
  {#each limes as xy,i (xy)}
    {@const s=part(time-i)}
    {@const rise=ease(s,.025,.28)-ease(s,.76,1)}
    {@const squeeze=ease(s,.33,.53)-.34*ease(s,.68,.77)}
    {@const x=mix(xy[0],191,rise)}
    {@const y=mix(xy[1],83,rise)-17*Math.sin(Math.PI*rise)}
    <g transform="translate({x} {y}) rotate({mix(xy[2],152,rise)}) scale({.78-.14*squeeze} {.77-.18*squeeze})">{@render limeHalf()}</g>
    {#if i===current && s>.24 && s<.78}
      {@const engage=ease(s,.24,.34)-ease(s,.68,.78)}
      <g transform="translate({x+13+12*(1-engage)} {y+2-16*(1-engage)}) rotate({45+12*Math.sin(part(s,.33,.68)*4*Math.PI)}) scale(.66)" opacity={engage}>{@render fork()}</g>
      {@render stream(x-3,y+8,190,133,'#c7cd76',3.3,ease(s,.35,.43)-ease(s,.67,.74))}
    {/if}
  {/each}
{:else if step===3}
  {@const t=4*part(p,.015,.59)}
  {@const stirred=ease(p,.62,.85)}
  {@const aside=ease(p,.89,.98)}
  <g transform="translate({62*aside} {-27*aside})">
    <g transform="translate(163 133) scale({.86-.12*aside})">{@render dip(.47+.17*ease(t,1.35,1.76)+.34*ease(t,3.3,3.78),ease(t,1.32,1.73)-.17*ease(t,3.34,3.77),ease(t,.44,.77),stirred)}
      {#if t>2.42 && stirred<1}<g transform="translate(10 1) scale({.53*(1-stirred)*ease(t,2.42,2.78)})">{@render mound(color.sugar)}</g>{/if}
    </g>
    {#if t<1}{@render add('chilli',t,151,131)}{:else if t<2}{@render add('fish',t-1,163,132)}{:else if t<3}{@render add('sugar',t-2,172,132)}{:else if t<4}{@render jug(t-3,false,179,73)}{/if}
    {@render whisk(part(p,.59,.892),163,131,32,2.5)}
  </g>
{:else if step===4}
  {@const cut=part(p,.06,.36)}
  {@const slice=part(p,.48,.80)}
  {@const open=ease(p,.80,.91)}
  <g transform="translate(0 77) scale(1 1.12) translate(0 -77)">{@render board()}</g>
  {@render sections(id)}
  <defs><g id="{id}-sprout">{@render spear()}</g><mask id="{id}-skin" maskUnits="userSpaceOnUse" x="-62" y="-29" width="124" height="58" style="mask-type:alpha"><use href="#{id}-sprout"/></mask></defs>
  {#each sprigs as s,i (s)}
    {@const touch=(s.y+5*s.sy-75)/89}
    {@const separate=ease(cut,touch,touch+.16)}
    <g transform="translate(162 {s.y}) scale({s.sx} {s.sy})">
      <g transform="translate({-21*separate} {-4*separate}) rotate({-9*separate} -43 1)" opacity={1-ease(p,.39,.47)}><use href="#{id}-sprout" clip-path="url(#{id}-tip)"/></g>
      {#if i===0}<use href="#{id}-sprout" clip-path="url(#{id}-whole)"/>
      {:else}
        {#each [-1,1] as side (side)}<g transform="translate(0 {side*7.7*open})" clip-path="url(#{id}-{side<0?'upper':'lower'})">
          <use href="#{id}-sprout"/>
          {#if slice>0}<path d="M-42 0H{-42+103*slice}" fill="none" stroke="#d3dba7" stroke-width={2.2+1.4*open} mask="url(#{id}-skin)"/>{/if}
        </g>{/each}
      {/if}
    </g>
  {/each}
  {#if p<.45}
    {@const first=162-42*sprigs[0].sx}
    {@const last=162-42*sprigs[1].sx}
    <g opacity={1-ease(p,.365,.45)}><ChefKnife transform="translate({mix(first,last,part(75+89*cut,105,135))} {75+89*cut-26*ease(p,.365,.445)}) rotate(-104) scale(.62) translate(48 22)"/></g>
  {:else if p<.94}
    <g opacity={ease(p,.45,.48)-ease(p,.86,.94)}><ChefKnife transform="translate({162+1.24*(-42+103*slice)} {143-29*(1-ease(p,.45,.48)+ease(p,.81,.92))}) rotate(-141) scale(.62) translate(48 22)"/></g>
  {/if}
{:else if step===5}
  {@const t=4*part(p,.015,.64)}
  {@const mixed=ease(p,.69,.92)}
  <g transform="translate(160 133) scale(1.18 .99)">{@render batter(ease(t,.43,.79),ease(t,1.43,1.79),ease(t,3.42,3.79),mixed,0,0,mixed*4*Math.PI)}
    {#if t>2.43 && mixed<1}<g opacity={1-mixed}>{#each bits as b (b.i)}{#if (b.i+.5)/bits.length<ease(t,2.43,2.8)}<path d="m-1.4 .2 .8 -1.6 1.8 .5 -.2 1.4Z" transform="translate({-7+b.x*12} {b.y*3-5})" fill="#fffcf0" stroke="#c6bda8" stroke-width=".5"/>{/if}{/each}</g>{/if}
  </g>
  {#if t<1}{@render add('corn',t,139,132)}{:else if t<2}{@render add('flour',t-1,179,131)}{:else if t<3}{@render add('salt',t-2,151,129)}{:else if t<4}{@render add('sesame',t-3,169,131)}{/if}
  {@render whisk(part(p,.64,.975),160,130,44,2.5)}
{:else if step===7}
  {@const pour=part(p,.025,.66)}
  {@const water=ease(pour,.28,.74)}
  {@const wet=ease(p,.31,.78)}
  {@const stir=part(p,.21,.89)}
  <g transform="translate(160 133) scale(1.18 .99)">{@render batter(1,1,1,1,water,wet,part(stir,.13,.86)*6*Math.PI)}
    {#if water>0 && wet<1}<g opacity={water*(1-wet)} fill="none" stroke="#fcfbeb" stroke-width="1.2">{#each bits as b (b.i)}<ellipse cx={26+b.x*17} cy={b.y*5} rx={1.2+b.i%3*.55} ry="1.3"/>{/each}</g>{/if}
  </g>
  {#if p<.685}{@render jug(pour,true,199,62)}{/if}
  {@render whisk(stir,153,132,34,3)}
{/if}
