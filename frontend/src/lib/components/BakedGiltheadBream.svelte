<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import Prep from './BakedGiltheadBreamPrep.svelte';
  import { bream, fishDefs, fishScale, fishX, rows, rosemary, workBoard, paperTray } from './BakedGiltheadBreamFood.svelte';
  import { part, ease, mix } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { bowl } from './KitchenWok.svelte';
  import { spoon } from './StuffedPepperFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { tornLeaf, lemonSqueeze } from './TarbesSaladFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const herbStarts=[82,131,181,228];
  const leaves=[[-40,-14,-13],[-24,-22,35],[-13,-11,12],[-32,-7,-43]];
  const fries=[[8,-12,-30],[20,-17,9],[29,-10,18],[41,-10,-14],[17,-6,-12],[31,-3,26]];
</script>

{#snippet transferToPaper()}
  {@const setup=ease(p,.02,.22)}
  {@const bs=mix(1,.40,setup)}
  {@const exit=ease(p,.87,.99)}
  {@const bx=mix(160,86,setup)-170*exit}
  {@const by=mix(121,28,setup)-43*exit}
  {@const time=part(p,.235,.89)*2}
  <g transform="translate({bx} {by}) scale({bs}) translate(-160 -121)">{@render workBoard()}</g>
  <g transform="translate({319*(1-setup)} 0)">{@render paperTray()}</g>
  {#each rows as row,i (row)}
    {@const f=time-i}
    {@const go=ease(f,.17,.77)}
    {@const grip=ease(f,.01,.16)-ease(f,.77,.94)}
    {@const x=mix(bx+(fishX-160)*bs,fishX,go)}
    {@const y=mix(by+(row-121)*bs,row,go)-9*Math.sin(Math.PI*go)}
    {@const size=fishScale*mix(bs,1,go)}
    <g transform="translate({x} {y}) rotate({-5*Math.sin(Math.PI*go)}) scale({size})">{@render bream(id,{oil:1,oilInside:1})}</g>
    {#if f>0 && f<1}<g transform="translate({x+size*5+12*(1-grip)} {y-2-3*(1-grip)}) rotate({58-26*go}) scale(.65)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>{/if}
  {/each}
{/snippet}

{#snippet herbs()}
  {@const time=4*part(p,.025,.92)}
  {@const leave=ease(p,.92,1)}
  {@render paperTray()}
  <g transform="translate(156 {38-70*leave}) scale(1.54 .70)">{@render plate()}</g>
  {#each herbStarts as x,k (x)}
    {#if time<=k}<g transform="translate({x} {36+2*(k%2)}) rotate({-13+19*(k%2)}) scale(.63)">{@render rosemary()}</g>{/if}
  {/each}
  {#each rows as y,i (y)}
    {@const inside=time-2*i}
    {@const outside=inside-1}
    {#snippet carried(f:number,inner:boolean)}
      {@const k=i*2+(inner?0:1)}
      {@const go=ease(f,.13,.8)}
      {@const fromX=(herbStarts[k]-fishX)/fishScale}
      {@const fromY=(36+2*(k%2)-y)/fishScale}
      {@const x=mix(fromX,inner?-13:-5,go)}
      {@const sy=mix(fromY,inner?21:-3,go)-18*Math.sin(Math.PI*go)}
      {@const size=mix(.63/fishScale,inner?.84:.96,go)}
      {@const grip=ease(f,0,.13)-ease(f,.80,.98)}
      <g transform="translate({x} {sy}) rotate({mix(-13+19*(k%2),inner?3:-8,go)})">
        <g transform="scale({size} {inner?mix(.63/fishScale,.4,go):size})">{@render rosemary()}</g>
        <g transform="scale({size}) translate(-21 {1-12*(1-grip)}) rotate(19) scale(.64)" opacity={Math.min(1,grip*5)}>{@render tongs(1-grip)}</g>
      </g>
    {/snippet}
    {#snippet stuffing()}{#if inside>0 && inside<1}{@render carried(inside,true)}{/if}{/snippet}
    <g transform="translate({fishX} {y}) scale({fishScale})">
      {@render bream(id,{oil:1,oilInside:1,inner:inside>=1,outer:outside>=1,open:ease(inside,.26,.56)-ease(inside,.82,1)},stuffing)}
      {#if outside>0 && outside<1}{@render carried(outside,false)}{/if}
    </g>
  {/each}
{/snippet}

{#snippet drizzle()}
  {@const time=2*part(p,.035,.94)}
  {@const i=Math.min(1,Math.floor(time))}
  {@const f=time-i}
  {@const scoop=ease(f,.04,.16)}
  {@const go=ease(f,.17,.43)}
  {@const pouring=ease(f,.44,.77)}
  {@const tip=ease(f,.409,.48)-ease(f,.77,.86)}
  {@const back=ease(f,.80,1)}
  {@const sx=mix(mix(68,fishX+fishScale*(-49+89*pouring)+11,go),68,back)}
  {@const sy=mix(mix(43-14*(1-scoop),rows[i]-44,go)-20*Math.sin(go*Math.PI),29,back)-12*Math.sin(back*Math.PI)}
  {@const amount=scoop*(1-pouring)}
  {@const stream=ease(f,.422,.455)-ease(f,.754,.79)}
  {@const endY=rows[i]+fishScale*(-11+5*pouring-12*Math.sin(pouring*Math.PI))}
  {@render paperTray()}
  {#each rows as y,j (y)}<g transform="translate({fishX} {y}) scale({fishScale})">
    {@render bream(id,{oil:1,oilInside:1,inner:true,outer:true,juice:ease(time-j,.44,.77)})}
  </g>{/each}
  <g transform="translate(68 43) scale(.84)">{@render bowl('#e8d272',1-.5*i-.5*scoop)}</g>
  {@render lemonSqueeze(0,27,42,42,.61)}
  {#if stream>0}
    {@const liquid=`M${sx-11} ${sy+4} Q${sx-13} ${sy+15} ${sx-11} ${mix(sy+4,endY,ease(f,.422,.445))}`}
    <path d={liquid} fill="none" stroke="#c49f3b" stroke-width={3.1*stream}/><path d={liquid} fill="none" stroke="#ffedaa" stroke-width={1.7*stream}/>
  {/if}
  <g transform="translate({sx+25*ease(p,.94,1)} {sy}) rotate({40-35*tip}) scale(.80)" opacity={1-ease(p,.94,1)}>
    {@render spoon()}
    {#if amount>0}<ellipse cx={-3*tip} cy="-.5" rx={13*Math.sqrt(amount)} ry={5*amount} transform="rotate(-17)" fill="#f2dd83" stroke="#c6a755" stroke-width="1"/>{/if}
  </g>
{/snippet}

{#snippet cookedFish(r:number)}
  {@render bream(id,{oil:1,oilInside:1,inner:true,outer:true,juice:1,roast:r})}
{/snippet}
{#snippet trayWithBream(roast:number)}
  {@render paperTray()}
  {#each rows as y (y)}
    <ellipse cx={fishX} cy={y+6} rx="78" ry="17" fill="#b07939" stroke="none" opacity={.28*roast}/>
    <g transform="translate({fishX} {y}) scale({fishScale})">{@render cookedFish(roast)}</g>
  {/each}
{/snippet}
{#snippet bake()}
  {@const insert=ease(p,.035,.23)}
  {@const close=ease(p,.23,.365)}
  {@const roast=ease(p,.37,.73)}
  {@const open=ease(p,.73,.85)}
  {@const take=ease(p,.85,.98)}
  {@const inside=insert-take}
  <KitchenOven setting="200°C" timing="≈30 min" heat={1} door={1-close+open}>
    <g transform="translate(160 {mix(150,105,inside)}) scale({mix(.86,.64,inside)} {mix(.61,.285,inside)}) translate(-160 -121)">
      {@render trayWithBream(roast)}
    </g>
    {#if open>0}<g opacity={open*.85}>{@render steam(141,mix(97,135,take),p)}{@render steam(183,mix(96,136,take),p+.2)}</g>{/if}
  </KitchenOven>
{/snippet}

{#snippet sides()}
  {#each leaves as [x,y,a],j (x)}<g transform="translate({x} {y}) rotate({a}) scale(.81)">{@render tornLeaf(j)}</g>{/each}
  {#each fries as [x,y,a],j (x)}
    <g transform="translate({x} {y}) rotate({a})" stroke-width="1.1" stroke="#aa7e36">
      <path d="M-2.8 -11 l3.6 -2.3 2.7 1.8 .8 22.2 -3.1 2.5 -4.1 -1.6Z" fill={j%2?'#e7b54e':'#f1c763'}/>
      <path d="M-2.8 -11 l3.8 1.3 2.5 -1.8 M1 -9.7 l.8 21.3" fill="none" stroke="#ffdf8a"/>
    </g>
  {/each}
{/snippet}
{#snippet serve()}
  {@const setup=ease(p,.02,.24)}
  {@const time=2*part(p,.26,.89)}
  {@const away=ease(p,.89,.995)}
  {@const by=mix(117,46,setup)-110*away}
  {@const bs=mix(.96,.54,setup)}
  <g transform="translate(160 {by}) scale({bs}) translate(-160 -121)">
    {@render paperTray()}
    {#each rows as y (y)}<ellipse cx={fishX} cy={y+6} rx="75" ry="15" fill="#b07939" stroke="none" opacity=".28"/>{/each}
  </g>
  {#each [81,239] as x (x)}
    <g transform="translate({x} {141+105*(1-setup)-18*away})">
      <g transform="scale(1.12 1.65)">{@render plate()}</g>{@render sides()}
    </g>
  {/each}
  {#each rows as row,i (row)}
    {@const f=time-i}
    {@const under=ease(f,.02,.21)-ease(f,.78,.96)}
    {@const go=ease(f,.23,.76)}
    {@const scale=mix(bs*fishScale,.67,go)}
    {@const x=mix(160+(fishX-160)*bs,i===0?81:239,go)}
    {@const y=mix(by+(row-121)*bs,151-18*away,go)-18*Math.sin(go*Math.PI)}
    {#if f>0 && f<1}<g transform="translate({x+16*(1-under)} {y+5+12*(1-under)}) rotate({46-38*go}) scale(.65)" opacity={Math.min(1,5*under)}>{@render spatula()}</g>{/if}
    <g transform="translate({x} {y}) rotate({-6*Math.sin(Math.PI*go)}) scale({scale})">{@render cookedFish(1)}</g>
    {#if go===1}<g opacity=".57">{@render steam(x+4,y-15,p+.3*i)}</g>{/if}
  {/each}
{/snippet}

<g stroke="#48534c" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {@render fishDefs(id)}
  {#if step===1}<KitchenOven setting="200°C" heat={ease(p,.04,.94)}/>
  {:else if step>=2 && step<=4}<Prep {step} progress={p} {id}/>
  {:else if step===5}{@render transferToPaper()}
  {:else if step===6}{@render herbs()}
  {:else if step===7}{@render drizzle()}
  {:else if step===8}{@render bake()}
  {:else if step===9}{@render serve()}
  {/if}
</g>
