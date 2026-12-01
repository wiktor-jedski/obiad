<svelte:options namespace="svg" />
<script lang="ts">
  import NoodleNest from './NoodleNest.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { mint } from './PotatoSaladFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { pork, rollCut, coin, chip, bits } from './VietnameseGrilledPorkBunThitNuongFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  // Each pair of portions starts in its own area of the topping tray, then lands on the same noodles.
  const food=[
    [[-34,-10,-20],[-17,-10,-16],[-24,-4,-26]],
    [[-30,3,-8],[-14,5,11]],
    [[17,-12,16],[29,-10,23],[40,-6,32]],
    [[-1,-12,-30],[6,-8,19]],
    bits.slice(0,14).map(b=>[b.x*21+6,b.y*4+5,b.angle])
  ];
  const src=[81,123,166,209,246];
  const centers=[86,234];
  const rimY=129;
  const s=.97;
  const hotSauce='#c78042';
</script>

{#snippet bundle()}
  <g class="fine"><NoodleNest/></g>
{/snippet}
{#snippet nests()}
  {#each [-1,1] as side (side)}<g transform="translate({side*14} {side*3}) rotate({side*6}) scale(1.13 .82)">{@render bundle()}</g>{/each}
{/snippet}
{#snippet topping(kind:number,i:number)}
  {#if kind===0}<g transform="scale(.60 .64)">{@render pork(i,1,1,.97)}</g>
  {:else if kind===1}<g transform="scale(.60 .64)">{@render rollCut(i)}</g>
  {:else if kind===2}<g transform="scale(.60 .66)">{@render coin()}</g>
  {:else if kind===3}<g transform="scale(.65 .75)">{@render mint()}</g>
  {:else}<g transform="scale(.92)">{@render chip(i)}</g>{/if}
{/snippet}
{#snippet topped(coat=0)}
  <g transform="scale(1 1.12)">{@render bowl()}</g>
  {@render nests()}
  {#if coat>0}
    <mask id="{id}-strands" style="mask-type:alpha" x="-68" y="-24" width="136" height="46" maskUnits="userSpaceOnUse">{@render nests()}</mask>
    <g mask="url(#{id}-strands)" opacity={.75*ease(coat,0,.24)}>
      <ellipse cx="13" cy="6" rx={28*Math.sqrt(coat)} ry={9*Math.sqrt(coat)} fill="#d5a069" stroke="none"/>
      <path d="M4 5q5 -2 9 .5t10 1" fill="none" stroke="#edd2a1" stroke-width="1.3" stroke-dasharray="{18*coat} 30"/>
    </g>
  {/if}
  {#each food as batch,kind (batch)}{#each batch as v,i (v)}<g transform="translate({v[0]} {v[1]}) rotate({v[2]})">{@render topping(kind,i)}</g>{/each}{/each}
{/snippet}

{#snippet assemble()}
  {@const load=2*part(p,.03,.245)}
  {@const away=ease(p,.243,.31)}
  {@const feed=10*part(p,.31,.944)}
  {@const out=ease(p,.944,.99)}
  {@const trayY=56-67*(1-away)-75*out}
  {#each centers as bx (bx)}<g transform="translate({bx} {rimY}) scale({s} {s*1.12})">{@render bowl()}</g>{/each}
  {#if away<1}<g transform="translate({156-110*away} {65-31*away}) scale(1.02 .70)" opacity={1-away}>{@render colander()}</g>{/if}
  {#each centers as bx,k (bx)}
    {@const f=part(load-k)}
    {@const carry=ease(f,.15,.75)}
    {@const grip=ease(f,.05,.18)-ease(f,.67,.85)}
    {@const x=mix(156+(k?20:-20),bx,carry)}
    {@const y=mix(63+(k?3:-3),rimY,carry)-33*Math.sin(carry*Math.PI)}
    {#each [-1,1] as side (side)}<g transform="translate({x+side*mix(6,14*s,carry)*(1-.68*grip)} {y+side*mix(2,3*s,carry)}) rotate({side*6+19*grip}) scale({mix(.62,1.13*s,carry)*(1-.22*grip)} {mix(.59,.82*s,carry)*(1+.41*grip)})">{@render bundle()}</g>{/each}
    {#if load>=k && load<k+1}<g transform="translate({x} {y-2-17*(1-ease(f,0,.07))-18*ease(f,.82,1)}) scale(.57)" opacity={ease(f,0,.055)-ease(f,.92,1)}>{@render tongs(1-grip)}</g>{/if}
  {/each}
  {#if away>0 && out<1}<g transform="translate(160 {trayY}) scale(.94 .55) translate(-160 -111)" opacity={away*(1-out)}>{@render tray()}</g>{/if}
  {#if away>0}
    {#each food as batch,kind (batch)}
      {#each centers as bx,k (bx)}
        {@const turn=2*kind+k}
        {@const f=part(feed-turn)}
        {@const carry=ease(f,.15,.70)}
        {@const grip=ease(f,.05,.17)-ease(f,.70,.90)}
        {@const sx=src[kind]+6*(2*k-1)}
        {@const sy=trayY+(k?6:-5)}
        {@const dx=bx+s*(kind===0?-24:kind===1?-22:kind===2?29:kind===3?2:-3)}
        {@const dy=rimY+s*(kind===0?-8:kind===1?4:kind===2?-9:kind===3?-10:-1)}
        {@const gx=mix(sx,dx,carry)}
        {@const gy=mix(sy,dy-(kind===4?20:0),carry)-25*Math.sin(carry*Math.PI)}
        {#if kind===4 && feed>=turn && feed<turn+1}
          <g transform="translate({gx} {gy+1-12*ease(f,.87,1)}) rotate({-44*ease(f,.61,.8)}) scale(.61)" opacity={ease(f,0,.07)-ease(f,.89,1)}>{@render spoon()}</g>
        {/if}
        {#each batch as v,i (v)}
          {@const release=kind===4?part(f,.65+.007*i,.82+.007*i):ease(f,.68,.89)}
          {@const px=mix(gx+(i-(batch.length-1)/2)*(kind===4?1.05:4.7)*(1-.68*grip),bx+s*v[0],release)}
          {@const py=mix(gy+(i%2?1.5:-1.6)*(1-.5*grip),rimY+s*v[1],kind===4?release*release:release)}
          <g transform="translate({px} {py}) rotate({mix(v[2]*.63,v[2],carry)}) scale({mix(.72,s,carry)})" opacity={away}>{@render topping(kind,i)}</g>
        {/each}
        {#if kind!==4 && feed>=turn && feed<turn+1}<g transform="translate({gx} {gy-1-13*(1-ease(f,0,.07))-13*ease(f,.81,1)}) scale(.52)" opacity={ease(f,0,.05)-ease(f,.9,1)}>{@render tongs(1-grip)}</g>{/if}
      {/each}
    {/each}
  {/if}
{/snippet}

{#snippet serve()}
  {@const focus=ease(p,.035,.28)}
  {@const size=mix(s,1.46,focus)}
  {@const bx=mix(86,120,focus)}
  {@const by=mix(rimY,104,focus)}
  {@const sauceX=261}
  {@const sauceY=mix(72,125,focus)}
  {@const dip=ease(p,.30,.425)}
  {@const carry=ease(p,.445,.64)}
  {@const tip=ease(p,.63,.74)-ease(p,.86,.96)}
  {@const back=ease(p,.865,.985)}
  {@const toFood=carry-back}
  {@const tx=bx+size*13}
  {@const ty=by+size*6}
  {@const x=mix(sauceX,tx+9,toFood)}
  {@const y=mix(sauceY-26*(1-dip),ty-33,toFood)-28*Math.sin(toFood*Math.PI)}
  {@const flow=ease(p,.685,.74)-ease(p,.805,.85)}
  {@const loaded=ease(p,.39,.455)-ease(p,.715,.845)}
  {#if focus<1}<g transform="translate({234+152*focus} {rimY+9*focus}) scale({s})" opacity={1-focus}>{@render topped()}</g>{/if}
  <g transform="translate({bx} {by}) scale({size})">{@render topped(ease(p,.738,.863))}</g>
  <g transform="translate({sauceX} {sauceY}) scale(.61 .53)" opacity={focus}>
    {@render bowl()}<ellipse rx={63-3*loaded} ry={13.7-.7*loaded} fill={hotSauce} stroke="#aa6337" stroke-width="1"/>
    <path d="M-48 -3q12 -5 23 -4m33 15q13 1 24 -3" fill="none" stroke="#e9b26a" stroke-width="1.8"/>
    <g fill="#a55236" stroke="none"><ellipse cx="-14" cy="1" rx="3.5" ry="1.45"/><ellipse cx="21" cy="-4" rx="2.3" ry="1.2"/></g>
  </g>
  {#if p>=.28}
    {@render stream(x-8,y+5,tx,mix(y+5,ty,ease(p,.685,.743)),hotSauce,3.8,flow)}
    <g transform="translate({x} {y}) rotate({-49*tip}) scale(.78)" opacity={ease(p,.28,.315)}>{@render spoon()}
      {#if loaded>0}<ellipse cx="-1.6" cy="-1" rx={11*Math.sqrt(loaded)} ry={5*loaded} transform="rotate(-20)" fill={hotSauce} stroke="none"/>{/if}
    </g>
  {/if}
{/snippet}
{#if step===13}{@render assemble()}{:else if step===14}{@render serve()}{/if}

<style>
  .fine :global(path:nth-child(odd)) { stroke: #b7ad92; stroke-width: 3.5; }
  .fine :global(path:nth-child(even)) { stroke: #fff6db; stroke-width: 2.2; }
</style>
