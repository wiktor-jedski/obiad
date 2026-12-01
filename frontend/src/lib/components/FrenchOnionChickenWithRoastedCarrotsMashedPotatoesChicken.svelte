<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { board, spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { oil } from './BeefBourguignonFood.svelte';
  import { oilBottle, cover, thermometer } from './ChickenCouscousTools.svelte';
  import { shaker, tongs } from './KatsuCoating.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { metalTray } from './WarmRoastAsparagusSaladFood.svelte';
  import { timer } from './PadThai.svelte';
  import { breast, boardSpots, panSpots, marmalade, shred, cheese, mash, carrotSlice, carrots } from './FrenchOnionChickenWithRoastedCarrotsMashedPotatoesFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const grains=sites(13), cheeseBits=sites(19);
  const arc=(t:number)=>Math.sin(Math.PI*t);
  const panZoom=[.54,.48];
</script>

{#snippet spice(t:number,x:number,y:number,pepper:boolean)}
  {#if t>0 && t<1}
    <g transform="translate({x} {y}) scale(.78) translate(-150 -120)" opacity={ease(t,0,.1)-ease(t,.86,1)}>{@render shaker(150,pepper,t)}</g>
    {#each grains as g (g.i)}
      {@const fall=part(t,.09+.041*g.i,.38+.041*g.i)}
      {#if fall>0 && fall<1}<ellipse cx={x+g.x*(1+22*fall)} cy={mix(y-44,y+7*g.y+3*g.x,fall*fall)} rx="1.25" ry=".93" fill={pepper?'#504133':'#fff5d8'} stroke={pepper?'#504133':'#b8a684'} stroke-width=".45"/>{/if}
    {/each}
  {/if}
{/snippet}
{#snippet season()}
  {@const first=4*part(p,.02,.36)}
  {@const turns=4*part(p,.36,.63)}
  {@const second=4*part(p,.64,.975)}
  <g class="raw-board">{@render board()}</g>
  {#each boardSpots as s,i (s)}
    {@const f=part(turns-i)}
    {@const turn=ease(f,.22,.75)}
    {@const y=s[1]-17*arc(turn)}
    {@const seasoning=(1-ease(turn,.43,.57))*ease(first-i,.24,.92)+ease(second-i,.24,.92)}
    <g transform="translate({s[0]} {y}) scale(.69 {.69*(1-2*turn)})">{@render breast(0,seasoning)}</g>
    {#if f>0 && f<1}<g transform="translate({s[0]-7} {y-23*(1-ease(f,.02,.22))-23*ease(f,.77,.94)}) rotate(-14) scale(.73)" opacity={ease(f,0,.10)-ease(f,.86,1)}>{@render tongs(1-ease(f,.02,.22)+ease(f,.76,.9))}</g>{/if}
  {/each}
  {#each [first,second] as run,j (j)}
    {#if run>0 && run<4}
      {@const k=Math.floor(run)}
      {@const f=run-k}
      {@render spice(part(f,0,.50),boardSpots[k][0]-4,boardSpots[k][1],false)}
      {@render spice(part(f,.46,.99),boardSpots[k][0]+5,boardSpots[k][1],true)}
    {/if}
  {/each}
{/snippet}
{#snippet skillet(amount:number,heat:number,sheen:number)}
  {@render burner(146,174,heat)}<Skillet/>
  <g transform="translate(146 120) scale(.95 1.25)" opacity={sheen}>{@render oil(amount)}</g>
{/snippet}
{#snippet topped(jam:number,mozz:number,melt:number)}
  {@render breast(1,1)}
  {#if jam>0}<g transform="translate(-4 -2) rotate(14) scale(1.70 2.16)">{@render marmalade(jam)}</g>{/if}
  {@render cheese(mozz,melt)}
{/snippet}
{#snippet brownChicken()}
  {@const heat=ease(p,.08,.23)}
  {@const shift=ease(p,.17,.255)-ease(p,.49,.56)}
  {@const sx=65-158*(1-shift)}
  {@const sy=86}
  {@const px=mix(146,196,shift)}
  {@const py=mix(120,130,shift)}
  {@const sz=mix(1,.70,shift)}
  {@const move=4*part(p,.255,.50)}
  {@const turnTime=4*part(p,.65,.85)}
  <g transform="translate({px} {py}) scale({sz}) translate(-146 -120)">{@render skillet(ease(p,.033,.128),.9*heat,1-.76*ease(move,0,4))}</g>
  {#if shift>0}<g class="raw-board" transform="translate({sx} {sy}) scale(.46) translate(-160 -117)" opacity={shift}>{@render board()}</g>{/if}
  {#each panSpots as s,i (s)}
    {@const f=part(move-i)}
    {@const carry=ease(f,.18,.79)}
    {@const tf=part(turnTime-i)}
    {@const turn=ease(tf,.18,.73)}
    {@const x=mix(sx+.46*(boardSpots[i][0]-160),px+sz*(s[0]-146),carry)}
    {@const y=mix(sy+.46*(boardSpots[i][1]-117),py+sz*(s[1]-120),carry)-27*arc(carry)-12*arc(turn)}
    <g transform="translate({x} {y}) rotate({-8*arc(carry)}) scale({mix(.32,panZoom[0]*sz,carry)} {mix(.32,panZoom[1]*sz,carry)*(2*turn-1)})" opacity={Math.max(shift,carry)}>
      {@render breast(.13*heat*carry+.87*ease(turn,.43,.58),1)}
    </g>
    {#if (f>0 && f<1)||(tf>0 && tf<1)}
      {@const phase=f<1?f:tf}
      {@const grip=ease(phase,.02,.18)-ease(phase,.78,.94)}
      <g transform="translate({x-4} {y-20*(1-grip)}) rotate(-10) scale(.65)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>
    {/if}
  {/each}
  {@render oilBottle(.32*part(p,0,.175))}
  {#if p>.52}<g opacity={ease(p,.52,.57)}>{@render timer('5–6 min',p<.65?part(p,.53,.65):.74*part(p,.85,.97))}</g>{/if}
  {#if move>0}<g transform="translate(135 103)">{@render steam(p,.42*part(move,1,4))}</g>{/if}
{/snippet}
{#snippet finishChicken()}
  {@const top=step===17}
  {@const onionRun=top?4*part(p,.04,.47):4}
  {@const cheeseRun=top?4*part(p,.49,.96):4}
  {@const melt=top?0:ease(p,.28,.66)}
  {@const lidDown=top?0:ease(p,.025,.23)-ease(p,.67,.835)}
  {@render skillet(1,.9,.24)}
  {#if top && onionRun<4}
    {@const size=1-onionRun/4}
    <g transform="translate(65 61) scale(.43 .48)" opacity={1-ease(onionRun,3.8,4)}>{@render bowl()}<g transform="scale(2 1.4)">{@render marmalade(Math.sqrt(size))}</g></g>
  {/if}
  {#each panSpots as s,i (s)}
    {@const f=part(onionRun-i)}
    {@const q=part(cheeseRun-i)}
    {@const spread=ease(f,.64,.83)}
    <g transform="translate({s[0]} {s[1]}) scale({panZoom[0]} {panZoom[1]})">{@render topped(spread,ease(q,.29,.88),melt)}</g>
  {/each}
  {#if top && onionRun>0 && onionRun<4}
    {@const k=Math.floor(onionRun)}
    {@const f=onionRun-k}
    {@const carry=ease(f,.17,.62)-ease(f,.82,.99)}
    {@const x=mix(65,panSpots[k][0]-3,carry)}
    {@const y=mix(58,panSpots[k][1]-3,carry)-22*arc(carry)}
    <g transform="translate({x} {y}) rotate({-22*ease(f,.62,.80)}) scale(.72)" opacity={ease(f,.00,.10)-ease(f,.87,.99)}>{@render spoon()}<g transform="translate(0 -3)">{@render marmalade(.58*(1-ease(f,.62,.81)))}</g></g>
  {/if}
  {#if top && cheeseRun>0 && cheeseRun<4}
    {@const k=Math.floor(cheeseRun)}
    {@const f=cheeseRun-k}
    {@const x=panSpots[k][0]}
    {@const y=panSpots[k][1]}
    {@const a=35*ease(f,.08,.3)}
    <g transform="translate({x-6} {y-48}) rotate({a}) scale(.36 .39) translate(-68 0)" opacity={ease(f,.00,.1)-ease(f,.86,.99)}>{@render bowl()}
      {#each cheeseBits as b (b.i)}{#if b.i>=ease(f,.19,.72)*cheeseBits.length}<g transform="translate({46*b.x} {6*b.y}) rotate({b.angle})">{@render shred(b.i)}</g>{/if}{/each}
    </g>
    {#each cheeseBits as b (b.i)}
      {@const at=.17+b.i*.026}
      {@const drop=part(f,at,at+.18)}
      {#if drop>0 && drop<1}<g transform="translate({x+mix(-6,18*b.x-1,drop)} {mix(y-48,y-2-5*b.y,drop*drop)}) rotate({b.angle+30*(1-drop)}) scale(.54)">{@render shred(b.i)}</g>{/if}
    {/each}
  {/if}
  {#if !top}
    {@render cover(1-lidDown,lidDown*ease(p,.19,.58))}
    <g transform="translate(143 98)">{@render steam(p,(1-lidDown)*.53)}</g>
    <!-- Probe enters the thick lobe of the near-right fillet after lifting the lid. -->
    <g transform="translate(-7 -1)">{@render thermometer(.68+.32*part(p,.81,.97),'74°C')}</g>
  {:else}<g transform="translate(148 97)">{@render steam(p,.44)}</g>{/if}
{/snippet}

{#snippet serve()}
  {@const hero=ease(p,.845,.978)}
  {@const px=mix(228,160,hero)}
  {@const py=mix(134,127,hero)}
  {@const sz=mix(1.15,1.88,hero)}
  {@const meat=ease(p,.095,.257)}
  {@const veg=ease(p,.395,.543)}
  {@const side=ease(p,.688,.824)}
  {@const panX=82-179*ease(p,.254,.344)}
  {@const trayX=80-184*(1-ease(p,.27,.353))-184*ease(p,.539,.625)}
  {@const potX=79-180*(1-ease(p,.56,.64))-180*ease(p,.818,.90)}
  {@const serving=carrots.slice(0,6)}
  <g transform="translate({px} {py}) scale({sz} {sz*1.35})">{@render plate()}</g>
  {#if p<.35}<g transform="translate({panX} 107) scale(.60) translate(-146 -120)"><Skillet/>
    {#each panSpots.slice(0,3) as s (s)}<g transform="translate({s[0]} {s[1]}) scale(.54 .48)">{@render topped(1,1,1)}</g>{/each}
  </g>{/if}
  {#if p>.26 && p<.64}<g transform="translate({trayX} 105) scale(.55) translate(-160 -115)">{@render metalTray()}
    {#each carrots.slice(6) as c (c.i)}<g transform="translate({c.x} {c.y}) rotate({c.angle}) scale(.8)">{@render carrotSlice(1,1,1)}</g>{/each}
  </g>{/if}
  {#if p>.55 && p<.92}<g transform="translate({potX} 110) scale(.70) translate(-160 -112)"><SoupVessel fill="#9d805f"/><g transform="translate(168 111) scale(1.14 .64)">{@render mash()}</g></g>{/if}
  {@const mx=mix(panX+.6*(panSpots[3][0]-146),px-23*sz,meat)}
  {@const my=mix(107+.6*(panSpots[3][1]-120),py,meat)-24*arc(meat)}
  {#if p<.311}<g transform="translate({mx+15*(1-ease(p,.035,.092))+25*ease(p,.258,.309)} {my+2-15*(1-ease(p,.035,.092))-16*ease(p,.258,.309)}) scale(.61)" opacity={ease(p,.018,.055)-ease(p,.269,.31)}>{@render spatula()}</g>{/if}
  <g transform="translate({mx} {my}) rotate({-12*meat}) scale({mix(.324,.55*sz,meat)} {mix(.288,.57*sz,meat)})">{@render topped(1,1,1)}</g>
  {#if p>.27}
    {@const scoop=ease(p,.356,.398)}
    {@const settle=ease(p,.529,.573)}
    {@const x=mix(trayX-6,px+25*sz,veg)}
    {@const y=mix(91,py-10*sz,veg)-28*arc(veg)}
    {#if p>.334 && p<.598}<g transform="translate({x+16*ease(p,.551,.595)} {y+1-16*(1-scoop)-18*ease(p,.551,.595)}) rotate({-10*settle}) scale(.8)" opacity={ease(p,.334,.36)-ease(p,.56,.598)}>{@render slotted()}</g>{/if}
    {#each serving as c,k (c.i)}
      {@const dx=mix((c.x-160)*.55+6,mix((k%3-1)*8,(k%3-1)*13*sz,settle),scoop)}
      {@const dy=mix((c.y-87)*.55,mix((Math.floor(k/3)-.5)*5,(Math.floor(k/3)-.5)*7*sz,settle),scoop)}
      <g transform="translate({x+dx} {y+dy}) rotate({c.angle-6}) scale({mix(.44,.48*sz,veg)})">{@render carrotSlice(1,1,1)}</g>
    {/each}
  {/if}
  {#if p>.56}
    {@const x=mix(potX-11,px+23*sz,side)}
    {@const y=mix(110,py+10*sz,side)-30*arc(side)}
    {#if p>.64 && p<.87}<g transform="translate({x+20*ease(p,.823,.866)} {y+1-15*(1-ease(p,.64,.687))-18*ease(p,.823,.866)}) scale(.90)" opacity={ease(p,.64,.663)-ease(p,.83,.87)}>{@render spoon()}</g>{/if}
    <g transform="translate({x} {y}) scale({mix(.57,.48*sz,side)} {mix(.45,.50*sz,side)})">{@render mash()}</g>
  {/if}
{/snippet}
{#if step===15}{@render season()}{:else if step===16}{@render brownChicken()}{:else if step===17 || step===18}{@render finishChicken()}{:else if step===20}{@render serve()}{/if}
<style>.raw-board :global([fill='#dfb889']) {fill:#dfa198} .raw-board :global([fill='#a6774e']) {fill:#a16360}</style>
