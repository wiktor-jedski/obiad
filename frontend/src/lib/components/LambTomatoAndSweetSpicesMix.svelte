<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { aromatics, tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { stream, bubbles } from './OssobucoFood.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { film } from './BrownStewChickenFood.svelte';
  import { batches, fillingBit, rawBed, specks, filling, sauce } from './LambTomatoAndSweetSpicesFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const starts=[.025,.18,.34,.64,.77];
  const lip={x:148,y:73,r:67,s:.74};
</script>

{#snippet measure(t:number,x:number,y:number,lemon:boolean)}
  {@const tilt=ease(t,.08,.34)}
  {@const empty=ease(t,.30,.68)}
  {@const gone=ease(t,.74,.98)}
  {#if t>0 && gone<1}<g transform="translate({x+29*gone} {y-26*gone}) rotate({-46*tilt}) scale(.94)" opacity={1-gone}>{@render spoon()}
    {#if empty<1}<g transform="scale({1-empty} {1-empty})">{#if lemon}<ellipse rx="12" ry="5" fill="#f2d578" stroke="#c5ac5c" stroke-width="1"/>{:else}<path d="M-12 0 Q-10 -4 -6 -5 Q-2 -10 3 -8 Q9 -7 12 -2 Q4 5 -12 0Z" fill="#f9f2de" stroke="#bdb19a" stroke-width="1"/>{/if}</g>{/if}
  </g>{/if}
  {#if lemon}{@render stream(x-7,y+6,x-13,121,'#e7ce77',3.3,ease(t,.25,.35)-ease(t,.63,.74))}
  {:else}{#each specks as s (s.i)}{@const f=part(t,.24+.31*s.i/32,.55+.31*s.i/32)}{#if f>0 && f<1}<circle cx={x-5+12*s.x*f} cy={mix(y+4,120+6*s.y,f*f)} r="1.45" fill="#fff7de" stroke="#c6bda8" stroke-width=".45"/>{/if}{/each}{/if}
{/snippet}
{#snippet season(t:number,inside:boolean)}
  {#each [0,1] as j (j)}
    {@const q=part(t*1.65-j*.65)}
    {@const dx=j?184:135}
    {#if q>0 && q<1}<g opacity={ease(q,0,.12)-ease(q,.83,1)}>{@render shaker(dx,!!j,q)}</g>{/if}
    {#if inside}{#each specks.slice(0,19) as s (s.i)}{@const f=part(q,.10+.48*s.i/19,.40+.48*s.i/19)}{#if f>0}<ellipse cx={mix(dx+4*Math.sin(s.i),dx+19*s.x,f)} cy={mix(63,121+8*s.y,f*f)} rx="1.35" ry="1.1" fill={j?'#514336':'#fff4d7'} stroke={j?'none':'#c3b292'} stroke-width=".5"/>{/if}{/each}{/if}
  {/each}
{/snippet}
{#snippet combine()}
  <g transform="translate(160 124)">{@render bowl()}{@render rawBed(0,false)}</g>
  {#each batches as b,j (b.k)}
    {@const u=part(p,starts[j],starts[j]+(j<3?.175:.17))}
    {@const dish=j<3}
    {@const x=160+b.x}
    {#if p>=starts[j] && u<1}
      {#if dish}<g transform={tipped(u,lip)} opacity={1-ease(u,.86,1)}>{@render plate()}</g>
      {:else}<g transform="translate({x} 60) rotate({-43*ease(u,.07,.45)}) scale(.8)" opacity={1-ease(u,.81,1)}>{@render spoon()}</g>{/if}
    {/if}
    {#if p>=starts[j]}{#each b.bits as s (s.i)}
      {@const pos=transfer(u,lip,s.x*47,10*s.y,x+b.w*s.x,124+b.y+b.h*s.y,s.i)}
      {@const fall=part(u,.24+.26*s.i/b.n,.56+.26*s.i/b.n)}
      <g transform="translate({dish?pos.x:mix(x+s.x*6,x+b.w*s.x,fall)} {dish?pos.y:mix(58+s.y*3,124+b.y+b.h*s.y,fall*fall)}) rotate({s.angle}) scale(.79)">{@render fillingBit(b.k,s.i)}</g>
    {/each}{/if}
  {/each}
  {@render measure(part(p,.49,.65),169,58,true)}
{/snippet}

{#snippet chill()}
  {@const stir=part(p,.23,.65)}
  {@const a=stir*Math.PI*4}
  {@const blended=ease(stir,.1,.95)}
  {@const cabinet=ease(p,.66,.78)}
  {@const move=ease(p,.77,.96)}
  {@const x=mix(160-70*cabinet,216,move)}
  {@const y=mix(124,121,move)-17*Math.sin(move*Math.PI)}
  {#if cabinet>0}<g opacity={cabinet} transform="translate({95*(1-cabinet)} 0)">{@render fridge()}</g>{/if}
  <g transform="translate({x} {y}) scale({mix(1-.12*cabinet,.34,move)})">
    {@render bowl()}
    {#if blended<1}<g opacity={1-blended} transform="translate({7*Math.sin(a)} {-3*Math.sin(a/2)})">{@render rawBed(1)}</g>{/if}
    {#if blended>0}<g opacity={blended} transform="translate({3*Math.sin(a)} 0) scale(1.09 .98)">{@render filling()}</g>{/if}
    {#if p>.65}<g transform="translate(0 {-18*(1-ease(p,.65,.76))})" opacity={ease(p,.65,.76)}>{@render film()}</g>{/if}
  </g>
  {#if p<.48}<g opacity={1-ease(stir,.1,.7)}>{@render season(part(p,.01,.23),true)}</g>{/if}
  {#if p>.22 && p<.68}<g opacity={ease(p,.22,.27)-ease(p,.62,.68)}><WoodenSpoon x={158+43*Math.sin(a)} y={122+7*Math.cos(a)-24*(1-ease(stir,0,.09))} angle={29+14*Math.sin(a)}/></g>{/if}
{/snippet}

{#snippet panSauce()}
  {@const saute=step===11}
  {@const oil=saute?ease(p,.05,.22):1}
  {@const add=saute?part(p,.25,.56):1}
  {@const stir=saute?part(p,.51,.94):0}
  {@const theta=stir*4*Math.PI}
  {@const tom=saute?0:part(p,.015,.29)}
  {@const cook=saute?0:ease(p,.63,.95)}
  {@render burner(157,180,saute?.64:.63-.29*cook)}
  <g transform="translate(157 120) scale(1.2 1.02)">{@render saucepan(id,.76*oil,'#bba46d')}{#if cook>0}<g opacity={cook}>{@render sauce(cook)}</g>{/if}</g>
  {#if saute && p<.27}{@render oilBottle(.31*part(p,0,.27))}{/if}
  {#if saute && p>.249 && add<1}<g transform={tipped(add,lip)} opacity={1-ease(add,.85,1)}>{@render plate()}</g>{/if}
  {#if !saute || add>0}<g opacity={1-cook*.96}>{#each aromatics as s (s.i)}
    {@const x=(s.x*Math.cos(theta)-s.y*3.3*Math.sin(theta))*.9}
    {@const y=s.x*Math.sin(theta)/5+s.y*.72*Math.cos(theta)}
    {@const pos=transfer(add,lip,44*s.x/66,9*s.y/14,157+x,120+y,s.i)}
    <g transform="translate({pos.x} {pos.y}) rotate({s.a+theta*15})" style:filter="brightness({1-.10*stir})"><path d="m-4 -1 2 -2.6 4.7 .6 1.1 3.2 -3.4 2.2 -4.1 -.8Z" fill={s.kind==='garlic'?'#f7e9be':'#e0af6b'} stroke={s.kind==='garlic'?'#9b7955':'#98643f'} stroke-width="1"/></g>
  {/each}</g>{/if}
  {#if saute}
    {#if p>.48 && p<.99}<g opacity={ease(p,.48,.53)-ease(p,.93,.99)}><WoodenSpoon x={157+43*Math.sin(theta)} y={120+9*Math.cos(theta)-25*(1-ease(p,.48,.53))} angle={28+11*Math.sin(theta)}/></g>{/if}
    {#if p>.53}<g opacity={ease(p,.53,.62)}>{@render clock(68,61,'1–2 min',stir)}</g>{/if}
  {:else}
    {#if tom<1}<g transform={tipped(tom,lip)} opacity={1-ease(tom,.84,1)}>{@render plate()}</g>{/if}
    <g opacity={1-cook}>{#each specks as s (s.i)}{@const pos=transfer(tom,lip,45*s.x,10*s.y,157+64*s.x,120+11*s.y,s.i)}<g transform="translate({pos.x} {pos.y}) rotate({s.angle}) scale(.84)">{@render chunk('tomato',s.i)}</g>{/each}</g>
    {@render measure(part(p,.24,.41),148,63,true)}{@render measure(part(p,.40,.55),176,60,false)}
    {#if p>=.52}<g opacity={1-ease(p,.68,.79)}>{@render season(part(p,.52,.70),true)}</g>{/if}
    {#if cook>0}<g opacity={cook}>{@render bubbles(p,157,120,59,12,.54)}{@render steam(170,99,p)}{@render clock(67,63,'20 min',part(p,.66,.98))}</g>{/if}
  {/if}
{/snippet}
{#if step===6}{@render combine()}{:else if step===8}{@render chill()}{:else if step===11 || step===12}{@render panSauce()}{/if}
