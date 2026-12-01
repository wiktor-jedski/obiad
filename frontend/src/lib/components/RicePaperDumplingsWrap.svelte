<svelte:options namespace="svg" />
<script lang="ts">
  import { board, bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { dumpling, foldedSheet, sheetDefs, sheet, spoonful } from './RicePaperDumplingsFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bx=113, by=128;
  const boardRows=[[56,165,104],[165,51,124],[51,172,146]];
  const plateRows=[[217,270,121],[278,214,129],[218,270,137]];
  const parcels=[[224,117,6],[258,117,-5],[226,139,-7],[260,139,8]];
</script>

{#snippet worktop()}<g transform="translate({bx} {by}) scale(.78 1.04) translate(-160 -122)">{@render board()}</g>{/snippet}
{#snippet oiledPlate()}<g transform="translate(244 132) scale(.99 1.18)">{@render plate()}</g>{/snippet}
{#snippet sheen(r:number[][],time:number)}
  {#each r as [a,b,y],i (y)}{@const laid=ease(time,i+.08,i+.72)}{#if laid>0}<path d="M{a} {y}Q{mix(a,b,laid*.5)} {y-2} {mix(a,b,laid)} {y}" stroke="#dcc36d" stroke-width={r===boardRows?11:6} opacity=".37" fill="none"/><path d="M{a} {y-2}q{(b-a)*laid*.27} -2 {(b-a)*laid*.61} -1" stroke="#fff1b7" stroke-width="1.7" opacity=".62" fill="none"/>{/if}{/each}
{/snippet}
{#snippet water(x:number,y:number,s:number,disturb=0)}
  <g transform="translate({x} {y}) scale({s} {s*.9})">
    <g transform="scale(1 1.54)">{@render plate()}</g>
    <ellipse rx="57" ry="22" fill="#b9d8d1" stroke="#8aa9a5" stroke-width="1.2"/>
    <path d="M-48 -4q12 -10 32 -10m37 27 16 -4" stroke="#e9f4e3" stroke-width="2" fill="none"/>
    {#if disturb>0}<ellipse rx={45+9*disturb} ry={14+5*disturb} fill="none" stroke="#f1f8e9" opacity={Math.sin(disturb*Math.PI)} stroke-width="2"/>{/if}
  </g>
{/snippet}
{#snippet fillingBowl(x:number,y:number,s:number,amount:number)}
  <g transform="translate({x} {y}) scale({s})">{@render bowl()}{#if amount>0}<g transform="translate(0 -3) scale({3.38*Math.sqrt(amount)} {1.45*Math.sqrt(amount)})">{@render spoonful()}</g>{/if}</g>
{/snippet}
{#snippet heap()}<g transform="scale(1.34 1.61)">{@render spoonful()}</g>{/snippet}
{#snippet inner()}<g transform="scale(.86 .88)">{@render dumpling()}</g>{/snippet}
{#snippet wrapParcel(key:string,t:number,second=false)}
  {@const settle=ease(t,.94,.99)}
  {#if settle<1}<g opacity={1-settle}>{@render foldedSheet(key,id,part(t,0,.94),second?inner:heap)}</g>{/if}
  {#if settle>0}<g opacity={settle}>{@render dumpling(0,0,second)}</g>{/if}
{/snippet}
{#snippet dipSheet(t:number)}
  {@const sink=ease(t,.04,.28)}
  {@const lift=ease(t,.43,.60)}
  {@const carry=ease(t,.51,.90)}
  {@const settle=ease(t,.77,.96)}
  {@const sx=mix(253,bx,carry)}
  {@const sy=mix(52+47*sink-41*lift,by-17+17*settle,carry)-17*Math.sin(Math.PI*carry)}
  {@render water(253,102,.92,part(t,.22,.50))}
  <g opacity={.88*(1-carry)} transform="translate(5 4) scale(.96)">{@render steam(254,86,t)}</g>
  <g transform="translate({sx} {sy}) rotate({-14*(1-sink)+9*Math.sin(Math.PI*carry)}) skewX({10*Math.sin(Math.PI*carry)}) scale({.73+.37*carry} {.42-.13*sink+.43*carry})">{@render sheet(id)}</g>
  {#if sink>0 && lift<1}<path d="M209 102q40 10 88 -1" fill="none" stroke="#d8eee4" stroke-width="2.25" opacity={sink*(1-lift)}/>{/if}
  {#if lift>0 && carry<.9}{#each [-12,8,21] as dx,i (dx)}{@const d=part(t,.49+i*.035,.65+i*.04)}{#if d>0 && d<1}<path d="M0 -3q4 5 1 5.5 -4 1 -1 -5.5Z" transform="translate({251+dx-d*11} {mix(76,99,d*d)})" fill="#c1ddd6" stroke="#88aaa6" stroke-width=".7"/>{/if}{/each}{/if}
{/snippet}

{@render sheetDefs(id)}
{@render worktop()}
{#if step===13}
  {@const a=3*part(p,.035,.49)}
  {@const b=3*part(p,.54,.945)}
  {@const second=p>.515}
  {@const rows=second?plateRows:boardRows}
  {@const t=second?b:a}
  {@const i=Math.min(2,Math.floor(t))}
  {@const f=t-i}
  {@const jump=i<2?ease(f,.77,1):0}
  {@const next=rows[Math.min(2,i+1)]}
  {@const transfer=ease(p,.49,.54)}
  {@const dx=p>=.49 && p<=.54?mix(boardRows[2][1],plateRows[0][0],transfer):mix(mix(rows[i][0],rows[i][1],ease(f,.08,.72)),next[0],jump)}
  {@const dy=p>=.49 && p<=.54?mix(boardRows[2][2],plateRows[0][2],transfer)-18*Math.sin(Math.PI*transfer):mix(rows[i][2],next[2],jump)-9*Math.sin(Math.PI*jump)}
  {@render oiledPlate()}
  <g transform="translate(48 55) scale(.39 .44)">{@render bowl()}<ellipse rx="56" ry="11" fill="#d5b04e" stroke="none"/></g>
  {@render sheen(boardRows,a)}{@render sheen(plateRows,b)}
  <g transform="translate({mix(48,dx,ease(p,0,.035))} {mix(55,dy,ease(p,0,.035))-3-22*ease(p,.945,.995)}) rotate({17*(1-2*(i%2))}) scale(.74)" opacity={1-ease(p,.945,.995)}>{@render brushHead()}</g>
{:else if step===14}
  {@render sheen(boardRows,3)}{@render dipSheet(p)}
{:else if step===15}
  {@const reach=ease(p,.02,.20)}
  {@const scoop=ease(p,.16,.29)}
  {@const carry=ease(p,.29,.69)}
  {@const drop=ease(p,.68,.81)}
  {@const out=ease(p,.80,.97)}
  {@const x=mix(252,bx,carry)+out*55}
  {@const y=mix(107-26*(1-reach)-21*scoop,110,carry)-21*Math.sin(carry*Math.PI)-39*out}
  {@render sheen(boardRows,3)}
  <g transform="translate({bx} {by}) scale(1.1 .72)">{@render sheet(id)}</g>
  {@render fillingBowl(251,108,.79,1-.16*scoop)}
  {#if out<1}<g transform="translate({x} {y}) rotate({-40*drop}) scale(1.15)" opacity={1-out}>{@render spoon()}</g>{/if}
  {#if scoop>0}<g transform="translate({mix(x,bx,drop)} {mix(y-3,by-2,drop*drop)}) scale({1.38*scoop} {1.14*scoop})">{@render spoonful()}</g>{/if}
{:else if step===16}
  {@render sheen(boardRows,3)}{@render fillingBowl(251,108,.79,.84)}
  <g transform="translate({bx} {by}) scale(1.1 .72)">{@render wrapParcel(id+'-first',p)}</g>
{:else if step===17}
  {@const dip=part(p,.035,.49)}
  {@const tuck=part(p,.57,.97)}
  {@const aside=ease(p,0,.16)-ease(p,.45,.57)}
  {@render sheen(boardRows,3)}
  {#if dip<1}{@render dipSheet(dip)}{:else}{@render water(253,102,.92)}{/if}
  {#if p<.57}
    {#if dip===1}<g transform="translate({bx} {by}) scale(1.1 .72)">{@render sheet(id)}</g>{/if}
    <g transform="translate({bx-49*aside} {by+19*aside-13*Math.sin(aside*Math.PI)}) scale({mix(1.1,.946,ease(p,.18,.52))} {mix(.72,.634,ease(p,.18,.52))})">{@render dumpling()}</g>
  {:else}<g transform="translate({bx} {by}) scale(1.1 .72)">{@render wrapParcel(id+'-second',tuck,true)}</g>{/if}
{:else if step===18}
  {@const first=ease(p,.035,.20)}
  {@const time=3*part(p,.22,.965)}
  {@render sheen(boardRows,3)}{@render oiledPlate()}{@render sheen(plateRows,3)}
  {@render water(52,53,.55)}{@render fillingBowl(144,54,.53,1-time/3)}
  {#each parcels as site,i (site)}
    {@const f=i===0?1:part(time,i-1,i)}
    {@const travel=i===0?first:ease(f,.78,.99)}
    {@const wet=ease(f,.02,.23)}
    {@const filling=ease(f,.25,.44)}
    {@const place=ease(f,.43,.49)}
    {@const fold=part(f,.50,.78)}
    {#if i===0 || time>i-1}
      {#if i>0 && f<=.5}
        <g transform="translate({mix(52,bx,wet)} {mix(52,by,wet)-16*Math.sin(wet*Math.PI)}) scale({mix(.48,.91,wet)} {mix(.24,.56,wet)})">{@render sheet(id)}</g>
        {#if f>.23}<g transform="translate({mix(144,bx,filling)} {mix(52,by-12,filling)-12*Math.sin(filling*Math.PI)}) scale(.78)" opacity={1-place}>{@render spoon()}</g><g transform="translate({mix(144,bx,filling)} {mix(50,by-12,filling)-12*Math.sin(filling*Math.PI)+11*place}) scale(1.04 .84)">{@render spoonful()}</g>{/if}
      {:else if i>0 && f<.78}<g transform="translate({bx} {by}) scale(.91 .56)">{@render wrapParcel(id+'-repeat-'+i,fold)}</g>
      {:else}<g transform="translate({mix(bx,site[0],travel)} {mix(by,site[1],travel)-33*Math.sin(travel*Math.PI)}) rotate({site[2]*travel}) scale({mix(i===0?1.1:.91,.63,travel)} {mix(i===0?.72:.56,.39,travel)})">{@render dumpling(0,0,i===0)}</g>{/if}
    {/if}
  {/each}
{/if}
