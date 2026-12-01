<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { ease, part, mix, spoon, bowl } from './ZucchiniKitchen.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { kidney } from './CabbageAndMincedMeatCasseroleFood.svelte';
  import { mince } from './CabbageRollFood.svelte';
  import { bite } from './StuffedPepperFood.svelte';
  import { finished, herbs, stirring, bubbles, stock, surface } from './ChiliConCarneFood.svelte';
  let {step,progress:p}: {step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#snippet consistency()}
  {@const fork=ease(p,.16,.37)}
  {@const correct=ease(p,.44,.89)}
  <!-- Two possible states of the same chili, not two successive additions. -->
  {#each [0,1] as branch (branch)}
    {@const wet=branch===0}
    {@const enter=wet?1:fork}
    {@const size=wet?1-.425*fork:.575}
    {@const x=wet?146-70*fork:mix(390,227,fork)}
    {@const y=120+10*fork}
    {@const pour=part(p,.40,.93)}
    {@const change=wet?correct:ease(pour,.265,.70)}
    {#if enter>0}
      <g transform="translate({x} {y}) scale({size}) translate(-146 -120)">
        {@render burner(146,169,wet?.48:.35)}<Skillet metalHandle />
        {@render finished(wet?1+.075*fork*(1-change):.24+.76*change)}
        {#if wet}
          {@const excess=fork*(1-correct)}
          {#if excess>0}
            <!-- A pale, free-moving layer almost submerges the solids in the watery pan. -->
            <ellipse cx="146" cy="120" rx="93" ry="29" fill="#c66545" stroke="#b45b3c" fill-opacity={.79*excess} stroke-opacity={excess} />
            <g opacity={excess}>
              {#each [84,112,159,197] as xx,i (xx)}<g transform="translate({xx} {118+i%2*4}) rotate({-24+13*i}) scale(.79 .67)">{@render kidney()}<g transform="translate(13 -6) scale(.8)">{@render mince(1)}</g></g>{/each}
              <path d="M74 114 q15 -9 36 -11 M159 140 q24 -1 30 -5" fill="none" stroke="#f1a173" stroke-width="2.4" />
            </g>
          {/if}
          {@render bubbles(p,.54+.4*fork)}
          <g opacity={.5+.47*fork}>{@render steam(141,97,p)}{#if fork>0}{@render steam(174,100,p+.4)}{/if}</g>
          {#if p<.18}{@render cover(ease(p,.018,.16),1)}{/if}
        {:else}
          {#if pour<1 && p>.40}{@render cupPour(pour,170,121,stock,1,77)}{/if}
          {#if change>0}<g opacity={.42*change}>{@render steam(142,96,p)}</g>{/if}
        {/if}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet serving()}
  {@const stir=part(p,.16,.47)}
  {@const setup=ease(p,.46,.59)}
  {@const strokes=part(p,.59,.902)*2}
  {@const n=Math.min(1,Math.floor(strokes))}
  {@const f=strokes-n}
  {@const transfer=ease(f,.69,.88)}
  {@const portion=(n+transfer)/2}
  {@const center=ease(p,.907,.991)}
  {@const sx=mix(146,70,setup)-147*center}
  {@const sy=mix(120,98,setup)-19*center}
  {@const bx=225-66*center}
  {@const by=mix(193,135,setup)-16*center}
  {@const dish=.9+.45*center}
  <g transform="translate({sx} {sy}) scale({1-.49*setup}) translate(-146 -120)">
    <g opacity={1-setup}>{@render burner(146,169,.36)}</g><Skillet metalHandle />
    <g transform="translate(146 120) scale({1-.12*portion}) translate(-146 -120)">
      {@render finished(1)}
      {#each herbs as s (s.i)}
        {@const drop=part(p,.055+.0044*s.i,.145+.0044*s.i)}
        {@const mixIn=ease(stir,.11,.93)}
        {@const sx0=140+s.x*7*s.x}
        {@const xx=mix(sx0,mix(137+s.x*12,146+s.x*76,mixIn),drop)}
        {@const yy=mix(65+s.y*3,mix(119+s.y*4,118+s.y*21,mixIn),drop*drop)}
        {#if drop>0}<g transform="translate({xx} {yy}) rotate({s.angle+11*Math.sin(stir*Math.PI)}) scale(.75)">{@render chopped()}</g>{/if}
      {/each}
    </g>
    {#if p<.24}
      {@const lean=ease(p,.02,.08)}
      {@const leave=ease(p,.17,.24)}
      <g transform="translate({148+35*(1-lean)+63*leave} {65-13*(1-lean)-52*leave}) rotate({-37*lean}) scale(.94)">
        {@render spoon()}
        {#each herbs as s (s.i)}
          {#if p<=.055+.0044*s.i}<g transform="translate({s.x*8} {-3+s.y*3}) rotate({s.angle}) scale(.62)">{@render chopped()}</g>{/if}
        {/each}
      </g>
    {/if}
    {@render stirring(stir)}<g opacity=".55">{@render steam(137,94,p)}</g>
  </g>
  {#if setup>0}
    <g transform="translate({bx+98*(1-setup)} {by}) scale({dish})">
      {@render bowl()}
      {#if portion>0}
        <g transform="translate(0 {2-4*portion}) scale({.67*Math.sqrt(portion)} {.53*Math.sqrt(portion)}) translate(-146 -120)">{@render finished(1,true)}</g>
      {/if}
    </g>
  {/if}
  {#if p>=.577 && p<.91}
    {@const enter=ease(p,.577,.615)}
    {@const loaded=ease(f,.04,.16)-transfer}
    {@const move=ease(f,.16,.61)}
    {@const lipX=bx-5}
    {@const ladleX=mix(sx+7,lipX,move)}
    {@const exit=ease(f,.89,1)}
    {@const back=n===0?exit:0}
    {@const ladleY=mix(sy,by-25,move)-36*Math.sin(Math.PI*move)-26*(1-enter)-28*exit}
    {@const x=mix(ladleX,sx+7,back)}
    {@const y=mix(ladleY,sy,back)}
    {@const tip=51*(ease(f,.59,.71)-ease(f,.865,.98))}
    <g transform="translate({x} {y}) rotate({tip}) scale(.92) translate(11 1)" opacity={enter*(n===1?1-exit:1)}>
      <KitchenLadle full={loaded} liquid={surface} />
      {#if loaded>0}<g transform="translate(-12 -2) scale(.58)" opacity={loaded}>
        {@render kidney()}<g transform="translate(9 -1) scale(.8)">{@render mince(1)}</g><g transform="translate(-6 -.6) scale(.76)">{@render bite('corn')}</g>
      </g>{/if}
    </g>
    {#if f>.674 && f<.905}
      {@const head=part(f,.674,.714)}
      {@const tail=part(f,.842,.905)}
      <path d="M{x+7} {y+5} Q{x+13} {y+13} {bx} {by-1}" stroke={surface} stroke-width="5.1" fill="none" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} />
      {#each [0,1,2] as j (j)}
        {@const fall=part(f,.703+.036*j,.79+.036*j)}
        {#if fall>0 && fall<1}<g transform="translate({mix(x+6,bx,fall)} {mix(y+6,by-1,fall*fall)}) scale(.53)">{#if j===0}{@render kidney()}{:else if j===1}{@render mince(1)}{:else}{@render bite('corn')}{/if}</g>{/if}
      {/each}
    {/if}
  {/if}
  {#if portion>0}<g opacity={portion*.77}>{@render steam(bx,by-15*dish,p)}</g>{/if}
{/snippet}

{#if step===14}{@render consistency()}{:else if step===15}{@render serving()}{/if}
