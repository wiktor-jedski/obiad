<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { paste, cupPour, stream } from './OssobucoFood.svelte';
  import { measure } from './SzechuanBeefFood.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { stockCube } from './CreamyCornSoupRecipeFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { leaves, stirrer, surface, vegetables, vessel, morsel } from './CreamyTomatoSoupFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const flecks=sites(18);
  const cubes=[[37,68],[58,59],[78,70]];
  const pulp=[[111,113],[132,117],[147,111],[158,108],[168,118],[183,110],[198,113],[215,116],[133,105]];
</script>

{#snippet addTomato()}
  {@const concentrate=part(p,.012,.165)}
  {@const sugar=part(p,.165,.30)}
  {@const vinegar=part(p,.30,.425)}
  {@const canned=part(p,.426,.62)}
  {@const passata=part(p,.622,.80)}
  {@const stirring=part(p,.785,.99)}
  {@const folded=ease(stirring,.09,.90)}
  {@const turn=4*Math.PI*part(stirring,.10,.86)}
  {@const red=.59*ease(canned,.23,.78)+.41*ease(passata,.22,.79)}
  {@const level=.39+.21*red}
  {@const pourX=159}
  {@const pourY=60}
  {@render vessel(.36)}
  {@render surface(id+'-base',`rgb(${206-red*21} ${171-red*110} ${80-red*42})`,level)}
  {@render vegetables(1,red*.6,0,turn,Math.max(0,(red-.07)/.93))}{@render leaves(level)}
  {#if concentrate<1 && p<.165}
    {@const tip=ease(concentrate,.04,.43)}
    {@const leave=ease(concentrate,.68,.99)}
    <g transform="translate({113-19*leave} {63-21*leave}) rotate({48*tip}) scale(.44) translate(-65 0)" opacity={1-leave}>{@render bowl()}</g>
  {/if}
  {#each [0,1,2] as i (i)}
    {@const at=.27+i*.081}
    {@const roll=ease(concentrate,at-.14,at)}
    {@const fall=part(concentrate,at,at+.24)}
    {@const buried=ease(red,.10,.76)}
    {#if buried<1}<g transform="translate({mix(92+i*3+roll*(21-i*3),123+i*13,fall)} {mix(58+i+4*roll,111+i%2*4,fall*fall)}) rotate({15*i+29*fall}) scale({mix(.49,.65,fall)})" opacity={1-buried}>{@render paste()}</g>{/if}
  {/each}
  {#if sugar>0 && sugar<1}<g opacity={ease(sugar,0,.09)}>{@render measure(sugar,153,79,151,115,'#fff6df',.78,true)}</g>{/if}
  {#if sugar>0 && red<.66}{#each flecks as s (s.i)}
    {@const land=ease(sugar,.49+.018*s.i,.53+.018*s.i)}
    <path d="m-1.1 -1 1.8 -.5 1 1.6 -1.6 .8Z" transform="translate({151+10*s.x} {116+3*s.y}) rotate({s.angle})" fill="#fff7de" stroke="#c5ac8b" stroke-width=".45" opacity={land*(1-ease(vinegar,.37,.98))}/>
  {/each}{/if}
  {#if vinegar>0 && vinegar<1}<g opacity={ease(vinegar,0,.09)}>{@render measure(vinegar,180,79,171,114,'#dde3c6',.78)}</g>{/if}
  {#if canned>0 && canned<1}
    {@const tilt=ease(canned,.02,.28)-ease(canned,.81,.97)}
    {@const leave=ease(canned,.83,1)}
    <g transform="translate({pourX+41*leave} {pourY-29*leave}) rotate({34+82*tilt}) scale(.81) translate(-19 0)" opacity={ease(canned,0,.07)-leave}>{@render openedCan('tomato',1-ease(canned,.23,.77))}</g>
    {@render stream(pourX,pourY,151,113,'#bb3e2d',7.4,ease(canned,.19,.28)-ease(canned,.72,.81))}
    {#each pulp as q,i (q)}
      {@const f=part(canned,.21+.047*i,.4+.047*i)}
      {#if f>0 && f<1}<g transform="translate({mix(pourX,q[0],f)} {mix(pourY,q[1],f*f)}) rotate({i*21+65*f}) scale(.74)">{@render morsel('tomato',i,0,0)}</g>{/if}
    {/each}
  {/if}
  {#if passata>0 && passata<1}<g opacity={ease(passata,0,.09)-ease(passata,.84,1)}>{@render cupPour(passata,177,56,169,116,'#b03928',.92,1.02)}</g>{/if}
  {#if passata>0 && folded<1}<path d="M169 116q-10 -2 -15 .5t-15 1.4q14 6 36 .3q7 -2 0 -3Z" fill="#a93526" stroke="none" opacity={ease(passata,.24,.63)*(1-folded)}/>{/if}
  {@render stirrer(stirring)}
{/snippet}

{#snippet crumble()}
  {@const watch=3*part(p,.015,.965)}
  {@const k=Math.min(2,Math.floor(watch))}
  {@const f=watch-k}
  {@const slide=ease(f,.04,.30)}
  {@const reset=ease(f,.80,1)}
  {@const press=ease(f,.26,.45)-ease(f,.51,.63)}
  {@const broken=ease(f,.39,.50)}
  {@const tilt=ease(f,.51,.69)-ease(f,.79,.92)}
  {@const home=cubes[k]}
  {@const next=cubes[Math.min(2,k+1)]}
  {@const dest=146+k*17}
  {@const x=mix(mix(home[0],dest,slide),next[0],reset)}
  {@const y=mix(mix(home[1]+4,64,slide)-8*Math.sin(Math.PI*slide),next[1]+4,reset)-8*Math.sin(Math.PI*reset)}
  {@render vessel(.36)}{@render surface(id+'-base','#b93d26',.60)}{@render vegetables(1,.6)}{@render leaves(.60)}
  <g transform="translate(57 67) scale(.64 .82)">{@render plate()}</g>
  {#each cubes as q,i (q)}{#if i>k}<g transform="translate({q[0]} {q[1]}) scale(1.2)">{@render stockCube()}</g>{/if}{/each}
  <g transform="translate({x} {y}) rotate({-41*tilt}) scale(.80)" opacity={1-ease(p,.923,.974)}>{@render spoon()}</g>
  {#if broken<1}<g transform="translate({x} {y-5+2*broken}) scale(1.17 {1.17-.34*broken})" opacity={1-broken}>{@render stockCube()}
    <path d="m-4 -5 3 2 -1 3 3 1 -1 5" fill="none" stroke="#685337" stroke-width="1.1" opacity={ease(f,.35,.43)}/>
  </g>{/if}
  {#if f>.23 && f<.60}<g transform="translate({dest} {26+31*press}) rotate(-122) scale(.80)" opacity={ease(f,.23,.30)-ease(f,.51,.60)}>{@render spoon()}</g>{/if}
  {#each cubes as q,i (q)}
    {#each flecks as s (s.i)}
      {@const age=watch-i}
      {@const fall=part(age,.54+.006*s.i,.72+.007*s.i)}
      {@const crumble=ease(age,.39,.50)}
      {@const dissolve=ease(age,.81+.005*s.i,1.09+.005*s.i)}
      {#if crumble>0 && dissolve<1}<g transform="translate({146+i*17+mix(6*s.x,16*s.x,fall)-7*ease(age,.51,.66)*(1-fall)} {mix(60+3*s.y+5*ease(age,.51,.66),115+3*s.y,fall*fall)}) rotate({s.angle+40*fall})" opacity={crumble*(1-dissolve)}>
        <path d="M-1.8 -.8 .3 -1.5 2 .3 .1 1.3 -1.5 .9Z" fill={s.i%3?'#ac843f':'#dbc270'} stroke="#826238" stroke-width=".45"/>
      </g>{/if}
    {/each}
  {/each}
{/snippet}

{#if step===5}{@render addTomato()}{:else if step===6}{@render crumble()}{/if}
