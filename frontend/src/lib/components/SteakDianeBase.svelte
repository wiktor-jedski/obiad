<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, fat } from './CarbonaraFood.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { timer } from './PadThai.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { bubbles, cupPour, stream } from './OssobucoFood.svelte';
  import { butter, onionSites } from './BeefStroganoffFood.svelte';
  import { stock, pool, stockBowl, allium, mushroomBit, aromatics, fungi, vegetables } from './SteakDianeFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const foamSites=Array.from({length:37},(_,i)=>{const a=i*2.4,r=Math.sqrt((i+.5)/37);return [64*Math.cos(a)*r,15*Math.sin(a)*r,2+i%4];});
</script>

{#snippet foam(amount:number)}
  {#if amount>0}<g opacity={Math.min(1,amount*1.3)}>{#each foamSites as s,i (s)}
    <ellipse cx={146+s[0]} cy={120+s[1]} rx={s[2]*amount} ry={s[2]*.59*amount} fill={i%3?'#f7dfa1':'#d6b571'} stroke="#f9ebc6" stroke-width={1.2*amount}/>
  {/each}</g>{/if}
{/snippet}
{#if step===8}
  {@const measures=2*part(p,.015,.44)}
  {@const measure=Math.min(1,Math.floor(measures))}
  {@const pour=measures-measure}
  {@const fill=(2*measure+(measure?1:2)*ease(pour,.22,.79))/3}
  {@const scrape=part(p,.43,.70)}
  {@const reduce=ease(p,.67,.97)}
  {@const dx=mix(-78,78,scrape)}
  {@const dip=ease(p,.40,.45)-ease(p,.69,.76)}
  {@render burner(146,177,.9+.1*ease(p,0,.12))}<Skillet/>
  {@render fat(.9*(1-fill),.85)}{@render pool(fill*(1-.64*reduce),0,reduce)}
  {#each onionSites as s,i (s)}
    {@const scraped=ease(dx,s[0]-7,s[0]+5)}
    <path d="M-2 0q1.5 -2 6 -.6l-2 2.2Z" transform="translate({146+s[0]+11*scraped} {120+s[1]-3*scraped}) rotate({18*scraped})" fill={i%3?'#795033':'#a97a4e'} stroke="none" opacity={1-.86*scraped}/>
  {/each}
  {@render bubbles(p,146,119,78*Math.sqrt(1-.64*reduce),19*Math.sqrt(1-.64*reduce),fill*(.39+.61*reduce))}
  {#if measures<2}<g opacity={(measure?ease(pour,0,.09):1)*(1-ease(pour,.85,.98))}>{@render cupPour(pour,157,60,146,120,stock,measure?.5:1,.91)}</g>{/if}
  {#if dip>0}<g opacity={Math.min(1,3*dip)}><WoodenSpoon x={146+dx} y={122+10*Math.sin(scrape*3*Math.PI)-42*(1-dip)} angle={38-12*scrape}/></g>{/if}
  <g opacity={.8*fill}>{@render steam(145,95,p)}</g>
  <g transform="translate(0 1) scale(.83)" opacity={ease(p,.65,.73)}>{@render timer('≈10 min',reduce)}</g>
{:else if step===9}
  {@const pour=part(p,.055,.87)}
  {@const tip=ease(pour,.04,.30)-ease(pour,.84,1)}
  {@const level=ease(pour,.28,.8)}
  {@const remaining=Math.sqrt(1-level)}
  {@const aside=ease(p,.88,.995)}
  <g transform="translate({132-32*aside} 146) scale(.88)">{@render stockBowl(level)}</g>
  {@render stream(119,96,132,146,stock,5,ease(pour,.27,.34)-ease(pour,.74,.83))}
  <g transform="translate({119+21*aside} {96-12*aside}) rotate({-28*tip}) scale(.58) translate(-43 -120)">
    <Skillet/>
    {#if remaining>0}<ellipse cx={mix(146,44+55*remaining,tip)} cy="120" rx={55*remaining} ry={15*remaining} fill={stock} stroke="#966e47"/>{/if}
  </g>
  {#if level>0}<g opacity={.5*level}>{@render steam(132-32*aside,128,p)}</g>{/if}
{:else if step===10}
  {@const lower=ease(p,0,.20)}
  {@const drop=ease(p,.19,.36)}
  {@const melt=ease(p,.37,.75)}
  {@const froth=ease(p,.42,.7)-.84*ease(p,.77,.97)}
  {@render burner(146,177,1-.42*lower)}<Skillet/>{@render fat(1.36*melt,.42)}
  {#if p<.49}<g transform="translate({183-23*lower+32*ease(p,.31,.48)} {62+12*lower-19*ease(p,.32,.49)}) rotate({-46*drop}) scale(.86)" opacity={1-ease(p,.32,.49)}>{@render spoon()}</g>{/if}
  {#if melt<1}<g transform="translate({mix(183-23*lower,146,drop)} {mix(59+12*lower,120,drop)}) scale({1.09*(1-melt)})">{@render butter()}</g>{/if}
  {@render foam(froth)}
{:else if step===11 || step===12}
  {@const addingFungi=step===12}
  {@const add=part(p,.035,.43)}
  {@const tip=ease(add,.03,.35)}
  {@const angle=tip*.62}
  {@const out=ease(p,.42,.52)}
  {@const cook=part(p,.44,.965)}
  {@const swirl=cook*Math.PI*4}
  {@const soft=addingFungi?1:ease(cook,.15,.94)}
  {@const brown=addingFungi?ease(cook,.55,.95):0}
  {@const liquid=addingFungi?ease(p,.28,.59)-ease(p,.62,.91):0}
  {@const objects=addingFungi?fungi:aromatics}
  {@const dip=ease(p,.39,.48)-ease(p,.89,.985)}
  {@render burner(146,177,.58)}<Skillet/>{@render fat(1.36,.42)}
  {@render foam(addingFungi?0:.16*(1-cook))}
  {#if liquid>0}<ellipse cx="146" cy="120" rx={82*Math.sqrt(liquid)} ry={23*Math.sqrt(liquid)} fill="#a99c77" stroke="#c2b598"/>{/if}
  {#if addingFungi}{@render vegetables(id,1,0,swirl,false)}{/if}
  {#if out<1}<g transform="translate({143-48*out} {70-33*out}) rotate({angle*180/Math.PI}) scale(.59) translate(-68 0)" opacity={1-out}>{@render bowl()}</g>{/if}
  {#each objects as s,i (s)}
    {@const a=i/objects.length}
    {@const slip=ease(add,.14+.37*a,.31+.37*a)}
    {@const fall=ease(add,.31+.37*a,.60+.37*a)}
    {@const dx=(s[0]*.70-68)*.59*(1-slip)}
    {@const dy=(s[1]*.53-2)*.59*(1-slip)}
    {@const sx=143+dx*Math.cos(angle)-dy*Math.sin(angle)}
    {@const sy=70+dx*Math.sin(angle)+dy*Math.cos(angle)}
    <g transform="translate({mix(sx,146+s[0],fall)+Math.sin(swirl+i)*Math.min(1,swirl)*(addingFungi?4:3)} {mix(sy,120+s[1],fall*fall)+Math.cos(swirl+i)*Math.min(1,swirl)*2}) rotate({(addingFungi?i*38:s[2])+15*(1-fall)}) scale({mix(.65,1,fall)})">
      {#if addingFungi}{@render mushroomBit(id,i,brown)}{:else}{@render allium(i,soft)}{/if}
    </g>
  {/each}
  {@render bubbles(p,146,119,72,17,.62*liquid)}
  {#if dip>0}<g opacity={Math.min(1,3*dip)}><WoodenSpoon x={146+42*Math.sin(swirl)} y={122+10*Math.cos(swirl)-42*(1-dip)} angle={23+15*Math.sin(swirl)}/></g>{/if}
  <g opacity={addingFungi?.24+.6*liquid:.42*cook}>{@render steam(144,94,p)}</g>
  <g transform="translate(2 1) scale(.81)" opacity={ease(p,.41,.53)}>{@render timer('≈2 min',cook)}</g>
{/if}
