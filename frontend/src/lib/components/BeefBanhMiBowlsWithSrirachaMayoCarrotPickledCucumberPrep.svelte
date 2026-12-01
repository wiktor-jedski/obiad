<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import CarrotPrep from './CarrotPancakesPrep.svelte';
  import Garlic from './MeatballsInTomatoSauceWithMozzarellaAlliums.svelte';
  import Cuts from './BeefBanhMiBowlsWithSrirachaMayoCarrotPickledCucumberCuts.svelte';
  import { cucumber,curls,flecks } from './BeefBanhMiBowlsWithSrirachaMayoCarrotPickledCucumberFood.svelte';
  import { basin,colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { shower,towel,whole } from './RatatouilleFood.svelte';
  import { board,bowl,part,mix,ease } from './ZucchiniKitchen.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { peeledOnion } from './OnionPrep.svelte';
  import { lime } from './ThaiSteamedFishFood.svelte';
  import { shreds } from './CurryRiceWithChickenFood.svelte';
  import { zest } from './ChilliPrawnLinguineFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const produce=[[-43,-5,-11],[13,-9,4],[12,4,8],[-46,7,-9],[45,3,7]];
  const notches=['M-6 -30Q-5 -23 -17 -16Q-32 -2 -17 13Q-9 19 -5 14Q-15 0 -7 -12Z','M-6 -30Q9 -28 18 -13Q26 2 17 10Q7 18 -4 15Q-16 0 -6 -15Z'];
</script>
{#if step===5}
  {@const sway=31*Math.sin(part(p,.06,.47)*Math.PI*2)}
  {@const running=ease(p,.02,.08)-ease(p,.43,.50)}
  {@const cloth=ease(p,.49,.61)-ease(p,.86,.98)}
  {@const dry=ease(p,.60,.86)}
  {@render basin()}
  <g transform="translate({155+sway} 121)">
    <g transform="scale(1.43 1.03)">{@render colander()}</g>
    {#each produce as a,i (a)}<g transform="translate({a[0]} {a[1]}) rotate({a[2]})">
      {#if i===0}<g transform="scale(.7) translate(-148 -115)" style="filter:sepia(.7) saturate(2) brightness(.77)">{@render peeledOnion()}</g>
      {:else if i===1}<g transform="scale(.75)">{@render cucumber()}</g>
      {:else if i===2}<g transform="scale(.58) translate(-67 0)">{@render carrot()}</g>
      {:else if i===3}<g transform="scale(.6)">{@render lime()}</g>
      {:else}<g transform="scale(.47)" style="filter:sepia(.25)">{@render whole('garlic')}</g>{/if}
      <g fill="#d5edeb" stroke="#77a7ad" stroke-width=".6" opacity={ease(p,.08,.28)*(1-dry)}><path d="M-7 -4q-5 5 -2 6q4 1 2 -6Z M4 0q-4 4 -1 5q3 -.3 1 -5Z"/></g>
    </g>{/each}
  </g>
  {@render shower(151,38,77,running)}
  {#if cloth>0}<g transform="translate({203-95*dry+50*(1-cloth)} {111-43*(1-cloth)+3*Math.sin(dry*Math.PI*4)}) rotate({6-11*dry}) scale(1.14 .84)" opacity={cloth}>{@render towel(dry)}</g>{/if}
{:else if step===6}
  {#if p<.285}
    {@const work=2*part(p,0,.275)}
    {@render board()}
    {#each [122,223] as x,i (x)}
      {@const f=part(work-i)}
      <g transform="translate({x} 130)">{@render whole('garlic')}
        {#each notches as shape,j (shape)}
          {@const away=ease(f,.06+.22*j,.60+.25*j)}
          <g transform="translate({(j?22:-18)*away} {-28*away}) rotate({(j?44:-34)*away}) scale(1 {1-.38*away})" opacity={1-ease(f,.84,1)}><path d={shape} fill={j?'#d9b8a4':'#c99882'} stroke="#9f7b66" stroke-width="1.4"/><path d={j?'M0 -23Q14 -9 12 4':'M-10 -15Q-22 -1 -14 10'} fill="none" stroke="#e9d2bd" stroke-width="1.6"/></g>
        {/each}
        {#if work>=i && work<i+1}<g opacity={1-ease(f,.84,1)}><ChefKnife transform="translate({-12+29*ease(f,0,.66)} {-4-31*ease(f,.18,.85)}) rotate(-39) scale(.53) translate(48 22)"/></g>{/if}
      </g>
    {/each}
  {:else}<Garlic step={7} progress={part(p,.285,.98)}/>{/if}
{:else if step===7 || step===12}
  {@const citrus=step===7}
  {@const entry=ease(p,.015,.11)}
  {@const strokes=4*part(p,.11,.80)}
  {@const n=Math.min(3,Math.floor(strokes))}
  {@const f=strokes-n}
  {@const down=ease(f,.01,.64)}
  {@const slide=down-ease(f,.67,.99)}
  {@const used=(n+down)/4}
  {@const exit=ease(p,.80,.97)}
  {@const edge=125-109*used}
  {@render board()}
  <g transform="translate({31*exit} {-28*exit})" opacity={1-exit}>
    <BoxGrater/>
    {#if citrus}
      <defs><pattern id="{id}-rasp" width="6.4" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(7)">
        <path d="M1 3q.2-2.3 2-2.1q1.5.2 1.4 2.2Z" fill="#687b7e" stroke="none"/>
        <path d="M1 3.4q1.4 1.1 3.4-.1" stroke="#f2f1e7" fill="none" stroke-width=".9"/>
      </pattern></defs>
      <path d="M154 45 209 49 194 150 127 141Z" fill="#bdcacc" stroke="none"/>
      <path d="M156 48 206 52 192 147 130 139Z" fill="url(#{id}-rasp)" stroke="none"/>
    {/if}
  </g>
  {#if citrus}
    <g transform="translate({mix(77,169-12*slide,entry)-77*exit} {mix(120,63+54*slide,entry)+59*exit}) rotate({-14+22*slide}) scale(.89)">{@render lime(used)}</g>
  {:else if used<1}
    <clipPath id="{id}-root"><rect x="16" y="-18" width={edge-16} height="38"/></clipPath>
    <g transform="translate({mix(72,174-13*slide-.83*edge,entry)} {mix(107,62+56*slide,entry)}) scale(.83)" clip-path="url(#{id}-root)">{@render carrot()}</g>
  {/if}
  <g transform="translate({161+(citrus?47:0)*exit} {152-4*exit}) scale(.86 .75)">{@render bowl()}</g>
  {#if citrus && strokes>.50}
    {@const pile=Math.sqrt(part(strokes,.50,3.98))}
    <g transform="translate({161+47*exit} {147-4*exit}) scale({pile})">
      <path d="M-21 1q2-4 9-4q4-5 10-3q9-2 12 1q9-1 12 4q-3 5-15 5q-17 2-28-3Z" fill="#c0cb70" stroke="#657f3f" stroke-width="1.2"/>
    </g>
  {/if}
  {#each citrus?flecks:curls as s (s.i)}
    {@const clocks=s.i/(citrus?15:32)*4}
    {@const release=Math.floor(clocks)+.10+.47*(clocks%1)}
    {@const fall=part(strokes,release,release+.40)}
    {#if fall>0}<g transform="translate({mix(169-10*(clocks%1),161+s.x*(citrus?20:39),fall)+(citrus?47:0)*exit} {mix(74+47*(clocks%1),149+6*s.y-4*(1-Math.abs(s.x)),fall*fall)-4*exit}) rotate({mix(65,s.angle,fall)}) scale({citrus?1:.85})">
      {#if citrus}{@render zest(s.i)}{:else}{@render shreds(s.i)}{/if}
    </g>{/if}
  {/each}
{:else if step>=8 && step<=10}<Cuts {step} progress={p}/>
{:else if step===11}<CarrotPrep step={3} progress={.789*p}/>{/if}
