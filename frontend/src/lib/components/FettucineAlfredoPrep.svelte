<svelte:options namespace="svg" />

<script lang="ts">
  import BoxGrater from './BoxGrater.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { butter } from './PaprikaCreamPorkStewFood.svelte';
  import { cream } from './PotatoAndCarrotPancakesFood.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { mill } from './IrishStewFood.svelte';
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { cheese, crumb, grated, sauce } from './FettucineAlfredoFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const meal = [[-20,1,1.4],[8,-3,1.65],[25,4,1.02]];
  const pepperTargets = [[-19,2],[-7,1],[9,4],[17,0],[1,-1]];
</script>

{#snippet creamSauce()}
  {@const melt = ease(p,.20,.64)}
  {@const warm = ease(p,.54,.67)-ease(p,.78,.92)}
  {@const off = ease(p,.73,.79)}
  {@const stir = part(p,.19,.76)*Math.PI*5}
  {@const exit = ease(p,.76,.9)}
  {@const powder = ease(p,.09,.21)}
  {@render burner(141,178,.48*(1-off))}
  <g transform="translate(141 119) scale(1.09)">
    {@render saucepan(id, .85+melt*.1, sauce)}
    {#if melt<1}
      {#each meal as [x,y,size] (x)}<g transform="translate({x+4*melt} {y}) scale({size*(1-melt)})">{@render cream()}</g>{/each}
      <g transform="translate({-28+8*melt} {-5+4*melt}) scale({.83*(1-melt)})">{@render butter()}</g>
      {#if powder>0}<path d="M7 2 Q12 -5 18 -4 Q22 -8 29 -1 L31 2 Q19 5 7 3Z" fill="#fffdf5" stroke="#d7ceba" stroke-width="1" opacity={powder*(1-melt)} />{/if}
    {/if}
    <path d="M-48 1 Q-44 10 -16 11 M17 -10 Q37 -9 43 -5" fill="none" stroke="#fffcdf" stroke-width="2" opacity={.75*melt} />
    {@render bubbles(p,0,0,53,11,warm)}
  </g>
  {#if p<.25}
    {@const away = ease(p,.18,.25)}
    <g transform="translate({164+30*away} {74-17*away}) rotate({-43*ease(p,.04,.12)}) scale(.78)" opacity={1-away}>
      {@render spoon()}<path d="M-13 2 Q-6 -8 1 -7 Q8 -8 11 -3 Q5 1 -9 3Z" fill="#fffdf3" stroke="#d7ceba" opacity={1-powder} />
    </g>
    {#each grated as s (s.i)}
      {@const fall = part(p,.09+s.i*.0015,.15+s.i*.0015)}
      {#if fall>0 && fall<1}<circle cx={mix(161,159+10*s.x,fall)} cy={mix(75,120+3*s.y,fall*fall)} r="1.5" fill="#fffdf2" stroke="#bdb49b" stroke-width=".45" />{/if}
    {/each}
  {/if}
  {#if p>.17 && exit<1}
    {@const enter = ease(p,.17,.24)}
    <g opacity={enter-exit}><WoodenSpoon x={141+31*Math.cos(stir)+16*exit} y={118+7*Math.sin(stir)-26*(1-enter)-32*exit} angle={26+13*Math.cos(stir)} /></g>
  {/if}
  <g transform="translate(136 98)">{@render steam(p,.25+.43*ease(p,.50,.70))}</g>
{/snippet}

{#snippet grate()}
  {@const cheeseTime = part(p,.035,.59)*5}
  {@const pass = Math.min(4,Math.floor(cheeseTime))}
  {@const f = cheeseTime-pass}
  {@const rub = ease(f,.02,.66)-ease(f,.72,1)}
  {@const used = (pass+ease(f,.08,.67))/5}
  {@const nutTime = part(p,.62,.90)*2}
  {@const nf = nutTime-Math.min(1,Math.floor(nutTime))}
  {@const rasp = ease(nf,.02,.65)-ease(nf,.69,1)}
  {@const away = ease(p,.90,.98)}
  <g transform="translate(160 144) scale(.93)">{@render bowl()}</g>
  <g transform="translate({169+28*away} {130-10*away}) scale(.86) translate(-171 -148)" opacity={1-away}>
    <BoxGrater />
    {#if used<1}
      <g transform="translate({176-16*rub} {63+56*rub}) rotate(8)">
        <clipPath id="{id}-wedge"><rect x={-70*(1-used)} y="-30" width={70*(1-used)+.1} height="57" /></clipPath>
        <g clip-path="url(#{id}-wedge)"><g transform="translate({67*used} 0)">
          <path d="M-66 -15 L-49 -22 L1 -7 L-3 11 L-64 8Z" fill="#ecd399" stroke="#b59563" />
          <path d="M-66 -15 L-49 -22 L1 -7 L-17 -2Z" fill="#fff0c1" stroke="#bfa575" />
          <path d="M-66 -15 L-61 -14 L-60 8 L-64 8Z" fill="#bc914f" stroke="none" />
          <path d="m-50 -4 5 1 m7 4 3 -1 m8 -3 3 1 m8 5 3 -1" stroke="#c5ac77" stroke-width="2" />
        </g></g>
      </g>
    {/if}
    {#if p>.58}
      {@const enter = ease(p,.58,.64)}
      <g transform="translate({175-15*rasp-43*(1-enter)} {65+51*rasp}) rotate(-30) scale({1-.18*nutTime/2})" opacity={enter}>
        <ellipse rx="13" ry="9.5" fill="#9c6544" stroke="#654330" />
        <path d="M-8 -3 Q-4 -8 1 -5 T10 -3 M-9 1 q5 -6 9 -3 t9 1 M-6 5 q4 -4 10 -3" fill="none" stroke="#d3a279" stroke-width="1.3" />
      </g>
    {/if}
  </g>
  {#each grated as s (s.i)}
    {@const spice = s.i%8===1}
    {@const batch = spice ? Math.floor(s.i/24) : Math.floor(s.i/9)}
    {@const at = batch+.17+(spice ? (s.i%24)/65 : (s.i%9)*.055)}
    {@const t = spice ? nutTime : cheeseTime}
    {@const fall = part(t,at,at+.41)}
    {#if s.i%8!==5 && t>at}
      <g transform="translate({mix(165+14*s.x,160+39*s.x,fall)} {mix(128+2*s.y,144+8.37*s.y-5.58*(1-s.x*s.x),fall*fall)}) rotate({s.angle+40*(1-fall)}) scale(.79)">{@render crumb(s.i)}</g>
    {/if}
  {/each}
{/snippet}

{#snippet seasonCheese()}
  {@const stir = part(p,.42,.90)}
  {@const phase = stir*4*Math.PI}
  {@const out = ease(p,.89,.98)}
  <g transform="translate(155 127) scale(1.19)">
    {@render bowl()}{@render cheese(stir)}
    <g transform="scale(1 .24) rotate({42*stir}) scale(1 4.16667)">{@render mill(.075+.925*part(p,0,.43),-4,-46,-6,25,pepperTargets)}</g>
    {#if p>.39 && out<1}
      {@const enter = ease(p,.39,.45)}
      <g transform="translate({27*Math.cos(phase)+13*out} {6*Math.sin(phase)-6-17*(1-enter)-25*out}) rotate({9*Math.cos(phase)}) scale(.8)" opacity={enter-out}>{@render spoon()}</g>
    {/if}
  </g>
{/snippet}

{#if step===1}{@render creamSauce()}{:else if step===2}{@render grate()}{:else if step===3}{@render seasonCheese()}{/if}
