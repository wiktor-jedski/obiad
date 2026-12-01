<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Blender from './CannelloniWithPumpkinAndBechamelBlender.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { shallot } from './ChickenParmentierFood.svelte';
  import { root, gingerOutline } from './NuttyChickenCurryFood.svelte';
  import { board, bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { cayenne, paste } from './AyamPercikFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const shallots=Array.from({length:15},(_,i)=>({x:62+22*(i%5),y:87+10*Math.floor(i/5),a:(i*17)%40-28}));
  const cloves=[[201,91,-22],[223,86,40],[246,92,-14],[215,105,14],[238,107,55]];
  const pods=Array.from({length:8},(_,i)=>({x:74+i%4*51,y:91+Math.floor(i/4)*21,a:-14+(i*19)%28}));
  const slitY=(t:number)=>-4*(1-t)**3-15*t*(1-t)**2+48*t*t*(1-t)+4*t**3;
  const seeds=Array.from({length:14},(_,i)=>({x:-24+3.45*i,y:slitY((5+3.45*i)/58)+(i%2-.5)*1.1}));
  const powders=['#e3a72d','#a07745','#be915c','#9e9a5e'];
  const mixItems=[[-60,4,0],[-13,-11,0],[44,-7,0],[-29,3,1],[9,6,2],[55,6,2],[-38,-8,3],[29,-3,3]];
</script>

{#snippet bareRoot()}
  <path d={gingerOutline} fill="#f2d89a" stroke="#b59059" stroke-width="1.3"/>
  <path d="M-24 -6q4 -3 8 0 M-4 -5l5 2 M12 4q6 0 11 -3" fill="none" stroke="#fff0c1" stroke-width="2"/>
{/snippet}
{#snippet peel()}
  {@const a=ease(p,.08,.28)}
  {@const g=ease(p,.36,.60)}
  {@const c=ease(p,.72,.92)}
  {@render board()}
  {#each shallots as s (s)}<g transform="translate({s.x} {s.y}) rotate({s.a}) scale(.57)">{@render shallot()}</g>{/each}
  {#each cloves as s (s)}<g transform="translate({s[0]} {s[1]}) rotate({s[2]}) scale(.48)">{@render garlic()}</g>{/each}
  <g transform="translate(83 135) rotate(-17)">
    {@render shallot()}
    <clipPath id="{id}-bulb"><rect x={-28+55*a} y="-17" width="56" height="39"/></clipPath>
    <g clip-path="url(#{id}-bulb)">{@render shallot(true)}</g>
    {#if a>0}<g transform="translate({-21+16*a} {2+17*a}) rotate({34*a}) scale({Math.sqrt(a)})"><path d="M-16 -4q10 3 19 -1l9 -3q-3 9 -14 12q-10 -1 -14 -8Z" fill="#b87553" stroke="#925a43"/><path d="M-11 0q8 4 17 0" fill="none" stroke="#dcab7b"/></g>{/if}
    {#if p<.34}<g opacity={1-ease(p,.28,.34)}><ChefKnife transform="translate({-24+50*a} {1-20*(1-ease(p,.01,.08))-16*ease(p,.28,.34)}) rotate(-43) scale(.43) translate(48 22)"/></g>{/if}
  </g>
  <g transform="translate(166 137) scale(.9)">
    {@render bareRoot()}<clipPath id="{id}-knob"><rect x={-34+68*g} y="-22" width="69" height="46"/></clipPath>
    <g clip-path="url(#{id}-knob)">{@render root()}</g>
    {#if g>0}<path d="M-31 16q10 -4 17 0t13 1q-3 6 -11 4t-14 -1Z" transform="translate({9*g} 0) scale({g} 1)" fill="#c49a68" stroke="#9d764d" stroke-width="1.2"/>{/if}
    {#if p>.30 && p<.68}<g transform="translate({-30+61*g} {-2-27*(1-ease(p,.30,.36))-24*ease(p,.60,.68)}) rotate(19) scale(.97)" opacity={ease(p,.30,.36)-ease(p,.60,.68)}>{@render peeler()}</g>{/if}
  </g>
  <g transform="translate(240 138) rotate(12)">
    {@render garlic()}
    {#each [-1,1] as side (side)}<g transform="translate({side*18*c} {11*c}) rotate({side*68*c})">
      <path d={side===1?'M9 -25 Q17 -13 12 -2 Q7 9 -6 9 Q6 -2 9 -25Z':'M9 -25 Q1 -15 -7 -12 Q-17 -5 -14 3 Q-12 8 -6 9 Q5 -3 9 -25Z'} fill={side===1?'#e1cfc2':'#cdb4a0'} stroke="#ab9486" stroke-width="1.15"/>
    </g>{/each}
    {#if p>.65&&p<.98}<g opacity={ease(p,.65,.71)-ease(p,.92,.98)}><ChefKnife transform="translate({-6+11*c} {8-18*c-16*(1-ease(p,.65,.72))-16*ease(p,.92,.98)}) rotate(-63) scale(.4) translate(48 22)"/></g>{/if}
  </g>
{/snippet}

{#snippet deseed()}
  {@const slit=ease(p,.10,.39)}
  {@const scrape=part(p,.51,.84)}
  {@const bladeX=-29+58*slit}
  {@const spoonX=-29+75*scrape}
  {@render board()}
  {#each pods.slice(0,7) as pod (pod)}<g transform="translate({pod.x} {pod.y}) rotate({pod.a}) scale(.58)">{@render cayenne(0,1)}</g>{/each}
  <g transform="translate(156 132) scale(1.63)">
    <clipPath id="{id}-closed"><rect x={bladeX} y="-20" width="82" height="49"/></clipPath>
    <clipPath id="{id}-opened"><rect x="-44" y="-20" width={44+bladeX} height="49"/></clipPath>
    <g clip-path="url(#{id}-closed)">{@render cayenne()}</g><g clip-path="url(#{id}-opened)">{@render cayenne(0,1)}</g>
    {#each seeds as s,i (s)}
      {@const swept=Math.max(0,spoonX-s.x)}
      {@const seedX=s.x+swept*(.88+.035*(i%4))}
      {@const seedY=mix(s.y,slitY(part(seedX,-29,29)),ease(swept,0,6))+ease(seedX,24,44)*(5+(i%3)*3.2)}
      {#if bladeX>s.x}<ellipse cx={seedX} cy={seedY} rx="1.85" ry="1.27" transform="rotate({i*31} {seedX} {seedY})" fill="#ffdf91" stroke="#9e7034" stroke-width=".58"/>{/if}
    {/each}
    {#if p<.46}<g opacity={1-ease(p,.39,.46)}><ChefKnife transform="translate({bladeX} {slitY(slit)-18*(1-ease(p,.01,.10))-16*ease(p,.39,.46)}) rotate(-46) scale(.5) translate(48 22)"/></g>{/if}
    {#if p>.43&&p<.96}<g transform="translate({spoonX} {slitY(part(spoonX,-29,29))+7*ease(spoonX,24,44)-19*(1-ease(p,.43,.51))-27*ease(p,.84,.96)}) rotate(56) scale(.39 .58)" opacity={ease(p,.43,.51)-ease(p,.85,.96)}>{@render spoon()}</g>{/if}
  </g>
{/snippet}

{#snippet soak()}
  {@const soft=ease(p,.53,.94)}
  <g transform="translate(160 118) scale(1.37 1.12)">{@render bowl()}<ellipse rx="63" ry="13.6" fill={`hsl(${mix(181,26,soft)} 40% ${mix(77,67,soft)}%)`} stroke="#a4ada0" stroke-width=".9"/></g>
  {#each pods as pod,i (pod)}
    {@const drop=ease(p,.045+i*.039,.26+i*.039)}
    {@const dx=-53+(i%4)*34}
    {@const dy=-6+Math.floor(i/4)*12}
    <g transform="translate({mix(86+i%4*35,160+dx,drop)} {mix(39+Math.floor(i/4)*18,117+dy,drop)}) rotate({mix(pod.a-14,pod.a,drop)}) scale({.49+.08*soft})">{@render cayenne(soft,1)}</g>
    {#if drop>.82&&drop<1}<ellipse cx={160+dx} cy={117+dy} rx={3+13*drop} ry="3.3" fill="none" stroke="#d5e6db" stroke-width="1.6"/>{/if}
  {/each}
  <path d="M86 123q14 6 36 6 m43 3q31 0 51 -7" fill="none" stroke="#e9e9cc" stroke-width="2"/>
  <g opacity={.88-.43*soft}>{@render steam(200,88,p)}</g>
{/snippet}

{#snippet blend()}
  {@const smooth=ease(p,.53,.91)}
  {@const spin=part(p,.48,.93)*Math.PI*5}
  {@const enter=ease(p,.41,.53)-ease(p,.91,.995)}
  <g transform="translate(159 126) scale(1.37 1.10)">{@render bowl()}</g>
  <g transform="translate(159 125)">
    {#if smooth>0}<g transform="scale({1.91*Math.sqrt(smooth)} {1.03*Math.sqrt(smooth)})">{@render paste()}</g>{/if}
    {#each mixItems as s,i (s)}
      {@const size=1-ease(smooth,i*.035,.65+i*.043)}
      {#if size>0}<g transform="translate({s[0]*(1-.30*smooth)+3*Math.sin(spin+i)*smooth} {s[1]-2*Math.sin(smooth*Math.PI)*Math.cos(spin+i)}) rotate({(i*41)%55-26+spin*2}) scale({(.64+s[2]*.03)*size})">
        {#if s[2]===0}{@render shallot()}{:else if s[2]===1}{@render bareRoot()}{:else if s[2]===2}{@render garlic()}{:else}{@render cayenne(1,1)}{/if}
      </g>{/if}
    {/each}
  </g>
  {#each powders as color,i (color)}
    {@const drop=part(p,.025+i*.094,.13+i*.094)}
    {@const sx=112+30*i}
    {#if drop>0&&smooth<.8}<path d="M-10 2q2 -5 5 -4q5 -7 8 -2q5 -1 8 6q-8 4 -21 0Z" transform="translate({sx} 127) scale({ease(drop,.42,1)*(1-ease(smooth,.03,.77))})" fill={color} stroke="none"/>{/if}
    {#if drop>0&&drop<1}<g transform="translate({sx} {80-16*ease(drop,.75,1)}) rotate({-36*drop}) scale(.67)">{@render spoon()}<ellipse rx={10*(1-drop)} ry={4*(1-drop)} fill={color} stroke="none"/></g>
      {#each [0,.16,.34] as lag (lag)}{@const d=part(drop,lag,lag+.58)}{#if d>0&&d<1}<ellipse cx={sx+lag*9} cy={mix(82,125,d*d)} rx="2.4" ry="1.5" fill={color} stroke="none"/>{/if}{/each}
    {/if}
  {/each}
  {#if enter>0}<g transform="translate({154+30*Math.sin(spin)} {124+3*Math.cos(spin)-52*(1-enter)}) rotate({10+5*Math.sin(spin)}) scale(.87)" opacity={Math.min(enter*3,1)}><Blender/></g>{/if}
{/snippet}

{#if step===1}{@render peel()}{:else if step===2}{@render deseed()}{:else if step===3}{@render soak()}{:else if step===4}{@render blend()}{/if}
