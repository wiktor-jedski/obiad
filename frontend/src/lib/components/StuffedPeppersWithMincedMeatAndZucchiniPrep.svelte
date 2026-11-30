<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import MushroomCroquettePrep from './MushroomCroquettePrep.svelte';
  import { board, bowl, zucchini, ease, part, mix, ribbons, shred } from './ZucchiniKitchen.svelte';
  import { shower, towel } from './RatatouilleFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { spoon } from './StuffedPepperFood.svelte';
  import { peppers, wholePepper, shell, cap, seeds } from './StuffedPeppersWithMincedMeatAndZucchiniFood.svelte';

  let {step, progress:p}: {step:number;progress:number} = $props();
  const id = $props.id();
  const rack = peppers.map(({i}) => ({i, x:77 + i%4*55, y:i<4 ? 89 : 132}));
  const washOrder = [0,1,2,3,7,6,5,4];
  function cleaning(t: number) {
    const n = Math.min(6, Math.floor(t*7));
    const a = rack[washOrder[n]], b = rack[washOrder[n+1]];
    return {x:mix(a.x,b.x,t*7-n), y:mix(a.y,b.y,t*7-n)};
  }
</script>

{#snippet sink()}
  <path d="M39 74 Q41 66 55 66 H261 Q273 66 276 78 L297 153 Q302 175 280 178 H38 Q18 176 23 156Z" fill="#a7bcba" stroke="#627d82" />
  <path d="M49 81 Q51 76 60 76 H254 Q265 76 267 86 L284 151 Q288 165 274 167 H45 Q31 165 35 154Z" fill="#7f999d" stroke="#617d80" />
  <ellipse cx="259" cy="151" rx="13" ry="5" fill="#60797d" /><path d="M251 150 l13 2 m-10 -4 5 5" stroke="#41575c" stroke-width="1.6" />
{/snippet}

{#snippet drops()}
  <path d="M-16 -5 q-5 7 -1 8 q6 1 1 -8Z M8 8 q-5 5 -1 7 q5 1 1 -7Z M-6 20 q-4 5 -1 6 q5 0 1 -6Z" fill="#b7e3ed" stroke="#6498ab" stroke-width="1.1" />
{/snippet}

{#snippet partVeg(from: number, to: number, ref: string)}
  <clipPath id={ref}><rect x={from} y="-15" width={Math.max(0,to-from)} height="32" /></clipPath>
  <g clip-path="url(#{ref})">{@render zucchini()}</g>
{/snippet}

{#if step === 1}
  {@const water = ease(p,.01,.05)-ease(p,.43,.48)}
  {@const wash = cleaning(ease(p,.055,.43))}
  {@const drying = ease(p,.53,.9)}
  {@const wipe = cleaning(drying)}
  {@render sink()}
  {#each rack as v (v.i)}
    {@const index = washOrder.indexOf(v.i)}
    <g transform="translate({v.x} {v.y}) scale(.67)">{@render wholePepper(v.i)}
      <g opacity={ease(p,.02,.07)*ease(ease(p,.055,.43)*7+.45,index,index+.4)*(1-ease(p,.5,.55)*ease(drying*7+.35,index,index+.35))}>{@render drops()}</g>
    </g>
  {/each}
  {#if p<.5}<g opacity={1-ease(p,.45,.5)}>{@render shower(wash.x+3,wash.y-58,48,water)}</g>{/if}
  {#if p>.45}<g transform="translate({wipe.x+45*(1-ease(p,.46,.54))+48*ease(p,.91,.98)} {wipe.y+4-27*(1-ease(p,.46,.54))-44*ease(p,.91,.99)}) rotate({-5+8*Math.sin(drying*Math.PI*4)}) scale(.55 .8)" opacity={ease(p,.45,.5)-ease(p,.94,1)}>{@render towel(drying)}</g>{/if}
{:else if step === 2}
  {@const score = ease(p,.17,.57)}
  {@const edge = mix(30,-30,score)}
  {@const lift = ease(p,.57,.88)}
  {@const capX = 79*lift}
  {@const capY = 28*lift-35*Math.sin(Math.PI*lift)-1.4*score}
  {@const withdraw = ease(p,.88,.99)}
  {@render board()}
  <g transform="translate(230 137) scale(.63 .67)">{@render plate()}</g>
  <g transform="translate(122 99) scale(1.37)">
    <clipPath id="{id}-uncut"><rect x="-34" y="-35" width={34+edge} height="83" /></clipPath>
    <clipPath id="{id}-cut"><rect x={edge} y="-35" width={34-edge} height="83" /></clipPath>
    {#if score<1}<g clip-path="url(#{id}-uncut)">{@render wholePepper(0)}</g>{/if}
    {#if score>0}
      <g clip-path="url(#{id}-cut)">{@render shell(0)}{@render seeds()}</g>
    {/if}
    {#if withdraw<1}
      <g opacity={1-withdraw}>
        <ChefKnife transform={`translate(${edge+14*(1-ease(p,.01,.17))+capX+9*withdraw} ${-1-18*(1-ease(p,.01,.17))+capY+5*lift}) rotate(${-12+21*lift}) scale(.64) translate(48 22)`} />
      </g>
    {/if}
    {#if score>0}
      <g transform="translate({capX} {capY}) rotate({11*lift})" clip-path="url(#{id}-cut)">{@render cap(0)}</g>
    {/if}
  </g>
{:else if step === 3}
  {@const scoop = ease(p,.3,.59)}
  {@const drop = ease(p,.62,.75)}
  {@const x = mix(123,231,scoop)}
  {@const y = 99-24*scoop-28*Math.sin(scoop*Math.PI)}
  {@render board()}
  <g transform="translate(233 108) scale(.67)">{@render bowl()}</g>
  <g transform="translate(228 152) scale(.78) rotate(8)">{@render cap(0)}</g>
  <g transform="translate(123 99) scale(1.37)">{@render shell(0)}</g>
  {#if p<.93}<g transform="translate({x+21*(1-ease(p,.03,.24))+12*ease(p,.75,.93)} {y+5-32*(1-ease(p,.03,.24))-18*ease(p,.75,.93)}) rotate({-10+10*ease(p,.17,.3)+38*drop}) scale(.8)" opacity={1-ease(p,.82,.93)}>{@render spoon()}</g>{/if}
  <g transform="translate({x+4*drop} {y+32*drop}) rotate({-6*scoop+18*drop}) scale({1.37-.47*scoop})">{@render seeds()}</g>
  {#each [0,1,2,3] as j (j)}
    {@const fall = ease(p,.6+j*.027,.74+j*.027)}
    {#if scoop>0}<ellipse cx={x+(-5+j*3)*scoop+(j-2)*5*fall} cy={y+2+34*fall} rx="2.3" ry="1.6" fill="#fbe3a3" stroke="#aa8c5f" stroke-width=".9" />{/if}
  {/each}
{:else if step === 6}
  {@const dry = ease(p,.29,.45)}
  {@const pass = ease(p,.035,.23)}
  {@const cutting = part(p,.5,.98)*2}
  {@const idx = Math.min(1,Math.floor(cutting))}
  {@const f = cutting-idx}
  {@const sever = idx+Number(f>=.52)}
  {@const a = ease(cutting,.52,.86)}
  {@const b = ease(cutting,1.52,1.86)}
  <g opacity={1-ease(p,.22,.33)}>{@render sink()}</g>
  <g opacity={ease(p,.22,.33)}>{@render board()}</g>
  <g transform="translate(96 125) scale(1.36)">
    {@render partVeg(sever>0?9:-9,sever>1?86:99,`${id}-trim`)}
    {#if sever>0}<ellipse cx="9" cy="0" rx="1.8" ry="6.4" fill="#cfe1a2" stroke="#65935a" stroke-width="1.1" /><g transform="translate({-16*a} {4*a})">{@render partVeg(-9,9,`${id}-stalk`)}</g>{/if}
    {#if sever>1}<ellipse cx="86" cy="-1" rx="1.8" ry="9" fill="#d5e5ad" stroke="#65935a" stroke-width="1.1" /><g transform="translate({16*b} {4*b})">{@render partVeg(86,99,`${id}-end`)}</g>{/if}
    <g opacity={ease(p,.04,.18)*(1-dry)} fill="#bde8ed" stroke="#679da4" stroke-width="1"><path d="M18 -6 q-5 8 0 8 q4 -1 0 -8Z M49 -7 q-6 8 0 8 q5 -1 0 -8Z M72 -3 q-5 6 0 7 q5 -1 0 -7Z" /></g>
  </g>
  {#if p<.29}<g opacity={1-ease(p,.22,.29)}>{@render shower(106+98*pass,57,51,ease(p,.005,.045)-ease(p,.21,.26))}</g>{/if}
  {#if p>.23 && p<.52}<g transform="translate({108+94*dry} {123-36*(1-ease(p,.23,.29))-32*ease(p,.45,.52)}) scale(.62 .84)" opacity={ease(p,.23,.27)-ease(p,.47,.52)}>{@render towel(dry)}</g>{/if}
  {#if p>=.49 && p<.99}
    {@const across = idx===1?1:ease(f,.77,1)}
    {@const down = ease(f,.1,.52)-ease(f,.59,.78)}
    <ChefKnife transform={`translate(${96+1.36*mix(9,86,across)} ${98+39*down-14*ease(p,.95,.99)}) rotate(-55) scale(.83) translate(48 22)`} />
  {/if}
{:else if step === 7}
  {@const work = part(p,.14,.95)*5}
  {@const n = Math.min(4,Math.floor(work))}
  {@const phase = work-n}
  {@const grind = ease(phase,0,.62)}
  {@const slide = grind*(1-ease(phase,.63,1))}
  {@const end = mix(86,9,(n+grind)/5)}
  {@const approach = ease(p,0,.14)}
  <BoxGrater />
  {#if end>9}<g transform="translate({mix(25,172-15*slide-end,approach)} {mix(128,62+62*slide,approach)})">
    {@render partVeg(9,end,`${id}-grind`)}<ellipse cx="9" cy="0" rx="1.7" ry="6" fill="#cee1a5" stroke="#6e935e" />
  </g>{/if}
  <g transform="translate(186 151) scale(.8)">{@render bowl()}</g>
  {#each ribbons as r,j (r)}
    {@const start = Math.floor(j/10)+.065+.046*(j%10)}
    {@const fall = part(work,start,start+.38)}
    {#if fall>0}<g transform="translate({mix(166+7*(j%3),186+.81*r.x,fall)} {mix(119+j%5*2,149+.8*r.y,fall*fall)}) rotate({mix(75,r.angle,fall)}) scale(.8)">{@render shred(j)}</g>{/if}
  {/each}
{:else if step === 8}
  <MushroomCroquettePrep step={1} progress={p} />
{/if}
