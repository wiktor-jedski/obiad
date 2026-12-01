<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Press from './PaprikaCreamPorkStewPrep.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { board, bowl, onionDie, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { bowl as prepBowl } from './KitchenWok.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { eggContents, shells } from './CrackedEgg.svelte';
  import { mixture, scatter } from './MeatballsInTomatoSauceWithMozzarellaFood.svelte';
  import { spoonPour, mustardColor } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';
  let {step, progress:p}: {step:number; progress:number}=$props();
  const id=$props.id();
  const bits=sites(29);
</script>

{#snippet peelAndCrush()}
  {@const peel=ease(p,.025,.32)}
  {@const frame=ease(p,.33,.51)}
  {@const press=part(p,.51,.89)}
  {@const leave=ease(p,.89,.98)}
  <g opacity={1-frame}>{@render board()}</g>
  <!-- Use the first load of the standard two-clove press, with the spare clove masked. -->
  <clipPath id="{id}-one-clove"><rect x={frame<1?116:76} y="-6" width="205" height="104" /><rect x="30" y="98" width="250" height="96" /></clipPath>
  <clipPath id="{id}-press-exit"><rect x="75" y="-7" width="196" height="106" /></clipPath>
  <clipPath id="{id}-bowl"><rect x="30" y="100" width="250" height="96" /></clipPath>
  <g opacity={frame} clip-path="url(#{id}-one-clove)">
    <g clip-path="url(#{id}-bowl)"><Press step={8} progress={press*.495} /></g>
    <g opacity={1-leave} transform="translate({26*leave} {-13*leave})"><g clip-path="url(#{id}-press-exit)"><Press step={8} progress={press*.495} /></g></g>
  </g>
  {#if frame<1}
    <g transform="translate({mix(148,91,frame)} {mix(124,55,frame)}) rotate({-14*frame}) scale({mix(1.75,.52,frame)})">
      {@render garlic()}
      {#each [-1,1] as side (side)}
        {@const free=ease(peel,side<0?0:.18,side<0?.69:1)}
        <g transform="translate({side*24*free} {2*free-8*Math.sin(free*Math.PI)}) rotate({side*46*free})" opacity={1-frame}>
          <path d={side<0?'M9 -26 Q0 -17 -9 -12 Q-20 -4 -14 5 Q-11 11 -3 9 Q-13 0 0 -12Z':'M9 -26 Q19 -14 13 -2 Q8 10 -5 10 Q-12 5 -4 -5 Q2 -10 9 -26Z'} fill={side<0?'#bf9986':'#dcc2a7'} stroke="#9b7863" stroke-width="1.2" />
          <path d={side<0?'M-10 3 Q-12 -5 -3 -12':'M1 4 Q10 -4 10 -17'} fill="none" stroke="#eedac0" stroke-width="1.2" />
        </g>
      {/each}
    </g>
  {/if}
  {#if p<.34}<g opacity={1-ease(p,.29,.34)}><ChefKnife transform={`translate(${163+23*peel} ${78+44*peel}) rotate(-39) scale(.52) translate(48 22)`} /></g>{/if}
{/snippet}

{#snippet tippedBowl(t:number,x:number,y:number,crumb:boolean,blend:number,spin:number)}
  {@const tilt=41*(ease(t,.02,.22)-ease(t,.81,.97))}
  {@const leave=ease(t,.79,1)}
  {@const bx=x-32*leave}
  {@const by=y-37*leave}
  {#if leave<1}<g transform="translate({bx} {by}) rotate({tilt}) scale(.81)" opacity={1-leave}>{@render prepBowl()}</g>{/if}
  {#each bits as b (b.i)}
    {@const start=.11+.30*(1-b.x)/2}
    {@const shift=ease(t,start,start+.11)}
    {@const fall=ease(t,start+.10,start+.38)}
    {@const rad=tilt*Math.PI/180}
    {@const dx=mix(b.x*17,22,shift)}
    {@const dy=mix(b.y*2.9-2,0,shift)}
    {@const px=mix(bx+dx*Math.cos(rad)-dy*Math.sin(rad),(crumb?164:139)+23*b.x+blend*9*Math.sin(spin),fall)}
    {@const py=mix(by+dx*Math.sin(rad)+dy*Math.cos(rad),118+b.y*6,fall*fall)}
    <g transform="translate({px} {py}) rotate({b.angle+fall*26})" opacity={1-blend}>
      {#if crumb}<path d="M-2 0 l1 -2 2.5 .2 1 1.8 -3 1Z" fill={b.i%2?'#d8ad74':'#e7c696'} stroke="#b38c5c" stroke-width=".65" />
      {:else if b.i%6<3}<g transform="scale(.7)">{@render onionDie()}</g>
      {:else if b.i%6<5}<g transform="scale(.51)">{@render chopped()}</g>
      {:else}<g transform="scale(.31)">{@render garlicMash()}</g>{/if}
    </g>
  {/each}
{/snippet}

{#snippet mixing()}
  {@const veg=part(p,.02,.28)}
  {@const egg=part(p,.21,.42)}
  {@const drop=ease(egg,.26,.68)}
  {@const bread=part(p,.35,.55)}
  {@const mustard=part(p,.46,.66)}
  {@const spices=part(p,.56,.73)}
  {@const fold=ease(p,.73,.96)}
  {@const spin=4*Math.PI*fold}
  <g transform="translate(157 128) scale(1.4 1.07)">{@render bowl()}</g>
  {#if fold<1}
    <!-- Beef and pork start in two differently coloured mounds. -->
    {#each [-1,1] as side (side)}
      <g transform="translate({157+side*(36-18*fold)+8*fold*Math.sin(spin)} {119-2*side}) scale(.65 .75)" opacity={1-fold} style:filter={side<0?'brightness(.79) saturate(1.25)':'brightness(1.14) saturate(.80)'}>{@render mixture(0)}</g>
    {/each}
  {/if}
  <g transform="translate(156 121) scale(1.25 .99)" opacity={fold}>{@render mixture(1,spin)}</g>
  {#if fold<1}
    {@render tippedBowl(veg,69,55,false,fold,spin)}
    {#if p>=.21 && egg<1}{@render shells(egg)}{/if}
    {#if drop>0}<g transform="translate({179-10*fold} {mix(58,122,drop)}) scale(.78)" opacity={1-fold}>{@render eggContents()}</g>{/if}
    {#if p>=.35}{@render tippedBowl(bread,86,52,true,fold,spin)}{/if}
    {#if p>=.46}
      {@const size=ease(mustard,.35,.76)*(1-fold)}
      <path d="M-11 1 Q-12 -4 -6 -5 Q0 -11 4 -6 Q13 -6 12 0 Q7 5 -4 4Z" transform="translate({193-12*fold} 119) scale({size})" fill={mustardColor} stroke="#aa7b34" stroke-width="1.15" />
      {@render spoonPour(mustard,193,119,mustardColor,false)}
    {/if}
    {#if p>=.56}<g opacity={1-fold}>{@render scatter(spices,0,132,118,20)}{@render scatter(spices,1,160,119,21)}</g>{/if}
  {/if}
  {#if p>.69 && p<.99}
    {@const reach=ease(p,.69,.74)-ease(p,.95,.99)}
    <g opacity={Math.min(1,3*reach)}><WoodenSpoon x={157+43*Math.cos(spin)} y={122+9*Math.sin(spin)-36*(1-reach)} angle={33+13*Math.cos(spin)} /></g>
  {/if}
{/snippet}

{#if step===3}{@render peelAndCrush()}{:else if step===4}{@render mixing()}{/if}
