<svelte:options namespace="svg" />
<script lang="ts">
  import { burner } from './CarbonaraFood.svelte';
  import { pot, stream } from './OssobucoFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { bowl, sieve, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { longGrain, grains } from './CurryRiceWithChickenFood.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { seed, stir } from './LambBiryaniFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const boils=sites(20), seeds=sites(16), water='#9fc8c9';
</script>
{#snippet boiling(heat:number,starch:number)}
  <ellipse cx="160" cy="93" rx="93" ry="22.5" fill={water} stroke="none"/>
  <ellipse cx="160" cy="93" rx="93" ry="22.5" fill="#d5d9bb" opacity={starch*.66} stroke="none"/>
  <path d="M77 91q12 -8 29 -8m65 25q26 0 42 -6" stroke="#dcefe1" fill="none" stroke-width="2"/>
  {#each boils as s (s.i)}
    {@const f=(p*6+s.i*.37)%1}
    {@const vigor=ease(heat,.026*(s.i%7),.53+.026*(s.i%7))}
    <g transform="translate({160+84*s.x} {93+17*s.y-1.6*f})" opacity={vigor*(.92-.57*f)} fill="none" stroke="#e9f4e3" stroke-width={.85+1.15*vigor}>
      <ellipse rx={.7+(1.6+3.4*f)*vigor} ry={.5+(.7+2.7*f)*vigor}/>
      {#if s.i%3===0}<path d="M-5 -2q2 -3 5 -2m2 6q4 0 6 -2"/>{/if}
    </g>
  {/each}
{/snippet}
{#snippet parboil()}
  {@const load=part(p,.01,.26)}
  {@const salt=part(p,.19,.33)}
  {@const cumin=part(p,.27,.39)}
  {@const turn=part(p,.37,.52)}
  {@const cook=ease(p,.50,.66)}
  {@const move=ease(p,.665,.755)}
  {@const pour=part(p,.755,.98)}
  {@const lift=ease(p,.91,.995)}
  {@const leave=ease(pour,.81,1)}
  {@const sy=111-13*lift}
  {@const lipY=80}
  {@const potTransform=pour>0?tipPose(pour,151,lipY,50,95)+' translate(-160 -93)':`translate(${mix(160,101,move)} ${mix(93,lipY,move)-13*Math.sin(Math.PI*move)}) scale(${mix(1,50/95,move)}) translate(-160 -93)`}
  <g opacity={1-move}>{@render burner(160,180,.95)}</g>
  {#if move>0}<g opacity={move} transform="translate({212+110*(1-move)} 151) scale(.99 .86)">{@render bowl()}
    <ellipse rx={60*Math.sqrt(ease(pour,.27,.81))} ry={12*Math.sqrt(ease(pour,.27,.81))} fill="#cbd7c5" stroke="none"/>
  </g><g opacity={move} transform="translate({212+110*(1-move)} {sy}) scale(.84)">{@render sieve()}</g>{/if}
  {#if leave<1}<g transform={potTransform} opacity={1-leave}>
    {@render pot('#829093')}
    <g transform="translate({93*ease(pour,.21,.76)} 0) translate(160 93) scale({1-ease(pour,.21,.76)} {1-.78*ease(pour,.21,.76)}) translate(-160 -93)">{@render boiling(1-move,cook)}</g>
    {#if load<1}<g transform={tipPose(load,148,55,42,61)} opacity={1-ease(load,.81,1)}>{@render sieve()}</g>{/if}
    {#if pour===0}
      {#each grains as s (s.i)}
        {@const a=.71*Math.sin(4*Math.PI*turn)}
        <g transform="{feedPose(load,148,55,42,s.x,s.y,s.i/85,160+78*(s.x*Math.cos(a)-s.y*Math.sin(a)),93+15*(s.y*Math.cos(a)+s.x*Math.sin(a)))} rotate({s.angle+19*a}) scale(.88)">{@render longGrain(s.i,.3+.5*cook,0)}</g>
      {/each}
      {#if p>=.19}<g opacity={1-ease(p,.36,.53)}>{@render powder(salt,170,93,'#fff9e0',true)}</g>{/if}
      {#if p>=.27}
        {#if cumin<1}<g transform="translate(176 57) rotate({-41*ease(cumin,.07,.29)}) scale(.70)" opacity={1-ease(cumin,.77,1)}>{@render spoon()}</g>{/if}
        {#each seeds as s (s.i)}
          {@const fall=part(cumin,.20+.022*s.i,.53+.022*s.i)}
          <g transform="translate({mix(176+5*s.x,160+75*s.x,fall)} {mix(57+s.y*2,93+15*s.y,fall*fall)}) scale(.78)">{@render seed(s.i)}</g>
        {/each}
      {/if}
    {/if}
    {@render stir(turn)}
    <g transform="translate(158 76)">{@render steam(p,.72*(1-move))}</g>
  </g>{/if}
  {#if p>=.50 && move<1}<g opacity={ease(p,.49,.52)*(1-move)}>{@render clock(46,39,'≈7 min',cook)}</g>{/if}
  {#if pour>0}
    {@const flow=ease(pour,.22,.33)-ease(pour,.70,.79)}
    {@render stream(151,lipY,207,sy,'#c7d7c9',6,flow)}
    {#each grains as s (s.i)}
      <g transform="{feedPose(pour,151,lipY,50,s.x,s.y,s.i/85,212+40*s.x,sy-2+6.6*s.y)} rotate({s.angle}) scale(.88)">{@render longGrain(s.i,.8,0)}</g>
    {/each}
    {#each seeds as s (s.i)}<g transform="{feedPose(pour,151,lipY,50,s.x,s.y,s.i/15,212+40*s.x,sy-2+6.6*s.y)} scale(.78)">{@render seed(s.i)}</g>{/each}
    {#each [-19,-6,8,21] as dx,i (dx)}{@const f=(p*22+i*.27)%1}<path d="M0 -2q-3 3 -1.3 4.1q2.7 1.4 2.4 -1Z" transform="translate({212+dx} {sy+30+(150-sy-30)*f})" fill="#bdd5ce" stroke="none" opacity={(ease(pour,.23,.40)-ease(p,.95,1))*(1-.45*f)}/>{/each}
  {/if}
{/snippet}
{#if step===18}
  {@const heat=ease(p,.13,.9)}
  {@render burner(160,180,.28+.72*ease(p,.01,.24))}{@render pot('#829093')}{@render boiling(heat,0)}
  <g transform="translate(150 75)">{@render steam(p,heat*.83)}</g>
{:else if step===19}{@render parboil()}{/if}
