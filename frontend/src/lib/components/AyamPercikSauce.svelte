<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './KitchenWok.svelte';
  import { bowl, spoon, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { timer } from './PadThai.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { pourJug } from './FishStewWithRouilleFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { spice } from './LambRoganJoshFood.svelte';
  import { paste, sauce, spicePositions } from './AyamPercikFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const bubbles=Array.from({length:24},(_,i)=>{const a=i*2.40;const r=Math.sqrt((i+.5)/24);return {i,x:Math.cos(a)*r*76,y:Math.sin(a)*r*21};});
</script>

{#snippet bubbling(t:number, strength:number)}
  <g transform="translate(146 119)">
    {#each bubbles as b (b.i)}
      {@const cycle=(t*(2.5+.3*(b.i%4))+b.i*.253)%1}
      {#if b.i<3+strength*21&&cycle>.12&&cycle<.92}
        {@const r=(2.5+2.6*strength+.6*(b.i%3))*Math.sin(Math.PI*(cycle-.12)/.80)}
        <ellipse cx={b.x} cy={b.y} rx={r} ry={r*(cycle>.70?.39:.70)} fill={cycle>.70?'none':'#ecaa70'} stroke={cycle>.70?'#f9c590':'#a95f39'} stroke-width="1.15" opacity={.75+.25*strength}/>
      {/if}
    {/each}
  </g>
{/snippet}
{#snippet stir(t:number,turns:number,rx=47)}
  {@const down=ease(t,0,.13)-ease(t,.86,1)}
  {@const angle=part(t,.11,.90)*Math.PI*2*turns}
  {#if down>0}<g opacity={Math.min(1,down*4)}><WoodenSpoon x={144+rx*Math.sin(angle)} y={118+7*Math.cos(angle)-38*(1-down)} angle={26-16*Math.sin(angle)}/></g>{/if}
{/snippet}
{#snippet spoonTip(t:number,x:number,y:number,color:string,powder=false)}
  {@const pour=part(t,.28,.74)}
  {@const tail=ease(t,.78,1)}
  {#if t>0&&t<1}
    <g transform="translate({x+18*tail} {y-17*(1-ease(t,0,.19))-20*tail}) rotate({-28*ease(t,.20,.43)}) scale(.79)" opacity={ease(t,0,.12)-tail}>
      {@render spoon()}<ellipse rx={12*(1-pour)} ry={4.6*(1-pour)} transform="rotate(-20)" fill={color} stroke="none"/>
    </g>
    {#each [0,.16,.32] as d,i (d)}
      {@const fall=part(t,.31+d,.57+d)}
      {#if fall>0&&fall<1}<ellipse cx={x-5+i*2.5} cy={mix(y+2,118,fall*fall)} rx={powder?1.5:3.3} ry={powder?1.2:4.7} fill={color} stroke="none"/>{/if}
    {/each}
  {/if}
{/snippet}
{#snippet salt(t:number,x:number)}
  {#if t>0&&t<1}
    <g opacity={ease(t,0,.13)-ease(t,.84,1)}>{@render shaker(x,false,t)}</g>
    {#each bubbles.slice(0,11) as b (b.i)}
      {@const fall=part(t,.10+b.i*.047,.44+b.i*.047)}
      {#if fall>0&&fall<1}<ellipse cx={x+Math.sin(b.i*2.3)*6+b.x*.08*fall} cy={mix(65,118,fall*fall)} rx="1.5" ry="1.05" fill="#fff5da" stroke="#cabb9e" stroke-width=".45"/>{/if}
    {/each}
  {/if}
{/snippet}
{#snippet fry()}
  {@const tip=ease(p,.015,.14)-ease(p,.235,.31)}
  {@const angle=37*tip*Math.PI/180}
  {@const slide=ease(p,.075,.16)}
  {@const fall=part(p,.16,.235)}
  {@const land=ease(p,.235,.32)}
  {@const cooked=ease(p,.245,.93)}
  {@const depart=ease(p,.235,.32)}
  {@const x=mix(138-.62*71*(1-slide)*Math.cos(angle),143,fall)}
  {@const y=mix(90-.62*71*(1-slide)*Math.sin(angle),120,fall*fall)}
  {@render burner(.87-.31*ease(p,.61,.73))}<Skillet/>
  {#if depart<1}<g transform="translate({138-91*depart} {90-57*depart}) rotate({37*tip}) scale(.62) translate(-71 0)" opacity={1-depart}>{@render bowl()}</g>{/if}
  <g transform="translate({x} {y}) rotate({37*tip*(1-fall)}) scale({mix(.62,1.38+.43*cooked,land)} {mix(.62,1.28,land)})">{@render paste(cooked)}</g>
  <path d="M102 123q12 -10 23 -6l14 3" fill="none" stroke="#665845" stroke-width="3.4" opacity={ease(p,.42,.51)-ease(p,.69,.78)}/>
  {@render stir(part(p,.24,.53),1.25,43)}
  {@render spoonTip(part(p,.52,.73),133,78,'#b1dae1')}
  <ellipse cx="133" cy="119" rx="13" ry="4.3" fill="#e6d3ac" opacity={.8*(ease(p,.62,.68)-ease(p,.73,.81))} stroke="none"/>
  {@render stir(part(p,.73,.985),1.05,47)}
  <g opacity={ease(p,.22,.36)}>{@render steam(170,93,p)}</g>
  <g transform="translate(219 -1) scale(.80)" opacity={ease(p,.22,.32)}>{@render timer('10 min',cooked)}</g>
{/snippet}
{#snippet addIngredients()}
  {@const coconut=part(p,.18,.38)}
  {@const water=part(p,.37,.53)}
  {@const creamy=ease(coconut,.30,.83)}
  {@const diluted=ease(water,.34,.87)}
  {@const stirred=ease(p,.75,.98)}
  {@render burner(.62)}<Skillet/>
  {#if creamy<1}<g transform="translate(143 120) scale(1.81 1.28)">{@render paste(1)}</g>{/if}
  {#if creamy>0}<g transform="translate(146 120) scale({.76+.18*creamy+.06*diluted} {.72+.16*creamy+.12*diluted})" opacity={creamy}>{@render sauce(0,false)}</g>{/if}
  <g transform="translate(109 119) scale({ease(p,.075,.16)*(1-.9*stirred)})"><path d="M-15 0q1 -5 7 -5q1 -8 10 -5q6 -1 8 4q6 0 7 6q-8 7 -25 4Z" fill="#724635" stroke="#633d2c" stroke-width="1.15"/><path d="M-9 -2q4 -3 8 -3" fill="none" stroke="#ae7854"/></g>
  {@render spoonTip(part(p,0,.185),111,74,'#784a34')}
  {#if coconut>0&&coconut<1}{@render pourJug(coconut,158,68,'#f6edd6',.96)}{/if}
  <path d="M151 117q14 -9 33 -4t19 9q-5 7 -22 5m-17 -6q13 -4 23 -1" stroke="#fff1d2" stroke-width="4.6" fill="none" opacity={creamy*(1-stirred)}/>
  {#if water>0&&water<1}{@render pourJug(water,202,68,'#accfd1',.84)}{/if}
  {@render spoonTip(part(p,.52,.64),112,79,'#fff4d4',true)}
  <g fill="#fce9c0" stroke="none" opacity={ease(p,.58,.62)*(1-stirred)}>{#each bubbles.slice(0,9) as b (b.i)}<circle cx={110+b.x*.13} cy={120+b.y*.09} r="1.4"/>{/each}</g>
  {@render salt(part(p,.62,.74),180)}
  {#if p>.67&&p<.82}
    {@const tip=ease(p,.69,.74)}
    {@const out=ease(p,.77,.82)}
    <g transform="translate({162-45*out} {66-35*out}) rotate({37*tip}) scale(.37) translate(-69 0)" opacity={ease(p,.67,.71)-out}>
      {@render bowl()}
      {#each spicePositions as s,i (s)}
        {@const slip=ease(p,.69+.012*i,.72+.012*i)}
        {#if slip<1}<g transform="translate({mix(-28+i*13,69,slip)} {-2+2*slip}) rotate({s[2]}) scale(1.3)">{@render spice(i<3?'clove':'cardamom')}</g>{/if}
      {/each}
    </g>
  {/if}
  {#each spicePositions as s,i (s)}
    {@const drop=ease(p,.72+.012*i,.82+.012*i)}
    {#if drop>0}<g transform="translate({146+mix(16,s[0]*Math.cos(stirred*6.28)-s[1]*2*Math.sin(stirred*6.28),drop)} {mix(66,120+s[1]*Math.cos(stirred*6.28)+s[0]*.22*Math.sin(stirred*6.28),drop*drop)}) rotate({s[2]+stirred*96}) scale(.78)">{@render spice(i<3?'clove':'cardamom')}</g>{/if}
  {/each}
  {@render stir(part(p,.77,1),1.36,51)}
{/snippet}

{#snippet heatSauce()}
  {@const simmer=step===8}
  {@const change=ease(p,.07,.49)}
  {@const strength=simmer?1-.83*change:.11+.89*change}
  {@const reduce=simmer?ease(p,.24,.96):0}
  {@render burner(simmer?1.28-.71*change:.62+.66*change)}<Skillet/>
  <g transform="translate(146 120)">{@render sauce(reduce,true,simmer?6.28*ease(p,.50,.76):0)}</g>
  {@render bubbling(p,strength)}
  <g opacity={.30+.68*strength}>{@render steam(124,92,p)}{@render steam(177,89,p+.2)}</g>
  {#if simmer}
    {@render stir(part(p,.48,.80),1.02,52)}
    <g transform="translate(209 0) scale(.84)">{@render timer('10 min',reduce)}</g>
  {/if}
{/snippet}
{#snippet taste()}
  {@const dip=ease(p,.04,.22)}
  {@const lift=ease(p,.24,.48)}
  {@const x=143-53*lift}
  {@const y=65+55*dip-98*lift}
  {@render burner(.56)}<Skillet/>
  <g transform="translate(146 120)">{@render sauce(1,true,Math.PI*2*ease(p,.72,.95))}</g>
  {@render bubbling(p,.13)}
  {#if lift<1}<g transform="translate({x} {y}) rotate({-22*lift}) scale(.81)" opacity={1-ease(lift,.75,1)}>{@render spoon()}<ellipse rx="11" ry="4.8" transform="rotate(-21)" fill="#d68f58" stroke="none" opacity={ease(p,.20,.28)}/></g>{/if}
  {@render salt(part(p,.48,.73),159)}
  {@render stir(part(p,.72,.99),1.12)}
{/snippet}
{#snippet cool()}
  {@const wide=ease(p,.025,.27)}
  {@const move=ease(p,.24,.63)}
  {@const chill=ease(p,.58,.98)}
  <g transform="translate({mix(146,85,wide)} 120) scale({mix(1,.66,wide)}) translate(-146 -120)">
  {@render burner(.56*(1-ease(p,.12,.27)))}
  <g transform="translate(190 0)" opacity={ease(p,.19,.29)} stroke="#a37a51" fill="#c79e6e" stroke-width="1.6">
    <path d="M67 151q72 -17 147 1l8 9q-75 24 -162 2Z"/><path d="M83 153q58 -10 118 1 M81 162q65 7 116 -3" stroke="#ebc695" fill="none"/>
  </g>
  <g transform="translate({190*move} {-30*Math.sin(Math.PI*move)}) rotate({-3*Math.sin(Math.PI*move)} 143 115)">
    <Skillet/><g transform="translate(146 120)">{@render sauce(1)}</g>
    {#if move<.75}<g opacity={1-move}>{@render bubbling(p,.13)}</g>{/if}
    <g opacity={1-chill}>{@render steam(124,96,p)}{@render steam(177,91,p+.3)}</g>
  </g>
  </g>
{/snippet}
{#if step===5}{@render fry()}{:else if step===6}{@render addIngredients()}{:else if step===7||step===8}{@render heatSauce()}{:else if step===9}{@render taste()}{:else if step===10}{@render cool()}{/if}
