<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { olive } from './AjiFood.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { board, ease, mix, part, sieve } from './ZucchiniKitchen.svelte';
  import { caper, chilli, cutPiece, tomatoJar, type Cut } from './SpaghettiAllaPuttanescaFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const capers = sites(23);
  const garlicSites = [[-22,-3,-56],[-2,-3,-14],[17,-3,44],[-11,10,-75],[11,10,75]];
  const oliveSites = [[-26,1,-29],[-9,-3,38],[10,1,-24],[27,-3,53]];
  const caperSites = [[-28,-2],[-16,4],[-8,-5],[4,2],[17,-3],[28,4]];
  const strokes = { garlic: [-25,-18,-11,-4,3,10,17,24,32], olive: [-19,-3,13,30], caper: [-22,-10,2,14,28], chilli: [-15,-5,5,15,23] };
</script>

{#snippet pit()}
  <path d="M0 -8Q7 -4 5 3L0 9Q-6 5 -5 -1Q-5 -5 0 -8Z" fill="#b39162" stroke="#705940" stroke-width="1.3" />
  <path d="M0 -5q2 5 -1 10m-1 -8l2 2" fill="none" stroke="#856c4a" stroke-width="1.1" />
{/snippet}

{#snippet pitting()}
  {@const load = ease(p,.035,.25)}
  {@const press = ease(p,.28,.54)-ease(p,.68,.85)}
  {@const punch = ease(p,.40,.55)}
  {@const drop = ease(p,.52,.73)}
  {@const roll = ease(p,.77,.96)}
  <g transform="translate(161 171) scale(.71 .63)">{@render plate()}</g>
  <g transform="translate(137 171) rotate(-64) scale(.79)">{@render pit()}</g>
  <g transform="translate(147 168) rotate(65) scale(.82)">{@render pit()}</g>
  <g transform="translate(75 136) scale(.78 .77)">{@render plate()}</g>
  {#each [[-16,-1,64],[4,2,56],[-1,-10,30]] as o (o)}
    <g transform="translate({74+o[0]} {136+o[1]}) rotate({o[2]}) scale(1.05)">{@render olive()}</g>
  {/each}
  <!-- Pit falls through the hole in the lower jaw while the fruit stays in its cup. -->
  {#if punch>0}<g transform="translate({159+9*drop} {91+18*punch+60*drop}) rotate({11+64*drop})">{@render pit()}</g>{/if}
  <path d="M98 101Q99 96 107 97L135 96Q141 93 147 97L152 101L152 108Q141 109 137 104L114 108L103 109Z" fill="#99b0b0" stroke="#475c61" />
  <path d="M166 99Q175 97 181 94L264 104Q272 105 273 111Q273 117 264 117L180 104Q174 110 166 109Z" fill="#9cafad" stroke="#475c61" />
  <path d="M201 103l60 7" stroke="#d5ded6" fill="none" stroke-width="2.5" />
  <g transform="translate({mix(218,159,load)-82*roll} {mix(62,91,load)+42*roll-13*Math.sin(roll*Math.PI)}) rotate({-17+65*roll}) scale(1.48 {1.48-.12*press})">
    {@render olive()}
    {#if punch < 1}<ellipse cx="1" cy="-4.9" rx="3.5" ry="2.1" fill="#483746" stroke="none" opacity={1-punch} />{/if}
  </g>
  <path d="M139 93q15 9 37 0l-2 7q-14 9 -31 2Z" fill="#b4c5c3" stroke="#52676b" />
  <g transform="rotate({-23+23*press} 103 100)">
    <path d="M154 65h9v31l-4 6l-4 -5Z" fill="#ced8cf" stroke="#546467" stroke-width="1.5" />
    <path d="M98 98Q95 90 104 86L139 64Q148 56 166 58L267 69Q275 70 274 76Q273 81 265 81L162 69Q152 68 146 72L110 103Z" fill="#6c9194" stroke="#475c61" />
    <path d="M179 65l80 8" stroke="#bfcebf" fill="none" stroke-width="2.6" />
  </g>
  <circle cx="103" cy="100" r="6" fill="#c4ccbb" stroke="#596966" /><circle cx="103" cy="100" r="2" fill="#687971" stroke="none" />
{/snippet}

{#snippet rinse()}
  {@const flow = ease(p,.05,.18)-ease(p,.72,.84)}
  {@const clean = ease(p,.18,.72)}
  {@const dx = 13*Math.sin(p*15)*flow}
  <ellipse cx="154" cy="179" rx="85" ry="12" fill="#95b3b0" stroke="#698985" />
  <ellipse cx="153" cy="178" rx="28" ry="5" fill="#839e9d" stroke="#bccebf" />
  {#each [-33,-16,0,17,30] as x,i (x)}
    {@const phase = (p*5+i*.23)%1}
    <path d="M{153+x+dx} {145+phase*24}q-3 6 0 7q3 -1 0 -7Z" fill="#98c8cc" stroke="none" opacity={Math.sin(phase*Math.PI)*(ease(p,.12,.23)-ease(p,.82,.97))} />
  {/each}
  <g transform="translate({154+dx} 106) scale(1.13 1.08)">
    {@render sieve()}
    {#each capers as s (s.i)}
      <g transform="translate({43*s.x} {7.3*s.y-1}) rotate({s.angle+flow*8*Math.sin(p*21+s.i)}) scale(.76)">
        {@render caper()}
        <path d="M-5 -3l2 -1l1 2l-2 1Zm7 3l2 -1l1 2l-2 2Z" fill="#f4f2dc" stroke="none" opacity={1-clean} />
      </g>
    {/each}
  </g>
  {@render shower(155,30,61,flow)}
{/snippet}

{#snippet whole(kind: Cut)}
  {#if kind === 'garlic'}
    {#each garlicSites as g (g)}<g transform="translate({g[0]} {g[1]}) rotate({g[2]}) scale(.58)">{@render garlic()}</g>{/each}
  {:else if kind === 'olive'}
    {#each oliveSites as g (g)}<g transform="translate({g[0]} {g[1]}) rotate({g[2]})">{@render olive()}</g>{/each}
  {:else if kind === 'caper'}
    {#each caperSites as g (g)}<g transform="translate({g[0]} {g[1]})">{@render caper()}</g>{/each}
  {:else}
    <g transform="translate(-1 -5) scale(1.03 .97)">{@render chilli()}</g><g transform="translate(2 5) rotate(4)">{@render chilli()}</g>
  {/if}
{/snippet}

{#snippet chop(kind: Cut, t: number, x: number, y: number)}
  {@const edges = strokes[kind]}
  {@const clock = t*edges.length}
  {@const k = Math.min(edges.length-1,Math.floor(clock))}
  {@const f = clock-k}
  {@const done = k+Number(f>=.5)}
  {@const down = ease(f,.04,.5)-ease(f,.55,.81)}
  {@const rows = kind==='garlic' ? 5 : 2}
  <g transform="translate({x} {y})">
    {#if done < edges.length}
      <clipPath id={id+kind}><rect x={done ? edges[done-1] : -46} y="-29" width="99" height="58" /></clipPath>
      <g clip-path={'url(#'+id+kind+')'}>{@render whole(kind)}</g>
    {/if}
    {#each edges as edge,i (edge)}
      {#if i < done}
        {@const fall = ease(clock-i,.50,.92)}
        {#each {length:rows} as _,j (j)}
          <g transform="translate({edge-(kind==='olive'?7:4)-4*fall} {(j-(rows-1)/2)*(kind==='garlic'?4.7:9.5)+(i%2)*2+(j%2?1:-1)*1.5*fall}) rotate({(i+j)*32}) scale({kind==='olive'?.81:kind==='garlic'?.78:.87})">{@render cutPiece(kind,i+j)}</g>
        {/each}
      {/if}
    {/each}
    {#if t>0 && t<1}
      {@const bladeX = mix(edges[k],edges[Math.min(k+1,edges.length-1)],ease(f,.82,1))}
      <ChefKnife transform={`translate(${bladeX} ${18-(kind==='olive'?13:27)*(1-down)}) rotate(-106) scale(.63) translate(48 22)`} />
    {/if}
  </g>
{/snippet}

{#snippet prepBoard()}
  {@const aside = ease(p,.30,.41)}
  <g transform="translate(0 -38) scale(1 1.23)">{@render board()}</g>
  <g transform="translate({101-31*aside} {111-43*aside})">
    <g transform="scale(.39 .58) translate(-159 -121)">{@render board()}</g>
    {@render chop('garlic',part(p,.015,.30),0,-1)}
  </g>
  {@render chop('olive',part(p,.39,.61),207,82)}
  {@render chop('caper',part(p,.61,.79),209,116)}
  {@render chop('chilli',part(p,.79,.97),210,147)}
{/snippet}

{#snippet blend()}
  {@const close = ease(p,.035,.22)}
  {@const run = ease(p,.22,.33)-ease(p,.82,.92)}
  {@const pureed = ease(p,.27,.87)}
  <g transform="translate(158 99) scale(1.08)">
    <path d="M-27 37h55l13 35q2 9 -7 10h-70q-9 -1 -7 -10Z" fill="#7e9c98" />
    <path d="M-38 70h75l-2 7h-72Z" fill="#556e6a" stroke="none" />
    <circle cx="-2" cy="58" r="9" fill="#e2d9bf" /><path d="M-2 57l{run*4} -5" stroke="#58655f" stroke-width="2.4" />
    <circle cx="21" cy="59" r="2.5" fill={run>.1?'#efc267':'#5d6e65'} stroke="none" />
    <g transform="translate({1.2*run*Math.sin(p*90)} 0)">
      {@render tomatoJar(1,pureed,part(p,.22,.89)*16)}
      <g transform="translate(0 {-25*(1-close)})"><path d="M-39 -46q33 -8 70 0l-2 6q-35 -4 -65 0Z" fill="#505c5b" /><path d="M-12 -49v-7q12 -4 23 0v7Z" fill="#7a8b87" /></g>
    </g>
  </g>
{/snippet}

{#if step === 2}{@render pitting()}
{:else if step === 3}{@render rinse()}
{:else if step === 4}{@render prepBoard()}
{:else if step === 5}{@render blend()}{/if}
