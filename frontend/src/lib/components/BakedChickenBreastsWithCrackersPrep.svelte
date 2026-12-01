<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import GarlicPress from './PaprikaCreamPorkStewPrep.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { coating } from './BakedChickenDrumsticksWithPotatoesFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { timer } from './PadThai.svelte';
  import { fillet, inBowl, marinadeBowl } from './BakedChickenBreastsWithCrackersFood.svelte';

  let { step, progress:p, id }: { step:number; progress:number; id:string } = $props();
  const onBoard=[[109,99],[212,99],[104,145],[216,145]];
  const droplets=[[-40,-7],[-26,-16],[-16,3],[2,-7],[14,9],[31,8]];
  const seasonings=['#b85c32','#554a3b','#597446','#869258'];
</script>

{#snippet trimOrPat()}
  {@const t=4*part(p,.035,.94)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@const contact=ease(f,.04,.48)}
  {@const exit=ease(f,.60,.94)}
  {@const travel=ease(f,.69,1)}
  {@const next=onBoard[Math.min(k+1,3)]}
  {@const x=mix(onBoard[k][0],next[0],travel)}
  {@const y=mix(onBoard[k][1],next[1],travel)}
  <g class="raw-board">{@render board()}</g>
  {#each onBoard as xy,i (xy)}
    <g transform="translate({xy[0]} {xy[1]}) scale(.69)">
      {#if step===1}
        {@const detached=ease(t-i,.48,.84)}
        <g transform="translate({-21*detached} {6*detached}) rotate({-17*detached} -56 0) translate(-155 -122)">
          <path d="M104 101 Q99 108 97 117 Q95 130 102 142 Q96 139 93 132 Q90 126 86 130 Q81 135 77 128 Q82 125 82 121 Q85 113 91 114 Q98 111 104 101Z" fill="#f2dbbf" stroke="#b99785" stroke-width="1.7"/>
          <path d="M84 125 q4 -9 12 -10" fill="none" stroke="#fff1dc" stroke-width="2"/>
        </g>
      {/if}
      {@render fillet(id)}
      {#if step===2}
        <g opacity={1-ease(t-i,.29,.49)}>
          {#each droplets as d (d)}<ellipse cx={d[0]} cy={d[1]} rx="3.5" ry="2.3" fill="#fdf0e8" stroke="#c59c94" stroke-width=".8"/>{/each}
        </g>
      {/if}
    </g>
  {/each}
  {#if step===1}
    <g class="raw-knife" opacity={1-ease(p,.94,.995)}><ChefKnife transform={`translate(${x-56*.69} ${y-25+42*contact-42*exit-16*ease(p,.94,.995)}) rotate(-88) scale(.48) translate(48 22)`}/></g>
  {:else}
    {@const pat=ease(f,.06,.30)-ease(f,.55,.88)}
    <g transform="translate({x} {y-38+36*pat-21*ease(p,.94,1)}) scale(.75 {1.06-.18*pat})" opacity={1-ease(p,.94,1)}>
      {@render towel(.26*Math.min(3.84,k+ease(f,.29,.49)))}
    </g>
  {/if}
{/snippet}

{#snippet peelAndPress()}
  {@const reframe=ease(p,.35,.485)}
  {@const t=2*part(p,.035,.33)}
  <g opacity={1-reframe}>{@render board()}</g>
  <clipPath id="{id}-press"><path d="M111 0H320V200H0V65H111Z"/></clipPath>
  <g opacity={reframe} clip-path={reframe<1?`url(#${id}-press)`:undefined}>
    <GarlicPress step={8} progress={part(p,.485,.975)}/>
  </g>
  <g transform="translate({mix(156,77,reframe)} {mix(120,55,reframe)}) scale({mix(2.85,1,reframe)}) translate(-77 -55)">
    {#each [0,1] as i (i)}
      {@const peel=ease(t-i,.12,.76)}
      {#if reframe<1}<g transform="translate({91-i*28} 55) rotate({i*28-14}) scale(.52)">
        {@render garlic()}
        {#each [-1,1] as side (side)}
          <g transform="translate({side*18*peel} {-12*peel}) rotate({side*58*peel})" opacity={1-reframe}>
            <path d={side===1?'M9 -26 Q18 -14 12 -2 Q7 9 -6 9 Q5 -3 9 -26Z':'M9 -26 Q3 -16 -7 -12 Q-20 -5 -14 4 Q-10 10 -6 9 Q6 -2 9 -26Z'} fill={side===1?'#dcc2a7':'#bd9b86'} stroke="#967c69" stroke-width="1.3"/>
          </g>
        {/each}
        {#if t>=i && t<i+.9}<ChefKnife transform={`translate(${8-9*peel} ${-21+15*peel}) rotate(-62) scale(.35) translate(48 22)`}/>{/if}
      </g>{/if}
    {/each}
  </g>
{/snippet}

{#snippet mixMarinade()}
  {@const frame=ease(p,0,.10)}
  {@const oilTime=.30*part(p,0,.235)}
  {@const oil=ease(oilTime,.047,.205)}
  {@const spice=4*part(p,.215,.69)}
  {@const stir=ease(p,.69,.955)}
  {@const a=stir*Math.PI*5}
  <g transform="translate({mix(145,160,frame)} {mix(140,122,frame)}) scale({mix(.97,1.14,frame)} {mix(.88,1.18,frame)})">
    {@render bowl()}
    {#if oil>0}<ellipse rx={63*Math.sqrt(oil)} ry={13.5*Math.sqrt(oil)} fill="#d5b55d" stroke="#cbad57"/>{/if}
    {#each [-7,7] as cx (cx)}<g transform="translate({cx+24*stir*Math.sin(a)} {-1+4*stir*Math.cos(a)}) scale(.88)" opacity={1-stir}>{@render garlicMash()}</g>{/each}
    {#if stir>0}<g opacity={stir}>{@render coating(63,13.5)}</g>{/if}
  </g>
  {@render oilBottle(oilTime)}
  {#each seasonings as color,i (color)}
    {@const local=spice-i}
    {#if local>0 && stir<1}<g transform="translate({stir*17*Math.sin(a)} {stir*3*Math.cos(a)})" opacity={1-stir}>
      {#if i===1}{@render seasoning(part(local),'pepper',148,122,10)}
      {:else}{@render powder(part(local),119+i*26,122-(i%2)*2,color,i>1)}{/if}
    </g>{/if}
  {/each}
  {#if p>.65 && p<.995}
    {@const down=ease(p,.65,.70)-ease(p,.95,.995)}
    <g opacity={Math.min(1,down*4)}><WoodenSpoon x={160+39*Math.sin(a)} y={122+7*Math.cos(a)-35*(1-down)} angle={33+11*Math.sin(a)}/></g>
  {/if}
{/snippet}

{#snippet coatAndChill()}
  {@const pour=ease(p,.095,.25)}
  {@const tilt=ease(p,.035,.105)-ease(p,.24,.31)}
  {@const away=ease(p,.25,.32)}
  {@const t=4*part(p,.24,.68)}
  {@const prep=ease(p,.65,.78)}
  {@const stow=ease(p,.79,.91)}
  {@const close=ease(p,.905,.99)}
  {@const bx=mix(mix(157,82,prep),217,stow)}
  {@const by=mix(mix(111,120,prep),117,stow)-10*Math.sin(Math.PI*stow)}
  {@const size=mix(mix(.98,.70,prep),.39,stow)}
  <clipPath id="{id}-cabinet"><path d="M150 0H281V59H276V199H150Z"/></clipPath>
  <g transform="translate({185*(1-prep)} 0)">
    <g clip-path={close>0?`url(#${id}-cabinet)`:undefined}>{@render fridge()}</g>
  </g>
  <g transform="translate({bx} {by}) scale({size})">
    {@render marinadeBowl(pour)}
    {#each inBowl as xy,i (xy)}
      {@const flip=ease(t-i,.14,.82)}
      {@const lift=Math.sin(flip*Math.PI)}
      <g transform="translate({xy[0]} {xy[1]-11*lift}) scale(.63 {.40*(1-.83*lift)})">
        {@render fillet(id,ease(flip,.23,.74))}
      </g>
      {#if t>i && t<i+1}
        {@const grip=ease(t-i,0,.15)-ease(t-i,.82,.99)}
        <g transform="translate({xy[0]-7} {xy[1]-11*lift-22*(1-grip)}) scale(.67)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>
      {/if}
    {/each}
    {#if p<.32}<g transform="translate({-24-9*away} {-53-86*away}) rotate({36*tilt}) scale(.62 .57) translate(-61 0)">
      {@render bowl()}{#if pour<1}<g transform="scale({Math.sqrt(1-pour)})">{@render coating(63,14)}</g>{/if}
    </g>{/if}
    {#if tilt>0 && pour<1 && p>.08}<path d="M-24 -53 Q-15 -39 -25 {-53+46*ease(p,.08,.105)}" fill="none" stroke="#c78e48" stroke-width={5.5*tilt}/>{/if}
    {#if prep>0}<g transform="translate(0 {-25*(1-prep)})" opacity={prep}>
      <path d="M-103 0 Q-95 -30 -54 -29 Q-6 -44 43 -30 Q89 -30 105 -2 Q90 24 6 24 Q-82 24 -103 0Z" fill="#d5eae2" fill-opacity=".34" stroke="#bdd9d7" stroke-width="2.5"/>
      <path d="M-81 -14 q20 -12 47 -14 m17 -2 14 -1 m52 8 25 14" fill="none" stroke="#eff6e8" stroke-width="3"/>
    </g>{/if}
  </g>
  {#if close>0}
    <!-- Swing the door shut from the right hinge, after the covered bowl clears it. -->
    <path d="M276 60 L{mix(310,158,close)} {72-12*close} V{184-11*close} L276 173Z" fill="#c9d8ce" stroke="#788f8d"/>
    <path d="M{mix(306,166,close)} {83-9*close} v16" stroke="#78928e" stroke-width="3.3"/>
  {/if}
  <g transform="translate(35 21)" opacity={ease(p,.89,.98)}>{@render timer('≥2 h',part(p,.90,.995))}</g>
{/snippet}

{#if step===1 || step===2}{@render trimOrPat()}
{:else if step===3}{@render peelAndPress()}
{:else if step===4}{@render mixMarinade()}
{:else if step===5}{@render coatAndChill()}{/if}

<style>
  .raw-board :global([fill='#dfb889']) { fill: #dfa198 }
  .raw-board :global([fill='#a6774e']) { fill: #a16360 }
  .raw-knife :global([fill='#87513a']) { fill: #963e38 }
</style>
