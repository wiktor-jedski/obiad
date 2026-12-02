<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { paste } from './ChickenCouscousFood.svelte';
  import { pot, swirl, jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { pour } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { bubbling } from './ThaiCurryNoodleSoupFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { timer } from './PadThai.svelte';
  import { plate } from './PierogiFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { jug, juiceColor } from './ThaiGreenChickenSoupFood.svelte';
  import { ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { definitions, surface, bite, offsets, portions, stockColor } from './SalmonNoodleSoupFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const crystals=sites(13);
  const volume=$derived(step===5?ease(part(p,0,.49),.34,.80):1);
  const red=$derived(step===5?0:step===6?ease(p,.46,.91):1);
  const off=$derived(step===10?ease(p,.015,.235):0);
  const stir=$derived(step===6?part(p,.445,.936):step===10?part(p,.658,.939):0);
  const season=$derived(step===10?ease(stir,.07,.87):0);
  const broth=$derived(`rgb(${mix(223,205,red)-16*season} ${mix(182,117,red)-10*season} ${mix(106,71,red)-7*season})`);
  const intensity=$derived(step===5?ease(p,.46,.92):step===9?1-.84*ease(p,.025,.32):step===10?.16*(1-off):1);
  const heat=$derived(step===5?ease(p,.17,.48):step===9?1-.67*ease(p,.025,.32):step===10?.33*(1-off):1);
  const noodles=$derived(step===7?ease(p,.045,.36):1);
  const soft=$derived(step===7?ease(p,.32,.91):1);
  const transfer=$derived(part(p,.012,.51));
  const cooked=$derived(step===9?ease(p,.42,.78):Number(step>9));
  const probeX=160+portions[3][0]+offsets[4][0], probeY=110+portions[3][1]+offsets[4][1];
</script>

{#snippet curryPaste()}
  {#each [145,174] as x,i (x)}
    {@const f=part(p,i*.205,.233+i*.205)}
    {@const enter=ease(f,0,.20)}
    {@const tip=ease(f,.21,.43)}
    {@const fall=part(f,.38,.65)}
    {@const exit=ease(f,.66,.99)}
    {@const sx=x+19*(1-enter)}
    {@const sy=68-15*(1-enter)}
    {#if p>=i*.205 && f<1}<g transform="translate({sx+31*exit} {sy-7*exit}) rotate({-43*tip*(1-exit)}) scale(.83)" opacity={1-exit}>{@render spoon()}</g>{/if}
    {#if p>=i*.205 && red<1}<g transform="translate({sx-7*tip+16*red*Math.sin(4*Math.PI*stir+i)} {mix(sy-1,109+i*3,fall*fall)}) rotate({-29*tip*(1-fall)}) scale({.92+.83*red} {.86-.55*red})" opacity={1-red}>{@render paste()}</g>{/if}
  {/each}
{/snippet}

{#snippet noodlesAndSlices()}
  {#each offsets as delta,k (delta)}
    {#if k===0 || (step>=8 && k<4) || step>=9}
      {#each portions as pos,j (pos)}
        {@const adding=(step===8 && k>0 && k<4) || (step===9 && k===4)}
        {@const arriving=step===7 && k===0}
        {@const relax=arriving?soft:1}
        {@const rawX=(pos[0]+delta[0])*relax}
        {@const rawY=(pos[1]+delta[1])*relax}
        {@const a=stir*4*Math.PI}
        {@const dx=rawX*Math.cos(a)-rawY*4.9*Math.sin(a)}
        {@const dy=rawX/4.9*Math.sin(a)+rawY*Math.cos(a)}
        {@const tx=160+dx}
        {@const ty=110+dy}
        {@const u=adding?transfer:1}
        {@const order=k===4?j/3:((k-1)*4+j)/11}
        {@const pose=adding?feedPose(u,158,62,52,(pos[0]+delta[0])/57,(pos[1]+delta[1])/13,order,tx,ty):`translate(${arriving?mix(157+j*2,tx,noodles):tx} ${arriving?mix(56+j*1.9,ty,noodles):ty})`}
        <g transform={pose}>
          <g transform="rotate({arriving?-37*(1-noodles):adding?24*(1-ease(u,.24+order*.36,.43+order*.36)):0})">
            {@render bite(id,j,k,soft,cooked)}
          </g>
        </g>
      {/each}
    {/if}
  {/each}
  {#if step===7 && p<.48}
    {@const lift=ease(p,.363,.479)}
    <g transform="translate({mix(162,160,noodles)+25*lift} {mix(58,110,noodles)-36*lift}) rotate(6) scale(.71)" opacity={1-lift}>{@render tongs(ease(p,.335,.392))}</g>
  {/if}
{/snippet}

{#snippet seasonOffHeat()}
  {@const lime=part(p,.215,.41)}
  {@const soy=part(p,.387,.55)}
  {@const sugar=part(p,.525,.687)}
  {@const drain=ease(lime,.325,.69)}
  {@const tilt=(62*ease(lime,.03,.325)+20*drain)*(1-ease(lime,.74,.91))}
  {@const slope=Math.tan(tilt*Math.PI/180)*.58/.66}
  {@const y=38+22*tilt/82}
  {#if p>=.215 && lime<1}
    {@const exit=ease(lime,.78,1)}
    <g transform="translate({157+52*exit} {y-24*exit}) rotate({-tilt}) scale(.58 .66) translate(40 45)" opacity={ease(lime,0,.07)-exit}>
      {@render jug(id+'-juice',drain===1?34:Math.max(14+1.5*slope,-32+28*slope),drain===1?0:slope,juiceColor)}
    </g>
    {@render jet(lime,.325,.68,157,y,151,110,juiceColor,4.4)}
  {/if}
  {#if p>=.387 && soy<1}
    {@const tip=ease(soy,.18,.37)}
    {@const out=ease(soy,.78,1)}
    <g transform="translate({173+24*out} {68-23*out}) rotate({-39*tip}) scale(.94)" opacity={ease(soy,0,.13)-out}>
      {@render spoon()}<ellipse rx={12*(1-ease(soy,.34,.65))} ry={5*(1-ease(soy,.34,.65))} transform="rotate(-20)" fill="#493026" stroke="none"/>
    </g>
    {@render jet(soy,.32,.65,168,72,168,111,'#563528',3.4)}
  {/if}
  {#each [151,168] as x,i (x)}
    {@const dose=ease(i?soy:lime,.40,.73)}
    {#if dose>0 && season<1}<path d="M{x-9} 111 q6 -5 14 -.9 t10 -.4" pathLength="1" stroke-dasharray="{dose} 2" fill="none" stroke={i?'#613926':juiceColor} stroke-width="3.5" opacity={.88*(1-season)}/>{/if}
  {/each}
  {#if p>=.525 && season<1}
    {@const tilt=ease(sugar,.17,.44)}
    {@const exit=ease(sugar,.80,1)}
    {#if sugar<1}<g transform="translate({152+29*exit} {66-21*exit}) rotate({-45*tilt}) scale(.63)" opacity={ease(sugar,0,.10)-exit}>{@render spoon()}</g>{/if}
    {#each crystals as d (d.i)}
      {@const fall=part(sugar,.28+d.i*.026,.48+d.i*.026)}
      <path d="m-1.6 0 .7 -1.5 2 .3 .2 1.7 -1.5 .6Z" transform="translate({mix(151+d.x*4-4*tilt,144+7*d.x,fall)} {mix(64+d.y*1.9,111+2.7*d.y,fall*fall)}) rotate({d.angle})" fill={d.i%2?'#b48249':'#d2a467'} stroke="#927040" stroke-width=".45" opacity={(1-season)*ease(sugar,0,.10)}/>
    {/each}
  {/if}
{/snippet}

{@render definitions(id)}
<g transform="translate({160-93*off} 110) scale({1-.12*off}) translate(-160 -110)">
  {@render burner(160,182,heat)}
  <g transform="translate({165*off} {-14*Math.sin(Math.PI*off)})">
    {@render pot('#88786b')}
    {#if volume>0}{@render surface(mix(169,160,volume),110+4*(1-volume),77.5*Math.sqrt(volume),19.6*Math.sqrt(volume),broth,red)}{/if}
    {#if (step===8 || step===9) && transfer<1}
      <g transform={tipPose(transfer,158,62,52,67)} opacity={1-ease(transfer,.81,1)}>{@render plate()}</g>
    {/if}
    {#if step>=7}{@render noodlesAndSlices()}{/if}
    {@render bubbling(p*(step===9?2.2:4.1),intensity,step===10?1-off:intensity)}
    <g opacity={step===5?intensity:step===9?.57:step===10?.43:.83}>{@render steam(205,89,p)}</g>
    {#if step===5}{@render pour(part(p,0,.49),174,58,112,stockColor,.97)}
    {:else if step===6}{@render curryPaste()}
    {:else if step===9}<g transform="translate({probeX-171} {probeY-134})">{@render thermometer(p,'63°C')}</g>
    {:else if step===10}{@render seasonOffHeat()}{/if}
    {#if step===6 || step===10}
      {@const enter=step===6?.416:.635}
      {@const reach=ease(p,enter,enter+.059)-ease(p,.937,.99)}
      {#if reach>0}
        {@render swirl(stir,step===6?'#af432a':'#e4ad68',Math.sin(stir*Math.PI)*.85)}
        <g opacity={Math.min(1,reach*5)}><WoodenSpoon x={160+35*Math.sin(stir*4*Math.PI)+26*(1-reach)} y={110-8*Math.cos(stir*4*Math.PI)-39*(1-reach)} angle={19+16*Math.sin(stir*4*Math.PI)}/></g>
      {/if}
    {/if}
  </g>
</g>
{#if step>=7 && step<=9}
  {@const start=step===7?.37:.449}
  <g opacity={ease(p,start,start+.055)}>{@render timer(step===7?'8 min':step===8?'2 min':'~3 min',part(p,start,.93))}</g>
{/if}
