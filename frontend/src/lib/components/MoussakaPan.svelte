<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { mince } from './CabbageRollFood.svelte';
  import { board, bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { steam } from './PierogiFood.svelte';
  import { paste } from './OssobucoFood.svelte';
  import { potatoCube } from './PaprikaCreamPorkStewFood.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { stirring, bubbles } from './ChiliConCarneFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { cuts, disc, eggBowl, topping } from './MoussakaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const meat=sites(65), tomatoes=sites(25), potatoes=sites(18), freckles=sites(37), pepper=sites(20);
  const clumps=[[102,113],[162,108],[128,130],[195,124]];
  const doses=[[131,111],[149,116],[158,108],[145,126]];
  const turn=$derived(step===10?part(p,.69,.955):Number(step>10));
  const join=$derived(ease(turn,.09,.86));
  const heat=$derived(step===4?.98:step===10?.73:0);
  const chop=$derived(step===4?4*part(p,.10,.69):4);
  const work=$derived(step===11?2*part(p,.13,.86):step>11?2:0);
  const tomatoLoad=$derived(step===10?part(p,.005,.235):1);
  const potatoLoad=$derived(step===10?part(p,.497,.707):1);
  const rack=$derived(ease(p,.08,.28)-ease(p,.768,.945));
  const golden=$derived(ease(p,.35,.714));
  function level(x:number,y:number){
    const at=y<0?.10+.69*(x+1)/2:1.04+.72*(1-x)/2;
    return ease(work,at,at+.18);
  }
  function settled(x:number,y:number){
    const flat=level(x,y);
    const hill=Math.max(0,1-x*x-y*y);
    return [146+x*mix(65,84,flat),120+y*mix(20,25,flat)-hill*13*(1-flat)];
  }
</script>

{#snippet beef()}
  {#each meat as s (s.i)}
    {@const group=s.i%4}
    {@const split=ease(chop,group+.26,group+.77)}
    {@const brown=step===4?ease(p,.14+.047*group,.52+.06*group):1}
    {@const finish=settled(s.x,s.y)}
    {@const curl=4.4*Math.sin(turn*Math.PI)*Math.cos(14*turn+s.i)}
    {@const x=mix(clumps[group][0]+12*s.x,mix(146+78*s.x,finish[0],join)+curl,split)}
    {@const y=mix(clumps[group][1]+6*s.y,mix(120+20*s.y,finish[1],join)+curl*.4,split)}
    <g transform="translate({x} {y}) rotate({s.angle*split}) scale({.94-.13*level(s.x,s.y)})">
      {@render mince(brown)}
      {#if brown<1}<path d="M-6 0q1 -3 4 -2l4 2q3 2 5 -1m-13 3q2 -2 5 0" fill="none" stroke="#f2aaa1" stroke-width="1.7" opacity={1-brown}/>{/if}
      {#if join>0}<path d="M-6 1q2 3 6 1q4 1 7 -2q0 4 -4 5q-5 2 -8 -1Z" fill="#9d4933" stroke="none" opacity={.8*join}/>{/if}
    </g>
  {/each}
{/snippet}

{#snippet vegetables(potato:boolean)}
  {@const load=potato?potatoLoad:tomatoLoad}
  {@const pieces=potato?potatoes:tomatoes}
  {@const lipX=potato?179:148}
  {#if step!==10 || load>0}
    {#if load<1}<g transform={tipPose(load,lipX,62,39,potato?60:71)} opacity={ease(load,0,.07)}>{#if potato}{@render colander()}{:else}{@render bowl()}{/if}</g>{/if}
    {#each pieces as s (s.i)}
      {@const nx=potato?-s.y:-s.x}
      {@const ny=potato?s.x:-s.y}
      {@const finish=settled(nx,ny)}
      {@const twist=Math.sin(Math.PI*turn)*Math.sin(14*turn+s.i)}
      <g transform={feedPose(load,lipX,62,39,s.x,s.y,s.i/(pieces.length-1),mix(lipX-4+24*s.x,finish[0],join)+twist*8,mix(120+8*s.y,finish[1],join)+twist*2.7)} opacity={step===10?ease(load,0,.07):1}>
        <g transform="rotate({s.angle*(1-.5*join)}) scale({(potato?.64:.84)-.14*join} {(potato?.64:.84)-.24*join-.10*level(nx,ny)})">
          {#if potato}{@render potatoCube(1)}{:else}{@render chunk('tomato',s.i)}{/if}
        </g>
      </g>
    {/each}
  {/if}
{/snippet}

{#snippet puree()}
  {#each doses as xy,i (xy)}
    {@const t=part(p,.207+.072*i,.279+.072*i)}
    {@const drop=ease(t,.34,.75)}
    {@const away=ease(t,.71,.99)}
    {#if t>0 && t<1}
      <g transform="translate({xy[0]+37*(1-ease(t,0,.28))+24*away} {64-19*away}) rotate({-36*ease(t,.15,.4)}) scale(.75)" opacity={1-away}>
        {@render spoon()}{#if drop===0}<g transform="scale(.60)">{@render paste()}</g>{/if}
      </g>
    {/if}
    {#if drop>0 && join<1}<g transform="translate({xy[0]+8*join} {mix(64,xy[1],drop*drop)}) scale({.45+.23*drop+.6*join} {.45+.13*drop-.32*join})" opacity={1-join}>{@render paste()}</g>{/if}
  {/each}
{/snippet}

{#snippet filling()}
  {#if join>0}
    <ellipse cx="146" cy={118+2*work/2} rx={Math.sqrt(join)*(74+9.4*work)} ry={Math.sqrt(join)*(22+3.4*work)} fill="#a84e33" stroke="#8c4933" stroke-width="1.2"/>
  {/if}
  {@render beef()}
  {#if step>=10}
    {@render vegetables(false)}
    {#if step===10}{@render puree()}{/if}
    {@render vegetables(true)}
  {/if}
{/snippet}

{#snippet toppingLayer(amount:number,left:number,right:number,depth:number,brown:number)}
  {#if amount>0}
    {@const rad=Math.sqrt(amount)}
    {@const cx=146+(right-left)*.5}
    {@const rx=(left+right)*.5}
    <g transform="translate({cx} {119-1.6*brown}) scale({rad})">
      <ellipse rx={rx} ry={depth} fill={brown?`hsl(${43-6*brown} ${72-7*brown}% ${85-21*brown}%)`:topping} stroke={brown>.5?'#b47c47':'#d7c493'} stroke-width={1.2+1.1*brown}/>
      <g transform="scale({rx/92} {depth/28})">
        <path d="M-70 -4Q-55 -13 -18 -14 M30 17Q48 16 63 10 M-26 8Q0 14 29 6" stroke="#fff4d1" stroke-width="2.3" fill="none" opacity={.9-.48*brown}/>
        {#each pepper as s (s.i)}
          <ellipse cx={74*s.x} cy={18*s.y} rx="1.25" ry=".82" fill="#70543c" stroke="none"/>
        {/each}
        {#if brown>0}
          {#each freckles as s (s.i)}
            {@const toast=ease(brown,.06+.32*(s.i%5)/4,.76+.24*(s.i%3)/2)}
            <g transform="translate({82*s.x} {22*s.y}) rotate({.28*s.angle}) scale({(.63+.18*(s.i%4))*toast})" opacity={toast}>
              <path d="M-6 0q0 -2 3 -2l3 -1.6 3.8 1.1 2.2 2.2L3 2l-4 1.2 -3.2 -.8Z" fill={s.i%3?'#c98646':'#ac6638'} stroke="none"/>
              <path d="M-4 -.9l2.2 -.6" stroke="#ecb563" stroke-width="1.25"/>
            </g>
          {/each}
        {/if}
      </g>
    </g>
  {/if}
{/snippet}

{#snippet layers()}
  {#each cuts as c,i (c.edge)}
    <g transform="translate({c.px} {c.py}) rotate({(i%3-1)*8}) scale({c.r*.079} {c.r*.059})">{@render disc(i)}</g>
  {/each}
{/snippet}

{#snippet arranging()}
  {@const time=cuts.length*part(p,.045,.915)}
  {@const clear=ease(p,.919,.998)}
  <g transform="translate({156+148*clear} {46-27*clear}) scale(.72 .49) translate(-158 -124)" opacity={1-clear}>
    {@render board()}
  </g>
  {#each cuts as c,i (c.edge)}
    {@const f=part(time-i)}
    {@const grab=ease(f,.01,.17)-ease(f,.77,.94)}
    {@const travel=ease(f,.19,.76)}
    {@const x=mix(156+(c.bx-158)*.72,c.px,travel)}
    {@const y=mix(46+(c.by-124)*.49,c.py,travel)-12*Math.sin(Math.PI*travel)}
    {#if grab>0}<g transform="translate({x+10+15*(1-grab)} {y+4-12*(1-grab)}) rotate(19) scale(.64)" opacity={grab}>{@render spatula()}</g>{/if}
    <g transform="translate({x} {y}) rotate({(i%3-1)*8*travel}) scale({mix(.72*c.r/18*1.08,c.r*.079,travel)} {mix(.49*c.r/18*.9,c.r*.059,travel)})">{@render disc(i)}</g>
  {/each}
{/snippet}

{#snippet finishedPan()}
  <Skillet metalHandle/>
  <ellipse cx="146" cy="120" rx="93" ry="29.2" fill="#944b35" stroke="#7c402d"/>
  {@render toppingLayer(1,91.6,91.6,27.7,golden)}
{/snippet}

{#if step===16}
  {@const door=1-ease(p,.285,.37)+ease(p,.677,.758)}
  {@const camera=ease(p,.01,.19)-ease(p,.846,.991)}
  {@const zoom=mix(.57,1,camera)}
  {@const ox=mix(214,160,camera)}
  {@const oy=mix(65,102,camera)}
  <g transform="translate({ox} {oy}) scale({zoom}) translate(-160 -102)">
    <KitchenOven heat={1} {door} setting="Grill · HIGH">
      {#if rack===1}<g transform="translate(149 101) scale(.58 .51) translate(-146 -120)">{@render finishedPan()}</g>{/if}
    </KitchenOven>
  </g>
  {#if rack<1}
    <g transform="translate({mix(145,ox-11*zoom,rack)} {mix(139,oy-zoom,rack)}) scale({mix(.93,.58*zoom,rack)} {mix(.93,.51*zoom,rack)}) translate(-146 -120)">{@render finishedPan()}
      {#if golden>0}<g transform="translate(145 93)">{@render steam(p,.55*(1-rack))}</g>{/if}
    </g>
  {/if}
{:else}
  {#if step===4 || step===10}{@render burner(146,169,heat)}{/if}
  <Skillet metalHandle/>
  <clipPath id="{id}-surface"><ellipse cx="146" cy="120" rx="94.5" ry="31"/></clipPath>
  <g clip-path={step>=13?'url(#'+id+'-surface)':undefined}>{@render filling()}</g>
  {#if step===4}
    {@const n=Math.min(3,Math.floor(chop))}
    {@const f=chop-n}
    {@const press=ease(f,.04,.32)-ease(f,.62,.82)}
    {@const cross=ease(f,.78,1)}
    {@const next=clumps[Math.min(3,n+1)]}
    {@const leave=ease(p,.69,.76)}
    {#if leave<1}<g opacity={1-leave}><WoodenSpoon x={mix(clumps[n][0],next[0],cross)+7*press} y={mix(clumps[n][1],next[1],cross)-27*(1-press)-19*leave} angle={16+15*press}/></g>{/if}
    <g opacity={ease(p,.10,.18)}>{@render clock(263,168,'5 min',part(p,.09,.765))}</g>
    {@render thermometer(.68+.32*part(p,.745,.972),'71°C')}
  {:else if step===10}
    {#if p>.614}<g opacity={ease(p,.614,.633)*(1-join)}>{@render seasoning(part(p,.614,.77),'pepper',139,122,39)}</g>{/if}
    {@render bubbles(p,.54*ease(p,.72,.92))}{@render stirring(turn)}
  {:else if step===11}
    {@const sec=Math.min(1,Math.floor(work))}
    {@const f=work-sec}
    {@const sweep=ease(f,.06,.86)}
    {@const turnAround=ease(f,.84,1)}
    {@const dip=ease(p,.035,.15)-ease(p,.866,.975)}
    <g transform="translate({sec?mix(211,82,sweep):mix(82,211,sweep)} {(sec?130:109+21*turnAround)-29*(1-dip)}) rotate({sec?-11:15}) scale(1.05)" opacity={1-ease(p,.865,.98)}>{@render spoon()}</g>
  {:else if step===13}{@render arranging()}
  {:else if step===14 || step===15}
    {@render layers()}
    {#if step===14}
      {@const tilt=ease(p,.045,.255)-ease(p,.75,.91)}
      {@const flow=ease(p,.234,.293)-ease(p,.721,.778)}
      {@const poured=ease(p,.273,.759)}
      {@const leave=ease(p,.78,.967)}
      {@const x=143+4*tilt-33*leave}
      {@const y=78-3*tilt-19*leave}
      {@render toppingLayer(poured,47,47,17,0)}
      {#if flow>0}<path d="M{x} {y}Q{x+3} {y+11} 146 {mix(y,119,ease(p,.233,.279))}" fill="none" stroke="#d5bb86" stroke-width={10*flow}/><path d="M{x} {y}Q{x+3} {y+11} 146 {mix(y,119,ease(p,.233,.279))}" fill="none" stroke={topping} stroke-width={7.8*flow}/>{/if}
      {#if leave<1}<g transform="translate({x} {y}) rotate({43*tilt}) scale(1.63) translate(-30 0)" opacity={1-leave}>{@render eggBowl(1-poured,1,true)}</g>{/if}
    {:else}
      {@const left=ease(p,.14,.325)}
      {@const right=ease(p,.42,.644)}
      {@const depth=ease(p,.66,.892)}
      {@const dip=ease(p,.035,.145)-ease(p,.893,.982)}
      {@const x=146-76*left+151*ease(p,.326,.644)-75*depth}
      {@const y=119-6*Math.sin(Math.PI*left)+7*Math.sin(Math.PI*right)+13*Math.sin(2*Math.PI*depth)}
      {@render toppingLayer(1,47+44.6*left,47+44.6*right,17+4.4*left+3.2*right+3.1*depth,0)}
      <g transform="translate({x} {y-31*(1-dip)}) rotate({12-24*Math.sin(Math.PI*right)})" opacity={1-ease(p,.89,.985)}>{@render spoon()}</g>
    {/if}
  {/if}
  {#if step===4 || step===10}<g transform="translate(153 92)">{@render steam(p,step===4?.57*ease(p,.25,.68):.23+.46*join)}</g>{/if}
{/if}
