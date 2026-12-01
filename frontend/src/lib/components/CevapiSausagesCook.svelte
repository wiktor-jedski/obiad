<svelte:options namespace="svg" />

<script lang="ts">
  import HotGrill from './CurryKebabs.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { timer } from './PadThai.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { sausage, centre } from './CevapiSausagesFood.svelte';

  let {step, progress:p}: {step:number;progress:number} = $props();
  const id=$props.id();
  const places=[[110,102],[181,102],[108,125],[180,125]];
  const sliced=3;
  const arc=(t:number)=>Math.sin(Math.PI*t);
  const servingX=(i:number)=>i%2?34:-34;
  const servingY=(i:number)=>i<2?-9:9;
</script>

{#snippet grill()}
  {@const placed=ease(p,.02,.17)}
  {@const flip=8*part(p,.19,.91)}
  {@const k=Math.min(7,Math.floor(flip))}
  {@const active=k%4}
  {@const f=flip-k}
  {@const brown=ease(p,.18,.96)}
  <!-- The approved hot griddle scene supplies the skillet, ridges, hob and heat control. -->
  <HotGrill step={5} progress={1}/>
  <g transform="translate(0 0) scale(.93)">{@render timer('12–14 min',part(p,.16,.96))}</g>
  {#each places as pos,i (pos)}
    {@const first=ease(flip,i+.22,i+.71)}
    {@const second=ease(flip,i+4.22,i+4.71)}
    {@const pivot=arc(first)+arc(second)}
    {@const x=pos[0]+(i===sliced?55*(1-placed):0)}
    {@const y=pos[1]-(i===sliced?43*(1-placed):0)-6*pivot}
    <g transform="translate({x} {y}) rotate({-4-7*pivot}) scale(.86 {.86-.11*pivot})">{@render sausage(1,brown,Math.PI*(first+second))}</g>
  {/each}
  {#if p<.19}
    <g transform="translate({180+55*(1-placed)} {125-43*(1-placed)-28*ease(p,.165,.19)}) rotate(-14) scale(.72)" opacity={1-ease(p,.17,.19)}>
      {@render tongs(ease(p,.157,.18))}
    </g>
  {:else if p<.95}
    {@const pos=places[active]}
    {@const next=places[(active+1)%4]}
    {@const turn=ease(f,.22,.71)}
    {@const along=ease(f,.77,1)}
    {@const lift=19*(1-ease(f,.015,.19))+20*ease(f,.72,.87)}
    <g transform="translate({mix(pos[0],next[0],along)} {mix(pos[1],next[1],along)-6*arc(turn)-lift}) rotate({-13-15*arc(turn)}) scale(.70)" opacity={ease(p,.19,.21)-ease(p,.90,.95)}>
      {@render tongs(1-ease(f,.015,.20)+ease(f,.72,.84))}
    </g>
  {/if}
{/snippet}

{#snippet section(side:number,spread:number)}
  <g clip-path="url(#{id}-half-{side})">{@render sausage(1,1,2*Math.PI)}</g>
  {#if spread>0}<g transform="scale({spread} 1)">{@render centre()}</g>{/if}
{/snippet}

{#snippet probe(x:number,y:number,insert:number,reading:string)}
  {#if insert>0}
    <g transform="translate({x} {y}) scale(.94) translate(-171 -134)">
      {@render thermometer(.68+.32*insert,reading)}
    </g>
  {/if}
{/snippet}

{#snippet checkAndServe()}
  {@const layout=ease(p,0,.135)}
  {@const zoom=ease(p,.945,.995)}
  {@const gx=mix(146,82,layout)-211*zoom}
  {@const gy=112}
  {@const gs=mix(1,.70,layout)}
  {@const boardX=232+163*(1-layout)+177*zoom}
  {@const boardY=79}
  {@const px=229+160*(1-layout)-69*zoom}
  {@const py=146-24*zoom}
  {@const ps=.78+.55*zoom}
  {@const depth=1.24+.78*zoom}
  {@const grab=ease(p,.12,.246)}
  {@const spread=ease(p,.346,.40)}
  {@const out=ease(p,.266,.290)}
  {@const down=ease(p,.292,.346)-ease(p,.352,.386)}
  {@const low=ease(p,.386,.421)-ease(p,.466,.49)}
  {@const cooked=ease(p,.652,.699)-ease(p,.773,.802)}
  <g transform="translate({gx} {gy}) scale({gs}) translate(-146 -112)"><HotGrill step={5} progress={1}/></g>
  <g transform="translate({boardX} {boardY+2}) scale(.53 .63) translate(-160 -122)">{@render board()}</g>
  <g transform="translate({px} {py}) scale({ps} {depth})">{@render plate()}</g>
  <!-- A wide turner lifts the two neighboring sausages in each column together. -->
  {#each [0,1] as col (col)}
    {@const t=part(p,col?.866:.783,col?.96:.878)}
    {@const carry=ease(t,.17,.78)}
    {@const ax=gx+(places[col][0]-146)*gs}
    {@const ay=gy+(114-112)*gs}
    {#if t>0 && t<1}
      <g transform="translate({mix(ax,px+servingX(col)*ps,carry)+12*(1-ease(t,0,.17))+17*ease(t,.78,1)} {mix(ay,py,carry)-26*arc(carry)+2}) rotate(-18) scale(.87)" opacity={ease(t,0,.1)-ease(t,.9,1)}>{@render spatula()}</g>
    {/if}
  {/each}
  {#each places as pos,i (pos)}
    {@const col=i%2}
    {@const ax=gx+(pos[0]-146)*gs}
    {@const ay=gy+(pos[1]-112)*gs}
    {@const t=part(p,col?.866:.783,col?.96:.878)}
    {@const carry=ease(t,.17,.78)}
    {@const sx=px+servingX(i)*ps}
    {@const sy=py+servingY(i)*depth}
    {#if i!==sliced}
      <g transform="translate({mix(ax,sx,carry)} {mix(ay,sy,carry)-26*arc(carry)}) rotate({-4-2*carry}) scale({mix(.86*gs,.84*ps,carry)})">
        {@render sausage(1,1,2*Math.PI)}
      </g>
    {:else if p<.346}
      <g transform="translate({mix(ax,boardX,grab)} {mix(ay,boardY,grab)-25*arc(grab)}) rotate({-4*(1-grab)}) scale({mix(.86*gs,1.18,grab)})">{@render sausage(1,1,2*Math.PI)}</g>
    {:else}
      {#each [-1,1] as side (side)}
        {@const back=ease(p,side<0?.497:.570,side<0?.563:.636)}
        {@const faceX=mix(boardX+side*13*spread,ax+side*5,back)}
        {@const faceY=mix(boardY+side*2*spread,ay+side*1.6,back)-20*arc(back)}
        {@const scale=mix(1.18,.86*gs,back)}
        <g transform="translate({mix(faceX,sx+side*6.5*ps,carry)} {mix(faceY,sy+side*1.9*ps,carry)-26*arc(carry)}) rotate({(-4+side*5)*spread}) scale({mix(scale,.84*ps,carry)})">
          {@render section(side,spread)}
        </g>
      {/each}
    {/if}
  {/each}
  {#if p<.277}
    {@const arrive=ease(p,.045,.12)}
    {@const x=gx+(places[sliced][0]-146)*gs}
    {@const y=gy+(places[sliced][1]-112)*gs}
    <g transform="translate({mix(x,boardX,grab)} {mix(y,boardY,grab)-25*arc(grab)-20*(1-arrive)-24*ease(p,.246,.277)}) scale(.69)" opacity={arrive*(1-ease(p,.254,.277))}>
      {@render tongs(1-arrive+ease(p,.242,.266))}
    </g>
  {/if}
  {#if p>.266 && p<.388}
    <!-- The knife sweeps across the thickness at x=0. Only the two clipped halves remain after contact. -->
    <g transform="translate({boardX} {boardY-17+29*down})" opacity={out-ease(p,.364,.388)}><ChefKnife transform="rotate(-93) scale(.44) translate(48 22)"/></g>
  {/if}
  {#each [-1,1] as side (side)}
    {@const start=side<0?.484:.559}
    {@const end=side<0?.568:.646}
    {@const back=ease(p,side<0?.497:.570,side<0?.563:.636)}
    {#if p>start && p<end}
      {@const ax=gx+(places[sliced][0]-146)*gs}
      {@const ay=gy+(places[sliced][1]-112)*gs}
      {@const before=ease(p,start,side<0?.497:.570)}
      {@const after=ease(p,side<0?.560:.633,end)}
      <g transform="translate({mix(boardX+side*32,ax+side*15,back)} {mix(boardY+side*2,ay+side,back)-20*arc(back)-16*(1-before+after)}) scale(.53)" opacity={before*(1-after)}>{@render tongs(1-before+after)}</g>
    {/if}
  {/each}
  {@render probe(boardX-29,boardY-2,low,'LOW')}
  {#if p>.636 && p<.78}<g opacity={ease(p,.636,.656)-ease(p,.749,.78)}>{@render steam(gx+25,gy+2,p)}</g>{/if}
  {@render probe(gx+(places[2][0]-146)*gs,gy+(places[2][1]-112)*gs,cooked,'71°C')}
  {#if zoom>0}<g opacity={zoom}>{@render steam(px+3,py-22,p)}</g>{/if}
{/snippet}

{#if step===9 || step===10}
  <defs>
    <clipPath id="{id}-half--1"><rect x="-38" y="-15" width="38" height="30"/></clipPath>
    <clipPath id="{id}-half-1"><rect y="-15" width="38" height="30"/></clipPath>
  </defs>
{/if}

{#snippet reheat()}
  {@const enter=ease(p,.015,.16)-ease(p,.48,.555)+ease(p,.64,.706)-ease(p,.854,.926)}
  {@const closed=ease(p,.16,.235)-ease(p,.413,.48)+ease(p,.706,.753)-ease(p,.80,.854)}
  {@const y=mix(154,115,enter)}
  {@const s=mix(.99,.74,enter)}
  {@const sy=mix(1.03,.39,enter)}
  {@const early=ease(p,.548,.588)-ease(p,.611,.64)}
  {@const hot=ease(p,.927,.976)}
  <KitchenOven setting="180°C" timing={p<.65?'10 min':'10 min +'} heat={1} door={1-closed}>
    <g transform="translate(160 {y}) scale({s} {sy})">
      <g transform="scale(.9 .72) translate(-158 -111)">{@render tray()}</g>
      {#each places as pos,i (pos)}
        <g transform="translate({servingX(i)*1.21} {servingY(i)*1.15}) rotate(-4) scale(.90)">
          {#if i===sliced}
            {#each [-1,1] as side (side)}
              <g transform="translate({side*7.5} {side*2}) rotate({side*5})">{@render section(side,1)}</g>
            {/each}
          {:else}{@render sausage(1,1,2*Math.PI)}{/if}
        </g>
      {/each}
    </g>
  </KitchenOven>
  {@render probe(160+servingX(2)*1.21*s,y+servingY(2)*1.15*sy,early+hot,hot>0?'74°C':'LOW')}
  {#if p>.90}<g opacity={ease(p,.90,.995)}>{@render steam(141,y-11,p)}</g>{/if}
{/snippet}

{#if step===8}{@render grill()}{:else if step===9}{@render checkAndServe()}{:else if step===10}{@render reheat()}{/if}
