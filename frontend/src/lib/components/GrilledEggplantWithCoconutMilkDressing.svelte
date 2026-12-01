<svelte:options namespace="svg" />
<script lang="ts">
  import BalloonWhisk from './BalloonWhisk.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { bowl as pinchBowl } from './KitchenWok.svelte';
  import { lemonSqueeze } from './TarbesSaladFood.svelte';
  import { tin } from './SamlarKariKhmerRedCurryFood.svelte';
  import { jet, swirl } from './LaksaKingPrawnNoodlesFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { cream, flake, dressing } from './GrilledEggplantWithCoconutMilkFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const grains=sites(16);
</script>

{#snippet milk()}
  {@const t=part(p,0,.29)}
  {@const over=ease(t,0,.21)}
  {@const tip=ease(t,.09,.29)-ease(t,.75,.93)}
  {@const away=ease(t,.77,1)}
  {#if t<1}
    {@render jet(t,.27,.68,141,67,144,127,cream,6)}
    <g transform="translate({mix(94,141,over)-54*away} {mix(64,67,over)-38*away}) rotate({-98*tip}) scale(.94) translate(18 0)" opacity={1-away}>{@render tin('coconut',1-ease(t,.28,.7))}</g>
  {/if}
{/snippet}

{#snippet juiceMeasure()}
  {@const t=part(p,.218,.479)}
  {@const tilt=ease(t,.65,.79)-ease(t,.88,.99)}
  {@const juice=ease(t,.12,.50)-ease(t,.67,.85)}
  {#if t>0 && t<1}<g opacity={ease(t,0,.08)-ease(t,.90,1)}>
    {@render lemonSqueeze(part(t,0,.65),166,44,82,.83)}
    <g transform="translate(166 82) rotate({-51*tilt}) scale(.88)">
      {@render spoon()}
      {#if juice>0}<ellipse rx={10.8*Math.sqrt(juice)} ry={4.5*juice} transform="rotate(-20)" fill="#ebdb95" stroke="#b6a06c" stroke-width=".8"/>{/if}
    </g>
    {@render jet(t,.69,.79,158,88,157,126,'#efd997',2.7)}
  </g>{/if}
{/snippet}

{#snippet saltMeasure(t:number)}
  {@const tilt=ease(t,.12,.46)-ease(t,.8,1)}
  {#if t>0 && t<1}
    <g transform="translate(144 {77-20*ease(t,.8,1)}) rotate({-58*tilt}) scale(.70)" opacity={ease(t,0,.09)-ease(t,.81,1)}>
      {@render spoon()}
      <g opacity={1-ease(t,.27,.65)}><path d="M-12 2 Q-13 -2 -5 -6 Q2 -10 8 -6 Q14 -6 11 -3 Q-2 2 -12 2Z" fill="#fff9e8" stroke="#bcafa0" stroke-width="1"/>
        <path d="m-6 -3 1 -1 m4 -2 1 .2 m2 .8 1.5 -.4" stroke="#c2b9a2" fill="none"/>
      </g>
    </g>
    {#each grains as g (g.i)}
      {@const fall=part(t,.29+g.i*.016,.56+g.i*.016)}
      {#if fall>0 && fall<1}<path d="m-1 0 .7 -1.1 1.4 .3 -.3 1.4Z" transform="translate({138+g.x*(2+10*fall)} {81+45*fall*fall})" fill="#fffcf4" stroke="#c5b7a4" stroke-width=".55"/>{/if}
    {/each}
  {/if}
{/snippet}

{#snippet pepper(t:number)}
  {@const tip=ease(t,.09,.36)-ease(t,.82,1)}
  {#if t>0 && t<1}
    <g transform="translate(181 {76-21*ease(t,.83,1)}) rotate({-66*tip}) scale(.8) translate(29 0)" opacity={ease(t,0,.08)-ease(t,.87,1)}>
      {@render pinchBowl()}
      {#each grains as g (g.i)}{#if t<.24+g.i*.021}<g transform="translate({g.x*18} {g.y*3.6}) rotate({g.angle})">{@render flake(g.i)}</g>{/if}{/each}
    </g>
    {#each grains as g (g.i)}
      {@const fall=part(t,.24+g.i*.021,.52+g.i*.021)}
      {#if fall>0 && fall<1}<g transform="translate({181+g.x*(2+10*fall)} {76+(51+g.y*3)*fall*fall}) rotate({g.angle+137*fall})">{@render flake(g.i)}</g>{/if}
    {/each}
  {/if}
{/snippet}

{#snippet whisk()}
  {@const salted=ease(p,.467,.54)}
  {@const flakes=ease(p,.58,.67)}
  {@const stir=part(p,.66,.945)}
  {@const spin=stir*Math.PI*5}
  {@const lower=ease(p,.61,.68)-ease(p,.925,.99)}
  <g transform="translate(160 128) scale(1.11)">
    {@render bowl()}{@render dressing(ease(p,.10,.215),flakes,ease(stir,.02,.88))}
    <path d="M-19 2 Q-10 -2 -1 .3 Q7 1 11 -1" stroke="#e9cc7c" stroke-width="2.5" fill="none" opacity={ease(p,.414,.448)*(1-ease(stir,.02,.4))}/>
    {#each grains as g (g.i)}<rect x={-19+9*g.x} y={2+2.6*g.y} width="1.7" height="1.5" rx=".4" fill="#fffdf7" stroke="#c5b29a" stroke-width=".55" opacity={salted*(1-ease(stir,.025*g.i,.32+.029*g.i))}/>{/each}
  </g>
  {@render milk()}{@render juiceMeasure()}{@render saltMeasure(part(p,.423,.57))}{@render pepper(part(p,.524,.696))}
  {#if lower>0}
    {@render swirl(stir,'#ddc9a2',.60*(ease(stir,0,.09)-ease(stir,.87,1)),160,128)}
    <g transform="translate({160+30*Math.cos(spin)+13*(1-lower)} {128+7*Math.sin(spin)-52*(1-lower)}) rotate({21+14*Math.sin(spin)}) scale(.97)" opacity={Math.min(1,lower*2)}><BalloonWhisk/></g>
  {/if}
{/snippet}

{#snippet taste()}
  {@const dip=ease(p,.04,.22)}
  {@const sample=ease(p,.21,.53)}
  {@const adjust=part(p,.48,.83)}
  {@const combine=part(p,.73,.965)}
  {@const lower=ease(p,.70,.79)-ease(p,.932,.995)}
  <g transform="translate(160 128) scale(1.11)">
    {@render bowl()}{@render dressing(1,1)}
    <path d="M-13 1 Q-7 -3 3 -1 T17 -2" fill="none" stroke="#e5cb83" stroke-width="2.2" opacity={ease(adjust,.44,.77)*(1-ease(combine,.07,.8))}/>
  </g>
  {#if p<.53}
    <g transform="translate({mix(202,160,dip)+108*sample} {mix(85,128,dip)-151*sample}) rotate({-6-9*sample}) scale(.86)" opacity={1-ease(p,.465,.53)}>
      {@render spoon()}
      {#if dip>.92}<ellipse rx={10*ease(dip,.92,1)} ry={4.4*ease(dip,.92,1)} transform="rotate(-20)" fill={cream} stroke="none"/>
        <g transform="translate(2 -1) scale(.66)">{@render flake(1)}</g>
      {/if}
    </g>
  {/if}
  {#if adjust>0 && adjust<1}<g opacity={ease(adjust,0,.09)-ease(adjust,.86,1)}>{@render lemonSqueeze(adjust,168,62,128,.82)}</g>{/if}
  {#if lower>0}<g transform="translate({167+19*Math.sin(combine*Math.PI*2)} {128-42*(1-lower)+4*Math.cos(combine*Math.PI*2)}) rotate({22+7*Math.sin(combine*Math.PI*2)}) scale(.90)" opacity={lower}><BalloonWhisk/></g>{/if}
{/snippet}

{#if step===7}{@render whisk()}{:else if step===8}{@render taste()}{/if}
