<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { butter } from './RadishPieFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { lid } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { greens, ring, leekBed, powderSpoon } from './FlamicheFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bands=Array.from({length:15},(_,j)=>j);
  const width=7.6;
  const startX=137;
  const y=122;
</script>

{#snippet stalk()}
  <path d="M0 -10.2 Q24 -12.4 54 -10.8 Q74 -10.1 90 -11.3 L113.4 -13 Q116 -4 114 10.6 L90 9.7 Q68 8.6 45 10 Q22 12.3 0 11Z" fill="url(#{id}-stem)" stroke="#7f946c" stroke-width="1.45" />
  <path d="M38 -7 Q73 -5 85 -7 L113 -11 L112 -6 Q92 -3 77 -3 Q59 -4 38 -7Z" fill="#b7cd9a" stroke="none" />
  <path d="M58 6 Q80 5 113 1 L114 10 L87 9 Q74 8 58 8Z" fill="#81a876" stroke="none" />
  <path d="M5 -6 Q29 -9 48 -7 M9 7 Q35 5 56 6 M73 0 Q91 .2 112 -4" fill="none" stroke="#e8edc7" stroke-width="1.2" />
{/snippet}
{#snippet crossSection(j:number,wide:number)}
  <g transform="scale({wide} 1)" stroke-width="1.1">
    <ellipse rx="4.6" ry={10+(j>10?1:0)} fill={j>9?'#c5d6a0':'#e9ebc6'} stroke="#799368" />
    <ellipse rx="3.15" ry="7.6" fill="none" stroke="#9db47c" />
    <ellipse rx="1.55" ry="4.8" fill={j>9?'#9cb97f':'#e1e4ae'} stroke="#a5b784" stroke-width=".8" />
  </g>
{/snippet}

{#if step===10}
  {@const clock=part(p,.035,.94)*14}
  {@const k=Math.min(13,Math.floor(clock))}
  {@const f=clock-k}
  {@const cuts=k+Number(f>=.44)}
  {@const done=cuts===14?15:cuts}
  {@const down=ease(f,.04,.44)-ease(f,.55,.79)}
  <defs>
    <linearGradient id="{id}-stem"><stop stop-color="#f3efd5"/><stop offset=".40" stop-color="#e4e9be"/><stop offset=".70" stop-color="#c4d6a5"/><stop offset="1" stop-color="#82a977"/></linearGradient>
    <g id="{id}-stalk">{@render stalk()}</g>
    <clipPath id="{id}-left"><rect x={done*width} y="-18" width={Math.max(0,116-done*width)} height="36" /></clipPath>
  </defs>
  {@render board()}
  {#if done<15}<g transform="translate({startX} {y})">
    <g clip-path="url(#{id}-left)"><use href="#{id}-stalk" /></g>
    <g transform="translate({done*width} 0)">{@render crossSection(done,.55)}</g>
  </g>{/if}
  {#each bands as j (j)}
    {#if j<done}
      {@const free=ease(clock,Math.min(j,13)+.44,Math.min(j,13)+.92)}
      {@const x=mix(startX+(j+.5)*width,48+13.2*j,free)}
      <g transform="translate({x} {y+free*(2+3*(j%2))}) rotate({(-9+j%3*6)*free})">
        <clipPath id="{id}-slice{j}"><rect x={j*width} y="-14" width={width+.08} height="29" /></clipPath>
        <g transform="translate({-(j+.5)*width} 0)" clip-path="url(#{id}-slice{j})"><use href="#{id}-stalk" /></g>
        <g transform="translate({-width/2+2.6*free} 0)">{@render crossSection(j,.55+.48*free)}</g>
      </g>
    {/if}
  {/each}
  {#if p<.99}<g opacity={1-ease(p,.94,.99)}><ChefKnife transform="translate({startX+width*(k+1+ease(f,.79,1)*Number(k<13))} {y-23+35*down-15*ease(p,.94,.99)}) rotate(-106) scale(.71) translate(48 22)" /></g>{/if}
{:else if step===11}
  {@const drop=ease(p,.025,.22)}
  {@const melt=ease(p,.24,.92)}
  {@render burner(151,168,.38)}
  <g transform="translate(151 108)">{@render saucepan(id, .88*melt,'#e6bf59')}
    {#each [-12,11] as dx,i (dx)}
      {#if melt<1}<g transform="translate({dx} {mix(-46-i*8,1+i*3,drop*drop)}) scale({.96*(1-melt)} {(.96-.3*melt)*(1-melt)})">{@render butter()}</g>{/if}
    {/each}
    <g opacity={melt} stroke="#f9e3a1" fill="none" stroke-width="1.9"><path d="M-36 1 q13 -6 21 -4 M18 6 l16 -3" /></g>
  </g>
{:else if step===12}
  {@const add=part(p,.04,.44)}
  {@const done=ease(p,.68,.94)}
  {@const cover=ease(p,.53,.70)}
  {@const out=ease(p,.35,.47)}
  {@render burner(151,168,.38)}
  <g transform="translate(151 108)">{@render saucepan(id,.88,'#e6bf59')}</g>
  {#if out<1}<g transform="translate({86-50*out} {57-34*out}) rotate({21*ease(add,0,.24)}) scale(.67)" opacity={1-out}>{@render plate()}</g>{/if}
  {#each greens as s (s.i)}
    {@const fall=ease(add,.015*s.i,.38+.015*s.i)}
    <g transform="translate({mix(86+33*s.x,151+s.x*50,fall)} {mix(53+s.y*7+s.x*9,108+s.y*11-3-7*(1-done)*(1-s.x*s.x),fall*fall)}) rotate({s.angle*.46}) scale(.86)">{@render ring(s.i,done)}</g>
  {/each}
  {#if p>.31 && p<.58}{@render powderSpoon(part(p,.31,.58),158,104,'#fffaf0')}{/if}
  {#if cover>0}<g transform="translate({151+39*(1-cover)} {108-92*(1-cover)}) rotate({11*(1-cover)}) scale(.66 .86)" opacity={Math.min(1,cover*5)}>{@render lid()}</g>{/if}
  {#if p>.69}<g opacity={ease(p,.69,.79)}>{@render clock(67,51,'10 min',part(p,.71,.96))}</g><g opacity={.70*done}>{@render steam(111,91,p)}</g>{/if}
{:else if step===13}
  {@const lift=ease(p,.04,.23)}
  {@const turn=part(p,.28,.84)}
  {@const dry=ease(p,.26,.92)}
  {@render burner(151,168,.38+.55*ease(p,.16,.29))}
  <g transform="translate(151 108)">
    {@render saucepan(id,1-dry,'#e4d285')}
    {#if dry>0}<ellipse rx="55" ry="12" fill="#d5b763" opacity={dry*.35} stroke="none" />{/if}
    {@render leekBed(1,1,turn*10)}
    {#if dry<1}<g opacity={1-dry} fill="none" stroke="#fff0c1" stroke-width="1.2">{#each [-41,-24,24,46] as x,i (x)}<ellipse cx={x} cy={4*Math.sin(i+p*9)} rx={2.2+1.4*Math.sin(i+p*14)} ry="1.7" />{/each}</g>{/if}
  </g>
  {#if lift<1}<g transform="translate({151+96*lift} {108-101*lift}) rotate({16*lift}) scale(.66 .86)" opacity={1-ease(lift,.75,1)}>{@render lid()}</g>{/if}
  <g opacity={lift*(1-.83*dry)}>{@render steam(139,91,p)}</g>
  {#if turn>0 && turn<1}
    {@const active=ease(turn,0,.1)-ease(turn,.41,.5)+ease(turn,.54,.64)-ease(turn,.90,1)}
    <g opacity={active}><WoodenSpoon x={151+32*Math.sin(turn*10)} y={106+4*Math.cos(turn*10)-28*(1-active)} angle={24+12*Math.sin(turn*10)} /></g>
  {/if}
  {#if lift>0}<g opacity={lift}>{@render clock(65,49,'2 min',dry)}</g>{/if}
{:else if step===14}
  {@const tip=ease(p,.045,.23)}
  {@const dump=part(p,.18,.51)}
  {@const spread=ease(p,.48,.78)}
  {@const out=ease(p,.48,.61)}
  <g transform="translate(172 133) scale(1.42)">{@render plate()}</g>
  {#if out<1}<g transform="translate({mix(128,144,tip)-76*out} {mix(72,81,tip)-47*out}) rotate({43*tip}) scale(-.66 .66) translate(60 0)" opacity={1-out}>
    {@render saucepan(id,0,'#d7c77f')}
    {#each greens as s (s.i)}{#if dump===0 || dump<.012*s.i}<g transform="translate({50*s.x} {11*s.y-3}) rotate({s.angle*.46}) scale(.86)">{@render ring(s.i,1)}</g>{/if}{/each}
  </g>{/if}
  {#each greens as s (s.i)}
    {@const at=.012*s.i}
    {@const fall=part(dump,at,at+.50)}
    {#if dump>0 && dump>=at}<g transform="translate({mix(144+5*s.x,172+(31+36*spread)*s.x,fall)} {mix(80,131+(7+6*spread)*s.y-4*(1-spread),fall*fall)}) rotate({s.angle*(.46+.28*spread)}) scale(.86)">{@render ring(s.i,1)}</g>{/if}
  {/each}
  {#if p>.46 && p<.83}
    {@const t=part(p,.46,.83)}
    {@const down=ease(t,0,.14)-ease(t,.86,1)}
    <g opacity={Math.min(1,down*3)}><WoodenSpoon x={170+Math.sin(t*12)*(20+32*spread)} y={131+5*Math.cos(t*12)-30*(1-down)} angle={28+8*Math.sin(t*12)} /></g>
  {/if}
  {#if p>.2 && p<.96}<g opacity={(ease(p,.20,.42)-ease(p,.71,.96))*.9}>{@render steam(166,109,p)}</g>{/if}
{/if}
