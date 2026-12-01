<svelte:options namespace="svg" />
<script module lang="ts">
  import { sauce, spice, aromatic, veg, spicePlaces, stockColor, pulp, red, lid, pourJug } from './FishStewWithRouilleFood.svelte';
  export { finishedSauce };
</script>
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, stream } from './CarbonaraFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { stirAt } from './JamaicanPepperShrimpFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { paste } from './ChickenCouscousFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { season } from './LiegeoiseSaladFood.svelte';
  import { openedCan, bubbles } from './ChiliConCarneFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const dish={x:142,y:81,r:67,s:.81};
</script>

{#snippet finishedSauce(thick:number)}
  {@render sauce(thick)}
  {#each spicePlaces as v,i (v)}<g transform="translate({v[0]} {v[1]}) rotate({-14+i*18}) scale(.79 .67)" opacity=".77">{@render spice(i)}</g>{/each}
{/snippet}
{#snippet spoonPaste(t:number,x:number,y:number,landing:number,size:number)}
  {@const tilt=ease(t,.06,.36)}
  {@const drop=part(t,.35,.72)}
  {@const leave=ease(t,.71,.95)}
  {#if leave<1}<g transform="translate({x+26*leave} {y-16*leave}) rotate({-36*tilt}) scale({size})" opacity={1-leave}>{@render spoon()}</g>{/if}
  <g transform="translate({mix(x-3*tilt,x-8,drop)} {mix(y-3,landing,drop*drop)}) rotate({-36*tilt*(1-drop)}) scale({size*(1+.4*drop)} {size*(1-.35*drop)})">{@render paste()}</g>
{/snippet}
{#snippet tasting()}
  {@const dip=ease(p,.02,.10)}
  {@const up=ease(p,.13,.24)}
  {@const leave=ease(p,.23,.31)}
  {#if p<.31}<g transform="translate({mix(149,90,up)-31*leave} {119-42*(1-dip)-66*up-16*leave}) rotate({-12*up})" opacity={1-leave}>{@render spoon()}<ellipse rx={10.8*ease(p,.09,.13)} ry={4.5*ease(p,.09,.13)} fill={red} stroke="none"/></g>{/if}
  {@render season(part(p,.24,.415),159,118,true)}
{/snippet}
{#if step===17}
  {@const shift=ease(p,.42,.55)}
  {@const tilt=ease(p,.55,.63)-ease(p,.72,.77)}
  {@const filled=ease(p,.61,.725)}
  {@const panOut=ease(p,.73,.81)}
  {@const chill=ease(p,.75,.865)}
  {@const stow=ease(p,.86,.98)}
  {@const size=1-.60*shift}
  <g transform="translate({190*(1-shift)} 0)" opacity={shift}>{@render fridge()}</g>
  <g opacity={1-shift}>{@render burner(146,174,.32)}</g>
  <g opacity={shift*(1-stow)} transform="translate(98 148) scale(.91 .70)">
    {@render bowl()}<ellipse rx="63" ry="13.2" fill="#a2cacf" stroke="none"/>
    {#each [[-51,-2],[-39,4],[49,2],[38,-5]] as xy (xy)}<rect x={xy[0]-4} y={xy[1]-3} width="10" height="7" rx="2" transform="rotate(12 {xy[0]} {xy[1]})" fill="#d5ebe8" stroke="#96bec6" stroke-width="1"/>{/each}
  </g>
  <g transform="translate({mix(98,219,stow)} {mix(142,124,stow)-26*Math.sin(Math.PI*stow)}) scale({.58-.07*stow} {.45-.12*stow})" opacity={shift}>
    {@render bowl()}{#if filled>0}<ellipse rx={60*Math.sqrt(filled)} ry={13*Math.sqrt(filled)} fill={red} stroke="none"/>{#each pulp.slice(0,8) as v (v.i)}<path d="m-2 -1 4 1 -2 1Z" transform="translate({48*v.x} {9*v.y})" fill="#e59965" stroke="none" opacity={filled}/>{/each}{/if}
  </g>
  <g transform="translate({mix(246,102,shift)-87*panOut} {mix(120,76,shift)-30*panOut}) rotate({27*tilt}) scale({size}) translate(-246 -120)" opacity={1-panOut}>
    <Skillet/>{#if filled<1}<g transform="translate({94*filled} 0) translate(146 120) scale({1-filled} {1-filled}) translate(-146 -120)">{@render finishedSauce(1)}</g>{/if}
  </g>
  {@render stream('M102 76 Q107 98 99 142',.595,.734,p,red,6.2)}
  <g opacity={shift*filled*(1-chill)}>{@render steam(98,124,p)}</g>
  {@render tasting()}
{:else}
  {@const load=step===8?part(p,.19,.53):1}
  {@const soft=step===8?ease(p,.70,.94):1}
  {@const gold=step===14?ease(p,.58,.94):Number(step>14)}
  {@const turn=step===14?part(p,.57,.93):step===15?part(p,.43,.89):0}
  {@const pasteIn=step===15?ease(p,.44,.88):Number(step>15)}
  {@const tomato=step===16?ease(p,.12,.34):0}
  {@const broth=step===16?ease(p,.375,.63):0}
  {@const thick=step===16?ease(p,.65,.95):0}
  {@render burner(146,174,step===8?.35+.30*(1-soft):.45)}<Skillet/>
  <ellipse cx="147" cy="120" rx={82*(step===8?ease(p,.038,.15):1)} ry={25*(step===8?ease(p,.038,.15):1)} fill={pasteIn?`color-mix(in srgb,#bea155,#be5635 ${85*pasteIn}%)`:'#bea155'} stroke="#d5b66b" stroke-width="1.2"/>
  {#if step===8 && load<1}<g transform={tipped(load,dish)} opacity={1-ease(load,.80,1)}>{@render plate()}</g>{/if}
  {#each veg as v (v.i)}
    {@const at=stirAt(146+81*v.x,120+23*v.y,turn)}
    {@const pos=transfer(load,dish,55*v.x,12*v.y,at.x,at.y,v.i)}
    <g transform="translate({pos.x} {pos.y}) rotate({v.angle+pos.turn+turn*360}) scale({.89-.08*soft})" opacity={1-.86*broth}>{@render aromatic(v.i,soft,gold)}</g>
  {/each}
  {#if step===8}
    {@render oilBottle(.30*part(p,0,.19))}{@render season(part(p,.45,.62),158,119)}
    {@render lid(1-ease(p,.60,.71),soft)}
    <g opacity={ease(p,.67,.74)}>{@render clock(263,49,'10 min',part(p,.70,.95))}</g>
  {:else}
    {#if step===14}{@render lid(ease(p,0,.17),1)}{/if}
    {#if step===14 && p<.52}
      {@const t=part(p,.135,.51)}
      <g transform={tipped(t,dish)} opacity={ease(p,.10,.135)*(1-ease(t,.81,1))}>{@render plate()}</g>
    {/if}
    {#if step===16 && broth>0}<g opacity={broth}>{@render sauce(thick)}</g>{/if}
    {#each spicePlaces as xy,i (xy)}
      {@const t=step===14?part(p,.135,.51):1}
      {@const at=stirAt(xy[0],xy[1],turn)}
      {@const pos=transfer(t,dish,(i-1)*35,0,at.x,at.y,i)}
      <g transform="translate({pos.x} {pos.y}) rotate({-14+i*18+pos.turn+360*turn}) scale({.85-.06*broth} {.83-.16*broth})" opacity={(step===14?ease(p,.10,.135):1)*(1-.23*broth)}>{@render spice(i)}</g>
    {/each}
    {#if step===14}
      {#if p>=.31 && gold<1}<g opacity={(1-gold)*ease(p,.31,.34)}>{@render spoonPaste(part(p,.32,.59),163,65,123,.69)}</g>{/if}
      <g opacity={ease(p,.60,.69)}>{@render clock(265,53,'5–10 min',turn)}</g>
    {:else if step===15}
      {#if pasteIn<1}<g opacity={1-pasteIn}>{@render spoonPaste(part(p,0,.25),140,62,119,.96)}{#if p>.18}<g opacity={ease(p,.18,.22)}>{@render spoonPaste(part(p,.20,.46),171,66,125,.96)}</g>{/if}</g>{/if}
      <g opacity={ease(p,.55,.64)}>{@render clock(263,51,'2 min',turn)}</g>
    {:else if step===16}
      {#if p<.39}
        {@const tip=ease(p,.025,.10)-ease(p,.30,.38)}
        <g transform="translate(135 60) rotate({99*tip}) scale(.92) translate(-19 0)" opacity={1-ease(p,.31,.39)}>{@render openedCan('tomato',1-tomato)}</g>
        {@render stream('M135 60 Q142 75 147 120',.085,.33,p,'#c45b3a',7)}
      {/if}
      {#each pulp as v (v.i)}
        {@const at=.105+v.i*.0059}
        {@const fall=part(p,at,at+.096)}
        {#if fall>0}<g transform="translate({mix(135,148+70*v.x,fall)} {mix(60,119+18*v.y,fall*fall)}) rotate({v.angle+75*fall}) scale({.88-.62*broth})" opacity={1-.65*broth}><path d="M-7 -3l3 -4 8 2 3 6 -4 4 -8 -2Z" fill="#c45436" stroke="#93432f" stroke-width="1.2"/><path d="m-3 -3 3 -1 m-1 6 3 .5" stroke="#ec9b63" stroke-width="1.4"/></g>{/if}
      {/each}
      {#if p>.275 && p<.71}<g opacity={ease(p,.275,.308)}>{@render pourJug(part(p,.29,.71),173,62,stockColor,.97)}</g>{/if}
      {@render bubbles(p,.77*ease(p,.55,.70))}
      <g opacity={ease(p,.58,.68)}>{@render clock(263,51,'10 min',thick)}</g>
    {/if}
    {#if (step===14 && p>.52 && p<.99)||(step===15 && p>.41 && p<.99)}
      {@const dip=ease(p,step===14?.52:.41,step===14?.57:.46)-ease(p,.90,.99)}
      <g opacity={Math.min(1,dip*4)}><WoodenSpoon x={146+52*Math.cos(2*Math.PI*turn)} y={122+12*Math.sin(2*Math.PI*turn)-47*(1-dip)} angle={22+13*Math.cos(2*Math.PI*turn)}/></g>
    {/if}
    <g opacity={step===16?.71:.37}>{@render steam(136,91,p)}</g>
  {/if}
{/if}
