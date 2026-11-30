<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { peeledOnion } from './OnionPrep.svelte';
  import { onionHalf } from './MejadraOnion.svelte';
  import { walnut, orangeSegment } from './TarbesSaladFood.svelte';
  let { step, progress: t }: {step: number; progress: number} = $props();
  const id = $props.id();
  const lefts = [85,192];
  const cuts = lefts.flatMap(x => [14,28,42].map(d => x+d));
  const nuts = [[77,105,-14],[154,102,11],[231,106,-18],[110,145,17],[202,148,5]];
  const splits = [
    'M-30 -22 H-2 L1 -7 L-3 -1 L-10 2 L-17 -1 L-30 3Z',
    'M-2 -22 H28 V-1 L14 2 L7 -1 L-3 -1 L1 -7Z',
    'M-30 3 L-17 -1 L-10 2 L-3 -1 L2 5 L-1 22 H-30Z',
    'M-3 -1 L7 -1 L14 2 L28 -1 V22 H-1 L2 5Z',
  ];
  const peelPaths = [
    'M-1 -34 Q-22 -36 -32 -19 Q-44 0 -29 21 Q-24 29 -15 31 Q-24 12 -20 -6 Q-17 -21 -1 -34Z',
    'M-1 -34 Q7 -35 14 -31 Q28 -12 23 10 Q21 23 14 32 Q-3 38 -15 31 Q-24 12 -20 -6 Q-17 -21 -1 -34Z',
    'M14 -31 Q32 -25 36 -7 Q42 13 27 26 Q21 31 14 32 Q21 23 23 10 Q28 -12 14 -31Z',
  ];
  const arcs = [-38,-13,13,38];
  const orangeRows = [87,107,127,147];
  const cheeseX = 113, cheeseY = 94, w = 23, h = 17;
</script>

{#snippet blade(x: number,y: number,a = -106,s = .55)}
  <ChefKnife transform="translate({x} {y}) rotate({a}) scale({s}) translate(48 22)" />
{/snippet}

{#snippet moons()}
  {@const down = ease(t,.015,.115)-ease(t,.132,.21)}
  {@const set = ease(t,.12,.32)}
  {@const turn = ease(t,.19,.32)}
  {@const time = part(t,.33,.94)*cuts.length}
  {@const n = Math.min(cuts.length-1,Math.floor(time))}
  {@const f = time-n}
  {@const touched = Math.min(cuts.length,Math.floor(time+.45))}
  {#each lefts as left, side (left)}
    {#if turn < 1}
      <clipPath id="{id}-bulb-{side}"><rect x={side===0 ? 93 : 149} y="65" width={side===0 ? 56 : 60} height="92" /></clipPath>
      <g transform="translate({(side===0 ? -45 : 57)*set} {-7*set}) rotate({(side===0 ? -64 : 64)*set} 149 126)" opacity={1-turn}>
        <g clip-path="url(#{id}-bulb-{side})">{@render peeledOnion()}</g>
      </g>
    {/if}
    {@const count = Math.max(0,Math.min(3,touched-side*3))}
    {#if turn>0}
      <g opacity={turn} transform="translate({left} 137)">
        {#if count<3}
          <clipPath id="{id}-rest-{side}"><rect x={count ? 14*count : -2} y="-42" width="60" height="50" /></clipPath>
          <g clip-path="url(#{id}-rest-{side})"><g transform="scale(.75)">{@render onionHalf()}</g></g>
        {/if}
        {#each [0,1,2,3] as i (i)}
          {#if i<count || count===3}
            {@const out = ease(time,side*3+Math.min(i,2)+.55,side*3+Math.min(i,2)+.86)}
            {@const center = 7+14*i}
            {@const size = (i===0 || i===3) ? .83 : 1}
            <g transform="translate({(-20+10*i)*out} {(i%2 ? 9 : -7)*out})">
              {#if out<1}
                <clipPath id="{id}-slice-{side}-{i}"><rect x={14*i-(!i ? 2 : 0)} y="-42" width={i===0 || i===3 ? 16 : 14} height="50" /></clipPath>
                <g clip-path="url(#{id}-slice-{side}-{i})" opacity={1-out}><g transform="scale(.75)">{@render onionHalf()}</g></g>
              {/if}
              <g transform="translate({center} {-2*out}) rotate({(i%2 ? 12 : -13)*out}) scale({size} {size})" opacity={out}>
                <path d="M-17 3 Q-15 -11 0 -13 Q13 -13 17 2 Q4 8 -17 3Z" fill="#faf0cc" stroke="#ad9368" stroke-width="1.5" />
                <path d="M-12 3 Q-10 -7 0 -9 Q10 -9 12 3 M-7 4 Q-5 -3 0 -4 Q6 -4 7 3" fill="none" stroke="#cfb98e" stroke-width="1.5" />
              </g>
            </g>
          {/if}
        {/each}
      </g>
    {/if}
  {/each}
  {#if t<.33}
    {@render blade(mix(149,cuts[0],ease(t,.2,.33)),mix(79+70*down,90,ease(t,.20,.33)))}
  {:else}
    {@const chop = ease(f,.04,.55)-ease(f,.59,.85)}
    {@render blade(mix(cuts[n],cuts[Math.min(n+1,5)],ease(f,.83,1)),90+49*chop)}
  {/if}
{/snippet}

{#snippet breakNuts()}
  <defs>
    <g id="{id}-kernel">{@render walnut()}</g>
    {#each splits as path,i (path)}<clipPath id="{id}-crack-{i}"><path d={path} /></clipPath>{/each}
  </defs>
  {#each nuts as nut,i (nut)}
    {@const f = part(t,.045+i*.142,.38+i*.142)}
    {@const first = ease(f,.08,.51)}
    {@const second = ease(f,.53,.97)}
    <g transform="translate({nut[0]} {nut[1]}) rotate({nut[2]}) scale(.97)">
      {#each splits as path,j (path)}
        {@const sx = j%2 ? 1 : -1}
        {@const sy = j<2 ? -1 : 1}
        <g transform="translate({sx*(3.8*first+1.6*second)} {sy*4.5*second}) rotate({sx*6*first + sy*5*second} {sx*10} {sy*6})">
          <g clip-path="url(#{id}-crack-{j})"><use href="#{id}-kernel" /></g>
        </g>
      {/each}
    </g>
  {/each}
{/snippet}

{#snippet orange()}
  {@const unwrap = ease(t,.02,.34)}
  {@const lay = ease(t,.33,.53)}
  {@const time = part(t,.54,.95)*2}
  {@const n = Math.min(1,Math.floor(time))}
  {@const f = time-n}
  {@const sweep = ease(f,.09,.63)}
  {@const tipY = 75 + 84*sweep - 84*ease(f,.68,.94)}
  <!-- Peel panels curl back one at a time; the pale membranes beneath resolve into the same four segment groups. -->
  {#each orangeRows as row,r (row)}
    {@const rowEnd = (row+9-75)/84}
    {@const s0 = ease(ease(time,.09,.63),rowEnd,Math.min(1,rowEnd+.10))}
    {@const s1 = ease(ease(time,1.09,1.63),rowEnd,Math.min(1,rowEnd+.10))}
    <g transform="translate({mix(145,164,lay)} {mix(103+r*8,row,lay)}) rotate({(r-1.5)*5*(1-lay)}) scale(1 {1-.23*lay})">
      {#each arcs.slice(0,3) as lo,c (lo)}
        <clipPath id="{id}-seg-{r}-{c}"><rect x={c===0 ? -41 : lo} y="-16" width={(c===2 ? 41 : arcs[c+1])-(c===0 ? -41 : lo)} height="37" /></clipPath>
        {@const split = c===0 ? s0 : s1}
        {@const center = (arcs[c]+arcs[c+1])/2}
        <g transform="translate({[-19,0,17][c]*split} {((r+c)%2 ? 3 : -2)*split}) rotate({((r+2*c)%3-1)*15*split} {center} 0)">
          <g clip-path="url(#{id}-seg-{r}-{c})">{@render orangeSegment()}</g>
        </g>
      {/each}
    </g>
  {/each}
  {#each peelPaths as path,i (path)}
    {@const p = ease(t,.015+.051*i,.25+.046*i)}
    {@const spin = [-67,-110,73][i]}
    <g transform="translate({145+[-73,-48,98][i]*p} {115+[10,33,12][i]*p}) rotate({spin*p}) scale(1 {1-.60*p})">
      <path d={path} fill={['#dd8030','#ec8b30','#da7c2d'][i]} stroke={unwrap ? '#ad6c2f' : '#dc812e'} stroke-width="1.4" />
      <path d={['M-28 -8 l1 -3 m0 12 1 1','M-6 -20 l1 -2 m7 12 1 -1 m-6 28 2 0','M30 -8 l1 1 m-4 18 2 -2'][i]} fill="none" stroke="#f7b65f" stroke-width="2" />
      <path d={path} transform="scale(.88)" fill="#f3d9ad" opacity={.88*p} stroke="none" />
    </g>
  {/each}
  {@const reach = ease(t,.43,.54)-ease(t,.95,1)}
  {@const cutX = mix(151,177,n+ease(f,.84,1)*(1-n))}
  {@render blade(mix(193,cutX,reach),mix(79,tipY,reach),mix(-22,-100,reach),.49)}
{/snippet}

{#snippet diceCheese()}
  {@const time = part(t,.035,.94)*5}
  {@const pass = Math.min(4,Math.floor(time))}
  {@const f = time-pass}
  {@const horizontal = pass<2}
  {@const sweep = ease(f,.08,.57)-ease(f,.69,.91)}
  <defs>
    <g id="{id}-marble">
      <rect x="0" y="0" width="92" height="51" rx="1" fill="#f2ead0" stroke="none" />
      <path d="M3 9 l9 2 4 -4 5 1 4 -6 m-10 9 2 4 5 -1 M30 21 l6 -5 5 1 2 -4 11 -3 2 -5 m-15 12 4 3 6 -1 M64 7 l6 2 4 -2 5 4 6 -1 M8 42 l8 -3 2 -5 6 1 6 -5 m-13 9 7 1 4 -3 M45 47 l5 -5 7 -1 2 -7 5 -1 m-7 8 7 1 3 3 M73 27 l6 1 3 -6 8 -2" fill="none" stroke="#749691" stroke-width="2.3" />
      <path d="M5 10 l3 1 m10 -5 3 0 m12 17 2 -2 m16 -10 3 -1 m12 0 3 1 m14 1 2 -1 m-72 34 3 -2 m14 -9 3 -1 m23 11 2 -3 m18 -11 4 -1" stroke="#a4b7a3" fill="none" stroke-width="1.6" />
    </g>
  </defs>
  {#each [0,1,2] as r (r)}
    {@const rowMove = r===0 ? -16*ease(time,.57,.88) : r===1 ? -4*ease(time,1.57,1.88) : 10*ease(time,1.57,1.88)}
    {#each [0,1,2,3] as c (c)}
      {@const colMove = [-18,-7,4,15][c]*ease(time,2+Math.min(c,2)+.57,2+Math.min(c,2)+.88)}
      <g transform="translate({cheeseX+colMove+(r-1)*3*ease(t,.9,.98)} {cheeseY+rowMove})">
        <clipPath id="{id}-cube-{r}-{c}"><rect x={c*w} y={r*h} width={w} height={h} /></clipPath>
        {#if r===2 || time>r+.57}
          <path d="M{c*w} {(r+1)*h} h{w} v6 l-1 1 h{-w+1}Z" fill="#cfc8a8" stroke="none" />
          <path d="M{c*w+5} {(r+1)*h+3} l3 1 2 -2" fill="none" stroke="#90a298" stroke-width="1.1" />
        {/if}
        <g clip-path="url(#{id}-cube-{r}-{c})"><use href="#{id}-marble" /></g>
      </g>
    {/each}
  {/each}
  {#if horizontal}
    {@const rotate = pass===1 ? ease(f,.73,1) : 0}
    {@const y = cheeseY+h*(1+pass)+(pass===0 ? h*ease(f,.87,1) : 0)}
    {@render blade(mix(100+110*sweep,cheeseX+w,rotate),mix(y,78,rotate),mix(164,254,rotate),.53)}
  {:else}
    {@const park = ease(t,.94,1)}
    {@render blade(cheeseX+w*(pass-1)+(pass<4?w*ease(f,.88,1):0)+23*park,78+85*sweep,mix(-106,-40,park),.53)}
  {/if}
{/snippet}

{@render board()}
{#if step===1}{@render moons()}{:else if step===8}{@render breakNuts()}{:else if step===9}{@render orange()}{:else if step===10}{@render diceCheese()}{/if}
