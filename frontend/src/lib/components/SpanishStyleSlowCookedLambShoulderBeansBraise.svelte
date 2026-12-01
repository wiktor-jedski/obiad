<svelte:options namespace="svg" />
<script module lang="ts">
  import { casserole, aromatic, garlicFace, garlicPositions, roots, pulses, pulse, scores, shoulder } from './SpanishStyleSlowCookedLambShoulderBeansFood.svelte';
  const vegetableBatch=[...roots,...garlicPositions.map((_,j)=>({i:roots.length+j,x:j===0?-.47:.59,y:.65,angle:j===0?18:-21}))];
  import { part, ease, mix, bowl } from './ZucchiniKitchen.svelte';
  import { point } from './MolassesBakedBeansFood.svelte';
  export { potBed, additions, halfGarlic };
</script>
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, measuringCup } from './CarbonaraFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { pan,clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { oil } from './BeefBourguignonFood.svelte';
  import { stream, bubbles, lid } from './OssobucoFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const stockColor='#dbb977';
</script>

{#snippet halfGarlic(soft:number)}
  <path d="M-34 -1Q-32 19 -11 23Q12 30 27 16Q34 10 34 -1Z" fill="#d5c4a4" stroke="#a08c73"/>
  {@render garlicFace(soft)}
{/snippet}
{#snippet rootPiece(i:number,soft:number)}
  {#if i>=roots.length}<g transform="scale(.41 .40)">{@render halfGarlic(soft)}</g>
  {:else}{@render aromatic(i,soft)}{/if}
{/snippet}
{#snippet potBed(stock:number,roast=0)}
  {@render casserole(stock,roast)}
  {#each roots as s (s.i)}<g transform="translate({70*s.x} {13*s.y}) rotate({s.angle}) scale(.89)" opacity={1-.16*stock}>{@render rootPiece(s.i,1)}</g>{/each}
  {#each garlicPositions as pos,i (pos)}<g transform="translate({pos[0]} {pos[1]}) rotate({pos[2]})">{@render rootPiece(roots.length+i,1)}</g>{/each}
{/snippet}
{#snippet additions(roast:number,angle=0)}
  {#each pulses as s (s.i)}<g transform="translate({73*(s.x*Math.cos(angle)-s.y*Math.sin(angle))} {15*(s.y*Math.cos(angle)+s.x*Math.sin(angle))}) rotate({s.angle+angle*28})">{@render pulse(s.i,roast)}</g>{/each}
{/snippet}
{#snippet stirring(t:number,cx:number,cy:number,sx=46,sy=10)}
  {#if t>0 && t<1}
    {@const theta=t*4*Math.PI}
    <g opacity={ease(t,0,.09)-ease(t,.90,1)}><WoodenSpoon x={cx+sx*Math.sin(theta)} y={cy+sy*Math.cos(theta)-29*(1-ease(t,0,.10))-26*ease(t,.90,1)} angle={30+14*Math.sin(theta)}/></g>
  {/if}
{/snippet}
{#snippet dampLid(raised:number)}
  {#if raised<1}<g transform="translate({15*raised} {-2-68*raised}) rotate({-14*raised}) scale(.84 .86)" opacity={1-ease(raised,.65,1)}>{@render lid()}</g>{/if}
{/snippet}
{#snippet boardPlate(x:number,y:number,scale:number)}<g transform="translate({x} {y}) scale({scale})">{@render plate()}</g>{/snippet}
{#snippet shoulderAt(x:number,y:number,s:number,cook:number,immersion=0)}
  <g transform="translate({x} {y}) scale({s})">
    {#if immersion>0}
      <clipPath id="{id}-stockline"><path d="M-90 -55H90V{35-27*immersion}Q0 {35-15*immersion} -90 {35-27*immersion}Z"/></clipPath>
    {/if}
    <g clip-path={immersion>0?`url(#${id}-stockline)`:undefined}>{@render shoulder(id,scores.length,1,cook)}</g>
  </g>
{/snippet}

{#if step===11}
  {@const t=.31*part(p,.035,.68)}
  {@const warm=ease(p,.16,.91)}
  {@render burner(150,181,.10+.74*warm)}{@render pan(150,111,'#8e7964')}
  <g transform="translate(150 111) scale(.90 .94)">{@render oil(ease(t,.047,.212))}
    {#if warm>0}<path d="M-49 -1q6 -4 13 -4m32 16q9 2 17 .5m14 -16q10 -1 16 1" stroke="#fff0bb" fill="none" opacity={warm*(.6+.34*Math.sin(16*p))} stroke-width="1.7"/>{/if}
  </g><g transform="translate(-9 -9)">{@render oilBottle(t)}</g>
{:else if step===12}
  {@const tip=ease(p,.03,.20)-ease(p,.39,.50)}
  {@const gone=ease(p,.38,.53)}
  {@const soft=ease(p,.42,.90)}
  {@const stir=part(p,.37,.93)}
  {@const angle=4*Math.PI*stir}
  {@const lipX=114-90*gone}
  {@const lipY=65-38*gone}
  {@render burner(150,181,.84)}<g transform="translate(150 111)">{@render casserole(0)}</g>
  {#if gone<1}<g transform="translate({lipX} {lipY}) rotate({34*tip}) scale(.62) translate(-71 0)" opacity={1-gone}>{@render bowl()}</g>{/if}
  {#each vegetableBatch as s (s.i)}
    {@const at=.14+.15*s.i/(roots.length+2)}
    {@const slip=ease(p,at-.08,at)}
    {@const fall=part(p,at,at+.135)}
    {@const from=point(lipX,lipY,.62,34*tip,(-71+s.x*52)*(1-slip),8*s.y*(1-slip))}
    {@const gar=s.i>=roots.length?garlicPositions[s.i-roots.length]:null}
    {@const dx=gar?gar[0]/70:s.x}
    {@const dy=gar?gar[1]/13:s.y}
    <g transform="translate({mix(from[0],150+70*(dx*Math.cos(angle)-dy*Math.sin(angle)),fall)} {mix(from[1],111+13*(dx*Math.sin(angle)+dy*Math.cos(angle)),fall*fall)}) rotate({s.angle+34*tip*(1-fall)+15*Math.sin(angle)}) scale({mix(.62,gar?1:.89,fall)})">{@render rootPiece(s.i,soft)}</g>
  {/each}
  {@render stirring(stir,150,111)}
  {#if soft>0}<g opacity={soft*.68}>{@render steam(111,91,p)}{@render clock(242,48,'5 min',soft)}</g>{/if}
{:else if step===13}
  {@const pour=part(p,.025,.66)}
  {@const level=ease(pour,.22,.79)}
  {@const boil=ease(p,.52,.86)}
  {@render burner(150,181,.84)}<g transform="translate(150 111)">{@render potBed(level)}</g>
  {#if pour<1}
    {@const tip=ease(pour,.04,.22)-ease(pour,.79,.96)}
    <g opacity={1-ease(pour,.83,1)}>
      {@render stream(170,58,161,111,stockColor,4.8,ease(pour,.20,.27)-ease(pour,.73,.81))}
      <g transform="translate(170 58) rotate({-61*tip}) scale(.90) translate(27 25)">
        <g class="stock-measure">{@render measuringCup(1-level,stockColor)}</g>
        <g fill="#425e5d" stroke="none" text-anchor="end" font-family="system-ui,sans-serif" font-size="7" font-weight="700"><text x="6" y="-16">500 ml</text><text x="6" y="2">250</text></g>
      </g>
    </g>
  {/if}
  {#if boil>0}{@render bubbles(p,150,111,73,14,boil)}<g opacity={boil}>{@render steam(102,95,p)}{@render steam(169,91,p+.21)}</g>{/if}
{:else if step===14 || step===19}
  {@const baking=step===19}
  {@const settle=ease(p,baking?.065:.075,baking?.34:.32)}
  {@const cover=baking?0:ease(p,.33,.52)}
  {@const inRack=ease(p,baking?.38:.54,baking?.58:.73)}
  {@const door=1-ease(p,baking?.59:.74,baking?.69:.85)+(baking?ease(p,.80,.88):0)}
  {@const out=baking?ease(p,.885,.985):0}
  {@const near=1-inRack+out}
  {@const cooked=baking?.65+.35*ease(p,.65,.82):.65*ease(p,.78,.96)}
  {@const cx=mix(baking?110:150,160,inRack)}
  {@const cy=mix(baking?126:111,94,inRack)+21*out}
  {@const size=mix(baking?.84:1,.46,inRack)+.54*out}
  {@const lx=baking?mix(244,110,settle):mix(210,150,settle)}
  {@const ly=baking?mix(137,126-.84*11,settle)-49*Math.sin(settle*Math.PI):mix(45,113,settle)-6*Math.sin(settle*Math.PI)}
  {#snippet assembly()}
    {@render potBed(1,cooked)}{#if baking}{@render additions(cooked)}{/if}
    {#if settle===1}{@render shoulderAt(0,baking?-11:2,baking?.89:.82,cooked,baking?0:1)}{/if}
    {#if !baking && cover>0}{@render dampLid(1-cover)}{/if}
  {/snippet}
  <g opacity={1-near}>
    <KitchenOven setting="150°C" timing={baking?'1 h 30 min':'2 h'} heat={1} {door}>
      {#if near===0}<g transform="translate({cx} {cy}) scale({size})">{@render assembly()}</g>{/if}
    </KitchenOven>
  </g>
  {#if baking && inRack<1}<g opacity={1-inRack}>{@render boardPlate(244,150,.75)}</g>{/if}
  {#if !baking && inRack<1}<g opacity={1-inRack}>{@render burner(150,181,.6*(1-cover))}</g>{/if}
  {#if near>0}<g transform="translate({cx} {cy}) scale({size})">{@render assembly()}</g>{/if}
  {#if settle<1}{@render shoulderAt(lx,ly,baking?mix(.80,.89*.84,settle):mix(.95,.82,settle),baking?.65:0,baking?0:ease(settle,.73,1))}{/if}
  {#if p<(baking?.39:.35)}<g transform="translate({lx+14} {ly-14-26*ease(p,baking?.34:.32,baking?.39:.35)}) rotate({baking?0:23}) scale(.75)" opacity={1-ease(p,baking?.34:.32,baking?.39:.35)}>{@render tongs(1-ease(p,0,.06)+ease(p,baking?.33:.31,baking?.37:.34))}</g>{/if}
  {#if out>0}<g opacity={out}>{@render steam(124,85,p)}{@render steam(184,88,p+.32)}</g>{/if}
{:else if step===17}
  {@const raise=ease(p,.045,.36)}
  {@const across=ease(p,.43,.84)}
  {@const lx=mix(110,244,across)}
  {@const ly=mix(126+.84*2,137,across)-48*Math.sin(across*Math.PI)}
  {@render boardPlate(244,150,.75)}
  <g transform="translate(110 126) scale(.84)">{@render potBed(1,.65)}</g>
  {@render shoulderAt(lx,ly,mix(.82*.84,.80,across),.65,1-ease(across,0,.20))}
  <g transform="translate(110 126) scale(.84)">{@render dampLid(raise)}</g>
  {#if raise>0}<g opacity={raise*.76}>{@render steam(86,106,p)}</g>{/if}
  {#if p>.31 && p<.98}<g transform="translate({lx+14} {ly-14-32*(1-ease(p,.32,.43))-32*ease(p,.85,.98)}) scale(.77)" opacity={ease(p,.31,.38)-ease(p,.89,.98)}>{@render tongs(1-ease(p,.37,.44)+ease(p,.84,.91))}</g>{/if}
{:else if step===18}
  {@const tip=36*(ease(p,.045,.22)-ease(p,.49,.59))}
  {@const off=ease(p,.49,.64)}
  {@const stir=part(p,.48,.96)}
  {@const angle=stir*4*Math.PI}
  {@const lipX=123+50*off}
  {@const lipY=68-49*off}
  {@render boardPlate(244,150,.75)}{@render shoulderAt(244,137,.80,.65)}
  <g transform="translate(110 126) scale(.84)">{@render potBed(1,.65)}</g>
  {#if off<1}<g transform="translate({lipX} {lipY}) rotate({tip}) scale(.72) translate(-71 0)" opacity={1-off}>{@render bowl()}</g>{/if}
  {#each pulses as s (s.i)}
    {@const at=.13+.22*(1-s.x)/2}
    {@const slip=ease(p,at-.09,at)}
    {@const fall=part(p,at,at+.16)}
    {@const start=point(lipX,lipY,.72,tip,(-71+53*s.x)*(1-slip),8*s.y*(1-slip))}
    <g transform="translate({mix(start[0],110+.84*73*(s.x*Math.cos(angle)-s.y*Math.sin(angle)),fall)} {mix(start[1],126+.84*15*(s.y*Math.cos(angle)+s.x*Math.sin(angle)),fall*fall)}) rotate({s.angle+tip*(1-fall)+15*Math.sin(angle)}) scale({mix(.72,.84,fall)})">{@render pulse(s.i,.65*ease(stir,0,.8))}</g>
  {/each}
  {@render stirring(stir,110,126,40,9)}
{/if}

<style>
  .stock-measure :global(text) { display: none; }
</style>
