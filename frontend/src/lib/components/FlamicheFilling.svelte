<svelte:options namespace="svg" />

<script lang="ts">
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { beat } from './PancakeBatter.svelte';
  import { yolk } from './CarbonaraEggs.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { custard, greens, leekBed, powderSpoon, ring, tart } from './FlamicheFood.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const yolks=[[-37,0],[-13,4],[12,-3],[38,3]];
  const spices=sites(20);
</script>

{#snippet cream()}
  <path d="M-61 1 Q-58 -9 -43 -8 Q-31 -19 -15 -14 Q-4 -21 9 -15 Q28 -19 40 -10 Q54 -10 60 -1 Q61 6 46 8 Q27 14 9 10 Q-10 15 -26 10 Q-49 14 -61 1Z" fill="#fff5dd" stroke="#cabb9d" stroke-width="1.3" />
  <path d="M-41 -5 q8 -8 19 -4 q8 1 11 -3 M3 -8 q9 -6 18 -1 q5 4 14 2" fill="none" stroke="#ddcfb3" stroke-width="1.7" />
{/snippet}
{#if step===21}
  {@const whisk=part(p,.19,.73)}
  {@const blend=ease(whisk,.12,.87)}
  {@const season=part(p,.70,.97)}
  <g transform="translate(161 129)">{@render bowl()}{@render custard(0)}
    {#if blend<1}
      <g transform="scale({1-.18*blend} {1-.23*blend})" opacity={1-blend}>
        {@render cream()}
        <path d="M-56 -2 Q-50 -9 -38 -8 Q-29 -12 -21 -7 Q-11 -.4 -21 5 Q-29 12 -46 7 Q-58 6 -56 -2Z" fill="#ebe4bc" stroke="#c3ba95" stroke-width="1" />
      </g>
      {#each yolks as h,i (h)}
        <g transform="translate({h[0]+7*blend*Math.sin(whisk*14+i)} {h[1]}) scale({1+.34*blend} {1-blend})">{@render yolk(0,0,.98)}</g>
      {/each}
    {/if}
    {#each spices as s (s.i)}
      {#if p>.05+.004*s.i}<ellipse cx={mix(-4+s.x*15,s.x*53,blend)} cy={mix(-1+s.y*3,s.y*10,blend)} rx="1" ry=".73" fill="#987953" stroke="none" />{/if}
    {/each}
    {#if whisk>0 && whisk<1}<g fill="none" stroke="#fff0c1" stroke-width="1.8" opacity={Math.sin(whisk*Math.PI)} transform="translate({10*Math.sin(whisk*14)} 0)"><path d="M-42 -.5 Q-29 -11 1 -8 Q35 -7 33 -.5 M-12 5 Q11 9 32 3" /></g>{/if}
  </g>
  {#if p<.22}{@render powderSpoon(part(p,0,.22),160,125,'#91704b')}{/if}
  {@render beat(160,127,whisk)}
  {#if season>0 && season<1}
    {@const show=ease(season,0,.11)-ease(season,.79,1)}
    <g opacity={show}>{@render shaker(142,false,season)}{@render shaker(184,true,season)}</g>
    {#each spices as s (s.i)}
      {@const fall=(season*2+s.i*.073)%1}
      <circle cx={(s.i%2?184:142)+3*Math.sin(22*season)+s.x*fall*16} cy={64+63*fall} r="1.2" fill={s.i%2?'#574b3f':'#faf4e1'} stroke="#9c8b75" stroke-width=".45" opacity={show} />
    {/each}
  {/if}
{:else if step===22}
  {@const tip=ease(p,.02,.22)}
  {@const pour=part(p,.12,.60)}
  {@const out=ease(p,.53,.67)}
  {@const stir=part(p,.49,.95)}
  <g transform="translate(165 128)">{@render bowl()}{@render custard()}</g>
  {#if out<1}<g transform="translate({91+13*tip-80*out} {63+4*tip-30*out}) rotate({25*tip}) scale(.79)" opacity={1-out}>{@render plate()}</g>{/if}
  {#each greens as s (s.i)}
    {@const fall=ease(pour,.015*s.i,.38+.015*s.i)}
    {@const turn=.42*Math.sin(stir*14)}
    {@const tx=165+51*(s.x*Math.cos(turn)-s.y*Math.sin(turn))}
    {@const ty=126+10*(s.x*Math.sin(turn)+s.y*Math.cos(turn))}
    <g transform="translate({mix(91+13*tip+40*s.x,tx,fall)} {mix(61+s.y*6+tip*(4+16*s.x),ty,fall*fall)}) rotate({s.angle*.50+stir*8}) scale({.73+.13*fall})">{@render ring(s.i,1)}</g>
  {/each}
  {#if stir>0 && stir<1}
    {@const down=ease(stir,0,.1)-ease(stir,.85,1)}
    <g opacity={Math.min(1,3*down)}><WoodenSpoon x={166+31*Math.cos(stir*14)} y={126+5*Math.sin(stir*14)-31*(1-down)} angle={27+11*Math.cos(stir*14)} /></g>
  {/if}
{:else if step===23}
  {@const clock=part(p,.035,.92)*4}
  {@const i=Math.min(3,Math.floor(clock))}
  {@const f=clock-i}
  {@const scoop=ease(f,.11,.25)}
  {@const cross=ease(f,.28,.59)}
  {@const release=ease(f,.60,.75)}
  {@const back=ease(f,.78,1)}
  {@const crop=ease(p,.90,.99)}
  {@const source=1-(i+scoop)/4}
  {@const level=(i+release)/4}
  {@const dx=mix(181+10*i,160,crop)}
  {@const sx=mix(83,dx,cross-back*Number(i<3))}
  {@const sy=mix(75,130,cross-back*Number(i<3))-31*Math.sin(Math.PI*cross)-25*Math.sin(Math.PI*back)-18*(1-ease(f,0,.11))*(1-Number(i>0))}
  <g transform="translate({78-140*crop} 75) scale(.73)" opacity={1-crop}>
    {@render bowl()}
    {#if source>0}<g transform="scale({Math.sqrt(source)})">{@render custard()}{@render leekBed(1)}</g>{/if}
  </g>
  <g transform="translate({mix(200,160,crop)} {mix(135,121,crop)}) scale({mix(.86,1,crop)})">{@render tart(.74,.73,11,level)}</g>
  {#if p<.96}<g transform="translate({sx+39*ease(p,.9,.96)} {sy-60*ease(p,.9,.96)}) rotate({-27*release}) scale(.96)" opacity={1-ease(p,.90,.96)}>
    {@render spoon()}
    {#if scoop>0 && release<1}<g transform="scale({scoop*(1-release)})">
      <ellipse rx="14" ry="6.4" fill="#f2d594" stroke="#c4a46d" stroke-width="1" />
      <g transform="translate(-5 -1.6) rotate(-12) scale(.74)">{@render ring(i+2,1)}</g>
      <g transform="translate(5 .9) rotate(13) scale(.7)">{@render ring(i+5,1)}</g>
    </g>{/if}
  </g>{/if}
{/if}
