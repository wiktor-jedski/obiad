<svelte:options namespace="svg" />
<script lang="ts">
  import Leftovers from './BreadOmeletteLeftovers.svelte';
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { board, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { bubbles, stream } from './OssobucoFood.svelte';
  import { steak, pool, splash, herb, vegetables, dinnerPlate, mushroomBit, plates } from './SteakDianeFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const greens=Array.from({length:28},(_,i)=>{const a=i*2.4,r=Math.sqrt((i+.4)/28);return [78*Math.cos(a)*r,20*Math.sin(a)*r,i*29];});
</script>
{#snippet herbs()}
  {#each greens as a,i (a)}<g transform="translate({146+a[0]} {120+a[1]}) rotate({a[2]})">{@render herb(i)}</g>{/each}
{/snippet}
{#snippet portion()}
  <g transform="scale(.95)">{@render splash(id,1)}<g transform="translate(0 -3)">{@render steak(1,1,1)}
    {#each [[-14,-4],[2,-7],[12,-2]] as s,i (s)}<g transform="translate({s[0]} {s[1]}) rotate({i*31}) scale(.6)">{@render mushroomBit(id,i,1)}{@render herb(i)}</g>{/each}
  </g></g>
{/snippet}
{#if step===18}
  {@const add=part(p,.035,.43)}
  {@const angle=ease(add,.055,.32)*.37}
  {@const out=ease(p,.405,.53)}
  {@const swirl=part(p,.44,.965)*Math.PI*4}
  {@const dip=ease(p,.42,.49)-ease(p,.91,.995)}
  {@render burner(146,177,.39)}<Skillet/>{@render pool(.87,.99,1)}{@render vegetables(id,1,1,swirl)}
  {#if out<1}<g transform="translate({149-79*out} {73-31*out}) rotate({angle*180/Math.PI}) scale(.43 .49) translate(-286 -140)" opacity={1-out}>{@render board()}</g>{/if}
  {#each greens as s,i (s)}
    {@const slip=ease(add,.15+i%7*.027,.41+i%7*.027)}
    {@const fall=ease(add,.41+i%7*.027,.76+i%7*.027)}
    {@const a=(i%2?108:214)-286+s[0]*.44}
    {@const dx=a*.43*(1-slip)}
    {@const dy=(-18+s[1]*.73)*.49*(1-slip)}
    {@const sx=149+dx*Math.cos(angle)-dy*Math.sin(angle)}
    {@const sy=73+dx*Math.sin(angle)+dy*Math.cos(angle)}
    <g transform="translate({mix(sx,146+s[0],fall)+Math.sin(swirl+i)*Math.sin(swirl/4)*4} {mix(sy,120+s[1],fall*fall)+Math.cos(swirl+i)*Math.sin(swirl/4)*2}) rotate({s[2]+26*Math.sin(swirl)}) scale({mix(.65,1,fall)})">{@render herb(i)}</g>
  {/each}
  {#if p<.44}<g opacity={ease(p,.015,.075)-ease(p,.34,.44)}><ChefKnife transform="translate({68+83*ease(add,.15,.65)} {43+30*ease(add,.15,.65)}) rotate(-18) scale(.43)"/></g>{/if}
  {#if dip>0}<g opacity={Math.min(1,dip*3)}><WoodenSpoon x={146+42*Math.sin(swirl)} y={122+9*Math.cos(swirl)-40*(1-dip)} angle={26+15*Math.sin(swirl)}/></g>{/if}
{:else if step===19}
  {@const clock=plates.length*part(p,.015,.95)}
  {@const i=Math.min(plates.length-1,Math.floor(clock))}
  {@const q=clock-i}
  {@const carry=ease(q,.19,.52)-ease(q,.83,1)}
  {@const load=ease(q,.085,.20)-ease(q,.57,.79)}
  {@const flow=ease(q,.55,.63)-ease(q,.74,.83)}
  {@const coated=ease(q,.58,.82)}
  {@const target=plates[i]}
  {@const sx=mix(83,target[0],carry)}
  {@const sy=mix(125,target[1]-21,carry)-12*Math.sin(Math.PI*carry)-12*(1-ease(q,.015,.10)+ease(q,.9,1))}
  {@const leave=ease(p,.95,.995)}
  <g transform="translate(83 125) scale(.64) translate(-146 -120)"><Skillet/>{@render pool(.87-(i+coated)*.13,.99,1)}{@render vegetables(id,1,1)}{@render herbs()}</g>
  {#each plates as site,j (site)}
    <g transform="translate({site[0]} {site[1]}) scale(.64 .70)">{@render dinnerPlate(id,j<i?1:j===i?coated:0)}</g>
  {/each}
  {@render stream(sx-4,sy+3,target[0],target[1]-5,'#b88c61',3.6,flow)}
  {#if q>.57 && q<.76}
    {@const fall=part(q,.57,.76)}
    <g transform="translate({mix(sx-4,target[0],fall)} {mix(sy+2,target[1]-5,fall*fall)}) rotate({31*fall}) scale(.45)">{@render mushroomBit(id,i,1)}{@render herb(i)}</g>
  {/if}
  {#if leave<1}<g transform="translate({sx+14*leave} {sy-22*leave}) rotate({36*carry-18*flow}) scale(.70)" opacity={1-leave}>{@render spoon()}
    {#if load>0}<ellipse rx={13*Math.sqrt(load)} ry={5.8*Math.sqrt(load)} transform="rotate(-20)" fill="#bd9266" stroke="none"/><g opacity={load} transform="translate(-2 -2) scale(.61)">{@render mushroomBit(id,i,1)}{@render herb(i)}</g>{/if}
  </g>{/if}
{:else if step===20}
  <clipPath id="{id}-fridge-view"><path d="M0 0H320V200H0V101H138V81H0Z"/></clipPath>
  <g clip-path="url(#{id}-fridge-view)"><Leftovers step={6} progress={p}>{#snippet leftovers()}{@render portion()}{/snippet}</Leftovers></g>
{:else if step===21}
  {@const heat=ease(p,.045,.30)}
  {@const hot=ease(p,.38,.94)}
  {@const swirl=part(p,.25,.83)*Math.PI*2}
  {@const dip=ease(p,.18,.27)-ease(p,.83,.94)}
  {@render burner(146,177,.66*heat)}<Skillet/>
  <g transform="translate(146 120) scale(.84 .91) translate(-146 -120)">{@render pool(.91,.99,1)}{@render vegetables(id,1,1,swirl)}{@render herbs()}{@render bubbles(p,146,119,85,19,hot*.7)}</g>
  <g transform="translate(146 120) scale(1.19 .94)">{@render portion()}</g>
  {#if dip>0}<g opacity={Math.min(1,dip*3)}><WoodenSpoon x={197+11*Math.sin(swirl)} y={121+11*Math.cos(swirl)-30*(1-dip)} angle={34+8*Math.sin(swirl)}/></g>{/if}
  {#each [-40,0,42] as dx,i (dx)}<g opacity={hot*(i===1?1:.66)} transform="translate({146+dx} {i===1?103:110}) scale({.73+.24*hot} {1+.33*hot})">{@render steam(0,0,p+i*.31)}</g>{/each}
{/if}
