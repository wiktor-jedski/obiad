<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl, spoon, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { cupPour, bubbles, stream } from './OssobucoFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { sites, strip } from './MejadraKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import RinseRice from './BeefMandiRicePrep.svelte';
  import { longGrain, grains } from './CurryRiceWithChickenFood.svelte';
  import { cashew, nuts, pan, saffron, seed, threads } from './LambBiryaniFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const smallSeeds=sites(38), fragments=sites(31), onionBatch=sites(6);
  const water='#a6cfd1';
</script>

{#snippet mortar()}
  <path d="M-34 40l-5 9q0 7 38 7t39 -7l-6 -9Z" fill="#8e8d80" stroke="#555b54"/>
  <path d="M-70 -1q3 35 33 46q35 14 67 0q31 -12 40 -46Z" fill="#a5a698" stroke="#525b54"/>
  <path d="M-56 12q4 17 24 24m7 4 9 2" stroke="#d7d4be" fill="none" stroke-width="3.6"/>
  <ellipse rx="70" ry="19" fill="#c8caba" stroke="#626b61"/><ellipse rx="60" ry="13.6" fill="#80897e" stroke="#6e766b"/>
{/snippet}
{#snippet grind()}
  {@const turn=part(p,.22,.85)}
  {@const crush=ease(p,.34,.77)}
  {@const merged=ease(p,.59,.87)}
  {@const touch=ease(p,.16,.28)-ease(p,.85,.98)}
  {@const a=turn*Math.PI*7}
  <g transform="translate(150 121) scale(1.16)">{@render mortar()}
    <ellipse rx={51*crush} ry={10*crush} fill="#decea2" stroke="none"/>
    {#each nuts as s (s.i)}
      {@const broken=ease(p,.30+.024*s.i,.42+.024*s.i)}
      {#if broken<1}<g transform="translate({42*s.x+1.4*touch*Math.sin(a+s.i)} {8*s.y-1}) rotate({s.angle}) scale({.78-.38*broken} {.68-.30*broken})" opacity={1-broken}>{@render cashew(0)}</g>{/if}
    {/each}
    {#each smallSeeds as s (s.i)}<g opacity={1-merged} transform="translate({46*s.x+2*touch*Math.sin(a)} {9*s.y}) scale({1-.4*crush})">{@render seed(s.i,s.i%2===0)}</g>{/each}
    {#each fragments as s (s.i)}<path transform="translate({46*s.x+3*Math.sin(a+s.i)*touch} {8.5*s.y}) rotate({s.angle})" d="m-2.5 0 1.7 -1.9 2.8 .7 .8 1.5 -2.6 1.1Z" fill="#ecdbac" stroke="#b69b74" stroke-width=".6" opacity={crush*(1-merged)}/>{/each}
    <path d="M-40 0q11 -5 26 -6m1 12q15 1 32 -3m3 -6q9 -1 15 .6" fill="none" stroke="#f8eaca" stroke-width="2.3" opacity={merged}/>
    {#if touch>0}<g transform="translate({33*Math.sin(a)*touch+24*(1-touch)} {6*Math.cos(a)-40*(1-touch)}) rotate({26+9*Math.sin(a)})" opacity={Math.min(1,3*touch)}>
      <path d="M-8 -62Q-8 -69 -1 -70Q7 -71 8 -64L8 -23Q8 -16 13 -9Q17 2 6 6Q-8 12 -14 2Q-17 -5 -11 -15L-8 -24Z" fill="#9d9f92" stroke="#545c55"/>
      <path d="M-4 -61v36m-3 10 -3 9" fill="none" stroke="#d7d9c8" stroke-width="2.7"/>
    </g>{/if}
  </g>
  {#if p<.26}<g opacity={1-ease(p,.20,.26)}>{@render cupPour(part(p,.01,.23),167,57,156,121,water,.24,.70)}</g>{/if}
{/snippet}
{#snippet frying(isNut:boolean)}
  {@const batches=isNut?1:2}
  {@const clock=batches*part(p,.02,.96)}
  {@const idx=Math.min(batches-1,Math.floor(clock))}
  {@const phase=clock-idx}
  {@const gather=ease(phase,.56,.67)}
  {@const carry=ease(phase,.68,.88)}
  {@const release=ease(phase,.86,.956)}
  {@const x=mix(106,234,carry)}
  {@const y=mix(113,131+idx*12,carry)-43*Math.sin(Math.PI*carry)}
  <g transform="translate(104 116) scale(.71 .84) translate(-160 -93)">{@render burner(160,158,.84)}{@render pan('#d8aa4d')}
    <ellipse cx="160" cy="93" rx="92" ry="16.3" fill="#e6b849" stroke="none"/><path d="M78 93q12 -4 23 -4m55 15q21 1 39 -3" fill="none" stroke="#ffe298"/>
  </g>
  <g transform="translate(237 140) scale(.93 .97)">{@render plate()}{#if !isNut}{@render towel(ease(clock,.86,1))}{/if}</g>
  {#each Array.from({length:batches},(_,k)=>k) as k (k)}
    {@const f=part(clock-k)}
    {@const loading=part(f,0,.38)}
    {@const cooked=ease(f,.34,.585)}
    {@const scoop=ease(f,.56,.67)}
    {@const travel=ease(f,.68,.88)}
    {@const settled=ease(f,.86,.956)}
    {@const lipY=62-(k===1?34*(1-ease(clock,.86,1)):0)}
    {#if loading<1}<g transform={tipPose(loading,110,lipY,43,67)} opacity={1-ease(loading,.82,1)}>{@render plate()}</g>{/if}
    {#if k===idx && phase>.45 && phase<.99}<g transform="translate({x+18*(1-gather)+16*release} {y+5-28*(1-gather)-20*release}) rotate({12*release}) scale(.89)" opacity={ease(phase,.46,.54)-ease(phase,.94,.99)}>{@render slotted()}</g>{/if}
      {#each (isNut?nuts:onionBatch) as s (s.i)}
        {@const localX=s.x*mix(mix(43,15,scoop),43,settled)}
        {@const localY=s.y*mix(mix(9,4,scoop),8,settled)}
        {@const sx=mix(106,234,travel)+localX}
        {@const sy=mix(113,131+k*12,travel)+localY-43*Math.sin(Math.PI*travel)}
        <g transform="{feedPose(loading,110,lipY,43,s.x,s.y,s.i/5,sx,sy)} rotate({s.angle*.67}) scale({isNut?.81:.91} {isNut?.70:.88})">
          {#if isNut}{@render cashew(cooked)}{:else}{@render strip(s.i,.83*cooked)}{/if}
        </g>
      {/each}
    {#if k===idx && phase>.24 && phase<.70}{@render bubbles(p,107,115,43,8,ease(phase,.24,.37)-ease(phase,.60,.70))}{/if}
    {#if k===idx && carry>0 && carry<.54}
      {#each [-9,6] as dx,i (dx)}{@const drip=(phase*23+i*.45)%1}<ellipse cx={x+dx} cy={y+9+22*drip} rx="1.5" ry="2.3" fill="#edc878" stroke="none" opacity={1-drip}/>{/each}
    {/if}
  {/each}
{/snippet}
{#snippet soak()}
  {#if p<.58}<RinseRice step={11} progress={part(p,0,.42)}/>
  {:else}
    {@const carry=ease(p,.58,.71)}
    {@const tilt=ease(p,.69,.76)}
    {@const pour=part(p,.71,.96)}
    {@const gone=ease(p,.93,1)}
    {@const angle=-.67*tilt}
    {@const lipX=mix(166.4,109,carry)+48*gone}
    {@const lipY=mix(129,72,carry)-12*Math.sin(Math.PI*carry)-16*gone}
    {@const sy=111-14*gone}
    <!-- Preserve the sink from the rinse scene; tip the very same soaking bowl back over it. -->
    <svg x="0" y="0" width="157" height="200" overflow="hidden"><RinseRice step={11} progress={1}/></svg>
    <g transform="translate({mix(-100,84,carry)} {sy}) scale(.83)">{@render sieve()}</g>
    {#if gone<1}<g transform="translate({lipX} {lipY}) rotate({angle*180/Math.PI}) scale(.91 .88) translate(71 0)" opacity={1-gone}>
      {@render bowl()}<ellipse cx={-55*ease(pour,.21,.76)} rx={62*(1-ease(pour,.21,.76))} ry={13*(1-ease(pour,.21,.76))} fill="#9dc6cb" stroke="#7aa6a6" stroke-width="1.2"/>
    </g>{/if}
    {@render stream(lipX,lipY,86,sy,'#b3d2cb',4.5,ease(pour,.20,.31)-ease(pour,.66,.80))}
    {#each grains as s (s.i)}
      {@const release=.22+.34*s.i/85}
      {@const slide=1-ease(pour,release-.16,release)}
      {@const fall=part(pour,release,release+.19)}
      {@const dx=(64.6+49*s.x)*slide}
      {@const dy=8*s.y*slide}
      <g transform="translate({mix(lipX+dx*Math.cos(angle)-dy*Math.sin(angle),84+40*s.x,fall)} {mix(lipY+dx*Math.sin(angle)+dy*Math.cos(angle),sy+5.9*s.y,fall*fall)}) rotate({s.angle}) scale(.79)">{@render longGrain(s.i,.35*ease(p,.42,.59),0)}</g>
    {/each}
    {#each [-17,-6,9,20] as dx,i (dx)}{@const drip=(p*20+i*.23)%1}<ellipse cx={84+dx} cy={sy+30+(164-sy-30)*drip} rx="1.6" ry="2.4" fill={water} stroke="none" opacity={(ease(pour,.22,.38)-ease(p,.96,1))*(1-.5*drip)}/>{/each}
  {/if}
  {#if p>.40}<g opacity={ease(p,.40,.45)-ease(p,.59,.65)}>{@render clock(238,69,'20 min',part(p,.43,.58))}</g>{/if}
{/snippet}
{#snippet milk()}
  {@const add=part(p,.02,.40)}
  {@const turn=part(p,.43,.90)}
  {@const dye=ease(p,.39,.86)}
  {@const angle=turn*4*Math.PI}
  {@const contact=ease(p,.38,.48)-ease(p,.87,.96)}
  <g transform="translate(155 127) scale(1.18)">{@render bowl()}<ellipse rx="64" ry="14" fill="#fff4dc" stroke="none"/><ellipse rx="64" ry="14" fill="#f1c160" opacity={dye} stroke="none"/>
    <path d="M-44 -4q11 -3 28 -4m25 16q17 1 32 -3" fill="none" stroke="#fff1bb"/>
  </g>
  {#if add<1}<g transform="translate(164 75) rotate({-42*ease(add,.06,.36)}) scale(.87)" opacity={1-ease(add,.77,1)}>{@render spoon()}</g>{/if}
  {#each threads as s (s.i)}
    {@const f=part(add,.22+.018*s.i,.55+.018*s.i)}
    <g transform="translate({mix(164+7*s.x,154+47*s.x+6*Math.sin(angle)*s.y,f)} {mix(74+3*s.y,126+8*s.y,f*f)})" opacity={1-.70*dye}>{@render saffron(s.i)}</g>
  {/each}
  {#if contact>0}<g transform="translate({155+39*Math.sin(angle)} {127+7*Math.cos(angle)-21*(1-contact)}) rotate({15-15*Math.sin(angle)}) scale(.85)" opacity={contact}>{@render spoon()}</g>{/if}
  <g transform="translate(155 110)">{@render steam(p,.37)}</g>
{/snippet}
{#if step===1}{@render grind()}{:else if step===3 || step===4}{@render frying(step===4)}{:else if step===5}{@render soak()}{:else if step===17}{@render milk()}{/if}
