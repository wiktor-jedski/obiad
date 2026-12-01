<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { bay } from './OssobucoFood.svelte';
  import { cucumberSlice } from './BulgarianGreenSaladPrep.svelte';
  import { eggFace } from './TunaNicoiseFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { fish,fishSites,nut,nutSites,relish,ricePlate } from './NasiLemakFood.svelte';
  import { spoon,ease,part,mix } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const spoonfuls=[[-10,1],[9,4],[0,-3]];
  const toppings=[0,1,2,3];
  const nuts=nutSites.slice(0,17),fishGarnish=fishSites.slice(0,8);
  const portions=[{k:0,dx:0},{k:1,dx:0},{k:2,dx:-1},{k:2,dx:0},{k:2,dx:1},{k:3,dx:-1},{k:3,dx:1}];
  const sources=[48,123,195,265];
  function destination(k:number,dx:number){
    if(k===0)return [120,129];
    if(k===1)return [163,134];
    if(k===2)return [203+dx*8,119+dx*5];
    return [119+dx*12,105-dx*4];
  }
</script>

{#snippet sauceDollop(i:number,amount:number)}
  {#if amount>0}<g transform="scale({Math.sqrt(amount)})"><g transform="scale(.56 .74)">{@render relish(1)}</g>
    <g transform="translate(-5 0) rotate({10+i*8}) scale(.53)">{@render fish(0,1)}</g>
  </g>{/if}
{/snippet}
{#snippet served(n:number)}
  {#each spoonfuls as pt,i (pt)}<g transform="translate({158+pt[0]} {107+pt[1]})">{@render sauceDollop(i,part(n-i))}</g>{/each}
{/snippet}
{#snippet spoonSauce()}
  {@const pick=ease(p,.09,.26)}
  {@const release=ease(p,.27,.34)}
  {@const x=mix(166,261,pick)}
  {@const y=mix(103,64,pick)-33*Math.sin(Math.PI*pick)}
  {@const t=3*part(p,.32,.94)}
  {@const i=Math.min(2,Math.floor(t))}
  {@const f=t-i}
  {@const load=ease(f,.07,.22)}
  {@const carry=ease(f,.22,.59)}
  {@const empty=ease(f,.60,.78)}
  {@const back=ease(f,.80,.99)}
  {@const xx=mix(mix(85,158+spoonfuls[i][0],carry),85,back)}
  {@const yy=mix(mix(66,99+spoonfuls[i][1],carry)-23*Math.sin(Math.PI*carry),57,back)-18*Math.sin(Math.PI*back)-9*(1-load)}
  {@const away=ease(p,.93,1)}
  <g transform="translate({-125*away} {-16*away})" opacity={1-away}>
    <g transform="translate(80 67) scale(.52) translate(-146 -120)"><Skillet/>
      <g transform="translate(146 120) scale({1.82-.21*(i+load)} {2.15-.28*(i+load)})">{@render relish(1)}</g>
      {#each fishSites as a (a.i)}{#if a.i>=2*(i+load)}<g transform="translate({146+55*a.x} {119+14*a.y}) rotate({a.angle*.67}) scale(.80)">{@render fish(0,1)}</g>{/if}{/each}
    </g>
  </g>
  <g transform="translate({261+108*away} 67) scale(.36 .39)" opacity={1-away}>{@render plate()}</g>
  {@render ricePlate()}
  <g transform="translate({x+108*away} {y}) rotate({-17+41*pick})" opacity={1-away}>{@render bay()}</g>
  {#if p<.34}<g transform="translate({x+4} {y-24*(1-ease(p,.01,.09))-25*release}) scale(.63)" opacity={1-release}>{@render tongs(1-ease(p,.01,.09)+release)}</g>{/if}
  {@render served(i)}
  {#if p>=.30 && away<1}
    <g transform="translate({xx-70*away} {yy-10*away}) rotate({12-39*empty*(1-back)}) scale(.83)" opacity={ease(p,.30,.34)*(1-away)}>
      {@render spoon()}
    </g>
  {/if}
  {#if load>0}
    <g transform="translate({mix(xx,158+spoonfuls[i][0],empty)} {mix(yy-2,107+spoonfuls[i][1],empty)}) scale({.55+.45*empty} {.68+.32*empty})">
      {@render sauceDollop(i,load)}
    </g>
  {/if}
  <g opacity=".55">{@render steam(170,93,p)}</g>
{/snippet}
{#snippet garnish(k:number,dx:number,spread:number)}
  {#if k===0}
    {#each nuts as a (a.i)}<g transform="translate({a.x*(12+10*spread)} {a.y*(5+4*spread)}) rotate({a.angle}) scale(.85)">{@render nut(1)}</g>{/each}
  {:else if k===1}
    {#each fishGarnish as a (a.i)}<g transform="translate({a.x*(9+15*spread)} {a.y*(5+4*spread)}) rotate({a.angle*.69-16}) scale(.78)">{@render fish(1)}</g>{/each}
  {:else if k===2}<g transform="rotate({-18+dx*6}) scale(1.02 .69)">{@render cucumberSlice()}</g>
  {:else}<g transform="rotate({dx*19-17}) scale(.81 .78)">{@render eggFace()}</g>{/if}
{/snippet}
{#snippet topRice()}
  {@const setup=ease(p,0,.085)}
  {@const time=7*part(p,.09,.93)}
  {@const k=Math.min(6,Math.floor(time))}
  {@const active=portions[k]}
  {@const next=portions[Math.min(6,k+1)]}
  {@const f=time-k}
  {@const carry=ease(f,.13,.61)}
  {@const ret=ease(f,.72,1)}
  {@const drop=ease(f,.61,.72)}
  {@const dest=destination(active.k,active.dx)}
  {@const sx=sources[active.k]+active.dx*10}
  {@const sy=56+active.dx*2}
  {@const cx=mix(sx,dest[0],carry)}
  {@const cy=mix(sy,dest[1]-8,carry)-24*Math.sin(Math.PI*carry)}
  {@const leave=ease(p,.93,.995)}
  {@const xx=mix(cx,sources[next.k]+next.dx*10,ret)}
  {@const yy=mix(cy,56+next.dx*2,ret)-22*Math.sin(Math.PI*ret)-14*(1-ease(f,0,.13))*(1-ret)}
  {#each toppings as a (a)}<g transform="translate({sources[a]} {60-61*(1-setup+leave)}) scale(.396 .48)" opacity={setup*(1-leave)}>{@render plate()}</g>{/each}
  {@render ricePlate()}{@render served(3)}
  {#if active.k<2 && setup>.6}<g transform="translate({xx} {yy+5}) rotate(13) scale(.75)" opacity={setup}>{@render slotted()}</g>{/if}
  {#each portions as a,i (a)}
    {@const move=ease(time-i,.13,.61)}
    {@const down=ease(time-i,.61,.72)}
    {@const target=destination(a.k,a.dx)}
    {@const x=mix(sources[a.k]+10*a.dx,target[0],move)}
    {@const y=mix(56+a.dx*2-61*(1-setup),target[1]-8,move)-24*Math.sin(Math.PI*move)+8*down}
    <g transform="translate({x} {y})" opacity={setup}>{@render garnish(a.k,a.dx,1-Math.sin(Math.PI*move))}</g>
  {/each}
  {#if active.k>=2 && setup>.6 && p<.95}
    <g transform="translate({xx} {yy}) scale(.61)" opacity={setup*(1-ease(p,.91,.95))}>
      {@render tongs(1-ease(f,0,.13)+drop)}
    </g>
  {/if}
  <g opacity=".39">{@render steam(169,91,p)}</g>
{/snippet}
{#if step===25}{@render spoonSauce()}{:else if step===26}{@render topRice()}{/if}
