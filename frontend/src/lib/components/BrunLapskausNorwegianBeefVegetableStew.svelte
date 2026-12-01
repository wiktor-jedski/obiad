<svelte:options namespace="svg" />
<script lang="ts">
  import BeefPrep from './BeefStewPrep.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import LeekPrep from './FlamicheLeeks.svelte';
  import Roots from './BrunLapskausNorwegianBeefVegetableStewRoots.svelte';
  import { chunk, type Root } from './BrunLapskausNorwegianBeefVegetableStewFood.svelte';
  import { cube } from './BeefStewFood.svelte';
  import { panMarks, liquid, onionBit, stockColor } from './CarbonadaCriollaFood.svelte';
  import { oil } from './BeefBourguignonFood.svelte';
  import { oilMeasure } from './BakedWhiteSausageWithSauerkrautFood.svelte';
  import { pot, cupPour, bubbles } from './OssobucoFood.svelte';
  import { burner, counterBase, panToCounter } from './CarbonaraFood.svelte';
  import { cover, thermometer } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { sprig } from './ChickenCouscousFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { ease, part, mix, bowl } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  // The biggest cube stays near the front throughout the braise, including the probe check.
  const beef=[[113,81,.73],[150,78,.75],[196,79,.74],[221,90,.70],[90,93,.73],[137,92,.79],[200,104,.70],[120,106,.72],[166,87,.73],[174,103,1.10]];
  type Veg=[Root|'leek',number,number,number];
  const early:Veg[]=[['swede',129,80,-14],['celeriac',176,77,8],['swede',109,94,5],['celeriac',197,92,12],['swede',147,104,-4],['celeriac',224,101,4],['swede',99,102,13],['celeriac',157,112,-11]];
  const late:Veg[]=[['carrot',144,84,-10],['potato',209,85,11],['parsleyRoot',122,90,-16],['leek',186,88,22],['potato',158,97,-16],['leek',232,94,8],['carrot',132,103,6],['parsleyRoot',186,110,-18],['leek',148,111,-11],['carrot',84,97,5],['potato',209,99,2],['leek',103,83,-8]];
  const onions=sites(32);
  const plateSites=sites(16);
  const turns=[1,4,9];
  const garnish=[[-34,-3,-14,.50],[0,-9,24,.56],[30,4,-35,.51],[-6,9,13,.44]];
  const oilTime=$derived(2*part(p,.015,.80));
  const second=$derived(Math.min(1,Math.floor(oilTime)));
  const oilLevel=$derived(step===1?.5*(second+ease(oilTime-second,.64,.85)):1);
  const searFeed=$derived(step===3?part(p,.025,.44):1);
  const roast=$derived(step===3?.9*ease(p,.34,.90):step===4?.9+.1*ease(p,.08,.91):1);
  const onionFeed=$derived(step===5?part(p,.04,.90):1);
  const earlyFeed=$derived(step===10?part(p,.255,.95):1);
  const lateFeed=$derived(step===15?part(p,.255,.95):1);
  const trayOffset=$derived(-170*(1-ease(p,.08,.255)));
  // Lower the pouring lip as the plate tips, keeping the high rim and its food in view.
  const beefLip=$derived(51+26*ease(searFeed,.04,.24));
  const onionLip=$derived(55+13*ease(onionFeed,.04,.24));
  const rootLip=$derived(50+22*ease(step===10?earlyFeed:lateFeed,.04,.24));
  const pourClock=$derived(3*part(p,.025,.69));
  const cup=$derived(Math.min(2,Math.floor(pourClock)));
  const stock=$derived(step<6?0:step===6?(cup+part(pourClock-cup,.24,.8))/3:1);
  const cook=$derived(step<7?0:step===7?.34*ease(p,.32,.94):step<11?.34:step===11?.34+.37*ease(p,.21,.94):step<16?.71:step===16?.71+.29*ease(p,.24,.94):1);
  const simmer=$derived(step===7||step===11||step===16);
  const uncover=$derived(step===10||step===15||step===17);
  const lift=$derived(simmer?1-ease(p,step===7?.23:.045,step===7?.46:.31):uncover?ease(p,.035,.23):1);
  const heat=$derived(step===1?.84*ease(p,.04,.82):step===7?.89-.61*ease(p,.045,.265):step>7?.28:.89);
  const boil=$derived(step===6?ease(p,.69,.94):step===7?1-.69*ease(p,.055,.34):step>=10?.29:0);
</script>

{#snippet plateFor(t:number,x:number,y:number,r:number)}
  {#if t<1}<g transform={tipPose(t,x,y,r,67)}>{@render plate()}</g>{/if}
{/snippet}

{#snippet beefCubes()}
  {#each beef as item,i (item)}
    {@const b=plateSites[i]}
    {@const turn=step===3?part(p,.44+turns.indexOf(i)*.152,.58+turns.indexOf(i)*.152):0}
    {@const liftPiece=turns.includes(i)?Math.sin(Math.PI*turn):0}
    {@const angle=(i*17%19)-9}
    {@const s=item[2]}
    <g transform={feedPose(searFeed,158,beefLip,59,b.x,b.y,i/(beef.length-1),item[0],item[1])}>
      <g transform="translate(0 {-11*liftPiece}) rotate({angle+26*liftPiece}) scale({s} {s*(.83-.31*liftPiece)})">
        <svg x="-18" y="-15" width="36" height={34-stock*12} overflow="hidden"><g transform="translate(18 15)">{@render cube(roast,.29*cook)}</g></svg>
        {#if stock>.6}<path d="M-12 6.5 q7 2 14 .7 t10 -1" stroke="#d5a071" stroke-width="1.25" fill="none" opacity={stock*.76} />{/if}
      </g>
    </g>
  {/each}
{/snippet}

{#snippet onionPieces()}
  {#each onions as s (s.i)}
    <g transform={feedPose(onionFeed,151,onionLip,49,s.x,s.y,s.i/31,160+85*s.x,93+17*s.y)}>
      <g transform="rotate({s.angle}) scale({1.05-.48*stock} {.98-.48*stock})" opacity={1-.43*stock}>{@render onionBit(Math.min(1,cook*3))}</g>
    </g>
  {/each}
{/snippet}

{#snippet vegPieces(pieces:Veg[],t:number,soft:number)}
  {#each pieces as v,i (v)}
    {@const b=plateSites[i]}
    {@const sink=ease(t,.43+.36*i/(pieces.length-1),.57+.36*i/(pieces.length-1))}
    <g transform={feedPose(t,149,rootLip,53,b.x,b.y,i/(pieces.length-1),v[1],v[2])}>
      <g transform="rotate({v[3]}) scale({.83-.09*sink} {.81-.08*sink-.1*soft})">
        <svg x="-16" y="-14" width="32" height={29-8*sink} overflow="hidden"><g transform="translate(16 14)">{@render chunk(v[0],i,soft)}</g></svg>
        {#if v[0]!=='leek'}<path d="M-8 7 q6 1.5 13 -.1" stroke="#d0a16c" stroke-width="1.2" opacity={.64*sink} fill="none" />{/if}
      </g>
    </g>
  {/each}
{/snippet}

{#snippet foodSurface()}
  {#if step>=5}{@render onionPieces()}{/if}
  {@render beefCubes()}
  {#if step>=10}<g transform="translate({step===10?trayOffset:0} 0)">{@render vegPieces(early,earlyFeed,ease(cook,.34,1))}</g>{/if}
  {#if step>=15}<g transform="translate({step===15?trayOffset:0} 0)">{@render vegPieces(late,lateFeed,ease(cook,.71,1))}</g>{/if}
{/snippet}

{#snippet vessel()}
  {@render pot('#897561')}
  <g transform="translate(160 93)">{@render oil(oilLevel*(1-stock))}</g>
  {#if step>=3}{@render panMarks(roast*(1-stock))}{/if}
  {#if stock>0}{@render liquid(stock,cook)}{/if}
  {#if step===3}{@render plateFor(searFeed,158,beefLip,59)}
  {:else if step===5}{@render plateFor(onionFeed,151,onionLip,49)}
  {:else if step===10 || step===15}<g transform="translate({trayOffset} 0)">{@render plateFor(step===10?earlyFeed:lateFeed,149,rootLip,53)}</g>{/if}
  {#if step>=3}{@render foodSurface()}{/if}
{/snippet}

{#snippet warming()}
  {@render burner(160,180,heat)}{@render vessel()}
  {#if step===1}
    <g transform="translate(160 93) scale(.72) translate(-160 -93)">{@render oilMeasure(oilTime-second,160,93)}</g>
    <g transform="translate({2*Math.sin(p*15)} 0)" opacity={ease(p,.69,.93)} fill="none" stroke="#ffdf8b" stroke-width="1.8"><path d="M100 93 q12 -4 23 -4 M143 101 q11 2 20 0 M189 88 q10 0 15 2"/></g>
  {:else if step===3}
    {@render bubbles(p,160,93,76,15,.54*ease(p,.22,.52))}
    {#each turns as i,j (i)}
      {@const t=part(p,.44+j*.152,.58+j*.152)}
      {#if t>0 && t<1}
        {@const grab=ease(t,0,.18)-ease(t,.80,1)}
        <g transform="translate({beef[i][0]+2} {beef[i][1]-11*Math.sin(Math.PI*t)-16*(1-grab)}) rotate({12*Math.sin(Math.PI*t)}) scale(.83)" opacity={Math.min(1,grab*3)}>{@render tongs(1-grab)}</g>
      {/if}
    {/each}
    <g transform="translate(149 79) scale(.8)">{@render steam(p,.48*roast)}</g>
  {/if}
{/snippet}

{#snippet braise()}
  {@render burner(160,180,heat)}{@render vessel()}
  {#if step>=6}
    {@const swell=1+.8*boil}
    <g transform="translate(160 93) scale({swell})">{@render bubbles(p,0,0,86/swell,19/swell,boil)}</g>
  {/if}
  <g transform="translate(142 77) scale(.78)">{@render steam(p,step===6?boil*.93:step===5?.26:lift*.62)}</g>
  {#if step===6 && p<.70}
    {@const f=pourClock-cup}
    <g opacity={(cup===0?1:ease(f,0,.06))*(1-ease(f,.92,1))}>{@render cupPour(f,190,49,180,94,'#986342',1,.84)}</g>
  {/if}
  {#if lift<1}
    <g transform="translate(160 93) scale(1.03 .80) translate(-146 -120)">{@render cover(lift,(1-lift)*(.34+.66*ease(p,.34,.9)))}</g>
    <g transform="translate(240 88) scale(.48 .64)">{@render steam(p,.83*(1-lift))}</g>
  {/if}
  {#if simmer}
    {@const elapsed=part(p,step===7?.46:.31,.96)}
    <g opacity={ease(p,step===7?.40:.26,step===7?.50:.37)}>{@render clock(57,44,step===16?'20 min':'30 min',elapsed)}</g>
  {/if}
  {#if step===17}
    <g transform="translate(174 101) translate(-171 -134)">{@render thermometer(mix(.678,.91,part(p,.25,.92)),'63°C')}</g>
  {/if}
{/snippet}

{#snippet rest()}
  {@const move=ease(p,.16,.51)}
  {@const elapsed=part(p,.53,.96)}
  <g transform="translate(14 3)">{@render counterBase(move,.28*(1-ease(p,.13,.33)))}
    <g transform={panToCounter(move)}><g transform="translate({-14+146*move} {-3-14*Math.sin(Math.PI*move)-2*move})">
      {@render vessel()}
      {@render bubbles(p,160,93,80,17,.26*(1-move))}
      <g transform="translate(149 78) scale(.78)">{@render steam(p,.59-.28*elapsed)}</g>
      {#if p<.16}<g transform="translate(3 -33)">{@render thermometer(mix(.91,.679,part(p,.012,.16)),'63°C')}</g>{/if}
    </g></g>
  </g>
  <g opacity={ease(p,.48,.60)}>{@render clock(57,55,'3 min+',elapsed)}</g>
{/snippet}

{#snippet serve()}
  {@const feed=part(p,.06,.88)}
  <g transform="translate(160 113) scale(1.53 1.19)">{@render bowl()}
    <ellipse rx="63" ry="13.6" fill={stockColor(1)} stroke="none" />
  </g>
  <g transform="translate(160 112) scale(.98 .83) translate(-160 -93)">{@render foodSurface()}</g>
  <g transform="translate(180 97) scale(.84)">{@render steam(p,.46)}</g>
  {@render plateFor(feed,157,58,39)}
  {#each garnish as leaf,i (leaf)}
    <g transform={feedPose(feed,157,58,39,(i-1.5)*.49,i%2-.5,i/3,160+leaf[0],111+leaf[1])}>
      <g transform="rotate({leaf[2]}) scale({leaf[3]})">{@render sprig()}</g>
    </g>
  {/each}
{/snippet}

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===3}{@render warming()}
  {:else if step===2}<BeefPrep step={2} progress={p} />
  {:else if step===4}
    <g transform="translate(246 48) scale(.42) translate(-160 -93)">{@render burner(160,180,heat)}{@render vessel()}{@render bubbles(p,160,93,75,16,.47)}<g transform="translate(155 80)">{@render steam(p,.63)}</g></g>
    <g transform="translate(-5 26) scale(.87)"><OnionPrep action="dice" progress={p} /></g>
  {:else if step===8 || step===9 || step===12 || step===13}<Roots {step} progress={p} />
  {:else if step===14}<LeekPrep step={10} progress={p} />
  {:else if step===18}{@render rest()}
  {:else if step===19}{@render serve()}
  {:else if step===5 || step===6 || step===7 || step===10 || step===11 || step===15 || step===16 || step===17}{@render braise()}
  {/if}
</g>
