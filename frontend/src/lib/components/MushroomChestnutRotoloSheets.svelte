<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { pourWater } from './MejadraKitchen.svelte';
  import { steam, bubbles, plate } from './PierogiFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { sheet } from './VeganLasagnaFood.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { bit, spoonful, cylinder, spiral } from './MushroomChestnutRotoloFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const sheets=[0,1,2], xs=[74,160,246];
  const ice=[[-42,-2],[25,-7],[-27,7],[43,5],[-5,-8]];
  const boardY=132, rollY=boardY-24;
  const px=(i:number)=>90+7*(i-1), py=(i:number)=>118+(i-1)*1.5;
  const bx=(i:number)=>234+(i-1)*7, by=(i:number)=>120+(i-1)*1.5;
</script>

{#snippet pot()}
  <g transform="translate(90 119) scale(.93) translate(-160 -112)">{@render burner(160,170,.82)}<SoupVessel fill="#a2c6c6"/>{@render bubbles(p,1)}<g transform="translate(160 93)">{@render steam(p,.69)}</g></g>
{/snippet}
{#snippet iceBowl(x:number,y:number,water:number,cubes:number)}
  <g transform="translate({x} {y}) scale(.94)">{@render bowl()}
    {#if water>0}<ellipse rx={63*Math.sqrt(water)} ry={13.3*Math.sqrt(water)} fill="#b1d5dc" stroke="none"/>{/if}
    {#if step===18 && p>=.39 && cubes<1}<g transform={tipPose(cubes,-6,-53,28,71)} opacity={ease(p,.39,.42)*(1-ease(cubes,.80,1))}>{@render bowl()}</g>{/if}
    {#each ice as c,i (c)}
      {#if step!==18 || p>=.39}<g transform={feedPose(cubes,-6,-53,28,c[0]/42,c[1]/8,i/4,c[0],c[1])} opacity={step===18?ease(p,.39,.42):1}><g transform="rotate({(i%3-1)*13})">
        <path d="m-7 -4 5 -4 9 1 1 8 -5 4 -9 -1Z" fill="#d5eced" stroke="#80aeb8" stroke-width="1.2"/>
        <path d="m-7 -4 8 1 6 -4m-6 4 2 8" stroke="#f9fcf1" stroke-width="1.35" fill="none"/>
      </g></g>{/if}
    {/each}
  </g>
{/snippet}
{#snippet wetSheet(soft:number,depth:number,curl=0)}
  <g opacity={1-.43*depth}>
    {#if curl>0}
      <!-- Shear both ends about the closed tong jaws, so the sheet bends without a seam. -->
      {#each [-1,1] as side (side)}
        <g transform="translate(12 0) skewY({side*27*curl}) translate(-12 0)"><g clip-path="url(#{id}-bend{side})">{@render sheet(soft)}</g></g>
      {/each}
    {:else}{@render sheet(soft)}{/if}
  </g>
  {#if depth>0}<path d="M-30 2q6 -2 14 -.5m27 1q8 2 15 -.5" fill="none" stroke="#deeeee" stroke-width="2.1" opacity={depth*.9}/>{/if}
{/snippet}
{#snippet waterStation()}
  {@const fill=step===18?ease(p,.12,.43):1}
  {@render pot()}{@render iceBowl(234,121,fill,step===18?part(p,.42,.90):1)}
  {#if step===18}{@render pourWater(part(p,0,.62),221,120)}
  {:else if step===19}
    {@const lower=part(p,.04,.68)}
    <g transform="translate(139 63) scale(.66 .48)" opacity={1-ease(lower,.84,1)}>{@render plate()}</g>
    {#each sheets as i (i)}
      {@const slide=ease(lower,i*.22,i*.22+.40)}
      {@const soften=ease(p,.45+i*.07,.81+i*.02)}
      <g transform="translate({mix(139+(i-1)*4,px(i),slide)} {mix(61-i*2.7,py(i),slide)-15*Math.sin(slide*Math.PI)}) rotate({mix(-6,-7+i*6,slide)}) scale(.91 {mix(.79,.62,slide)})">{@render wetSheet(soften,ease(slide,.87,1))}</g>
    {/each}
    {#if p>.58}<g opacity={ease(p,.58,.72)}>{@render clock(263,45,'≈2 min',part(p,.6,.95))}</g>{/if}
  {:else}
    {@const time=3*part(p,.025,.94)}
    {@const k=Math.min(2,Math.floor(time))}
    {@const f=time-k}
    <defs>
      <clipPath id="{id}-bend-1"><rect x="-50" y="-20" width="62" height="40"/></clipPath>
      <clipPath id="{id}-bend1"><rect x="12" y="-20" width="38" height="40"/></clipPath>
    </defs>
    {#each sheets as i (i)}
      {@const carry=ease(time,i+.20,i+.78)}
      {@const lift=Math.sin(carry*Math.PI)}
      <g transform="translate({mix(px(i),bx(i),carry)} {mix(py(i),by(i),carry)-52*lift}) rotate({-7+i*6}) scale(.91 {.62+.40*lift})">{@render wetSheet(1,1-ease(lift,0,.22),lift)}</g>
      {#if lift>.45}<path d="M{mix(px(i),bx(i),carry)-12} {mix(py(i),by(i),carry)-41*lift}v3" fill="none" stroke="#91b8bd"/>{/if}
    {/each}
    {@const carry=ease(f,.20,.78)}
    {@const reset=ease(f,.83,1)}
    <g transform="translate({mix(mix(px(k),bx(k),carry)+11,px(Math.min(k+1,2))+11,reset)} {mix(mix(py(k),by(k),carry)-52*Math.sin(carry*Math.PI)-2-15*(1-ease(f,.01,.15)),py(Math.min(k+1,2))-17,reset)-22*Math.sin(reset*Math.PI)}) scale(.64)" opacity={1-ease(p,.94,.99)}>{@render tongs(1-ease(f,.03,.19)+ease(f,.77,.84))}</g>
  {/if}
{/snippet}
{#snippet cloth(wet=0)}
  <g transform="translate(157 132) scale(2.42 2.38)">{@render towel(wet)}</g>
{/snippet}
{#snippet flat()}
  <g transform="scale(2.72 .85) rotate(-90)">{@render sheet(1)}</g>
{/snippet}
{#snippet drySheets()}
  {@const move=ease(p,0,.20)}
  {@const time=3*part(p,.19,.95)}
  <g opacity={1-ease(move,0,.65)}>{@render pot()}</g>
  <g opacity={ease(move,.55,1)}>{@render cloth(.23*part(time,0,3))}</g>
  {@const cy=121-69*move}
  {@render iceBowl(234,cy,1,1)}
  {#each sheets as i (i)}
    {@const peel=ease(time,i+.04,i+.42)}
    {@const place=ease(time,i+.26,i+.87)}
    {@const x=mix(bx(i),xs[i],place)}
    {@const y=mix(by(i)+cy-121,boardY,place)-24*Math.sin(peel*Math.PI)-18*Math.sin(place*Math.PI)}
    <g transform="translate({x} {y}) rotate({mix(-7+i*6,-90,place)-15*Math.sin(peel*Math.PI)}) scale({mix(.91,.85,place)} {mix(.62,2.72,place)})">{@render wetSheet(1,1-ease(peel,0,.14))}</g>
  {/each}
{/snippet}
{#snippet spreadFood(amount:number)}
  {#if amount>0}
    <path d="M-20 27q-4 -1 -2 -5l2 {-36*amount}q7 -4 17 -2q10 -3 23 0l1 {38*amount}q1 7 -8 6q-18 2 -33 -1Z" fill="#8e6d50" stroke="#7a5a43" stroke-width="1.15"/>
    {#each [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14] as j (j)}
      {@const row=Math.floor(j/3)}
      {#if amount>row*.19}<g transform="translate({(j%3-1)*12+row%2*2} {23-row*7.6}) rotate({j*19%46-20}) scale(.70 .60)">{@render bit(j%4===0?'nut':j%3?'wild':'wet',j,1)}</g>{/if}
    {/each}
  {/if}
{/snippet}
{#snippet fillSheets()}
  {@const time=3*part(p,.015,.96)}
  {@const i=Math.min(2,Math.floor(time))}
  {@const f=time-i}
  {@const load=ease(f,.07,.17)}
  {@const carry=ease(f,.18,.42)}
  {@const spread=ease(f,.43,.81)}
  {@const back=ease(f,.83,1)}
  {@render cloth(.18)}
  <g transform="translate(82 52) scale(.63 .68)">{@render bowl()}{#each [-27,-8,17,34] as x,j (x)}<g transform="translate({x} {-4+j%2*4}) scale({.88-.09*time})">{@render spoonful()}</g>{/each}</g>
  {#each sheets as j (j)}<g transform="translate({xs[j]} {boardY})">{@render flat()}{@render spreadFood(ease(time,j+.43,j+.81))}</g>{/each}
  {@const sx=mix(mix(82,xs[i]+7*Math.sin(spread*Math.PI*3),carry),82,back)}
  {@const sy=mix(mix(50,boardY+21-34*spread,carry)-17*Math.sin(carry*Math.PI),51,back)-24*Math.sin(back*Math.PI)}
  <g transform="translate({sx} {sy}) rotate({-10*spread}) scale(.70)" opacity={1-ease(p,.95,.99)}>{@render spoon()}
    {#if load>0 && spread<1}<g transform="scale({.78*load*(1-spread)})">{@render spoonful()}</g>{/if}
  </g>
{/snippet}
{#snippet rollSheets()}
  {@const time=3*part(p,.025,.95)}
  {@render cloth(.18)}
  {#each sheets as i (i)}
    {@const roll=ease(time,i+.06,i+.90)}
    {@const near=mix(34,-25,roll)}
    <g transform="translate({xs[i]} {boardY})">
      <clipPath id="{id}-laid{i}"><rect x="-38" y="-41" width="76" height={Math.max(0,41+near)}/></clipPath>
      {#if roll<1}<g clip-path="url(#{id}-laid{i})">{@render flat()}{@render spreadFood(1)}</g>{/if}
      {#if roll>0}<g transform="translate(0 {near}) scale(1 {.10+.90*Math.sqrt(roll)})">{@render cylinder(51)}
        <path d="M-22 {8*Math.cos(roll*10)}q23 -3 44 0" fill="none" stroke="#dcaf66" stroke-width="1.3"/>
      </g>{/if}
    </g>
  {/each}
{/snippet}
{#snippet halve()}
  {@const time=3*part(p,.035,.92)}
  {@const index=Math.min(2,Math.floor(time))}
  {@const f=time-index}
  {@render cloth(.18)}
  {#each sheets as i (i)}
    {@const split=time>=i+.54}
    {@const space=ease(time,i+.54,i+.85)}
    <g transform="translate({xs[i]} {rollY})">
      <defs><clipPath id="{id}-l{i}"><rect x="-36" y="-23" width="36" height="46"/></clipPath><clipPath id="{id}-r{i}"><rect y="-23" width="40" height="46"/></clipPath></defs>
      {#if !split}{@render cylinder(51)}
      {:else}<g transform="translate({-7*space} {2*space})"><g clip-path="url(#{id}-l{i})">{@render cylinder(51)}</g>
        <g transform="scale({.42*space} 1)">{@render spiral()}</g>
      </g><g transform="translate({7*space} {-1.5*space})"><g clip-path="url(#{id}-r{i})">{@render cylinder(51)}</g></g>{/if}
    </g>
  {/each}
  {@const down=ease(f,.04,.54)-ease(f,.60,.81)}
  <g opacity={1-ease(p,.92,.99)}><ChefKnife transform="translate({mix(xs[index],xs[Math.min(2,index+1)],ease(f,.80,1))} {rollY-23+38*down}) rotate(-90) scale(.57) translate(48 22)"/></g>
{/snippet}

{#if step<=20}{@render waterStation()}{:else if step===21}{@render drySheets()}{:else if step===22}{@render fillSheets()}{:else if step===23}{@render rollSheets()}{:else if step===24}{@render halve()}{/if}
