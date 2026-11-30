<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep, { peeledOnion } from './OnionPrep.svelte';
  import { onionHalf } from './MejadraOnion.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { tongs, shaker } from './KatsuCoating.svelte';
  import { rack, portion, sections } from './RoastedPorkRibsWithOnionFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const onionX = [105, 235];
  const edges = [-34, -16, -5, 6, 17, 34];
  const curls = [0,1,2,3,4];
  const cutsPerHalf = curls.length - 1;
  const cuts = 4 * cutsPerHalf;
  const grains = Array.from({length: 18}, (_, i) => ({x: -18 + (i*13)%37, y: -11 + i*7%22, i}));
  function slice(left: number, right: number) {
    return `M${left-4} 26 L${left+8} -40 H${right+8} L${right-4} 26Z`;
  }
  function onionsOnBoard(a: number, b: number) {
    return `translate(${a} ${b}) scale(.70 .46) translate(-37 0)`;
  }
  function bladeSite(cut: number) {
    const half = Math.floor(cut / cutsPerHalf);
    return {
      x: onionX[Math.floor(half / 2)] + (half % 2 ? 0 : 7) + edges[cut % cutsPerHalf + 1],
      y: half % 2 ? 149 : 111,
    };
  }
</script>

{#snippet cuttingRack()}
  {@const t = part(p,.055,.9)*3}
  {@const k = Math.min(2,Math.floor(t))}
  {@const f = t-k}
  {@const down = ease(f,.07,.53)-ease(f,.63,.88)}
  {@const done = k+Number(f>=.53)}
  {@render board()}
  <defs><g id="{id}-rack">{@render rack(4)}</g></defs>
  <g transform="translate(64 121)">
    {#if done < 3}
      <clipPath id="{id}-uncut"><path d={slice(done ? done*48 : -12,210)} /></clipPath>
      <use href="#{id}-rack" clip-path="url(#{id}-uncut)" />
    {/if}
    {#each sections as i (i)}
      {#if i < done || done === 3}
        {@const free = ease(t,Math.min(i,2)+.53,Math.min(i,2)+.95)}
        <clipPath id="{id}-rib-{i}"><path d={slice(i ? i*48 : -12,i===3 ? 210 : (i+1)*48)} /></clipPath>
        <g transform="translate({(i===3 ? 4 : -8*(3-i))*free} {2*free})"><use href="#{id}-rack" clip-path="url(#{id}-rib-{i})" /></g>
      {/if}
    {/each}
  </g>
  <ChefKnife transform="translate({61+48*(1+k+Number(k<2)*ease(f,.85,1))+11*(1-down)} {141-58*(1-down)}) rotate({-81+22*ease(p,.92,1)}) scale(.59) translate(48 22)" />
{/snippet}

{#snippet season()}
  {@const front = part(p,0,.33)}
  {@const back = part(p,.65,.98)}
  {@const turn = part(p,.33,.65)*4}
  {@render board()}
  {#each sections as i (i)}
    {@const flip = ease(turn-i,.12,.76)}
    {@const lift = Math.sin(Math.PI*flip)}
    {@const x = 65+i*62}
    {@const t = flip < .5 ? front : back}
    <g transform="translate({x} {123-17*lift}) scale(1 {1-.86*lift})">
      {@render portion(0,flip>=.5,0)}
      {#each grains as g (g.i)}
        {@const start = .12+.63*(i*62+g.x+20)/226}
        {@const drop = ease(t,start,start+.11)}
        {#if drop > 0}
          <ellipse cx={g.x} cy={mix(-57,g.y,drop*drop)} rx={g.i%2 ? 1.15 : 1.35} ry="1.05" fill={g.i%2 ? '#3d3630' : '#f5ead0'} stroke={g.i%2 ? '#554335' : '#bfae8d'} stroke-width=".45" />
        {/if}
      {/each}
    </g>
    {#if turn>i && turn<i+1}
      {@const jaw = ease(turn-i,0,.13)-ease(turn-i,.79,.98)}
      <g transform="translate({x+4} {118-16*lift-22*(1-jaw)}) scale(.63)" opacity={Math.min(1,jaw*3)}>{@render tongs(1-jaw)}</g>
    {/if}
  {/each}
  {#if p <= .33 || p >= .65}
    {@const t = p <= .33 ? front : back}
    {@const x = mix(44,268,part(t,.12,.77))}
    <g opacity={1-ease(t,.79,.96)}>
      <g transform="translate(-9 -3) scale(1 .99)">{@render shaker(x,false,t)}</g>
      <g transform="translate(10 5)">{@render shaker(x,true,t+.12)}</g>
    </g>
  {/if}
{/snippet}

{#snippet halveAndSlice()}
  {@const halving = part(p,.025,.27)*2}
  {@const time = part(p,.28,.96)*cuts}
  {@const cut = Math.min(cuts-1,Math.floor(time))}
  {@const phase = time-cut}
  {@const pressed = ease(phase,.08,.54)-ease(phase,.65,.88)}
  {@render board()}
  {#each onionX as x, h (x)}
    {@const opened = ease(halving-h,.44,.95)}
    {@const settled = ease(opened,.7,1)}
    {#each [0,1] as side (side)}
      {@const firstCut = (2*h+side)*cutsPerHalf}
      {@const completed = Math.min(cutsPerHalf,Math.max(0,Math.floor(time+.46)-firstCut))}
      {@const cx = x+(side ? 0 : 7)}
      {@const cy = side ? 149 : 111}
      {#if settled < 1}
        <clipPath id="{id}-bulb-{h}-{side}"><rect x={side ? 148 : 100} y="72" width="48" height="84" /></clipPath>
        <g transform="translate({mix(x,cx,opened)} {mix(120,cy,opened)}) rotate({(side ? -90 : 90)*opened}) scale(.74) translate(-148 -116)" opacity={1-settled}>
          <g clip-path="url(#{id}-bulb-{h}-{side})">{@render peeledOnion()}</g>
        </g>
      {/if}
      {#if settled > 0}
        <g transform="translate({cx} {cy})" opacity={settled}>
          {#if completed<cutsPerHalf}
            <clipPath id="{id}-onion-{h}-{side}"><path d={slice(edges[completed],40)} /></clipPath>
            <g clip-path="url(#{id}-onion-{h}-{side})"><g transform={onionsOnBoard(0,0)}>{@render onionHalf()}</g></g>
          {/if}
          {#each curls as i (i)}
            {#if i<completed || completed===cutsPerHalf}
              {@const release = ease(time,firstCut+Math.min(i,cutsPerHalf-1)+.54,firstCut+Math.min(i,cutsPerHalf-1)+.96)}
              {@const mid = (edges[i]+edges[i+1])/2}
              {@const dx = (21-(4-i)*17-mid)*release}
              {@const arch = 10+Math.sin((i+.5)*Math.PI/5)*6}
              <clipPath id="{id}-slice-{h}-{side}-{i}"><path d={slice(edges[i],edges[i+1])} /></clipPath>
              <g transform="translate({dx} {2*release})">
                {#if release<1}<g clip-path="url(#{id}-slice-{h}-{side}-{i})" opacity={1-release}><g transform={onionsOnBoard(0,0)}>{@render onionHalf()}</g></g>{/if}
                <g transform="translate({mid} 0) rotate({-18*release}) scale({arch/10} {1+.1*(i%2)})" opacity={release}>
                  <path d="M-9 1 C-10 -5 -5 -13 1 -14 Q11 -11 10 0 Q7 -7 1 -9 Q-5 -8 -9 1Z" fill="#fff1ce" stroke="#9e7f50" stroke-width="1.15" />
                  <path d="M-6 2 Q-4 -6 1 -7 Q7 -6 7 0 Q1 -6 -6 2Z" fill="#fff1ce" stroke="#ad8f64" stroke-width=".95" />
                </g>
              </g>
            {/if}
          {/each}
        </g>
      {/if}
    {/each}
  {/each}
  {#if p<.28}
    {@const k = Math.min(1,Math.floor(halving))}
    {@const f = halving-k}
    {@const contact = ease(f,.03,.44)-ease(f,.53,.78)}
    {@const move = ease(p,.25,.28)}
    <ChefKnife transform="translate({mix(onionX[k]+(k===0 ? 130*ease(f,.77,1) : 0),bladeSite(0).x+6,move)} {mix(141-56*(1-contact),82,move)}) rotate({-89+8*move}) scale({.59-.03*move}) translate(48 22)" />
  {:else}
    {@const here = bladeSite(cut)}
    {@const next = bladeSite(Math.min(cuts-1,cut+1))}
    {@const move = ease(phase,.86,1)}
    <ChefKnife transform="translate({mix(here.x,next.x,move)+6*(1-pressed)} {mix(here.y,next.y,move)-29*(1-pressed)}) rotate({-81+18*ease(p,.96,1)}) scale(.56) translate(48 22)" />
  {/if}
{/snippet}

{#if step===1}{@render cuttingRack()}
{:else if step===2}{@render season()}
{:else if step===3}
  {#each [0,1] as i (i)}
    <g transform="translate({i ? 95 : -1} {i ? 64 : -22}) scale(.65)"><OnionPrep action="peel" progress={part(p,i*.5,.5+i*.5)} /></g>
  {/each}
{:else if step===4}{@render halveAndSlice()}{/if}
