<svelte:options namespace="svg" />
<script lang="ts">
  import { burner } from './CarbonaraFood.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { pour, seasoning } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { lemonSqueeze } from './TarbesSaladFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { cx,cy,lamb,veg,peas,pasta,piles,spec,casserole,fat,bite,dose,broth,type Piece } from './TunisianLambSoupFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const pinch=sites(10);
  const stock=$derived(step===7?part(p,0,.33):1);
  const wet=$derived(ease(stock,.33,.79));
  const canned=$derived(step===7?part(p,.285,.61):1);
  const seasoned=$derived(step===7?part(p,.79,.99):1);
  const simmer=$derived(step===7?0:step===8?ease(p,.04,.94):1);
  const boil=$derived(step===7?.24*ease(p,.8,1):step===8?.28+.67*ease(p,0,.34):.72);
  const addPasta=$derived(step===9?part(p,0,.33):0);
  const soft=$derived(step===9?ease(p,.32,.80):0);
  const test=$derived(step===9?part(p,.40,.98):0);
  const probe=lamb[21];
  const dry=[...veg,...lamb];
  const drawAt=(s:Piece)=>s.y+(s.kind==='spinach'?-2:.1);
  const toppings=[...dry,...peas,...pasta].sort((a,b)=>drawAt(a)-drawAt(b));
  function floatY(s:Piece){return s.y+1.6*simmer;}
</script>

{#snippet liquid()}
  {#if wet>0}
    {@const r=Math.sqrt(wet)}
    <g transform="translate({mix(149,cx,r)} {cy+1.6*simmer}) scale({r})">
      <ellipse rx={73-2*simmer} ry={17.4-.9*simmer} fill={broth(simmer)} stroke="#a3623a" stroke-width="1"/>
      <path d="M-61 1q8 4 14 3m46 -15q9 -1 16 0m7 22q13 1 22 -2m2 -15q8 1 13 3" fill="none" stroke="#e9ac69" stroke-width="1.7"/>
    </g>
  {/if}
{/snippet}

{#snippet canAndPeas()}
  {@const t=canned}
  {@const enter=ease(t,0,.15)}
  {@const out=ease(t,.83,1)}
  {@const x=146-42*(1-enter)-91*out}
  {@const y=65-21*(1-enter)-55*out}
  {@const angle=129*(ease(t,.15,.41)-.24*out)}
  {@const a=angle*Math.PI/180}
  {#if t<1}
    <g transform="translate({x} {y}) rotate({angle}) scale(.89) translate(-19 0)" opacity={enter}>
      {@render openedCan('bean',0)}
      <ellipse cy="22" rx="13" ry="10" fill="#f2d89e" stroke="#af8f60" stroke-width="1"/>
      <g transform="translate(-4 23) scale(.93)">{@render bite('pea',1,0)}</g><g transform="translate(4 19) scale(.8)">{@render bite('pea',1,0)}</g>
    </g>
  {/if}
  {#each peas as s (s.i)}
    {@const at=.37+.30*s.i/peas.length}
    {@const slideToLip=1-ease(t,at-.14,at)}
    {@const fall=part(t,at,at+.17)}
    {@const dx=(-17+((s.i*13)%21)-10)*slideToLip}
    {@const dy=(((s.i*5)%7)-3)*.65*slideToLip}
    <g transform="translate({mix(x+dx*Math.cos(a)-dy*Math.sin(a),s.x,fall)} {mix(y+dx*Math.sin(a)+dy*Math.cos(a),s.y,fall*fall)}) rotate({s.angle+angle*(1-fall)}) scale({mix(.60,s.size,fall)})" opacity={enter}>{@render bite('pea',1,s.i)}</g>
  {/each}
{/snippet}

{#snippet saltAndPepper()}
  {#each [false,true] as pepper (pepper)}
    {@const x=pepper?159:112}
    {@const t=seasoned}
    {#if t>0 && t<1}<g opacity={ease(t,0,.08)-ease(t,.8,1)}>{@render shaker(x,pepper,t)}</g>{/if}
    {#each pinch as s (s.i)}
      {@const at=.12+.038*s.i}
      {@const f=part(t,at,at+.28)}
      {#if f>0 && (pepper || f<1)}<g opacity={1-.42*ease(f,.91,1)} transform="translate({mix(x+5*Math.sin(at*7*Math.PI),x+s.x*(14+13*simmer),f)} {mix(64+3*Math.sin(at*9*Math.PI),cy+s.y*7+1.6*simmer,f*f)})">
        {#if pepper}<path d="m-1.6 .1 1.6 -1.6 1.8 .8 -.7 1.8Z" fill="#493930" stroke="none"/>{:else}{@render seasoning('salt',s.i)}{/if}
      </g>{/if}
    {/each}
  {/each}
{/snippet}

{#snippet potSoup()}
  {@render burner(cx,179,step===7?.61:step===8?.61-.25*ease(p,0,.27):.36)}
  {@render casserole()}{@render fat(.14)}{@render liquid()}
  {#if step===9 && addPasta<1}{@render feeder(addPasta)}{/if}
  {#each toppings as s (s)}
    {#if s!==probe || test<=.66}
      {#if s.kind==='macaroni'}
        {#if step===9}<g transform={transfer(addPasta,s.i,pasta.length,s.x,floatY(s),s.angle,s.size)}>{@render bite(s.kind,soft,s.i)}</g>{/if}
      {:else if s.kind!=='pea' || step>7}
        <g transform="translate({s.x} {floatY(s)}) rotate({s.angle}) scale({s.size} {s.size*(1-.18*wet)})">{@render bite(s.kind,1,s.i)}</g>
      {/if}
    {/if}
  {/each}
  {#if step===7 && wet<1}
    {#each spec as kind,j (kind)}
      <g transform="translate({piles[j][0]} {piles[j][1]}) scale({1+.34*wet} {.65-.5*wet})" opacity={1-wet}>{@render dose(kind)}</g>
    {/each}
  {/if}
  {#if step===7}
    {#if stock<1}{@render pour(stock,150,55,cy,'#d7ad64',.94)}{/if}
    {#if p>=.285}{@render canAndPeas()}{/if}
    {#if p>=.57 && p<.81}{@render lemonSqueeze(part(p,.57,.81),132,63,cy,.91)}{/if}
  {/if}
  {@render saltAndPepper()}
  {#if wet>0}{@render bubbles(p,cx,cy,62,12,boil)}{/if}
  <g transform="translate(119 91)">{@render steam(p,.21+.52*boil)}</g>
  {#if test>.66}
    <g transform="translate({probe.x} {floatY(probe)}) rotate({probe.angle}) scale({probe.size} {probe.size*.82})">{@render bite('lamb',1,probe.i)}</g>
    <g transform="translate({probe.x-171} {floatY(probe)-134})">{@render thermometer(test,'71°C')}</g>
  {/if}
{/snippet}


{@render potSoup()}
{#if step===8}{@render clock(263,48,'20 min',simmer)}
{:else if step===9}
  <g opacity={ease(p,.29,.35)}>{@render clock(55,40,'15 min',soft)}</g>
{/if}
