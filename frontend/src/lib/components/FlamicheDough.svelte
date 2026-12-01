<svelte:options namespace="svg" />

<script lang="ts">
  import { bowl, ease, mix, part, sieve, spoon } from './ZucchiniKitchen.svelte';
  import { flour, plate } from './PierogiFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { butter } from './RadishPieFood.svelte';
  import { powderSpoon } from './FlamicheFood.svelte';
  import PierogiDough, { dough } from './PierogiDough.svelte';
  import EmpanadasDough from './EmpanadasDough.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const grains=sites(63), cheese=sites(26), pats=[-30,-9,10,31];
</script>

<!-- The Wellington processor's jug detaches from its motor to pour the crumbs. -->
{#snippet jug()}
  <path d="M50 -31 Q77 -35 74 -8 Q72 4 54 3 L54 -3 Q66 -4 66 -16 Q66 -23 53 -23Z" fill="#a3b8b8" />
  <path d="M-58 -40 L-50 17 Q0 32 51 18 L57 -40Z" fill="#d5e4dd" fill-opacity=".86" stroke="#879d9c" />
  <ellipse cy="-40" rx="57" ry="8.5" fill="#edf2df" stroke="#91a6a2" stroke-width="1.5" />
  <path d="M-2 2 Q14 8 34 0 Q22 14 5 11 L0 11 Q-22 18 -35 8 Q-14 7 -2 2Z" fill="#a1b1b2" stroke="#596f70" stroke-width="1.3" />
  <path d="M-5 -14 Q-1 -18 5 -14 L6 8 Q0 11 -6 8Z" fill="#d2d7cc" />
{/snippet}
{#snippet motor(pulse:number)}
  <path d="M-59 16 L53 16 63 48 Q18 61 -63 48Z" fill="#82999a" /><rect x="-47" y="32" width="21" height="8" rx="4" fill="#50686a" />
  <circle cx="35" cy="38" r="8" fill={Math.abs(pulse)>.35?'#d7a24f':'#c6cbbb'} />
{/snippet}
{#snippet lid(t:number)}
  <g transform="translate({94*(1-t)} {-52*(1-t)}) rotate({18*(1-t)})" opacity={Math.min(1,t*3)}>
    <rect x="-60" y="-46" width="120" height="11" rx="5" fill="#6f8887" /><path d="M-22 -46 l4 -19 h28 l3 19Z" fill="#bacac3" /><rect x="-19" y="-69" width="31" height="7" rx="2" fill="#788f8c" />
  </g>
{/snippet}
{#snippet grain(i:number)}
  <path d="m-2.6 .1 .9 -1.6 2 -.7 2.2 1.4 -.8 1.9 -2.6 .4Z" fill={['#f5db9d','#dabc83','#e5ce99'][i%3]} stroke="#baa06d" stroke-width=".55" />
{/snippet}
{#snippet bed(fine:number,level:number,shake=0)}
  {#if level>0}<g transform="scale({Math.sqrt(level)})">
    <path d="M-47 4 Q-36 -1 -26 -4 Q-13 -6 -7 -12 Q4 -18 17 -10 Q24 -8 28 -4 Q41 -4 48 4 Q36 12 0 12 Q-35 12 -47 4Z" fill={fine>.5?'#e1c48b':'#f6ead2'} stroke={fine>.5?'#b2996f':'#c6b59c'} stroke-width="1.35" />
    {#each grains as s (s.i)}
      <g transform="translate({43*s.x+shake*Math.sin(s.i)} {9*s.y-4*(1-s.x*s.x)-Math.abs(shake)*.4}) rotate({s.angle}) scale({.37+.66*fine})" opacity={.35+.65*fine}>{@render grain(s.i)}</g>
    {/each}
  </g>{/if}
{/snippet}
{#snippet chip(i:number)}
  <path d="m-3.3 -1.5 4.5 -.9 2.1 1.2 -.5 3 -5.7 -.1Z" fill={i%3?'#edb552':'#f6cf73'} stroke="#b68a44" stroke-width=".8" />
{/snippet}
{#snippet stirring(t:number,cx:number,cy:number,width=32)}
  {@const down=ease(t,0,.1)-ease(t,.88,1)}
  {#if down>0}<g opacity={Math.min(1,3*down)}><WoodenSpoon x={cx+width*Math.cos(t*14)*down+19*(1-down)} y={cy+5*Math.sin(t*14)-39*(1-down)} angle={26+13*Math.cos(t*14)} /></g>{/if}
{/snippet}
{#if step===1}
  {@const sift=ease(p,.16,.82)}
  {@const wave=Math.sin(p*53)*(ease(p,.12,.19)-ease(p,.76,.85))}
  {@const out=ease(p,.84,.97)}
  <g transform="translate(161 122)">{@render motor(0)}{@render jug()}<g transform="translate(0 11)">{@render bed(0,sift)}</g></g>
  {#if out<1}<g transform="translate({158+7*wave+50*out} {39-7*out}) rotate({3.6*wave}) scale(.72)" opacity={1-out}>
    {@render sieve()}<g transform="scale(.93 .53)">{@render bed(0,1-sift)}</g>
  </g>{/if}
  {#if p<.24}{@render powderSpoon(part(p,0,.24),158,37,'#fffaf0',true)}{/if}
  {#if sift>0 && sift<1}{#each grains as s (s.i)}
    {@const d=(p*4+s.i*.124)%1}
    <ellipse cx={159+s.x*(18+22*d)+wave*4} cy={64+66*d} rx="1.25" ry="1.65" fill="#ede1c5" stroke="#c2b49a" stroke-width=".4" opacity={Math.min(1,sift*8,(1-sift)*10)} />
  {/each}{/if}
{:else if step===2}
  {@const close=ease(p,.32,.49)}
  {@const pulse=Math.sin(part(p,.49,.89)*Math.PI*8)}
  {@const fine=ease(p,.50,.89)}
  {@const out=ease(p,.26,.38)}
  {#if out<1}<g transform="translate({81-90*out} {54-13*out}) rotate(9) scale(.57)" opacity={1-out}>{@render plate()}</g>{/if}
  <g transform="translate({161+1.3*pulse} 122)">
    {@render motor(pulse)}{@render jug()}<g transform="translate(0 10)">{@render bed(fine,1,2.4*pulse)}</g>
    {#each pats as dx,i (dx)}
      {@const fall=ease(p,.035+.036*i,.175+.036*i)}
      {#if fine<1}<g transform="translate({mix(-103+i*15,dx,fall)+pulse*(i-1)*2} {mix(-72+(i%2)*2,4+(i%2)*5,fall*fall)-10*Math.sin(fall*Math.PI)}) rotate({i*11+19*pulse}) scale({.65*(1-fine)})">
        {#if i<2}{@render butter()}{:else}<path d="M-15 -4 Q-13 -8 -7 -8 L11 -8 Q16 -7 16 -3 L14 5 L-10 8 Q-15 6 -15 -4Z" fill="#ede9de" stroke="#b3aaa0" /><path d="M-13 -4 L-3 0 14 -4 M-3 0 l-1 6" fill="none" stroke="#fffdf5" />{/if}
      </g>{/if}
    {/each}
    {#if close>0}{@render lid(close)}{/if}
  </g>
{:else if step===3}
  {@const tip=ease(p,.035,.23)}
  {@const dump=ease(p,.20,.43)}
  {@const away=ease(p,.42,.55)}
  {@const add=part(p,.50,.77)}
  {@const stir=part(p,.67,.98)}
  <g transform="translate(161 130)">{@render bowl()}<g transform="translate(0 -3) scale(1.11 .91)">{@render bed(1,dump)}</g></g>
  {#if away<1}<g transform="translate({mix(109,139,tip)-85*away} {mix(67,83,tip)-40*away}) rotate({67*tip}) scale(.66) translate(-57 40)" opacity={1-away}>
    {@render jug()}<g transform="translate({22*dump} {9-30*dump})">{@render bed(1,1-dump)}</g>
  </g>{/if}
  {#if dump>0 && dump<1}{#each grains as s (s.i)}
    {@const f=(p*5+s.i*.061)%1}
    <g transform="translate({138+18*f+8*s.x} {83+41*f*f+s.y*3}) scale(.73)" opacity={Math.min(1,dump*6,(1-dump)*5)}>{@render grain(s.i)}</g>
  {/each}{/if}
  {#if p>.45 && add<1}<g transform="translate({230+46*(1-ease(p,.45,.51))+49*ease(add,.82,1)} {62-24*ease(add,.82,1)}) rotate({-24*ease(add,0,.28)}) scale(.50)" opacity={ease(p,.45,.51)*(1-ease(add,.84,1))}>{@render plate()}</g>{/if}
  {#if p>.45}{#each cheese as s (s.i)}
    {@const fall=ease(add,.012*s.i,.38+.014*s.i)}
    {@const angle=stir*15}
    <g transform="translate({mix(230+s.x*22+46*(1-ease(p,.45,.51)),161+s.x*50+3*Math.sin(angle)*s.y,fall)} {mix(59+s.y*5,126+s.y*8,fall*fall)}) rotate({s.angle+fall*65})" opacity={ease(p,.45,.51)}>{@render chip(s.i)}</g>
  {/each}{/if}
  {@render stirring(stir,161,127)}
{:else if step===4}
  {@const gather=ease(p,.28,.92)}
  {@const stir=part(p,.14,.95)}
  <g transform="translate(161 130)">{@render bowl()}
    <g transform="translate(0 -3) scale(1.11 .91)">{@render bed(1,1-gather)}</g>
    {#each cheese as s (s.i)}<g transform="translate({s.x*50*(1-.5*gather)} {-4+s.y*8}) rotate({s.angle+65}) scale({1-gather})">{@render chip(s.i)}</g>{/each}
    {#if gather>0}<g transform="translate(0 -3) scale({.86*Math.sqrt(gather)} {.60*Math.sqrt(gather)})">{@render dough(1,.17*Math.sin(stir*14)**2)}</g>{/if}
  </g>
  {#each [0,.38] as start (start)}
    {@const t=part(p,start,start+.39)}
    {@const flow=ease(t,.20,.29)-ease(t,.58,.68)}
    {#if p>=start && t<1}<g opacity={1-ease(t,.76,1)}>
      <g transform="translate({131-66*ease(t,.72,.99)} {78-27*ease(t,.72,.99)}) rotate({-31*ease(t,.08,.28)}) scale(.77)">{@render spoon()}<ellipse rx={11*(1-ease(t,.25,.64))} ry={3.5*(1-ease(t,.25,.64))} fill="#abcfd6" stroke="none" /></g>
      {#if flow>0}<path d="M125 83 Q124 99 133 {84+42*ease(t,.20,.34)}" fill="none" stroke="#97c0c8" stroke-width={3.2*flow} />{/if}
    </g>{/if}
  {/each}
  {@render stirring(stir,165,125,24)}
{:else if step===5}
  <PierogiDough step={10} progress={p} />
  <clipPath id="{id}-dust"><path d="M40 77 H280 V169 H40Z M106 89 V158 H214 V89Z" clip-rule="evenodd" /></clipPath>
  <g clip-path="url(#{id}-dust)">{@render flour()}</g>
{:else if step===6}
  <EmpanadasDough step={14} progress={p} />
{/if}
