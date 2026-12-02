<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { plateSites, fritter, shrimpBite, tomatoDie, pocket, lip } from './AcarajeBlackEyedPeaFrittersWithShrimpFillingFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const k=1.38;
  const rad=(a:number)=>a*Math.PI/180;
  function seam(i:number,u:number){
    const [x,y,a]=plateSites[i],d=mix(-14,14,u)*k;
    return {x:x+d*Math.cos(rad(a)),y:y+d*Math.sin(rad(a))};
  }
  function scoop(i:number){
    const t=part(p*3.43-i),pick=ease(t,.06,.22),carry=ease(t,.22,.71),tip=ease(t,.71,.83),exit=ease(t,.84,1);
    const [x,y,a]=plateSites[i],sx=239+(i-1)*15,sy=54+(i%2)*2;
    return {t,pick,carry,tip,exit,x:mix(sx,x,carry),y:mix(sy,y-2,carry)-36*Math.sin(Math.PI*carry),a:mix(-14+14*i,a,carry)};
  }
</script>

{#snippet slit()}
  {@const t=3*part(p,.027,.946)}
  {@render board()}
  {#each plateSites as s,i (s)}
    {@const cut=part(t-i,.18,.70)}
    {@const opened=ease(t-i,.18,.81)}
    <g transform="translate({s[0]} {s[1]}) rotate({s[2]}) scale({k})">
      <clipPath id="{id}-seam{i}"><rect x="-16" y="-17" width={2+28*cut} height="34"/></clipPath>
      <mask id="{id}-crust{i}" maskUnits="userSpaceOnUse" x="-25" y="-23" width="50" height="46">
        <rect x="-25" y="-23" width="50" height="46" fill="white" stroke="none"/>
        <g clip-path="url(#{id}-seam{i})"><path d="M-14 .5Q-4 {-9*opened} 4 {-7*opened}Q10 {-6*opened} 14 -.5Q5 {7*opened} -3 {6*opened}Q-11 {6*opened} -14 .5Z" fill="black" stroke="none"/></g>
      </mask>
      <g mask="url(#{id}-crust{i})">{@render fritter(1,i)}</g>
      {#if cut>0}<g clip-path="url(#{id}-seam{i})">{@render pocket(opened)}</g>{/if}
    </g>
  {/each}
  {#if p<.986}
    {@const i=Math.min(2,Math.floor(t))}
    {@const f=t-i}
    {@const point=seam(i,part(f,.18,.70))}
    {@const next=seam(Math.min(2,i+1),0)}
    {@const move=ease(f,.80,1)}
    {@const press=ease(f,.04,.18)-ease(f,.72,.84)}
    <g opacity={1-ease(p,.945,.986)}><ChefKnife transform="translate({mix(point.x,next.x,move)} {mix(point.y,next.y,move)-29*(1-press)}) rotate({plateSites[i][2]-14}) scale(.69) translate(48 22)"/></g>
  {/if}
{/snippet}
{#snippet spoonful(i:number)}
  <path d="M-15 .5Q-13 -6 -5 -5Q0 -8 6 -5Q12 -6 15 -1Q13 3 3 4Q-9 5 -15 .5Z" fill="#bb6946" stroke="#965138" stroke-width="1"/>
  <g transform="translate(-6 -2) rotate(-23) scale(.37)">{@render shrimpBite(1)}</g>
  <g transform="translate(7 -3) rotate(18) scale(.35)">{@render shrimpBite(1)}</g>
  <g transform="translate(-1 -2) scale(.57)">{@render tomatoDie(i)}</g>
  <g transform="translate(8 1) scale(.45)">{@render chopped()}</g><g transform="translate(-10 -2) scale(.40)">{@render chopped()}</g>
{/snippet}
{#snippet serve()}
  {@const sauce=ease(p,.86,.98)}
  {@const bowlExit=ease(p,.85,.96)}
  <g transform="translate(151 134) scale(1.95 2.03)">{@render plate()}</g>
  {#if bowlExit<1}<g transform="translate({238+120*bowlExit} {56-25*bowlExit}) scale(.77 .67)">
    {@render bowl()}
    <ellipse rx={57*(1-ease(p,.58,.81))} ry={10*(1-ease(p,.58,.81))} fill="#b96943" stroke="none"/>
  </g>{/if}
  {#each plateSites as s,i (s)}<g transform="translate({s[0]} {s[1]}) rotate({s[2]}) scale({k})">{@render fritter(1,i)}{@render pocket(1)}</g>{/each}
  {#each plateSites as s,i (s)}
    {@const m=scoop(i)}
    {#if m.t>0 && m.t<1}<g transform="translate({m.x+15*m.exit} {m.y+3-15*(1-m.pick)-23*m.exit}) rotate({-14+54*m.tip}) scale(.96)" opacity={ease(m.t,0,.05)-ease(m.t,.86,1)}>{@render spoon()}</g>{/if}
    <g transform="translate({m.x} {m.y-2-2*Math.sin(m.tip*Math.PI)}) rotate({m.a}) scale({mix(.78,1.05,m.carry)})">{@render spoonful(i)}</g>
    {#if m.tip>0}<g transform="translate({s[0]} {s[1]}) rotate({s[2]}) scale({k})" opacity={m.tip}>{@render lip()}</g>{/if}
  {/each}
  <g transform="translate({258+110*(1-sauce)} 133) scale(.47 .49)">
    {@render bowl()}<ellipse rx="63" ry="13.5" fill="#b43828" stroke="#942d23"/>
    <path d="M-40 -3q13 -4 23 -4m33 13q10 -.2 19 -3" stroke="#e57446" fill="none" stroke-width="2.5"/>
    {#each [-38,-17,4,22,40] as x,i (x)}<path d="M{x} {((i*3)%7)-3}l2 -1 .9 .6" stroke="#e99f5c" stroke-width="1.6"/>{/each}
  </g>
{/snippet}
{#if step===20}{@render slit()}{:else if step===21}{@render serve()}{/if}
