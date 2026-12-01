<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import StoneMortar from './LambBiryaniPrep.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { seed } from './LambBiryaniFood.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { base, bed, garlicPaste, lid } from './LeblebiSoupFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const seeds=sites(35), dust=sites(64), salt=sites(16), cloves=sites(5);
  const centers=[-37,-19,0,20,39];
  const pasteEdges=[-58,-28,-10,10,30,58];
  // Isolate both stone tools from the shared biryani scene at its raised-pestle pose.
  const pose=.927;
  const retracted=ease(pose,.85,.98);
</script>

{#snippet toasted(i:number, amount:number)}
  <g style:filter={`brightness(${1.65-.49*amount})`}>
    {@render seed(i)}
    <path d="M-2.2 .4 2.4 -.65" transform="rotate({i*31})" stroke="#e5c084" stroke-width=".92"/>
  </g>
{/snippet}

{#snippet roast()}
  {@const load=part(p,.035,.43)}
  {@const time=part(p,.37,.93)}
  {@const shake=Math.sin(time*6*Math.PI)*Math.sin(time*Math.PI)}
  {@const tip=ease(load,.07,.29)}
  <g transform="translate(73 61) scale(.43) translate(-160 -93)">
    {@render base(.28,1)}{@render bed(p)}{@render lid(0,.88)}{@render steam(240,78,p)}
  </g>
  <g transform="translate(164 130) scale(.83) translate(-146 -120)">
    {@render burner(146,169,.61)}
    <g transform="translate({8*shake} {-3*Math.abs(shake)}) rotate({2.5*shake} 146 120)"><Skillet/>
    {#if load<1}<g transform="translate({145+25*ease(load,.80,1)} {62-19*ease(load,.80,1)}) rotate({-46*tip}) scale(.83)" opacity={1-ease(load,.76,1)}>{@render spoon()}</g>{/if}
      {#each seeds as s (s.i)}
        {@const drop=part(load,.22+.009*s.i,.42+.009*s.i)}
        {@const slide=ease(load,.11+.009*s.i,.22+.009*s.i)}
        <g transform="translate({mix(145+s.x*9*(1-slide)-9*tip,146+69*s.x+5*shake,drop)} {mix(62+s.y*2,120+17*s.y,drop*drop)}) rotate({s.angle+19*shake}) scale({.83+.65*drop})">{@render toasted(s.i,ease(time,.08,.91))}</g>
      {/each}
    </g>
  </g>
{/snippet}

{#snippet stoneDefs()}
  <defs>
    <g id="{id}-stone" transform="scale({1/1.16}) translate(-150 -121)"><StoneMortar step={1} progress={pose}/></g>
    <clipPath id="{id}-well"><rect x="-73" y="-20" width="146" height="79"/></clipPath>
    <clipPath id="{id}-club"><rect x="-45" y="-112" width="118" height="91.4"/></clipPath>
  </defs>
{/snippet}
{#snippet mortar()}
  <g clip-path="url(#{id}-well)"><use href="#{id}-stone"/></g><ellipse rx="59.6" ry="13.1" fill="#80897e" stroke="none"/>
{/snippet}
{#snippet pestle(x:number,y:number,angle:number)}
  <g transform="translate({x} {y}) rotate({angle-26}) translate({-24*retracted} {6+40*retracted})"><g clip-path="url(#{id}-club)"><use href="#{id}-stone"/></g></g>
{/snippet}
{#snippet powder()}
  <path d="M-49 1q-2 -3 8 -4q11 -5 22 -5q9 -5 19 -3q12 -1 19 3q15 0 23 5q12 4 5 7q-15 5 -33 5q-17 3 -32 -.4q-23 .5 -31 -7Z" fill="#a9814a" stroke="#765c3d" stroke-width="1"/>
  {#each dust as d (d.i)}<ellipse cx={44*d.x} cy={8*d.y} rx={1.2+d.i%2*.5} ry=".82" fill={d.i%3?'#ccaa68':'#765235'} stroke="none"/>{/each}
{/snippet}

{#snippet grind()}
  {@const approach=ease(p,.025,.18)}
  {@const travel=ease(p,.19,.82)}
  {@const out=ease(p,.84,.96)}
  {@const axis=mix(-51,54,travel)}
  {@const stroke=Math.sin(travel*8*Math.PI)}
  <g transform="translate(160 119) scale(1.19)">
    {@render mortar()}
    <clipPath id="{id}-ground"><rect x="-56" y="-15" width={Math.max(0,axis+57)*approach} height="30"/></clipPath>
    <g clip-path="url(#{id}-ground)">{@render powder()}</g>
    {#each seeds as s (s.i)}
      {@const crush=approach*ease(axis,46*s.x-8,46*s.x+5)}
      {#if crush<1}<g transform="translate({46*s.x+stroke*crush} {8*s.y}) rotate({s.angle+14*crush}) scale({1.23-.63*crush})" opacity={1-crush}>{@render toasted(s.i,1)}</g>{/if}
    {/each}
    <g opacity={1-out}>{@render pestle(axis+stroke*3,2.2*stroke-27*(1-approach+out),35+10*stroke)}</g>
  </g>
{/snippet}

{#snippet pound()}
  {@const add=part(p,.015,.28)}
  {@const salting=part(p,.24,.43)}
  {@const strokes=10*part(p,.445,.945)}
  {@const n=Math.min(9,Math.floor(strokes))}
  {@const f=strokes-n}
  {@const down=ease(f,.04,.47)-ease(f,.55,.88)}
  {@const between=ease(f,.68,1)}
  {@const px=mix(centers[n%5],centers[Math.min(9,n+1)%5],between)}
  {@const patch=Math.max(0,n-5)}
  {@const edge=strokes<5?pasteEdges[0]:mix(pasteEdges[patch],pasteEdges[patch+1],ease(f,.34,.52))}
  <g transform="translate(160 119) scale(1.19)">
    {@render mortar()}
    <g opacity={1-ease(strokes,5.34,9.52)}>{@render powder()}</g>
    <clipPath id="{id}-paste"><rect x="-58" y="-15" width={edge+58} height="30"/></clipPath>
    <g clip-path="url(#{id}-paste)"><g transform="scale(2.95 1.02)">{@render garlicPaste()}</g></g>
  </g>
  {#if add<1}<g transform={tipPose(add,150,62,41,67)} opacity={1-ease(add,.78,.99)}>{@render plate()}</g>{/if}
  {#if salting>0 && salting<1}
    {@const tip=ease(salting,.10,.39)}
    <g opacity={ease(salting,0,.08)-ease(salting,.78,.98)} transform="translate({183+22*ease(salting,.76,1)} {70-6*ease(salting,.76,1)}) rotate({-41*tip}) scale(.83)">{@render spoon()}</g>
  {/if}
  {#each salt as s (s.i)}
    {@const k=s.i%5}
    {@const fall=part(salting,.20+.013*s.i,.48+.013*s.i)}
    {@const ground=ease(strokes,k+.37,k+.5)}
    {#if salting>0 && ground<1}<rect x="-1.6" y="-1.1" width="3.2" height="2.2" rx=".4" fill="#fff9e6" stroke="#bdb99f" stroke-width=".6" transform="translate({mix(182+s.x*8,160+centers[k]*1.19+s.x*6,fall)} {mix(69+s.y*2,119+6*s.y,fall*fall)}) rotate({s.angle})" opacity={1-ground}/>{/if}
  {/each}
  {#each cloves as c (c.i)}
    {@const broken=ease(strokes,c.i+.34,c.i+.52)}
    {@const fine=ease(strokes,5+c.i+.34,5+c.i+.52)}
    <g transform={feedPose(add,150,62,41,c.x,c.y,c.i/4,160+1.19*centers[c.i],119+c.y*4)}>
      {#if broken<1}<g transform="rotate({c.angle-24}) scale({.45+.03*broken} {.44-.20*broken})" stroke-width="2.5" opacity={1-broken}>{@render whole('garlic')}</g>{/if}
      {#if broken>0}
        <g transform="scale({.85*broken} {.78+.28*fine})" opacity={broken*(1-fine)}>{@render garlicPaste()}</g>
        <path d="m-7 -4 3 -3 4 2 -2 3Z m9 5 2 -4 4 2 -2 3Z m-11 -1 3 -2 2 3 -3 1Z" fill="#eadbb2" stroke="#ab9059" stroke-width=".9" opacity={broken*(1-fine)}/>
      {/if}
    </g>
  {/each}
  {#if p>.40 && p<.99}
    {@const reach=ease(p,.40,.45)-ease(p,.946,.99)}
    <g transform="translate(160 119) scale(1.19)" opacity={reach}>{@render pestle(px+8*(1-reach),-28+26*down,29-8*down)}</g>
  {/if}
{/snippet}

{#if step===8}{@render roast()}
{:else if step===9 || step===10}{@render stoneDefs()}{#if step===9}{@render grind()}{:else}{@render pound()}{/if}{/if}
