<svelte:options namespace="svg" />

<script lang="ts">
  import { burner, stream } from './CarbonaraFood.svelte';
  import { lid, bubbles, cupPour } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { bowl, spoon, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { sites, pourWater } from './MejadraKitchen.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { cap, vessel, surface, morsel, dx, dy, whites, krauts, mushrooms, spices } from './BigosFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const grains=sites(18);
  const caps=sites(8).sort((a,b)=>a.y-b.y);
  const id=$props.id();
</script>

{#snippet hydrateMushrooms(simmer:boolean)}
  {@const t=part(p,0,.46)}
  {@const level=simmer?1:ease(t,.20,.73)}
  {@const soaked=simmer?1:ease(p,.43,.95)}
  {@const heat=simmer?ease(p,.10,.53):0}
  {@const liquid=`hsl(${mix(181,34,soaked)} ${mix(24,33,soaked)}% ${mix(76,60,soaked)}%)`}
  {#if simmer}{@render burner(160,178,heat*.58)}{/if}
  <g transform="translate(160 115) scale(1.09)">
    {@render vessel('#9c886e')}
    <clipPath id="{id}-inside"><ellipse rx="60.6" ry="15.3" /></clipPath>
    <g clip-path="url(#{id}-inside)">
      {#if level>0}<ellipse rx={61*Math.sqrt(level)} ry={15.5*Math.sqrt(level)} fill={liquid} stroke="none" />{/if}
      {#each caps as s (s.i)}
        <g transform="translate({43*s.x} {6.6*s.y+.8*heat*Math.sin(p*23+s.i)}) rotate({s.angle-10}) scale({.47+.12*soaked} {.29+.095*soaked})">{@render cap()}</g>
      {/each}
      {#if level>0}
        <ellipse rx={61*Math.sqrt(level)} ry={15.5*Math.sqrt(level)} fill={liquid} opacity={.19*level} stroke="none" />
        <path d="M-50 2 q4 -2 9 -1 m12 8 q6 1 10 -.3 m39 -14 q5 -2 9 -1 m9 11 q6 .3 9 -1" fill="none" stroke="#ecddbe" stroke-width="1.4" opacity={level} />
      {/if}
      {#if simmer}{@render bubbles(p,0,0,50,9,.75*heat)}{/if}
    </g>
  </g>
  {#if !simmer && t<1}
    {@render pourWater(t,183,115)}
    <text x="202" y="39" text-anchor="middle" fill="#f3ecd9" stroke="none" font-family="system-ui,sans-serif" font-size="12" opacity={1-ease(t,0,.24)}>500 ml</text>
  {/if}
  {#if simmer}
    <g opacity={heat}>{@render steam(177,96,p)}{@render timer('≈30 min',part(p,.25,.98))}</g>
  {:else}
    <g transform="translate(23 4)" opacity={ease(p,.40,.55)}>
      {@render timer('',soaked)}
      <path d="M71 30 Q66 44 82 48 Q74 56 66 50 Q58 43 63 35Z" fill="#ead69d" stroke="#9d8b67" />
      <path d="m87 29 1.2 2.8 3 .9 -3 1 -1.2 2.5 -1.2 -2.5 -3 -1 3 -.9Z" fill="#efe4b6" stroke="none" />
    </g>
  {/if}
{/snippet}

{#snippet cookCabbage(white:boolean)}
  {@const t=part(p,.035,white?.42:.43)}
  {@const level=ease(t,.22,.80)}
  {@const salt=white?part(p,.40,.65):0}
  {@const heat=ease(p,white?.62:.49,.86)}
  {@const close=white?0:ease(p,.43,.58)}
  {@render burner(160,177,.58*heat)}
  <g transform="translate(160 119) scale(1.10)">
    {@render vessel()}
    <ellipse rx={60*Math.sqrt(level)} ry={15*Math.sqrt(level)} fill={white?'#d4d8b8':'#d6c9a6'} stroke="none" />
    {#each white?whites:krauts as s (s.key)}
      <g transform="translate({dx(s)+.8*heat*Math.sin(22*p+s.i)} {dy(s)-3.4*(1-level)}) rotate({s.angle*.72})">{@render morsel(s,heat)}</g>
    {/each}
    <ellipse rx={60*Math.sqrt(level)} ry={15*Math.sqrt(level)} fill={white?'#d4d8b8':'#d6c9a6'} opacity={.38*level} stroke="none" />
    {#if white && salt>0}
      {#each grains as s (s.i)}
        {@const drop=part(salt,.22+s.i*.018,.47+s.i*.018)}
        {#if drop>0 && heat<.65}<circle cx={mix(6+s.x*4,5+s.x*27,drop)} cy={mix(-46,7*s.y,drop*drop)} r="1.25" fill="#fff7de" stroke="#ac9f85" stroke-width=".45" opacity={1-ease(heat,.1,.65)} />{/if}
      {/each}
    {/if}
    <path d="M-48 1 q5 -2 12 -1 m13 8 q6 2 14 .3 m45 -11 8 .5" stroke="#efe8cc" fill="none" stroke-width="1.55" opacity={level} />
    {@render bubbles(p,0,0,51,9,heat*.74)}
  </g>
  {#if t<1}<g opacity={1-ease(t,.84,1)}>{@render cupPour(t,186,63,179,117,'#b4d7da',1,.87)}<g opacity={1-ease(t,.76,.98)}>{@render steam(200,45,p)}</g></g>{/if}
  {#if white && salt>0 && salt<1}<g transform="translate({166+62*ease(salt,.72,1)} {69-30*ease(salt,.72,1)}) rotate({30*ease(salt,.07,.29)}) scale(.78)" opacity={1-ease(salt,.76,1)}>{@render spoon()}<ellipse rx={11*(1-ease(salt,.19,.68))} cy="-2" ry={4*(1-ease(salt,.19,.68))} fill="#fff9e2" stroke="#b6a887" stroke-width="1" /></g>{/if}
  {#if close>0}<g transform="translate({160-88*(1-close)} {118-107*(1-close)}) scale(.72 .83)">{@render lid()}</g>{/if}
  <g opacity={heat}>{@render steam(white?177:214,white?98:112,p)}{@render timer(white?'≈30 min':'≈1 h',part(p,white?.63:.54,.97))}</g>
{/snippet}

{#snippet combineCabbages()}
  {@const receive=ease(p,.41,.58)}
  {@const pour=part(p,.045,.41)}
  {@const empty=ease(pour,.22,.80)}
  <g transform="translate(0 {127*receive})" opacity={1-receive}>{@render basin()}</g>
  <g transform="translate(160 {133+124*(1-receive)}) scale(1.15)">{@render vessel()}</g>
  {#each [-1,1] as side,h (side)}
    {@const bits=h?whites:krauts}
    {@const rx=160+side*79}
    {@const lip=rx-7}
    {@const out=part(p,.58+h*.055,.90+h*.055)}
    {@const tilt=-side*.59*ease(out,.05,.22)}
    {@const cx=rx-side*22*receive+side*156*ease(out,.82,1)}
    {@const cy=103-36*receive-22*ease(out,.82,1)}
    <g transform={tipPose(pour,lip,48,32,63)} opacity={1-ease(pour,.83,1)}>
      {@render vessel()}
      <ellipse cx={53*empty} rx={60*(1-empty)} ry={15*(1-empty)} fill={h?'#ccd1af':'#cabd9c'} stroke="none" />
    </g>
    {@render stream(`M${lip} 48 Q${rx+6} 65 ${rx} 104`,.19,.79,pour,h?'#ccd1af':'#cabd9c',4.4)}
    <g transform="translate({cx} {cy}) rotate({tilt*180/Math.PI}) scale({side<0?'-.71':'.71'} .71)">{@render sieve()}</g>
    {#each [-14,-5,6,16] as d,i (d)}
      {@const run=ease(pour,.23,.36)-ease(p,.39,.51)}
      {@const f=(p*11+i*.24)%1}
      {#if run>0}<path d="M0 -3 q-2.8 4 0 5.2 q2.8 -1.2 0 -5.2Z" transform="translate({cx+d} {cy+29+31*f*f})" fill="#9fc6c9" stroke="none" opacity={run} />{/if}
    {/each}
    {#each bits as s (s.key)}
      {@const at=.24+.36*s.order}
      {@const slide=ease(out,at-.14,at)}
      {@const drop=part(out,at,at+.19)}
      {@const x=mix(31*s.x,-side*42,slide)}
      {@const y=6*s.y*(1-slide)}
      {@const tx=mix(cx+x*Math.cos(tilt)-y*Math.sin(tilt),160+1.15*dx(s),drop)}
      {@const ty=mix(cy+y*Math.cos(tilt)+x*Math.sin(tilt),133+1.15*dy(s),drop*drop)}
      <g transform="{feedPose(pour,lip,48,32,s.x,s.y,s.order,tx,ty)} rotate({s.angle*.72+tilt*55*(1-drop)}) scale({.72+.43*drop})">{@render morsel(s)}</g>
    {/each}
  {/each}
{/snippet}

{#snippet mushroomStock()}
  {@const add=part(p,.01,.34)}
  {@const pour=part(p,.33,.61)}
  {@const broth=ease(pour,.2,.77)}
  {@const season=part(p,.60,.98)}
  <g transform="translate(160 121) scale(1.14)">
    {@render vessel()}
    <ellipse rx={60*Math.sqrt(broth)} ry={15*Math.sqrt(broth)} fill="#a27c55" stroke="none" />
    {@render surface(10)}
  </g>
  {#if add<1}<g transform={tipPose(add,132,65,41,67)}>{@render plate()}</g>{/if}
  {#each mushrooms as s (s.key)}<g transform="{feedPose(add,132,65,41,s.x,s.y,s.order,160+dx(s)*1.14,121+dy(s)*1.14)} rotate({s.angle*.72}) scale(1.14)">{@render morsel(s)}</g>{/each}
  {#if p>=.30 && pour<1}
    <g transform="{tipPose(pour,156,62,43,71)}" opacity={ease(p,.30,.34)-ease(pour,.82,1)}>{@render bowl()}<ellipse cx={52*broth} rx={64*(1-broth)} ry={14*(1-broth)} fill="#a17b51" stroke="none" /></g>
    {@render stream('M156 63 Q170 78 173 119',.19,.83,pour,'#a17b51',5.7)}
  {/if}
  {#if p>=.56}
    {@const rim=52}
    <g opacity={ease(p,.56,.61)}>
      {#if season<1}<g transform={tipPose(season,160,62,rim,67)}>{@render plate()}</g>{/if}
      {#each spices as s (s.key)}
        <g transform="{feedPose(season,160,62,rim,2*s.order-1,Math.sin(s.i*2.7)*.7,s.order,160+1.14*dx(s),121+1.14*dy(s))} rotate({s.angle*.72}) scale({1.14-.25*ease(season,.25+s.order*.36,.43+s.order*.36)})">{@render morsel(s)}</g>
      {/each}
    </g>
  {/if}
{/snippet}

{#if step===1 || step===2}{@render hydrateMushrooms(step===2)}
{:else if step===7 || step===9}{@render cookCabbage(step===9)}
{:else if step===10}<g transform="translate(8 5) scale(.95)">{@render combineCabbages()}</g>
{:else if step===11}{@render mushroomStock()}{/if}
