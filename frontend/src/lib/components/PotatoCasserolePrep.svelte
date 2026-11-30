<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { potato } from './PierogiFood.svelte';
  import { round } from './ChickenGratinFood.svelte';
  import { whole, shower } from './RatatouilleFood.svelte';
  import { board, sieve, ease, mix, part } from './ZucchiniKitchen.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const tubers = [[-31,-2,-18],[29,-2,18],[0,9,-7]];
  const edges = Array.from({length:13}, (_,i) => 144 + 9.5 * i);
  const slices = edges.slice(1);
  const last = slices.length - 2;
  const body = 'translate(200.9 112) scale(1.62 1.24)';
  const skins = [
    'M-6 -30 Q-5 -23 -16 -17 Q-32 -4 -21 10 Q-15 18 -5 16 Q-12 5 -9 -5 Q-11 -16 -6 -30Z',
    'M-6 -30 Q12 -24 18 -14 Q27 0 17 10 Q8 18 -5 16 Q-13 6 -9 -6 Q-9 -18 -6 -30Z'
  ];
</script>

{#if step === 3}
  {@const reach = ease(p,.04,.22)-ease(p,.74,.94)}
  {@const run = ease(p,.18,.28)-ease(p,.71,.81)}
  {@const swish = Math.sin(part(p,.23,.74)*Math.PI*4)*run}
  {@const cx = 179 - 24*reach + 8*swish}
  {@const cy = 125-7*reach}
  <g transform="translate({cx} {cy}) rotate({-4*swish})">
    <g transform="scale(1.17 1.08)">{@render sieve()}</g>
    {#each tubers as [x,y,a],i (x)}
      <g transform="translate({x} {y-5}) rotate({a+6*swish}) scale(.72 .71)">
        {@render potato()}
        <path d="M-23 -7 q-3 5 -1 7 q4 1 1 -7Z M1 -10 q-3 5 -1 7 q4 1 1 -7Z M17 0 q-2 4 0 5 q3 -1 0 -5Z" fill="#b3d8d6" stroke="#77a7ad" stroke-width="1" opacity={ease(p,.22+i*.035,.4+i*.035)} />
      </g>
    {/each}
    <path d="M-65 6 Q-53 15 -26 17 M-19 18 Q32 21 59 11" fill="none" stroke="#d5ded6" stroke-width="3.5" />
    {#each [-34,-11,11,30] as dx,i (dx)}
      {@const fall = (p*5+i*.247)%1}
      <path d="M{dx} {34+fall*17} q-2 4 0 5 q3 -1 0 -5Z" fill="#a6ced2" stroke="none" opacity={(ease(p,.24,.34)-ease(p,.82,.97))*Math.sin(Math.PI*fall)} />
    {/each}
  </g>
  {@render shower(156,31,61,run)}
{:else if step === 4}
  {@const clock = part(p,.038,.928)*(last+1)}
  {@const cut = Math.min(last,Math.floor(clock))}
  {@const phase = clock-cut}
  {@const completed = cut + Number(phase>=.54)}
  {@const down = ease(phase,.06,.54)-ease(phase,.6,.87)}
  {@const next = Math.min(cut+1,last)}
  {@const bladeX = mix(edges[cut+1],edges[next+1],ease(phase,.78,1))}
  {@render board()}
  <defs>
    <g id="{id}-potato" transform={body}>{@render potato()}</g>
    <mask id="{id}-outline" x="140" y="77" width="124" height="70" maskUnits="userSpaceOnUse" style="mask-type:alpha"><use href="#{id}-potato" /></mask>
    <clipPath id="{id}-uncut"><rect x={completed ? edges[completed] : 140} y="77" width="124" height="70" /></clipPath>
  </defs>
  {#if completed <= last}
    <use href="#{id}-potato" clip-path="url(#{id}-uncut)" />
    {#if completed>0}
      <ellipse cx={edges[completed]} cy="112" rx="4" ry="31" fill="#f8e4ae" stroke="#ba9960" stroke-width="1.1" mask="url(#{id}-outline)" />
    {/if}
  {/if}
  {#each slices as right,i (right)}
    {#if i < completed || (i===last+1 && completed>last)}
      {@const release = ease(clock,Math.min(i,last)+.54,Math.min(i,last)+.97)}
      {@const center = (edges[i]+right)/2}
      {@const size = .40+.60*Math.sin(Math.PI*(i+.5)/slices.length)}
      {@const x = mix(center,52+17.9*i,release)}
      {@const y = mix(112,132-6*size,release)}
      {#if release<1}
        <clipPath id="{id}-slice{i}"><rect x={edges[i]} y="76" width={right-edges[i]} height="74" /></clipPath>
        <g transform="translate({x-center} {y-112})" opacity={1-release}><use href="#{id}-potato" clip-path="url(#{id}-slice{i})" /></g>
      {/if}
      <g transform="translate({x} {y}) rotate({mix(-79,-27+(i%3)*3,release)}) scale({1.18*size})" opacity={release}>
        {@render round()}
      </g>
    {/if}
  {/each}
  {#if p<1}
    <g opacity={1-ease(p,.928,1)}><ChefKnife transform={`translate(${bladeX} ${84+57*down-2*ease(p,.928,1)}) rotate(-104) scale(.60) translate(48 22)`} /></g>
  {/if}
{:else if step === 5}
  {@render board()}
  {#each [106,215] as x,i (x)}
    {@const t = part(p,i*.46,.47+i*.47)}
    <g transform="translate({x} {119+i*1.5}) rotate({i ? 9 : -8})">
      {@render whole('garlic')}
      {#each skins as d,k (d)}
        {@const curl = ease(t,.14+.33*k,.57+.33*k)}
        <g transform="translate({(k ? 31 : -29)*curl} {12*curl-10*Math.sin(Math.PI*curl)}) rotate({(k ? 47 : -39)*curl}) scale({1-.49*curl} {1-.23*curl})">
          <path {d} fill={k ? '#d5b6a2' : '#cda693'} stroke="#9d7567" stroke-width="1.4" />
          <path d={k ? 'M-2 -23 Q15 -12 14 2 M2 -19 Q8 -11 9 -5' : 'M-11 -14 Q-21 -6 -16 7'} fill="none" stroke="#f1d7bc" stroke-width="1.5" />
        </g>
      {/each}
      {#if t>0 && t<1}
        {@const side = ease(t,.44,.55)}
        {@const peel = ease(t,.14+.33*side,.45+.33*side)}
        <g opacity={ease(t,0,.1)-ease(t,.86,1)}><ChefKnife transform={`translate(${-8+8*side+mix(-20,25,side)*peel} ${-21+19*peel}) rotate(-48) scale(.49) translate(48 22)`} /></g>
      {/if}
    </g>
  {/each}
{/if}

