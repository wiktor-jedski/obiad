<svelte:options namespace="svg" />

<script lang="ts">
  import OnionPrep from './OnionPrep.svelte';
  import ParsleyPrep from './ShopskaSalad.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import { board, spoon, onionDie, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { garnish } from './PotatoSaladFood.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { mince, separateMeats, mixingBowl, aromatics, grated, seasoning, onionBits, herbBits, garlicBits, sprinkle, spices, landing, garlicLand, grainLand } from './CevapiSausagesFood.svelte';

  let {step, progress:p}: {step:number;progress:number} = $props();
  const id = $props.id();
  const cx=160, cy=132, size=1.1;
  const onionCuts=[119,132,146,159,173,184];
  const herbCuts=[-32,-23,-13,-4,6,16,27,37];
  const cloves=[[-21,-4],[-6,4],[12,-5],[25,3]];
  const supplies=[26,66,106,155,201,250,284];
  const arc=(t:number)=>Math.sin(Math.PI*t);

  // Match the exact ending positions on the two shared chopping boards at pickup.
  function onBoard(herb:boolean, i:number) {
    if (herb) {
      const cut=Math.floor(i/3), band=i%3-1;
      return [164+1.8*(herbCuts[cut]-7+band*2),123+1.8*(band*6+Math.sin(cut)*2)];
    }
    const bit=i%6;
    return [onionCuts[Math.floor(i/6)]-15+(bit%2)*3,123+Math.floor(bit/2)*8+(bit%2?7:-2)];
  }
  function boardPose(herb:boolean, tilt:number, leave:number) {
    const side=herb?1:-1;
    const x=(herb?238:82)-side*12*tilt+side*178*leave;
    const y=77-6*tilt-33*leave;
    const a=-side*19*tilt;
    return {x,y,a,s:herb?.54:.56};
  }
</script>

{#snippet base(stage:number)}
  <g transform="translate({cx} {cy}) scale({size})">
    {@render mixingBowl()}
    {#if stage>=1}{@render separateMeats()}{/if}
    {#if stage>=2}{@render aromatics()}{/if}
    {#if stage>=3}
      {#each garlicBits as g (g.i)}
        {@const xy=garlicLand(g.i)}
        <g transform="translate({xy[0]} {xy[1]}) rotate({g.angle})">{@render grated(g.i)}</g>
      {/each}
    {/if}
  </g>
{/snippet}

{#snippet meat()}
  {@render base(0)}
  {#each [false,true] as pork (pork)}
    {@const f=part(p,pork?.43:.015,pork?.96:.54)}
    {@const tilt=ease(f,.04,.32)}
    {@const fall=ease(f,.30,.78)}
    {@const exit=ease(f,.74,1)}
    {@const panX=(pork?242:76)+(pork?-1:1)*12*tilt+(pork?1:-1)*80*exit}
    {@const panY=66-28*exit}
    {@const startX=(pork?242:76)+(pork?-1:1)*12*tilt}
    {#if exit<1}
      <g transform="translate({panX} {panY}) rotate({(pork?-20:20)*tilt}) scale({pork?.57:.70} .63)" opacity={1-exit}>{@render plate()}</g>
    {/if}
    <g transform="translate({mix(startX,cx+size*(pork?32:-18),fall)} {mix(62,cy+size*(pork?1:-1),fall*fall)-3*arc(fall)}) rotate({(pork?-20:20)*tilt*(1-fall)}) scale({mix(pork?.86:1.13,size*(pork?.81:1.13),fall)} {mix(pork?.77:.95,size*(pork?.72:.86),fall)})">
      {@render mince(pork)}
    </g>
  {/each}
{/snippet}

{#snippet chopAndTip()}
  {@render base(1)}
  {#each [false,true] as herb (herb)}
    {@const cut=herb?part(p,.29,.57):part(p,.013,.29)}
    {@const run=herb?part(p,.73,.975):part(p,.565,.825)}
    {@const tilt=ease(run,0,.39)}
    {@const leave=ease(run,.86,1)}
    {@const pose=boardPose(herb,tilt,leave)}
    <g transform="translate({pose.x} {pose.y}) rotate({pose.a}) scale({pose.s}) translate(-160 -122)">
      <!-- Keep the cutters mounted so their clip-path IDs survive the loop rewind. -->
      <g display={cut===1?'none':undefined}>
        {#if herb}<ParsleyPrep step={7} progress={cut}/>{:else}<OnionPrep action="dice" progress={cut}/>{/if}
      </g>
      {#if cut===1 && leave<1}{@render board()}{/if}
    </g>
    {#if cut===1}
      {#each herb?herbBits:onionBits as g (g.i)}
        {@const xy=onBoard(herb,g.i)}
        {@const rad=pose.a*Math.PI/180}
        {@const dx=(xy[0]-160)*pose.s}
        {@const dy=(xy[1]-122)*pose.s}
        {@const x=pose.x+dx*Math.cos(rad)-dy*Math.sin(rad)}
        {@const y=pose.y+dy*Math.cos(rad)+dx*Math.sin(rad)}
        {@const at=.16+.18*(herb ? (xy[0]-85)/148 : (185-xy[0])/90)}
        {@const slide=ease(run,at,at+.31)}
        {@const fall=ease(run,at+.27,at+.54)}
        {@const dest=landing(herb,g.x,g.y)}
        {@const lipX=pose.x+(herb?-1:1)*59}
        {@const lipY=pose.y+24}
        {@const turn=herb?(Math.floor(g.i/3)+g.i%3-1)*34:(g.i%2?21:-14)}
        <g transform="translate({mix(mix(x,lipX,slide),cx+size*dest[0],fall)} {mix(mix(y,lipY,slide),cy+size*dest[1],fall*fall)}) rotate({mix(turn+pose.a,g.angle,fall)}) scale({mix(pose.s*(herb?.99:1),size*(herb?.43:.37),fall)})">
          {#if !herb}{@render onionDie()}{:else if fall<.7}{@render garnish(1)}{:else}{@render chopped()}{/if}
        </g>
      {/each}
      {#if !herb && p<.35}
        {@const lift=ease(p,.29,.35)}
        <g transform="translate({pose.x} {pose.y}) scale({pose.s}) translate(-160 -122) translate(184 {108-103*lift})" opacity={1-lift}>
          <ChefKnife transform="rotate(-35) scale(.72) translate(48 22)"/>
        </g>
      {/if}
    {/if}
  {/each}
{/snippet}

{#snippet grateGarlic()}
  {@const run=4*part(p,.015,.88)}
  {@const leave=ease(p,.88,.99)}
  {@render base(2)}
  <g transform="translate({56-95*leave} 82) scale(.46 .51)" opacity={1-leave}>{@render plate()}</g>
  <g transform="translate({27+54*leave} {-5-121*leave}) scale(.76)"><BoxGrater/></g>
  {#each cloves as pos,i (pos)}
    {@const f=part(run-i)}
    {@const approach=ease(f,0,.25)}
    {@const strokes=2*part(f,.25,.93)}
    {@const beat=strokes-Math.min(1,Math.floor(strokes))}
    {@const down=ease(beat,.03,.60)-ease(beat,.63,1)}
    {@const used=(Math.min(1,Math.floor(strokes))+ease(beat,.04,.59))/2}
    {#if used<1}
      {@const x=mix(56+pos[0],168-10*down,approach)}
      {@const y=mix(82+pos[1],49+41*down,approach)-20*arc(approach)}
      <g transform="translate({x} {y}) rotate({mix(-23+12*i,-32,approach)}) scale({mix(.49,.69,approach)})">
        <clipPath id="{id}-clove-{i}"><rect x="-17" y="-27" width="34" height={38*(1-used)}/></clipPath>
        <g transform="translate(0 {38*used})" clip-path="url(#{id}-clove-{i})">{@render garlic()}</g>
      </g>
    {/if}
  {/each}
  {#each garlicBits as g (g.i)}
    {@const local=g.i%7}
    {@const start=Math.floor(g.i/7)+(local<4?.33:.69)+(local%4)*.026}
    {@const f=part(run,start,start+.18)}
    {#if f>0}
      {@const xy=garlicLand(g.i)}
      <g transform="translate({mix(151+g.x*10,cx+size*xy[0],f)} {mix(108,cy+size*xy[1],f*f)}) rotate({g.angle*f}) scale({size})">{@render grated(g.i)}</g>
    {/if}
  {/each}
{/snippet}

{#snippet season()}
  {@const run=7*part(p,.018,.98)}
  {@render base(3)}
  {#each spices as spice,k (spice)}
    {@const f=part(run-k)}
    {@const travel=ease(f,0,.26)}
    {@const tip=ease(f,.22,.46)}
    {@const empty=ease(f,.37,.77)}
    {@const exit=ease(f,.77,1)}
    {@const tx=cx+size*spice.x}
    {@const ty=cy+size*spice.y}
    {@const x=mix(supplies[k],tx,travel)}
    {@const y=mix((k<3?62:48)+(k%2)*18,75,travel)-12*arc(travel)}
    {#if exit<1}
      <g transform="translate({x+24*exit} {y-12*exit})" opacity={1-exit}>
        {#if k<3}
          <g transform="rotate({-18-43*tip}) scale({k===1?.59:.77})">
            {@render spoon()}
            {#if empty<1}<g transform="scale({1-.26*empty} {1-empty})">
              <path d="M-13 0 Q-11 -4 -6 -5 Q-2 -10 3 -8 Q11 -8 13 -4 Q8 2 -7 4Z" fill={spice.c} stroke={k===0?'#9b442b':'#b0a182'} stroke-width="1"/>
              {#each sprinkle as g (g.i)}<circle cx={g.x*9} cy={-2+3.2*g.y} r={k===2?1:.6} fill={k===0?'#e78747':k===1?'#e0dbca':'#ac8252'} stroke="none"/>{/each}
            </g>{/if}
          </g>
        {:else if k===3}
          <g transform="rotate({-66*tip}) scale(.69) translate(27 25)">{@render measuringCup(.69*(1-empty),'#a2ced4')}</g>
        {:else if k===4}
          <g transform="rotate({-14-23*tip}) scale({1-.9*empty})">
            <path d="M-14 -7 l16 -5 13 6 -17 5Z" fill="#d3ba76"/><path d="M-14 -7 l12 6 v13 l-12 -7Z" fill="#93814d"/><path d="M-2 -1 l17 -5 v13 l-17 5Z" fill="#b39b5d"/>
            <path d="m-7 -8 5 4 3 -1 m8 0 -3 4 2 4 -5 3" fill="none" stroke="#7c6c47" stroke-width="1.3"/>
          </g>
        {:else}<g transform="scale(.78) translate(0 -63)">{@render shaker(0,k===6,tip+empty)}</g>{/if}
      </g>
    {/if}
    {#if k===3 && f>.33 && f<.82}
      {@const flow=part(f,.33,.45)-part(f,.70,.82)}
      <path d="M{x} {y} Q{x-5} {y+19} {tx} {y+(ty-y)*flow}" stroke="#b2d8e0" stroke-width="4.7" fill="none"/>
    {/if}
    {#each sprinkle as g (g.i)}
      {@const start=.34+.32*g.i/sprinkle.length}
      {@const fall=part(f,start,start+.20)}
      {#if fall>0 && (k!==3 || fall===1)}
        {@const xy=grainLand(k,g.i)}
        <g transform="translate({mix(tx+g.x*4,cx+size*xy[0],fall)} {mix(75,cy+size*xy[1],fall*fall)}) rotate({(1-fall)*g.angle}) scale({size})">{@render seasoning(k,g.i)}</g>
      {/if}
    {/each}
  {/each}
{/snippet}

{#if step===1}{@render meat()}{:else if step===2}{@render chopAndTip()}{:else if step===3}{@render grateGarlic()}{:else if step===4}{@render season()}{/if}
