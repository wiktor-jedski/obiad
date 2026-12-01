<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { fat, counterBase, panToCounter } from './CarbonaraFood.svelte';
  import { cupPour, stream } from './OssobucoFood.svelte';
  import { ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { pool, vegetables, stockBowl, stock } from './SteakDianeFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const tongues=[[-54,.42],[-41,.72],[-28,.95],[-14,.63],[0,1.08],[14,.78],[28,.92],[42,.61],[53,.37]];
</script>

{#snippet prepared(liquid:number,cream=0,stir=0)}
  <Skillet/>{@render fat(1.36,.42)}
  {#if liquid>0}{@render pool(liquid,cream)}{/if}
  {@render vegetables(id,1,1,stir)}
{/snippet}
{#snippet ingredientSpoon(t:number,x:number,kind:'mustard'|'brown')}
  {@const tip=ease(t,.04,.45)}
  {@const leave=ease(t,.73,.99)}
  {@const drop=ease(t,.4,.7)}
  {#if t>0 && t<1}
    <g transform="translate({x+26*leave} {76-28*leave}) rotate({-46*tip}) scale(.83)" opacity={1-leave}>
      {@render spoon()}
      {#if kind==='brown' && drop<1}<ellipse rx={12*(1-drop)} ry={5*(1-drop)} transform="rotate(-21)" fill="#573b29" stroke="none"/>{/if}
    </g>
    {#if kind==='mustard' && drop<1}
      <g transform="translate({mix(x,156,drop)} {mix(74,118,drop*drop)}) scale(.74)"><path d="M-13 1Q-15 -4 -7 -6Q-3 -8 2 -12Q6 -8 5 -6Q15 -4 13 1Q8 5 -4 4Q-12 5 -13 1Z" fill="#c7a049" stroke="#9b7635"/><path d="M-7 -2q4 -4 8 -4" stroke="#e9c774" fill="none"/></g>
    {:else if kind==='brown'}{@render stream(x-7,78,130,118,'#52372a',3.3,ease(t,.37,.45)-ease(t,.64,.76))}{/if}
  {/if}
{/snippet}
{#snippet dash(t:number)}
  {@const tip=ease(t,.04,.33)-ease(t,.73,.99)}
  {#if t>0 && t<1}
    <g transform="translate(176 65) rotate({-5-121*tip}) scale(.67)" opacity={ease(t,0,.07)-ease(t,.9,1)}>
      <path d="M-4 0H4V12Q4 17 10 20L11 46Q0 50 -11 46L-10 20Q-4 17 -4 12Z" fill="#b84b31" stroke="#854631"/><path d="M-9 24H9V40H-9Z" fill="#e6d6ad" stroke="none"/><path d="M-5 36q5 -1 5 -6q0 -3 4 -2q4 6 -9 8Z" fill="#b63e29" stroke="none"/><path d="M3 28l2 -3" stroke="#588454"/><path d="M-4 1h8" stroke="#b89b72" stroke-width="2"/>
    </g>
    {#each [0,1] as i (i)}{@const d=part(t,.32+i*.17,.56+i*.17)}{#if d>0 && d<1}<path transform="translate({mix(176,168,d)} {mix(66,118,d*d)})" d="M0 -3q3 3 2 4q-3 3 -4 0q0 -2 2 -4Z" fill="#b43f28" stroke="none"/>{/if}{/each}
  {/if}
{/snippet}
{#if step===13 || step===14}
  {@const brandy=step===13}
  {@const move=brandy?ease(p,.15,.45):1}
  {@const pour=part(p,.48,.96)}
  {@const wet=brandy?.51*ease(pour,.22,.79):.51-.25*ease(p,.53,.88)}
  {@const ignite=ease(p,.34,.49)-ease(p,.58,.90)}
  {@render counterBase(move,brandy?.58*(1-ease(p,.015,.135)):0)}
  <g transform={panToCounter(move)}><g transform="translate({146*move} {-6*Math.sin(Math.PI*move)})">{@render prepared(wet)}</g></g>
  {#if brandy && p>.44 && p<.995}<g opacity={ease(p,.44,.49)-ease(p,.95,.995)}>{@render cupPour(pour,199,71,186,119,'#c38b4e',.25,.84)}</g>{/if}
  {#if !brandy}
    {@const reach=ease(p,.04,.34)}
    {@const out=ease(p,.35,.55)}
    {@const x=mix(199,180,reach)+19*out}
    {@const y=mix(70,114,reach)-44*out}
    {#if out<1}<g transform="translate({x} {y})" opacity={1-out}>
      <path d="M0 0L114 -59" stroke="#815e40" stroke-width="4.6"/><path d="M0 0L114 -59" stroke="#e4c28a" stroke-width="2.4"/>
      <ellipse rx="3.5" ry="2.6" fill="#8b4730" stroke="#6c3e30" transform="rotate(-23)"/>
      <path d="M0 0Q-7 -3 -4 -9Q-1 -13 -3 -17Q1 -15 3 -9Q7 -4 0 0Z" fill="#f0a74f" stroke="#cf793e" stroke-width="1"/><path d="M-1 -1q-3 -4 1 -8q3 6 -1 8Z" fill="#ffe8a3" stroke="none"/>
    </g>{/if}
    {#if ignite>0}<g transform="translate(183 120) scale(.82)" opacity={Math.min(1,ignite*3)}>
      {#each tongues as a,i (a)}
        {@const f=ignite*a[1]*(.94+.08*Math.sin(p*51+i))}
        <g transform="translate({a[0]} {Math.cos(i)*4}) scale(1 {f})">
          <path d="M-11 0Q-18 -9 -8 -21Q-4 -29 -5 -41Q2 -38 3 -29Q3 -20 9 -20Q9 -12 12 -9Q14 2 2 4Q-7 5 -11 0Z" fill={i%3?'#8aaad3':'#e9b46b'} fill-opacity=".87" stroke={i%3?'#7699c7':'#dfa65e'} stroke-width="1.2"/>
          <path d="M-6 0Q-8 -7 -2 -13L1 -23Q3 -14 6 -9Q12 1 1 3Z" fill="#c7dded" stroke="none"/>
        </g>
      {/each}</g>{/if}
  {/if}
{:else if step===15}
  {@const move=1-ease(p,.012,.17)}
  {@const broth=part(p,.16,.34)}
  {@const dairy=part(p,.34,.49)}
  {@const dijon=part(p,.49,.61)}
  {@const worc=part(p,.61,.72)}
  {@const hot=part(p,.72,.81)}
  {@const stir=part(p,.80,.98)}
  {@const swirl=stir*Math.PI*4}
  {@const added=ease(broth,.26,.77)}
  {@const creamy=ease(dairy,.22,.79)}
  {@const dip=ease(p,.79,.84)-ease(p,.95,.995)}
  {@render counterBase(move,.5*ease(p,.15,.22))}
  <g transform={panToCounter(move)}><g transform="translate({146*move} {-6*Math.sin(Math.PI*move)})">
    {@render prepared(.26+.52*added+.22*creamy,creamy*(.26+.73*stir),swirl)}
    {#if creamy>0 && stir<1}<path d="M156 118q-10 -5 -23 -1q-14 6 3 10q16 4 35 -3m-45 3q-12 -3 -11 -7" fill="none" stroke="#f1e2c6" stroke-width={5.5-2*stir} opacity={creamy*(1-stir)}/>{/if}
    {#if dijon>.52 && stir<1}<path transform="translate(156 118) scale({ease(dijon,.53,.70)*(1-stir)})" d="M-10 1q-1 -4 5 -6l6 -3q1 4 6 5q6 5 -6 6Z" fill="#c69b42" stroke="#a27c38"/>{/if}
    {#if worc>.38 && stir<1}<path d="M129 117q8 -3 13 0q4 3 -2 4q-8 3 -12 1q-6 -2 1 -5Z" fill="#664530" stroke="none" opacity={ease(worc,.37,.67)*(1-stir)}/>{/if}
    {#if hot>.54 && stir<1}<ellipse cx="168" cy="118" rx="4.4" ry="2.1" fill="#b0472c" stroke="none" opacity={ease(hot,.53,.72)*(1-stir)}/>{/if}
  </g></g>
  {#if broth>0 && broth<1}
    {@const tip=ease(broth,.02,.28)-ease(broth,.80,.99)}
    {@render stream(146,70,146,119,stock,5,ease(broth,.22,.31)-ease(broth,.71,.83))}
    <g transform="translate(146 70) rotate({-49*tip}) scale(.52) translate(68 0)" opacity={ease(broth,0,.055)-ease(broth,.92,1)}>{@render stockBowl(1-added)}</g>
  {/if}
  {#if dairy>0 && dairy<1}<g opacity={ease(dairy,0,.07)-ease(dairy,.88,1)}>{@render cupPour(dairy,169,66,156,118,'#f3e7d0',.25,.81)}</g>{/if}
  {@render ingredientSpoon(dijon,171,'mustard')}{@render ingredientSpoon(worc,138,'brown')}{@render dash(hot)}
  {#if dip>0}<g opacity={Math.min(1,dip*3)}><WoodenSpoon x={146+39*Math.sin(swirl)} y={122+9*Math.cos(swirl)-41*(1-dip)} angle={29+14*Math.sin(swirl)}/></g>{/if}
{/if}
