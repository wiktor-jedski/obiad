<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { bubbles, cupPour, paste } from './OssobucoFood.svelte';
  import { timer } from './PadThai.svelte';
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { ring, strand, spice, scatter, topping } from './FishInGreekStyleFood.svelte';

  let {step, progress: p}: {step: number; progress: number} = $props();
  const onions = scatter.slice(0,20);
  const spices = scatter.slice(0,22);
  const veg = scatter.filter(s=>s.i%6 !== 4);
  const labels = ['#faf1d2','#ad3c29','#f6f7eb','#c19642'];
  const meals = [0,1,2,3];
  const spiceOrder = [0,12,1,13,8,2,14,3,15,9,16,4,17,5,18,10,6,19,7,20,11,21];
</script>

{#snippet pan(heat: number, oil=1, water=0, red=0)}
  {@render burner(146,174,heat)}<Skillet />
  {#if oil>0}<ellipse cx={mix(159,146,oil)} cy="120" rx={90*Math.sqrt(oil)} ry={28*Math.sqrt(oil)} fill="#ac914e" stroke="#d7b86d" stroke-width="1.3" />{/if}
  {#if water>0}<ellipse cx="146" cy="120" rx={90*Math.sqrt(water)} ry={28*Math.sqrt(water)} fill="#c79e64" stroke="#e1bf80" stroke-width="1.2" />{/if}
  {#if red>0}<ellipse cx="146" cy="120" rx={89*Math.sqrt(water)} ry={27*Math.sqrt(water)} fill="#b75631" stroke="#d7824c" stroke-width="1.4" opacity={red} />{/if}
{/snippet}

{#snippet onionSlivers(adding: number, soft: number, motion=0)}
  {#each onions as s (s.i)}
    {@const f = ease(adding, s.i*.026,.41+s.i*.026)}
    {@const x = mix(70+23*s.x,146+145*s.x+5*Math.sin(motion)*Math.cos(s.i),f)}
    {@const y = mix(49+8*s.y,120+35*s.y+1.9*Math.sin(motion+s.i)*Math.sin(motion),f)-9*Math.sin(f*Math.PI)}
    <g transform="translate({x} {y}) rotate({s.angle*.37}) scale({.73+.22*f})" opacity={1-.20*soft}>
      <path d="M-11 3 Q-7 -6 0 -6 Q6 -5 11 0 Q4 -3 0 -3 Q-7 -2 -11 3Z" fill={soft>.45 ? '#ead59d' : '#f6eed5'} stroke={soft>.45 ? '#b79861' : '#cbb789'} stroke-width="1.15" />
    </g>
  {/each}
{/snippet}

{#snippet vegetables(adding: number, red=0, motion=0)}
  {#each veg as s (s.i)}
    {@const f = ease(adding,s.i*.010,.38+s.i*.010)}
    <g transform="translate({mix(72+27*s.x,146+78*s.x,f)+4*Math.sin(motion)*Math.cos(s.i)} {mix(48+9*s.y,119+21*s.y,f)-7*Math.sin(Math.PI*f)+2*Math.sin(motion)*Math.sin(s.i)}) rotate({s.angle*.49+8*Math.sin(motion)})">
      {#if s.i%8===0}<g transform="scale(.60 .57)">{@render ring()}</g>
      {:else}{@render strand(s.i,red)}{/if}
    </g>
  {/each}
{/snippet}

{#snippet spicesIn(added: number)}
  {#each spices as s (s.i)}
    {@const f = ease(added,s.i*.029,.26+s.i*.029)}
    <g transform="translate({mix(230+s.x*32,146+s.x*102,f)} {mix(52+s.y*9,120+s.y*30,f)-9*Math.sin(f*Math.PI)}) rotate({s.angle*f})">{@render spice(spiceOrder[s.i])}</g>
  {/each}
{/snippet}

{#snippet stir(t: number, strength=1)}
  {@const a = part(t,.09,.91)*3*Math.PI}
  {@const down = ease(t,0,.1)-ease(t,.9,1)}
  {#if t>0 && t<1}<g opacity={Math.min(1,down*4)}><WoodenSpoon x={146+47*Math.sin(a)} y={117+9*Math.cos(a)-29*(1-down)} angle={26+15*Math.cos(a)*strength} /></g>{/if}
{/snippet}

{#snippet saucer(x: number, y: number, right=false)}
  <g transform="translate({x} {y}) rotate({right ? -9 : 9}) scale(.59 .53)">{@render bowl()}</g>
{/snippet}
{#snippet steamPan(strength: number)}<g transform="translate(150 92)">{@render steam(p,strength)}</g>{/snippet}

{#snippet fryingOnion()}
  {@const add = part(p,.30,.67)}
  {@const move = part(p,.60,.99)}
  {@render pan(ease(p,.02,.28)*.83,ease(p,.045,.30))}
  {#if add<1}<g opacity={1-ease(add,.86,1)}>{@render saucer(70,50)}</g>{/if}
  {@render onionSlivers(add,ease(p,.63,.95),move*Math.PI*4)}
  {@render oilBottle(p)}
  {@render stir(move)}
  {@render steamPan(ease(p,.59,.9)*.55)}
{/snippet}

{#snippet gratedPan()}
  {@const add = part(p,.10,.55)}
  {@const move = part(p,.48,.96)}
  {@render pan(.84+.16*ease(p,.04,.3))}{@render onionSlivers(1,1,move*10)}
  {#if add<1}<g opacity={1-ease(add,.86,1)}>{@render saucer(73,51)}</g>{/if}
  {@render vegetables(add,0,move*10)}
  {@render stir(move)}{@render steamPan(.65)}
  <g transform="translate(222 -4) scale(.83)">{@render timer('5 min',move)}</g>
{/snippet}

{#snippet waterSpices()}
  {@const pour = part(p,.12,.58)}
  {@const added = part(p,.50,.96)}
  {@render pan(1-.48*ease(p,.025,.17),1,ease(pour,.22,.79))}
  {@render onionSlivers(1,1)}{@render vegetables(1)}
  {#if added<1}<g opacity={1-ease(added,.86,1)}>{@render saucer(230,52,true)}</g>{/if}
  {@render spicesIn(added)}
  {#if p<.62}<g opacity={1-ease(p,.56,.62)}>{@render cupPour(pour,83,56,125,120,'#afd4cf',1,.75)}</g>{/if}
  {@render bubbles(p,146,119,74,20,ease(p,.63,.93)*.65)}{@render steamPan(.55)}
{/snippet}

{#snippet spiceSauce(water: number, red: number, motion=0)}
  {@render pan(.52,1,water,red)}{@render onionSlivers(1,1,motion)}{@render vegetables(1,red,motion)}{@render spicesIn(1)}
  {@render bubbles(p,147,120,77,21,.64)}
{/snippet}

{#snippet spoonful(k: number)}
  {#if k===1}<g transform="scale(.69)">{@render paste()}</g>
  {:else if k===3}<path d="M-11 2 q-3 -5 5 -7 q8 -1 8 -6 q5 1 4 5 q10 7 3 10 q-13 3 -20 -2Z" fill={labels[k]} stroke="#96712f" stroke-width="1.1" /><path d="M-6 0 q5 2 12 -1" stroke="#e1b45c" fill="none" />
  {:else}<path d="M-11 2 l3 -4 3 .3 3 -4 3 1 3 -2 8 7 q-9 5 -23 2Z" fill={labels[k]} stroke={k===0 ? '#c8b796' : '#afb2a4'} stroke-width="1" />
    {#each [-5,0,5] as x (x)}<path d="M{x} -1 l1 -1 1 1 -1 1Z" fill={k===0 ? '#decfa8' : '#d8ddd5'} stroke="none" />{/each}
  {/if}
{/snippet}
{#snippet seasoningSauce()}
  {@const count = part(p,.025,.77)*4}
  {@const mixIn = part(p,.70,.97)}
  {@const red = ease(mixIn,.06,.75)}
  {@render spiceSauce(1,red,mixIn*Math.PI*4)}
  {#each meals as k (k)}
    {@const f = part(count-k)}
    {@const travel = ease(f,.08,.54)}
    {@const drop = ease(f,.54,.79)}
    {@const src = 61+63*k}
    {@const tx = 104+28*k}
    <g transform="translate({src} 51) scale(.36 .42)">{@render bowl()}</g>
    {#if f<1}<g transform="translate({mix(src,tx,travel)} {mix(48,85,travel)-12*Math.sin(travel*Math.PI)}) rotate({-10*travel-32*drop}) scale(.70)">{@render spoon()}</g>{/if}
    {#if mixIn<.91}<g transform="translate({mix(src,tx,travel)} {mix(46,83,travel)-12*Math.sin(travel*Math.PI)+36*drop}) scale({.71-.19*mixIn})" opacity={1-ease(mixIn,.22,.91)}>{@render spoonful(k)}</g>{/if}
  {/each}
  {@render stir(mixIn)}{@render steamPan(.65)}
{/snippet}

{#snippet simmer()}
  {@const dry = ease(p,.14,.53)-ease(p,.58,.77)}
  {@const pour = part(p,.52,.79)}
  {@const move = p<.49 ? part(p,.075,.46) : part(p,.76,.98)}
  {@render spiceSauce(.96-.38*dry,1,move*Math.PI*3)}
  {#if p>=.49 && p<=.84}<g opacity={ease(p,.49,.53)-ease(p,.78,.84)}>{@render cupPour(pour,214,65,161,123,'#a9cfca',.40,.56)}</g>{/if}
  {@render stir(move)}{@render steamPan(.78)}{@render timer('10 min',part(p,.06,.96))}
{/snippet}

{#snippet tasting()}
  {@const dip = ease(p,.07,.20)-ease(p,.25,.44)}
  {@const rise = ease(p,.25,.45)}
  {@const lift = ease(p,.43,.57)-ease(p,.83,.97)}
  {@const squeeze = ease(p,.55,.69)-.48*ease(p,.75,.88)}
  {@render spiceSauce(.95,1)}
  <g transform="translate(251 45) scale(.51 .57)">{@render plate()}</g>
  {#if p<.48}
    <g transform="translate({151-45*rise} {82+36*dip-48*rise}) scale(.83)" opacity={1-ease(p,.39,.48)}>
      {@render spoon()}
      {#if p>.18}<g transform="scale(.52 .48)" opacity={ease(p,.18,.23)}>{@render topping(1,1)}</g>{/if}
    </g>
  {/if}
  <g transform="translate({mix(251,165,lift)} {mix(40,57,lift)-12*Math.sin(lift*Math.PI)}) rotate({-16*lift}) scale({1-.26*squeeze} {1-.23*squeeze})">
      <path d="M-24 0 Q-23 -18 -7 -21 Q-1 -27 4 -22 Q22 -19 25 0Z" fill="#e9bb47" stroke="#ad8533" />
      <ellipse rx="24.3" ry="10" fill="#fff2bd" stroke="#d3a644" />
      <path d="M-19 -2 l12 -3 4 4Z M-4 -6 l14 1 -8 5Z M15 -4 l6 5 -15 1Z M17 4 l-10 4 -4 -5Z M-2 7 l-11 -1 12 -4Z M-18 4 l-3 -3 15 1Z" fill="#ead276" stroke="none" />
    </g>
    {#each [0,1,2,3,4,5] as i (i)}
      {@const f = part(p,.59+i*.025,.72+i*.025)}
      {#if f>0 && f<1}<path d="M0 -3 q-4 5 -2 7 q4 3 5 -1Z" transform="translate({158+(i%3)*4} {66+51*f})" fill="#ead585" stroke="#c6b469" stroke-width="1" />{/if}
    {/each}
  {@render steamPan(.55)}
{/snippet}

{#snippet finishSauce()}
  {@const move = part(p,.22,.68)}
  {@const pepper = part(p,.64,.97)}
  {@render spiceSauce(.96,1,move*Math.PI*4)}
  <path d="M146 118 q10 -5 22 -1 t11 6 q-10 4 -22 1 t-14 3" fill="none" stroke="#e0ad5b" stroke-width="3" opacity={ease(p,.05,.15)-ease(p,.25,.64)} />
  {@render oilBottle(p)}{@render stir(move)}
  {#if pepper>0 && pepper<1}<g opacity={ease(pepper,0,.1)-ease(pepper,.85,1)}>{@render shaker(mix(92,197,pepper),true,pepper)}</g>{/if}
  {#each scatter as s (s.i)}
    {@const f = part(pepper,.06+.69*s.i/48,.24+.69*s.i/48)}
    {#if f>0}<circle cx={mix(95+100*s.i/48,89+106*s.i/48+s.x*9,f)} cy={mix(64,120+s.y*19,f)} r="1.13" fill="#41372b" stroke="none" />{/if}
  {/each}
  {@render steamPan(.50)}
{/snippet}

{#if step===7}{@render fryingOnion()}
{:else if step===8}{@render gratedPan()}
{:else if step===9}{@render waterSpices()}
{:else if step===10}{@render seasoningSauce()}
{:else if step===11}{@render simmer()}
{:else if step===12}{@render tasting()}
{:else if step===13}{@render finishSauce()}{/if}
