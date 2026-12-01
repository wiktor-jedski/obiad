<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import Store from './BreadOmeletteLeftovers.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { plate } from './PierogiFood.svelte';
  import { riceMound } from './LambBiryaniFood.svelte';
  import { ribbon } from './BeefRendangFood.svelte';
  import { mix, part, ease } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { pieces, curry, foodDefs, sauceGlints, morsel, rings } from './PanangChickenCurryKaengPanangGaiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const potX=69,potY=102,potSize=.76;
  const scoopX=[-20,20];
  const groups=scoopX.map((x,j)=>['chicken','bean','basil','chicken','leaf','bean'].map((kind,i)=>{
    const candidates=pieces.filter(s=>s.kind===kind && (j?s.x>=0:s.x<0)).sort((a,b)=>Math.hypot(a.x-x,a.y)-Math.hypot(b.x-x,b.y));
    return candidates[i>2 && (kind==='chicken'||kind==='bean')?1:0];
  }));
  const pos=[[-38,-.2],[-29,-5.7],[-34,-3],[-25,3],[-18,6],[-37,4]];
  const garnish=[[-34,-4,9],[-27,1,-29],[-18,-4,4],[-14,3,-15],[-23,5,20],[-37,2,8],[-29,-6,-17]];
  const time=(i:number)=>step===20?part(p,.035+.363*i,.398+.363*i):1;
  const serve=$derived(step===20?ease(p,.77,.98):1);
  const plateX=$derived(mix(225,160,serve)), plateY=$derived(mix(136,126,serve));
  const px=$derived(mix(1.12,1.77,serve)), py=$derived(mix(1.25,1.62,serve));
  const portion=$derived(.5*ease(time(0),.67,.85)+.5*ease(time(1),.67,.85));
  const picked=(s:typeof pieces[number])=>groups.some((g,n)=>time(n)>.20 && g.includes(s));
</script>

{#snippet plateOfRice()}
  <g transform="translate({plateX} {plateY}) scale({px} {py})">
    {@render plate()}
    {#if portion>0}
      <clipPath id="{id}-dish"><ellipse rx="55" ry="14.9"/></clipPath>
      <g clip-path="url(#{id}-dish)">
        <ellipse cx={mix(-30,-20,portion)} cy="1" rx={31*Math.sqrt(portion)} ry={11.7*Math.sqrt(portion)} fill={curry} stroke="#bb673f" stroke-width=".7"/>
        <g transform="translate(-21 1) scale({.55*portion} {.78*portion})">{@render sauceGlints()}</g>
      </g>
    {/if}
    <g transform="translate(23 -2)">{@render riceMound(25,11,1)}</g>
  </g>
{/snippet}

{#snippet ladleCurry()}
  {#if serve<1}<g transform="translate({potX-155*serve} {potY}) scale({potSize})">
    {@render saucepan(id,.97,curry)}{@render sauceGlints()}
    {#each pieces as s (s.key)}{#if !picked(s)}<g transform="translate({s.x} {s.y}) rotate({s.a}) scale(.85)">{@render morsel(id,s.kind,s.i)}</g>{/if}{/each}
    {@render steam(-24,-14,p)}
  </g>{/if}
  {@render plateOfRice()}
  {#each groups as group,n (group)}
    {@const f=time(n)}
    {@const dip=ease(f,.04,.20)}
    {@const travel=ease(f,.28,.59)}
    {@const tip=ease(f,.59,.70)-ease(f,.83,.94)}
    {@const back=ease(f,.83,1)}
    {@const tx=plateX+px*(n?-17:-32)}
    {@const lx=mix(potX+potSize*scoopX[n],tx,travel)+((n?tx+20:potX+potSize*scoopX[1])-tx)*back}
    {@const ly=mix(potY-23+23*dip,plateY-30,travel)-45*Math.sin(Math.PI*travel)-24*back}
    {@const head=ease(f,.63,.70)}
    {@const tail=ease(f,.76,.83)}
    {#if f<1 && (n===0 || f>0)}
      {#if head>tail}<path d="M{lx+7} {ly+4} Q{lx+8} {ly+12} {tx+6} {plateY+1}" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke={curry} stroke-width="5.1"/>{/if}
      <g transform="translate({lx} {ly}) rotate({34*tip}) translate(11 1)" opacity={n?1-back:1}><KitchenLadle full={ease(f,.20,.27)-ease(f,.64,.82)} liquid={curry}/></g>
    {/if}
    {#each group as s,i (s.key)}
      {#if f>.20}
        {@const gather=ease(f,.20,.28)}
        {@const fall=part(f,.65+.010*i,.76+.01*i)}
        {@const dy=pos[i][1]+(n?-1.5:0)}
        {@const x=mix(mix(potX+potSize*s.x,lx+(i%3-1)*4.3,gather),plateX+px*(pos[i][0]+n*19),fall)}
        {@const y=mix(mix(potY+potSize*s.y,ly-2+Math.floor(i/3)*1.8,gather),plateY+py*dy,fall*fall)}
        <g transform="translate({x} {y}) rotate({s.a+11*tip*(1-fall)}) scale({mix(mix(potSize*.85,.52,gather),px*.50,fall)})">{@render morsel(id,s.kind,s.i)}</g>
      {/if}
    {/each}
  {/each}
{/snippet}

{#snippet finish()}
  {@render ladleCurry()}
  {#each [0,1] as kind (kind)}
    {@const t=part(p,.015+kind*.45,.45+kind*.45)}
    {@const lipX=kind?161:137}
    {@const lipY=kind?58:68}
    {#if kind===0 || t>0}
      {#if t<1}<g transform={tipPose(t,lipX,lipY,32,67)}>{@render plate()}</g>{/if}
      {#each garnish as g,i (g)}
        <g transform="{feedPose(t,lipX,lipY,32,(i%4-1.5)*.49,(Math.floor(i/4)-.5)*.81,i/6,plateX+px*(g[0]+(kind?6:0)),plateY+py*(g[1]+(kind?1:0)))} rotate({g[2]+kind*16}) scale({kind?.70:.72})">
          {#if kind===0}{@render rings()}{:else}{@render ribbon(i)}{/if}
        </g>
      {/each}
    {/if}
  {/each}
{/snippet}
{#snippet leftovers()}
  <ellipse rx="45" ry="10" fill={curry} stroke="#ad633c" stroke-width="1"/>
  {#each pieces as s (s.key)}<g transform="translate({.85*s.x} {.70*s.y}) rotate({s.a}) scale(.60)">{@render morsel(id,s.kind,s.i)}</g>{/each}
{/snippet}
{@render foodDefs(id)}
{#if step===20}{@render ladleCurry()}
{:else if step===21}{@render finish()}
{:else if step===22}
  <!-- Keep the two-hour clock and the complete lid-to-shelf action. -->
  <clipPath id="{id}-storage"><path d="M0 0H320V200H0V101H145V79H0Z"/></clipPath>
  <g clip-path="url(#{id}-storage)"><Store step={6} progress={p} {leftovers}/></g>
{/if}
