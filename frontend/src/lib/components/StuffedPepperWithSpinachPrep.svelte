<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import PepperPrep from './StuffedPepperPrep.svelte';
  import RedPepperPrep from './RiceWithMincedMeatAndBroccoliPrep.svelte';
  import SpinachPrep from './PastaWithMincedMeatAndSpinachPrep.svelte';
  import { spoon } from './StuffedPepperFood.svelte';
  import { board, bowl, ease, mix, part, sieve } from './ZucchiniKitchen.svelte';
  import { pepperInterior, shower, towel, whole } from './RatatouilleFood.svelte';
  import { wetMark } from './TarbesSaladFood.svelte';
  import { morsel } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { cutPiece } from './SpaghettiAllaPuttanescaFood.svelte';

  let { step, progress: p, id }: { step: number; progress: number; id: string } = $props();
  const edges = [-22, -13, -4, 5, 14, 22];
  const oneClove = [0], twoCloves = [0,1];
</script>

{#snippet halveAndCore()}
  {@const clock = 2*part(p,.39,.985)}
  {@const i = Math.min(1,Math.floor(clock))}
  {@const f = clock-i}
  <RedPepperPrep step={3} progress={.53*part(p,0,.39)+.20*i+.19*part(f,.46,1)} />
  {#if p >= .39 && f < .46}
    <!-- The point travels around the seed-bearing pith before the spoon lifts it. -->
    {@const trim = ease(f,.08,.42)}
    {@const x = 128-17*Math.cos(Math.PI*trim)}
    {@const y = 117+(i ? 25 : -25)-10*Math.sin(Math.PI*trim)}
    <g opacity={ease(f,0,.07)-ease(f,.40,.46)}><ChefKnife transform={`translate(${x} ${y-17*(1-ease(f,.01,.09))}) rotate(${-54+23*trim}) scale(.51) translate(48 22)`} /></g>
  {/if}
{/snippet}

{#snippet rinseHalves()}
  {@const water = ease(p,.045,.095)-ease(p,.38,.43)}
  {@const apart = ease(p,.20,.31)}
  {@const toTowel = ease(p,.43,.57)}
  {@const firstPat = ease(p,.575,.655)-ease(p,.68,.74)}
  {@const secondPat = ease(p,.75,.83)-ease(p,.855,.94)}
  <ellipse cx="154" cy="139" rx="115" ry="34" fill="#b7ccca" stroke="#788f91" />
  <ellipse cx="154" cy="139" rx="106" ry="27" fill="#94afae" stroke="#8ba4a7" />
  <ellipse cx="155" cy="147" rx="12" ry="4" fill="#698589" stroke="#d5e0d6" />
  <g transform="translate(161 158) scale(2.02 1.55)">{@render towel(0)}</g>
  {#each [0,1] as i (i)}
    {@const across = .88*(i ? -1 : 1)}
    {@const x = mix(145+(i ? 88 : 0)-88*apart, i ? 214 : 108,toTowel)}
    {@const y = mix(111+(i?6:-4),150,toTowel)-19*Math.sin(Math.PI*toTowel)}
    {@const wet = (i?ease(p,.28,.37):ease(p,.10,.19))*(1-(i?ease(p,.81,.85):ease(p,.635,.675)))}
    <g transform="translate({x} {y}) rotate({across*6}) scale(.83 .68)">
      {@render pepperInterior(id,1,1)}
      <g opacity={wet}>{@render wetMark(-18,-5)}{@render wetMark(8,7)}{@render wetMark(20,-8)}</g>
    </g>
  {/each}
  {@render shower(148,30,73,water)}
  {#if p>.53 && p<.975}
    {@const move = ease(p,.675,.765)}
    <g transform="translate({108+106*move+42*ease(p,.91,.975)} {74+73*(firstPat+secondPat)}) rotate({-5+10*move}) scale(.83 {1-.23*(firstPat+secondPat)})" opacity={ease(p,.53,.58)-ease(p,.91,.975)}>{@render towel(.47*ease(p,.63,.67)+.53*ease(p,.805,.85))}</g>
  {/if}
{/snippet}

{#snippet washOrThaw()}
  <!-- Two stations: fresh leaves under running water; frozen spinach softening over a bowl. -->
  <g transform="translate(-21 39) scale(.66)"><SpinachPrep step={3} progress={part(p,.015,.85)} /></g>
  <path d="M159 61v95" stroke="#bdc6b0" stroke-width="1.3" stroke-dasharray="3 5" />
  {@const thaw = ease(p,.06,.47)}
  {@const push = ease(p,.46,.61)-ease(p,.65,.73)+ease(p,.74,.82)-ease(p,.85,.94)}
  {@const drained = .55*ease(p,.56,.67)+.45*ease(p,.79,.90)}
  <g transform="translate(228 147) scale(.76 .69)">{@render bowl()}
    {#if thaw>0}<ellipse rx={52*Math.sqrt(.42*thaw+.58*drained)} ry={11*Math.sqrt(.42*thaw+.58*drained)} fill="#94b3a5" stroke="#adcbc2" stroke-width="1.2" />{/if}
  </g>
  <g transform="translate(229 103) scale(.73 .78)">{@render sieve()}
    <g transform="translate(0 {-2-2*(1-thaw)}) scale({1+.12*thaw} {1-.28*thaw-.24*drained-.17*push})">
      <path d="M-34 -21 Q-34 -26 -27 -26 L22 -27 Q30 -28 32 -22 L36 -4 Q35 5 25 6 L-25 7 Q-35 7 -36 2Z" fill="#55784f" stroke="#425e46" opacity={1-thaw} />
      <path d="M-34 -3 Q-37 -9 -28 -12 Q-24 -20 -15 -15 Q-8 -22 1 -16 Q10 -22 16 -14 Q25 -17 29 -10 Q37 -8 34 -3 Q38 3 28 5 Q15 10 5 6 Q-9 10 -16 6 Q-30 9 -34 3Z" fill="#476b42" stroke="#3d583c" opacity={thaw} />
      {#each [-25,-13,-1,11,23] as x,i (x)}
        <g transform="translate({x} {-13+(i%2)*2}) rotate({i*34}) scale(.9)">{@render morsel('spinach',i,.85)}</g>
        <g transform="translate({x+2} 0) rotate({i*49}) scale(.74)">{@render morsel('spinach',i,.96)}</g>
      {/each}
      <g opacity={1-thaw} stroke="#d9efe8" stroke-width="1.7" fill="none"><path d="M-25 -22l7 7m-2 -8 2 8-7 -1m18 -10 1 7m-4 -5 7 3m16 -7 -3 8m-3 -5 7 2M21 -8l5 4" /></g>
    </g>
  </g>
  {#each [-10,1,13] as dx,i (dx)}
    {@const f = (p*5+i*.32)%1}
    <ellipse cx={229+dx} cy={131+15*f*f} rx="1.55" ry="2.8" fill="#9fc6c3" stroke="none" opacity={Math.sin(Math.PI*f)*(.35*thaw*(1-drained)+.9*push)} />
  {/each}
  {#if p>.40 && p<.97}<g transform="translate(229 {67+28*push}) rotate(4) scale(.82)" opacity={ease(p,.40,.47)-ease(p,.91,.97)}>{@render spoon()}</g>{/if}
{/snippet}

{#snippet clove(t:number, peeling:boolean, i:number)}
  {#if peeling}
    {@render whole('garlic')}
    {#each [0,1] as side (side)}
      {@const strip = ease(t,.08+.27*side,.59+.30*side)}
      <g transform="translate({(side ? 18 : -16)*strip} {-32*strip-6*Math.sin(Math.PI*strip)}) rotate({(side?58:-51)*strip}) scale(1 {1-.53*strip})">
        <path d={side?'M-6 -30Q9 -28 18 -13Q26 2 17 10Q7 18 -4 15Q-16 0 -6 -15Z':'M-6 -30Q-5 -23 -17 -16Q-32 -2 -17 13Q-9 19 -5 14Q-15 0 -7 -12Z'} fill={side?'#d1af99':'#b99283'} stroke="#967763" stroke-width="1.5" />
        <path d={side?'M-2 -23Q16 -8 12 6':'M-10 -15Q-22 -1 -14 10'} fill="none" stroke="#edd2b9" />
      </g>
    {/each}
    {#if t>0 && t<.96}<g opacity={ease(t,0,.06)-ease(t,.86,.96)}><ChefKnife transform={`translate(${-9+22*ease(t,.04,.57)} ${-20+24*ease(t,.36,.83)}) rotate(-49) scale(.50) translate(48 22)`} /></g>{/if}
  {:else}
    {@const cuts = part(t,.025,.92)*4}
    {@const n = Math.min(3,Math.floor(cuts))}
    {@const f = cuts-n}
    {@const done = n+Number(f>=.5)}
    {#if done<4}
      <clipPath id="{id}-bulb-{i}"><rect x={edges[done]} y="-32" width="56" height="58" /></clipPath>
      <g clip-path="url(#{id}-bulb-{i})">{@render whole('garlic')}</g>
    {/if}
    {#each edges.slice(0,-1) as left,col (left)}
      {#if col<done || done===4}
        {@const split = ease(cuts-Math.min(col,3),.50,.88)}
        {#each [0,1,2,3] as row (row)}
          {#if row>0 || (col>0 && col<4)}
            <g transform="translate({left+4+(col-2)*2.8*split} {-17+7*row+(col%2)*2+row*1.6*split}) rotate({row*19+col*13}) scale(1.34)">{@render cutPiece('garlic',row)}</g>
          {/if}
        {/each}
      {/if}
    {/each}
    {#if t>0 && t<.99}
      {@const x = mix(edges[n+1],edges[Math.min(4,n+2)],ease(f,.81,1))}
      {@const down = ease(f,.04,.50)-ease(f,.56,.81)}
      <g opacity={ease(t,0,.04)-ease(t,.92,.99)}><ChefKnife transform={`translate(${x} ${14-30*(1-down)}) rotate(-98) scale(.56) translate(48 22)`} /></g>
    {/if}
  {/if}
{/snippet}

{#snippet aromatics()}
  {@const peeling = step!==14}
  <g transform="translate(-12 36) scale(.78)"><OnionPrep action={peeling?'peel':'dice'} progress={part(p,0,.49)} /></g>
  <g transform="translate(234 79) scale(.51 .83) translate(-159 -123)">{@render board()}</g>
  {#each step===5 ? twoCloves : oneClove as i (i)}
    {@const count = step===5 ? 2 : 1}
    <g transform="translate({step===5 ? 209+i*51 : 234} {92-i*3}) rotate({i?8:-6}) scale(.85)">{@render clove(part(p,.49+.50*i/count,.49+.50*(i+1)/count),peeling,i)}</g>
  {/each}
{/snippet}

{#if step===1}{@render halveAndCore()}
{:else if step===2}{@render rinseHalves()}
{:else if step===3}{@render washOrThaw()}
{:else if step===4}<SpinachPrep step={5} progress={p} />
{:else if step===6}<PepperPrep action="chop" progress={p} {id} />
{:else}{@render aromatics()}{/if}
