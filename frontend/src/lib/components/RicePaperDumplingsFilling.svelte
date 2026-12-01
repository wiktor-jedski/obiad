<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { cloth, plate } from './PierogiFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { cabbage, ingredient, pile, spoonful } from './RicePaperDumplingsFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const kinds=[0,1,2,3,4,5,6];
  const counts=[26,19,12,15,12,25,17];
  const clusters=kinds.map(k=>sites(counts[k]));
  const sources=[[49,64],[94,57],[134,65],[173,58],[214,66],[261,59],[277,77]];
  const dest=[[-49,-5],[-25,3],[-13,-11],[13,-11],[41,-9],[18,0],[52,4]];
  const specks=sites(27);
</script>

{#if step===10}
  {@const close=ease(p,.12,.43)-ease(p,.83,.98)}
  {@const lift=ease(p,.25,.43)}
  {@const tight=ease(p,.43,.70)}
  {@const twist=Math.sin(3*Math.PI*part(p,.40,.77))*close}
  {@const draining=ease(p,.44,.77)}
  {@const y=104-27*lift}
  <g transform="translate(161 142) scale(1.05 .83)">{@render bowl()}{#if draining>0}<ellipse rx={57*Math.sqrt(draining)} ry={11*draining} fill="#c4d29e" stroke="#92a474" stroke-width="1"/><path d="M-24 0q12 -4 23 -1m10 3 12 -1" stroke="#e8edc8" stroke-width="1.7" fill="none" opacity={draining}/>{/if}</g>
  {#each specks as s (s.i)}
    {@const d=part(p,.45+s.i*.0095,.53+s.i*.0095)}
    {#if d>0 && d<1}<path transform="translate({161+s.x*10} {mix(y+17,142,d*d)})" d="M0 -4q5 6 1 7 -5 1 -1 -7Z" fill="#d5deb7" stroke="#98aa83" stroke-width=".8"/>{/if}
  {/each}
  <g transform="translate(160 {y})">
    <g transform="scale({1.47-.95*close} {.9-.30*close})">{@render cloth()}</g>
    {#each pile as s (s.i)}<g transform="translate({s.x*(43-18*tight)*(1-.3*close)} {-3+s.y*(8-1.6*tight)-5*(1-s.x*s.x)}) rotate({s.angle})">{@render cabbage(s.i)}</g>{/each}
    {#if close>0}
      {#each [-1,1] as side (side)}<g transform="scale({side} 1)">
        <path d="M17 10 Q{45-8*close} 11 {66-21*close} {6-6*close} Q{78-18*close} {-3+twist*8} {94-14*close} {-5-10*close} L{86-13*close} {12+9*close+twist*6} Q{65-7*close} {4+twist*3} {46-5*close} 6 Q35 14 20 15Z" fill="#e2eadf" stroke="#819a91" stroke-width="1.45"/>
        <path d="M43 5q12 {-5+8*twist} 21 {-5+twist*10}l10 {-6*close} M53 6q9 {-1-8*twist} 20 {6+4*twist}" fill="none" stroke="#699998" stroke-width="2"/>
      </g>{/each}
      <g transform="translate(0 {14*(1-close)}) scale({1-.19*tight} {close*(1-.18*tight)})"><path d="M-45 3q7 -13 21 -20 16 -7 33 -3 25 3 36 22 -6 15 -31 17 -38 6 -59 -8Z" fill="#e9eee2" stroke="#8d9f91" stroke-width="1.7"/>
        <path d="M-40 5q24 {-21-5*twist} 46 -20m-37 27q24 -22 52 -26 M-15 17q16 -13 41 -21" fill="none" stroke="#73a2a0" stroke-width="3"/>
        <path d="M-34 9q20 -19 44 -24" fill="none" stroke="#9dbbb0" stroke-width="1.4"/>
      </g>
    {/if}
  </g>
{:else if step===11 || step===12}
  {@const batch=step===11?kinds.length*part(p,.035,.94):kinds.length}
  {@const fold=step===12?part(p,.49,.95):0}
  {@const motion=Math.sin(fold*5*Math.PI)*Math.sin(fold*Math.PI)}
  {@const unite=ease(fold,.04,.96)}
  <g transform="translate(160 133) scale(1.34 1.07)">{@render bowl()}</g>
  {#if step===11 && p<.99}<g transform="translate(160 {67-7*ease(p,.94,.99)}) scale(2.13 .98)" opacity={1-ease(p,.94,.99)}>{@render plate()}</g>{/if}
  {#if fold>0}<g transform="translate({159+9*motion} {127-4*Math.abs(motion)}) scale({3.85-.37*Math.abs(motion)} {1.8+.25*Math.abs(motion)})" opacity={ease(fold,0,.49)}>{@render spoonful()}</g>{/if}
  {#each kinds as k (k)}
    {@const scoop=part(batch,k,k+1)}
    {@const carry=ease(scoop,.14,.71)}
    {@const lift=Math.sin(Math.PI*carry)}
    {#if step===11 && scoop>0 && scoop<1}
      <g transform="translate({mix(sources[k][0],160+dest[k][0],carry)} {mix(sources[k][1],130+dest[k][1],carry)-15*lift+3}) scale({k>3?-1.15:1.15} .85) rotate({-27*ease(scoop,.69,.88)})" opacity={ease(scoop,0,.14)-ease(scoop,.80,1)}>{@render spoon()}</g>
    {/if}
    {#each clusters[k] as s (s.i)}
      {@const fall=ease(scoop,.69+s.i*.002,.87+s.i*.002)}
      {@const spread=k===5?26:k===0?19:13}
      {@const index=(s.i*37+k*13)%101}
      {@const a=index*2.4}
      {@const r=Math.sqrt((index+.5)/101)}
      {@const x=mix(sources[k][0],160+mix(dest[k][0],60*r*Math.cos(a),unite),carry)+s.x*mix(k===5?20:14,spread*(1-unite),fall)+motion*(10+14*s.y)}
      {@const y=mix(sources[k][1],130+mix(dest[k][1],13*r*Math.sin(a)-3*(1-r*r),unite),carry)+s.y*6*(1-unite)-15*lift-3*(carry-fall)-15*Math.max(0,motion*s.x)}
      <g transform="translate({x} {y}) rotate({s.angle+(k%2?70:-60)*motion}) scale({(k===5?1:.94)*(1-unite*(k===5?.45:.2))})" opacity={k===5?1-.87*unite:1}>{@render ingredient(k,s.i)}</g>
    {/each}
  {/each}
  {#if step===12}
    {#each [0,1,2,3] as measure (measure)}
      {@const dark=measure<2}
      {@const t=part(p,.014+measure*.079,.093+measure*.079)}
      {@const tx=137+(measure%2)*30+(dark?0:8)}
      {@const color=dark?'#54372a':'#d7ad58'}
      {@const fall=part(t,.32,.72)}
      {#if fall>0 && fold<.7}<ellipse cx={tx} cy={123+(measure%2)*5} rx={10*fall*(1+unite)} ry={2.7*fall} fill={color} opacity={.88*(1-part(fold,0,.7))} stroke="none"/>{/if}
      {#if p>=.014+measure*.079 && t<1}
        <g opacity={ease(t,0,.12)-ease(t,.86,1)} transform="translate({tx+3} {82-7*(1-ease(t,0,.17))}) rotate({-43*ease(t,.17,.48)}) scale(.89)">{@render spoon()}{#if fall<1}<ellipse cy="-1.5" rx={11*(1-fall)} ry={4*(1-fall)} fill={color} stroke="none"/>{/if}</g>
        {#if t>.31 && t<.80}{@const head=part(t,.31,.44)}{@const tail=part(t,.65,.8)}<path d="M{tx-3+3*tail} {85+38*tail}L{tx-3+3*head} {85+38*head}" stroke={color} stroke-width="2.6" fill="none"/>{/if}
      {/if}
    {/each}
    {@const pepper=part(p,.335,.485)}
    {#if pepper>0 && pepper<1}<g opacity={ease(pepper,0,.16)-ease(pepper,.83,1)}>{@render shaker(156,true,pepper)}</g>{/if}
    {#each specks as s (s.i)}{@const drop=part(pepper,.1+s.i*.017,.42+s.i*.017)}{#if drop>0}<circle cx={155+s.x*(6+46*drop)} cy={66+drop*drop*(58+s.y*9)} r="1.02" fill="#493c33" stroke="none" opacity={1-unite*.73}/>{/if}{/each}
  {/if}
{/if}
