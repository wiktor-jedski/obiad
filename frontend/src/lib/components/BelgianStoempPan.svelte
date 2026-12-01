<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, fat, counterBase, panToCounter } from './CarbonaraFood.svelte';
  import { ribbon, seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { cover } from './ChickenCouscousTools.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { butter } from './RadishPieFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { timer } from './PadThai.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { mix, part, ease } from './ZucchiniKitchen.svelte';
  import { greens, onions, links, link, feedPlate, transfer, drippings, beer, liquor, foam, onion } from './BelgianStoempFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const rawPlate=[[66,48,-9],[75,62,4]];
  const warmPlate=[[213,101,-16],[235,115,11]];
</script>

{#snippet stir(t:number)}
  {@const reach=ease(t,.01,.13)-ease(t,.86,1)}
  {#if reach>0}<g opacity={Math.min(1,reach*4)}><WoodenSpoon x={146+52*Math.sin(5*Math.PI*t)*reach+25*(1-reach)} y={119+11*Math.cos(5*Math.PI*t)*reach-40*(1-reach)} angle={22+19*Math.sin(5*Math.PI*t)} /></g>{/if}
{/snippet}
{#snippet pat(t:number,x:number,y:number,size:number)}
  {@const land=ease(t,.01,.31)}
  {@const melt=ease(t,.31,.98)}
  {#if melt<1}<g transform="translate({x} {mix(y-54,y,land)}) scale({size*(1-melt)} {size*(1-melt)*(1-.31*melt)})">{@render butter()}</g>{/if}
{/snippet}
{#snippet cabbage()}
  {@const load=part(p,0,.33)}
  {@const fry=part(p,.40,.82)}
  {@const wilt=ease(fry,.04,.96)}
  {@const off=ease(p,.82,.98)}
  {@render counterBase(off,.82*(1-off))}
  <g transform={panToCounter(off)}><g transform="translate({146*off} {-10*Math.sin(Math.PI*off)})">
    <Skillet />{@render fat(1)}
    {@render feedPlate(load,117,61)}
    {#each greens as s (s.i)}
      {@const wave=10*Math.sin(fry*Math.PI)*Math.sin(fry*16+s.i)}
      <g transform={transfer(load,s.i,greens.length,117,61,s.x,s.y,146+s.x*(76-12*wilt)+wave,118+s.y*(21-5*wilt)+.34*wave)}><g transform="rotate({s.angle+wave}) scale({.73+.16*load})">{@render ribbon(s.i,wilt)}</g></g>
    {/each}
    {#if p>=.24 && p<.48}<g opacity={1-ease(p,.44,.48)}>{@render seasoning(part(p,.24,.36),'salt',133,119,38)}</g>{/if}
    {#if p>=.34 && p<.55}<g opacity={1-ease(p,.49,.55)}>{@render seasoning(part(p,.34,.47),'pepper',168,119,36)}</g>{/if}
    {@render stir(fry)}<g transform="translate(144 94)">{@render steam(p,wilt*.7)}</g>
  </g></g>
  {#if p>.40}<g opacity={ease(p,.40,.46)-ease(p,.80,.88)}>{@render timer('15–20 min',fry)}</g>{/if}
{/snippet}
{#snippet frying()}
  {@const melt=ease(p,.08,.28)}
  {@const empty=ease(p,.45,.57)}
  {@const brown=ease(p,.47,.94)}
  {@render burner(146,177,.79)}<Skillet metalHandle />
  {#if melt<1}{@render fat(melt)}{:else}{@render drippings(brown)}{/if}
  {@render pat(part(p,0,.27),146,120,.95)}
  {@render foam(p,ease(p,.14,.36),59,11)}
  {#if empty<1}<g transform="translate({72-42*empty} {58-33*empty}) scale(.72 .68)" opacity={1-empty}>
    <path d="M-59 -23 H45 Q51 -23 55 -17 L67 10 Q70 19 60 20 H-61 Q-70 20 -66 12 L-63 -16 Q-63 -21 -59 -23Z" fill="#adbfc0" stroke="#647a7b" />
    <path d="M-54 -17 H44 L57 13 H-59Z" fill="#d2dfdc" stroke="#849898" />
  </g>{/if}
  {#each links as d,i (d)}
    {@const move=part(p,.16+i*.15,.38+i*.15)}
    {@const carry=ease(move,.17,.80)}
    {@const contact=ease(move,0,.17)-ease(move,.80,1)}
    {@const flip=part(p,.53+.18*i,.71+.18*i)}
    {@const turn=ease(flip,.20,.78)}
    {@const roll=Math.sin(Math.PI*turn)}
    {@const grip=ease(flip,.01,.20)-ease(flip,.80,.99)}
    {@const x=mix(rawPlate[i][0],d[0],carry)}
    {@const y=mix(rawPlate[i][1],d[1],carry)-23*Math.sin(Math.PI*carry)-8*roll}
    <g transform="translate({x} {y}) rotate({mix(rawPlate[i][2],d[2],carry)+7*roll}) scale({mix(.65,.94,carry)} {mix(.61,.85,carry)*(1-.55*roll)})">{@render link(id+'-fry'+i,(.18*brown+.70*turn+.12*ease(p,.84,.96)))}</g>
    {#if contact+grip>0}<g opacity={Math.min(1,4*(contact+grip))} transform="translate({x} {y-23*(1-contact-grip)}) scale(.66)">
      {@render tongs(1-contact-grip)}<path d="M29 -41 L40 -53 M36 -35 L45 -47" fill="none" stroke="#a84935" stroke-width="4.3" />
    </g>{/if}
  {/each}
  <g transform="translate(148 91)">{@render steam(p,brown*.65)}</g>
{/snippet}
{#snippet sauceOnions(soft:number,red:number)}
  {#each onions as s (s.i)}<g transform="translate({146+s.x*(76-14*red)} {120+s.y*(22-9*red)}) rotate({s.angle*.72})">{@render onion(soft,red)}</g>{/each}
{/snippet}
{#snippet moveLinks(back:boolean)}
  <!-- Open the composition to see both vessels; the pan's drippings never follow the links. -->
  {@const two=back?1-ease(p,.75,.93):ease(p,.015,.19)}
  {@const scale=1-.39*two}
  {@const px=mix(146,87,two)}
  {@const py=mix(120,130,two)}
  <g transform="translate({px} {py}) scale({scale}) translate(-146 -120)">
    {@render burner(146,177,back?0:.24*(1-two))}<Skillet metalHandle />{@render drippings(1)}
    {#if back}{@render liquor(1,1)}{@render sauceOnions(1,1)}{/if}
  </g>
  <g transform="translate({223+200*(1-two)} 111) scale(.96 .86)">{@render plate()}</g>
  {#each links as d,i (d)}
    {@const local=part(p,(back?.18:.20)+i*.24,(back?.43:.47)+i*.24)}
    {@const hold=ease(local,0,.17)-ease(local,.80,1)}
    {@const fly=ease(local,.17,.80)}
    {@const fraction=back?1-fly:fly}
    {@const x=mix(px+(d[0]-146)*scale,warmPlate[i][0]+200*(1-two),fraction)}
    {@const y=mix(py+(d[1]-120)*scale,warmPlate[i][1],fraction)-32*Math.sin(Math.PI*fly)}
    <g transform="translate({x} {y}) rotate({d[2]}) scale({mix(.94*scale,.78,fraction)} {mix(.85*scale,.77,fraction)})">{@render link(id+'-move'+i,1)}</g>
    {#if hold>0}<g opacity={Math.min(1,4*hold)} transform="translate({x} {y-24*(1-hold)}) scale(.75)">{@render tongs(1-hold)}</g>{/if}
  {/each}
  <g transform="translate({223+200*(1-two)} 111) scale(.67 .65) translate(-146 -120)">{@render cover(back?ease(p,.025,.18):1-ease(p,.73,.96),.54)}</g>
  {#if back}<g transform="translate({px} {py}) scale({scale}) translate(-146 -120)">{@render cover(1-ease(p,.80,.98),.65)}</g>{/if}
{/snippet}
{#snippet fryOnion()}
  {@const load=part(p,.09,.46)}
  {@const cook=part(p,.43,.97)}
  {@const soft=ease(cook)}
  {@render burner(146,177,.54)}<Skillet metalHandle />{@render drippings(1)}
  {@render feedPlate(load,117,62)}
  {#each onions as s (s.i)}
    {@const a=.39*Math.sin(4*Math.PI*cook)}
    <g transform={transfer(load,s.i,onions.length,117,62,s.x,s.y,146+76*(s.x*Math.cos(a)-s.y*Math.sin(a)),120+22*(s.x*Math.sin(a)+s.y*Math.cos(a)))}><g transform="rotate({s.angle*.72+30*a}) scale({.65+.35*load})">{@render onion(soft,0)}</g></g>
  {/each}
  {@render pat(part(p,0,.31),159,123,.69)}{@render stir(cook)}
  <g transform="translate(150 93)">{@render steam(p,soft*.65)}</g>
  {#if p>.42}<g opacity={ease(p,.42,.49)}>{@render timer('10 min',cook)}</g>{/if}
{/snippet}
{#snippet reduce()}
  {@const pour=part(p,0,.52)}
  {@const fill=ease(pour,.26,.74)}
  {@const heat=ease(p,.31,.51)}
  {@const red=ease(p,.56,.95)}
  {@render burner(146,177,.54+.44*heat)}<Skillet metalHandle />{@render drippings(1)}{@render liquor(fill,red)}
  {@render sauceOnions(1,red)}
  {@render foam(p,heat*(1-.65*red),78-17*red,19-7*red)}
  <g transform="translate(142 94)">{@render steam(p,.27+.65*heat)}</g>
  {#if pour<1}{@render cupPour(pour,178,120,beer,1,69)}{/if}
{/snippet}

{#if step===8}{@render cabbage()}
{:else if step===9}{@render frying()}
{:else if step===10 || step===13}{@render moveLinks(step===13)}
{:else if step===11}{@render fryOnion()}
{:else if step===12}{@render reduce()}{/if}
