<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { spoonPour } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { cupPour } from './OssobucoFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { film } from './BrownStewChickenFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { aromatics, bits, bowlPork, marinade, pork } from './VietnameseGrilledPorkBunThitNuongFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const fridgeId=$props.id();
  const size=1.22;
  const baseX=160;
  const baseY=123;
  const sauceOrder=[0,4,1,5,2,6,3,7];
</script>

{#snippet mixMarinade()}
  {@const sugar=part(p,.015,.15)}
  {@const fish=part(p,.15,.27)}
  {@const soy=part(p,.27,.39)}
  {@const pepper=part(p,.39,.50)}
  {@const oil=part(p,.50,.65)}
  {@const stir=part(p,.65,.945)}
  {@const spin=stir*4*Math.PI}
  {@const dissolved=ease(stir,.09,.92)}
  {@const dip=ease(stir,0,.14)-ease(stir,.87,1)}
  {@const level=.22*ease(fish,.36,.78)+.16*ease(soy,.36,.78)+.62*ease(oil,.27,.78)}
  <g transform="translate({baseX} {baseY}) scale({size})">
    {@render bowl()}{@render marinade(level,dissolved)}
    {#if fish>0 && dissolved<1}<ellipse cx="-13" cy="1" rx={16*ease(fish,.36,.78)} ry={4*ease(fish,.36,.78)} fill="#bb894e" stroke="none" opacity={1-dissolved}/>{/if}
    {#if soy>0 && dissolved<1}<ellipse cx="13" cy="-2" rx={12*ease(soy,.36,.78)} ry={3.5*ease(soy,.36,.78)} fill="#4f382d" stroke="none" opacity={1-dissolved}/>{/if}
    {#if oil>0 && dissolved<1}<g opacity={ease(oil,.25,.79)*(1-dissolved)}><ellipse cx="-2" cy="3.5" rx="18" ry="3.5" fill="#dbb953" stroke="#b69b4d" stroke-width=".8"/><ellipse cx="22" cy="2" rx="4.7" ry="1.7" fill="#e2c36c" stroke="none"/></g>{/if}
    {@render aromatics(spin)}
  </g>
  {#if sugar<1}
    {@const tip=ease(sugar,.04,.24)-ease(sugar,.8,.98)}
    <g transform="translate(131 67) rotate({-61*tip}) scale(.72) translate(27 25)" opacity={1-ease(sugar,.84,1)}>{@render measuringCup(.72*(1-ease(sugar,.20,.74)),'#fff6dc')}</g>
  {/if}
  {#if dissolved<1}
    {#each bits as b (b.i)}
      {@const fall=part(sugar,.18+.010*b.i,.41+.010*b.i)}
      {#if fall>0}<rect x={mix(131+2*b.x,138+9*b.x+12*Math.sin(spin)*dissolved,fall)} y={mix(67,123-7*(1-Math.abs(b.x))+4*b.y,fall*fall)} width="2.5" height="1.9" rx=".5" fill="#fff6df" stroke="#dfcfac" stroke-width=".55" opacity={1-dissolved}/>{/if}
    {/each}
  {/if}
  {#if p>=.15 && fish<1}
    <g transform="translate(98 69)" stroke="#698279" stroke-width="1.3"><path d="M-13 0q8 -11 19 -3l7 -6v16l-7 -5Q-4 11 -13 0Z" fill="#98b4a8"/><circle cx="-7" cy="-1.6" r="1.3" fill="#364b44" stroke="none"/></g>
    {@render spoonPour(fish,144,122,'#b67e43',false)}
  {:else if p>=.27 && soy<1}{@render spoonPour(soy,174,121,'#51382e',true)}{/if}
  {#if p>=.39}<g opacity={1-.52*dissolved} transform="translate({9*Math.sin(spin)} {2*Math.sin(spin)})">{@render powder(pepper,178,125,'#483d32',true)}</g>{/if}
  {#if p>=.50 && oil<1}{@render cupPour(oil,155,60,158,126,'#d7b052',.56,.69)}{/if}
  {#if dip>0}
    <path d="M120 124q15 {-10+5*Math.sin(spin)} 40 -7t39 5q-5 9 -34 9" stroke="#c39762" stroke-width="1.7" fill="none" opacity={dip*.8}/>
    <g opacity={dip}><WoodenSpoon x={160+39*Math.cos(spin)*dip} y={123+7*Math.sin(spin)-28*(1-dip)} angle={31-15*Math.sin(spin)}/></g>
  {/if}
{/snippet}

{#snippet chill()}
  {@const pour=part(p,.015,.28)}
  {@const swings=8*part(p,.28,.66)}
  {@const k=Math.min(7,Math.floor(swings))}
  {@const f=swings-k}
  {@const seal=ease(p,.655,.765)}
  {@const cabinet=ease(p,.68,.78)}
  {@const stow=ease(p,.775,.855)}
  {@const close=ease(p,.875,.955)}
  {@const edge=mix(310,158,close)}
  {@const offset=12*(1-close)}
  {@const bx=mix(baseX,218,stow)}
  {@const by=mix(baseY,117,stow)-10*Math.sin(stow*Math.PI)}
  {@const s=mix(size,.415,stow)}
  {#if cabinet>0}
    <clipPath id="{fridgeId}-cabinet"><rect x="150" y="0" width="126" height="198"/></clipPath>
    <g transform="translate({102*(1-cabinet)} 0)" opacity={cabinet}><g clip-path="url(#{fridgeId}-cabinet)">{@render fridge()}</g></g>
  {/if}
  <g transform="translate({bx} {by}) scale({s})">{@render bowl()}{@render marinade(1)}{@render aromatics()}</g>
  {#if pour<1}<g transform={tipPose(pour,132,64,48,67)}>{@render plate()}</g>{/if}
  {#each bowlPork as b,i (b)}
    {@const phase=part(swings-sauceOrder.indexOf(i))}
    {@const lift=Math.sin(Math.PI*phase)}
    {@const coat=ease(phase,.32,.82)}
    {@const destX=bx+s*b[0]}
    {@const destY=by+s*(b[1]-1)-15*lift}
    <g transform="{feedPose(pour,132,64,48,b[0]/58,b[1]/13,i/7,destX,destY)} rotate({b[2]+15*lift}) scale({mix(.49,.69*s,ease(pour,.21+i*.05,.43+i*.05))} {.55*s*(1-.83*lift)})">{@render pork(i,coat)}</g>
  {/each}
  {#if p>.28 && p<.66}
    {@const a=bowlPork[sauceOrder[k]]}
    {@const b=bowlPork[sauceOrder[Math.min(k+1,7)]]}
    {@const reach=ease(p,.28,.30)-ease(p,.64,.66)}
    <g transform="translate({bx+s*mix(a[0],b[0],ease(f,.81,1))} {by+s*(mix(a[1],b[1],ease(f,.81,1))-1)-15*Math.sin(Math.PI*f)-21*(1-reach)}) scale(.64)" opacity={reach}>{@render tongs(1-ease(f,.07,.27)+ease(f,.70,.9))}</g>
  {/if}
  {#if seal>0}<g transform="translate({bx} {by-56*(1-seal)}) scale({s})" opacity={Math.min(1,seal*4)}>{@render film()}</g>{/if}
  {#if cabinet>0}
    <g transform="translate({102*(1-cabinet)} 0)" opacity={cabinet}>
      {#if edge>276}
        <path d="M276 60 L{edge} {60+offset} V{172+offset} L276 172Z" fill="#c3d6c9"/>
        {#each [103,139] as y (y)}<path d="M276 {y} l{edge-276} {offset} v6 l{276-edge} {-offset}Z" fill="#e5eee0" stroke="#96afa3" stroke-width="1.2"/>{/each}
      {:else}
        <g transform="matrix({(276-edge)/118} {-offset/118} 0 1 {edge} {60+offset})">
          <path d="M0 0H118V112H0Z M15 33V86H105V33Z" fill="#d5ded2" fill-rule="evenodd"/>
          <rect x="15" y="33" width="90" height="53" fill="#b9dddf" fill-opacity=".12" stroke="#889b9c"/>
          <path d="m22 48 10 -10m-9 17 15 -15" fill="none" stroke="#f1faf3" stroke-width="1.5"/>
          <path d="M14 12v16" stroke="#778d8d" stroke-width="3.8"/>
        </g>
      {/if}
    </g>
  {/if}
  {#if close>.8}<g opacity={ease(close,.8,1)}>{@render clock(91,74,'1 h',part(p,.955,1))}</g>{/if}
{/snippet}
{#if step===3}{@render mixMarinade()}{:else if step===4}{@render chill()}{/if}
