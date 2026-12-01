<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import Slices from './GratinPitaSlices.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { tongs, shaker } from './KatsuCoating.svelte';
  import { tomato } from './RatatouilleFood.svelte';
  import { pickle, disc } from './FalafelPitaFood.svelte';
  import { board, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { batterBowl, beat } from './PancakeBatter.svelte';
  import { eggContents } from './CrackedEgg.svelte';
  import { tomatoRound, flecks, seasoning } from './OmeletWithHamAndVegetablesFood.svelte';

  let {step, progress: p}: {step: number; progress: number} = $props();
  const id = $props.id();
  const spices = [124, 160, 191];
</script>

{#snippet peeledFruit()}<g transform="scale(1.34 .94)">{@render tomato(1)}</g>{/snippet}
{#snippet redSection(_i: number)}<g transform="scale(.61 1.18)">{@render tomatoRound()}</g>{/snippet}
{#snippet greenSection(_i: number)}<g transform="scale(.78 .95)">{@render disc(true)}</g>{/snippet}

{#if step === 1}
  {@const dip = ease(p,.04,.22) - ease(p,.31,.44)}
  {@const carry = ease(p,.39,.57)}
  {@const x = mix(88,215,carry)}
  {@const y = mix(69,133,carry) + 65*dip - 22*Math.sin(Math.PI*carry)}
  {@const peel = ease(p,.65,.90)}
  {@const reach = ease(p,.57,.65)}
  {@const loose = ease(p,.89,.95)}
  {@const exit = ease(p,.94,1)}
  {@const jawX = x + mix(0,-22+81*peel,reach)}
  {@const jawY = y + mix(-9,-7-20*Math.sin(peel*Math.PI)+15*peel,reach)}
  <defs>
    <clipPath id="{id}-pot-front"><path d="M-100 -100 H410 V240 H152 V121 H24 V240 H-100Z" /></clipPath>
    <clipPath id="{id}-skin"><rect x={-29+62*peel} y="-29" width="64" height="59" /></clipPath>
  </defs>
  <g transform="translate(6 0)">
  <g transform="translate(133 44) scale(.59 .7)">{@render board()}</g>
  {@render burner(88,175,.75)}
  <g transform="translate(-72 6)"><SoupVessel fill="#9cc7ce" /></g>
  {#each [-44,-30,-16,3,23,44] as dx,i (dx)}
    {@const b = (p*5+i*.169)%1}
    <ellipse cx={88+dx} cy={117+(i%2)*4-b*6} rx={1+2*b} ry={.7+1.6*b} fill="none" opacity={1-b*.85} stroke="#f1f8ed" stroke-width="1.3" />
  {/each}
  {@render steam(90,99,p)}
  <g clip-path="url(#{id}-pot-front)">
    <g transform="translate({x} {y}) scale(.89)">
      {@render tomato(1)}
      {#if peel < 1}<g clip-path="url(#{id}-skin)">{@render tomato(0)}</g>{/if}
    </g>
    {#if peel > 0}
      {@const edgeX = x + (-25+52*peel)}
      {@const edgeY = y-7}
      <path d="M{mix(edgeX,jawX-15,loose)} {mix(edgeY,jawY+3,loose)} Q{jawX+7*peel} {jawY+22*peel} {jawX-8*peel} {jawY+8*peel} T{jawX} {jawY}" fill="none" stroke="#b94c36" stroke-width={2+5*peel} />
      <path d="M{jawX-6*peel} {jawY+10*peel} Q{jawX-12*peel} {jawY+2*peel} {jawX} {jawY}" fill="none" stroke="#ef9775" stroke-width="2" />
    {/if}
    {#if exit < 1}<g transform="translate({jawX+27*exit} {jawY-32*exit}) rotate({-17+12*reach}) scale(.8)" opacity={1-exit}>
      {@render tongs(.9*(1-reach)+.75*(ease(p,.555,.585)-ease(p,.62,.65))+.6*exit)}
    </g>{/if}
  </g>
  {#if dip > .45}<path d="M63 119 q8 3 19 2 m15 0 q10 0 16 -3" fill="none" stroke="#d7eeea" opacity={dip} />{/if}
  </g>
{:else if step === 2}
  {@render board()}
  <g transform="translate(103 118) scale(1.08)"><Slices progress={part(p,0,.49)} whole={peeledFruit} section={redSection} count={3} knife={p<.49} /></g>
  <g transform="translate(218 114) scale(1.18)"><Slices progress={part(p,.49,1)} whole={pickle} section={greenSection} count={4} knife={p>=.49} /></g>
{:else if step === 3}
  {@const whip = part(p,0,.43)}
  {@const beaten = ease(whip,.17,.88)}
  {@const stir = part(p,.72,.99)}
  {@const blend = ease(stir,.1,.84)}
  <g transform="translate(160 122) scale(1.08)">
    {@render batterBowl(`hsl(${48-4*beaten} ${48+36*beaten}% ${77-13*beaten}%)`)}
    {#each [-25,24] as dx,i (dx)}
      {#if beaten < 1}<g transform="translate({dx*(1-.46*beaten)+5*beaten*Math.sin(whip*18+i)} {i?1:-1}) rotate({(i?12:-9)*beaten}) scale({1+.4*beaten} {.79-.34*beaten})" opacity={1-beaten}>{@render eggContents()}</g>{/if}
    {/each}
    {#if whip>0 && whip<1 || stir>0 && stir<1}
      {@const w = stir>0 ? stir : whip}
      <g transform="translate({6*Math.sin(w*8*Math.PI)} 0)" opacity={Math.sin(w*Math.PI)} fill="none" stroke="#e1a94b" stroke-width="2.3">
        <path d="M-48 1 Q-30 -9 -7 -6 T24 -2 M40 0 Q38 8 13 7 T-18 6" />
      </g>
    {/if}
  </g>
  {#each spices as sx,k (sx)}
    {@const st = .38+.106*k}
    {@const t = part(p,st,st+.16)}
    {#if t>0 && t<1}
      {@const show = ease(t,0,.12)-ease(t,.78,1)}
      <g opacity={show} transform="translate({14*(1-show)} {-15*(1-show)})">
        {#if k<2}{@render shaker(sx,k===1,t)}
        {:else}
          <g transform="translate({sx} 64) rotate({35*ease(t,.09,.43)}) scale(.73)">
            {@render spoon()}
            {#each [-6,0,6] as dx (dx)}<g transform="translate({dx} -2) scale({2*(1-ease(t,.20,.67))})">{@render seasoning(2)}</g>{/each}
          </g>
        {/if}
      </g>
    {/if}
  {/each}
  {#each flecks as f (f.i)}
    {@const k = f.i%3}
    {@const start = .408+k*.106+Math.floor(f.i/3)*.0053}
    {@const drop = part(p,start,start+.072)}
    {@const from = spices[k]+4*Math.sin(f.i*2.7)}
    {@const hit = spices[k]+9*f.x}
    {#if drop>0}
      <g transform="translate({mix(mix(from,hit,drop),160+61*f.x,blend)} {mix(mix(64,122+6*f.y,drop*drop),122+12*f.y,blend)}) rotate({41*f.i+blend*95})">
        {@render seasoning(f.i)}
      </g>
    {/if}
  {/each}
  {#if p <= .43}{@render beat(160,121,whip)}{:else if stir>0}{@render beat(160,121,stir)}{/if}
{/if}
