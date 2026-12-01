<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { burner, measuringCup, ripples, stream } from './CarbonaraFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { morsel, vegetables, tortellini, water } from './TortelliniWithBroccoliFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const veg = $derived(step===4 || step===5);
  const food = $derived(veg?vegetables:tortellini);
</script>

{#snippet packet(directions: boolean)}
  <path d="M-48 -22 L-42 -19 -37 -21 38 -18 44 -12 40 -7 45 4 38 11 -41 18 -48 14 -44 9 -49 5Z" fill="#d99c60" stroke="#95643d" />
  {#if directions}
    <path d="M-38 -16 L31 -14 35 6 -33 12Z" fill="#f8eaca" stroke="#ad8053" />
    <g fill="none" stroke="#765638" stroke-width="2">
      <path d="M-32 -2h16l-2 7h-12z M-34 -2h20 M-27 -5q-3 -3 0 -6 M-21 -5q-3 -3 0 -6" />
      <circle cx="-4" cy="-2" r="6" /><path d="M-4 -6v4l3 2 M8 -6h17 M8 -1h19 M8 4h12" />
    </g>
  {:else}
    <path d="M-38 -19 L32 -16 37 -9 -32 -8Z" fill="#9c5e40" stroke="none" />
    <path d="M-35 -7 Q-36 -11 -31 -11 L36 -11 40 4 -30 11 Q-33 11 -34 7Z" fill="#f2dcab" stroke="#bd9261" stroke-width="1.3" />
    <text x="-28" y="-11" fill="#fff6d8" stroke="none" font-size="8" font-family="system-ui,sans-serif" font-weight="700">250 g</text>
  {/if}
  <path d="M38 -18 Q46 -14 41 -7 L45 4 Q38 3 37 -5Z" fill="#8f623e" stroke="#9e7048" stroke-width="1" />
  <path d="M-42 -13 L-40 9 M-37 14 L33 8" fill="none" stroke="#f1c190" stroke-width="1.4" />
{/snippet}

{#if step===4 || step===6}
  {@const t = part(p,veg?.13:.025,veg?.69:.66)}
  {@const cook = ease(p,.49,.93)}
  {@const lipY = veg ? 65 : 76}
  <g transform="translate(167 123) scale(1.13) translate(-160 -112)">
    {@render burner(160,166,veg?mix(.90,.48,cook):.79)}
    <SoupVessel fill="#a7c7c7" />
    {#if veg}<ellipse cx="160" cy="112" rx="60" ry="15" fill={water} stroke="none" opacity={cook} />{/if}
  </g>
  {#if veg}
    {#if t<1}<g transform={tipPose(Math.min(t,.81),139,lipY,41,67)} opacity={1-ease(t,.81,1)}>{@render plate()}</g>{/if}
  {:else}
    {@const turn = ease(p,.68,.80)}
    <g transform={tipPose(Math.min(t,.24)*(1-ease(t,.79,1)),139,lipY,41,42)}>
      <g transform="scale({Math.abs(1-2*turn)} 1)">{@render packet(turn>=.5)}</g>
    </g>
  {/if}
  {#each food as b,j (b.i)}
    {@const order=j/(food.length-1)}
    {@const entered=ease(t,.24+.36*order,.43+.36*order)}
    {@const bob=entered*Math.sin(Math.min(p,.95)*21+b.i)*1.5}
    {@const puff=cook*entered}
    <g transform="{feedPose(t,139,lipY,41,b.sx,b.sy,order,167+b.sx*49+bob,123+b.sy*9+bob)} rotate({b.angle*.62+bob*3}) scale({.77+.22*puff})" opacity={1-.12*entered}>
      {@render morsel(b.kind,puff)}
    </g>
  {/each}
  <g transform="translate(167 123) scale(1.04)">{@render ripples(p,veg?1-.59*cook:.89)}</g>
  {@render steam(170,97,p)}
  {#if veg}
    {#if p<.24}{@render seasoning(part(p,0,.24),'salt',198,118,22)}{/if}
    {#if cook>0}<g opacity={cook}>{@render clock(253,60,'8–10′',cook)}</g>{/if}
  {/if}
{:else}
  {@const t = part(p,.015,veg?.56:.92)}
  {@const drained = ease(t,.18,.77)}
  {@const arrange = veg?ease(p,.555,.73):0}
  {@const shake = veg?0:Math.sin(4*Math.PI*part(p,.68,.94))*Math.sin(Math.PI*part(p,.68,.94))}
  {@const cx = veg?mix(160,252,arrange):178+5*shake}
  {@const cy = veg?mix(92,128,arrange):117-3*Math.abs(shake)}
  {@const basket = veg?.76:.93}
  {@const bx = mix(160,80,arrange)}
  {@const by = mix(146,98,arrange)}
  {@const tap = veg?ease(p,.728,.79)-ease(p,.92,.986):0}
  {@const reserve = veg?ease(p,.794,.915):0}
  {#if veg}
    <g transform="translate({bx+55.38} {by}) rotate({33*tap}) translate(-55.38 0) scale(.78)">
      {@render bowl()}
      {#if drained>0}<ellipse rx={63*Math.sqrt(drained)*(1-.19*reserve)} ry={13.6*Math.sqrt(drained)*(1-.29*reserve)} fill={water} stroke="#95aca1" stroke-width="1.1" />{/if}
    </g>
    {#if arrange>0}<g transform="translate(149 146) scale(.98)" opacity={ease(p,.65,.73)}>{@render measuringCup(.5*reserve,water)}</g>{/if}
    {@render stream('M135.38 98 Q147 102 149 126',.777,.93,p,water,4.7)}
    {#if reserve>0}<text x="149" y="185" text-anchor="middle" fill="#f5ecd8" stroke="none" font-family="system-ui,sans-serif" font-size="13" font-weight="700" opacity={ease(p,.88,.96)}>125 ml</text>{/if}
  {:else}{@render basin()}{/if}
  {#each [-33,-17,0,18,33] as dx,j (dx)}
    {@const fromY = cy+basket*(42-dx*dx*.007)}
    {@const toY = veg?145:169}
    {@render stream(`M${cx+dx*basket} ${fromY} Q${cx+dx*basket} ${fromY+6} ${cx+dx*basket*1.03} ${toY}`, .26+j*.015,.87-j*.012,t,veg?water:'#a6cdd0',2.4)}
  {/each}
  <g transform="translate({cx} {cy}) scale({basket})">{@render colander()}</g>
  {@const lipX = veg?121:139}
  {@const lipY = veg?54:68}
  {@const rim = veg?40:48}
  {#if t<1}<g transform="{tipPose(Math.min(t,.81),lipX,lipY,rim,65)} translate(-160 -112)" opacity={1-ease(t,.81,1)}>
    <SoupVessel fill="#796f62" />
    <clipPath id="{id}-water"><ellipse cx="160" cy="112" rx="60.3" ry="15.2" /></clipPath>
    <rect x={99+123*drained} y="95" width="124" height="34" fill={veg?water:'#a7c7c7'} stroke="none" clip-path="url(#{id}-water)" />
  </g>{/if}
  {@render stream(`M${lipX} ${lipY} Q${lipX+13} ${lipY+6} ${lipX+19} ${cy}`, .17,.76,t,veg?water:'#a6cdd0',5.9)}
  {#each food as b,j (b.i)}
    {@const order=j/(food.length-1)}
    {@const fall=ease(t,.24+.36*order,.43+.36*order)}
    <g transform="{feedPose(t,lipX,lipY,rim,b.sx,b.sy,order,cx+b.sx*47*basket,cy+b.sy*8*basket)} rotate({b.angle*.63}) scale({.70+.14*fall})">
      {@render morsel(b.kind)}
    </g>
  {/each}
  {#if !veg && p>.68 && p<.95}
    {#each [-25,-6,16] as dx,j (dx)}
      {@const drop=part(p,.70+j*.053,.81+j*.053)}
      {#if drop>0 && drop<1}<ellipse cx={178+dx} cy={151+17*drop*drop} rx="1.2" ry="2.3" fill="#a1c3c6" stroke="none" />{/if}
    {/each}
  {/if}
{/if}
