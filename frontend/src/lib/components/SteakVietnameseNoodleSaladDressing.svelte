<svelte:options namespace="svg" />
<script lang="ts">
  import BalloonWhisk from './BalloonWhisk.svelte';
  import { spoon,board,ease,mix,part } from './ZucchiniKitchen.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { spoonPour } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';
  import { cutPiece } from './SpaghettiAllaPuttanescaFood.svelte';
  import { chilliSlice,dressing,specks } from './SteakVietnameseNoodleSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const halves=[0,1];
  const solids=['chilli','garlic','sugar','sugar'];
  const liquids=['#f2dfaa','#9a643b','#a1c9cd'];
</script>

{@render board()}
{#if step===4}
  {@const t=2*part(p,.035,.94)}
  {@const juice=.5*(ease(t,.35,.67)+ease(t,1.35,1.67))}
  <g transform="translate(161 135)">{@render dressing(juice*.70,0,0,0)}</g>
  {#each halves as h (h)}
    {@const f=part(t-h)}
    {@const raise=ease(f,.04,.30)-ease(f,.77,1)}
    {@const press=ease(f,.31,.52)-.44*ease(f,.66,.79)}
    {@const x=mix(59+h*205,157+h*9,raise)}
    {@const y=mix(128,74,raise)}
    {@render stream(x,y+4,161+h*3,134,'#c7ce78',4.4,ease(f,.34,.43)-ease(f,.62,.70))}
    <g transform="translate({x} {y}) rotate({(h?1:-1)*(8+156*raise)}) scale({.93*(1-.28*press)} {.93*(1+.07*press)})">{@render limeHalf()}</g>
  {/each}
{:else if step===5}
  {@const t=7*part(p,.015,.675)}
  {@const stir=part(p,.68,.96)}
  {@const swirl=stir*4*Math.PI}
  {@const dissolve=ease(stir,.08,.84)}
  <g transform="translate(161 135)">
    {@render dressing(.70+.1*(ease(t,4.32,4.77)+ease(t,5.32,5.77)+ease(t,6.32,6.77)),.32*ease(t,2.50,2.80)+.68*ease(t,5.32,5.77),0,0)}
  </g>
  {#each solids as kind,s (s)}
    {@const f=part(t-s)}
    {@const cx=kind==='chilli'?146:kind==='garlic'?169:181-(s-2)*12}
    {@const sy=80+9*ease(f,0,.26)-22*ease(f,.75,1)}
    {#if t>=s && f<1}<g transform="translate({cx+33*(1-ease(f,0,.25))+33*ease(f,.75,1)} {sy}) rotate({-46*ease(f,.23,.47)}) scale(.79)" opacity={1-ease(f,.75,1)}>{@render spoon()}</g>{/if}
    {#if t>=s && (s<2 || dissolve<1)}
      {#each specks as b (b.i)}
        {#if s>=2 || b.i%2===s}
          {@const drop=part(f,.28+.16*b.i/16,.52+.16*b.i/16)}
          {@const x=mix(cx+33*(1-ease(f,0,.25))+b.x*7,cx+9*b.x,drop)}
          {@const y=mix(sy+b.y*2,134+b.y*5,drop*drop)}
          {@const turn=swirl*(b.i%2?1:-1)}
          <g transform="translate({mix(x,161+53*(b.x*Math.cos(turn)-b.y*Math.sin(turn)),dissolve)} {mix(y,134+10*(b.x*Math.sin(turn)+b.y*Math.cos(turn)),dissolve)}) rotate({b.a+stir*60}) scale(.70)" opacity={s>=2?1-dissolve:1}>
            {#if kind==='sugar'}<path d="m-2 -1.5 2 -1.5 2.4 1.7 -.7 2.4 -2.6 .5Z" fill={b.i%2?'#b28147':'#deb173'} stroke="#956f43" stroke-width=".6"/>
            {:else if kind==='chilli'}{@render chilliSlice(b.i)}{:else}{@render cutPiece('garlic',b.i)}{/if}
          </g>
        {/if}
      {/each}
    {/if}
  {/each}
  {#each liquids as color,i (color)}{#if t>=4+i && t<5+i}
    <g transform="translate(161 135) scale({i===0?.73:i===1?.83:.96}) translate(-161 -135)">{@render spoonPour(t-4-i,159,135,color,false)}</g>
  {/if}{/each}
  {#if stir>0 && stir<1}
    {@const contact=ease(stir,0,.11)-ease(stir,.86,1)}
    <g opacity={contact}><path d="M128 135q11 6 29 5m28 -10q8 0 12 3" fill="none" stroke="#e9c987" stroke-width="2"/></g>
    <g transform="translate({161+34*Math.cos(swirl)} {133+6*Math.sin(swirl)-34*(1-contact)}) rotate({25+10*Math.sin(swirl)})" opacity={contact}><BalloonWhisk/></g>
  {/if}
{/if}
