<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { potato, plate } from './PierogiFood.svelte';
  import { tomato } from './RatatouilleFood.svelte';
  import { fillingBit, rawBed, potatoes, specks } from './LambTomatoAndSweetSpicesFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const isTomato=$derived(step===7);
  const slicing=$derived(2*part(p,.015,.25));
  const peeling=$derived(3*part(p,.015,.34));
  const run=$derived((isTomato?4:1)*part(p,isTomato?.28:.37,.95));
  const list=[0,1,2,3];
</script>

<g transform="translate(-5 26) scale(.46 .79)">{@render board()}</g>
{#if isTomato}<g transform="translate(64 174) scale(.62 .59)">{@render plate()}</g>{/if}
<g transform="translate(47 {-15*ease(run,isTomato?3.96:.96,isTomato?4:1)}) scale(.89)" opacity={1-ease(p,.94,.995)}><BoxGrater/></g>
<g transform="translate(204 145) scale(1.22 .88)">{@render bowl()}{#if isTomato}{@render rawBed(0)}{/if}</g>
{#if !isTomato}
  {@const approach=ease(run,0,.18)}
  {@const strokes=part(run,.18,.94)*4}
  {@const n=Math.min(3,Math.floor(strokes))}
  {@const f=strokes-n}
  {@const down=ease(f,.04,.68)}
  {@const slide=down*(1-ease(f,.68,1))}
  {@const edge=mix(37,-37,(n+down)/4)}
  {@const x=mix(66,201-12*slide-edge*.86,approach)}
  {@const y=mix(117,59+48*slide,approach)-17*Math.sin(Math.PI*approach)}
  <defs><clipPath id="{id}-potato"><rect x="-38" y="-24" width={Math.max(0,edge+38)} height="49"/></clipPath></defs>
  {#if edge>-37}<g transform="translate({x} {y}) scale(.86)" clip-path="none"><g clip-path="url(#{id}-potato)">{@render potato()}</g>
    {#each [0,1,2] as i (i)}
      {@const sweep=ease(peeling-i,.05,.79)}
      {@const left=mix(-36,37,sweep)}
      <clipPath id="{id}-peel-{i}"><rect x={left} y={-24+i*16} width={37-left} height="16"/></clipPath>
      {#if sweep<1}<g clip-path="url(#{id}-peel-{i})">{@render potato(true)}</g>{/if}
    {/each}
  </g>{/if}
  {#each [0,1,2] as i (i)}
    {@const sweep=ease(peeling-i,.05,.79)}
    {@const fall=ease(peeling-i,.79,1)}
    {#if sweep>0}<g transform="translate({mix(66+.86*mix(-36,37,sweep),37+i*22,fall)} {mix(104+14*i,151+3*(i%2),fall)}) scale({sweep} 1)"><path d="M0 0 q-4 3 -8 0 t-9 1 q-3 3 -6 0" fill="none" stroke="#9f7047" stroke-width="3.8"/><path d="M-1 -1 q-5 3 -9 0" fill="none" stroke="#d5b788" stroke-width="1.3"/></g>{/if}
  {/each}
  {#if p<.36}
    {@const k=Math.min(2,Math.floor(peeling))}
    {@const f=peeling-k}
    {@const slide=ease(f,.05,.79)-ease(f,.79,1)}
    <g transform="translate({66+.86*mix(-36,37,slide)} {103+14*k-11*Math.sin(Math.PI*ease(f,.79,1))}) rotate(-55) scale(.88)" opacity={1-ease(p,.34,.36)}>{@render peeler()}</g>
  {/if}
{:else}
  <defs><g id="{id}-fruit">{@render tomato(0)}</g></defs>
  {#each list as i (i)}
    {@const fruit=Math.floor(i/2)}
    {@const side=i%2?1:-1}
    {@const split=ease(slicing-fruit,.65,.95)}
    {@const cx=fruit?94:44}
    {@const cy=fruit?133:100}
    {@const time=part(run-i)}
    {@const approach=ease(time,0,.20)}
    {@const grind=2*part(time,.20,.82)}
    {@const n=Math.min(1,Math.floor(grind))}
    {@const f=grind-n}
    {@const down=ease(f,.05,.72)}
    {@const depth=(n+down)/2}
    {@const slide=down*(1-ease(f,.72,1))}
    {@const discard=ease(time,.84,.99)}
    {@const edge=side*depth*(side<0?28:32)}
    {@const skin=ease(depth,.57,.97)}
    {@const x=mix(mix(cx+side*7*split,202-14*slide,approach),42+i*14,discard)}
    {@const y=mix(mix(cy,59+47*slide,approach)-24*Math.sin(Math.PI*approach),171+(i%2)*2,discard)-24*Math.sin(discard*Math.PI)}
    <g transform="translate({x} {y}) rotate({(side===1?173:4)*approach+(-69+i*6)*discard}) scale(.75)">
      <clipPath id="{id}-half-{i}"><rect x={side<0?-34:edge} y="-28" width={side<0?34+edge:35-edge} height="58"/></clipPath>
      {#if skin<1}<g transform="translate({-edge} 0)" opacity={1-skin}><use href="#{id}-fruit" clip-path="url(#{id}-half-{i})"/></g>{/if}
      <g transform="scale({-side} 1)">
        {#if split>0 && skin<1}<g opacity={1-skin}><ellipse rx={3.6*split*(1-depth)+.5} ry={19*split*(1-.45*depth)} fill="#ec8960" stroke="#ac4d36" stroke-width="1"/><path d="M0 -12 v3 M0 4 v3" stroke="#ffd596" opacity={split*(1-depth)} stroke-width="1.8"/></g>{/if}
        {#if skin>0}<g opacity={skin}><path d="M0 -17 Q-9 -13 -6 -5 Q-1 0 -7 7 Q-11 13 -4 17 Q-7 12 -1 8 Q5 1 -1 -6 Q-5 -11 0 -17Z" fill="#c8543c" stroke="#97422f" stroke-width="1.4"/><path d="M-5 -11 q-2 4 2 8 m-1 10 -3 4" fill="none" stroke="#ed9572" stroke-width="1.6"/></g>{/if}
      </g>
    </g>
  {/each}
  {#if p<.27}{@const k=Math.min(1,Math.floor(slicing))}{@const f=slicing-k}<g opacity={ease(f,0,.08)*(1-ease(f,.76,1))}><ChefKnife transform="translate({k?94:44} {(k?133:100)-25+51*part(f,.08,.68)}) rotate(-102) scale(.51) translate(48 22)"/></g>{/if}
{/if}
{#each (isTomato?specks:potatoes) as s (s.i)}
  {@const passCount=isTomato?8:4}
  {@const stripe=s.i*passCount/(isTomato?specks.length:potatoes.length)}
  {@const n=Math.floor(stripe)}
  {@const phase=.10+.48*(stripe-n)}
  {@const born=isTomato?Math.floor(n/2)+.20+.31*(n%2+phase):.18+.19*(n+phase)}
  {@const fall=part(run,born,born+(isTomato?.125:.075))}
  {#if fall>0}<g transform="translate({mix(195+s.x*4,204+(isTomato?-5+34*s.x:54*s.x)*1.22,fall)} {mix(101+9*phase,145+.88*(isTomato?2+8*s.y:10*s.y-1),fall*fall)}) rotate({mix(74,s.angle,fall)}) scale(.89 .78)">{@render fillingBit(isTomato?4:0,s.i)}</g>{/if}
{/each}
