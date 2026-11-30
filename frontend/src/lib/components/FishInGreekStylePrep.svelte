<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import { onionHalf } from './MejadraOnion.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { board, ease, mix, part, sieve } from './ZucchiniKitchen.svelte';
  import { leek, root, rootL, rootR, ring, strand, scatter } from './FishInGreekStyleFood.svelte';

  let {step, progress: p}: {step: number; progress: number} = $props();
  const id = $props.id();
  const roots = [0,1,2];
  const wash = [[89,129],[133,122],[176,122],[208,128],[157,139]];
  const peelSites = [[84,91],[185,93],[94,140]];
  const socks = [0,1,2,3,4,5,6,7];
  const sliceX = (i: number) => 137 + 16*i;
  const halves = [87,196];
  const edges = [-22,7,17,27,37,47,57,67,84];
  const sliverEnds = edges.slice(1);
  const cutsPerHalf = sliverEnds.length - 1;
  const onionX = (n: number) => halves[Math.floor(n/cutsPerHalf)] + sliverEnds[n%cutsPerHalf];
</script>

{#snippet washing()}
  {@const t = part(p,.03,.96)*wash.length}
  {@const n = Math.min(wash.length-1,Math.floor(t))}
  {@const f = t-n}
  {@const lift = ease(f,.01,.23)-ease(f,.72,.96)}
  {@const y = mix(wash[n][1],96,lift)}
  {@const water = ease(f,.18,.29)-ease(f,.69,.79)}
  <g transform="translate(148 132) scale(1.37 1)">{@render sieve()}</g>
  {#each wash as xy,i (xy)}
    {@const phase = part(t-i)}
    {@const raised = ease(phase,.01,.23)-ease(phase,.72,.96)}
    <g transform="translate({mix(xy[0],156,raised)} {mix(xy[1],96,raised)}) rotate({i<2 ? -27 : i===4 ? -12 : 0}) scale({i===4 ? .93 : .64})">
      {#if i<3}{@render root(i,true)}
      {:else if i===3}<path d="M-24 5 Q-25 -9 -12 -16 Q-4 -21 -3 -28 L0 -24 L6 -27 Q4 -18 13 -15 Q28 -7 25 6 Q23 19 3 21 Q-17 23 -24 5Z" fill="#c68c51" /><path d="M-9 -14 Q-18 0 -12 12 M-1 -16 Q-9 4 -2 17 M8 -15 Q19 -1 13 11" stroke="#e7ba77" fill="none" />
      {:else}{@render leek(ease(phase,.08,.28)-.35*ease(phase,.73,.96))}{/if}
      {#each [-13,4,16] as dx,j (dx)}<ellipse cx={dx} cy={j%2 ? 3 : -2} rx="2.6" ry="1.7" fill="#816948" stroke="none" opacity={1-ease(phase,.30,.67)} />{/each}
    </g>
  {/each}
  {@render shower(159,34,y-47,water)}
  {#each [0,1,2,3,4,5] as i (i)}
    {@const f = (p*5+i/6)%1}
    <path d="M0 -2 q-3 3 -2 5 q2 2 3 -1Z" transform="translate({156+(i%3-1)*(4+8*f)} {y+5+24*f})" fill="#9acdd1" stroke="none" opacity={water*(1-f)} />
  {/each}
{/snippet}

{#snippet peeling()}
  {@const strokes = part(p,.025,.66)*3}
  {@render board()}
  {#each peelSites as xy,k (xy)}
    {@const pass = ease(strokes-k,.08,.8)}
    {@const blade = mix(rootR[k],rootL[k],pass)}
    <g transform="translate({xy[0]} {xy[1]}) rotate({k===1 ? -5 : 0})">
      {@render root(k,false)}
      {#if pass<1}<clipPath id="{id}-skin{k}"><rect x="-48" y="-31" width={Math.max(0,blade+48)} height="65" /></clipPath><g clip-path="url(#{id}-skin{k})">{@render root(k,true)}</g>{/if}
      {#if pass>0}
        <path d="M{rootR[k]} 3 q8 8 -1 12 q-7 9 {-12-14*pass} 5 q-9 -2 -12 2" pathLength="1" stroke-dasharray="{pass} 2" stroke={['#be763b','#bda06b','#9b8261'][k]} stroke-width="4.7" fill="none" />
      {/if}
      {#if strokes>=k && strokes<k+1 && p<.66}<g transform="translate({blade} {-17*(1-ease(strokes-k,0,.08)+ease(strokes-k,.81,1))-1}) rotate(-69) scale(.77)">{@render peeler()}</g>{/if}
    </g>
  {/each}
  <g transform="translate(134 60) scale(.56)"><OnionPrep action="peel" progress={part(p,.64,.98)} /></g>
{/snippet}

{#snippet onionSlivers()}
  {@const t = part(p,.045,.93)*2*cutsPerHalf}
  {@const n = Math.min(2*cutsPerHalf-1,Math.floor(t))}
  {@const phase = t-n}
  {@const done = n+Number(phase>=.54)}
  {@const down = ease(phase,.06,.54)-ease(phase,.60,.82)}
  {@const x = mix(onionX(n),onionX(Math.min(n+1,2*cutsPerHalf-1)),ease(phase,.82,1))}
  {@render board()}
  {#each halves as left,h (left)}
    {@const cut = Math.max(0,Math.min(cutsPerHalf,done-h*cutsPerHalf))}
    <g transform="translate({left} 126)">
      {#if cut<cutsPerHalf}
        {@const a = edges[cut]}
        <clipPath id="{id}-onion{h}"><path d="M{a} 8 Q{a+17} -16 {a+4} -52 H90 V8Z" /></clipPath>
        <g clip-path="url(#{id}-onion{h})">{@render onionHalf()}</g>
      {/if}
      {#each sliverEnds as b,i (b)}
        {#if i<cut || cut===cutsPerHalf}
          {@const a = edges[i]}
          {@const fall = ease(t-h*cutsPerHalf-Math.min(i,cutsPerHalf-1),.54,.99)}
          {@const mid = (Math.max(0,a)+Math.min(74,b))/2}
          <clipPath id="{id}-sliver{h}-{i}"><path d="M{a} 8 Q{a+17} -16 {a+4} -52 H{b+4} Q{b+17} -16 {b} 8Z" /></clipPath>
          <g transform="translate({(-23+13*i-mid)*fall} {(i%2 ? 23 : 8)*fall}) rotate({-36*fall} {mid} 0)">
            <g clip-path="url(#{id}-sliver{h}-{i})">{@render onionHalf()}</g>
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  <ChefKnife transform="translate({x} {128-41*(1-down)}) rotate({-90-28*(1-down)}) scale(.64) translate(48 22)" />
{/snippet}

{#snippet grating()}
  {@const t = part(p,.035,.94)*3}
  {@render board()}
  <BoxGrater />
  {#each roots as k (k)}
    {@const f = part(t-k)}
    {@const rub = part(f,.17,.94)}
    {@const bob = (1-Math.cos(rub*Math.PI*6))/2}
    {@const edge = mix(rootR[k],rootL[k],rub)}
    {@const y = 71+46*bob}
    {@const at = ease(f,0,.17)}
    {#if f<.94}
      <g transform="translate({mix(75,177-11*bob-edge*.81,at)} {mix(94+k*28,y,at)}) rotate({-5*(1-at)}) scale(.81)">
        <clipPath id="{id}-grate{k}"><rect x="-48" y="-32" width={edge+48} height="65" /></clipPath>
        <g clip-path="url(#{id}-grate{k})">{@render root(k,false)}</g>
      </g>
    {/if}
    {#each scatter.slice(0,16) as s (s.i)}
      {@const fall = part(rub,(s.i+.3)/18,(s.i+.3)/18+.1)}
      {#if fall>0}<g transform="translate({mix(163,159+(k-1)*21+s.x*68,fall)} {mix(125,156+s.y*19,fall)}) rotate({mix(69,s.angle,fall)}) scale(.82)">{@render strand(k===0 ? s.i%4 : 4+k)}</g>{/if}
    {/each}
  {/each}
{/snippet}

{#snippet leekRounds()}
  {@const t = part(p,.045,.93)*7}
  {@const n = Math.min(6,Math.floor(t))}
  {@const f = t-n}
  {@const done = n+Number(f>=.52)}
  {@const down = ease(f,.08,.52)-ease(f,.59,.79)}
  {@const x = mix(sliceX(n+1),sliceX(Math.min(n+2,7)),ease(f,.80,1))}
  {@render board()}
  {#if done<7}
    <clipPath id="{id}-leek"><rect x={done ? sliceX(done) : 126} y="90" width="145" height="58" /></clipPath>
    <g clip-path="url(#{id}-leek)">
      <path d="M137 102 Q183 103 220 100 L261 98 Q269 102 265 126 L137 129Z" fill="#e6e9c5" stroke="#99a57b" />
      <path d="M139 108 Q209 108 262 103 M139 121 Q215 120 262 114" fill="none" stroke="#c2cda1" stroke-width="2.6" />
      <ellipse cx="137" cy="115" rx="6" ry="13.5" fill="#ececca" stroke="#a0af7e" />
      <ellipse cx="137" cy="115" rx="3.4" ry="9" fill="none" stroke="#bdc89d" stroke-width="1.5" />
    </g>
    {#if done>0}<ellipse cx={sliceX(done)} cy="115" rx="3" ry="12.3" fill="#eef0cf" stroke="#b2bc91" stroke-width="1.3" />{/if}
  {/if}
  {#each socks as i (i)}
    {#if i<done || done===7}
      {@const fall = ease(t-Math.min(i,6),.52,.98)}
      <g transform="translate({mix(sliceX(i)+7,51+31*i,fall)} {115+19*fall+4*(i%2)*fall}) rotate({-6*fall}) scale({.52+.48*fall} {1.38-.36*fall})">{@render ring()}</g>
    {/if}
  {/each}
  <ChefKnife transform="translate({x} {128-41*(1-down)}) rotate({-90-28*(1-down)}) scale(.64) translate(48 22)" />
{/snippet}

{#if step===2}{@render washing()}
{:else if step===3}{@render peeling()}
{:else if step===4}{@render onionSlivers()}
{:else if step===5}{@render grating()}
{:else if step===6}{@render leekRounds()}{/if}
