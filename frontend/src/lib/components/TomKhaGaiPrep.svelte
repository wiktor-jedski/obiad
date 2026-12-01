<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { soupBowl } from './PrawnFennelBisqueFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import Cut from './TomKhaGaiCut.svelte';
  import { grass, halfLeaf, juice, pepper } from './TomKhaGaiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const rows=[100,126];
  const chillies=[82,131,180,229];
  const bands=[-73,-23,27,77];
  const hits=[...rows.flatMap(y=>[111,161,211].map(x=>[x,y])),...chillies.map(x=>[x,150])];
  const leaves=Array.from({length:8},(_,i)=>({x:67+(i%4)*61,y:103+Math.floor(i/4)*34,a:i%2?7:-9}));
  const halves=[[46,107],[72,108],[99,109],[50,132],[76,133],[102,134]];
</script>

{#if step===1 || step===3 || step===5 || step===7}
  {@const kind=step===1?'trim':step===3?'grass':step===5?'oyster':'thigh'}
  {@const long=step===1 || step===3}
  {@render board()}
  {#each rows as row,i (row)}
    {@const t=part(p,.018+i*.485,.494+i*.485)}
    <g transform="translate({long?160:(i?222:97)} {long?row:124})"><Cut {kind} progress={t} active={(!i || p>=.018+i*.485) && t<1}/></g>
  {/each}
{:else if step===2}
  {@const run=hits.length*part(p,.02,.94)}
  {@const n=Math.min(hits.length-1,Math.floor(run))}
  {@const f=run-n}
  {@const down=ease(f,.04,.47)-ease(f,.59,.9)}
  {@const move=ease(f,.70,1)}
  {@render board()}
  {#each rows as y,j (y)}
    <g transform="translate(160 {y})">
      {#each bands.slice(0,-1) as left,i (left)}
        {@const bruise=ease(run-3*j-i,.45,.58)}
        <clipPath id="{id}-band-{j}-{i}"><rect x={left} y="-15" width={bands[i+1]-left} height="30"/></clipPath>
        <g clip-path="url(#{id}-band-{j}-{i})" transform="scale(1 {1+.19*bruise})">{@render grass(bruise)}</g>
      {/each}
    </g>
  {/each}
  {#each chillies as x,i (x)}<g transform="translate({x} 150) rotate({i%2?-8:9}) scale(.75 .9)">{@render pepper(ease(run-6-i,.45,.59))}</g>{/each}
  <g transform="translate({mix(hits[n][0],hits[Math.min(n+1,9)][0],move)} {mix(hits[n][1],hits[Math.min(n+1,9)][1],move)-27+27*down})" opacity={1-ease(p,.94,.995)}><ChefKnife transform="rotate(-8) scale(.80) translate(5 12)"/></g>
{:else if step===4}
  {@const run=leaves.length*part(p,.03,.95)}
  {@render board()}
  {#each leaves as leaf,i (leaf)}
    {@const t=part(run-i)}
    {@const grip=ease(t,.06,.27)-ease(t,.78,.99)}
    {@const flex=ease(t,.28,.49)-ease(t,.50,.70)}
    {@const split=ease(t,.49,.79)}
    <g transform="translate({leaf.x} {leaf.y}) rotate({leaf.a}) scale(.71)">
      {#each [-1,1] as side (side)}
        <g transform="translate({side*9*split} {side*3*split-4*flex}) rotate({side*(-9*flex+7*split)})">{@render halfLeaf(side)}</g>
        {#if grip>0}<g transform="translate({side*(12+9*split+11*(1-grip))} {-3-18*(1-grip)-4*flex+side*3*split}) scale({side*.53} .53)" opacity={grip}>{@render tongs(1-grip)}</g>{/if}
      {/each}
    </g>
  {/each}
{:else if step===6}
  {@const run=6*part(p,.015,.87)}
  {@const aside=ease(p,.89,.99)}
  {@const cycle=run-Math.min(5,Math.floor(run))}
  {@const press=ease(cycle,.34,.50)-ease(cycle,.64,.76)}
  {@const pressed=1-ease(p,.865,.91)}
  {@const amount=(Math.min(5,Math.floor(run))+ease(cycle,.46,.70))/6}
  {@render board()}
  <g transform="translate(73 128) scale(.75 1.10)">{@render plate()}</g>
  <g transform="translate({182+47*aside} {135-24*aside}) scale(.8)">{@render soupBowl(amount,juice)}</g>
  <g transform="translate(185 79)" opacity={pressed}>
    <path d="M-22 -1Q-19 18 -3 20Q16 22 21 3L79 7Q85 8 86 3Q87 -2 81 -3L19 -5Z" fill="#82a2a3" stroke="#506c70"/>
    <ellipse rx="21" ry="6" fill="#d0dfd7" stroke="#698486"/>
  </g>
  {#each halves as pos,i (pos)}
    {@const t=part(run-i)}
    {@const move=ease(t,.04,.34)-ease(t,.72,.99)}
    {@const squeeze=ease(t,.34,.50)}
    {@const cx=mix(pos[0],185,move)}
    {@const cy=mix(pos[1],74+6*squeeze,move)-17*Math.sin(move*Math.PI)}
    <g transform="translate({cx} {cy}) rotate({(i%2?8:-10)*(1-move)+176*move}) scale({.60+.12*move} {(.60+.1*move)*(1-.5*squeeze)})">{@render limeHalf()}</g>
    {#if t>0 && t<1}
      {@render jet(t,.385,.64,185,99,182,135+8*(1-amount),juice,3.2)}
    {/if}
  {/each}
  <g transform="translate(185 79)" opacity={pressed} stroke="#526d70">
    <path d="M-21 -1q17 11 42 1q-5 18 -21 19q-17 -1 -21 -20Z" fill="#9ebcba"/>
    <path d="m-8 9 2 3m5 -2 1 4m5 -5 1 3" fill="none" stroke="#678789" stroke-width="1.35"/>
    <g transform="rotate({-35+34*press} -22 -3)">
      <path d="M-23 -6q9 -5 23 -4l81 -3q6 0 6 4q0 4 -5 5L20 0q-4 9 -15 10q-12 0 -18 -9l-10 -1Z" fill="#c6d6cb"/>
      <path d="m27 -7 48 -2" stroke="#f3f5e9" stroke-width="2.2"/>
    </g>
    <circle cx="-22" cy="-3" r="3" fill="#dce4da"/>
  </g>
{/if}
