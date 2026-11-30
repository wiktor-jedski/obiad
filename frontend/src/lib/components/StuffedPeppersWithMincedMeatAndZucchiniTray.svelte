<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import Skillet from './Skillet.svelte';
  import { spoon } from './StuffedPepperFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { peppers, shell, cap, filling, linedTray, cheeseStrand } from './StuffedPeppersWithMincedMeatAndZucchiniFood.svelte';

  let {step,progress:p}: {step:number;progress:number} = $props();
  // y is the base of each pepper, independent of which way its opening faces.
  const size=.59, cx=160, cy=125;
  const snug=(i:number)=> i%2 ? -10 : 10;
  const plateX=(i:number)=> 103+37*(i%4);
  const plateY=(i:number)=> i<4?39:55;
  const panX=(i:number)=>105+27*(i%4);
  const panY=(i:number)=>i<4?114:130;
  const clock=$derived(part(p,.025,.975)*8);
  const idx=$derived(Math.min(7,Math.floor(clock)));
  const f=$derived(clock-idx);
  const destX=$derived(cx+peppers[idx].x+snug(idx));
  const destY=$derived(cy+peppers[idx].y-24);
</script>

{#snippet body(i: number,x: number,y: number,turn: number, roast: number,load=0,cheese=0,melt=0)}
  <g transform="translate({x} {y-12.1}) rotate({(1-turn)*180}) scale({size}) translate(0 -20)">
    {@render shell(i,roast,load,cheese,melt,turn>.45)}
  </g>
{/snippet}

{#snippet top(i:number,x:number,y:number,scale:number,roast:number,angle=0)}
  <g transform="translate({x} {y}) rotate({angle}) scale({scale})">{@render cap(i,roast)}</g>
{/snippet}

{#snippet capPlate()}
  <g transform="translate(160 49) scale(1.05 .82)">{@render plate()}</g>
{/snippet}

{#snippet potholders(grip: number)}
  {#if grip>0}
    {#each [-1,1] as side (side)}
      <g transform="translate({side*(118+9*(1-grip))} 12) scale({side} 1) rotate(-12)" opacity={grip}>
        <path d="M12 -10 q4 -10 8 -6 q3 4 -6 9" fill="none" stroke="#925647" stroke-width="3" />
        <path d="M-9 -12 q10 -3 21 0 q5 1 5 6 l1 22 q-2 5 -7 5 l-19 -3 q-4 -1 -4 -6 l1 -18 q0 -4 2 -6Z" fill="#bc7863" stroke="#704c41" />
        <path d="M-8 -3 l17 19 m-10 -25 15 16 m-22 2 14 -16 m-5 23 13 -15" fill="none" stroke="#e2ac89" stroke-width="1.7" />
      </g>
    {/each}
  {/if}
{/snippet}

{#snippet insideTray(roast:number, stuffed:boolean,melt=0,omitLast=false)}
  {@render linedTray()}
  {#each peppers as v (v.i)}
    {#if !omitLast || v.i!==7}
      {@const x = v.x+(stuffed?snug(v.i):0)}
      {@render body(v.i,x,v.y,Number(stuffed),roast,Number(stuffed),Number(stuffed),melt)}
      {#if stuffed}{@render top(v.i,x,v.y-26.9,size,roast)}{/if}
    {/if}
  {/each}
  {#if !stuffed}
    {#each peppers as v (v.i)}{@render top(v.i,v.lidX,40,.46,roast,4*(v.i%3-1))}{/each}
  {/if}
{/snippet}

{#if step===4}
  <g transform="translate({cx} {cy})">{@render linedTray()}</g>
  {#each peppers as v (v.i)}
    {@const f = v.i<6 ? 1 : part(p,(v.i-6)*.47,(v.i-6)*.47+.5)}
    {@const fly = ease(f,.035,.56)}
    {@const placeCap = ease(f,.57,.97)}
    {@const startX = 61+(v.i-6)*98}
    {@const x = mix(startX,cx+v.x,fly)}
    {@const y = mix(62,cy+v.y,fly)-27*Math.sin(fly*Math.PI)}
    {@render body(v.i,x,y,1-fly,0)}
    {@render top(v.i,mix(startX+33,cx+v.lidX,placeCap),mix(62,cy+40,placeCap)-27*Math.sin(placeCap*Math.PI),.46,0,4*(v.i%3-1))}
    {#if fly>0 && fly<1}<g transform="translate({x} {y-11}) scale(.6)">{@render tongs(.2)}</g>{/if}
    {#if placeCap>0 && placeCap<1}<g transform="translate({mix(startX+33,cx+v.lidX,placeCap)} {mix(62,cy+40,placeCap)-27*Math.sin(placeCap*Math.PI)-4}) scale(.55)">{@render tongs(.04)}</g>{/if}
  {/each}
{:else if step===5}
  {@const slide=ease(p,.025,.31)}
  {@const door=1-ease(p,.31,.47)}
  <KitchenOven heat={1} setting="180°C" {door}>
    <g transform="translate(160 {mix(148,106,slide)}) scale({mix(.86,.64,slide)} {mix(.79,.34,slide)})">
      {@render insideTray(ease(p,.47,.97),false)}{@render potholders(1-ease(p,.27,.33))}
    </g>
  </KitchenOven>
  {#if p>.38}<g transform="translate(-13 0)" opacity={ease(p,.38,.48)}>{@render timer('30 min',part(p,.47,.97))}</g>{/if}
{:else if step===15}
  {@const door=ease(p,0,.18)}
  {@const slide=ease(p,.17,.4)}
  {@const clock=part(p,.4,.99)*8}
  {#if p<.18}
    <KitchenOven heat={1} setting="180°C" {door}>
      <g transform="translate(160 106) scale(.64 .34)">{@render insideTray(1,false)}{@render potholders(ease(p,.13,.18))}</g>
    </KitchenOven>
  {:else}
    {#if slide<1}<g transform="translate(0 {-47*slide})" opacity={1-slide}><KitchenOven heat={1} setting="180°C" door={1} /></g>{/if}
    <g opacity={slide}>{@render capPlate()}</g>
    <g transform="translate(160 {mix(106,cy,slide)}) scale({mix(.64,1,slide)} {mix(.34,1,slide)})">
      {@render linedTray()}
      {#each peppers as v (v.i)}{@render body(v.i,v.x,v.y,0,1)}{/each}
      {#each peppers as v (v.i)}
        {@const phase=part(clock,v.i,v.i+1)}
        {@const fly=ease(phase,.1,.76)}
        {@const x=mix(v.lidX,plateX(v.i)-160,fly)}
        {@const y=mix(40,plateY(v.i)-cy,fly)-24*Math.sin(fly*Math.PI)}
        {@render top(v.i,x,y,.46,1,4*(v.i%3-1))}
        {#if phase>0 && phase<1}<g transform="translate({x} {y-3-18*(1-ease(phase,0,.1))-22*ease(phase,.76,.98)}) scale(.58)">{@render tongs(.1+1-ease(phase,0,.1)+ease(phase,.76,.99))}</g>{/if}
      {/each}
      {@render potholders(1-ease(p,.4,.45))}
    </g>
  {/if}
{:else if step>=16 && step<=19}
  {#if step===16 || step===19}
    {@render capPlate()}
    {#each peppers as v (v.i)}
      {#if step===16 || clock<=v.i}{@render top(v.i,plateX(v.i),plateY(v.i),.46,1,4*(v.i%3-1))}{/if}
    {/each}
  {:else if step===17}
    <g transform="translate(68 45) scale(.39) translate(-146 -120)"><Skillet metalHandle />
      {#each peppers as v (v.i)}
        {@const remaining=1-ease(clock,v.i+.02,v.i+.17)}
        {#if remaining>0}<g transform="translate({panX(v.i)} {panY(v.i)}) scale({.91*Math.sqrt(remaining)} {.91*remaining})">{@render filling()}</g>{/if}
      {/each}
    </g>
    <g transform="translate(68 37) scale(.48)" opacity={.6*(1-ease(clock,7,7.17))}>{@render steam(0,0,p)}</g>
  {/if}
  <g transform="translate({cx} {cy})">{@render linedTray()}</g>
  {#each peppers as v (v.i)}
    {@const phase=part(clock,v.i,v.i+1)}
    {@const turn=step===16 ? ease(phase,.12,.82) : 1}
    {@const x=cx+v.x+snug(v.i)*turn}
    {@const y=cy+v.y-(step===16?20*Math.sin(turn*Math.PI):0)}
    {@const load=step===17 ? ease(phase,.5,.75) : Number(step>17)}
    {@const cheese=step===18 ? ease(phase,.31,.86) : Number(step>18)}
    {@render body(v.i,x,y,turn,1,load,cheese)}
    {#if step===16 && phase>0 && phase<1}<g transform="translate({x} {y-12-19*(1-ease(phase,0,.13))-24*ease(phase,.82,1)}) scale(.71)">{@render tongs(.36+.67*(1-ease(phase,.01,.12))+.6*ease(phase,.82,.99))}</g>{/if}
    {#if step===19 && clock>v.i}
      {@const fly=ease(phase,.06,.78)}
      {@const tx=mix(plateX(v.i),x,fly)}
      {@const ty=mix(plateY(v.i),y-27,fly)-27*Math.sin(Math.PI*fly)}
      {@render top(v.i,tx,ty,mix(.46,size,fly),1,(1-fly)*4*(v.i%3-1))}
      {#if phase<1}<g transform="translate({tx} {ty-4-16*(1-ease(phase,0,.07))-21*ease(phase,.79,1)}) scale(.59)">{@render tongs(.04+ease(phase,.79,.99))}</g>{/if}
    {/if}
  {/each}
  {#if step===17}
    {@const next=Math.min(7,idx+1)}
    {@const travel=ease(f,.16,.51)-ease(f,.76,.99)}
    {@const back=ease(f,.76,.99)}
    {@const load=ease(f,.02,.17)-ease(f,.5,.76)}
    {@const sx=mix(68+.39*(mix(panX(idx),panX(next),back)-146),destX,travel)}
    {@const sy=mix(45+.39*(mix(panY(idx),panY(next),back)-120),destY-6,travel)-23*Math.sin(travel*Math.PI)}
    <g transform="translate({sx} {sy}) rotate({35*ease(f,.51,.71)-35*ease(f,.74,.98)}) scale(.56)" opacity={1-ease(p,.966,.998)}>
      {@render spoon()}
      {#if load>0}<g transform="translate(0 -2) scale({.7*Math.sqrt(load)} {.85*load})">{@render filling()}</g>{/if}
    </g>
  {:else if step===18}
    {@const next=peppers[Math.min(7,idx+1)]}
    {@const move=ease(f,.84,1)}
    {@const x=mix(destX,cx+next.x+snug(next.i),move)}
    {@const y=mix(destY,cy+next.y-24,move)}
    <g transform="translate({x-14} {y-38}) rotate({26+12*Math.sin(f*Math.PI)}) scale(.43 .39)" opacity={1-ease(p,.956,1)}>
      {@render bowl()}
      {#each peppers as v (v.i)}{#if v.i+.77>clock}<g transform="translate({(v.i%4-1.5)*12} {-4+7*Math.floor(v.i/4)}) scale(1.26)">{@render cheeseStrand()}</g>{/if}{/each}
    </g>
    {#each [0,1,2,3,4,5] as j (j)}
      {@const fall=part(f,.03+.09*j,.32+.1*j)}
      {#if fall>0 && fall<1}<g transform="translate({destX+mix(10,((j*7)%23)-11,fall)} {destY-30+27*fall*fall}) rotate({20+j*31*fall}) scale(.59)">{@render cheeseStrand()}</g>{/if}
    {/each}
  {/if}
{:else if step===20}
  {@const insert=ease(p,.015,.19)}
  {@const open=1-ease(p,.2,.3)+ease(p,.51,.62)}
  {@const melt=ease(p,.3,.53)}
  {@const exit=ease(p,.62,.78)}
  {@const sx=mix(.88,.64,insert)-.04*exit}
  {@const sy=mix(.75,.34,insert)+.22*exit}
  {@const tx=160-63*exit}
  {@const ty=mix(150,106,insert)-22*exit}
  {#if p<.62}
    <KitchenOven heat={1} setting="180°C" door={open}>
      <g transform="translate({tx} {ty}) scale({sx} {sy})">
        {@render insideTray(1,true,melt)}{@render potholders(1-ease(p,.17,.22)+ease(p,.57,.62))}
      </g>
    </KitchenOven>
    {#if p>.21}<g transform="translate(-13 0)" opacity={ease(p,.21,.3)-ease(p,.52,.62)}>{@render timer('10 min',part(p,.29,.53))}</g>{/if}
  {:else}
    {#if exit<1}<g opacity={1-exit}><KitchenOven heat={1} setting="180°C" door={1} /></g>{/if}
    <g transform="translate({tx} {ty}) scale({sx} {sy})">{@render insideTray(1,true,1,true)}{@render potholders(1-ease(p,.77,.81))}</g>
    <g transform="translate(195 159) scale({.87*exit} {.9*exit})">{@render plate()}</g>
    {@const serve=ease(p,.77,.91)}
    {@const liftLid=ease(p,.91,.995)}
    {@const x=mix(tx+68*sx,180,serve)}
    {@const y=mix(ty+(18-24)*sy,103,serve)-29*Math.sin(Math.PI*serve)}
    {@const xs=mix(size*sx,1.28,serve)}
    {@const ys=mix(size*sy,1.28,serve)}
    {#if p>.748 && p<.93}<g transform="translate({x+2} {y+39*ys+12*(1-ease(p,.748,.78))+19*ease(p,.906,.93)}) rotate(19) scale({.48+.38*serve})" opacity={ease(p,.748,.77)-ease(p,.907,.93)}>{@render spoon()}</g>{/if}
    <g transform="translate({x} {y}) scale({xs} {ys})">{@render shell(7,1,1,1,1)}</g>
    <g transform="translate({x+59*liftLid} {y-4*ys+46*liftLid-24*Math.sin(liftLid*Math.PI)}) rotate({22*liftLid}) scale({xs} {ys})">{@render cap(7,1)}</g>
    {#if liftLid>0 && liftLid<1}<g transform="translate({x+59*liftLid} {y-7*ys+46*liftLid-24*Math.sin(liftLid*Math.PI)}) scale(.74)">{@render tongs(.12)}</g>{/if}
    {#if serve>.64}<g opacity={ease(serve,.64,1)}>{@render steam(x,y-15,p)}</g>{/if}
  {/if}
{/if}
