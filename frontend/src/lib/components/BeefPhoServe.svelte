<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { thermometer, steam } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { timer } from './PadThai.svelte';
  import { filmSheet } from './BeefWellingtonFood.svelte';
  import { ring, jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { onion } from './SteakVietnameseNoodleSaladFood.svelte';
  import { leaf } from './NuttyChickenCurryFood.svelte';
  import { basil } from './PorotosGranadosChileanBeanStewFood.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { sieve, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { bowls, bowlY, noodles, pot, seasoned, servings, slice, soupBowl } from './BeefPhoFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const garnish=[[-45,2,-14],[-27,-5,22],[-10,4,-35],[8,-7,7],[26,2,12],[44,-2,-18],[-19,7,9],[7,7,-24],[35,4,36]];
  const herbs=[[-28,0,20],[-11,-5,-22],[7,1,16],[22,-3,-16],[36,2,27]];
  const wedges=[[-37,0,-13],[-12,-5,12],[10,1,8],[33,-3,25]];
  function turn(x:number,y:number,a:number){const r=a*Math.PI/180;return [x*Math.cos(r)-y*Math.sin(r),x*Math.sin(r)+y*Math.cos(r)];}
</script>

{#snippet meat(i:number,cooked:number)}<g transform="rotate({servings[i][2]}) scale(1.13 .69)">{@render slice(cooked)}</g>{/snippet}
{#snippet brothShine(opacity:number)}
  <g opacity={opacity}><ellipse rx="63.8" ry="14.2" fill="#d5a469" fill-opacity=".19" stroke="none"/><path d="M-55 -4q6 -3 13 -4m44 19q13 2 23 -1m18 -3 6 -2" fill="none" stroke="#ebc993" stroke-width="1.4"/></g>
{/snippet}
{#snippet cookedBowl()}
  {@render soupBowl(1)}{@render noodles()}
  {#each servings as s,i (s)}<g transform="translate({s[0]} {s[1]})">{@render meat(i,1)}</g>{/each}
  {@render brothShine(1)}
{/snippet}
{#if step===15}
  {@const noodleClock=2*part(p,.035,.43)}
  {@const approach=ease(p,.405,.49)}
  {@const travel=ease(p,.68,.77)}
  {@const first=part(p,.485,.68)}
  {@const second=part(p,.77,.97)}
  {@const side=mix(-1,1,travel)}
  {@const tip=36*side*(ease(first,.02,.28)-ease(first,.83,1)+ease(second,.02,.28)-ease(second,.83,1))}
  {@const lipX=mix(96,224,travel)}
  {@const lipY=66}
  {@const remove=ease(p,.958,.992)}
  {#each bowls as bx (bx)}<g transform="translate({bx} {bowlY})">{@render soupBowl(0)}</g>{/each}
  {#if approach<1}<g transform="translate({159-90*approach} {62-32*approach}) scale(.76)" opacity={1-approach}>{@render sieve()}</g>{/if}
  {#each bowls as bx,j (bx)}
    {@const t=part(noodleClock-j)}
    {@const grip=ease(t,.06,.21)-ease(t,.78,.92)}
    {@const move=ease(t,.21,.76)}
    {@const nx=mix(150+j*18,bx,move)}
    {@const ny=mix(61+(j?1:-1)*3,bowlY,move)-29*Math.sin(Math.PI*move)}
    <g transform="translate({nx} {ny}) rotate({(j?1:-1)*12*Math.sin(Math.PI*move)}) scale({mix(.65,1,move)*(1-.18*grip)} {mix(.70,1,move)+.57*Math.sin(Math.PI*move)})">{@render noodles()}</g>
    {#if t>0 && t<1}<g transform="translate({nx} {ny-4-20*(1-grip)}) scale(.68)" opacity={ease(t,0,.07)-ease(t,.87,1)}>{@render tongs(1-grip)}</g>{/if}
  {/each}
  {#if approach>0}
    <g transform="translate({lipX} {lipY-32*(1-approach)-44*remove}) rotate({tip}) translate({-64*side} 0) scale(.80 .85)" opacity={approach*(1-remove)}>{@render plate()}</g>
    {#each bowls as bx,j (bx)}{#each servings as s,i (s)}
      {@const t=j?second:first}
      {@const start=.11+.056*i}
      {@const slip=ease(t,start,start+.18)}
      {@const drop=part(t,start+.18,start+.44)}
      {@const dest=bx+s[0]}
      {@const sourceX=(-64*side+(j?52-i*9:-52+i*9))*(1-slip)}
      {@const off=turn(sourceX,(i%2?.9:-.9)*(1-slip),tip)}
      <g transform="translate({mix(lipX+off[0],dest,drop)} {mix(lipY+off[1]-32*(1-approach),bowlY+s[1],drop*drop)}) rotate({tip*(1-drop)}) scale({.73+.27*drop} {.83+.17*drop})" opacity={approach}>{@render meat(i,0)}</g>
    {/each}{/each}
    {#if approach<1}<g transform="translate({lipX-64*side-44*approach} {lipY-32*(1-approach)-26*approach}) scale(.54 .33)" opacity={Math.sin(approach*Math.PI)}>{@render filmSheet()}</g>{/if}
  {/if}
{:else if step===17}
  {@const clocks=[part(p,.035,.435),part(p,.525,.925)]}
  {@const traverse=ease(p,.437,.523)}
  {@const working=traverse<.5?clocks[0]:clocks[1]}
  {@const side=mix(-1,1,traverse)}
  {@const aim=mix(bowls[0]+mix(-39,38,ease(clocks[0],.19,.75)),bowls[1]+mix(-39,38,ease(clocks[1],.19,.75)),traverse)}
  {@const enter=ease(p,0,.04)}
  {@const exit=ease(p,.922,.995)}
  {@const tilt=36*(ease(working,.02,.20)-ease(working,.77,.97))}
  {@const level=1-.5*(ease(clocks[0],.17,.77)+ease(clocks[1],.17,.77))}
  {#each bowls as bx,j (bx)}
    {@const t=clocks[j]}
    {@const fill=ease(t,.23,.81)}
    <g transform="translate({bx} {bowlY})">
      {@render soupBowl(0)}
      <clipPath id="{id}-basin{j}"><ellipse rx="64.5" ry="14.35"/></clipPath>
      <clipPath id="{id}-front{j}"><ellipse cx={-39*(1-fill)} rx={108*fill} ry={23*fill}/></clipPath>
      <g clip-path="url(#{id}-basin{j})"><g clip-path="url(#{id}-front{j})"><ellipse rx="65" ry="15" fill={seasoned} stroke="none"/></g></g>
      {@render noodles()}
      {#each servings as s,i (s)}
        {@const cook=ease(t,.24+.34*i/5,.46+.35*i/5)}
        <g transform="translate({s[0]} {s[1]})">{@render meat(i,cook)}</g>
      {/each}
      <g clip-path="url(#{id}-front{j})">{@render brothShine(fill)}</g>
    </g>
    <g opacity={.70*fill}>{@render steam(bx+12,bowlY-18,p+.36*j)}</g>
  {/each}
  <g transform="translate({aim+3+16*(1-enter)-24*exit} {72-18*(1-enter)-62*exit}) rotate({side*tilt}) scale(.62) translate({-61*side} 0)" opacity={1-exit}>{@render pot(level,seasoned)}</g>
  <g opacity={.83*level}>{@render steam(aim-29*side,46,p)}</g>
  {#each clocks as t,j (j)}
    {@const pos=bowls[j]+mix(-39,38,ease(t,.19,.75))}
    {@render jet(t,.15,.745,pos+3,72,pos,bowlY,seasoned,6.6)}
    {#if t>.23 && t<.82}<ellipse cx={pos} cy={bowlY} rx={4+(t*31%1)*5} ry={1+(t*31%1)*2} fill="none" stroke="#edd2a6" stroke-width="1.4"/>{/if}
  {/each}
{:else if step===18}
  {@const focus=ease(p,.18,.27)}
  {@const reset=ease(p,.81,.90)}
  {@const shift=focus-reset}
  {@const bx=bowls[0]}
  {@const py=bowlY}
  {@const panX=mix(340,222,shift)}
  {@const panY=129}
  {@const load=part(p,.26,.45)}
  {@const gather=ease(load,.10,.27)}
  {@const fly=ease(load,.27,.68)}
  {@const drop=ease(load,.72,.91)}
  {@const lx=mix(bx,panX-15,fly)}
  {@const ly=mix(py,panY-29,fly)-27*Math.sin(Math.PI*fly)}
  {@const returning=part(p,.644,.82)}
  {@const lift=ease(returning,0,.30)}
  {@const angle=-42*ease(returning,.23,.46)+33*ease(returning,.84,1)}
  {@const lipX=mix(panX-61*.78,bx+19,lift)}
  {@const lipY=mix(panY,76,lift)}
  {@const poured=ease(returning,.48,.84)}
  <g transform="translate({mix(240,255,shift)} {mix(py,46,shift)}) scale({1-.52*shift})">{@render cookedBowl()}</g>
  <g transform="translate({bx} {py})">{@render soupBowl(1-.84*gather+.84*poured)}{@render noodles()}</g>
  {#if shift>0}
    <g transform="translate({panX} 175) scale(.76)" opacity={shift*(1-lift)}>{@render burner(0,0,.48*drop)}</g>
    <g transform="translate({lipX} {lipY}) rotate({angle}) scale(.78) translate(61 0)" opacity={1-ease(returning,.90,1)}>{@render pot(drop*(1-poured),seasoned)}</g>
    {#if load>0 && load<1}<g transform="translate({lx} {ly-17*(1-ease(load,0,.10))-16*ease(load,.90,1)}) rotate({31*drop}) scale(1.14) translate(11 1)" opacity={ease(load,0,.10)-ease(load,.90,1)}><KitchenLadle full={gather-drop} liquid={seasoned}/></g>{/if}
    {@render jet(load,.70,.84,lx+12,ly+4,panX-3,panY,seasoned,4.4)}
    {@render jet(returning,.40,.785,lipX,lipY,bx+5,py,seasoned,5.5)}
  {/if}
  {#each servings as s,i (s)}
    {@const into=ease(load,.71+i*.017,.85+i*.017)}
    {@const back=ease(returning,.41+i*.04,.59+i*.04)}
    {@const gatherX=mix(bx+s[0],lx+s[0]*.23,gather)}
    {@const gatherY=mix(py+s[1],ly+s[1]*.34,gather)}
    {@const offset=turn(.78*(61+s[0]*.7)*(1-ease(back,0,.5)),s[1]*.52*(1-ease(back,0,.5)),angle)}
    {@const through=part(back,.5,1)}
    <g transform="translate({mix(gatherX,mix(lipX+offset[0],bx+s[0],through),into)} {mix(gatherY,mix(lipY+offset[1],py+s[1],through*through),into)}) scale({1-.59*gather+.42*into+.17*back})">{@render meat(i,1)}</g>
  {/each}
  <g transform="translate({bx} {py})">{@render brothShine(1-gather+poured)}</g>
  {#if p<.222}<g transform="translate({bx-8} {py-5-23*ease(p,.16,.22)}) scale(.95) translate(-171 -134)" opacity={1-ease(p,.16,.22)}>{@render thermometer(.67+.24*part(p,.012,.14),'60°C')}</g>{/if}
  {#if p>.45 && p<.66}
    {#each [-33,-17,2,22,32] as x,i (x)}{@const f=(p*13+i*.31)%1}<ellipse cx={panX+x} cy={panY+2*Math.cos(i)-f} rx={1+2*f} ry={.8+1.4*f} opacity={Math.sin(Math.PI*f)*.9} fill="none" stroke="#f2d89e" stroke-width="1.2"/>{/each}
    <g opacity=".55">{@render steam(panX,panY-15,p)}</g>
    <g transform="translate({panX-4} {panY-3-18*ease(p,.615,.65)}) scale(.91) translate(-171 -134)" opacity={1-ease(p,.615,.65)}>{@render thermometer(.67+.25*part(p,.47,.585),'63°C')}</g>
  {/if}
  {#if p>.84}<g opacity={ease(p,.84,.9)}>{@render timer('3 min',part(p,.89,.985))}</g>{/if}
{:else if step===19}
  {#each bowls as bx,j (bx)}
    <g transform="translate({bx} {bowlY})">{@render cookedBowl()}</g>
    <g opacity=".40">{@render steam(bx-19,bowlY-14,p+.23*j)}</g>
    {#each [false,true] as greens (greens)}
      {@const t=greens?part(p,.354+.086*j,.60+.086*j):part(p,.012+.072*j,.286+.072*j)}
      {@const lip=bx+17}
      {@const sy=greens?78:70}
      {#if t<1 && (!greens || p>.348+.086*j)}<g transform={tipPose(t,lip,sy,33,86)} opacity={greens?ease(p,.348+.086*j,.36+.086*j):1}>{@render plate()}</g>{/if}
      {#if !greens || p>.348+.086*j}
        {#each (greens?herbs:garnish) as site,i (site)}
          {@const order=i/((greens?herbs:garnish).length-1)}
          <g transform="{feedPose(t,lip,sy,33,site[0]/48,site[1]/8,order,bx+site[0],bowlY+site[1]-2)} rotate({site[2]})" opacity={greens?ease(p,.348+.086*j,.36+.086*j):1}>
            {#if greens}{#if i%2}<g transform="scale(.73)">{@render leaf()}</g>{:else}<g transform="scale(.21 .26)">{@render basil()}</g>{/if}
            {:else if i%3===0}<g transform="scale(.80 .74)">{@render ring(i)}</g>{:else}{@render onion(i%4===0)}{/if}
          </g>
        {/each}
      {/if}
    {/each}
  {/each}
  {#if p>.667}
    {@const set=ease(p,.667,.765)}
    {@const pickup=ease(p,.785,.847)-ease(p,.91,.978)}
    {@const press=ease(p,.845,.87)-ease(p,.89,.925)}
    {@const cx=160+206*(1-set)}
    <g transform="translate({cx} 65) scale(.76 .85)">{@render plate()}</g>
    <clipPath id="{id}-wedge"><rect x="-24" y="-.5" width="48" height="26"/></clipPath>
    {#each wedges as w,i (w)}
      {@const grab=i===0?pickup:0}
      {@const x=mix(cx+w[0],bowls[0]+4,grab)}
      {@const y=mix(65+w[1],94,grab)-18*Math.sin(Math.PI*grab)}
      <g transform="translate({x} {y}) rotate({w[2]+38*grab}) scale(.71 {.69*(1-(i===0?.37*press:0))})" clip-path="url(#{id}-wedge)">{@render limeHalf()}</g>
      {#if !i && pickup>0}<g transform="translate({x} {y+2-11*(1-pickup)}) scale(.52)" opacity={Math.min(1,pickup*4)}>{@render tongs(.85*(1-pickup))}</g>{/if}
    {/each}
    {#each [0,1,2,3,4] as n (n)}{@const dr=part(p,.855+n*.009,.89+n*.009)}{#if dr>0 && dr<1}<path d="M0 -3q-3 4 -.6 5q3 1 1.8 -2Z" transform="translate({84+(n-2)*2.8*dr} {mix(99,bowlY,dr*dr)})" fill="#e2e5ad" stroke="#acbe78" stroke-width=".8"/>{/if}{/each}
  {/if}
{/if}
