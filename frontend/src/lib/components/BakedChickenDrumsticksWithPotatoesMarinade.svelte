<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import GarlicPress from './PaprikaCreamPorkStewPrep.svelte';
  import { bowl, board, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { lemonSqueeze } from './TarbesSaladFood.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { timer } from './PadThai.svelte';
  import { smallBowl, bigBowl, legs, drumstick, herbBits, coating } from './BakedChickenDrumsticksWithPotatoesFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const cloves=[0,1,2,3,4];
  const powders=['#be5033','#fff1d2','#50433a'];
  const grains=Array.from({length:16},(_,i)=>({x:Math.cos(i*2.4)*Math.sqrt(i/16),y:Math.sin(i*2.4)*Math.sqrt(i/16)}));
</script>

{#snippet peeledClove(t:number)}
  {@render garlic()}
  {#each [-1,1] as side,k (side)}
    {@const remove=ease(t,.08+k*.26,.57+k*.26)}
    <g transform="translate({side*18*remove} {-19*remove}) rotate({side*48*remove}) scale(1 {1-.38*remove})" opacity={1-ease(t,.84,1)}>
      <path d={k?'M9 -26 Q19 -14 12 0 Q7 9 -5 10 Q5 -3 9 -26Z':'M9 -26 Q3 -16 -7 -12 Q-20 -6 -14 5 Q-11 10 -5 10 Q6 -2 9 -26Z'} fill={k?'#dbc5b0':'#c6a998'} stroke="#a18a77" stroke-width="1.2"/>
    </g>
  {/each}
{/snippet}
{#snippet powder(kind:number, width:number)}
  {#each grains as g,i (g)}<ellipse cx={g.x*width} cy={g.y*3} rx={kind===0?2.45:1.55} ry={kind===0?1.7:1.15} fill={powders[kind]} stroke={kind===1?'#c5ad8c':'none'} stroke-width=".45"/>{/each}
{/snippet}

{#if step===5}
  {@const peel=5*part(p,.015,.32)}
  {@const t=5*part(p,.38,.95)}
  {@const k=Math.min(4,Math.floor(t))}
  {@const f=t-k}
  {@const setup=ease(p,.31,.38)}
  {@const end=ease(p,.95,1)}
  <g transform="translate({-22-214*end} 1) scale(.71 .84)">{@render board()}</g>
  <g transform="translate({215-55*end} 127) scale(.85)">{@render smallBowl(0,0)}</g>
  {#each cloves as i (i)}
    {@const local=part(peel-i)}
    {@const load=ease(t-i,0,.22)}
    {@const sx=44+(i%3)*49}
    {@const sy=97+Math.floor(i/3)*36}
    {#if t-i<.22}
      <g transform="translate({mix(sx,141,load)} {mix(sy,59.75,load)-21*Math.sin(Math.PI*load)}) rotate({mix(-9+i*5,14,load)}) scale({mix(.86,.463,load)})">{@render peeledClove(local)}</g>
    {/if}
    {#if local>0 && local<1}<ChefKnife transform="translate({sx-3+10*local} {sy-7-15*local}) rotate(-52) scale(.40) translate(48 22)"/>{/if}
    {@const deposited=ease(t-i,.595,.80)}
    {#if deposited>0}<g transform="translate({209-55*end+5*i} {125-1.6*(i%2)}) scale({.44*deposited})">{@render garlicMash()}</g>{/if}
  {/each}
  {#if setup>0 && end<1}
    <!-- Hand off the peeled clove to the second squeeze; the clip excludes its original bowl. -->
    <defs><clipPath id="{id}-press"><rect x={f<.22?119:50} y="4" width={f<.22?144:213} height="119"/></clipPath></defs>
    <g transform="translate(214 {82-44*(1-setup)-35*end}) scale(.89) translate(-145 -80)" opacity={setup*(1-end)}><g clip-path="url(#{id}-press)"><GarlicPress step={8} progress={.5+.44*part(f,.22,.93)}/></g></g>
  {/if}
{:else if step===6}
  {@const oil=ease(p,.055,.17)}
  {@const juice=ease(p,.215,.325)}
  {@const t=3*part(p,.34,.685)}
  {@const stir=ease(p,.70,.945)}
  {@const spin=stir*Math.PI*5}
  <g transform="translate(160 127) scale(.85)">
    {@render bowl()}
    {#if oil>0}<ellipse rx={57*Math.sqrt(oil)} ry={11.8*Math.sqrt(oil)} fill="#d5b357" stroke="none"/>{/if}
    <g transform="rotate({6*Math.sin(spin)})" opacity={1-stir}>{@render herbBits(29,8)}<g transform="translate(13 -2) scale(.9)">{@render garlicMash()}</g></g>
    {#if juice>0}<ellipse cx="-11" rx={16*juice} ry={5*juice} fill="#f0d47a" opacity={.75*(1-stir)} stroke="none"/>{/if}
    {#each powders as c,i (c)}
      {@const add=ease(t-i,.35,.72)}
      <g transform="translate({-27+24*i} {1-3*(i%2)}) scale({add})" opacity={1-stir}>{@render powder(i,10)}</g>
    {/each}
    {#if stir>0}<g opacity={stir}>{@render coating(61,13)}</g>{/if}
  </g>
  {#if p<.19}<g transform="translate(1 7)">{@render oilBottle(.30*part(p,0,.19))}</g>{/if}
  {#if p>=.18 && p<.34}{@render lemonSqueeze(part(p,.18,.34),151,76,126,.86)}{/if}
  {#each powders as c,i (c)}
    {@const f=t-i}
    {#if f>0 && f<1}
      {@const tip=ease(f,.23,.58)}
      {@const x=138+20*i}
      {@const y=81-20*(1-ease(f,0,.22))-33*ease(f,.77,1)}
      <g transform="translate({x} {y}) rotate({13+57*tip}) scale(.85)" opacity={ease(f,0,.12)-ease(f,.84,1)}>{@render spoon()}<g transform="scale({1-tip})">{@render powder(i,10)}</g></g>
      {#each grains as g,j (g)}
        {@const drop=part(f,.29+.012*j,.62+.012*j)}
        {#if drop>0 && drop<1}<ellipse cx={x+g.x*(4+5*drop)} cy={mix(82,126+g.y*2,drop*drop)} rx="1.45" ry="1.05" fill={c} stroke="none"/>{/if}
      {/each}
    {/if}
  {/each}
  {#if p>.66 && p<.99}
    {@const contact=ease(p,.66,.71)-ease(p,.94,.99)}
    <g transform="translate({160+29*Math.sin(spin)} {126+5*Math.cos(spin)-31*(1-contact)}) rotate({-11+16*Math.sin(spin)}) scale(.87)" opacity={Math.min(1,contact*4)}>{@render spoon()}</g>
  {/if}
{:else if step===7}
  {@const tilt=ease(p,.065,.16)-ease(p,.345,.45)}
  {@const poured=ease(p,.13,.35)}
  {@const stream=ease(p,.12,.17)-ease(p,.32,.37)}
  {@const leave=ease(p,.39,.50)}
  {@const t=3*part(p,.38,.955)}
  {@render bigBowl(poured)}
  {#each legs as leg,i (leg)}
    {@const f=t-i}
    {@const sweep=ease(f,.10,.41)}
    {@const flip=ease(f,.43,.62)}
    {@const back=ease(f,.63,.91)}
    {@const roll=Math.sin(Math.PI*flip)}
    <g transform="translate({leg.bx} {leg.by-6*roll}) rotate({leg.ba+6*roll}) scale(.76 {.76*(1-.58*roll)})">
      {@render drumstick(id,0,0,flip>.5)}
      {#if i===0 && poured>0 && flip<.5}<ellipse cx="-13" cy="-4" rx={10*poured} ry={6*poured} fill="#bd7b44" stroke="none"/>{/if}
      <clipPath id="{id}-rub{i}"><rect x={flip>.5?35-82*back:-45} y="-29" width={flip>.5?82*back:85*sweep} height="63"/></clipPath>
      <g clip-path="url(#{id}-rub{i})">{@render drumstick(id,1,0,flip>.5)}</g>
    </g>
    {#if f>0 && f<1}
      {@const at=mix(-34+64*sweep,30-64*back,flip)}
      <g transform="translate({leg.bx} {leg.by}) rotate({leg.ba}) translate({.76*at} {-5-16*(1-ease(f,0,.10))-16*ease(f,.91,1)}) rotate({14-22*back}) scale(.61)" opacity={ease(f,0,.08)-ease(f,.93,1)}>{@render brushHead()}</g>
    {/if}
  {/each}
  {#if leave<1}
    <g transform="translate({115-12*leave} {62-91*leave}) rotate({31*tilt}) scale(.55) translate(-51 0)">{@render bowl()}{#if poured<1}<g transform="scale({1-poured})">{@render coating(60,12)}</g>{/if}</g>
    {#if stream>0}<path d="M124 68 Q129 80 114 {mix(71,104,ease(p,.12,.15))}" fill="none" stroke="#ba773c" stroke-width={5.5*stream}/>{/if}
  {/if}
{:else if step===8}
  {@const cover=ease(p,.01,.17)}
  {@const stow=ease(p,.18,.55)}
  {@const close=ease(p,.56,.73)}
  <clipPath id="{id}-cabinet"><path d="M150 0H290V58H276V174H290V200H150Z"/></clipPath>
  <g clip-path="url(#{id}-cabinet)">{@render fridge()}</g>
  <g transform="translate({mix(88,217,stow)} {mix(122,120,stow)-16*Math.sin(Math.PI*stow)}) scale({mix(.78,.32,stow)}) translate(-160 -119)">
    {@render bigBowl(1)}{#each legs as leg (leg)}<g transform="translate({leg.bx} {leg.by}) rotate({leg.ba}) scale(.76)">{@render drumstick(id,1,0,true)}</g>{/each}
    {#if cover>0}
      <g transform="translate(0 {-28*(1-cover)})" opacity={cover}>
        <path d="M59 118 Q62 90 90 88 Q113 76 147 76 Q183 74 215 86 Q248 87 261 118 Q254 139 160 142 Q73 140 59 118Z" fill="#d3e2dd" fill-opacity=".29" stroke="#b3d2d3" stroke-width="2.7"/>
        <path d="M69 114 Q85 89 109 88 M112 86 L126 83 M222 98 L242 114" fill="none" stroke="#e9f1e8" stroke-width="2.6"/>
      </g>
    {/if}
  </g>
  {@const edge=mix(310,158,close)}
  {@const slant=12*Math.sin(Math.PI*(.28+.72*close))}
  <path d="M276 60 L{edge} {60+slant} V{173+slant} L276 173Z" fill={edge>276?'#dbe6db':'#c3d2c8'} stroke="#788f8d"/>
  {#if edge>276}
    {#each [103,139] as y (y)}<path d="M277 {y} L{edge-2} {y+slant} v7 L277 {y+7}Z" fill="#b5caba" stroke="#93aaa0" stroke-width="1"/>{/each}
  {:else}
    <path d="M{edge+.08*(276-edge)} {73+slant} l{(276-edge)*.24} {-slant*.24}" stroke="#748c89" stroke-width="4"/>
  {/if}
  <g transform="translate(28 9)" opacity={ease(p,.72,.81)}>{@render timer('30 min',part(p,.75,.98))}</g>
{/if}
