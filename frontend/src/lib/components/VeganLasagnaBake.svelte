<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import Leftovers from './BreadOmeletteLeftovers.svelte';
  import { microwave, door } from './KoshariMicrowave.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { lentil, sites } from './MejadraKitchen.svelte';
  import { spinach } from './ChickenGratinFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { sheet, sheets, cream, veg, portion } from './VeganLasagnaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bands=[0,1];
  const food=Array.from({length:72},(_,i)=>({i,x:-85+(i%18)*10+(Math.floor(i/18)%2)*2.5,y:-13+Math.floor(i/18)*9+(i*7%5)-2}));
  const greens=food.filter(v=>v.i%2===0);
  const toast=sites(31);
  const assembly=$derived(step===12?part(p,.015,.97)*2:2);
  const baked=$derived(step===13?ease(p,.39,.78):0);
  const cy=128;
  const cx=160;
  const stage=(j:number)=>part(assembly-j);
  function sheetFlight(i:number){return part(stage(Math.floor(i/5)),(i%5)*.064,((i%5)+1)*.064)}
  function pose(i:number){
    const f=sheetFlight(i), fly=ease(f,.04,.89), row=Math.floor(i/5);
    return {f,x:mix(65+(i%2)*2,cx-74+37*(i%5),fly),y:mix(65-(9-i)*1.48,cy+8-16*row,fly)-27*Math.sin(Math.PI*fly),
      a:mix(-8+i%4*2,88,fly),sx:mix(.82,.565,fly),sy:mix(.73,2.1,fly)};
  }
  const rim='M-121 28 L-117 46 Q-115 51 -107 52 H108 Q116 51 117 44 L121 28Z';
  const blanket='M-91 -15Q-95 -23 -81 -22Q-65 -25 -50 -21Q-37 -25 -21 -22Q-5 -25 12 -23Q26 -25 44 -22Q59 -25 74 -22Q91 -24 92 -15L95 13Q98 23 84 23Q68 25 52 21Q37 25 20 22Q5 26 -11 23Q-32 26 -46 23Q-64 26 -79 23Q-98 26 -95 16Z';
</script>

{#snippet base()}
  <path d={rim} fill="#758c90" stroke="#506468"/>
  <path d="M-101 45H37m23 0h29" stroke="#b6c8c6" stroke-width="2.3" fill="none"/>
  <g transform="translate(-158 -111)">{@render tray()}</g>
{/snippet}

{#snippet placedSheet(i:number)}
  {@const q=pose(i)}
  <g transform="translate({q.x-cx} {q.y-cy}) rotate({q.a}) scale({q.sx} {q.sy})">{@render sheet(1)}</g>
{/snippet}

{#snippet spread(layer:number,kind:'lentils'|'spinach'|'sauce',t:number)}
  {@const isGreen=kind==='spinach'}
  {@const isCream=kind==='sauce'}
  {@const run=part(t,.10,.85)}
  {@const x=mix(-91,91,run)}
  {@const y=8-16*layer-(isCream?13:isGreen?8:4)}
  {@const high=-24-15*(1-ease(t,0,.1))-22*ease(t,.86,1)}
  {@const active=t>0 && t<1}
  {#if t>0}
    <g transform="translate(0 {y})">
      {#if isCream || !isGreen}
        <clipPath id="{id}-{layer}-{kind}"><rect x="-99" y="-30" width={199*ease(run,0,1)} height="62"/></clipPath>
        <g clip-path={run<1?`url(#${id}-${layer}-${kind})`:undefined}>
          {#if !isCream}
            <path d="M-95 15Q-95 21 -83 20H82Q94 20 95 14V21Q95 27 82 27H-81Q-95 28 -95 21Z" fill="#94704a" stroke="#80613e" stroke-width="1.2"/>
            {#each [-82,-65,-43,-21,4,19,41,58,77] as dot (dot)}<ellipse cx={dot} cy="24" rx="3.1" ry="1.5" fill="#c99d66" stroke="none"/>{/each}
          {/if}
          <path d={blanket} fill={isCream?`hsl(${45-5*baked} 67% ${86-10*baked}%)`:'#a29060'} stroke={isCream?'#d4b581':'#948053'} stroke-width="1.3"/>
          {#if isCream}
            <path d="M-83 -13q15 -5 33 -2t41 -1 M-60 12q14 -5 34 -2t34 -1 M15 -6q18 -4 39 -2t29 -2 M45 13q17 -1 31 -4" stroke="#fff2cd" stroke-width="2.5" fill="none"/>
            <path d="M-78 -7q12 -3 25 -2 M-24 0q18 -4 34 -1 M32 8q18 1 36 -4" stroke="#d5b986" stroke-width="1.6" fill="none"/>
            {#if baked>0 && layer===1}<g opacity={baked}>{#each toast as v (v.i)}<path transform="translate({v.x*89} {v.y*18}) rotate({v.angle*.26})" d="M-4 0q1 -3 4 -2q4 -.5 5 1q-2 2 -6 1.8Z" fill="#c68c48" stroke="#daac6b" stroke-width="1"/>{/each}</g>{/if}
          {/if}
        </g>
      {/if}
      {#if !isCream}
        {#each isGreen?greens:food as v (v.i)}
          {@const begin=.1+.75*(v.x+91)/182}
          {@const fall=ease(t,begin,begin+.095)}
          {#if fall>0}<g transform="translate({v.x} {mix(-17,v.y+(isGreen && v.i>=54?5:0),fall*fall)}) rotate({v.i%4*11-18}) scale({isGreen?.86:.77})">
            {#if isGreen}{@render spinach(1)}{:else if v.i%4===0}{@render veg(Math.floor(v.i/4),1)}{:else}{@render lentil(v.i,0,1)}{/if}
          </g>{/if}
        {/each}
      {/if}
    </g>
    {#if active}
      <g transform="translate({x} {y})" opacity={ease(t,0,.08)*(1-ease(t,.87,1))}>
        {#if isCream && run>0 && run<1}
          <path d="M-3 {high} Q-5 -13 {199*ease(run)-99-x-2} 0" stroke="#eedeb9" stroke-width="5.1" fill="none"/>
        {/if}
        <g transform="translate(0 {high})">
          {#if isGreen}
            <g transform="rotate(-10) scale(.82)">{@render slotted()}</g>
            {#each [-9,1,7] as dx,i (dx)}<g transform="translate({dx} {-3-i*1.1}) rotate({i*19}) scale({.73*(1-ease(run,.77,1))})">{@render spinach(1)}</g>{/each}
          {:else}
            <g transform="rotate({-18-20*run}) scale(.91) translate(11 1)"><KitchenLadle full={1-run} liquid={isCream?cream:'#a29060'}/></g>
            {#if !isCream}{#each [-6,0,6] as dx,i (dx)}<g transform="translate({dx} {-2-i%2}) scale({.72*(1-run)})">{@render lentil(i,0,1)}</g>{/each}{/if}
          {/if}
        </g>
      </g>
    {/if}
  {/if}
{/snippet}

{#snippet lasagna()}
  {@render base()}
  {#each bands as j (j)}
    {#each sheets as i (i)}{#if Math.floor(i/5)===j && sheetFlight(i)>0}{@render placedSheet(i)}{/if}{/each}
    {@render spread(j,'lentils',part(stage(j),.345,.58))}
    {@render spread(j,'spinach',part(stage(j),.58,.78))}
    {@render spread(j,'sauce',part(stage(j),.78,1))}
  {/each}
  {#if baked>0}
    {#each [-79,-45,-6,32,75] as x,i (x)}
      {@const b=(p*7+i*.37)%1}
      <path d="M{x-3} {i%2?-8:-28}q{1+2*b} {-3.4-3*b} {5.4+3*b} 0" fill="#fbe9bf" stroke="#bb925c" stroke-width="1.2" opacity={baked*(.94-b*.7)}/>
    {/each}
    <g transform="translate(-18 -38) scale(1.02)">{@render steam(p,.88*baked)}</g>
  {/if}
{/snippet}

{#if step===12}
  <g transform="translate(65 67) scale(.71 .63)" opacity={1-ease(assembly,1.33,1.51)}>{@render plate()}</g>
  {#each sheets as i (i)}
    {#if sheetFlight(i)===0}{@const q=pose(i)}<g transform="translate({q.x} {q.y}) rotate({q.a}) scale({q.sx} {q.sy})">{@render sheet(1)}</g>{/if}
  {/each}
  <g transform="translate({cx} {cy})">{@render lasagna()}</g>
  {#each sheets as i (i)}
    {@const q=pose(i)}
    {#if q.f>0 && q.f<1}
      <g transform="translate({q.x+5} {q.y-3-13*ease(q.f,.89,1)}) scale(.67)" opacity={ease(q.f,0,.05)-ease(q.f,.89,1)}>{@render tongs(1-ease(q.f,0,.05)+ease(q.f,.87,1))}</g>
    {/if}
  {/each}
{:else if step===13}
  {@const inside=ease(p,.02,.28)-ease(p,.86,.98)}
  {@const open=1-ease(p,.28,.39)+ease(p,.76,.86)}
  <KitchenOven heat={1} door={open} setting="180°C" timing="~25 min">
    <g transform="translate({mix(149,160,inside)} {mix(146,102,inside)}) scale({mix(.94,.69,inside)} {mix(.79,.43,inside)})">{@render lasagna()}</g>
  </KitchenOven>
{:else if step===14}
  <!-- Keep the shared two-hour limit, omitting the additional hot-weather limit not in this recipe. -->
  <clipPath id="{id}-fridge"><path d="M0 0H320V200H0V101H138V81H0Z"/></clipPath>
  <g clip-path="url(#{id}-fridge)"><Leftovers step={6} progress={p}>{#snippet leftovers()}<g transform="translate(0 -3) scale(1.02 .85)">{@render portion()}</g>{/snippet}</Leftovers></g>
{:else if step===15}
  {@const enter=ease(p,.04,.25)-ease(p,.76,.94)}
  {@const closed=ease(p,.25,.35)-ease(p,.65,.76)}
  {@const on=ease(p,.35,.40)-ease(p,.60,.65)}
  {@const hot=ease(p,.48,.69)}
  {@render microwave(on)}
  <g transform="translate({mix(77,197,enter)} {mix(151,125,enter)-12*Math.sin(Math.PI*enter)}) scale({mix(.92,.56,enter)})">
    {@render plate()}<g transform="translate(0 -7)">{@render portion()}</g>
    {#each [-16,17] as x,i (x)}<g transform="translate({x} {-17-i*2}) scale(.70 {1+.23*hot})">{@render steam(p+i*.18,hot)}</g>{/each}
  </g>
  {@render door(closed)}
{/if}
