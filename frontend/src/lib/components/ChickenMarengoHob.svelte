<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { casserole, oil } from './BeefBourguignonFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { oilBottle, steam, cover, thermometer } from './ChickenCouscousTools.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { stockCube } from './CreamyCornSoupRecipeFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { minutes, sites } from './MejadraKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { red, joints, caps, olives, chicken, gravy, cap, kalamata } from './ChickenMarengoFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const crumbs=sites(33);
  const rawPlate=[[218,37],[267,37],[214,52],[264,52]];
  const coatOrder=[0,.26,.83,.57];
  const points=[[-44,-8],[27,-10],[24,10],[-49,11]];
  const oilTime=$derived(step===3?.31*part(p,0,.28):.31);
  const fry=$derived(step===3?part(p,.59,.925):1);
  const addCaps=$derived(step===3?part(p,.28,.59):1);
  const addOlives=$derived(step===7?part(p,.015,.51):1);
  const stir=$derived(step===3?fry:step===7?part(p,.51,.925):0);
  const angle=$derived(2*Math.PI*stir);
  const pour=$derived(step===5?part(p,.204,.77):step>5?1:0);
  const segment=$derived(Math.min(2,Math.floor(pour*3)));
  const along=$derived(ease(pour*3-segment));
  const hitX=$derived(160+mix(points[segment][0],points[segment+1][0],along));
  const hitY=$derived(93+mix(points[segment][1],points[segment+1][1],along));
  const simmer=$derived(step===9?ease(p,.12,.31):0);
</script>

{@render casserole(step===3?.75*ease(p,0,.13):step===9?.70-.46*ease(p,.10,.26):.70,'#7c634d')}
<g transform="translate(160 93)">
  <g opacity=".46">{@render oil(ease(oilTime,.065,.201))}</g>
  {#if pour>0}
    <clipPath id="{id}-pool"><ellipse cx={-44*(1-pour)} cy={-8*(1-pour)} rx={144*Math.sqrt(pour)} ry={35*Math.sqrt(pour)}/></clipPath>
    <g clip-path="url(#{id}-pool)">{@render gravy()}</g>
  {/if}
</g>
{#if step===3 && addCaps<1}
  <g transform={tipPose(addCaps,111,51,43,86)}>{@render plate()}</g>
{/if}
{#each caps as c,i (c)}
  {@const theta=step===3?angle:step===7?.16*Math.sin(angle):0}
  {@const x=160+c[0]*Math.cos(theta)-c[1]*4*Math.sin(theta)}
  {@const y=93+c[1]*Math.cos(theta)+c[0]*.25*Math.sin(theta)}
  <g transform={feedPose(addCaps,111,51,43,(i%4-1.5)*.49,(Math.floor(i/4)-.5)*1.3,i/7,x,y)}>{@render cap(i,fry)}</g>
{/each}
{#if step===3}
  <g transform="translate(160 93) scale(.86) translate(-159 -120)">{@render oilBottle(oilTime)}</g>
{/if}

{#if step>=4}
  {#if step===4 && p<.48}
    <g transform="translate({241+101*ease(p,.425,.48)} {45-50*ease(p,.425,.48)}) scale(.71 .84)">{@render plate()}</g>
  {/if}
  {#each joints as j,i (j)}
    {@const loading=step===4?4*part(p,.015,.425)-i:1}
    {@const move=ease(loading,.15,.86)}
    {@const turning=step===4?4*part(p,.47,.928)-i:1}
    {@const flip=ease(turning,.16,.84)}
    {@const x=mix(rawPlate[i][0],160+j[0],move)}
    {@const y=mix(rawPlate[i][1],93+j[1],move)-20*Math.sin(move*Math.PI)-11*Math.sin(flip*Math.PI)}
    {@const brown=step===4?.30*ease(p,.425,.47)+.70*ease(flip,.46,.60):1}
    {@const coat=step===5?ease(pour,coatOrder[i],coatOrder[i]+.13):step>5?1:0}
    <g transform="translate({x} {y}) rotate({j[2]}) scale({mix(.49,.67,move)} {mix(.39,.48,move)*Math.cos(Math.PI*flip)})">{@render chicken(id,brown,coat)}</g>
    {#if step===4 && ((loading>0 && loading<1) || (turning>0 && turning<1))}
      {@const f=loading<1?loading:turning}
      {@const grip=ease(f,.04,.16)-ease(f,.85,.98)}
      <g transform="translate({x-8} {y-2-10*(1-grip)}) rotate({loading<1?33:6}) scale(.72)" opacity={ease(f,0,.05)-ease(f,.94,1)}>{@render tongs(1-grip)}</g>
    {/if}
  {/each}
{/if}

{#if step===5}
  {@const tilt=ease(p,.02,.17)-ease(p,.79,.92)}
  {@const leave=ease(p,.83,.98)}
  {@const x=hitX+4}
  {@const y=39-5*(1-tilt)}
  {@const head=ease(p,.16,.204)}
  {@const flow=ease(p,.16,.198)-ease(p,.76,.80)}
  {#if flow>0}
    <path d="M{x} {y} Q{x-3} {y+14} {mix(x,hitX,head)} {mix(y,hitY,head)}" fill="none" stroke={red} stroke-width={6*flow}/>
    <path d="M{x-.5} {y} Q{x-4} {y+16} {mix(x,hitX,head)-.5} {mix(y,hitY,head)}" fill="none" stroke="#e87846" stroke-width={1.7*flow}/>
  {/if}
  {#if leave<1}<g transform="translate({x+73*leave} {y-65*leave}) rotate({-68*tilt}) scale(.90) translate(27 25)">{@render measuringCup(.94*(1-pour),red)}</g>{/if}
{/if}

{#if step===6 || step===7}
  {@const t=step===6?p:1}
  {@const lift=ease(t,.15,.34)}
  {@const crumble=part(t,.36,.74)}
  {@const cx=mix(112,164,lift)}
  {@const cy=mix(58,45,lift)-8*Math.sin(lift*Math.PI)}
  {@const edge=13-26*crumble}
  {#if step===6 && lift<1}
    <g transform="translate({112-115*lift} {69-24*lift}) rotate(59) scale(1.10)">{@render spoon()}</g>
  {/if}
  {#if crumble<1}
    <g transform="translate({cx} {cy})">
      <clipPath id="{id}-crack"><path d="M-14 -14 H14 V{edge+1} l-5 -2 -5 1 -3 -1.5 -4 2 -4 -1 -7 2Z"/></clipPath>
      <g clip-path="url(#{id}-crack)"><g transform="scale(1.65)">{@render stockCube()}</g>
        <path d="M-9 5 l5 -2 -1 -4 4 2 3 -4 5 1" stroke="#694c32" stroke-width="1.7" fill="none" opacity={ease(t,.29,.40)}/>
      </g>
    </g>
  {/if}
  {#each crumbs as s (s.i)}
    {@const release=.36+.38*s.i/(crumbs.length-1)}
    {@const drop=part(t,release,release+.16)}
    {@const remain=step===7?1-ease(stir,0,.42):1}
    {#if t>=release && remain>0}
      <g transform="translate({mix(164+8*s.x,161+23*s.x,drop)} {mix(45+13-26*s.i/(crumbs.length-1),94+6*s.y,drop*drop)}) rotate({s.angle+drop*50})" opacity={remain}>
        <path d="m-1.8 .2 1 -2 2.4 .3 .8 1.8 -2.4 1Z" fill={s.i%3?'#cca351':'#9d7842'} stroke="#836337" stroke-width=".6"/>
      </g>
    {/if}
  {/each}
  {#if step===6 && p<.89}
    {@const grip=ease(p,.03,.15)-ease(p,.77,.88)}
    <g transform="translate({cx} {cy-1-8*crumble-19*(1-grip)}) rotate(22) scale(.82)" opacity={1-ease(p,.83,.89)}>{@render tongs(.2+.8*(1-grip)-.19*ease(p,.30,.38))}</g>
  {/if}
{/if}

{#if step>=7}
  {#if addOlives<1}<g transform={tipPose(addOlives,116,44,40,86)}>{@render plate()}</g>{/if}
  {#each olives as o,i (o)}
    {@const theta=step===7?angle:0}
    {@const x=160+o[0]*Math.cos(theta)-4*o[1]*Math.sin(theta)}
    {@const y=93+o[1]*Math.cos(theta)+.25*o[0]*Math.sin(theta)}
    <g transform={feedPose(addOlives,116,44,40,(i%4-1.5)*.49,(Math.floor(i/4)-1)*.66,i/(olives.length-1),x,y)}>{@render kalamata(i)}</g>
  {/each}
{/if}
{#if step===3 || step===7}
  {@const start=step===3?.59:.51}
  {@const dip=ease(p,start-.06,start)-ease(p,.925,.99)}
  {#if dip>0}<g opacity={Math.min(1,dip*3)}><WoodenSpoon x={160+50*Math.cos(angle)} y={93+13*Math.sin(angle)-30*(1-dip)} angle={24+12*Math.sin(angle)}/></g>{/if}
{/if}
{#if step===8 || step===9}
  <g class="ground-pepper">{@render seasoning(step===8?p:1,'pepper',159,94,69)}</g>
{/if}
{#if step===9}
  {@const lid=1-ease(p,.035,.25)+ease(p,.666,.811)}
  {@render bubbles(p,160,94,84,17,simmer*.71)}
  <g transform="translate(160 93) scale(1.046 .94) translate(-146 -120)">{@render cover(lid,simmer*(1-lid))}</g>
  {#if p>.23 && p<.81}<g opacity={ease(p,.23,.29)-ease(p,.69,.81)}>{@render minutes(40,251,40)}</g>{/if}
  {#if lid>0 && p>.68}<g opacity={.55*lid}>{@render steam(141,77,p)}</g>{/if}
  <g transform="translate(182 107) scale(.88) translate(-171 -134)">{@render thermometer(.67+.33*part(p,.81,.975))}</g>
{:else if step===3 && fry>0}
  <g opacity={.45*fry}>{@render steam(151,79,p)}</g>
{/if}

<style>
  .ground-pepper :global(ellipse) {
    fill: #302925;
    stroke: #b7a58d;
    stroke-width: 1.4;
    paint-order: stroke fill;
  }
</style>
