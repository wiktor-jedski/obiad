<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { board, bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { dough } from './PierogiDough.svelte';
  import { cloth, curd } from './PierogiFood.svelte';
  import { salt } from './RatatouilleFood.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { shells, eggContents } from './CrackedEgg.svelte';
  import { burner } from './RisottoPot.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { feta } from './RoastedPumpkinWithFetaFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { cream, doughHalf, filling } from './CheeseBurekFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const crumbs=Array.from({length:44},(_,i)=>({i,x:Math.cos(i*2.4)*Math.sqrt(i/44)*57,y:Math.sin(i*2.4)*Math.sqrt(i/44)*10-3}));
  const grains=Array.from({length:16},(_,i)=>i);
</script>

{#snippet water()}
  <ellipse rx="63" ry="13" fill="#b1d6d3" stroke="#78a6a8" stroke-width="1.25" />
  <path d="M-48 -3 q12 -4 23 -4 m37 13 q18 1 32 -4" stroke="#e1efdf" stroke-width="2" fill="none" />
{/snippet}

{#snippet powder(x:number,y:number,n:number)}
  <g transform="translate({x} {y}) scale({n})">
    <path d="M-15 2 Q-15 -1 -10 -3 Q-5 -9 0 -7 Q3 -10 8 -4 L16 1 Q8 6 -8 5Z" fill="#fbf4df" stroke="#c2b49b" stroke-width="1.3" />
  </g>
{/snippet}

{#snippet saltFall(x:number,y:number,landing:number,t:number)}
  {#each grains as i (i)}
    {@const f=part(t,i*.025,.45+i*.025)}
    {#if f>0 && f<1}<circle cx={x+(i%5-2)*(1+f*2.3)} cy={mix(y,landing,f*f)} r={.95+.25*(i%3)} fill="#fff9e9" stroke="#aa9e86" stroke-width=".45" />{/if}
  {/each}
{/snippet}

{#if step===1}
  {@const tip=ease(p,.08,.23)}
  {@const stir=part(p,.39,.9)}
  {@const at=ease(p,.32,.45)}
  {@const out=ease(p,.89,.98)}
  <g transform="translate(160 115)">{@render bowl()}{@render water()}</g>
  {#if stir>0 && stir<1}
    <path d="M131 115 q14 -7 33 -4 m10 2 q13 3 2 6 q-10 3 -17 2" fill="none" stroke="#ddeee2" stroke-width="2" transform="translate({6*Math.sin(stir*15)} 0)" />
  {/if}
  {@render saltFall(149,80,114,part(p,.16,.37))}
  <g transform="translate({mix(145,160,at)+31*Math.sin(stir*4*Math.PI)-30*out} {mix(78,114,at)+4*Math.cos(stir*4*Math.PI)*at-46*out}) rotate({-31*tip+40*at})" opacity={1-out}>
    {@render spoon()}
    {#if p<.32}<g opacity={1-ease(p,.15,.3)}>{@render powder(0,-2,.72)}</g>{/if}
  </g>
{:else if step===2}
  {@const time=3*part(p,.03,.55)}
  {@const n=Math.min(2,Math.floor(time))}
  {@const f=time-n}
  {@const across=ease(f,.1,.38)-ease(f,.7,.98)}
  {@const amount=(n+ease(f,.42,.67))/3}
  {@const knead=part(p,.52,.94)}
  {@const fold=Math.max(0,Math.sin(knead*5*Math.PI))*(1-knead*.8)}
  {@const press=Math.max(0,-Math.sin(knead*5*Math.PI))}
  <g transform="translate(162 115)">{@render bowl()}
    <g opacity={1-ease(amount,.58,1)}>{@render water()}<ellipse rx={63*amount} ry={13*amount} fill="#ecdfc3" stroke="none" /></g>
    {#if amount>0}<g transform="translate({fold*3} -2) scale({.82*amount} {.68*amount})">{@render dough(1-knead,press,fold)}</g>{/if}
  </g>
  {#if p<.63}
    <g transform="translate({59-9*ease(p,.54,.63)} 71) scale(.57)" opacity={1-ease(p,.54,.63)}>{@render bowl()}{#if amount<1}{@render powder(0,-4,3.55*Math.sqrt(1-amount))}{/if}</g>
    <g opacity={1-ease(p,.54,.61)} transform="translate({mix(59,154,across)} {mix(68,76,across)-19*Math.sin(Math.PI*across)}) rotate({-30*ease(f,.42,.6)}) scale(.82)">
      {@render spoon()}{#if f<.58}<g opacity={1-ease(f,.39,.58)}>{@render powder(0,-3,.97)}</g>{/if}
    </g>
    {#each grains as i (i)}
      {@const fall=part(f,.42+i*.005,.61+i*.005)}
      {#if fall>0 && fall<1}<ellipse cx={154+((i*7)%17-8)*fall} cy={77+35*fall*fall} rx="2.4" ry="1.8" fill="#f7edda" stroke="#d7c7a6" stroke-width=".45" />{/if}
    {/each}
  {/if}
  {#if p>.52 && p<.97}<g opacity={ease(p,.52,.58)-ease(p,.89,.97)}><WoodenSpoon x={158+15*Math.cos(knead*5*Math.PI)} y={97+13*press-16*(1-ease(p,.52,.58))-30*ease(p,.9,.97)} angle={19+21*press}/></g>{/if}
{:else if step===3}
  {@const cover=ease(p,.055,.415)}
  <g transform="translate(162 115)">{@render bowl()}<g transform="translate(0 -2) scale(.82 .68)">{@render dough(0)}</g></g>
  <g transform="translate({mix(229,162,cover)} {mix(49,118,cover)}) rotate({14*(1-cover)}) scale(1.16 1.15)">{@render cloth()}</g>
  <g opacity={ease(p,.39,.51)}>{@render clock(62,58,'10 min',part(p,.51,.95))}</g>
{:else if step===4}
  {@const crumble=part(p,.12,.79)}
  {@const retreat=ease(p,.79,.96)}
  <g transform="translate(160 125)">{@render bowl()}</g>
  <g transform="translate({126-8*retreat} {60+3*retreat})" opacity={1-retreat}>
    <path d="M-77 -3 L-1 4 5 10 -69 12Z" fill="#d5ae80" stroke="#9f7855" />
    <clipPath id="{id}-block"><path d="M-78 -29 H0 l2 8 -2 6 3 5 -2 12 H-78Z" /></clipPath>
    {#if crumble<1}<g clip-path="url(#{id}-block)"><g transform="translate({-37+75*crumble} -5)">{@render feta()}</g></g>{/if}
    <g transform="translate({-5+11*Math.abs(Math.sin(crumble*5*Math.PI))} {-3-10*Math.abs(Math.sin(crumble*5*Math.PI))-12*(1-ease(p,.02,.12))}) rotate(19) scale(.73)">{@render fork()}</g>
  </g>
  {#each crumbs as c (c.i)}
    {@const fall=part(p,.12+c.i*.0148,.28+c.i*.0148)}
    {#if fall>0}<g transform="translate({mix(131,160+c.x,fall)} {mix(65,125+c.y,fall*fall)}) rotate({(c.i%7-3)*14*fall}) scale({.65+.13*(c.i%4)})">{@render curd()}</g>{/if}
  {/each}
{:else if step===5}
  {@const dollop=ease(p,.07,.27)}
  {@const from=ease(p,.27,.39)}
  {@const egg=part(p,.4,.65)}
  {@const drop=ease(egg,.26,.61)}
  {@const stir=ease(p,.62,.94)}
  <g transform="translate(160 125)">{@render bowl()}
    {#each crumbs as c (c.i)}<g opacity={1-stir} transform="translate({c.x} {c.y}) rotate({(c.i%7-3)*14}) scale({.65+.13*(c.i%4)})">{@render curd()}</g>{/each}
    <g opacity={stir} transform="translate(0 -3) scale(2.4 .98)">{@render filling()}</g>
  </g>
  <g transform="translate({mix(86,148,dollop)-105*from} {mix(69,118,dollop)-15*Math.sin(dollop*Math.PI)-32*from}) rotate({-24*dollop}) scale(1.05)" opacity={1-from}>{@render spoon()}</g>
  <g transform="translate({mix(86,148,dollop)+8*stir} {mix(63,118,dollop)-15*Math.sin(dollop*Math.PI)}) scale(1.35 .92)" opacity={1-stir}>{@render cream()}</g>
  {@render salt(183,76,part(p,.25,.44))}{@render saltFall(183,76,121,part(p,.27,.48))}
  {#if p>.39 && egg<1}<g opacity={ease(p,.39,.42)}>{@render shells(egg)}</g>{/if}
  {#if drop>0 && stir<1}<g transform="translate({179-7*drop} {mix(61,124,drop)}) scale({.5+.45*drop} {.72+.5*Math.sin(drop*Math.PI)})" opacity={1-stir}>{@render eggContents()}</g>{/if}
  {#if p>.59 && p<.99}<g opacity={ease(p,.59,.65)-ease(p,.93,.99)}><WoodenSpoon x={161+32*Math.sin(stir*4*Math.PI)} y={120+6*Math.cos(stir*4*Math.PI)-32*(1-ease(p,.59,.65))-30*ease(p,.92,.99)} angle={23+17*Math.sin(stir*4*Math.PI)} /></g>{/if}
{:else if step===6}
  {@const heat=ease(p,.31,.52)}
  {@const oil=ease(p,.09,.35)}
  {@const aside=ease(p,.75,.93)}
  <g transform="translate(130 158) scale(.8 .68)">{@render burner(false)}<g opacity={heat*(1-aside)}>{@render burner(true)}</g></g>
  <g transform="translate({130+44*aside} {118-9*Math.sin(Math.PI*aside)+2*aside}) scale(.8) translate(-146 -120)">
    <Skillet metalHandle={true}/>
    {#if oil>0}<ellipse cx="146" cy="120" rx={oil*(50+12*heat)} ry={oil*(16+4*heat)} fill="#dcc05e" stroke="#a28a3f" stroke-width="1.4" />
      <path d="M116 117 q13 -6 33 -5 m3 12 q14 1 25 -4" stroke="#fff0ac" stroke-width="2.2" fill="none" opacity={oil} />
      <path d="M113 120 q16 -5 26 -2 m15 -4 q11 -1 18 2" transform="translate({3*Math.sin(p*15)} 0)" opacity={heat*.8} stroke="#f7db83" fill="none" stroke-width="1.5" />{/if}
  </g>
  <g transform="translate(2 22) scale(.8)">{@render oilBottle(p*.7)}</g>
{:else if step===7}
  {@const cut=ease(p,.22,.52)}
  {@const open=ease(p,.52,.91)}
  {@render board()}
  {#each [-1,1] as side (side)}
    <g transform="translate({160+side*35*open} {126+side*4*open}) rotate({side*9*open})">
      {@render doughHalf(`${id}-half${side}`,side,open)}
    </g>
  {/each}
  {@const approach=ease(p,.04,.22)}
  <g opacity={1-ease(p,.61,.8)}><ChefKnife transform="translate(160 {mix(82,96,approach)+51*cut-49*ease(p,.52,.79)}) rotate({-52-50*approach}) scale(.67) translate(48 22)" /></g>
{/if}
