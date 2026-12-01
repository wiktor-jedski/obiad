<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oilBottle, thermometer, steam } from './ChickenCouscousTools.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { timer } from './PadThai.svelte';
  import { fry } from './PoutineFood.svelte';
  import { strip } from './KapsalonFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  let {id,step,progress:p}:{id:string;step:number;progress:number}=$props();
  const meat=Array.from({length:18},(_,i)=>({i,
    x:86+(i%6)*23.7+(i*3%5),y:104+Math.floor(i/6)*13+(i*7%5),a:i*29%80-39
  }));
  const fries=Array.from({length:16},(_,i)=>({i,x:(i%4-1.5)*22+(i*3%7)-3,y:(Math.floor(i/4)-1.5)*5.5,a:i*17%44-22}));
  const source=(i:number)=>[(i%6-2.5)*8,(Math.floor(i/6)-1)*5-3];
</script>

{#snippet fryMeat()}
  {@const oil=ease(p,.047,.186)}
  {@const tilt=ease(p,.215,.325)-ease(p,.455,.54)}
  {@const exit=ease(p,.49,.59)}
  {@const px=70-148*exit}
  {@const py=62-30*exit}
  {@const ang=.49*tilt}
  {@const turn=part(p,.51,.79)}
  {@const sweep=ease(turn,.095,.85)}
  {@const brown=ease(p,.52,.825)}
  {@render burner(146,169,ease(p,.04,.23))}
  <Skillet />
  {#if oil>0}<g transform="translate({mix(159,146,oil)} 120) scale({Math.sqrt(oil)})"><ellipse rx="82" ry="23.5" fill="#94864c" stroke="#aa995c" stroke-width="1.3"/><path d="M-67 -6 q12 -8 33 -9 M42 14 q15 -2 23 -6" stroke="#dbca85" stroke-width="2.2" fill="none"/></g>{/if}
  {#if exit<1}<g transform="translate({px} {py}) rotate({ang*180/Math.PI}) scale(.57 .63)">{@render plate()}</g>{/if}
  {#if turn>0 && turn<1}
    {@const reach=ease(turn,0,.11)-ease(turn,.87,1)}
    <g transform="translate({mix(89,200,sweep)} {119-25*(1-reach)-6*Math.sin(Math.PI*sweep)}) scale(.9)" opacity={reach}>{@render spatula()}</g>
  {/if}
  {#each meat as m (m.i)}
    {@const start=source(m.i)}
    {@const release=.296+.008*(17-m.i)}
    {@const sliding=ease(p,release-.067,release)}
    {@const drop=part(p,release,release+.09)}
    {@const ox=mix(start[0],43,sliding)}
    {@const oy=mix(start[1],0,sliding)}
    {@const localTurn=part(sweep,Math.max(0,(m.x-119)/120),Math.min(1,(m.x-72)/120))}
    {@const bounce=Math.sin(Math.PI*localTurn)}
    {@const x=mix(px+ox*Math.cos(ang)-oy*Math.sin(ang),m.x,drop)}
    {@const y=mix(py+ox*Math.sin(ang)+oy*Math.cos(ang),m.y,drop*drop)}
    <g transform="translate({x} {y-bounce*(9+m.i%3*3)}) rotate({mix(-18+m.i*3,m.a,drop)+14*bounce}) scale({mix(.65,.85,drop)} {mix(.70,.92,drop)*(1-.66*bounce)})" style="--roast:hsl(24 43% {46-10*brown}%);--grain:hsl(29 44% {67-12*brown}%)">
      {@render strip(id,m.i)}
      {#if brown>0}<path d="M-6 -2 l3 1 m6 1 4 -1" stroke="#72442e" stroke-width="1.45" opacity={brown} fill="none"/>{/if}
    </g>
  {/each}
  {@render oilBottle(p)}
  {#if p>.45}<g opacity={ease(p,.45,.53)}>{@render steam(141,103,p)}</g>{/if}
  {#if p>.515}<g opacity={ease(p,.515,.59)}>{@render timer('6 min',ease(p,.55,.88))}</g>{/if}
  <g transform="translate({meat[16].x-171} {meat[16].y-134})">{@render thermometer(.65+.26*ease(p,.785,.945),'74°C')}</g>
{/snippet}

{#snippet deepFry()}
  {@const lower=ease(p,.065,.285)}
  {@const fan=ease(p,.255,.37)}
  {@const leave=ease(p,.28,.40)-ease(p,.655,.755)}
  {@const collect=ease(p,.73,.80)}
  {@const lift=ease(p,.80,.935)}
  {@const gold=ease(p,.34,.76)}
  {@const splay=fan*(1-collect)}
  {@const sx=mix(129,153,lower)+18*lift}
  {@const sy=mix(49,113,lower)-48*lift}
  {@render burner(153,177,.92)}
  <g transform="translate(153 111) scale(1.28 1.20)">{@render saucepan(id+'-oil',.91,'#ceaa56')}</g>
  <g transform="translate({sx+54*leave} {sy+4-47*leave}) rotate(21) scale(1.35 1.13)" opacity={1-leave}>{@render slotted()}</g>
  {#each fries as s (s.i)}
    {@const x=sx+mix(s.x*.43,s.x*1.04,splay)}
    {@const y=sy+mix(s.y*.59-3,s.y,splay)}
    <g transform="translate({x} {y}) rotate({mix(-25+(s.i*17%47),s.a,splay)}) scale(.79 .86)">{@render fry(s.i,.35+.65*gold)}</g>
  {/each}
  {#if lower>.89 && lift<.2}
    {@const foam=ease(lower,.89,1)*(1-ease(lift,0,.2))}
    {#each fries as s (s.i)}
      {@const wave=(p*8+s.i*.28)%1}
      <ellipse cx={sx+s.x*mix(.49,1.04,splay)+(s.i%2?7:-9)} cy={111.6+s.y+2-2*wave} rx={1.3+2.8*wave} ry={.8+1.35*wave} fill="none" stroke="#fff0b0" stroke-width="1.5" opacity={foam*(1-wave*.88)}/>
    {/each}
  {/if}
  {#if lift>.12 && p<.975}
    {#each [-14,-4,9] as d,j (d)}
      {@const fall=(part(p,.817,.976)*2.5+j*.33)%1}
      <ellipse cx={sx+d} cy={mix(sy+9,112,fall*fall)} rx="1.45" ry="2.45" fill="#e9c66c" stroke="#ba974e" stroke-width=".6" opacity={(1-fall)*ease(lift,.12,.34)}/>
    {/each}
  {/if}
{/snippet}

{#if step===2}{@render fryMeat()}{:else}{@render deepFry()}{/if}
