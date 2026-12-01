<svelte:options namespace="svg" />
<script lang="ts">
  import Blender from './AjiBreadSauce.svelte';
  import { jug } from './AjiFood.svelte';
  import { bowl, sieve, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { cashew } from './LambBiryaniFood.svelte';
  import { shaker, tongs } from './KatsuCoating.svelte';
  import { plate } from './PierogiFood.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { ring } from './PotatoSaladFood.svelte';
  import { cilantro } from './BengaliChickenCurryWithPotatoesFood.svelte';
  import { finishedChili, nuts } from './SmokyLentilChiliWithSquashFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bowls=[[89,104],[226,126]];
  const toppings=[[-25,3,0],[12,-2,0],[8,8,1],[-12,-11,1],[29,2,1],[-13,5,2],[4,-9,2],[25,7,2],[-29,-6,2]];
  const load=$derived(step===19?part(p,0,.24):1);
  const first=$derived(step===19?part(p,.19,.38):1);
  const second=$derived(step===19?part(p,.59,.78):1);
  const fine=$derived(step===19?.64*ease(p,.42,.55)+.36*ease(p,.83,.97):1);
  const run=$derived(step===19?ease(p,.405,.424)-ease(p,.54,.56)+ease(p,.816,.84)-ease(p,.95,.98):ease(p,.71,.76)-ease(p,.91,.97));
  const seal=$derived(step===19?ease(p,.36,.404)-ease(p,.56,.594)+ease(p,.775,.815):1-ease(p,.02,.15)+ease(p,.60,.71));
  const water=$derived(.5*ease(first,.22,.71)+.5*ease(second,.22,.71));
  const vinegar=$derived(step===20?part(p,.36,.59):0);
  const spin=$derived(step===19?26*ease(p,.405,.56)+26*ease(p,.816,.97):25*ease(p,.71,.96));
</script>

{#snippet waterDose(t:number,level:number,surfaceY:number)}
  {@const tilt=ease(t,.05,.22)-ease(t,.76,.95)}
  {@const poured=ease(t,.22,.72)}
  <g transform="translate(169 42) rotate({-68*tilt}) scale(.59) translate(27 25)" opacity={ease(t,0,.08)-ease(t,.85,1)}>{@render measuringCup(level-.25*poured,'#abd0d3')}</g>
  {@render stream(169,42,158,surfaceY,'#a4ced2',3.3,ease(t,.19,.27)-ease(t,.69,.76))}
{/snippet}
{#snippet blending()}
  {@const h=130-29*water-8*fine}
  {@const wobble=run*Math.sin(p*193)*.9}
  <defs>
    <clipPath id="{id}-motor"><rect x="113" y="139" width="90" height="46"/></clipPath>
    <clipPath id="{id}-cap"><rect x="115" y="35" width="78" height="22"/></clipPath>
    <clipPath id="{id}-glass"><path d="M121 57h63l-6 73q-20 6 -37 1l-9 -63Z"/></clipPath>
  </defs>
  <g clip-path="url(#{id}-motor)"><Blender step={8} progress={run>.05?.5:0}/></g>
  <g transform="translate({wobble} 0)">
    <g transform="translate(158 99)">{@render jug(0,0,0)}</g>
    {#if water>0}<g clip-path="url(#{id}-glass)">
      <rect x="120" y={h} width="68" height={138-h} fill="#b9d1c9" stroke="none"/>
      <rect x="120" y={h} width="68" height={138-h} fill="#f2e3bf" opacity={Math.min(1,fine*1.65)} stroke="none"/>
      <path d="M123 {h}q14 -2 23 0t36 -.6" fill="none" stroke={fine>.38?'#fff5dc':'#ecf5e8'} stroke-width="2.5"/>
      {#if run>0}<path d="M135 {h+2}q11 6 22 3t16 -5m-31 13q10 3 19 -.5" fill="none" stroke="#fff3d4" stroke-width="1.7" opacity={run}/>{/if}
    </g>{/if}
    {#if load<1}<g transform={tipPose(load,151,35,32,60)} opacity={1-ease(load,.81,1)}>{@render sieve()}</g>{/if}
    {#if fine<1}
      {#each nuts as s (s.i)}
        {@const radius=(1-.42*fine)*16}
        {@const x=155+radius*(s.x*Math.cos(spin*.36)-s.y*Math.sin(spin*.36))}
        {@const y=117+10*s.y+Math.sin(s.i+spin)*3*run}
        <g transform="{feedPose(load,151,35,32,s.x,s.y,s.i/(nuts.length-1),x,y)} rotate({s.angle*2+spin*9}) scale({.55*(1-fine)})">{@render cashew(0)}</g>
      {/each}
    {/if}
    <path d="M133 73l5 43m32 -41h8m-8 12h7m-8 13h7m-8 12h6" fill="none" stroke="#f1f5e7" stroke-width="1.5"/>
  </g>
  <g transform="translate({-88*(1-seal)+wobble*seal} {98*(1-seal)-42*Math.sin(Math.PI*seal)}) rotate({-13*(1-seal)} 157 52)"><g clip-path="url(#{id}-cap)"><Blender step={8} progress={1}/></g></g>
  {#if step===19}
    {#if first>0 && first<1}{@render waterDose(first,.50,h)}{/if}
    {#if second>0 && second<1}{@render waterDose(second,.25,h)}{/if}
  {:else}
    {@const salt=part(p,.14,.38)}
    {#if salt>0 && salt<1}<g transform="translate(0 -25)" opacity={ease(salt,0,.11)-ease(salt,.84,1)}>{@render shaker(152,false,salt)}</g>{/if}
    {#each nuts as s (s.i)}
      {@const fall=part(salt,.13+.022*s.i,.43+.022*s.i)}
      {#if fall>0 && p<.85}<ellipse cx={152+s.x*(4+9*fall)} cy={mix(38,93+s.y*2,fall*fall)} rx="1.05" ry=".82" fill="#fff8e4" stroke="#bcae91" stroke-width=".45" opacity={1-ease(p,.72,.83)}/>{/if}
    {/each}
    {#if vinegar>0 && vinegar<1}
      {@const empty=ease(vinegar,.18,.72)}
      <g transform="translate(163 40) rotate({50-40*empty}) scale(.78)" opacity={ease(vinegar,0,.09)-ease(vinegar,.79,1)}>{@render spoon()}<ellipse rx={10*(1-empty)} ry={4.6*(1-empty)} transform="rotate(-20)" fill="#d5a257" stroke="none"/></g>
      {@render stream(158,43,157,94,'#d7ad69',2.4,ease(vinegar,.23,.33)-ease(vinegar,.66,.77))}
    {/if}
    {#if p>.40 && p<.87}<path d="M149 94q6 2 15 0" fill="none" stroke="#d5ba88" stroke-width="2.5" opacity={ease(vinegar,.27,.68)-ease(p,.73,.85)}/>{/if}
  {/if}
{/snippet}

{#snippet topping(kind:number,i:number)}
  {#if kind===0}
    <path d="M-9 -1q1 -6 8 -6q9 -1 11 4q2 6 -6 8q-8 3 -12 -2Z" fill="#43844b" stroke="#34613c" stroke-width="1.2"/>
    <path d="M-6 -.5q0 -4 5 -4q6 -1 8 2q2 3 -3 4q-5 2 -10 -2Z" fill="#aacf76" stroke="#8eb563" stroke-width=".8"/>
    <path d="M-4 -1q-1 -2 2 -2l3 2 -2 2q-3 1 -3 -2ZM3 -3q3 -.5 3 2q1 2 -3 2l-1 -2Z" fill="#65764b" stroke="none"/><path d="m-1 -3 1 -.2 m4 4 1 -.5" stroke="#fff0c1" stroke-width="1.5"/>
  {:else if kind===1}<g transform="scale(1.05)">{@render cilantro(i*3,0)}</g>
  {:else}<g transform="scale(.89)">{@render ring(1+i%2)}</g>{/if}
{/snippet}
{#snippet serving()}
  <defs><clipPath id="{id}-lime"><path d="M-24 -15H0l5 39h-29Z"/></clipPath></defs>
  {#each bowls as pos,b (pos)}
    <g transform="translate({pos[0]} {pos[1]+35}) scale(1.04 .75)">{@render plate()}</g>
    <g transform="translate({pos[0]} {pos[1]}) scale(.89 .83)">{@render bowl()}
      <g transform="scale(.73 .70)">{@render finishedChili()}</g>
    </g>
    {@const dose=part(p,.015+.18*b,.20+.18*b)}
    {@const cream=ease(dose,.26,.7)}
    <g transform="translate({pos[0]} {pos[1]-1}) rotate(-8) scale({.88*cream} {.79*cream})">
      <path d="M-24 0q1 -6 10 -7q10 -1 16 -4q7 -3 14 2q4 2 4 5q7 2 2 6q-8 7 -20 5q-7 -1 -14 0q-10 2 -12 -7Z" fill="#f3e8cc" stroke="#d1bc94" stroke-width="1.5"/><path d="M-15 -1q5 -5 16 -4q7 1 11 -1m-13 9q6 0 11 -2" fill="none" stroke="#fff9e6" stroke-width="2.4"/>
    </g>
    {#if dose>0 && dose<1}
      {@const lower=ease(dose,0,.25)-ease(dose,.72,.98)}
      <g transform="translate({pos[0]-13+cream*19} {pos[1]-37+32*lower}) rotate({-27*cream}) scale(.81)" opacity={ease(dose,0,.06)-ease(dose,.89,1)}>{@render spoon()}<ellipse rx={12*(1-cream)} ry={5.5*(1-cream)} fill="#f4e9d0" stroke="#d0bd9b" transform="rotate(-24)"/></g>
    {/if}
    {@const scatter=part(p,.365+.195*b,.565+.195*b)}
    {#if scatter>0 && scatter<1}<g transform={tipPose(scatter,pos[0]+5,pos[1]-44,29,67)} opacity={ease(scatter,0,.10)-ease(scatter,.81,1)}>{@render plate()}</g>{/if}
    {#if scatter>0}
      {#each toppings as a,i (a)}
        <g transform="{feedPose(scatter,pos[0]+5,pos[1]-44,29,Math.sin(i*2.4)*.79,Math.cos(i*2.4)*.67,i/8,pos[0]+a[0],pos[1]+a[1])} rotate({i*27-13}) scale({.85*ease(scatter,0,.09)})">{@render topping(a[2],i)}</g>
      {/each}
    {/if}
    {@const lime=part(p,.75+b*.095,.88+b*.095)}
    {#if lime>0}
      {@const carry=ease(lime,.02,.64)}
      {@const x=pos[0]+(b?1:-1)*mix(62,48,carry)}
      {@const y=mix(pos[1]-19,pos[1]+34,carry)}
      <g transform="translate({x} {y}) rotate({b?-67:53}) scale(.78)" opacity={ease(lime,0,.09)}><g clip-path="url(#{id}-lime)">{@render limeHalf()}</g></g>
      {#if lime<1}<g transform="translate({x} {y-5-26*ease(lime,.67,.95)}) scale(.49)" opacity={ease(lime,0,.09)-ease(lime,.76,1)}>{@render tongs(ease(lime,.62,.77))}</g>{/if}
    {/if}
  {/each}
{/snippet}
{#if step===19 || step===20}{@render blending()}{:else if step===21}{@render serving()}{/if}
