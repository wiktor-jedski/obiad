<svelte:options namespace="svg" />
<script module lang="ts">
  import { ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { meat } from './PrawnFennelBisqueFood.svelte';
  import { chilli } from './SpaghettiAllaPuttanescaFood.svelte';
  import { piece } from './ChickenBasquaiseFood.svelte';
  import { garnish as parsley } from './PotatoSaladFood.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { crock } from './FrenchOnionSoupFood.svelte';
  import Mitts from './FrenchOnionSoupMitts.svelte';
  import { pour } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { mill } from './IrishStewFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { rangeClock } from './KoshariFood.svelte';

  export { sliver, spoonful };
  const oil='#dfb648';
  const cloves=sites(21);
  const peppers=[[-63,-1,22],[27,-12,-12],[49,11,-4]];
  const herbs=sites(30);
  const columns=[-55,-18,18,55];
  const fish=[-12,0,12].flatMap((y,r)=>columns.map((x,c)=>({x:x*(r===1?1.31:.87)+(r===2?3:-2),y:y+(c%2?1:-1),a:(c+r)%2?166:-8,col:c})));
  const pepperTargets=fish.map(f=>[f.x,f.y+3]);
  const origin={x:158,y:115};
  const herbX=(i:number)=>herbs[i].x*10;
  const herbY=(i:number)=>herbs[i].y*4.3-herbs[i].x*2.7;
</script>
<script lang="ts">
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#snippet sliver(gold:number)}
  <g transform="rotate(84) scale(2.03 1.14)">
    {@render piece('garlic',0)}
    {#if gold>0}<g opacity={gold}><path d="M-7 0 Q-6 -4 -1 -4 Q5 -5 7 -1 Q7 3 0 4 Q-6 4 -7 0Z" fill="#f3d48f" stroke="#99652e" stroke-width="1.4"/><path d="M-3 0q2 -2 5 -1" fill="none" stroke="#c79850" stroke-width=".85"/></g>{/if}
  </g>
{/snippet}

{#snippet spoonful(amount:number)}
  {@render spoon()}
  {#each herbs as h (h.i)}{#if h.i<amount*herbs.length}<g transform="translate({herbX(h.i)} {herbY(h.i)}) rotate({h.angle}) scale(.50)">{@render parsley(1)}</g>{/if}{/each}
{/snippet}

{#snippet pot()}
  <!-- Preserve the crock's open rim and both ear handles while making its base shallow. -->
  <defs>
    <g id="{id}-crock">{@render crock(0)}</g>
    <clipPath id="{id}-ears"><rect x="-68" y="-18" width="136" height="34.5"/></clipPath>
    <clipPath id="{id}-base"><rect x="-68" y="16.45" width="136" height="31"/></clipPath>
  </defs>
  <g transform="translate(0 32.9) scale(1.97 .77) translate(0 -16.45)"><use href="#{id}-crock" clip-path="url(#{id}-base)"/></g>
  <g transform="scale(1.97 2)"><use href="#{id}-crock" clip-path="url(#{id}-ears)"/></g>
{/snippet}

{#snippet oliveOil(level:number,t:number,heat:number)}
  {#if level>0}
    <g transform="translate({-13*(1-level)} {1-level}) scale({Math.sqrt(level)})">
      <ellipse rx="88.5" ry="23.5" fill={oil} stroke="#bb9041" stroke-width="1.3"/>
      <path d="M-79 -4q11 -10 32 -12m72 35q22 -2 33 -7" fill="none" stroke="#f9dc88" stroke-width="2"/>
      {#if heat>0}{@render bubbles(t,0,0,83,20,heat)}{/if}
    </g>
  {/if}
{/snippet}

{#snippet aromatics(t:number,gold:number)}
  {@const dish={x:3,y:-56+29*ease(t,.02,.34),r:85,s:.66}}
  {#if t<1}<g transform={tipped(t,dish)} opacity={1-ease(t,.79,1)}>{@render plate()}</g>{/if}
  {#each cloves as c (c.i)}
    {@const pos=transfer(t,dish,c.x*59,c.y*12,c.x*80,c.y*18,c.i)}
    <g transform="translate({pos.x} {pos.y}) rotate({c.angle+pos.turn+80}) scale(.53 .46)">{@render sliver(gold)}</g>
  {/each}
  {#each peppers as [x,y,a],i (x)}
    {@const pos=transfer(t,dish,.65*x,.65*y,x,y,i)}
    <g transform="translate({pos.x} {pos.y}) rotate({a+pos.turn}) scale(.65 .75)">{@render chilli()}</g>
  {/each}
{/snippet}

{#snippet fry(t:number)}
  {@const add=part(t,.01,.30)}
  {@const turn=4*part(t,.43,.80)}
  {@const col=Math.min(3,Math.floor(turn))}
  {@const f=turn-col}
  {@const slide=ease(f,.04,.26)-ease(f,.77,.93)}
  {@const roll=ease(f,.27,.76)}
  {@const lift=Math.sin(Math.PI*roll)}
  {@const face=columns[col]<0?1:-1}
  {@const dish={x:-10,y:-51+26*ease(add,.02,.34),r:85,s:.67}}
  {#if add<1}<g transform={tipped(add,dish)} opacity={1-ease(add,.81,1)}>{@render plate()}</g>{/if}
  {#if turn>0 && turn<4}<g transform="translate({columns[col]+face*(29-22*slide)} {-12+13*slide-19*lift}) scale({face} 1) rotate({-17+43*roll}) scale(1.06)" opacity={ease(f,.0,.08)-ease(f,.88,1)}>{@render spatula()}</g>{/if}
  {#each fish as v,i (v)}
    {@const pos=transfer(add,dish,v.x*.74,v.y*.86,v.x,v.y,i)}
    {@const side=ease(turn,v.col+.27,v.col+.76)}
    {@const pink=.38*ease(t,.25,.43)+.40*side+.22*ease(t,.80,.95)}
    {@const arch=Math.sin(Math.PI*side)}
    <g transform="translate({pos.x+4*arch} {pos.y-19*arch}) scale({1-2*side} 1) rotate({v.a+pos.turn}) scale(.53 .42)">{@render meat(pink,true)}</g>
    {#if arch>.75}<path d="M{pos.x+4*arch} {pos.y-19*arch-5}q3 6 .8 10" fill="none" stroke="#de9b83" stroke-width={2*arch}/>{/if}
  {/each}
{/snippet}

{#snippet herbsAndPepper(t:number)}
  {@const sprinkle=part(t,.01,.56)}
  {@const tilt=ease(sprinkle,.03,.24)}
  {@const away=ease(sprinkle,.81,1)}
  {@const sx=-9+23*away}
  {@const sy=-34-6*away}
  {#if sprinkle<1}<g transform="translate({sx} {sy}) rotate({-38*tilt*(1-away)}) scale(.98)" opacity={1-away}>{@render spoon()}</g>{/if}
  {#each herbs as h (h.i)}
    {@const start=.16+h.i*.014}
    {@const slip=ease(sprinkle,start,start+.09)}
    {@const fall=part(sprinkle,start+.09,start+.33)}
    {@const lipX=mix(herbX(h.i),-12,slip)}
    {@const lipY=mix(herbY(h.i),2,slip)}
    {@const a=-38*tilt*Math.PI/180}
    {@const dx=mix(-9+.98*(lipX*Math.cos(a)-lipY*Math.sin(a)),h.x*77,fall)}
    {@const dy=mix(-34+.98*(lipX*Math.sin(a)+lipY*Math.cos(a)),h.y*18-1,fall*fall)}
    <g transform="translate({dx} {dy}) rotate({h.angle+85*fall}) scale(.51)">{@render parsley(1)}</g>
  {/each}
  {@render mill(part(t,.48,.96),9,-48,0,70,pepperTargets)}
{/snippet}

{#if step===6}
  {@const oilTime=part(p,.01,.38)}
  {@const load=part(p,.35,.72)}
  {@const heat=ease(p,.58,.77)}
  {@render burner(origin.x,177,1.08*ease(p,.04,.18))}
  <g transform="translate({origin.x} {origin.y})">
    {@render pot()}{@render oliveOil(ease(oilTime,.31,.74),p,heat)}
    {#if oilTime<1}{@render pour(oilTime,-7,-59,0,oil,.91)}{/if}
    {#if p>=.30}<g opacity={ease(p,.30,.35)}>{@render aromatics(load,ease(p,.72,.95))}</g>{/if}
  </g>
{:else if step===7 || step===8}
  {@const hot=step===7?1:1-ease(p,.02,.17)}
  {@render burner(origin.x,177,1.08*hot)}
  <g transform="translate({origin.x} {origin.y})">
    {@render pot()}{@render oliveOil(1,p,.55+.45*hot)}{@render aromatics(1,1)}
    {@render fry(step===7?p:1)}
    {#if step===8}{@render herbsAndPepper(p)}{/if}
  </g>
  {#if step===7 && p>.27}
    {@const time=p<.43?part(p,.28,.43):p>=.8?part(p,.80,.95):1}
    <g opacity={ease(p,.27,.30)*(1-ease(p,.43,.46)+ease(p,.77,.80))}>{@render rangeClock(251,54,'1–2 min',time)}</g>
  {/if}
{:else if step===9}
  {@const grip=ease(p,.03,.19)-ease(p,.78,.94)}
  {@const move=ease(p,.22,.73)}
  {@const lift=ease(p,.19,.30)-ease(p,.64,.76)}
  {@const camera=306*move}
  <g transform="translate({-camera} 0)">
    {@render burner(origin.x,177,0)}
    <g transform="translate({origin.x+306} 168) scale(1.44 .96)">{@render plate()}</g>
  </g>
  <g transform="translate({origin.x} {origin.y-21*lift-3*move})">
    {@render pot()}{@render oliveOil(1,p,.46*(1-.57*move))}{@render aromatics(1,1)}{@render fry(1)}{@render herbsAndPepper(1)}
    <g transform="translate(0 9) scale(1.13 .97)"><Mitts {grip}/></g>
    <g opacity=".8">{@render steam(-43,-20,p)}{@render steam(43,-16,p+.36)}</g>
  </g>
{/if}
