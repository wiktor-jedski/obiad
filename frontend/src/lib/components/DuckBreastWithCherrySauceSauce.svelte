<svelte:options namespace="svg" />

<script module lang="ts">
  import { burner, bowl } from './KitchenWok.svelte';
  import { spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { tippedBowl } from './EggDropBroth.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { fat, plum, cherry, thyme, onionBit, onionSites, cherrySites, gravy, ripples, spicePass } from './DuckBreastWithCherrySauceFood.svelte';

  const herbs=[[-48,-6],[27,6],[-20,11],[35,-8],[6,-13],[-5,1],[57,8]];
  const pinches=[[-56,7],[-42,-8],[-32,14],[-20,-5],[-5,2],[8,14],[23,-10],[34,0],[43,11],[53,-6]];
  function inSkillet(x:number,y:number,angle:number,rx:number,ry:number) {
    return {x:146+rx*(x*Math.cos(angle)-y*Math.sin(angle)),y:120+ry*(x*Math.sin(angle)+y*Math.cos(angle))};
  }
  export { panSauce };
</script>

<script lang="ts">
  let {step,progress:p}:{step:number;progress:number}=$props();
</script>

{#snippet onions(added:number, soft:number, spin:number, covered=0)}
  {#each onionSites as pt (pt.i)}
    {@const f=ease(added,.125+pt.i*.008,.51+pt.i*.008)}
    {@const a=inSkillet(pt.x,pt.y,spin,72,17)}
    <g transform="translate({mix(86+pt.x*19,a.x,f)} {mix(59+pt.y*5,a.y,f*f)-8*Math.sin(f*Math.PI)}) rotate({pt.angle+spin*13}) scale({mix(.62,.85,f)})" opacity={1-.56*covered}>
      {@render onionBit(soft)}
    </g>
  {/each}
{/snippet}
{#snippet fruit(added:number, cooked:number, spin=0)}
  {#each cherrySites as pt (pt.i)}
    {@const f=ease(added,.12+pt.i*.031,.43+pt.i*.031)}
    {@const a=inSkillet(pt.x,pt.y,spin,69-3*cooked,17-cooked)}
    <g transform="translate({mix(84+pt.x*20,a.x,f)} {mix(58+pt.y*6,a.y-2,f*f)-10*Math.sin(Math.PI*f)}) rotate({pt.angle*.64+17*spin}) scale({mix(.6,.81-.10*cooked,f)} {mix(.6,.79-.18*cooked,f)})">
      {@render cherry(cooked)}
    </g>
  {/each}
{/snippet}
{#snippet scatterThyme(added:number, cooked:number)}
  {#each herbs as xy,i (xy)}
    {@const f=ease(added,.08+i*.066,.43+i*.066)}
    <g transform="translate({mix(215+(i%3)*3,146+xy[0],f)} {mix(57-Math.floor(i/3)*1.6,119+xy[1],f*f)}) rotate({i*38+f*33}) scale({.83-.11*cooked})">{@render thyme()}</g>
  {/each}
{/snippet}
{#snippet seasoning(salt:number, pepper:number)}
  {#each pinches as xy,i (xy)}
    {#if salt>(i+.5)/pinches.length}<path d="M{146+xy[0]} {119+xy[1]} l1.6 -1.6 1.4 1.5 -1.4 1Z" fill="#ecdac9" stroke="none" />{/if}
    {#if pepper>(i+.5)/pinches.length}<circle cx={148+xy[0]} cy={122+xy[1]} r="1.2" fill="#42302e" stroke="none" />{/if}
  {/each}
{/snippet}
{#snippet panSauce(cooked:number, thick:number, spin=0, seasoned=true)}
  <Skillet />{@render gravy(1,cooked,thick)}{@render onions(1,1,0,1)}{@render fruit(1,cooked,spin)}{@render scatterThyme(1,cooked)}
  {#if seasoned}{@render seasoning(1,1)}{/if}
{/snippet}

{#snippet fryOnion()}
  {@const load=part(p,.035,.43)}
  {@const angle=2*Math.PI*part(p,.43,.91)}
  {@const soft=ease(p,.46,.95)}
  {@const away=ease(load,.75,1)}
  {@render burner(.67)}<Skillet />{@render fat(.3)}
  {#if away<1}<g transform="translate({86-50*away} {59-23*away}) rotate({25*(ease(load,.02,.28)-away)})" opacity={1-away}>{@render bowl()}</g>{/if}
  {@render onions(load,soft,angle)}
  {#if p>.38 && p<.98}
    {@const dip=ease(p,.38,.45)-ease(p,.91,.98)}
    <g opacity={Math.min(1,dip*3)}><WoodenSpoon x={146+44*Math.sin(angle)} y={115+5*Math.cos(angle)-25*(1-dip)} angle={26+13*Math.sin(angle)} /></g>
  {/if}
  <g opacity={soft*.65}>{@render steam(141,90,p)}</g>
{/snippet}

{#snippet addFruit()}
  {@const drop=part(p,.015,.43)}
  {@const herb=part(p,.40,.65)}
  {@const juice=part(p,.64,.98)}
  {@const juiceIn=ease(juice,.23,.70)}
  {@const out=ease(drop,.76,.98)}
  {@render burner(.58)}<Skillet />{@render fat(.3*(1-juiceIn))}{@render gravy(juiceIn,0)}{@render onions(1,1,0,juiceIn)}
  {#if out<1}<g transform="translate({84-42*out} {59-20*out}) rotate({27*(ease(drop,.03,.24)-out)}) scale(1.1)" opacity={1-out}>{@render bowl()}</g>{/if}
  {@render fruit(drop,0)}
  {#if p>=.4}
    {@const spoonOut=ease(herb,.77,1)}
    {#if spoonOut<1}<g transform="translate({217+32*spoonOut} {58-15*spoonOut}) rotate({-30*ease(herb,.08,.32)}) scale(.78)" opacity={ease(herb,0,.065)-spoonOut}>{@render spoon()}</g>{/if}
    <g opacity={ease(herb,0,.065)}>{@render scatterThyme(herb,0)}</g>
  {/if}
  {#if p>=.625}<g opacity={ease(p,.625,.65)}>{@render cupPour(juice,170,119,'#a94b60',.55,61)}</g>{/if}
{/snippet}

{#snippet simmer()}
  {@const cooked=ease(p,.13,.93)}
  {@render burner(.58)}{@render panSauce(cooked,0,0,false)}{@render ripples(p,.2+.8*cooked)}
  <g opacity={.2+.65*cooked}>{@render steam(119,88,p)}{@render steam(174,89,p+.23)}</g>
  {@render clock(85,48,'5–10 min',part(p,.06,.96))}
{/snippet}
{#snippet seasonSauce()}
  {@const salt=part(p,.01,.46)}
  {@const pepper=part(p,.48,.96)}
  {@render burner(.55)}{@render panSauce(1,0,0,false)}{@render ripples(p,.7)}
  {@render seasoning(ease(salt,.15,.87),ease(pepper,.15,.87))}
  {@render spicePass(salt,90,201,121,119,false)}{@render spicePass(pepper,90,201,122,120,true)}
{/snippet}
{#snippet thicken()}
  {@const pour=part(p,.06,.60)}
  {@const stir=part(p,.19,.91)}
  {@const angle=stir*2*Math.PI*2}
  {@const thick=ease(p,.37,.93)}
  {@const dip=ease(p,.12,.20)}
  {@const lift=ease(p,.88,.98)}
  {@const x=145+40*Math.sin(angle)}
  {@const y=121+6*Math.cos(angle)-28*(1-dip)-36*lift}
  {@const tilt=-22+13*Math.sin(angle)+49*lift}
  {@render burner(.55)}{@render panSauce(1,thick,angle*.5)}{@render ripples(p,1-.42*thick)}
  <path d="M151 115 C141 119 117 115 119 122 C123 133 182 128 181 120 C180 111 146 109 141 116" fill="none" stroke="#e9c2b9" stroke-width="3.4" pathLength="1" stroke-dasharray="{ease(p,.19,.5)} 2" opacity={ease(p,.16,.22)-ease(p,.49,.79)} />
  <path d="M{148+40*Math.sin(angle)} {122+5*Math.cos(angle)} q-17 5 -34 0 q-6 -4 5 -7" fill="none" stroke="#bd7279" stroke-width={1+thick*2.7} opacity={thick*dip*.83} />
  {@render tippedBowl(pour,181,57,151,117,'#eee8d8')}
  {#if dip>0}
    <g opacity={Math.min(1,3*dip)}>
      <WoodenSpoon {x} {y} angle={tilt} />
      {#if lift>0}
        <g transform="translate({x} {y}) rotate({tilt})" opacity={lift}>
          <path d="M-8 -7 Q-5 -11 1 -10 Q6 -11 8 -8 Q10 -1 5 3 Q-4 9 -8 2Z" fill={plum} stroke="#602d38" stroke-width="1" />
          <path d="M-5 -4 q2 -3 5 -3" fill="none" stroke="#cf8187" />
        </g>
      {/if}
    </g>
  {/if}
  <g opacity=".55">{@render steam(102,90,p)}</g>
{/snippet}

{#if step===12}{@render fryOnion()}
{:else if step===13}{@render addFruit()}
{:else if step===14}{@render simmer()}
{:else if step===15}{@render seasonSauce()}
{:else if step===17}{@render thicken()}{/if}
