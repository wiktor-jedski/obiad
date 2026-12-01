<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import { burner } from './RisottoPot.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { bowl } from './KitchenWok.svelte';
  import { sieve, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { lemonSqueeze } from './TarbesSaladFood.svelte';
  import { grain, lemonRind, zest } from './ChickenQuinoaGreekSaladFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const curls=sites(28), passes=[0,1,2,3];
  const arc=(t:number)=>Math.sin(Math.PI*t);
</script>

{#snippet cook()}
  {@const tilt=ease(p,.025,.115)-ease(p,.39,.47)}
  {@const exit=ease(p,.39,.5)}
  {@const rad=52*tilt*Math.PI/180}
  {@const cook=ease(p,.37,.93)}
  {@const heat=ease(p,.06,.36)-ease(p,.87,.97)}
  <g transform="translate(160 170)">{@render burner(false)}<g opacity={heat}>{@render burner(true)}</g></g>
  <SoupVessel fill="#a5c4bc"/>
  {#if cook>0}<ellipse cx="160" cy="112" rx={60*cook} ry={15*cook} fill="#debb78" stroke="none"/>{/if}
  {#if exit<1}<g transform="translate({123-54*exit} {58-42*exit}) rotate({52*tilt}) translate(-28 0)" opacity={1-exit}>{@render bowl()}</g>{/if}
  {#each grain as g (g.i)}
    {@const at=.105+g.i*.0039}
    {@const slide=ease(p,at-.075,at)}
    {@const drop=part(p,at,at+.096)}
    {@const dx=(-28+g.x*22)*(1-slide)}
    {@const dy=(g.y*4-2)*(1-slide)}
    <use href="#{id}-grain" transform="translate({mix(123+dx*Math.cos(rad)-dy*Math.sin(rad),160+g.x*54,drop)} {mix(58+dx*Math.sin(rad)+dy*Math.cos(rad),112+g.y*(11+3*cook)-2*cook,drop*drop)}) rotate({g.angle}) scale({.37+.41*cook+.1*drop})" opacity={1-.43*drop*(1-cook)}/>
  {/each}
  {@render bubbles(p,160,112,54,10,heat*(1-.79*cook))}
  {#if cook>0}<g opacity={Math.min(1,cook*2)}>{@render steam(170,93,p)}</g>{/if}
{/snippet}

{#snippet rinse()}
  {@const flow=ease(p,.04,.16)-ease(p,.57,.65)}
  {@const away=ease(p,.65,.82)}
  {@const jiggle=Math.sin(p*22)*flow}
  {@const x=150+12*jiggle+28*away}
  {@const y=108-9*away-2*Math.sin(p*31)*flow}
  {@render basin()}
  {#each [-27,-15,-3,10,22] as dx,i (dx)}
    {@const f=(p*6+i*.20)%1}
    {@const drip=ease(p,.10+i*.014,.22+i*.014)-ease(p,.70+i*.028,.82+i*.028)}
    {#if drip>0}<path d="M0 -3q-3 3.5 0 5q2.6 -.7 0 -5Z" transform="translate({x+dx} {y+35+(133-y+6)*f*f})" fill="#9acdd4" stroke="#7aa9b1" stroke-width=".65" opacity={drip}/>{/if}
  {/each}
  <g transform="translate({x} {y}) rotate({-4*away})">
    {@render sieve()}
    <ellipse rx="53.7" ry="10" cy="-1.6" fill="#dfc384" stroke="none"/>
    {#each grain as g (g.i)}<use href="#{id}-grain" transform="translate({g.x*49} {g.y*8-2}) rotate({g.angle}) scale(.78)"/>{/each}
  </g>
  {@render shower(148,35,57,flow)}
  {#if flow>0}<path d="m135 102 -4 -4m19 4 2 -5m4 8 4 -3" stroke="#bbe5e7" fill="none" opacity={flow} stroke-width="2"/>{/if}
{/snippet}

{#snippet grate()}
  {@const time=4*part(p,.12,.79)}
  {@const n=Math.min(3,Math.floor(time))}
  {@const f=time-n}
  {@const press=ease(f,.045,.58)-ease(f,.66,.97)}
  {@const reach=ease(p,.015,.12)}
  {@const rest=ease(p,.80,.935)}
  {@const stripped=(n+ease(f,.08,.56))/4}
  {@const x=mix(mix(101,157-19*press,reach),90,rest)}
  {@const y=mix(mix(62,68+54*press,reach),151,rest)-16*arc(rest)}
  {@const a=mix(-65*reach,0,rest)}
  <g transform="translate(153 156) scale(1.17 .87)">{@render plate()}</g>
  <g transform="translate({137*ease(p,.85,.985)} {-98*ease(p,.85,.985)})" opacity={1-ease(p,.87,.985)}><BoxGrater /></g>
  {#each passes as row (row)}
    {#each curls as c (c.i)}
      {#if c.i%4===row}
        {@const at=row+.16+.35*(c.i/28)}
        {@const drop=part(time,at,at+.39)}
        {#if drop>0}<g transform="translate({mix(151-c.i%5*2,167+c.x*21,drop)} {mix(103+c.i%6*4,155+c.y*6,drop*drop)}) rotate({c.angle+92*(1-drop)})">{@render zest(c.i)}</g>{/if}
      {/if}
    {/each}
  {/each}
  <g transform="translate({x} {y}) rotate({a})">
    {@render lemonSqueeze(0,0,0,0,1.08)}
    <g transform="rotate(14) scale(1.08)">{@render lemonRind(stripped)}</g>
  </g>
{/snippet}

{#snippet squeeze()}
  {@const reach=ease(p,.035,.28)}
  {@const time=part(p,.28,.93)}
  {@const close=ease(time,.12,.43)-.85*ease(time,.57,.79)}
  {@const leave=ease(time,.79,1)}
  {@const x=mix(90,187,reach)}
  {@const y=mix(150,66,reach)-19*arc(reach)}
  {@const juice=ease(time,.48,.75)}
  <g transform="translate({153-83*reach} 156) scale({1.17-.59*reach} {.87-.26*reach})">{@render plate()}
    {#each curls as c (c.i)}<g transform="translate({12+18*c.x} {-1+6*c.y}) rotate({c.angle})">{@render zest(c.i)}</g>{/each}
  </g>
  <g transform="translate({370-183*reach} 132) scale(1.42)">{@render bowl('#ecd67d',juice)}</g>
  {@render lemonSqueeze(time,x,y,132,1.08)}
  {#if time<1}<g transform="translate({x+64*leave} {y-62*leave}) rotate(14) scale({1.08*(1-.27*close)} {1.08*(1+.07*close)})">{@render lemonRind(1)}</g>{/if}
{/snippet}

{#if step===1}{@render cook()}{:else if step===2}{@render rinse()}{:else if step===12}{@render grate()}{:else if step===13}{@render squeeze()}{/if}
