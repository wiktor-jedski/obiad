<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './OmeletWithHamAndVegetablesPrep.svelte';
  import { eggSheet, seasoning, flecks, layers, layer } from './OmeletWithHamAndVegetablesFood.svelte';
  import MeasuredOil from './ChickenLiverWithChickpeasPan.svelte';
  import Skillet from './Skillet.svelte';
  import { burner, counterBase, panToCounter } from './CarbonaraFood.svelte';
  import { pistoOil } from './PistoPan.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { bowl, part, ease, mix } from './ZucchiniKitchen.svelte';

  let {step, progress: p}: {step: number; progress: number} = $props();
  const id = $props.id();
  const bubbles = [[-70,-4],[-55,11],[-20,-14],[4,20],[63,-8],[74,4],[33,12]];
  const groups = [0,2,6,11,12];
  const firstSide = .78;
  // Project rotation about the long diameter onto the shallow plane of the skillet.
  function projection(turn: number) { return Math.cos(Math.PI*turn)-1.48*Math.sin(Math.PI*turn); }
</script>

{#snippet pan(film = 1)}
  <Skillet metalHandle />
  {#if film<1}<g opacity={1-film}>{@render pistoOil(1)}</g>{/if}
  {#if film>0}
    <ellipse cx="146" cy="120" rx="93" ry="29" fill="#c4aa69" opacity={.2*film} stroke="none" />
    <path d="M66 126 q9 8 25 10 M192 102 q13 3 19 7" fill="none" stroke="#dac891" stroke-width="1.6" opacity={.6*film} />
  {/if}
{/snippet}

{#snippet pour()}
  {@const tip = ease(p,.035,.19)-ease(p,.54,.73)}
  {@const sent = ease(p,.18,.53)}
  {@const caught = ease(p,.235,.58)}
  {@const spread = ease(p,.49,.95)}
  {@const roll = Math.sin(spread*2*Math.PI)*9.5}
  {@const out = ease(p,.57,.79)}
  {@const head = part(p,.17,.238)}
  {@const tail = part(p,.52,.587)}
  {@render burner(146,169,.8)}
  <g transform="rotate({roll} 146 120)">
    {@render pan(spread)}
    {#if caught>0}<g transform="translate({mix(135,146,spread)+roll*.98} {120-3*Math.sin(spread*Math.PI)}) scale({Math.sqrt(caught)*(.52+.48*spread)} {Math.sqrt(caught)*(.67+.33*spread)})">
      {@render eggSheet(0,0)}
    </g>{/if}
  </g>
  {#if head>tail}
    <path d="M126 73 Q132 83 135 119" stroke="#bd8938" fill="none" stroke-width={5+2*Math.sin(sent*Math.PI)} pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} />
    <path d="M126 73 Q132 83 135 119" stroke="#f2bd50" fill="none" stroke-width={3+2*Math.sin(sent*Math.PI)} pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} />
  {/if}
  {#if out<1}<g opacity={1-out} transform="translate({126-5*out} {61+12*tip-16*out}) rotate({31*tip}) scale(.79) translate(-71 0)">
    {@render bowl()}
    {#if sent<1}<g transform="translate({65*sent} 0) scale({1-sent} {1-.78*sent})">
      <ellipse rx="64" ry="13" fill="#efbf53" stroke="#b88c42" stroke-width="1.1" />
      {#each flecks as f (f.i)}<g transform="translate({56*f.x} {10*f.y}) rotate({f.i*41})">{@render seasoning(f.i)}</g>{/each}
    </g>{/if}
  </g>{/if}
{/snippet}

{#snippet firstFace(set: number, lift = 0)}
  <g transform="translate(-86 0) skewY({-5*lift}) translate(86 0)">
    <path d="M-88 5 Q-72 26 -41 26 Q21 36 61 19 Q82 13 89 -2 Q94 {7+8*lift} 73 {18+7*lift} Q46 {34+6*lift} -19 {31+2*lift} Q-71 26 -88 5Z" fill="#d49a46" stroke="#b98541" stroke-width="1" opacity={set} />
    {@render eggSheet(set,0)}
  </g>
{/snippet}

{#snippet setting()}
  {@const set = ease(p,.04,.76)}
  {@const under = ease(p,.59,.72)-ease(p,.88,1)}
  {@const lift = ease(p,.72,.81)-ease(p,.86,.94)}
  {@render burner(146,169,.8)}{@render pan()}
  {#if under>0}<g transform="translate({250-42*under} {123-12*lift-22*(1-under)}) rotate(-9) scale(.8)" opacity={under}>{@render spatula()}</g>{/if}
  <g transform="translate(146 120)">
    {@render firstFace(set,lift)}
    {#each bubbles as b,i (b)}
      {@const f = (p*3.1+i*.188)%1}
      <ellipse cx={b[0]} cy={b[1]} rx={1+3.1*f} ry={.8+1.6*f} fill="#ffe8a3" stroke="#d5a257" stroke-width="1" opacity={(ease(p,.03,.24)-ease(p,.69,.91))*(1-f)} />
    {/each}
  </g>
{/snippet}

{#snippet turnSheet()}
  {@const reach = ease(p,.025,.27)-ease(p,.79,.96)}
  {@const turn = ease(p,.34,.76)}
  {@const rise = 49*Math.sin(Math.PI*turn)+8*(ease(p,.27,.39)-ease(p,.72,.81))}
  {@const sy = projection(turn)}
  {@render burner(146,169,.8)}{@render pan()}
  {#if reach>0}<g transform="translate({240-43*reach+13*turn} {116+8*reach-rise*.95}) rotate({-8+17*Math.sin(turn*Math.PI)}) scale(.94)" opacity={Math.min(1,3*reach)}>{@render spatula()}</g>{/if}
  <g transform="translate(146 {120-rise}) scale(1 {Math.max(.025,Math.abs(sy))})">
    {#if sy<0}{@render eggSheet(1,firstSide)}{:else}{@render firstFace(1)}{/if}
  </g>
{/snippet}

{#snippet base(move: number, heat = .8)}
  <g transform="translate(0 -8)">{@render counterBase(move,heat)}</g>
{/snippet}

{#snippet filling(t: number)}
  {@const time = part(t,.015,.985)*4}
  {@const group = Math.min(3,Math.floor(time))}
  {@const f = time-group}
  {@const show = ease(f,0,.19)-ease(f,.77,1)}
  {@const tilt = ease(f,.17,.38)-ease(f,.74,.87)}
  {@const py = -86+20*show+5*tilt}
  {#if show>0}<g opacity={show} transform="translate(0 {py}) scale(.96 {.68+.55*tilt})">{@render plate()}</g>{/if}
  {#each layers as v,i (v)}
    {#if i < groups[group+1]}
      {@const n = (i-groups[group]) / (groups[group+1]-groups[group])}
      {@const slide = i<groups[group] ? 1 : ease(f,.22+.22*n,.39+.22*n)}
      {@const drop = i<groups[group] ? 1 : ease(f,.39+.22*n,.62+.22*n)}
      {@const x = mix(v[0]*(.89+.06*slide),v[0],drop)}
      {@const y = mix(py + mix(-4+4*n,19,slide),v[1],drop*drop)}
      <g opacity={Math.max(show,drop)} transform="translate({x} {y}) rotate({v[2]+10*Math.sin(drop*Math.PI)}) scale({.85+.15*drop})">{@render layer(i)}</g>
    {/if}
  {/each}
{/snippet}

{#snippet folded(fold: number, heat: number, tool = 0, bottomHeat = 0)}
  {@const sy = Math.cos(fold*Math.PI)+1.55*Math.sin(fold*Math.PI)}
  <g clip-path="url(#{id}-near)">{@render eggSheet(1,firstSide)}</g>
  {#each layers as v,i (v)}<g transform="translate({v[0]} {v[1]}) rotate({v[2]})">{@render layer(i)}</g>{/each}
  {#if tool>0}
    <g transform="translate({52+46*(1-tool)} {-19*sy-6*fold-19*(1-tool)}) rotate({-12-15*Math.sin(Math.PI*fold)}) scale(.87)" opacity={Math.min(1,tool*3)}>{@render spatula()}</g>
  {/if}
  <g transform="translate(0 {-6*fold}) scale(1 {sy})" clip-path="url(#{id}-far)">{@render eggSheet(1,sy<0?heat:firstSide)}</g>
  {#if fold>0}<path d="M-88 {-6*fold} Q-49 {-9*fold} -13 {-6*fold} T86 {-5*fold}" fill="none" stroke="#bd883c" opacity={fold} stroke-width="1.8" />{/if}
  {#if bottomHeat>0}<path d="M-78 14 Q-36 37 15 29 Q56 26 78 14" stroke="#ba7c34" fill="none" stroke-width="2.1" opacity={bottomHeat} />{/if}
{/snippet}

{#snippet underside(toast: number, edge: number)}
  <g clip-path="url(#{id}-near)">{@render eggSheet(1,toast)}</g>
  <path d="M-87 1 Q-44 -2 -5 -.5 T86 1" fill="none" stroke="#b7823d" stroke-width="2.4" />
  <path d="M-81 9 Q-58 27 -12 29 T76 14" fill="none" stroke="#be8037" stroke-width={1+1.8*edge} />
{/snippet}

{#snippet onCounter()}
  {@const move = step===8?ease(p,.09,.9):1}
  {@const fold = step===10?ease(p,.23,.81):0}
    {@render base(move)}
    <g transform={panToCounter(move)}><g transform="translate({146*move} {-16*Math.sin(move*Math.PI)})">
      {@render pan()}
      <g transform="translate(146 120)">
        {#if step===10}{@render folded(fold,.17,ease(p,.02,.22)-ease(p,.82,.98))}
        {:else}{@render eggSheet(1,firstSide)}{#if step===9}{@render filling(p)}{/if}{/if}
      </g>
    </g></g>
{/snippet}

{#snippet finish()}
  {@const move = 1-ease(p,.015,.23)}
  {@const first = ease(p,.23,.46)}
  {@const turn = ease(p,.44,.60)}
  {@const second = ease(p,.61,.80)}
  {@const frame = ease(p,.785,.88)}
  {@const transfer = ease(p,.84,.965)}
  {@const reveal = ease(transfer,.12,.87)}
  {@const sy = projection(turn+reveal)}
  {@const lift = 40*Math.sin(Math.PI*turn)+32*Math.sin(Math.PI*transfer)}
  {@const tool = ease(p,.37,.44)-ease(p,.6,.67)+ease(p,.785,.85)-ease(p,.965,1)}
  {@const scale = 1-.40*frame}
  {@const px = mix(146,74,frame)}
  {@const py = mix(120,116,frame)}
  {@const landingX = 217}
  {@const landingY = 135}
    <g transform="translate({px} {py}) scale({scale}) translate(-146 -120)">
      {@render base(move,.8*(1-transfer))}
      <g transform={panToCounter(move)}><g transform="translate({146*move} {-16*Math.sin(move*Math.PI)})">
        {@render pan()}
        {#if move>0}<g transform="translate(146 120)">{@render folded(1,.17)}</g>{/if}
      </g></g>
    </g>
    {#if frame>0}<g transform="translate({mix(406,landingX,frame)} {landingY+9}) scale(.99 1.18)">{@render plate()}</g>{/if}
    {#if move===0}
      {@const cx = mix(px,landingX,transfer)}
      {@const cy = mix(py+11*scale,landingY+2,transfer)-lift}
      {@const fs = mix(scale,.85,transfer)}
      {#if tool>0}<g transform="translate({cx+fs*(38+53*(1-tool))} {cy+2-11*(1-tool)}) rotate({-8-24*Math.sin(turn*Math.PI)-16*Math.sin(Math.PI*transfer)}) scale({fs*.94})" opacity={Math.min(1,3*tool)}>{@render spatula()}</g>{/if}
      <g transform="translate({cx} {cy}) scale({fs} {fs*sy}) translate(0 -11)">
        {#if sy>=0}{@render folded(1,.17+.78*second,0,first)}{:else}{@render underside(.2+.78*first,second)}{/if}
      </g>
      {#if first>0 && frame<1}<g opacity={.55*(1-frame)}>{@render steam(px-12,py-4-lift,p)}</g>{/if}
    {/if}
{/snippet}

<g stroke="#42382e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <defs>
    <clipPath id="{id}-near"><rect x="-100" y="0" width="200" height="36" /></clipPath>
    <clipPath id="{id}-far"><rect x="-100" y="-36" width="200" height="36.3" /></clipPath>
  </defs>
  {#if step>=1 && step<=3}<Prep {step} progress={p} />
  {:else if step===4}<MeasuredOil step={7} progress={p} />
  {:else if step===5}{@render pour()}
  {:else if step===6}{@render setting()}
  {:else if step===7}{@render turnSheet()}
  {:else if step>=8 && step<=10}{@render onCounter()}
  {:else if step===11}{@render finish()}{/if}
</g>
