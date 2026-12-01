<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Blender from './CannelloniWithPumpkinAndBechamelBlender.svelte';
  import { board, bowl, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { sites, pourWater } from './MejadraKitchen.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { chestnut, wildCap, porcini, cream, broth } from './MushroomChestnutRotoloFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const pieces=sites(9), nuts=sites(6), debris=[-11,-4,4,11];
  const rough=[[87,104],[115,143],[201,103],[229,143]], wet=[[87,120],[153,110],[221,136]];
  const cuts=$derived(step===11?wet:rough);
  const clock=$derived(part(p,.035,.94)*cuts.length*2);
  const bladeIndex=$derived(Math.min(cuts.length*2-1,Math.floor(clock)));
  const sides=[-1,1];
  // The first stroke divides the food lengthwise; the second crosses both halves.
  function bladePose(n:number){
    const [x,y]=cuts[n>>1];
    return n%2 ? [x-22,y-9,-6] : [x+1,y+17,-99];
  }
</script>

{#snippet soak()}
  {@const fill=ease(p,.16,.58)}
  {@const wet=ease(p,.36,.91)}
  <g transform="translate(144 115) scale(1.16)">{@render bowl()}
    {#if fill>0}<ellipse rx={63*Math.sqrt(fill)} ry={13.5*Math.sqrt(fill)} fill="#a7c7c2" stroke="none"/><ellipse rx={63*Math.sqrt(fill)} ry={13.5*Math.sqrt(fill)} fill={broth} stroke="none" opacity={wet*.86}/>{/if}
    {#each pieces as s (s.i)}<g transform="translate({50*s.x} {9*s.y-1}) rotate({s.angle}) scale(.44 .35)">{@render porcini(s.i,wet)}</g>{/each}
    <g transform="translate(-18 -12)">{@render steam(p,fill*(1-wet*.65))}</g>
  </g>
  {@render pourWater(part(p,0,.79),150,114)}
{/snippet}
{#snippet blend()}
  {@const add=part(p,0,.39)}
  {@const down=ease(p,.36,.48)-ease(p,.85,.98)}
  {@const smooth=ease(p,.47,.86)}
  <g transform="translate(66 152) scale(.60)">{@render plate()}
    {#each [-13,12] as x,i (x)}<g transform="translate({x} {-4-i*5}) scale(.63)">{@render chestnut()}</g>{/each}
  </g>
  <g transform="translate(177 118) scale(1.08)">{@render bowl()}
    <ellipse rx={61*ease(add,.17,.72)} ry={13*ease(add,.17,.72)} fill="#bbccc0" stroke="none"/>
    <ellipse rx="63" ry="13.6" fill={cream} stroke="none" opacity={smooth}/>
    {#each nuts as s (s.i)}<g transform="translate({(42-12*smooth)*s.x+4*Math.sin(smooth*15+s.i)*down} {6*s.y}) rotate({s.angle+smooth*80}) scale({.59*(1-smooth)})">{@render chestnut()}</g>{/each}
    {#if smooth>0}<path d="M-47 -1q12 -10 32 -7 m5 15q18 4 41 -2q12 -5 -2 -7" fill="none" stroke="#efdab2" stroke-width="2" opacity={smooth}/>{/if}
  </g>
  {@render pourWater(add,161,117,.75)}
  {#if p>.32 && p<.99}<g transform="translate({183+22*Math.sin(smooth*13)*down} {83+36*down}) rotate({14+6*Math.sin(smooth*13)}) scale(.85)" opacity={ease(p,.32,.40)-ease(p,.89,.99)}><Blender/></g>{/if}
{/snippet}
{#snippet brushing()}
  {@const time=3*part(p,.035,.91)}
  {@const n=Math.min(2,Math.floor(time))}
  {@const phase=time-n}
  {@const sweep=ease(phase,.16,.71)}
  {@const toNext=ease(phase,.76,.98)}
  {@render board()}
  {#each [0,1,2] as i (i)}
    <g transform="translate({83+i*74} {123+i%2*4})"><g transform="scale(1.1)">{@render wildCap(i)}</g>
      {#each debris as dx,j (dx)}
        {@const free=ease(time,i+.23+j*.096,i+.48+j*.095)}
        <g transform="translate({dx+free*(17+j*1.7)} {-15+Math.abs(dx)*.34+free*(24+j*2)}) rotate({free*72})"><path d="m-1.6 -.8 2.6 -.9 1.5 1.8 -2.4 1.1Z" fill="#674e3d" stroke="none"/></g>
      {/each}
    </g>
  {/each}
  <g transform="translate({83+n*74-17+35*sweep+(n<2?39:19)*toNext} {95+n%2*4+10*(ease(phase,.02,.22)-ease(phase,.68,.86))}) rotate(19) scale(.83)" opacity={1-ease(p,.91,.98)}>{@render brushHead()}</g>
{/snippet}
{#snippet singleFood(i:number)}
  {#if step===11}{@render porcini(i,1)}{:else if i<2}{@render chestnut()}{:else}{@render wildCap(i)}{/if}
{/snippet}
{#snippet chopping()}
  {@render board()}
  {#each cuts as c,i (c)}
    {@const first=clock>=2*i+.54}
    {@const last=clock>=2*i+1.54}
    {@const a=ease(clock,2*i+.54,2*i+.93)}
    {@const b=ease(clock,2*i+1.54,2*i+1.94)}
    <g transform="translate({c[0]} {c[1]}) scale(.77)">
      <defs>
        <g id="{id}-whole{i}">{@render singleFood(i)}</g>
        <mask id="{id}-outline{i}" x="-40" y="-32" width="80" height="64" maskUnits="userSpaceOnUse" style="mask-type:alpha"><use href="#{id}-whole{i}"/></mask>
        <g id="{id}-cut{i}">
          <use href="#{id}-whole{i}"/>
          <g mask="url(#{id}-outline{i})" fill="none" stroke={step===11?'#c29872':i<2?'#f1cb8d':'#e9c790'} stroke-width="3">
            <path d="M-7 -32L3 32" opacity={a}/>
            <path d="M-40 -11L40 1" opacity={b}/>
          </g>
        </g>
        <clipPath id="{id}-side{i}--1"><path d="M-40 -32H-7L3 32H-40Z"/></clipPath>
        <clipPath id="{id}-side{i}-1"><path d="M-7 -32H40V32H3Z"/></clipPath>
        <clipPath id="{id}-row{i}--1"><path d="M-40 -32H40V1L-40 -11Z"/></clipPath>
        <clipPath id="{id}-row{i}-1"><path d="M-40 -11L40 1V32H-40Z"/></clipPath>
      </defs>
      {#if !first}<use href="#{id}-whole{i}"/>
      {:else}{#each sides as side (side)}
        <g transform="translate({side*4*a} 0)">
          {#if !last}<use href="#{id}-cut{i}" clip-path="url(#{id}-side{i}-{side})"/>
          {:else}{#each sides as row (row)}
            <g transform="translate({side*b*(row<0?4:1)} {row*5*b}) rotate({(row*16+side*7)*b} {side*12} {row*10})">
              <g clip-path="url(#{id}-side{i}-{side})"><use href="#{id}-cut{i}" clip-path="url(#{id}-row{i}-{row})"/></g>
            </g>
          {/each}{/if}
        </g>
      {/each}{/if}
    </g>
  {/each}
  {@const c=bladePose(bladeIndex)}
  {@const next=bladePose(Math.min(cuts.length*2-1,bladeIndex+1))}
  {@const phase=clock-bladeIndex}
  {@const go=ease(phase,.79,1)}
  {@const down=ease(phase,.04,.54)-ease(phase,.59,.79)}
  <g opacity={1-ease(p,.94,.99)}><ChefKnife transform="translate({mix(c[0],next[0],go)} {mix(c[1],next[1],go)-35*(1-down)}) rotate({mix(c[2],next[2],go)}) scale(.55) translate(48 22)"/></g>
{/snippet}
{#snippet draining()}
  {@const tip=part(p,.05,.80)}
  {@const drain=ease(p,.30,.86)}
  {@const lift=ease(p,.77,.94)}
  <g transform="translate(160 140) scale(.98 .86)">{@render bowl()}
    {#if drain>0}<ellipse rx={63*Math.sqrt(drain)} ry={13*Math.sqrt(drain)} fill={broth} stroke="none"/><path d="M-39 1q8 -5 19 -4m33 9 18 -2" fill="none" stroke="#ab886d" opacity={drain}/>{/if}
  </g>
  {#each [-22,-7,11,26] as x,i (x)}
    {@const f=(p*8+i*.23)%1}
    {#if drain>0 && p<.97}<path d="M{160+x} {114-15*lift+f*10}v{(15+13*lift)*(1-f)}" stroke={broth} opacity={(1-ease(p,.73,.97))*.85} fill="none" stroke-width="2"/>{/if}
  {/each}
  <g transform="translate(160 {98-15*lift}) scale(.91 .77)">{@render sieve()}</g>
  {#if tip<1}<g transform={tipPose(tip,134,59,39,71)} opacity={1-ease(tip,.80,1)}>{@render bowl()}<ellipse rx={63*(1-ease(tip,.26,.68))} ry={13*(1-ease(tip,.26,.68))} fill={broth} stroke="none"/></g>{/if}
  {#if tip>.20 && tip<.76}<path d="M134 59q4 6 11 37" fill="none" stroke={broth} stroke-width={5*(ease(tip,.20,.27)-ease(tip,.66,.76))}/>{/if}
  {#each pieces as s (s.i)}<g transform={feedPose(tip,134,59,39,s.x,s.y,s.i/8,160+s.x*40,97+s.y*6-15*lift)}><g transform="rotate({s.angle}) scale(.47 .39)">{@render porcini(s.i,1)}</g></g>{/each}
{/snippet}

{#if step===1}{@render soak()}{:else if step===2}{@render blend()}{:else if step===3}{@render brushing()}{:else if step===4 || step===11}{@render chopping()}{:else if step===10}{@render draining()}{/if}
