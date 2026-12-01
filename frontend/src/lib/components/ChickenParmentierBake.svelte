<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import { spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { roastingPan } from './BakedChickenDrumsticksWithPotatoesFood.svelte';
  import { vessel } from './BeefPumpkinStewFood.svelte';
  import { mash, steam } from './PierogiFood.svelte';
  import { cheese, ribbon } from './KaspressknodelCheeseDumplingsFood.svelte';
  import { ragout, additions, piece, stew, type Kind } from './ChickenParmentierFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const inside='M63 83 Q64 81 68 81 H244 Q247 81 248 84 L266 135 Q268 138 263 138 H52 Q48 138 50 135Z';
  const bands=[0,1,2], zones=[92,157,221];
  const kinds:Kind[]=['chicken','tomato','parsley','olive','chicken','carrot','shallot','chicken','celery'];
  const garnish=Array.from({length:54},(_,i)=>({i,kind:kinds[(i+Math.floor(i/9)*4)%kinds.length],x:67+(i%9)*22+Math.sin(i*9)*6,y:87+Math.floor(i/9)*8.8+Math.cos(i*13)*2,a:(i*29%80)-40}));
  const chips=Array.from({length:72},(_,i)=>({i,b:Math.floor(i/12),x:68+Math.floor(i/12)*34+((i%3)-1)*8+(i%4)*2,y:87+(i%12)*4.3,a:(i*47)%110-55}));
  const scale=.94, cx=160, cy=125;
  const px=(x:number)=>cx+(x-158)*scale;
  const py=(y:number)=>cy+(y-111)*scale;
</script>

<defs>
  <clipPath id="{id}-dish"><path d={inside} /></clipPath>
  <clipPath id="{id}-block"><rect x="-34" y="-24" width={69*(1-ease(p,.08,.91))} height="50" /></clipPath>
</defs>

{#snippet filling(t:number)}
  <clipPath id="{id}-deposits">
    {#each zones as x,i (x)}
      {@const amount=ease(t-i,.61,.89)}
      <ellipse cx={x} cy="110" rx={67*amount} ry={45*amount} />
    {/each}
  </clipPath>
  <g clip-path="url(#{id}-deposits)">
    <path d={inside} fill={stew} stroke="#853e2c" stroke-width="1.7" />
    {#each garnish as s (s.i)}<g transform="translate({s.x} {s.y}) rotate({s.a}) scale(.70)">{@render piece(s.kind)}</g>{/each}
  </g>
{/snippet}
{#snippet topping(load:number, spread:number, golden:number)}
  <clipPath id="{id}-spread">
    {#each bands as row (row)}
      {@const covered=part(spread-row,.02,.94)}
      <rect x={row===1?273-232*covered:41} y={79+row*19} width={232*covered} height={row===2?24:21} />
    {/each}
  </clipPath>
  {#each zones as x,i (x)}
    {@const deposit=ease(load-i,.62,.86)}
    {#if deposit>0 && spread<3}<g transform="translate({x} 111) scale({.96*deposit} {1.03*deposit})">{@render mash()}</g>{/if}
  {/each}
  <g clip-path="url(#{id}-spread)">
    <path d={inside} fill={`hsl(${45-11*golden} ${76-6*golden}% ${82-22*golden}%)`} stroke="#ba945b" stroke-width="1.35" />
    {#each bands as r (r)}
      {#each [0,1,2,3,4,5,6] as col (col)}
        <g transform="translate({51+31*col+(r%2?7:0)} {93+18*r+2.6*Math.sin(col)}) rotate({col%2?-6:4})">
          <path d="M0 1q8 -7 18 -5l6 -.5" stroke={`hsl(${45-17*golden} 62% ${70-28*golden}%)`} fill="none" stroke-width="3.2" />
          <path d="M1 -1q8 -6 15 -5" fill="none" stroke={golden>.55?'#f8d08a':'#fff0c1'} stroke-width="2.3" />
        </g>
      {/each}
    {/each}
    {#if golden>0}
      {#each chips.filter(c=>c.i%3===0) as c (c.i)}<path d="M-6 1q2 -2 5 -2q3 -2 6 -1l2 1q-5 3 -8 3Z" transform="translate({c.x} {c.y}) rotate({c.a*.58})" fill={c.i%2?'#a96735':'#c37b37'} opacity={golden*.89} stroke="none" />{/each}
    {/if}
  </g>
{/snippet}
{#snippet strands(amount:number,golden=0)}
  {#each chips as c (c.i)}
    {@const hit=c.b+.14+.039*(c.i%12)}
    {@const fall=part(amount,hit,hit+.22)}
    {#if fall>0}<g transform="translate({mix(72+34*c.b+(c.i%3-1)*3,c.x,fall)} {mix(78,c.y,fall*fall)}) rotate({c.a+22*(1-fall)}) scale(.77 .67)" opacity={1-golden}>{@render ribbon(30+c.i)}</g>{/if}
  {/each}
{/snippet}
{#snippet baker(fill:number,load:number,spread:number,grated:number,golden=0)}
  {@render roastingPan(0)}
  <g clip-path="url(#{id}-dish)">
    {@render filling(fill)}
    {#if load>0 || spread>0}{@render topping(load,spread,golden)}{/if}
    {#if grated>=6}{@render strands(grated,golden)}{/if}
  </g>
{/snippet}

{#if step===19}
  {@const time=3*part(p,.035,.83)}
  {@const n=Math.min(2,Math.floor(time))}
  {@const f=time-n}
  {@const closer=ease(p,.84,.99)}
  {@const bx=mix(211,cx,closer)}
  {@const by=mix(143,cy,closer)}
  {@const size=mix(.75,scale,closer)}
  {@const full=1-time/3}
  <g transform="translate({81-130*closer} {79-32*closer}) scale(.56)" opacity={1-closer}>
    {@render vessel(0)}{@render ragout(full,1)}
    {#each additions as s (s.i)}{#if s.i<Math.ceil(full*additions.length)}<g transform="translate({73*s.x*Math.sqrt(full)} {15*s.y*Math.sqrt(full)}) rotate({s.angle}) scale(.9)">{@render piece(s.kind)}</g>{/if}{/each}
  </g>
  <g transform="translate({bx} {by}) scale({size}) translate(-158 -111)">{@render baker(time,0,0,0)}</g>
  {#if p<.85}
    {@const carry=ease(f,.15,.57)}
    {@const empty=ease(f,.57,.79)}
    {@const back=ease(f,.80,1)}
    {@const sx=mix(82,211+.75*(zones[n]-158),carry*(1-back))}
    {@const sy=mix(78,141,carry*(1-back))-32*Math.sin(Math.PI*carry)-17*Math.sin(Math.PI*back)}
    <g transform="translate({sx} {sy-16*(1-ease(f,.01,.15))}) rotate({-14+29*empty}) scale(1.13)" opacity={1-ease(p,.82,.85)}>
      {@render spoon()}
      <g transform="scale({(1-empty)*ease(f,.06,.17)})"><ellipse cy="-2" rx="13" ry="6" fill={stew} stroke="#83432d" stroke-width="1"/><g transform="translate(-3 -2) scale(.43)">{@render piece('chicken')}</g><g transform="translate(6 -3) scale(.42)">{@render piece('olive')}</g></g>
    </g>
  {/if}
{:else if step===20}
  {@const load=3*part(p,.025,.47)}
  {@const n=Math.min(2,Math.floor(load))}
  {@const f=load-n}
  {@const spread=3*part(p,.49,.95)}
  {@const row=Math.min(2,Math.floor(spread))}
  {@const sweep=part(spread-row,.02,.94)}
  <g transform="translate({cx} {cy}) scale({scale}) translate(-158 -111)">{@render baker(3,load,spread,0)}</g>
  {#if p<.5}
    {@const away=ease(p,.44,.49)}
    <g transform="translate({71-53*away} {54-36*away}) scale(.62)" opacity={1-away}>
      {@render bowl()}{#if load<3}<g transform="scale({1.59*Math.sqrt(1-load/3)} {.96*Math.sqrt(1-load/3)})">{@render mash()}</g>{/if}
    </g>
    {@const carry=ease(f,.15,.58)}
    {@const empty=ease(f,.6,.81)}
    {@const back=ease(f,.82,1)}
    <g transform="translate({mix(72,px(zones[n]),carry*(1-back))} {mix(52,cy-2,carry*(1-back))-19*Math.sin(Math.PI*carry)-16*Math.sin(Math.PI*back)}) rotate({-11+34*empty})" opacity={1-away}>
      {@render spoon()}<g transform="scale({.44*ease(f,.02,.13)*(1-empty)} {.43*ease(f,.02,.13)*(1-empty)})">{@render mash()}</g>
    </g>
  {/if}
  {#if p>=.47 && p<.99}
    {@const reach=ease(p,.47,.49)-ease(p,.95,.99)}
    <g transform="translate({px(mix(55,258,row===1?1-sweep:sweep))} {py(89+19*row)-20*(1-reach)}) rotate({row===1?20:-8})" opacity={reach}>{@render spoon()}</g>
  {/if}
{:else if step===21}
  {@const clock=6*part(p,.035,.92)}
  {@const batch=Math.min(5,Math.floor(clock))}
  {@const f=clock-batch}
  {@const stroke=ease(f,.06,.60)-ease(f,.67,.91)}
  {@const x=72+34*(batch+(batch<5?ease(f,.76,1):0))}
  {@const leave=ease(p,.92,.99)}
  {@const edge=-34+69*(1-ease(p,.08,.91))}
  <g transform="translate({cx} {cy}) scale({scale}) translate(-158 -111)">
    {@render baker(3,3,3,0)}{@render strands(clock)}
    <g transform="translate({x+29*leave} {79-39*leave}) scale(.57) translate(-162 -150)" opacity={1-leave}>
      <BoxGrater />
      {#if p<.91}<g transform="translate({173-17*stroke} {54+74*stroke}) rotate(-15) translate({-edge} 0)"><g clip-path="url(#{id}-block)">{@render cheese()}</g></g>{/if}
    </g>
  </g>
{:else if step===22}
  {@const insert=ease(p,.13,.29)}
  {@const open=ease(p,0,.12)-ease(p,.30,.40)+ease(p,.75,.83)}
  {@const baked=ease(p,.41,.76)}
  {@const out=ease(p,.84,.98)}
  {@const front=1-insert+out}
  {@const x=160-36*(1-insert)}
  {@const y=104+45*front}
  {@const size=.47+.34*front}
  {#snippet dish()}
    <g transform="translate({x} {y}) scale({size}) translate(-158 -111)">{@render baker(3,3,3,6,baked)}
      {#if baked>.72}<g transform="translate(151 86)">{@render steam(p,baked)}</g>{/if}
    </g>
  {/snippet}
  <KitchenOven heat={1} setting="180°C" door={open} timing="30–35 min">
    {#if open>=.99 || (insert>.99 && out===0)}{@render dish()}{/if}
  </KitchenOven>
  {#if open<.99 && insert<=.99}{@render dish()}{/if}
{/if}
