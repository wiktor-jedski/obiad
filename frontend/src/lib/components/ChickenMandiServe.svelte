<svelte:options namespace="svg" />
<script lang="ts">
  import { pot } from './OssobucoFood.svelte';
  import { rice } from './BeefMandiFood.svelte';
  import { pieces, chicken } from './ChickenMandiFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { plate } from './PierogiFood.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { sites, strip } from './MejadraKitchen.svelte';
  import { longGrain } from './CurryRiceWithChickenFood.svelte';
  import { yogurtBowl } from './ShawarmaFood.svelte';
  import { herbs } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  let {progress:p,id}:{progress:number;id:string}=$props();
  const servings=[3,4], tuft=sites(39), onion=sites(21), coriander=sites(29);
</script>

{#snippet mound()}
  <path d="M-36 1 Q-35 -5 -25 -7 Q-20 -12 -13 -10 Q-6 -15 3 -12 Q13 -14 19 -9 Q30 -10 32 -4 Q41 -1 37 4 Q32 11 19 10 Q12 15 1 12 Q-8 15 -18 11 Q-31 12 -36 5Z" fill="#e6c47b" stroke="#bd9b5b" stroke-width="1"/>
  {#each tuft as s (s.i)}<g transform="translate({35*s.x} {10*s.y}) rotate({s.angle}) scale(.89)">{@render longGrain(s.i,1,.58)}</g>{/each}
{/snippet}
{#snippet scatter(green:boolean,t:number)}
  {@const leave=ease(t,.83,1)}
  {@const tilt=ease(t,.02,.22)}
  {@const px=green?179:125}
  {@const py=62}
  {@const scale=.48}
  {#if leave<1}<g transform="translate({px-26*leave} {py-35*leave}) rotate({31*tilt}) scale({scale}) translate(-71 0)" opacity={1-leave}>{@render bowl()}</g>{/if}
  {#each (green?coriander:onion) as s (s.i)}
    {@const r=(s.i%11)*.043}
    {@const slide=ease(t,.13+r,.27+r)}
    {@const fall=part(t,.27+r,.47+r)}
    {@const dx=(-70+53*s.x)*scale*(1-slide)}
    {@const dy=6*s.y*scale*(1-slide)}
    {@const a=31*tilt*Math.PI/180}
    {@const sx=px+dx*Math.cos(a)-dy*Math.sin(a)}
    {@const sy=py+dx*Math.sin(a)+dy*Math.cos(a)}
    {@const x=149+77*s.x}
    {@const y=124+13*s.y-.8*Math.abs(s.x)}
    <g transform="translate({mix(sx,x,fall)} {mix(sy,y,fall*fall)}) rotate({s.angle+fall*(green?23:9)}) scale({mix(green?.66:.35,green?1.03:.55,fall)})">
      {#if green}{@render herbs(s.i)}{:else}{@render strip(s.i,1)}{/if}
    </g>
  {/each}
{/snippet}

{#snippet serve()}
  {@const t=2*part(p,.015,.43)}
  {@const hero=ease(p,.43,.55)}
  {@const px=mix(228,149,hero)}
  {@const py=mix(137,129,hero)}
  {@const plateK=mix(1.09,1.66,hero)}
  {#if hero<1}<g opacity={1-hero} transform="translate({86-65*hero} 101) scale(.60) translate(-160 -93)">
    {@render pot('#aa8a52')}{@render rice(1)}
    {#each pieces as pos,i (pos)}{#if !servings.includes(i)}
      <g transform="translate({pos.x} {pos.y}) rotate({pos.a}) scale(.83 .68)">{@render chicken(id,i,1,1)}</g>
    {/if}{/each}
  </g>{/if}
  <g transform="translate({px} {py}) scale({plateK})">{@render plate()}</g>
  {#each servings as i,j (i)}
    {@const s=pieces[i]}
    {@const f=part(t-j)}
    {@const carry=ease(f,.16,.79)}
    {@const reach=ease(f,.01,.16)-ease(f,.81,.97)}
    {@const x=mix(86+.60*(s.x-160),px+(j?1:-1)*21*plateK,carry)}
    {@const y=mix(101+.60*(s.y-93),py-5+(j?3:-1),carry)-34*Math.sin(carry*Math.PI)}
    {@const k=mix(.50,.73+.42*hero,carry)}
    {#if f>0 && f<1}<g opacity={ease(f,0,.08)-ease(f,.93,1)} transform="translate({x+29*(1-reach)} {y+5-28*(1-reach)}) scale(.79)">{@render slotted()}</g>{/if}
    {#if f>.15}<g transform="translate({x} {y+3}) scale({k*ease(f,.15,.25)})">{@render mound()}</g>{/if}
    <g transform="translate({x} {y-2*carry}) rotate({mix(s.a,j?-9:16,carry)}) scale({k*1.04} {k*.85})">{@render chicken(id,i,1,1)}</g>
  {/each}
  {#if p>=.55}<g opacity={ease(p,.55,.57)}>{@render scatter(false,part(p,.57,.765))}</g>{/if}
  {#if p>=.756}<g opacity={ease(p,.756,.774)}>{@render scatter(true,part(p,.774,.955))}</g>{/if}
  {@const side=ease(p,.91,.988)}
  {#if side>0}<g opacity={side} transform="translate({266+62*(1-side)} 80) scale(.53)">
    {@render yogurtBowl(1)}
    {#each coriander.slice(0,12) as s (s.i)}
      <path d="m-2 -1.5 3.2 -.8 1.7 2 -1.4 1.5 -3.4 -.8Z" transform="translate({54*s.x} {10*s.y}) rotate({s.angle})" fill={s.i%3?'#a1be83':'#608351'} stroke="none"/>
    {/each}
  </g>{/if}
  {#if p>.93}<g opacity={.4*side}>{@render steam(141,100,p)}</g>{/if}
{/snippet}
{@render serve()}
