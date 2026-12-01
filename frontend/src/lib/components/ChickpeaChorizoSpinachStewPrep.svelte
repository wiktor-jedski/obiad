<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import Cloves from './MeatballsInTomatoSauceWithMozzarellaAlliums.svelte';
  import { carrot, carrotShape } from './BeefStewFood.svelte';
  import { pea } from './ChickenCouscousFood.svelte';
  import { spinach } from './ChickenGratinFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { board, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const celery = 'M1 -6 Q36 -3 91 -8 Q123 -12 146 -12 Q154 -11 153 -4 L151 7 Q145 12 135 7 Q76 12 8 9 Q0 8 1 -6Z';
  const link = 'M1 -7 Q1 -17 13 -17 C50 -14 92 -8 139 -17 Q151 -20 154 -8 Q158 6 148 13 C106 24 61 24 12 17 Q0 16 1 -7Z';
  const roots = [{kind: 'celery', y: 101, lane: 3.4}, {kind: 'carrot', y: 144, lane: 4.5}] as const;
  const sausage = [{kind: 'chorizo', y: 123, lane: 5.3}] as const;
  const narrow = Array.from({length: 14}, (_, i) => i), wide = narrow.slice(0, 8);
  const legumes = sites(35), leaves = sites(11);
  const focus = $derived(ease(p,.405,.53)-ease(p,.925,.99));
  const bars = $derived(step === 2 ? roots : sausage);
  const columns = $derived(step === 2 ? narrow : wide);
  const width = $derived(157 / columns.length);
  const score = $derived(bars.length*2*part(p,.035,.36));
  const chops = $derived((columns.length-1)*part(p,.39,.945));
</script>

{#snippet dice()}
  {@const pass = Math.min(bars.length*2-1,Math.floor(score))}
  {@const beat = score-pass}
  {@const xrun = part(beat,.07,.71)-ease(beat,.75,1)}
  {@const k = Math.min(columns.length-2,Math.floor(chops))}
  {@const f = chops-k}
  {@render board()}
  <defs>
    {#each bars as b (b.kind)}
      <clipPath id="{id}-outline-{b.kind}">
        {#if b.kind==='carrot'}<path d={carrotShape} transform="scale(1.09 1)"/>
        {:else}<path d={b.kind==='celery'?celery:link}/>{/if}
      </clipPath>
      <g id="{id}-{b.kind}">
        {#if b.kind==='carrot'}<g transform="scale(1.09 1)">{@render carrot()}</g>
        {:else if b.kind==='celery'}
          <path d={celery} fill="#b2ce80" stroke="#708b50"/>
          <path d="M4 -3 Q50 1 144 -8 M5 1 Q50 6 146 -3 M8 6 Q56 9 143 2" stroke="#dfeba8" stroke-width="1.7" fill="none"/>
          <path d="M144 -11 Q148 -6 153 -9 L151 7 Q147 10 143 6Z" fill="#d5e6a1" stroke="#88a46b"/>
        {:else}
          <path d={link} fill="#a4402e" stroke="#733626"/>
          <path d="M18 -12 Q42 -9 58 -8 M66 -7 Q95 -3 118 -10 M130 -10 l10 -3 M27 13q17 4 34 3 M89 15 q9 -1 20 -4" stroke="#d6734d" stroke-width="2.7" fill="none"/>
          <ellipse cx="8" rx="6.6" ry="15.8" fill="#cf7653" stroke="#843d2b"/>
          <path d="m7 -9 2 1m-6 4 2 .8m3 2 2 1m-4 3 2 1m0 4 1 -1" stroke="#f1c99b" stroke-width="2.2"/>
        {/if}
      </g>
    {/each}
  </defs>
  {#each bars as b, bi (b.kind)}
    {#each [-1,0,1] as lane (lane)}
      {@const top = lane===-1?-26:lane===0?-b.lane:b.lane}
      {@const bottom = lane===1?26:lane===0?b.lane:-b.lane}
      {@const slit = bi*2+Number(lane===1)}
      {@const dy = lane*3.1*ease(score,slit+.71,slit+.86)}
      {@const hit = .06+.62*(b.y+Math.min(bottom,b.kind==='chorizo'?21:14)+dy-70)/99}
      {@const cut = Math.min(columns.length-1,Math.floor(chops+1-hit))}
      <g transform="translate(84 {b.y+dy})">
        {#if cut<columns.length-1}
          <clipPath id="{id}-rest-{bi}-{lane}"><rect x={cut*width-1.6} y={top} width={158.6-cut*width} height={bottom-top}/></clipPath>
          <use href="#{id}-{b.kind}" clip-path="url(#{id}-rest-{bi}-{lane})"/>
        {/if}
        {#each columns as c (c)}
          {#if c<cut || cut===columns.length-1}
            {@const start = c*width-1.6}
            {@const loose = ease(chops-Math.min(c,columns.length-2),hit,hit+.17)}
            {@const mid = start+width/2}
            {@const cy = lane*(b.kind==='chorizo'?11:6)}
            {@const phase = 2*c+lane*3.2}
            {@const dx = -8-.26*mid+lane*3+5*Math.sin(phase)}
            {@const dyBit = lane*2.3+3.6*Math.cos(phase)}
            {@const depth = (b.kind==='chorizo'?3:1.9)*loose}
            <clipPath id="{id}-bit-{bi}-{lane}-{c}"><rect x={start} y={top} {width} height={bottom-top}/></clipPath>
            <g transform="translate({dx*loose} {dyBit*loose}) rotate({(28*Math.sin(phase+.8)+lane*7)*loose} {mid} {cy})">
              <g transform="translate(0 {depth})" clip-path="url(#{id}-outline-{b.kind})">
                <rect x={start} y={top} {width} height={bottom-top} fill={b.kind==='celery'?'#809653':b.kind==='carrot'?'#bc6d30':'#703726'} stroke="none"/>
              </g>
              <g clip-path="url(#{id}-bit-{bi}-{lane}-{c})">
                <use href="#{id}-{b.kind}"/>
                <g clip-path="url(#{id}-outline-{b.kind})" opacity={loose}>
                  <path d="M{start} {top}h{width}v2.5l{-width} 1Z" fill={b.kind==='celery'?'#dce9a8':b.kind==='carrot'?'#ffbf6a':'#d4825c'} stroke="none"/>
                  <path d="M{start+width-1} {top}v{bottom-top}" stroke={b.kind==='celery'?'#87a265':b.kind==='carrot'?'#c87637':'#753629'} stroke-width="2"/>
                  {#if b.kind==='chorizo'}<path d="m{start+4} {lane===-1?-9:lane===1?12:-2} 2.4 .8m4 -1 1.4 1.4" fill="none" stroke="#f6ca9e" stroke-width="1.9"/>{/if}
                </g>
              </g>
            </g>
          {/if}
        {/each}
      </g>
    {/each}
    {#if score<2*bars.length && Math.floor(pass/2)===bi}
      <g transform="translate(84 {b.y})" clip-path="url(#{id}-outline-{b.kind})"><path d="M0 {pass%2? b.lane:-b.lane}h{157*part(beat,.07,.71)}" stroke="#774b36" stroke-width="1.1" opacity={1-ease(beat,.7,.82)}/></g>
    {/if}
  {/each}
  {#if p<.38}
    {@const b = bars[Math.floor(pass/2)]}
    {@const next = bars[Math.min(bars.length-1,Math.floor((pass+1)/2))]}
    {@const y = mix(b.y+(pass%2?b.lane:-b.lane),next.y+(pass%2?-next.lane:next.lane),ease(beat,.75,1))}
    <g opacity={1-ease(p,.36,.38)}><ChefKnife transform="translate({82+159*xrun} {y-16*Math.sin(Math.PI*part(beat,.71,1))-15*(1-ease(p,0,.035))}) rotate(174) scale(.57) translate(48 22)"/></g>
  {:else if p<.99}
    {@const tipY = 70+99*(part(f,.06,.68)-ease(f,.70,.90))}
    <g opacity={ease(p,.38,.395)-ease(p,.945,.99)}><ChefKnife transform="translate({82.4+width*(k+1+Number(k<columns.length-2)*ease(f,.88,1))} {tipY}) rotate(-105) scale(.56) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet rinse()}
  {@const swap = ease(p,.435,.56)}
  <path d="M15 152Q18 143 40 141H277Q298 141 304 152L299 169Q296 181 274 183H49Q20 184 18 174Z" fill="#a6babb" stroke="#657d80"/>
  <path d="M23 154Q28 147 47 147H276Q293 147 296 154L290 168Q282 176 266 176H55Q36 177 29 169Z" fill="#7f999d" stroke="#8ba4a7"/>
  {#each [false,true] as greens (greens)}
    {@const t = greens?part(p,.565,.985):part(p,.015,.43)}
    {@const x = greens?mix(254,148,swap):mix(148,64,swap)}
    {@const size = greens?mix(.51,.87,swap):mix(.87,.51,swap)}
    {@const y = 116-13*ease(t,.57,.84)+8*(greens?1-swap:swap)}
    {@const run = ease(t,.17,.28)-ease(t,.66,.97)}
    {#each [-19,-6,9,21] as dx, i (dx)}
      {@const fall = (p*9+i*.26)%1}
      <path d="M{x+dx*size} {y+32*size+fall*22}q-1 2 -1 5" fill="none" stroke="#a0d4df" stroke-width="2.2" opacity={run*Math.sin(Math.PI*fall)}/>
    {/each}
    <g transform="translate({x} {y}) scale({size})">
      <g transform="scale({greens?1:-1} .89)">{@render sieve()}</g>
      {#each (greens?leaves:legumes) as s (s.i)}
        <g transform="translate({s.x*(greens?38:48)} {s.y*(greens?7:6)-3}) rotate({s.angle}) scale({greens?.86:1.04})">{#if greens}{@render spinach(0)}{:else}{@render pea()}{/if}</g>
      {/each}
    </g>
  {/each}
  {@const flow = ease(p,.045,.095)-ease(p,.246,.286)+ease(p,.593,.645)-ease(p,.811,.854)}
  {@render shower(152,39,62,flow)}
{/snippet}

{#if step===1}
  <g transform="translate({mix(109,91,focus)} {mix(143,156,focus)}) scale({mix(.78,.63,focus)}) translate(-160 -120)" class:parked={p>=.405}>
    <OnionPrep action="dice" progress={part(p,.015,.405)}/>
  </g>
  <g transform="translate({mix(229,212,focus)} {mix(73,86,focus)}) scale({mix(.64,.77,focus)}) translate(-160 -120)" class:parked={p<.52}>
    <Cloves step={7} progress={part(p,.52,.985)}/>
  </g>
{:else if step===2 || step===3}{@render dice()}
{:else if step===4}{@render rinse()}{/if}

<style>
  .parked :global(g[stroke='#342d27']) { display: none; }
</style>
