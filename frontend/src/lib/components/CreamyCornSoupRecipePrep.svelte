<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Garlic from './FalafelPitaPrep.svelte';
  import ScallionsAndCilantro from './BahiaStyleMoquecaPrawnStewPrep.svelte';
  import { cornDefs } from './GrilledCornWithGarlicMayoGratedCheeseFood.svelte';
  import { kernel } from './PorotosGranadosChileanBeanStewFood.svelte';
  import { potatoCube } from './PaprikaCreamPorkStewFood.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { bubbles, steam, plate } from './PierogiFood.svelte';
  import { burner, measuringCup, stream } from './CarbonaraFood.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { board, bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { potatoes, water } from './CreamyCornSoupRecipeFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const ears=[77,132,188,243];
  const grains=Array.from({length:52},(_,i)=>({i,col:i%13,row:Math.floor(i/13)}));
</script>

{#snippet simmerPotato()}
  {@const add=part(p,0,.45)}
  {@const heat=ease(p,.30,.71)}
  <g transform="translate(144 115) scale(.93)">{@render burner(0,59,.42+.14*heat)}{@render saucepan(id,1,water)}</g>
  {#if add<1}<g transform={tipPose(Math.min(add,.81),132,62,43,67)} opacity={1-ease(add,.81,1)}>{@render plate()}</g>{/if}
  {#each potatoes as s (s.i)}
    <g transform={feedPose(add,132,62,43,s.x,s.y,s.i/15,144+47*s.x,115+9*s.y+heat*Math.sin(16*p+s.i))}><g transform="rotate({s.angle*.48}) scale(.36)">{@render potatoCube()}</g></g>
  {/each}
  <g transform="translate(144 115) scale(.93)"><ellipse rx="60" ry="14.9" fill={water} stroke="none" opacity={.19*ease(add,.55,.72)}/><g transform="translate(-160 -112)">{@render bubbles(p,heat*.63)}</g><g transform="translate(0 -14)">{@render steam(p,heat*.87)}</g></g>
{/snippet}

{#snippet drainPotato()}
  {@const lift=ease(p,.02,.15)}
  {@const tip=ease(p,.12,.27)}
  {@const drain=part(p,.19,.49)}
  {@const gone=ease(p,.49,.59)}
  {@const shift=ease(p,.55,.70)}
  {@const decant=ease(p,.66,.80)}
  {@const leave=ease(p,.89,.98)}
  {@const px=mix(199.8,145,lift)-12*gone}
  {@const py=mix(115,70,lift)-6*gone}
  {@const sz=mix(.93,.72,lift)}
  {@const a=35*tip*Math.PI/180}
  {@const cx=mix(172,227,shift)+20*leave}
  {@const cy=mix(120,77,shift)-8*leave}
  {@const ca=-43*decant*Math.PI/180}
  <g opacity={1-shift}>{@render basin()}</g>
  <g transform="translate(184 {143+12*(1-shift)}) scale(1.39)" opacity={shift}>{@render measuringCup(0)}</g>
  <g transform="translate({cx} {cy}) rotate({-43*decant}) scale(.69)" opacity={1-leave}>{@render colander()}</g>
  {#if gone<1}<g transform="translate({px} {py}) rotate({35*tip}) scale({sz}) translate(-60 0)" opacity={1-gone}>{@render saucepan(id,1-ease(drain,.04,.94),water,-tip)}</g>{/if}
  {@render stream('M145 70 Q161 79 169 118',.01,.96,drain,water,6)}
  {#each [-19,-8,3,14] as x,i (x)}
    {@const f=(p*8+.28*i)%1}
    <path d="M0 -3 q-3 4 -.7 5 q3 .4 .7 -5Z" transform="translate({172+x} {148+f*22})" fill="#9ccdd3" stroke="none" opacity={(ease(p,.234,.29)-ease(p,.46,.54))*Math.sin(f*Math.PI)}/>
  {/each}
  {#each potatoes as s (s.i)}
    {@const at=.21+.009*s.i}
    {@const slide=1-ease(p,at-.096,at)}
    {@const fall=part(p,at,at+.115)}
    {@const dx=(-60+50*s.x)*sz*slide}
    {@const dy=10*s.y*sz*slide}
    {@const dropAt=.715+.0062*s.i}
    {@const slide2=ease(p,dropAt-.075,dropAt)}
    {@const fall2=part(p,dropAt,dropAt+.078)}
    {@const sx=mix(31*s.x,-40,slide2)}
    {@const sy=6*s.y*(1-slide2)}
    {@const destX=cx+sx*Math.cos(ca)-sy*Math.sin(ca)}
    {@const destY=cy+sx*Math.sin(ca)+sy*Math.cos(ca)}
    <g transform="translate({mix(mix(px+dx*Math.cos(a)-dy*Math.sin(a),destX,fall),184+(s.i%4-1.5)*8,fall2)} {mix(mix(py+dx*Math.sin(a)+dy*Math.cos(a),destY,fall*fall),166-Math.floor(s.i/4)*6.8,fall2*fall2)}) rotate({s.angle*(1-.65*fall2)}) scale({mix(.36,.31,fall2)})">{@render potatoCube(1)}</g>
  {/each}
  {#if shift>0}
    <g transform="translate(184 {143+12*(1-shift)}) scale(1.39)" opacity={shift}>
      <path d="M8 0h10" stroke="#506968" stroke-width="1.6"/>
      <text x="-6" y="4" fill="#384e50" stroke="none" font-family="sans-serif" font-weight="bold" font-size="9">½</text>
    </g>
  {/if}
{/snippet}

{#snippet kernels()}
  {@const time=8*part(p,.025,.965)}
  {@const n=Math.min(7,Math.floor(time))}
  {@const f=time-n}
  {@render board()}{@render cornDefs(id)}
  {#each ears as cx,c (cx)}
    <g transform="translate({cx} 91) rotate(-90) scale(.94)">
      <path d="M-48 -6 l5 -2 Q-4 -14 28 -8 Q46 -5 46 1 Q44 12 0 11 Q-27 12 -44 8 l-6 -2Z" fill="#e6c997" stroke="#aa8c61" stroke-width="1.5"/>
      {#each grains as s (s.i)}<ellipse cx={-42+s.col*6.86} cy={(s.row-1.5)*4.3} rx="2.3" ry="1.45" fill="#c3a475" stroke="none"/>{/each}
      {#each [0,1] as side (side)}
        {@const edge=53-107*ease(time-2*c-side,.07,.78)}
        <clipPath id="{id}-ear-{c}-{side}"><rect x="-54" y={side?-18:0} width={Math.max(0,54+edge)} height="18"/></clipPath>
        <use href="#{id}-ear" clip-path="url(#{id}-ear-{c}-{side})"/>
      {/each}
    </g>
    {#each grains as s (s.i)}
      {@const side=s.row<2?1:0}
      {@const u=time-2*c-side}
      {@const edge=53-107*ease(u,.07,.78)}
      {@const orig=-43+7.13*s.col+(s.row%2)*.75}
      {#if orig>edge}
        {@const fall=ease(orig-edge+22*ease(u,.78,.96),0,18)}
        {@const lo=cx+(s.row-1.5)*5.85}
        {@const tx=cx+(s.col-6)*4.2+(s.row%2)*1.6}
        <g transform="translate({mix(lo,tx,fall)} {mix(91-orig*.94,143+s.row*5.2+1.9*Math.sin(s.col),fall*fall)}) rotate({(s.i%5-2)*9*fall}) scale({mix(.89,.76,fall)})">{@render kernel(s.i)}</g>
      {/if}
    {/each}
  {/each}
  {#if f<1}
    {@const side=n%2?-1:1}
    {@const cx=ears[Math.floor(n/2)]+6*side}
    {@const cy=91-.94*(53-107*ease(f,.07,.78))-7*ease(f,.80,.99)}
    <g opacity={(n?ease(f,0,.066):1)*(1-ease(f,.80,.99))}><ChefKnife transform="translate({cx} {cy}) scale({side*.54} .54) rotate(-10) translate(32 13)"/></g>
  {/if}
{/snippet}

{#snippet aromatics()}
  {@const trade=ease(p,.31,.43)}
  {@const reserve=part(p,.825,.988)}
  {@const reach=ease(reserve,0,.24)}
  {@const carry=ease(reserve,.26,.72)}
  {@const drop=ease(reserve,.72,.90)}
  {@const sx=mix(220,237,carry)}
  {@const sy=mix(128-24*(1-reach),42,carry)-17*Math.sin(carry*Math.PI)}
  <g transform="translate({mix(156,108,trade)} {mix(122,42,trade)}) scale({mix(1,.66,trade)}) translate(-160 -122)"><Garlic step={4} progress={part(p,0,.31)}/></g>
  {#if trade>0}<g transform="translate({mix(230,160,trade)} {mix(63,122,trade)}) scale({mix(.50,1,trade)}) translate(-160 -122)" opacity={trade}><ScallionsAndCilantro step={3} progress={part(p,.43,.83)}/></g>{/if}
  <g transform="translate(239 58) scale(.34 .36)" opacity={trade}>{@render bowl()}</g>
  {#if reserve>0}
    <clipPath id="{id}-pinch"><ellipse cx="220" cy="128" rx="8.5" ry="5.6"/></clipPath>
    <g clip-path="url(#{id}-pinch)" opacity={ease(reserve,.20,.28)}>{@render board()}</g>
    <g transform="translate({sx+16*drop} {sy-8*drop}) rotate({-24*drop}) scale(.69)" opacity={reach*(1-ease(reserve,.87,1))}>{@render spoon()}</g>
    {#each [-5,-2,2,5,0] as x,i (x)}
      <g transform="translate({sx+x*(1+.7*drop)} {mix(sy-2+i%2,57+(i%3-1)*2,drop)}) rotate({i*51+27*drop}) scale(.68)" opacity={ease(reserve,.19,.28)}>{@render chopped()}</g>
    {/each}
  {/if}
{/snippet}

{#if step===3}{@render simmerPotato()}
{:else if step===4}{@render drainPotato()}
{:else if step===5}{@render kernels()}
{:else if step===6}{@render aromatics()}{/if}
