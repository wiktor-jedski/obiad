<svelte:options namespace="svg" />

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { pot, lid, cupPour, bubbles, stream } from './OssobucoFood.svelte';
  import { spoon, onionDie, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { feeder, transfer, garnish } from './PotatoSaladFood.svelte';
  import { oilMeasure } from './BakedWhiteSausageWithSauerkrautFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { spices } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { heart, carrotDie, slurryBowl } from './PoultryHeartGoulashFood.svelte';

  let {step, progress:p}: {step:number; progress:number} = $props();
  const id = $props.id();
  const onion = sites(31), carrots = sites(19), marjoram = sites(27), parsley = sites(18), grains = sites(15);
  const hearts = [[126,81,-16],[174,80,7],[200,86,-6],[101,94,4],[147,91,16],[221,98,-16],[117,104,-4],[173,104,10],[149,111,-11]];
  const aromatics = [[110,87,-5],[189,98,22],[133,107,0],[197,84,0],[95,99,0],[210,104,0]];
  const stockColor = '#dfa451', cream = '#f6f0d7';

  const onionLoad = $derived(step===5 ? part(p,.32,.71) : 1);
  const golden = $derived(step===5 ? ease(p,.71,.94) : 1);
  const heartLoad = $derived(step===6 ? part(p,0,.49) : 1);
  const sear = $derived(step===6 ? ease(p,.52,.94) : 1);
  const broth = $derived(step===7 ? ease(p,.24,.8) : +(step>7));
  const vegLoad = $derived(step===8 ? part(p,0,.65) : 1);
  const herbLoad = $derived(step===11 ? part(p,.19,.59) : 1);
  const flour = $derived(step===13 ? ease(p,.42,.90) : +(step>13));
  const thick = $derived(step===14 ? ease(p,.10,.65) : +(step>14));
  const simmer = $derived(step===9 ? ease(p,.20,.89) : +(step>9));
  const sauce = $derived(`rgb(${Math.round(207-44*simmer+26*flour-15*thick)},${Math.round(146-44*simmer+29*flour-13*thick)},${Math.round(69-12*simmer+29*flour-12*thick)})`);
  const turn = $derived(step===5 ? part(p,.67,.95) : step===6 ? part(p,.48,.96) : step===11 ? part(p,.48,.80) : step===13 ? part(p,.035,.94) : 0);
  const motion = $derived(Math.sin(turn*4*Math.PI));
  const oil = $derived(step===5 ? (ease(p,.103,.135)+ease(p,.263,.295))/2 : 1);
</script>

{#snippet pourBowl(t:number)}
  {@const leave = ease(t,.84,1)}
  <g transform="translate({-12*leave} {-6*leave})" opacity={1-leave}>
    {@render feeder(Math.min(t,.84))}
  </g>
{/snippet}

{#snippet onionLayer()}
  {#each onion as s (s.i)}
    <g transform={transfer(onionLoad,s.i,onion.length,160+85*s.x+5*motion,93+17*s.y+22+3*motion*Math.cos(s.i),s.angle,.82)}>
      {@render onionDie()}
      <path d="M-5 -2 L0 -4 L5 -2 L5 2 L1 5 L-5 2Z" fill="#d89a43" stroke="#99652f" stroke-width="1" opacity={golden} />
      <path d="m-4 -1 4 2 4 -2 M0 1v2" fill="none" stroke="#fae0a1" opacity={golden} stroke-width="1" />
    </g>
  {/each}
{/snippet}

{#snippet heartLayer()}
  {#each hearts as xy,i (xy)}
    <g transform={transfer(heartLoad,i,hearts.length,xy[0]+7*motion*Math.sin(i+.4),xy[1]+22+3*motion*Math.cos(i),xy[2]+9*motion,.54)}>
      <clipPath id="{id}-waterline{i}"><rect x="-26" y="-17" width="53" height={33-12*broth} /></clipPath>
      <g clip-path="url(#{id}-waterline{i})">{@render heart(sear)}</g>
      {#if broth>.8}<path d="M-16 4 q7 2 16 .3 t19 -.2" fill="none" stroke="#e3ae72" stroke-width="1.7" opacity={broth-.22} />{/if}
    </g>
  {/each}
{/snippet}

{#snippet ingredients()}
  <g transform="translate(0 -22)">
    {#if step===5 && p>=.32 && onionLoad<1}{@render pourBowl(onionLoad)}{/if}
    {#if step!==5 || p>=.32}{@render onionLayer()}{/if}
  </g>
  {#if broth>0}<ellipse cx={190-30*broth} cy="93" rx={94*broth} ry={23*broth} fill={sauce} stroke="none" opacity=".91" />{/if}
  {#if step>5}<g transform="translate(0 -22)">{#if step===6 && heartLoad<1}{@render pourBowl(heartLoad)}{/if}{@render heartLayer()}</g>{/if}
  {#if step>=8}
    <g transform="translate(0 -25)">
      {#if step===8 && vegLoad<1}{@render pourBowl(vegLoad)}{/if}
      {#each carrots as s (s.i)}
        <g transform={transfer(vegLoad,s.i,carrots.length+6,161+87*s.x+5*motion,93+18*s.y+25+2*motion*Math.sin(s.i),s.angle*.67,.69)} opacity={1-.1*simmer}>{@render carrotDie()}</g>
      {/each}
      {#each aromatics as xy,i (xy)}
        <g transform={transfer(vegLoad,i+carrots.length,carrots.length+6,xy[0]+4*motion,xy[1]+25+motion*Math.cos(i),xy[2],i<2?.83:.79)}>{@render spices(i)}</g>
      {/each}
    </g>
    {@const leaves = step===8 ? part(p,.61,.98) : 1}
    {#if step===8 && p>.61 && leaves<1}
      {@const leave = ease(leaves,.73,1)}
      <g transform="translate({189+47*leave} {43-5*leave}) rotate({20+46*ease(leaves,.03,.24)}) scale(.79)" opacity={1-leave}>{@render spoon()}</g>
    {/if}
    {#if step!==8 || p>.61}
      {#each marjoram as s (s.i)}
        {@const drop = ease(leaves,.15+.014*s.i,.38+.014*s.i)}
        <path d="M-1.6 0 q.1 -2 2.9 -1.6 q-.2 2.6 -2.9 1.6Z" transform="translate({mix(189+3*s.x,159+78*s.x,drop)} {mix(42+5*s.y,93+18*s.y,drop*drop)}) rotate({s.angle+s.i*19})" fill="#727c46" stroke="#5d653a" stroke-width=".45" />
      {/each}
    {/if}
  {/if}
  {#if step>=11 && (step!==11 || p>=.19)}<g transform="translate(0 -24)">
    {#if step===11 && herbLoad<1}{@render pourBowl(herbLoad)}{/if}
    {#each parsley as s (s.i)}
      {@const spread = step===11 ? ease(p,.52,.79) : 1}
      <g transform={transfer(herbLoad,s.i,parsley.length,149+11*spread+(37+38*spread)*s.x+4*motion,116+s.y*(9+8*spread)+2*motion,s.angle,.56)}>{@render garnish(1)}</g>
    {/each}
  </g>{/if}
{/snippet}

{#snippet seasoning(t:number,pepper:boolean)}
  {@const x = pepper ? 178 : 135}
  {#if t>0 && t<1}<g opacity={ease(t,0,.12)-ease(t,.78,1)}>{@render shaker(x,pepper,t)}</g>{/if}
  {#each grains as s (s.i)}
    {@const at = .14+.029*s.i}
    {@const d = ease(t,at,at+.24)}
    {#if d>0}<path d="m-1 0 .8 -1.25 1.2 .9 -.5 1Z" transform="translate({mix(x+5*Math.sin(at*7*Math.PI),x+22*s.x,d)} {mix(64+3*Math.sin(at*9*Math.PI),94+13*s.y,d*d)})" fill={pepper?'#504137':'#fff4d8'} stroke="none" />{/if}
  {/each}
{/snippet}

<g transform="translate(160 105) scale(.95) translate(-160 -93)">
  {@render burner(160,177,step>=9?.42:.82)}{@render pot('#837363')}
  {#if oil>0}<ellipse cx={150+10*oil} cy="94" rx={83*oil} ry={16*Math.sqrt(oil)} fill="#dec67e" opacity=".62" stroke="none" />
    <path d="M112 92 q15 -9 36 -7 m10 18 q12 1 24 -3" fill="none" stroke="#f8d98c" stroke-width="2" opacity={oil} />
  {/if}
  {@render ingredients()}
  {#if step===5 && p<.32}<g transform="translate(150 94) scale(.8) translate(-150 -94)">{@render oilMeasure((p<.16?p:p-.16)/.16,150,94)}</g>{/if}
  {#if step===6 && p>.47}<g opacity={ease(p,.47,.56)}>{@render clock(57,161,'2–3 min',sear)}</g>{/if}
  {#if step===7}{@render cupPour(p,203,48,190,93,stockColor,1,.94)}{/if}
  {#if step===13}
    {@const tip = ease(p,.12,.27)-ease(p,.72,.84)}
    {@const dry = ease(p,.28,.70)}
    {@const swirl = ease(p,.27,.39)-ease(p,.65,.89)}
    {@const leave = ease(p,.80,.94)}
    <path d="M132 91 Q147 103 170 100 C193 96 186 90 166 94 Q151 100 177 102" stroke="#f6e8cb" stroke-width={3.8*swirl} fill="none" opacity={swirl} stroke-dasharray="{swirl} 2" pathLength="1" />
    {@render stream(121,48,132,91,cream,5,ease(p,.255,.31)-ease(p,.67,.72))}
    {#if leave<1}<g transform="translate({121-50*leave} {48-25*leave}) rotate({38*tip}) scale(.55) translate(-71 0)" opacity={1-leave}>
      {@render slurryBowl(1-dry,1,tip)}
    </g>{/if}
  {/if}
  {#if turn>0 && turn<1}
    {@const reach = ease(turn,0,.085)-ease(turn,.90,1)}
    <g opacity={reach}><WoodenSpoon x={166+47*motion} y={94-33*(1-reach)+7*Math.cos(turn*4*Math.PI)} angle={33+15*motion} /></g>
  {/if}
  {#if step>=7}
    {@const heat = step===7 ? .48*broth : step===14 ? .86-.36*thick : .60}
    {@render bubbles(p,160,94,81,18,heat)}
    {#if step!==9 && (step!==11 || p>.19)}<g opacity={heat}>{@render steam(165,69,p)}</g>{/if}
  {/if}
  {#if step===9 || (step===11 && p<.20)}
    {@const open = step===9 ? 1-ease(p,.04,.32) : ease(p,.025,.18)}
    <g transform="translate({160+53*open} {93-60*open}) rotate({-8*open}) scale(1 {1-.38*open})" opacity={1-ease(open,.73,1)}>{@render lid()}</g>
    <g opacity={1-open}>{@render steam(234,84,p)}</g>
  {/if}
  {#if step===14}
    {@const dip = ease(p,.34,.48)}
    {@const lift = ease(p,.53,.74)}
    {@render clock(50,162,'1 min',ease(p,.06,.80))}
    {#if p>.28}
      {@const x = 186+17*lift}
      {@const y = 68+27*dip-48*lift}
      <g transform="translate({x} {y}) rotate(38) scale(.83)" opacity={ease(p,.28,.36)}>
        <WoodenSpoon x={0} y={0} angle={0} /><path d="M-8 -5 Q-2 -10 8 -6 Q10 3 3 5 Q-4 9 -7 2Z" fill={sauce} stroke="#875832" stroke-width="1.4" opacity={dip} />
      </g>
      {@const drip = part(p,.76,.93)}
      {#if lift>0}<path d="M{x-2} {y+3} q.5 4 -.4 {4+5*lift*(1-drip)}" fill="none" stroke={sauce} stroke-width="3.5" opacity={lift} />{/if}
      {#if drip>0 && drip<1}<path d="M0 -3 q4 5 1 6 q-4 1 -3 -2Z" transform="translate(201 {mix(59,94,drip*drip)})" fill={sauce} stroke="none" />{/if}
    {/if}
  {/if}
  {#if step===15}
    {@const dip = ease(p,.025,.11)}
    {@const lift = ease(p,.12,.25)}
    {#if p<.31}
      <g transform="translate({169+23*lift} {56+38*dip-54*lift}) rotate(18) scale(.86)" opacity={1-ease(p,.25,.31)}>
        {@render spoon()}<ellipse rx={10*dip} ry={4.5*dip} transform="rotate(-20)" fill={sauce} stroke="none" />
      </g>
    {/if}
    {@render seasoning(part(p,.30,.62),false)}{@render seasoning(part(p,.61,.94),true)}
  {/if}
</g>
