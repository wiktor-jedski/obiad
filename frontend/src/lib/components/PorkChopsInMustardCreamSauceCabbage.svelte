<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import Skillet from './Skillet.svelte';
  import ButterScene from './RadishPiePan.svelte';
  import { burner, fat } from './CarbonaraFood.svelte';
  import { head, leaf } from './CabbageRollFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { plate } from './PierogiFood.svelte';
  import { ribbon, seasoning, shreds } from './PorkChopsInMustardCreamSauceFood.svelte';

  let {step, progress: t}: {step: number; progress: number} = $props();
  const id=$props.id();
  const cuts=Array.from({length:13},(_,i)=>i);
</script>

{#snippet savoy()}
  {@render head()}
  <!-- Fresh intact stalk at the base, rather than the hollow left in a cored head. -->
  <path d="M-17 5 Q-11 -1 0 -.5 Q11 -1 18 5 Q13 10 5 13 L3 18 Q-2 20 -7 17 L-7 12 Q-13 12 -17 5Z" fill="#d6dba9" stroke="#9baf79" stroke-width="1.7" />
  <path d="M-10 5 Q-6 7 -3 13 M8 4 Q3 9 2 14" stroke="#eff0c6" stroke-width="1.7" fill="none" />
{/snippet}
{#snippet damaged()}
  {@render leaf(0)}
  <path d="M-57 -26 q10 -5 16 1 l-4 8 -7 -1 -4 5 -8 -3Z M38 18 l11 -5 7 3 -8 8 -6 -2Z M11 -42 q10 -4 12 3 l-7 6 -4 -2Z" fill="#947044" stroke="#745c3e" stroke-width="1.5" />
  <path d="M-50 -19 l6 -2 m82 40 6 -2" fill="none" stroke="#c6a463" stroke-width="2" />
{/snippet}
{#snippet outerLeaves()}
  {@const time=part(t,.02,.94)*2}
  {@render board()}
  <g transform="translate(161 119) scale(.93 .84)">{@render savoy()}</g>
  {#each [-1,1] as side,i (side)}
    {@const move=ease(time-i,.20,.79)}
    {@const x=161+side*mix(26,102,move)}
    {@const y=119+25*move-22*Math.sin(Math.PI*move)}
    <g transform="translate({x} {y}) rotate({side*(25+61*move)}) scale({.48-.15*move} {.67-.14*move})">{@render damaged()}</g>
    {#if time>=i && time<i+1}
      {@const f=time-i}
      {@const grasp=ease(f,.04,.20)-ease(f,.8,.99)}
      <g transform="translate({x+side*6} {y-11-34*(1-grasp)}) scale(.65)" opacity={Math.min(1,grasp*4)}>{@render tongs(1-grasp)}</g>
    {/if}
  {/each}
{/snippet}

{#snippet shredHead()}
  {@const time=part(t,.04,.94)*12}
  {@const n=Math.min(11,Math.floor(time))}
  {@const f=time-n}
  {@const down=ease(f,.04,.51)-ease(f,.58,.84)}
  {@const done=Math.min(12,Math.floor(time+.49))}
  {@const blade=95+(1+n)*10}
  {@render board()}
  <defs><g id={id+'-savoy'}><g transform="translate(160 119) scale(.93 .84)">{@render savoy()}</g></g></defs>
  {#if done<12}
    <clipPath id={id+'-uncut'}><rect x={done===0?90:95+done*10} y="66" width="145" height="106" /></clipPath>
    <g clip-path={'url(#'+id+'-uncut)'}><use href={'#'+id+'-savoy'} /></g>
  {/if}
  {#each cuts as i (i)}
    {#if i<done || done===12}
      {@const cut=Math.min(i,11)}
      {@const release=ease(time-cut,.51,.92)}
      {@const left=i===0?90:95+i*10}
      {@const right=i===12?228:105+i*10}
      {@const centre=(left+right)/2}
      {@const x=mix(centre,47+18.4*i,release)}
      {@const height=Math.sqrt(1-((i-6)/7)**2)}
      {#if release<1}
        <clipPath id={id+'-piece'+i}><rect x={left} y="66" width={right-left} height="106" /></clipPath>
        <g transform="translate({x-centre} {release*4})" opacity={1-release}><g clip-path={'url(#'+id+'-piece'+i+')'}><use href={'#'+id+'-savoy'} /></g></g>
      {/if}
      <g opacity={release}>
        {#each [-1,0,1] as j (j)}
          <g transform="translate({x+j*5.5} {122+4*Math.sin(i)+j*4}) rotate({-77+2*Math.sin(i)+j*1.2}) scale({height*(1.55+.1*j)} .64)">{@render ribbon(i+1+j)}</g>
        {/each}
      </g>
    {/if}
  {/each}
  <ChefKnife transform="translate({blade+10*ease(f,.84,1)*Number(n<11)} {73+87*down}) rotate({-61-28*down}) scale(.54) translate(48 22)" />
{/snippet}

{#snippet greens(load: number, stir = 0, wilt = 0)}
  {@const release=ease(load,.015,.19)}
  {@const out=ease(load,.75,.98)}
  {@const a=release*25*Math.PI/180}
  {#if out<1}<g transform="translate({101-12*out} {63-9*out}) rotate({25*release}) scale(.62 .53) translate(-64 0)" opacity={1-out}>{@render plate()}</g>{/if}
  {#each shreds as s (s.i)}
    {@const at=.17+s.i*.009}
    {@const slide=ease(load,at-.14,at)}
    {@const fall=part(load,at,at+.18)}
    {@const lx=.62*(-63+45*s.x)*(1-slide)}
    {@const ly=.53*9*s.y*(1-slide)}
    {@const sx=101+lx*Math.cos(a)-ly*Math.sin(a)}
    {@const sy=63+lx*Math.sin(a)+ly*Math.cos(a)}
    {@const push=Math.sin(Math.PI*stir)*Math.sin(4*Math.PI*stir+s.i)}
    <g transform="translate({mix(sx,146+s.x*(76-7*wilt)+push*9,fall)} {mix(sy,119+s.y*(21-7*wilt)-4*(1-wilt)*(1-Math.abs(s.x))+push*3,fall*fall)}) rotate({s.angle*(1-.35*wilt)+8*push}) scale({mix(.65,.94,fall)})">{@render ribbon(s.i,wilt)}</g>
  {/each}
{/snippet}
{#snippet fry()}
  {@const stir=part(t,.4,.96)}
  {@const touch=ease(stir,0,.13)-ease(stir,.85,1)}
  {@render burner(146,177,.79)}<Skillet />{@render fat(1)}
  {@render greens(part(t,0,.5),stir,.3*ease(stir,.1,.9))}
  <g opacity={touch}><WoodenSpoon x={146+52*Math.sin(5*Math.PI*stir)*touch} y={119+11*Math.cos(5*Math.PI*stir)*touch-39*(1-touch)} angle={15+19*Math.sin(5*Math.PI*stir)} /></g>
  <g opacity={ease(t,.41,.53)}>{@render timer('1 min',stir)}</g>
{/snippet}
{#snippet covered(season: boolean)}
  {@const lifting=season ? ease(t,.015,.23) : 1-ease(t,.04,.30)}
  {@const wilt=season ? 1 : ease(t,.3,.94)}
  {@render burner(146,177,.36)}<Skillet />{@render fat(1)}
  {@render greens(1,0,.30+.7*wilt)}
  <g opacity={.35+.37*wilt}>{@render steam(150,91,t)}</g>
  <g transform="translate(0 {78*lifting})" opacity={1-ease(lifting,.58,.96)}>{@render cover(lifting,wilt)}</g>
  {#if season}
    {#if t>=.22}{@render seasoning(part(t,.22,.62),'salt',133,119,51)}{/if}
    {#if t>=.56}{@render seasoning(part(t,.56,.98),'pepper',168,120,51)}{/if}
  {:else}<g opacity={ease(t,.22,.34)}>{@render timer('~10 min',wilt)}</g>{/if}
{/snippet}

{#if step===15}{@render outerLeaves()}
{:else if step===16}{@render shredHead()}
{:else if step===17}<ButterScene step={11} progress={t} />
{:else if step===18}{@render fry()}
{:else if step===19 || step===20}{@render covered(step===20)}{/if}
