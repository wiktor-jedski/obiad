<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, measuringCup } from './CarbonaraFood.svelte';
  import { pan, clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { stream, bubbles } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { bowl, ease, part, mix, onionDie } from './ZucchiniKitchen.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { strand, ragout } from './BitterballenDutchMeatballsFood.svelte';
  let {step,progress:p}: {step:number;progress:number}=$props();
  const ingredients=sites(49);
  const flour=sites(20);
  const batch=$derived(3*part(p,.035,.92));
  const number=$derived(Math.min(2,Math.floor(batch)));
  const f=$derived(batch-number);
  const add=$derived(ease(f,.16,.42));
  const combine=$derived(ease(f,.40,.89));
  const turn=$derived(2*Math.PI*(number+combine));
</script>

{@render burner(160,182,step===9?.34:.60)}{@render pan(160,113,'#756d60')}
{#if step===6 || step===7}
  {@const dry=step===6}
  {@const made=(number+combine)/3}
  {@const tilt=ease(f,.01,.16)-ease(f,.43,.58)}
  {@const exit=ease(p,.85,.98)}
  {@const level=1-(number+add)/3}
  {@const flow=ease(f,.13,.19)-ease(f,.39,.45)}
  {@const amount=add*(1-combine)}
  {@const size=dry?Math.sqrt(made):1}
  <ellipse cx="160" cy="114" rx="79" ry="17.2" fill="#e9b64d" stroke="#d5a94b" stroke-width="1.25"/>
  {#if dry}<path d="M94 115q13 6 29 5m56-19q13-.3 23 3" fill="none" stroke="#ffdf79" stroke-width="1.6"/>{/if}
  {#if size>0}
    <g transform="translate(160 113) scale({dry?.98*size:1} {dry?size:1})">
      <path d="M-76 2 Q-79 -5 -64 -10 Q-51 -17 -33 -14 Q-11 -22 5 -16 Q23 -20 40 -14 Q60 -17 70 -8 Q82 -4 79 2 Q77 11 55 12 Q31 20 9 15 Q-9 22 -32 15 Q-51 17 -61 11 Q-76 10 -76 2Z" fill={dry?'#d8b478':`hsl(${37-3*made} 49% ${67+6*made}%)`} stroke="#ac8a5c" stroke-width="1.4"/>
      <path d="M-63 2 q13 -9 33 -8 m17 15 q14 2 30 -2 m7 -12 q15 -4 27 1" stroke="#efd29d" stroke-width={dry?3.5:3.5-made*1.7} fill="none"/>
    </g>
  {/if}
  {#if amount>0}
    <g transform="translate({127+17*combine} 112) scale({Math.sqrt(amount)})">
      {#if dry}<path d="M-22 3 Q-24 0 -18 -3 Q-12 -7 -8 -6 Q-2 -15 5 -10 Q12 -10 17 -4 Q25 -4 23 1 Q13 7 -3 6Z" fill="#faf1d8" stroke="#d8c9a7" stroke-width="1.1"/>
      {:else}<ellipse rx="36" ry="9" fill="#a96e39" stroke="#b18348"/><path d="M-25 1 q8 4 17 2 m11 -8 q8 0 14 2" stroke="#e7b679" fill="none" stroke-width="1.8"/>{/if}
    </g>
  {/if}
  {#if exit<1}
    <g opacity={1-exit}>
      {#if !dry}{@render stream(122,62,127,111,'#ae7540',5,flow)}
      {:else if flow>0}
        {#each flour as s (s.i)}
          {@const fall=(part(f,.13,.45)*2.1+s.i/20)%1}
          <ellipse cx={mix(122,127,fall)+s.x*(2+5*fall)} cy={62+48*fall*fall} rx={1.5+s.i%2} ry="1.45" fill="#f7edcf" stroke="none" opacity={flow}/>
        {/each}
      {/if}
      <g transform="translate({122-32*exit} {62-24*exit}) scale(-.84 .84) rotate({-61*tilt}) translate(27 25)">{@render measuringCup(level,dry?'#eee2c3':'#ab7444')}</g>
    </g>
  {/if}
  {@const engage=ease(p,.07,.17)}
  {@const leave=ease(p,.88,.98)}
  {#if engage>0 && leave<1}<g opacity={engage*(1-leave)}><WoodenSpoon x={159+42*Math.cos(turn)} y={113+8*Math.sin(turn)-29*(1-engage+leave)} angle={24+12*Math.sin(turn)}/></g>{/if}
{:else if step===8}
  {@const tip=part(p,.01,.44)}
  {@const blend=ease(p,.59,.94)}
  {@const spin=blend*3*Math.PI}
  <g transform="translate(160 113)">{@render ragout(blend,0,.24*spin)}</g>
  {#if tip<1}<g transform={tipPose(tip,139,65,56,71)}>{@render bowl()}</g>{/if}
  {#if blend<1}
    {#each ingredients as s (s.i)}
      {@const kind=s.i%7<3?0:s.i%7<5?1:2}
      <g transform={feedPose(tip,139,65,56,s.x*.44+(kind-1)*.52,s.y,s.i/48,157+s.x*58+blend*9*Math.sin(spin),112+s.y*11)} opacity={1-blend}>
        <g transform="rotate({s.angle+spin*9})">{#if kind===0}<g transform="scale(.7)">{@render strand(s.i)}</g>{:else if kind===1}<g transform="scale(.75)">{@render onionDie()}</g>{:else}<g transform="scale(.64)">{@render chopped()}</g>{/if}</g>
      </g>
    {/each}
    {#if p>=.31}<g opacity={1-blend}>{@render seasoning(part(p,.31,.52),'salt',133,111,30)}</g>{/if}
    {#if p>=.41}<g opacity={1-blend}>{@render seasoning(part(p,.41,.62),'pepper',168,111,27)}</g>{/if}
    {#if p>=.51}<g opacity={1-blend}>{@render seasoning(part(p,.51,.72),'nutmeg',194,114,24)}</g>{/if}
  {/if}
  {#if p>.58 && p<.99}<g opacity={ease(p,.58,.64)-ease(p,.92,.99)}><WoodenSpoon x={155+43*Math.cos(spin)} y={112+9*Math.sin(spin)-30*(1-ease(p,.58,.65)+ease(p,.93,.99))} angle={28+11*Math.sin(spin)}/></g>{/if}
{:else if step===9}
  {@const thick=ease(p,.18,.80)}
  {@const stir=part(p,.03,.80)}
  {@const sweep=stir*4*Math.PI}
  {@const lift=ease(p,.80,.95)}
  {@const x=160+42*Math.cos(sweep)}
  {@const y=113+9*Math.sin(sweep)-25*lift}
  <g transform="translate(160 113) scale({1-.065*thick} {1+.10*thick})">{@render ragout(1,thick,.42*Math.sin(sweep))}</g>
  {@render bubbles(p,160,113,73,15,.56*(1-.65*thick))}
  <g opacity=".55">{@render steam(141,84,p)}</g>
  <path d="M162 119 Q184 121 201 114" stroke="#8e6647" fill="none" stroke-width={2.2*thick} opacity={ease(p,.69,.79)}/>
  <WoodenSpoon {x} {y} angle={27+10*Math.sin(sweep)}/>
  {#if lift>0}<g transform="translate({x} {y}) rotate(27)" opacity={lift}>
    <path d="M-7 1 Q-10 -4 -6 -10 Q-6 -16 0 -13 Q6 -16 7 -8 Q12 -2 5 3 Q-1 6 -7 1Z" fill="#ae845d" stroke="#876043" stroke-width="1.1"/>
    <g transform="scale(.45)">{@render strand(1)}</g><path d="M2 -9l2 -1 1 2 -2 1Z" fill="#617747" stroke="none"/>
  </g>{/if}
  {@render clock(57,44,'2 min',stir)}
{/if}
