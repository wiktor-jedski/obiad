<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Onion from './OnionPrep.svelte';
  import Cut from './PrawnFennelBisqueCut.svelte';
  import {bulb,frond} from './PrawnFennelBisqueFood.svelte';
  import {tongs} from './KatsuCoating.svelte';
  import {olive} from './AjiFood.svelte';
  import {oliveFace} from './ChickenParmentierFood.svelte';
  import {plate} from './BreadOmeletteFood.svelte';
  import {whole} from './RatatouilleFood.svelte';
  import {garlicMash} from './PaprikaCreamPorkStewFood.svelte';
  import {burner} from './CarbonaraFood.svelte';
  import Skillet from './Skillet.svelte';
  import {board,bowl,spoon,ease,mix,part} from './ZucchiniKitchen.svelte';
  import {coin,link,seed,seeds,garlicWafer} from './RigatoniWithFennelSausageSauceFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const links=[-56,-38,-20,-2,16,34,56], cloves=[-24,-18,-12,-6,0,6,12,23];
  const olivePlaces=[[74,112],[128,122],[183,109],[237,123]];
</script>

{#snippet blade(x:number,y:number,angle:number,k:number)}
  <ChefKnife transform="translate({x} {y}) rotate({angle}) scale({k}) translate(48 22)"/>
{/snippet}
{#snippet rounds(t:number,index:number)}
  {@const clock=part(t,.02,.94)*5}
  {@const k=Math.min(4,Math.floor(clock))}
  {@const f=clock-k}
  {@const done=k+Number(f>=.56)}
  {@const down=ease(f,.05,.56)-ease(f,.59,.85)}
  <clipPath id="{id}-link{index}"><rect x={links[done]} y="-24" width={57-links[done]} height="48"/></clipPath>
  {#if done<5}<g clip-path="url(#{id}-link{index})">{@render link()}</g>{/if}
  {#each links.slice(1) as right,i (right)}
    {#if i<done || done===5}
      {@const free=ease(clock,Math.min(i,4)+.56,Math.min(i,4)+.89)}
      {@const offset=i===5?5:-9*(Math.max(0,clock-i-.56)+1)}
      <g transform="translate({(links[i]+right)/2+offset*free} {2+(i%2?2:-2)*free}) rotate({-68*free}) scale({.73+.15*Math.sin(i*.65)} 1)">{@render coin()}</g>
    {/if}
  {/each}
  {#if t>0 && t<.986}<g opacity={1-ease(t,.94,.986)}>{@render blade(mix(links[k+1],links[Math.min(k+2,5)],ease(f,.84,1)),-23+43*down,-105,.54)}</g>{/if}
{/snippet}
{#snippet onionFennel()}
  {@const peel=part(p,.01,.23)}
  {@const dice=part(p,.23,.55)}
  {@const trim=ease(p,.50,.61)}
  {@const save=ease(p,.61,.73)}
  {@const chop=part(p,.65,.98)}
  {@const fx=mix(261,256,save)}
  {@const fy=mix(95,166,save)-12*Math.sin(Math.PI*save)}
  {@const grip=ease(p,.58,.61)-ease(p,.73,.77)}
  <g transform="translate(-12 35) scale(.62)"><Onion action={p<.23?'peel':'dice'} progress={p<.23?peel:dice}/></g>
  <g transform="translate(136 42) scale(.61)">{@render board()}</g>
  <clipPath id="{id}-trimmed"><rect x="-36" y="-30" width="65" height="55"/></clipPath>
  <clipPath id="{id}-stalks"><rect x="29" y="-30" width="13" height="55"/></clipPath>
  <g class="trimmed-bulb" style:--bulb-cut="url(#{id}-trimmed)" transform="translate(224 118) scale(1.02)"><Cut kind="fennel" progress={chop} showKnife={p>=.65}/></g>
  <g transform="translate(262 166) scale(.46 .53)">{@render plate()}</g>
  <g transform="translate({fx} {fy}) rotate({64*save})">
    <g transform="translate(-37 23) scale(1.02)" clip-path="url(#{id}-stalks)">{@render bulb()}</g>
    <g transform="rotate(-68) scale(.70)">{@render frond()}<g transform="rotate(27) scale(.85)">{@render frond()}</g></g>
  </g>
  {#if p>.48 && p<.65}<g opacity={ease(p,.48,.51)-ease(p,.61,.65)}>{@render blade(254,81+32*trim,-105,.43)}</g>{/if}
  {#if grip>0}<g transform="translate({fx} {fy-14*(1-grip)}) scale(.55)" opacity={grip}>{@render tongs(1-grip)}</g>{/if}
{/snippet}
{#snippet garlic()}
  {@const peel=part(p,.025,.40)}
  {@const clock=part(p,.42,.94)*6}
  {@const k=Math.min(5,Math.floor(clock))}
  {@const f=clock-k}
  {@const done=k+Number(f>=.55)}
  {@const press=ease(p,.54,.69)-ease(p,.78,.94)}
  {@const mash=ease(p,.65,.76)}
  {@render board()}
  <g transform="translate(152 123) scale(1.38)">
    <clipPath id="{id}-clove"><rect x={cloves[done]} y="-38" width={26-cloves[done]} height="60"/></clipPath>
    {#if step===3 && done<6}<g clip-path="url(#{id}-clove)">{@render whole('garlic')}</g>
    {:else if step===23}
      {#if mash<1}<g transform="scale({1+.25*mash} {1-.65*mash})" opacity={1-mash}>{@render whole('garlic')}</g>{/if}
      {#if mash>0}<g transform="translate(0 6) scale({.8+1.05*mash} {1.15*mash})">{@render garlicMash()}</g>{/if}
    {/if}
    {#each [-1,1] as side (side)}
      {@const lift=ease(peel,side<0?0:.32,side<0?.65:1)}
      <g transform="translate({side*(55+(side>0?5:0))*lift} {22*lift-8*Math.sin(lift*Math.PI)}) rotate({side*38*lift}) scale(1 {1-.58*lift})">
        <path d={side<0?'M-6 -30Q-5 -23 -17 -16Q-32 -2 -17 13Q-9 19 -5 14Q-15 0 -7 -12Z':'M-6 -30Q9 -28 18 -13Q26 2 17 10Q7 18 -4 15Q-16 0 -6 -15Z'} fill={side<0?'#c9a28d':'#d7b6a3'} stroke="#9b7866" stroke-width="1.3"/>
        <path d={side<0?'M-10 -15Q-22 -1 -14 10':'M-3 -23Q16 -8 12 6'} stroke="#f1dac6" fill="none"/>
      </g>
    {/each}
    {#if peel>0 && peel<1}{@render blade(-8+20*peel,-25+26*peel,-46,.38)}{/if}
    {#if step===3}
      {#each cloves.slice(1) as right,i (right)}
        {#if i<done || done===6}
          {@const split=ease(clock,Math.min(i,5)+.55,Math.min(i,5)+.9)}
          {@const cy=1-Math.sin(i*.52)*5}
          <g transform="translate({(right+cloves[i])/2+(i===6?4:-(7-i)*4)*split} {cy+split*(2+i%2)}) rotate({-72+11*split}) scale({1+.42*Math.sin(Math.PI*i/7)} {.69+.16*split})">{@render garlicWafer()}</g>
        {/if}
      {/each}
      {#if p>=.42 && p<.98}<g opacity={1-ease(p,.94,.98)}>{@render blade(mix(cloves[k+1],cloves[Math.min(k+2,6)],ease(f,.84,1)),-30+49*(ease(f,.08,.55)-ease(f,.60,.85)),-105,.42)}</g>{/if}
    {:else if p>.43 && p<.96}
      <g opacity={ease(p,.43,.52)-ease(p,.90,.96)}><ChefKnife transform="translate({16-9*press} {-18+34*press}) rotate(-8) scale(.85)"/></g>
    {/if}
  </g>
{/snippet}
{#snippet toast()}
  {@const shake=(ease(p,.17,.27)-ease(p,.78,.94))*Math.sin(7*Math.PI*p)}
  {@const brown=ease(p,.28,.93)}
  {@render burner(146,168,.62)}
  <g transform="translate({9*shake} {-4*Math.abs(shake)}) rotate({3.4*shake} 146 120)"><Skillet/>
    {#each seeds as s (s.i)}<g transform="translate({146+64*s.x+10*shake} {120+17*s.y-3*Math.abs(shake)*Math.cos(s.i)}) rotate({s.angle+19*shake}) scale(1.24)">{@render seed(brown)}</g>{/each}
  </g>
{/snippet}
{#snippet crushSeeds()}
  {@const clock=3*part(p,.05,.57)}
  {@const k=Math.min(2,Math.floor(clock))}
  {@const f=clock-k}
  {@const move=ease(p,.69,.86)}
  {@const release=ease(p,.85,.92)}
  {@const gather=ease(p,.60,.69)}
  {@const sx=mix(127,247,move)}
  {@const sy=mix(125,132,move)-50*Math.sin(Math.PI*move)}
  <g transform="translate(116 126) scale(.98 1.24)">{@render plate()}</g>
  <g transform="translate(247 133) scale(.54 .66)">{@render bowl()}</g>
  {#if p>=.60 && p<.98}<g transform="translate({sx+16*(1-gather)+17*release} {sy+3-15*(1-gather)-8*release}) rotate({-19-20*release}) scale(1.12)" opacity={gather*(1-ease(p,.92,.98))}>{@render spoon()}</g>{/if}
  {#each seeds as s (s.i)}
    {@const group=s.i%3}
    {@const portion=s.i%2===0}
    {@const split=ease(clock,group+.52,group+.8)}
    {@const x=76+group*40+s.x*18}
    {@const y=126+s.y*6}
    <g transform="translate({portion?mix(x,sx+s.x*(14+9*release),gather):x} {portion?mix(y,sy+s.y*(3+3*release),gather):y}) rotate({s.angle}) scale(1.07)">{@render seed(1,split>.1)}</g>
  {/each}
  {#if p<.60}
    {@const down=ease(f,.06,.52)-ease(f,.66,.91)}
    <g transform="translate({76+40*(k+(k<2?ease(f,.85,1):0))} {97+29*down}) rotate({-11+16*down}) scale(1.3)" opacity={1-ease(p,.57,.60)}>{@render spoon()}</g>
  {/if}
{/snippet}
{#snippet cutOlives()}
  {@const clock=part(p,.025,.94)*4}
  {@const k=Math.min(3,Math.floor(clock))}
  {@const f=clock-k}
  {@render board()}
  {#each [-1,1] as side (side)}<clipPath id="{id}-olive{side}"><rect x={side===1?0:-10} y="-12" width="10" height="24"/></clipPath>{/each}
  {#each olivePlaces as a,i (a)}
    {@const cut=ease(clock,i+.56,i+.86)}
    <g transform="translate({a[0]} {a[1]}) scale(1.4)">
      {#each [-1,1] as side (side)}<g transform="translate({side*9.5*cut} {side*cut}) rotate({side*10*cut})">
        <g clip-path="url(#{id}-olive{side})">{@render olive()}</g>
        {#if cut>0}<g transform="scale({.82*cut} .97)">{@render oliveFace()}</g>{/if}
      </g>{/each}
    </g>
  {/each}
  {#if p<.99}<g opacity={1-ease(p,.94,.99)}>{@render blade(mix(olivePlaces[k][0],olivePlaces[Math.min(k+1,3)][0],ease(f,.84,1)),olivePlaces[k][1]-22+39*(ease(f,.08,.56)-ease(f,.60,.84)),-105,.60)}</g>{/if}
{/snippet}
{#if step===1}
  <g class="raw-prep">
    {@render board()}
    <g transform="translate(177 98) scale(1.12)">{@render rounds(part(p,.01,.49),0)}</g>
    <g transform="translate(180 140) scale(1.12)">{@render rounds(part(p,.49,.98),1)}</g>
  </g>
{:else if step===2}{@render onionFennel()}
{:else if step===3 || step===23}{@render garlic()}
{:else if step===4}{@render toast()}
{:else if step===5}{@render crushSeeds()}
{:else if step===6}{@render cutOlives()}{/if}

<style>
  .raw-prep :global([fill='#dfb889']) { fill: #dfa198 }
  .raw-prep :global([fill='#a6774e']) { fill: #a16360 }
  .raw-prep :global([fill='#87513a']) { fill: #963e38 }
  /* Trim the shared cut's food source, not its knife or the separated pieces. */
  .trimmed-bulb :global(defs > g) { clip-path: var(--bulb-cut) }
</style>
