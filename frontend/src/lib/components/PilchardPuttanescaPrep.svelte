<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import { olive } from './AjiFood.svelte';
  import { board, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const pod = 'M-48 -2 C-49 -14 -35 -18 -21 -13 C1 -7 19 3 48 -5 Q57 -9 63 -16 Q57 3 37 9 C15 16 -9 9 -24 7 Q-44 8 -48 -2Z';
  const seeds = [[-32,-5],[-25,-8],[-17,-3],[-11,-2],[-5,1],[3,2],[8,4]];
  const chops = [-39,-30,-21,-12,-3,6,15,24,33,42,51,63];
  const olives = [[65,109,14],[110,119,-12],[156,106,5],[200,120,-16],[245,110,12]];
  const oliveSegments = [
    '-20,-20 -7,-20 1,20 -20,20',
    '-7,-20 20,-20 20,17.4 -3.2,-1.2',
    '-3.2,-1.2 20,17.4 20,20 1,20'
  ];

  function blade(x: number,y: number,s: number,angle = -103) {
    return `translate(${x} ${y}) rotate(${angle}) scale(${s}) translate(48 22)`;
  }
</script>

{#snippet pepper(open: boolean)}
  <path d={pod} fill={open ? '#dd5839' : '#c73e2e'} stroke="#823527" stroke-width="1.7" />
  {#if open}
    <path d="M-42 -3 Q-40 -13 -24 -10 C-2 -5 19 9 49 0 Q38 10 18 10 C-3 10 -16 3 -32 4 Q-41 4 -42 -3Z" fill="#ee9262" stroke="#b84b31" stroke-width="1.1" />
    <path d="M-34 -4 Q-21 -6 -11 0 T13 6" fill="none" stroke="#f8bc80" stroke-width="2.2" />
  {:else}
    <path d="M-39 -8 Q-31 -14 -18 -9 Q0 -3 10 1" fill="none" stroke="#f4855d" stroke-width="2.6" />
    <path d="M-46 1 Q-49 -3 -46 -6 Q-55 -7 -56 -15 L-52 -17 Q-49 -10 -40 -9 L-37 -8 -40 -5 -41 -1Z" fill="#798045" stroke="#52603b" stroke-width="1.5" />
  {/if}
{/snippet}

{#snippet splitChilli()}
  {@const cut = ease(p,.085,.385)}
  {@const edge = mix(-59,65,cut)}
  {@const open = ease(p,.385,.49)}
  {@render board()}
  <g transform="translate(144 119) scale(1.47)">
    <clipPath id="{id}-uncut"><rect x={edge} y="-32" width="130" height="70" /></clipPath>
    <clipPath id="{id}-split"><rect x="-60" y="-40" width={60+edge} height="85" /></clipPath>
    {#if cut < 1}<g clip-path="url(#{id}-uncut)">{@render pepper(false)}</g>{/if}
    <g clip-path="url(#{id}-split)">
      {#each [-1,1] as side (side)}
        <g transform="translate(0 {side*(5+10*open)}) scale(1 {.45+.22*open})">{@render pepper(true)}</g>
      {/each}
    </g>
    {#each [-1,1] as side,i (side)}
      {@const scrape = ease(p,.52+.20*i,.69+.20*i)}
      {#each seeds as seed,j (seed)}
        {@const x = seed[0]}
        {@const picked = part(scrape,(x+42)/117,1)}
        {#if x < edge}<ellipse cx={mix(x,70+(j%3)*5,picked)} cy={mix(side*(5+10*open)+seed[1]*(.45+.22*open),side*15+4+4*Math.floor(j/3),picked)} rx="2.05" ry="1.4" fill="#ffe5a7" stroke="#ad844d" stroke-width=".65" />{/if}
      {/each}
    {/each}
    {#if p<.49}
      <g opacity={1-open}><ChefKnife transform={blade(edge,-22*(1-ease(p,0,.085))-3+6*Math.sin(Math.PI*cut)-14*open,.49,-48)} /></g>
    {:else}
      {@const pass = p<.705 ? 0 : 1}
      {@const travel = ease(p,.52+.20*pass,.69+.20*pass)}
      {@const across = ease(p,.69,.72)}
      {@const leave = ease(p,.9,.99)}
      {@const gripX = p>=.69 && p<.72 ? mix(77,-40,across) : -40+117*travel}
      <g transform="translate({gripX+12*leave} {-15+30*across+4*travel-20*Math.sin(across*Math.PI)-24*leave-16*(1-ease(p,.49,.52))}) rotate(-16) scale(.71)" opacity={1-leave}>{@render spoon()}</g>
    {/if}
  </g>
{/snippet}

{#snippet chopVegetables()}
  {@const onion = part(p,.02,.46)}
  {@const t = part(p,.50,.94)*chops.length}
  {@const k = Math.min(chops.length-1,Math.floor(t))}
  {@const f = t-k}
  {@const done = k+Number(f>=.50)}
  {@const left = done ? chops[done-1] : -52}
  <!-- Reveal the board below the parked onion knife as the knife moves to the chilli. -->
  {@render board()}
  <mask id="{id}-onion-tool" maskUnits="userSpaceOnUse" x="0" y="0" width="320" height="200">
    <rect width="320" height="200" fill="white" stroke="none" />
    <rect x="182" y="0" width="138" height="113" fill="black" stroke="none" opacity={ease(p,.46,.49)} />
  </mask>
  <g mask="url(#{id}-onion-tool)"><OnionPrep action="dice" progress={onion} /></g>
  <g transform="translate(225 133) scale(.82)">
    {#if done<chops.length}
      <clipPath id="{id}-chilli"><rect x={left} y="-30" width="126" height="60" /></clipPath>
      <g clip-path="url(#{id}-chilli)">
        {#each [-1,1] as side (side)}<g transform="translate(0 {side*7.5}) scale(1 .5)">{@render pepper(true)}</g>{/each}
      </g>
    {/if}
    {#each chops as edge,i (edge)}
      {#if i<done}
        {@const split = ease(t-i,.5,.9)}
        {#each [-1,1] as side (side)}
          {#each [0,1] as row (row)}
            {@const x = edge-5-3*split+row*.7}
            {@const y = side*(4+row*6+split*2)+(i%3)*.65}
            <path transform="translate({x} {y}) rotate({side*(i%3-1)*11})" d="m-3 -1.3 2 -1.2 3.7 1.1 -.7 3.2 -3.4 .3Z" fill={row?'#dc5c3b':'#c7422e'} stroke="#963a28" stroke-width=".8" />
          {/each}
        {/each}
      {/if}
    {/each}
    {#if p>=.475 && p<.99}
      {@const hit = ease(f,.02,.5)-ease(f,.55,.81)}
      {@const away = ease(p,.94,.99)}
      <g opacity={ease(p,.475,.5)-away}><ChefKnife transform={blade(mix(chops[k],chops[Math.min(k+1,chops.length-1)],ease(f,.81,1)),19-22*(1-hit)-30*away,.7)} /></g>
    {/if}
  </g>
{/snippet}

{#snippet chopOlives()}
  {@const time = part(p,.04,.94)*10}
  {@const active = Math.min(9,Math.floor(time))}
  {@const beat = time-active}
  {@const next = Math.min(9,active+1)}
  {@const sweep = ease(beat,.79,1)}
  {@render board()}
  <defs>
    <g id="{id}-olive">{@render olive()}</g>
    {#each oliveSegments as points,j (points)}<clipPath id="{id}-olive-{j}"><polygon {points}/></clipPath>{/each}
  </defs>
  {#each olives as o,i (o)}
    {@const first = ease(time-2*i,.50,.83)}
    {@const second = ease(time-2*i-1,.50,.83)}
    <g transform="translate({o[0]} {o[1]})">
      {#each oliveSegments as segment,j (segment)}
        <g transform="translate({j===0?-5*first:3*second} {j===0?first:j===1?-4*second:4*second}) rotate({j===0?-17*first:j===1?10*second:-19*second})">
          <g clip-path="url(#{id}-olive-{j})"><use href="#{id}-olive" transform="rotate({o[2]}) scale(1.5)" /></g>
          {#if j===0 && first>0}<path d="M-5.7 -13 Q-1 -11 -.8 -4 Q-4 -1 -1.6 2 Q1.8 2 1.8 7 Q2 12 -.4 14 Q-3 3 -5.7 -13Z" fill="#8d727d" stroke="#51404b" stroke-width="1" opacity={first}/>{/if}
          {#if j===2 && second>0}<path d="M-3.1 -1.2 Q.8 -3 4 -.1 Q4 2.8 6.8 3.2 Q9.2 3.1 10.1 8.6Z" fill="#a38a90" stroke="#51404b" stroke-width="1" opacity={second}/>{/if}
        </g>
      {/each}
    </g>
  {/each}
  {@const from = olives[Math.floor(active/2)]}
  {@const to = olives[Math.floor(next/2)]}
  {@const hit = ease(beat,.02,.5)-ease(beat,.55,.80)}
  <g opacity={1-ease(p,.94,.99)}><ChefKnife transform={blade(
    mix(from[0]+(active%2?12:0),to[0]+(next%2?12:0),sweep),
    mix(from[1]+(active%2?11:15),to[1]+(next%2?11:15),sweep)-22*(1-hit)-10*ease(p,.94,.99),
    .65,mix(active%2?-141:-101,next%2?-141:-101,sweep)
  )} /></g>
{/snippet}

{#if step===1}{@render splitChilli()}{:else if step===2}{@render chopVegetables()}{:else if step===4}{@render chopOlives()}{/if}
