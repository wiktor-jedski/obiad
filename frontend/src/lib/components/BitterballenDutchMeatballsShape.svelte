<svelte:options namespace="svg" />
<script lang="ts">
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { tin } from './RadishPieFood.svelte';
  import { pan } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { ball, coatingDish, four, ragout } from './BitterballenDutchMeatballsFood.svelte';
  let {step,progress:p}: {step:number;progress:number}=$props();
  const id=$props.id();
  const holes=[[-43,-4],[7,-13],[-12,9],[42,5]];
  const run=$derived(4*part(p,.035,.94));
  const current=$derived(Math.min(3,Math.floor(run)));
  const f=$derived(run-current);
</script>

{#snippet container()}
  <g transform="scale(1 .72)">{@render tin()}</g>
{/snippet}
{#snippet lid()}
  <ellipse rx="100" ry="25" fill="#b4d2cb" stroke="#749792" stroke-width="2"/>
  <ellipse cy="-3" rx="99" ry="24" fill="#c6dfd6" stroke="#7f9d96" stroke-width="1.6"/>
  <ellipse cy="-3" rx="90" ry="19" fill="#d5e5d8" stroke="#a0bbb1" stroke-width="1.4"/>
  <path d="M-48 -13q13 -4 31 -5m-8 9 15 -2" fill="none" stroke="#f2f6e8" stroke-width="2.3"/>
{/snippet}

{#if step===10}
  {@const slide=ease(p,.115,.267)}
  {@const tip=ease(p,.02,.12)-ease(p,.27,.39)}
  {@const panOut=ease(p,.27,.39)}
  {@const spreading=ease(p,.31,.535)}
  {@const cover=ease(p,.54,.67)}
  {@const reframe=ease(p,.66,.80)}
  {@const store=ease(p,.795,.94)}
  {@const tx=mix(mix(163,84,reframe),217,store)}
  {@const ty=mix(mix(135,148,reframe),129,store)}
  {@const scale=mix(mix(.95,.74,reframe),.445,store)}
  {#if reframe>0}<g transform="translate({155*(1-reframe)} 0)" opacity={reframe}>{@render fridge()}</g>{/if}
  <g transform="translate({tx} {ty}) scale({scale})">
    {@render container()}
    {#if slide>0}<g transform="translate({-21*(1-spreading)} {-5+4*spreading}) scale({(.50+.64*spreading)*slide} {(1.38-.12*spreading)*slide})">{@render ragout(1,1)}</g>{/if}
    {#if spreading>0}<path d="M-53 4q16 -5 33 -3t28 1m11 5q12 1 28 -3" fill="none" stroke="#8f694c" stroke-width="1.6" opacity={spreading}/>{/if}
    {#if cover>0}<g transform="translate({15*(1-cover)} {-58*(1-cover)-5}) rotate({-12*(1-cover)})" opacity={Math.min(1,cover*5)}>{@render lid()}</g>{/if}
  </g>
  {#if panOut<1}
    <g transform="translate({141-145*panOut} {80-27*panOut}) rotate({34*tip}) scale(.67) translate(-243 -113)">
      {@render pan(160,113,'#756d60')}
      {#if slide<1}<g transform="translate({160+53*tip} 113) scale({.94*(1-slide)} {1-slide})">{@render ragout(1,1)}</g>{/if}
    </g>
    {#if slide>0 && slide<1}<g transform="translate({mix(141,144,slide)} {mix(80,128,slide*slide)}) rotate({50*(1-slide)}) scale({.34*Math.sin(Math.PI*slide)} {.84*Math.sin(Math.PI*slide)})">{@render ragout(1,1)}</g>{/if}
  {/if}
  {#if p>.265 && p<.55}
    {@const sweep=spreading*2*Math.PI}
    {@const engage=ease(p,.265,.32)-ease(p,.51,.55)}
    <g transform="translate({155-45*Math.cos(sweep)} {129+8*Math.sin(sweep)-28*(1-engage)}) rotate({10*Math.sin(sweep)}) scale(.88)" opacity={engage}>{@render spatula()}</g>
  {/if}
  {#if store>.88}
    {@const hours=ease(p,.92,1)}
    <g transform="translate(81 81)" opacity={ease(store,.88,1)}>
      <circle r="21" fill="#fff3da" stroke="#887455"/>
      {#each [0,30,60,90,120,150,180,210,240,270,300,330] as angle (angle)}
        <path d="M0 -16v2" transform="rotate({angle})" stroke="#877659"/>
      {/each}
      <path d="M0 0v-10" transform="rotate({-30+125*hours})" stroke="#63523e" stroke-width="3"/>
      <path d="M0 0v-14" transform="rotate({1500*hours})" stroke="#63523e"/>
    </g>
  {/if}
{:else if step===12}
  {@const hx=73+holes[current][0]*.63}
  {@const hy=132+holes[current][1]*.72}
  {@const scoop=ease(f,.11,.22)}
  {@const lift=ease(f,.20,.42)}
  {@const round=ease(f,.42,.71)}
  {@const carry=ease(f,.72,.90)}
  {@const leave=ease(f,.90,1)}
  {@const bx=mix(mix(hx,159,lift),244+four[current][0],carry)}
  {@const by=mix(mix(hy-4,86,lift),130+four[current][1],carry)-10*Math.sin(Math.PI*lift)-8*Math.sin(Math.PI*carry)}
  <g transform="translate(73 133) scale(.64 .76)">
    {@render container()}
    <g transform="scale(1.12 1.22)">{@render ragout(1,1)}</g>
    {#each holes as h,i (h)}
      {@const taken=ease(run-i,.11,.27)}
      {#if taken>0}<g transform="translate({h[0]} {h[1]}) scale({taken})"><path d="M-14 3 Q-12 -6 1 -6 Q13 -6 13 0 Q11 6 -.5 7 Q-11 8 -14 3Z" fill="#95806d" stroke="#877561" stroke-width="1.2"/><path d="M-9 4q6 3 14 0" fill="none" stroke="#ccac83"/></g>{/if}
    {/each}
  </g>
  <g transform="translate(242 143) scale(.79 .93)">{@render plate()}</g>
  {#each four as pos,i (pos)}
    {#if i<current}<g transform="translate({244+pos[0]} {130+pos[1]})">{@render ball(0,0,i)}</g>{/if}
  {/each}
  <g transform="translate({bx+25*leave} {by+6-29*(1-ease(f,0,.12))-19*leave}) rotate({-13-24*round+5*carry}) scale(.94)" opacity={1-leave}>{@render spoon()}</g>
  {#if scoop>0}<g transform="translate({bx} {by}) rotate({-160*round}) scale({scoop*(1.34-.34*round)} {scoop*(.69+.31*round)})">{@render ball(0,0,current)}</g>{/if}
  {#if f>.29 && f<.78}
    {@const guide=ease(f,.29,.43)-ease(f,.70,.78)}
    <g transform="translate({bx-4-16*(1-guide)+5*Math.sin(2*Math.PI*round)} {by-7-31*(1-guide)+3*Math.sin(2*Math.PI*round)}) scale(-.87 .87) rotate({35-18*Math.sin(Math.PI*round)})" opacity={guide}>{@render spoon()}</g>
  {/if}
{:else if step>=13 && step<=15}
  {@const stage=step-12}
  {@const approach=ease(f,.075,.32)}
  {@const roll=ease(f,.32,.64)}
  {@const up=ease(f,.64,.73)}
  {@const carry=ease(f,.70,.91)}
  {@const release=ease(f,.91,1)}
  {@const egg=stage===2}
  {@const dip=egg?ease(f,.32,.46)-ease(f,.55,.69):0}
  {@const dx=mix(mix(52+four[current][0],egg?160:139,approach)+(egg?0:42*roll),264+four[current][0],carry)}
  {@const dy=mix(mix(125+four[current][1],129,approach)-28*Math.sin(Math.PI*approach)+2*Math.sin(Math.PI*roll)+19*dip-13*up,125+four[current][1],carry)-18*Math.sin(Math.PI*carry)}
  <g transform="translate(53 137) scale(.56 .86)">{@render plate()}</g>
  <g transform="translate(160 135) scale(.92 1)">{@render coatingDish(stage)}</g>
  <g transform="translate(265 137) scale(.56 .86)">{@render plate()}</g>
  {#each four as pos,i (pos)}
    {#if i!==current}<g transform="translate({(i>current?52:264)+pos[0]} {125+pos[1]}) scale(.84)">{@render ball(i>current?stage-1:stage,0,i)}</g>{/if}
  {/each}
  {#if egg}<clipPath id="{id}-egg-surface"><path d="M0 0H320V200H215V136Q160 133 105 136V200H0Z"/></clipPath>{/if}
  <g clip-path={egg?`url(#${id}-egg-surface)`:undefined}>
  <g transform="translate({dx} {dy}) scale(.84)">
    <g transform="rotate({190*roll})">{@render ball(stage-1,0,current)}</g>
    {#if roll>0}<clipPath id="{id}-coat"><rect x="-16" y={15-30*roll} width="32" height={30*roll}/></clipPath>
      <g clip-path="url(#{id}-coat)"><g transform="rotate({190*roll})">{@render ball(stage,0,current)}</g></g>
    {/if}
  </g>
    <g transform="translate({dx+18*release} {dy-3-24*(1-ease(f,0,.08)+release)}) rotate({-12-42*carry+14*Math.sin(Math.PI*roll)}) scale(.84)" opacity={1-release}>{@render tongs(.30+.60*(1-ease(f,0,.08)+release))}</g>
  </g>
  {#if approach>.87 && up<1}
    {@const touch=ease(approach,.87,1)*(1-up)}
    <path d="M{dx-11} 136 q9 {-4*touch} 21 -1" stroke={stage===1?'#e4d8bb':stage===2?'#f1cb73':'#c6a073'} fill="none" stroke-width={3.5*touch}/>
  {/if}
  {#if stage===2 && up>0 && carry<.36}
    {@const drop=part(f,.66,.78)}
    <ellipse cx={dx-3} cy={mix(dy+10,135,drop)} rx={1.6*(1-drop)} ry={3.1*(1-drop)} fill="#ddad4d" stroke="none"/>
  {/if}
{:else if step===16}
  {@const store=ease(p,.13,.78)}
  {@render fridge()}
  <g transform="translate({mix(77,216,store)} {mix(147,131,store)-10*Math.sin(Math.PI*store)}) scale({mix(.86,.50,store)})">
    {@render plate()}
    {#each four as pos,i (pos)}<g transform="translate({pos[0]*1.62} {pos[1]*.98-9})">{@render ball(3,0,i)}</g>{/each}
  </g>
{/if}
