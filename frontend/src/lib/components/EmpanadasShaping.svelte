<svelte:options namespace="svg" />

<script lang="ts">
  import { board, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { rounds, doughColor, flour, steam } from './PierogiFood.svelte';
  import { spoonful, filledPan } from './EmpanadasFilling.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import KitchenOven from './KitchenOven.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id=$props.id();
  const circle='M-31 0 A31 21 0 0 1 31 0 C30 17 18 27 0 27 C-17 27 -30 17 -31 0Z';
  const presses=[.12,.365,.635,.88].map(t=>{
    const a=t*Math.PI,x=-26.9*Math.cos(a),y=-18.7*Math.sin(a);
    return {x,y,angle:Math.atan2(x,-y)*180/Math.PI};
  });
  const strokes=rounds.flatMap((x,i)=>presses.map(s=>({...s,x:s.x+x,y:s.y+122,i})));
  const blisters=[[-16,-6,.82],[7,-10,1.14],[13,-3,.72],[-5,-16,.54],[0,-3,.49]];
  const bake=$derived(step===19?ease(p,.31,.627):0);
</script>

<defs>
  <linearGradient id="{id}-crust" x1=".2" y1="0" x2=".75" y2="1" gradientUnits="objectBoundingBox">
    <stop stop-color={`hsl(${41-6*bake} 74% ${89-19*bake}%)`} />
    <stop offset=".54" stop-color={`hsl(${39-7*bake} 71% ${84-25*bake}%)`} />
    <stop offset="1" stop-color={`hsl(${37-11*bake} 59% ${76-29*bake}%)`} />
  </linearGradient>
</defs>

{#snippet flap(y:number, fold:number)}
  <path d="M-31 0 C-30 {y*.63} -17 {y} 0 {y} C18 {y} 30 {y*.63} 31 0 Q17 {6*fold} 0 {5*fold} Q-17 {7*fold} -31 0Z" fill={y<0?'url(#'+id+'-crust)':doughColor} stroke={bake?'#9c673d':'#ac8960'} stroke-width="1.7" />
{/snippet}

{#snippet pastry(fold:number, stamps:number)}
  {@const y=27*Math.cos(fold*Math.PI)-4*Math.sin(fold*Math.PI)+3*fold-2*bake}
  <path d="M-31 0 A31 21 0 0 1 31 0 Q20 9 0 6 Q-17 10 -31 0Z" fill={doughColor} stroke="#aa8c68" />
  {#if y>0}{@render flap(y,fold)}{/if}
  {#if fold<.99}<g transform="translate(0 {-2-2*fold}) scale({.94-.08*fold} {.94-.2*fold})">{@render spoonful()}</g>{/if}
  {#if y<=0}{@render flap(y,fold)}{/if}
  {#if fold>.76}
    <g opacity={ease(fold,.76,1)}>
      <path d="M-29.7 -.6 A29.7 20.6 0 0 1 29.7 -.6" fill="none" stroke={bake?'#aa783e':'#c6a575'} stroke-width="1.3" />
      <path d="M-14 -7 Q-8 -13 1 -13" fill="none" stroke={bake?'#f8cb82':'#fff0cc'} stroke-width="2.1" />
      {#each presses as s,j (s)}
        {#if stamps>j}
          <g transform="translate({s.x} {s.y}) rotate({s.angle})" opacity={Math.min(1,stamps-j)}>
            {#each [-4.6,-1.7,1.45,4.35] as x (x)}<path d="M{x} -3.2 v4.6" stroke={bake?'#9a6332':'#aa875f'} stroke-width="1.35" />{/each}
          </g>
        {/if}
      {/each}
      {#if bake>0}<g opacity={bake}>
        {#each blisters as [x,yy,s] (x)}<path transform="translate({x} {yy}) scale({s})" d="M-2.7 .6 Q-3 -1.6 -.8 -2.2 Q1.7 -2.9 3.2 -.3 Q1.7 1.7 -2.7 .6Z" fill="#b57739" stroke="none" />{/each}
      </g>{/if}
    </g>
  {/if}
{/snippet}

{#snippet fillRounds()}
  {@const time=3*part(p,.02,.97)}
  {@const n=Math.min(2,Math.floor(time))}
  {@const f=time-n}
  {@const travel=ease(f,.16,.49)-ease(f,.72,1)}
  {@const tip=ease(f,.51,.69)-ease(f,.72,.90)}
  {@const unload=ease(f,.55,.69)}
  {@const sx=mix(59,rounds[n]+3,travel)}
  {@const sy=mix(61,106,travel)-23*Math.sin(travel*Math.PI)+5*tip}
  <g transform="translate(59 62) scale(.43) translate(-146 -120)">{@render filledPan(1-.2*(n+ease(f,.05,.17)))}</g>
  {#each rounds as x,i (x)}<g transform="translate({x} 122)">
    <path d={circle} fill={doughColor} />
    {#if i<n || (i===n && unload===1)}<g transform="translate(0 -2) scale(.94)">{@render spoonful()}</g>{/if}
  </g>{/each}
  <g transform="translate({sx} {sy}) rotate({-36*tip}) scale(.79)" opacity={1-ease(p,.975,1)}>{@render spoon()}</g>
  {#if f>.075 && unload<1}
    <g transform="translate({mix(sx,rounds[n],unload)} {mix(sy-4,120,unload*unload)}) scale({.94*ease(f,.075,.16)})">{@render spoonful()}</g>
  {/if}
{/snippet}

{#snippet seal()}
  {@const t=strokes.length*part(p,.018,.965)}
  {@const n=Math.min(strokes.length-1,Math.floor(t))}
  {@const f=t-n}
  {@const now=strokes[n]}
  {@const next=strokes[Math.min(n+1,strokes.length-1)]}
  {@const travel=ease(f,.70,1)}
  {@const down=ease(f,.07,.45)-ease(f,.54,.73)}
  {@const done=n+ease(f,.445,.55)}
  {#each rounds as x,i (x)}<g transform="translate({x} 122)">{@render pastry(1,Math.max(0,done-presses.length*i))}</g>{/each}
  {#if p<.99}
    <g transform="translate({mix(now.x,next.x,travel)} {mix(now.y,next.y,travel)-13*(1-down)-8*Math.sin(travel*Math.PI)-17*ease(p,.961,.99)}) rotate({mix(now.angle,next.angle,travel)-24}) scale(.79)" opacity={1-ease(p,.959,.99)}>
      {@render fork()}
    </g>
  {/if}
{/snippet}

{#snippet sheet()}
  {@render tray()}
  {#each rounds as x (x)}<g transform="translate({x} 121)">{@render pastry(1,presses.length)}</g>{/each}
{/snippet}

{#snippet baking()}
  {@const load=ease(p,.025,.202)}
  {@const close=ease(p,.201,.313)}
  {@const open=ease(p,.62,.718)}
  {@const out=ease(p,.716,.912)}
  {@const frame=ease(p,.751,.93)}
  {@const inside=load-out}
  {@const y=mix(160,111,inside)-6*frame}
  {@const size=mix(.88,.77,inside)+.22*frame}
  {@const height=mix(.7,.38,inside)+.27*frame}
  <g transform="translate(160 {-12*frame}) scale({1-.26*frame}) translate(-160 0)">
    <KitchenOven heat={1} setting="200°C" timing="20–25 min" door={1-close+open}>
      {#if !out}<g transform="translate(160 {y}) scale({size} {height}) translate(-160 -112)">{@render sheet()}</g>{/if}
    </KitchenOven>
  </g>
  {#if out>0}
    <g transform="translate(160 {y}) scale({size} {height}) translate(-160 -112)">{@render sheet()}</g>
    <g transform="translate(160 {y-16})">{@render steam(p,.48*out)}</g>
  {/if}
{/snippet}

{#if step===19}{@render baking()}
{:else}
  {@render board()}{@render flour()}
  {#if step===16}{@render fillRounds()}
  {:else if step===17}
    {#each rounds as x,i (x)}<g transform="translate({x} 122)">{@render pastry(ease(3*part(p,.025,.95)-i,.025,.97),0)}</g>{/each}
  {:else if step===18}{@render seal()}{/if}
{/if}
