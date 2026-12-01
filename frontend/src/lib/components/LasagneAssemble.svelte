<svelte:options namespace="svg" />
<script lang="ts">
  import Layers from './LasagneLayers.svelte';
  import Tin,{pieces,tornCheese,topY,parmesan} from './LasagneTin.svelte';
  import {ivory,portion,wedge} from './LasagneFood.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import BalloonWhisk from './BalloonWhisk.svelte';
  import Leftovers from './BreadOmeletteLeftovers.svelte';
  import {cream as dollop} from './CheeseBurekFood.svelte';
  import {grated} from './FrenchOnionSoupFood.svelte';
  import {plate,steam,cloth} from './PierogiFood.svelte';
  import {tongs} from './KatsuCoating.svelte';
  import {foodDefs,leafBit} from './MediterraneanPastaSaladFood.svelte';
  import {bowl,spoon,part,mix,ease} from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cx=160,cy=137;
  const torn=$derived(6*part(p,.035,.94));
  const shake=$derived(part(p,.14,.87));
  const cheeseX=(t:number)=>mix(75,247,t);
  const leaves=[[-27,-10],[-14,-9],[2,-16],[11,-11],[25,-7],[9,-4],[-6,-6],[-20,-13]];
</script>

{#snippet creamBowl(smooth:number,amount=1,water=0,stir=0)}
  {@render bowl()}
  {#if amount>0}
    <g transform="translate(0 {3*(1-amount)}) scale({Math.sqrt(amount)})">
      <ellipse rx={52+10*smooth} ry={10+2.7*smooth} fill={ivory} stroke="#cfbea1" stroke-width="1.05"/>
      {#each [-29,1,29] as x,i (x)}
        <g transform="translate({x+3*Math.sin(stir*12+i)} {i%2?-4:1}) scale({.88-.36*smooth} {.88-.66*smooth})" opacity={1-smooth}>{@render dollop()}</g>
      {/each}
      {#if water>0}<path d="M-48 -3q12 -6 22 -2q9 2 6 6q-8 7 -21 3q-12 -1 -7 -7Z" fill="#bcd6cd" stroke="#cfdcd2" stroke-width="1.2" opacity={water*(1-smooth)}/>{/if}
      <path d="M-44 -.5q14 -6 29 -3t28 .7 M-9 5q19 1 36 -4" stroke="#fffdf1" fill="none" stroke-width="2.3" opacity={smooth}/>
    </g>
  {/if}
{/snippet}

{#snippet whiskSauce()}
  {@const doses=2*part(p,.015,.43)}
  {@const index=Math.min(1,Math.floor(doses))}
  {@const f=doses-index}
  {@const tip=ease(f,.15,.28)-ease(f,.78,.95)}
  {@const empty=ease(f,.27,.68)}
  {@const smooth=ease(p,.50,.92)}
  {@const stir=part(p,.45,.93)}
  {@const a=stir*Math.PI*7}
  <g transform="translate(156 123) scale(1.37 1.17)">{@render creamBowl(smooth,1,(index+empty)/2,stir)}</g>
  {#if doses<2}
    {@const arrival=ease(f,.02,.17)-ease(f,.78,1)}
    <g transform="translate({126+14*(1-arrival)} {75-15*(1-arrival)}) rotate({-44*tip}) scale(.89)" opacity={1-ease(p,.394,.43)}>
      {@render spoon()}<ellipse rx={12*(1-empty)} ry={4.5*(1-empty)} transform="rotate(-20)" fill="#acd1d3" stroke="#8fbbbe" stroke-width=".8"/>
    </g>
    {#if f>.23 && f<.77}<path d="M117 79 Q115 95 118 {mix(82,123,ease(f,.23,.33))}" stroke="#b3d8d8" stroke-width={3.5*(ease(f,.23,.33)-ease(f,.67,.77))} fill="none"/>{/if}
  {/if}
  {#if p>.40 && p<.99}
    {@const reach=ease(p,.40,.48)-ease(p,.92,.99)}
    <g transform="translate({156+47*Math.cos(a)} {122+9*Math.sin(a)-32*(1-reach)}) rotate({21+13*Math.cos(a)}) scale(1.05)" opacity={reach}><BalloonWhisk/></g>
  {/if}
{/snippet}

{#snippet pourCream()}
  {@const arrive=ease(p,.02,.19)}
  {@const tip=ease(p,.12,.27)-ease(p,.76,.93)}
  {@const flow=ease(p,.24,.31)-ease(p,.76,.84)}
  {@const laid=ease(p,.30,.83)}
  {@const x=105+106*laid}
  {@const y=76-20*(1-arrive)-25*ease(p,.83,.97)}
  <g transform="translate({cx} {cy})"><Tin cream={laid} cheese={0} parm={0}/></g>
  {#if flow>0}<path d="M{x} {y}Q{x+3} {y+13} {x} {mix(y,cy+topY,ease(p,.24,.30))}" stroke="#cbbc9e" stroke-width={9.8*flow} fill="none"/><path d="M{x} {y}Q{x+3} {y+13} {x} {mix(y,cy+topY,ease(p,.24,.30))}" stroke={ivory} stroke-width={7.8*flow} fill="none"/>{/if}
  {#if p<.98}<g transform="translate({x} {y}) rotate({49*tip}) scale(.65) translate(-71 0)" opacity={1-ease(p,.83,.98)}>{@render creamBowl(1,1-laid)}</g>{/if}
{/snippet}

{#snippet mozzarella()}
  <g transform="translate({cx} {cy})"><Tin cheese={Math.floor(torn)} parm={0}/></g>
  <!-- The torn-out region is absent from the source as soon as the jaws pull it away. -->
  {#each pieces as q (q.i)}
    {@const t=part(torn-q.i)}
    {@const pull=ease(t,.17,.39)}
    {@const fly=ease(t,.38,.86)}
    {@const fromX=146+q.sx*.96}
    {@const fromY=61+q.sy*.88}
    {@const x=mix(fromX+(q.i%3-1)*12*pull,cx+q.x,fly)}
    {@const y=mix(fromY-9*pull,cy+topY+q.y,fly)-13*Math.sin(fly*Math.PI)}
    {#if t<1}
      <g style:--tear-edge={pull} transform="translate({x} {y}) rotate({(q.i*27-39)*fly}) scale({mix(.96,.89,fly)} {mix(.88,.68,fly)})">{@render tornCheese(id+'-flying',q.i)}</g>
      {#if t>.17 && t<.36}<path d="M{fromX} {fromY+2}Q{fromX+3} {fromY-3} {x} {y}" stroke="#e9e4ca" fill="none" stroke-width={2.2*(1-ease(t,.19,.36))}/>{/if}
      {#if t>0 && t<1}
        {@const grasp=ease(t,.02,.16)-ease(t,.86,.98)}
        <g transform="translate({x} {y-2-15*(1-grasp)}) rotate({q.i%2?12:-9}) scale(.55)" opacity={grasp}>{@render tongs(1-grasp)}</g>
      {/if}
    {/if}
  {/each}
{/snippet}

{#snippet grateCheese()}
  {@const work=4*shake}
  {@const pass=Math.min(3,Math.floor(work))}
  {@const f=work-pass}
  {@const down=ease(f,.025,.78)}
  {@const stroke=down-ease(f,.79,1)}
  {@const length=54*(1-(pass+down)/4)}
  {@const reach=ease(p,.015,.14)}
  {@const away=ease(p,.88,.99)}
  {@const gx=cheeseX(shake)}
  <g transform="translate({cx} {cy})"><Tin parm={shake}/></g>
  {#if away<1}<g transform="translate({gx+19*away} {94-6*away}) scale(.67) translate(-166 -143)" opacity={1-away}>
    <BoxGrater/>
    {#if length>.01}<g transform="translate({178-15*stroke-length-16*(1-reach)} {67+52*stroke-8*(1-reach)})">
      <clipPath id="{id}-wedge"><rect x="-1" y="-21" width={length+1} height="40"/></clipPath>
      <g clip-path="url(#{id}-wedge)">{@render wedge()}</g>
    </g>{/if}
  </g>{/if}
  {#each parmesan as s (s.i)}
    {@const end=.10+.85*((s.i%16)/16)+.025*Math.floor(s.i/16)}
    {@const fall=part(shake,end-.085,end)}
    {#if fall>0 && fall<1}<g transform="translate({mix(cheeseX(end-.085),cx+s.x,fall)} {mix(93,cy+topY+s.y,fall*fall)}) rotate({mix(76,s.a,fall)}) scale(.89 .83)">{@render grated(s.i)}</g>{/if}
  {/each}
{/snippet}

{#snippet baking()}
  {@const slide=ease(p,.035,.27)-ease(p,.79,.97)}
  {@const open=1-ease(p,.27,.38)+ease(p,.69,.79)}
  {@const gold=ease(p,.40,.69)}
  {@const bubble=ease(p,.52,.70)}
  <KitchenOven heat={1} door={open} setting="200°C" timing="25–30 min">
    <g transform="translate(160 {mix(147,101,slide)}) scale({mix(.98,.74,slide)} {mix(.82,.48,slide)})"><Tin bake={gold} bubbling={bubble} time={p}/></g>
  </KitchenOven>
{/snippet}

{#snippet rest()}
  {@const lower=ease(p,.02,.27)}
  {@const settle=ease(p,.23,.95)}
  <g transform="translate(156 140) scale(2.07 .91)">{@render cloth()}</g>
  <g transform="translate(160 {mix(98,126,lower)}) scale(.97 .89)"><Tin bake={1} bubbling={1-settle} time={p}/></g>
  {#each [111,185] as x,i (x)}<g transform="translate({x} {mix(73,95,lower)}) scale({1-.26*settle})">{@render steam(p+i*.19,1-.94*settle)}</g>{/each}
{/snippet}

{#snippet garnish()}
  {@const work=4*part(p,.03,.95)}
  {@render foodDefs(id)}
  <g transform="translate(160 157) scale(1.66 1.10)">{@render plate()}</g>
  <g transform="translate(157 128) scale(1.9 1.43)">{@render portion()}</g>
  {#each [0,1,2,3] as j (j)}
    {@const t=part(work-j)}
    {@const reach=ease(t,.04,.22)}
    {@const tug=ease(t,.22,.46)}
    {@const release=ease(t,.47,.86)}
    {#each [-1,1] as side,k (side)}
      {@const i=j*2+k}
      {@const cx0=99+9*j}
      {@const cy0=55-j*3}
      {@const x=mix(cx0+side*(8.1+10*tug)+27*reach,157+1.9*leaves[i][0],release)}
      {@const y=mix(cy0-8*reach-5*tug,128+1.43*leaves[i][1],release*release)}
      <g transform="translate({x} {y}) rotate({release*(i*43-67)}) scale({mix(.90,.64,release)} {mix(.9,.53,release)})">{@render leafBit(id,k)}</g>
      {#if t>0 && t<.53}
        {@const grasp=ease(t,0,.12)-ease(t,.45,.53)}
        <g transform="translate({x+side*2} {y-3-10*(1-grasp)}) scale({side*.43} .43)" opacity={grasp}>{@render tongs(1-grasp)}</g>
      {/if}
    {/each}
  {/each}
{/snippet}

{#if step>=15 && step<=17}<Layers {step} progress={p}/>
{:else if step===18}{@render whiskSauce()}
{:else if step===19}{@render pourCream()}
{:else if step===20}{@render mozzarella()}
{:else if step===21}{@render grateCheese()}
{:else if step===22}{@render baking()}
{:else if step===23}{@render rest()}
{:else if step===24}{@render garnish()}
{:else if step===25}
  <!-- This recipe gives only the two-hour storage limit. -->
  <clipPath id="{id}-limit"><path d="M0 0H320V200H0V101H138V81H0Z"/></clipPath>
  <g clip-path="url(#{id}-limit)"><Leftovers step={6} progress={p}>{#snippet leftovers()}<g transform="translate(0 -3) scale(1.03 .81)">{@render portion()}</g>{/snippet}</Leftovers></g>
{/if}
