<svelte:options namespace="svg" />

<script lang="ts">
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { tomato, shower } from './RatatouilleFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { kettle } from './BeefStewFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import GridDice from './ZucchiniLecsoGridDice.svelte';
  let { step, progress:p }: {step:number; progress:number}=$props();
  const id=$props.id();
  const tomatoes=[[-23,-5],[9,-7],[-8,4],[25,4]];
  const boardSites=[[91,101],[205,101],[94,144],[209,144]];
</script>

{#if step===6}
  {@const pour=ease(p,.025,.11)-ease(p,.28,.36)}
  {@const hot=ease(p,.10,.29)}
  {@const carry=ease(p,.36,.53)}
  {@const tilt=ease(p,.49,.59)}
  {@const drain=ease(p,.555,.73)}
  {@const bx=141+55*carry}
  {@const by=132-46*carry}
  {@const angle=34*tilt}
  {@const a=angle*Math.PI/180}
  {@const rinse=ease(p,.72,.78)-ease(p,.93,.99)}
  {@render basin()}
  <g transform="translate(221 127) scale(.81)">{@render colander()}</g>
  {#each [0,1,2,3,4,5] as i (i)}
    {@const water=(ease(p,.57,.63)-ease(p,.70,.78)+rinse)*(.76+.22*Math.sin(p*30+i))}
    {#if water>0}<path d="M{200+8*i} {151+(i%2)*5} q{(i%3-1)*2} 7 {(i%3-1)*3} 13" fill="none" stroke="#94c4d2" stroke-width={2.2*water} opacity={water} />{/if}
  {/each}
  {#if p<.81}
    <g opacity={1-ease(p,.74,.81)} transform="translate({bx-30*ease(p,.73,.81)} {by-22*ease(p,.73,.81)}) rotate({angle}) scale(.79) translate(-71 0)">
      {@render bowl()}
      <ellipse cy="-1" rx={64*hot*(1-drain)} ry={13*hot*(1-drain)} fill="#a0c9d0" stroke="none" />
    </g>
    {@render stream(bx,by,215,124,'#97c2c9',6,ease(p,.53,.58)-ease(p,.69,.74))}
  {/if}
  {#each tomatoes as xy,i (xy)}
    {@const at=.55+.035*i}
    {@const slide=ease(p,at-.075,at)}
    {@const drop=part(p,at,at+.09)}
    {@const lx=(xy[0]-56)*(1-slide)}
    {@const ly=(xy[1]-5)*(1-slide)}
    <g transform="translate({mix(bx+lx*Math.cos(a)-ly*Math.sin(a),220+xy[0],drop)} {mix(by+lx*Math.sin(a)+ly*Math.cos(a),122+xy[1],drop*drop)}) rotate({angle*(1-drop)}) scale(.55)">
      {@render tomato(0)}
      <path d="M-24 7 Q0 16 24 7 Q19 21 3 21 Q-13 25 -24 7Z" stroke="none" fill="#bbd7d2" opacity={.55*hot*(1-drain)} />
    </g>
  {/each}
  {#if p<.4}
    {@render stream(96,66,85,130,'#a4cfce',4.5,ease(p,.095,.13)-ease(p,.275,.31))}
    <g transform="translate({96+42*ease(p,.29,.4)} {66-21*ease(p,.29,.4)}) rotate({-46*pour}) scale(.61) translate(66 42)" opacity={1-ease(p,.32,.4)}>{@render kettle(.78*(1-hot),1,p,`${id}-kettle`,pour)}</g>
  {/if}
  {#if hot>0 && drain<1}<g opacity={hot*(1-drain)}>{@render steam(bx-46,by-17,p)}</g>{/if}
  {#if p>.69}<g opacity={ease(p,.69,.75)}>{@render shower(222-21*Math.cos(part(p,.75,.93)*Math.PI*2),49,65,rinse)}</g>{/if}
{:else}
  {@render board()}
  {#each boardSites as xy,i (xy)}
    {@const t=part(p*4-i)}
    {#if step===7}
      {@const peel=ease(t,.06,.80)}
      {@const loosen=ease(t,0,.13)}
      <g transform="translate({xy[0]} {xy[1]}) scale(.86)">
        {@render tomato(1)}
        {#if peel<1}
          <clipPath id="{id}-skin{i}"><rect x={-31+65*peel} y="-29" width="65" height="59" /></clipPath>
          <g clip-path="url(#{id}-skin{i})">{@render tomato(0)}</g>
        {/if}
        {#if loosen>0}
          <g transform="translate({mix(-23,48,peel)} {mix(-11,9,peel)-20*Math.sin(peel*Math.PI)}) rotate({-26+56*peel}) scale({.3+.7*peel})" opacity={loosen}>
            <path d="M-4 -1 C-15 -8 -9 -19 -2 -19 Q8 -18 7 -10 Q2 -17 -2 -12 Q-6 -9 3 -3 Q12 4 7 11 Q2 18 -8 12 Q3 14 2 7 Q2 3 -4 -1Z" fill="#cb513e" stroke="#994638" stroke-width="1.3" />
            <path d="M-5 -14 q-6 7 4 13 q9 5 5 10" fill="none" stroke="#f1a388" stroke-width="2" />
          </g>
        {/if}
      </g>
    {:else}
      <g transform="translate({xy[0]} {xy[1]}) scale(.68 .58)"><GridDice kind="tomato" progress={t} knife={p*4>=i && p*4<i+1} /></g>
    {/if}
  {/each}
{/if}
