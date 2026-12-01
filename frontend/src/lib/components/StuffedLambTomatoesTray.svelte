<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import Skillet from './Skillet.svelte';
  import { spoon } from './StuffedPepperFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { steam, oilBottle, thermometer } from './ChickenCouscousTools.svelte';
  import { pourWater } from './MejadraKitchen.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { timer } from './PadThai.svelte';
  import { crustyBread } from './CarbonadaCriollaFood.svelte';
  import { rocket } from './PotatoSaladFood.svelte';
  import { shell, lid, filling, bakingTray, trayful, nests, size, boardXs } from './StuffedLambTomatoesFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const clock=$derived(4*part(p,.035,.965));
  const index=$derived(Math.min(3,Math.floor(clock)));
  const f=$derived(clock-index);
  const dest=$derived(nests[index]);
  const capX=(i:number)=>92+i*46;
  const capY=(i:number)=>44+2*(i%2);
  const panBits=[[-44,-4],[-14,6],[15,-7],[43,4]];
</script>

{#snippet gripper(x:number,y:number,t:number,wide=false)}
  <g transform="translate({x} {y-16*(1-ease(t,0,.12))-19*ease(t,.85,1)}) rotate({29*(1-ease(y,50,82))}) scale({wide?.83:.63})" opacity={ease(t,0,.08)-ease(t,.90,1)}>{@render tongs((wide?1.5:.2)+1.2*(1-ease(t,.04,.16))+1.1*ease(t,.82,1))}</g>
{/snippet}
{#snippet capPlate()}
  <g transform="translate(160 47) scale(1.12 .61)">{@render plate()}</g>
{/snippet}
{#snippet baking(t:number,extra=false)}
  {@const slide=ease(t,.08,.28)-ease(t,.76,.93)}
  {@const door=1-ease(t,.29,.43)+ease(t,.65,.76)}
  {@const roast=extra ? 1 : ease(t,.37,.73)}
  {@const transform=`translate(${mix(158,160,slide)} ${mix(142,115,slide)}) scale(${mix(1,.70,slide)} ${mix(1,.48,slide)}) translate(-158 -142)`}
  <g opacity={ease(t,0,.12)-ease(t,.86,.995)}>
    <KitchenOven setting="180°C" timing={extra?undefined:'35 min'} heat={1} {door}>
      {#if door<.999}<g {transform}>{@render trayful(roast,1-.67*roast,.85)}</g>{/if}
    </KitchenOven>
  </g>
  {#if door>=.999}<g {transform}>{@render trayful(roast,1-.67*roast,.85)}</g>{/if}
  {#if !extra && t>.29 && t<.76}<g transform="translate(-12 0)" opacity={ease(t,.29,.39)-ease(t,.67,.76)}>{@render timer('35 min',part(t,.4,.65))}</g>{/if}
{/snippet}
{#snippet probeCheck(t:number,again:boolean)}
  {@const lift=ease(t,.01,.23)-(again?0:ease(t,.79,.99))}
  {@const test=ease(t,.24,.46)-(again?0:ease(t,.71,.83))}
  {@const measure=.678+test*.24}
  {@const x=nests[3][0]}
  {@const y=nests[3][1]}
  {@render trayful(1,.33,.85,3)}
  <g transform="translate({x} {y}) scale({size})">{@render shell(0,1,1,.85)}</g>
  <g transform="translate({x+41*lift} {y+18*lift-22*Math.sin(Math.PI*lift)}) rotate({25*lift}) scale({size})">{@render lid(1,.85)}</g>
  {#if lift>0 && lift<1}<g transform="translate({x+41*lift} {y+18*lift-22*Math.sin(Math.PI*lift)-5}) scale(.57)">{@render tongs(.22)}</g>{/if}
  <!-- The filling hides the length of probe inserted below the opening. -->
  <clipPath id="{id}-surface"><rect x="0" y="0" width="320" height={y+1}/></clipPath>
  <g clip-path="url(#{id}-surface)"><g transform="translate({x-8} {y+13}) scale(.91) translate(-171 -134)">{@render thermometer(measure,again?'71°C':'68°C')}</g></g>
{/snippet}

{#if step===6}
  <g transform="translate(0 -61) scale(1 .88)">{@render board()}</g>
  {@render bakingTray()}
  {#each nests as [x,y],j (x)}
    {@const phase=part(clock-j)}
    {@const move=ease(phase,.15,.82)}
    {@const sx=mix(boardXs[j],x,move)}
    {@const sy=mix(39,y,move)-17*Math.sin(Math.PI*move)}
    <g transform="translate({sx} {sy}) scale({mix(.65,size,move)})">{@render shell(0,0,0,0,1)}</g>
    {#if phase>0 && phase<1}{@render gripper(sx,sy+10,phase,true)}{/if}
  {/each}
{:else if step===15}
  <g transform="translate(66 45) scale(.47) translate(-146 -120)"><Skillet metalHandle />
    {#each panBits as [x,y],j (x)}
      {@const take=ease(clock-j,.04,.21)}
      {#if take<1}<g transform="translate({146+x} {120+y}) scale({1.08*(1-take)})">{@render filling()}</g>{/if}
    {/each}
  </g>
  {@render bakingTray()}
  {#each nests as [x,y],j (x)}<g transform="translate({x} {y}) scale({size})">{@render shell(0,ease(clock-j,.50,.76),0,0,1)}</g>{/each}
  {@const next=Math.min(3,index+1)}
  {@const scoop=ease(f,.04,.21)-ease(f,.51,.76)}
  {@const travel=ease(f,.2,.53)-ease(f,.77,1)}
  {@const back=ease(f,.77,1)}
  {@const sourceX=66+.47*mix(panBits[index][0],panBits[next][0],back)}
  {@const sourceY=45+.47*mix(panBits[index][1],panBits[next][1],back)}
  {@const sx=mix(sourceX,dest[0],travel)}
  {@const sy=mix(sourceY,dest[1]-3,travel)-25*Math.sin(Math.PI*travel)}
  <g transform="translate({sx} {sy}) rotate({12+28*(ease(f,.50,.70)-ease(f,.74,.96))}) scale(.70)" opacity={1-ease(p,.94,.985)}>
    {@render spoon()}{#if scoop>0}<g transform="translate(0 -2) scale({.59*scoop} {.79*scoop})">{@render filling()}</g>{/if}
  </g>
{:else if step===16}
  {@render capPlate()}
  {#each nests as _,j (j)}{#if clock<=j}<g transform="translate({capX(j)} {capY(j)}) scale(.63)">{@render lid()}</g>{/if}{/each}
  {@render bakingTray()}
  {#each nests as [x,y],j (x)}
    <g transform="translate({x} {y}) scale({size})">{@render shell(0,1)}</g>
    {#if clock>j}
      {@const phase=part(clock-j)}
      {@const move=ease(phase,.12,.83)}
      {@const sx=mix(capX(j),x,move)}
      {@const sy=mix(capY(j),y,move)-18*Math.sin(Math.PI*move)}
      <g transform="translate({sx} {sy}) scale({mix(.63,size,move)})">{@render lid()}</g>
      {#if phase<1}{@render gripper(sx,sy-4,phase)}{/if}
    {/if}
  {/each}
{:else if step===17}
  {@render bakingTray()}
  {#each nests as [x,y],j (x)}
    {@const gloss=ease(clock-j,.11,.73)}
    <g transform="translate({x} {y}) scale({size})">{@render shell(0,1,0,gloss)}{@render lid(0,gloss)}</g>
  {/each}
  {@const move=ease(f,.72,1)}
  {@const next=nests[Math.min(index+1,3)]}
  {@const sx=mix(dest[0]-10+20*ease(f,.07,.70),next[0]-10,move)}
  {@const sy=mix(dest[1]-5,next[1]-5,move)}
  {@const bottlePhase=.14*ease(f,.025,.17)-.14*ease(f,.58,.72)}
  <g transform="translate({sx} {sy}) scale(.77) translate(-159 -120)" opacity={1-ease(p,.935,.985)}>{@render oilBottle(bottlePhase)}</g>
{:else if step===18}
  {@render trayful(0,ease(p,.23,.74),1)}
  {@render pourWater(p,161,139,.48)}
{:else if step===19}
  {@render baking(p)}
{:else if step===20}
  {#if p<.35}{@render probeCheck(part(p,0,.35),false)}{:else if p<.66}{@render baking(part(p,.35,.66),true)}{:else}{@render probeCheck(part(p,.66,1),true)}{/if}
{:else if step===21}
  <!-- A hot portion goes straight to the dinner plate; a second cools on its own shallow dish before chilling. -->
  {@const serve=ease(p,.055,.40)}
  {@const uncover=ease(p,.39,.55)}
  {@const portion=ease(p,.44,.60)}
  {@const chill=ease(p,.71,.96)}
  <g transform="translate(86 0) scale(.64)">{@render fridge()}</g>
  <g transform="translate(86 48) scale(.47) translate(-158 -139)">
    {@render bakingTray(.33)}
    {#each nests.slice(0,2) as [x,y] (x)}<g transform="translate({x} {y}) scale({size})">{@render shell(0,1,1,.85)}{@render lid(1,.85)}</g>{/each}
  </g>
  <g transform="translate(158 148) scale(1.51 1.49)">{@render plate()}</g>
  <g transform="translate(89 144)">
    {#each [[-14,2,-33],[0,-9,24],[13,1,-29],[-1,8,7]] as [x,y,a] (x)}<g transform="translate({x} {y}) rotate({a}) scale(.73)">{@render rocket()}</g>{/each}
    {#each [[-14,-1],[9,9]] as [x,y] (x)}<g transform="translate({x} {y}) rotate(-13)"><ellipse rx="7.8" ry="4.7" fill="#dbe8ad" stroke="#679852" stroke-width="2"/><path d="M-3 -1 l1 -.3 m2 2 1 -.4" stroke="#bbcb83" stroke-width="1.4"/></g>{/each}
  </g>
  <g transform="translate(222 139) rotate(-13) scale(.94)">{@render crustyBread()}</g>
  {@const tx=mix(86+.47*(88-158),150,serve)}
  {@const ty=mix(48+.47*(132-139),109,serve)-26*Math.sin(Math.PI*serve)}
  {@const ts=mix(.47*size,1.08,serve)}
  {#if serve>0 && serve<1}<g transform="translate({tx} {ty+39*ts}) rotate(55) scale(.6)">{@render spoon()}</g>{/if}
  <g transform="translate({tx} {ty}) scale({ts})">{@render shell(0,1,1,.85)}</g>
  <g transform="translate({tx+38*uncover} {ty+39*uncover-18*Math.sin(Math.PI*uncover)}) rotate({21*uncover}) scale({ts})">{@render lid(1,.85)}</g>
  {#if uncover>0 && uncover<1}<g transform="translate({tx+38*uncover} {ty+39*uncover-18*Math.sin(Math.PI*uncover)-5}) scale(.56)">{@render tongs(.25)}</g>{/if}
  {#if serve>.75}<g opacity={.63*ease(serve,.75,1)}>{@render steam(tx,ty-10,p)}</g>{/if}
  {@const cx=mix(mix(86+.47*(216-158),153,portion),224,chill)}
  {@const cy=mix(mix(48+.47*(132-139),69,portion),69,chill)-13*Math.sin(Math.PI*portion)-5*Math.sin(Math.PI*chill)}
  {@const cs=mix(.47*size,.44,portion)-.055*chill}
  <g transform="translate({mix(153,224,chill)} {mix(88,86,chill)-5*Math.sin(Math.PI*chill)}) scale({.40-.075*chill} .32)">{@render plate()}</g>
  <g transform="translate({cx} {cy}) scale({cs})">{@render shell(0,1,1,.85)}{@render lid(1,.85)}</g>
  {#if portion>0 && portion<1}<g transform="translate({cx} {cy+15}) rotate(61) scale(.35)">{@render spoon()}</g>{/if}
  {#if p<.72}<g transform="translate({cx} {cy-5}) scale(.47)" opacity={.61*(1-ease(p,.48,.71))}>{@render steam(0,0,p)}</g>{/if}
{/if}
