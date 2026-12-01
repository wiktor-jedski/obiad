<svelte:options namespace="svg" />
<script lang="ts">
  import Potato from './PierogiFilling.svelte';
  import Boil from './PorkChopsInMustardCreamSaucePotatoes.svelte';
  import Butter from './BeefPumpkinStewStart.svelte';
  import Parsley from './ShopskaSalad.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { masher } from './PorkChopsInMustardCreamSauceTools.svelte';
  import { spoon, bowl, sieve, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { potato, mash, steam } from './PierogiFood.svelte';
  import { butter } from './PaprikaCreamPorkStewFood.svelte';
  import { cupPour } from './OssobucoFood.svelte';
  import { yolk } from './CarbonaraEggs.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import Prep from './ChickenParmentierPrep.svelte';
  import Pan from './ChickenParmentierPan.svelte';
  import Bake from './ChickenParmentierBake.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const lumps=[[-33,-3],[0,-5],[29,3]];
</script>

{#snippet drain(p:number)}
  {@const lift=ease(p,.08,.32)}
  {@const tilt=ease(p,.31,.52)}
  {@const angle=tilt*.57}
  {@const lipX=mix(156,174,lift)}
  {@const lipY=mix(118,81,lift)}
  {@const water=1-ease(p,.36,.83)}
  <g transform="translate(104 175) scale(.74 .8)">{@render burner(0,0,0)}</g>
  <g transform="translate(229 161) scale(.71 .63)">{@render bowl()}</g>
  <g transform="translate(229 129) scale(.68)">{@render sieve()}</g>
  <g transform="translate({lipX} {lipY}) rotate({angle*180/Math.PI}) scale(.83) translate(-221 -112)">
    <SoupVessel />
    {#if water>0}<ellipse cx={221-61*water} cy="112" rx={61*water} ry={15.4*Math.sqrt(water)} fill="#9fc8c9" stroke="none" />{/if}
    <g transform="translate(160 94)">{@render steam(p,.72*water)}</g>
  </g>
  {#if p>.33 && p<.85}
    <path d="M{lipX} {lipY}Q203 {lipY+3} 223 129" fill="none" stroke="#90cbd2" stroke-width={6*(ease(p,.33,.41)-ease(p,.78,.85))}/>
    {#each [217,229,241] as x (x)}<path d="M{x} 151l-.7 9" fill="none" stroke="#90cbd2" stroke-width={2*(ease(p,.4,.46)-ease(p,.84,.9))}/>{/each}
  {/if}
  {#each lumps as d,i (d)}
    {@const start=.47+i*.09}
    {@const slide=ease(p,start-.10,start+.02)}
    {@const drop=part(p,start+.02,start+.15)}
    {@const x=.83*(d[0]-61)*(1-slide)}
    {@const y=.83*d[1]*(1-slide)}
    <g transform="translate({mix(lipX+x*Math.cos(angle)-y*Math.sin(angle),229+.68*d[0],drop)} {mix(lipY+x*Math.sin(angle)+y*Math.cos(angle),126+.68*d[1],drop*drop)}) rotate({angle*44+i*9*drop}) scale(.41)">{@render potato()}</g>
  {/each}
{/snippet}

{#snippet smoothMash()}
  <g transform="translate(159 121) scale(1.70 .78)">{@render mash()}</g>
{/snippet}

{#snippet crush(p:number)}
  {@const time=3*part(p,.035,.76)}
  {@const n=Math.min(2,Math.floor(time))}
  {@const f=time-n}
  {@const press=ease(f,.04,.48)-ease(f,.56,.82)}
  {@const slide=ease(f,.79,1)}
  {@const sweep=ease(p,.77,.94)}
  {@const leave=ease(p,.94,1)}
  <g transform="translate(160 127)">{@render bowl()}</g>
  {#each lumps as d,i (d)}
    {@const flat=ease(time-i,.31,.53)}
    <g transform="translate({160+d[0]} {123+d[1]})" opacity={1-sweep}>
      {#if flat<1}<g transform="scale({.55+.10*flat} {.56-.24*flat})" opacity={1-flat}>{@render potato()}</g>{/if}
      {#if flat>0}<g transform="scale(.77 .48)" opacity={flat}>{@render mash()}</g>{/if}
    </g>
  {/each}
  <g opacity={sweep}>{@render smoothMash()}</g>
  <g transform="translate({160+mix(lumps[n][0],lumps[Math.min(2,n+1)][0],slide)-62*sweep} {86+34*press+31*ease(p,.73,.77)-34*leave})" opacity={1-leave}>{@render masher()}</g>
  <g transform="translate(155 100)">{@render steam(p,.65*(1-sweep))}</g>
{/snippet}

{#snippet enrich(p:number)}
  {@const pat=ease(p,.08,.18)}
  {@const cream=part(p,.17,.40)}
  {@const eggs=part(p,.36,.57)}
  {@const tilt=ease(eggs,0,.24)-ease(eggs,.81,1)}
  {@const churn=part(p,.55,.78)}
  {@const blend=ease(churn,.13,.86)}
  {@const spin=4*Math.PI*churn}
  {@const aside=ease(p,.94,1)}
  <g transform="translate({54*aside} {-9*aside})">
    <g transform="translate(160 127)">{@render bowl()}</g>
    {@render smoothMash()}
    <g opacity={1-blend}>
      {#if p<.21}<g transform="translate({139-22*ease(p,.14,.21)} {65-20*ease(p,.14,.21)}) rotate({29*ease(p,.01,.1)}) scale(.92)" opacity={1-ease(p,.14,.21)}>{@render spoon()}</g>{/if}
      <g transform="translate({139+9*pat+9*Math.sin(spin)} {mix(62,115,pat)}) rotate({21*pat}) scale({.77*(1-.83*blend)})">{@render butter()}</g>
      {#if cream>0}<ellipse cx={174+4*Math.sin(spin)} cy="122" rx={28*ease(cream,.26,.78)} ry={6*ease(cream,.26,.78)} fill="#fff0cf" stroke="#dac8a3" stroke-width={ease(cream,.26,.78)} />{/if}
      {#if cream>0 && cream<1}<g opacity={1-ease(cream,.85,1)}>{@render cupPour(cream,181,70,178,122,'#fff0cf',.67,.76)}</g>{/if}
      {#if eggs>0}
        {#if eggs<1}<g transform="translate({144-99*ease(eggs,.82,1)} {67-31*ease(eggs,.82,1)}) rotate({39*tilt}) scale(.49) translate(-71 0)">{@render bowl()}</g>{/if}
        {#each [0,1] as i (i)}
          {@const slip=ease(eggs,.09+.17*i,.29+.17*i)}
          {@const drop=part(eggs,.29+.17*i,.52+.17*i)}
          {@const dx=(-23-19*i)*(1-slip)}
          {@render yolk(mix(144+dx*Math.cos(tilt*.681),144+20*i,drop)+6*Math.sin(spin),mix(67+dx*Math.sin(tilt*.681),122-5*i,drop*drop),.94*(1-.65*blend))}
        {/each}
      {/if}
    </g>
    {#if churn>0 && churn<1}
      {@const contact=ease(churn,0,.11)-ease(churn,.87,1)}
      <g opacity={Math.min(1,contact*4)}><WoodenSpoon x={160+39*Math.cos(spin)} y={122+7*Math.sin(spin)-33*(1-contact)} angle={22+14*Math.cos(spin)} /></g>
    {/if}
    {#if p>=.76}{@render seasoning(part(p,.76,.88),'salt',146,123,20)}{/if}
    {#if p>=.85}{@render seasoning(part(p,.85,.95),'pepper',170,121,26)}{/if}
  </g>
{/snippet}

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<Potato step={1} {progress} />
  {:else if step===2}<Boil step={13} {progress} />
  {:else if step===3}{@render drain(progress)}
  {:else if step===4}{@render crush(progress)}
  {:else if step===5}{@render enrich(progress)}
  {:else if (step>=6 && step<=8) || step===14 || step===15}<Prep {step} {progress} />
  {:else if step===9}<Butter step={5} {progress} />
  {:else if (step>=10 && step<=13) || step===17}<Pan {step} {progress} />
  {:else if step===16}<Parsley step={7} {progress} />
  {:else if step===18}<KitchenOven heat={ease(progress,.04,.94)} setting="180°C" fanSetting="160°C" />
  {:else if step>=19 && step<=22}<Bake {step} {progress} />{/if}
</g>
