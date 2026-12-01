<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { counterBase, panToCounter } from './CarbonaraFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { bowl, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { pour } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { steam, plate } from './PierogiFood.svelte';
  import { crustyBread } from './CarbonadaCriollaFood.svelte';
  import { timer } from './PadThai.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { batches, scoops, picked, bowlSites, bite, type Piece } from './ChickpeaChorizoSpinachStewFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const grains=sites(15);
  const pauses:Record<number,[number,number]>={5:[.255,.57],6:[0,.43],7:[0,.38],8:[0,.275],9:[0,.45]};
  const strokes:Record<number,[number,number]>={5:[.575,.93],6:[.55,.91],7:[.655,.935],8:[.698,.86],9:[.42,.945]};
  const feed=$derived(pauses[step]?part(p,...pauses[step]):1);
  const stirring=$derived(strokes[step]?part(p,...strokes[step]):0);
  const turn=$derived(2*Math.PI*ease(stirring,.06,.94));
  const soft=$derived(step===5?ease(p,.58,.96):1);
  const crisp=$derived(step<7?0:step===7?ease(p,.64,.965):1);
  const wilt=$derived(step<9?0:step===9?.68*ease(p,.4,.96):.68);
  const oil=$derived(step===5?ease(p,.05,.19):1);
  const vinegar=$derived(step===8?ease(p,.295,.50):step>8?1:0);
  const water=$derived(step===8?ease(p,.556,.687):step>8?1:0);
  const off=$derived(step===10?ease(p,.035,.525):step===11?1:0);
  const heat=$derived(.63*(1-off)*(step===5?ease(p,.005,.12):1));
  const bubblesUp=$derived(step===8?ease(p,.745,.91):step===9?1:step===10?1-ease(p,.02,.40):0);
  const shot=$derived(step===11?ease(p,.015,.19):0);
  const hero=$derived(step===11?ease(p,.845,.99):0);
  const scooping=$derived(step===11?2*part(p,.19,.845):0);
  const panX=$derived(mix(183.42,77,shot)-214*hero), panY=$derived(mix(120,98,shot));
  const zoom=$derived(1-.24*shot);
  const bx=$derived(394-179*shot-68*hero), by=$derived(123+9*shot-18*hero), bs=$derived(.86+.34*hero);
  const broth='#ae6036';
  function angle(s:Piece){return turn+.2*(Math.sin(turn+s.i)-Math.sin(s.i));}
  function placeX(s:Piece){const a=angle(s);return 146+s.x*Math.cos(a)-s.y*3.5*Math.sin(a);}
  function placeY(s:Piece){const a=angle(s);return 120+s.y*Math.cos(a)+s.x/3.5*Math.sin(a);}
  function removed(s:Piece){const j=picked.get(s.i);return step===11 && j!==undefined && scooping>=j+.18;}
</script>

{#snippet season(t:number, pepper:boolean, x:number)}
  {#if t>0 && t<1}<g opacity={ease(t,0,.07)-ease(t,.82,1)}>{@render shaker(x,pepper,t)}</g>{/if}
  {#each grains as s (s.i)}
    {@const at=.09+.037*s.i}
    {@const fall=part(t,at,at+.24)}
    {#if fall>0}<path d="m-1.3 -.3 1 -1.3 1.7 1.3 -1.3 1.15Z" transform="translate({mix(x+5*Math.sin(at*7*Math.PI),x+27*s.x,fall)} {mix(64+3*Math.sin(at*9*Math.PI),120+10*s.y,fall*fall)}) rotate({s.angle+40*fall})" fill={pepper?'#4c392d':'#fff3d7'} stroke="none" opacity={1-.58*ease(t,at+.24,at+.37)}/>{/if}
  {/each}
{/snippet}

{#snippet measure(kind:'cinnamon'|'paprika'|'vinegar', t:number,x:number)}
  {@const color=kind==='cinnamon'?'#935b35':kind==='paprika'?'#c94927':'#98512f'}
  {@const tip=ease(t,.06,.29)-ease(t,.74,.96)}
  {@const level=1-ease(t,.23,.69)}
  {@const out=ease(t,.81,1)}
  {#if t<1}
    <g transform="translate({x+29*out} {63-17*out}) rotate({-46*tip}) scale(.83)" opacity={1-out}>
      {@render spoon()}
      {#if level>0}<ellipse cy="-1.7" rx={(kind==='cinnamon'?6.4:11.5)*Math.sqrt(level)} ry={(kind==='cinnamon'?2.8:4.4)*level} transform="rotate(-20)" fill={color} stroke="none"/>{/if}
    </g>
  {/if}
  {#if kind==='vinegar'}
    {@const head=ease(t,.22,.35)}
    {@const tail=ease(t,.67,.80)}
    {#if head>tail}<path d="M{x-5} 69 q-4 18 -4 50" fill="none" stroke="#b77b51" stroke-width="3.4" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
  {:else}
    {#each grains as s (s.i)}
      {@const at=.22+.025*s.i}
      {@const fall=part(t,at,at+.25)}
      {@const stir=ease(stirring,.03,.69)}
      {#if fall>0}<ellipse cx={mix(x-5,x-8+s.x*mix(10,48,stir),fall)} cy={mix(67,119+s.y*mix(3,14,stir),fall*fall)} rx={kind==='cinnamon'?1.25:1.75} ry="1.1" fill={color} stroke="none" opacity={1-.74*stir}/>{/if}
    {/each}
  {/if}
{/snippet}

{#snippet surface()}
  {#if oil>0}
    <g transform="translate({mix(159,146,oil)} 120) scale({Math.sqrt(oil)})">
      <path d="M-89 3Q-83 -10 -54 -14Q-31 -16 -18 -23Q3 -29 34 -20Q50 -15 66 -14Q84 -12 90 -3Q96 8 68 13Q41 16 24 22Q-3 29 -35 19Q-54 15 -68 15Q-95 13 -89 3Z" fill="#c6a958" fill-opacity=".41" stroke="#dac47d" stroke-opacity=".62" stroke-width="1.1"/>
      <path d="M-82 2q6 -7 18 -8m73 27q12 -1 23 -6m24 -25 12 3" fill="none" stroke="#efda97" stroke-width="1.65"/>
    </g>
  {/if}
  {#if crisp>0}
    {#each batches[2].food as s (s.i)}
      {#if s.kind==='chorizo'}<g transform="translate({placeX(s)} {placeY(s)}) scale({crisp})"><path d="M-15 1q-2 -4 7 -6q10 -4 19 0q8 4 3 6q-7 4 -16 3q-11 0 -13 -3Z" fill="#d57736" stroke="#eb9f48" stroke-width="1"/></g>{/if}
    {/each}
  {/if}
  {#if vinegar>0}<ellipse cx="145" cy="120" rx={19+74*vinegar} ry={3+26*vinegar} fill="#985331" stroke="none" opacity={.42*vinegar}/>{/if}
  {#if water>0}
    <ellipse cx={mix(169,146,water)} cy="120" rx={94*Math.sqrt(water)} ry={30*Math.sqrt(water)} fill={broth} stroke="#ce8954" stroke-width="1.2"/>
    <path d="M65 124q8 4 17 4m15 -28q7 -2 14 -3m57 43 12 -2m26 -29 11 4" fill="none" stroke="#e9ac66" stroke-width="1.5" opacity={water}/>
  {/if}
{/snippet}

{#snippet skillet()}
  <Skillet/>
  {@render surface()}
  {#each batches as b (b.step)}
    {#if step>b.step || (step===b.step && p>=pauses[step][0])}
      {@const active=step===b.step && feed<1}
      {#if active}{@render feeder(feed)}{/if}
      {#each b.food as s,i (s.i)}
        {#if !removed(s)}
          {@const tx=placeX(s)}
          {@const ty=placeY(s)}
          {@const rotation=s.angle+8*Math.sin(turn)}
          <g transform={active?transfer(feed,i,b.food.length,tx,ty,rotation,s.size):`translate(${tx} ${ty}) rotate(${rotation}) scale(${s.size})`}>
            {@render bite(s,s.step===5?soft:s.step===6?(step===6?ease(p,.44,.94):1):1,crisp,wilt)}
          </g>
        {/if}
      {/each}
    {/if}
  {/each}
  {#if step===5 && p<.255}{@render oilBottle(.30*part(p,0,.255))}
  {:else if step===6 && p>.40 && p<.66}
    {@render season(part(p,.40,.65),false,144)}{@render season(part(p,.425,.66),true,174)}
  {:else if step===7 && p>=.37}
    {@render measure('cinnamon',part(p,.37,.505),139)}
    {#if p>=.505}{@render measure('paprika',part(p,.505,.655),166)}{/if}
  {:else if step===8 && p>=.275 && p<.71}
    {#if p<.395}{@render measure('vinegar',part(p,.275,.395),136)}
    {:else if p<.515}{@render measure('vinegar',part(p,.395,.515),151)}
    {:else}{@render pour(part(p,.515,.71),176,61,119,'#a9cfd2',.82)}{/if}
  {:else if step>=10}
    {@render season(step===10?part(p,.54,.87):1,false,131)}
    {@render season(step===10?part(p,.62,.97):1,true,169)}
  {/if}
  {#if bubblesUp>0}{@render bubbles(p,146,120,87,25,.89*bubblesUp)}{/if}
  {#if stirring>0 && stirring<1}
    {@const reach=ease(stirring,0,.10)-ease(stirring,.91,1)}
    <g opacity={reach}><WoodenSpoon x={146+48*Math.cos(turn)} y={120+16*Math.sin(turn)-21*(1-reach)} angle={22+19*Math.sin(turn)}/></g>
  {/if}
  {#if step>=5}<g transform="translate(144 86)">{@render steam(p,step===5?.40*soft:step===6?.37:step===7?.47:step===8?.35+.5*bubblesUp:step===9?.8:.46)}</g>{/if}
{/snippet}

{#snippet servingDish()}
  <g transform="translate({bx} {by}) scale({bs})">
    <g transform="translate(77 -21) rotate(10) scale(.67 .57)">{@render plate()}</g>
    <g transform="translate(77 -25) rotate(9) scale(.91)">{@render crustyBread()}</g>
    {@render bowl()}
    {#each scoops as load,j (load)}
      {@const f=part(scooping-j)}
      {@const pool=ease(f,.67,.83)}
      {#if pool>0}<ellipse cx={(j?12:-9)*(1-pool)} cy="0" rx={(j?64:52)*Math.sqrt(pool)} ry={(j?14:11)*Math.sqrt(pool)} fill={broth} stroke="#c7824d" stroke-width="1"/>{/if}
    {/each}
  </g>
{/snippet}

{#snippet ladleStew()}
  {#each scoops as s,j (s)}
    {@const f=part(scooping-j)}
    {@const travel=ease(f,.29,.60)}
    {@const sx=panX+s.x*.77*zoom}
    {@const sy=panY+s.y*.77*zoom}
    {@const tx=bx+(j?13:-12)*bs}
    {@const ty=by-1.6*bs}
    {@const tilt=ease(f,.60,.72)-ease(f,.83,.94)}
    {@const lx=mix(sx,tx-8,travel)}
    {@const ly=mix(sy-22*(1-ease(f,.02,.18)),ty-30,travel)-24*Math.sin(Math.PI*travel)-22*ease(f,.84,1)}
    {#if scooping>=j && f<1}
      {@const head=ease(f,.64,.68)}
      {@const tail=ease(f,.79,.84)}
      {#if head>tail}<path d="M{lx+7} {ly+4}Q{tx+2} {ly+13} {tx} {ty}" fill="none" stroke={broth} stroke-width="7" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
      <g transform="translate({lx} {ly}) rotate({34*tilt}) scale(.96) translate(11 1)" opacity={ease(f,0,.055)-ease(f,.89,1)}><KitchenLadle full={ease(f,.17,.27)-ease(f,.65,.82)} liquid={broth}/></g>
    {/if}
    {#if f>=.18}
      {#each s.food as bit,i (bit.i)}
        {@const site=bowlSites[i*2+j]}
        {@const gather=ease(f,.18,.29)}
        {@const drop=part(f,.66+i*.003,.75+i*.005)}
        {@const x=mix(lx+(bit.x-s.x)*.77*zoom,lx+site.x*9,gather)}
        {@const y=mix(ly+(bit.y-s.y)*.77*zoom,ly+site.y*2-1,gather)}
        {@const endX=bx+site.x*55*bs}
        {@const endY=by+(site.y*10-1)*bs}
        <g transform="translate({mix(x,endX,drop)} {mix(y,endY,drop*drop)}) rotate({mix(bit.angle,site.angle,drop)}) scale({bit.size*mix(mix(.77*zoom,.48,gather),.98*bs,drop)})">{@render bite(bit,1,1,.68)}</g>
      {/each}
    {/if}
  {/each}
  {#if scooping>.76}<g transform="translate({bx} {by-22*bs}) scale({bs})">{@render steam(p,ease(scooping,.75,1)*.84)}</g>{/if}
{/snippet}

<g transform="translate({panX} {panY}) scale({zoom}) translate(-183.42 -120)">
  {@render counterBase(off,heat)}
  <g transform={panToCounter(off)}><g transform="translate({146*off} {-14*Math.sin(Math.PI*off)})">{@render skillet()}</g></g>
</g>
{#if step===5 && p>=.57}<g opacity={ease(p,.57,.65)}>{@render timer('3–4 min',part(p,.59,.97))}</g>
{:else if step===6 && p>=.56}<g opacity={ease(p,.56,.63)}>{@render timer('2–3 min',part(p,.57,.97))}</g>
{:else if step===8 && p>=.80}<g opacity={ease(p,.80,.85)}>{@render timer('1–2 min',part(p,.82,.98))}</g>
{:else if step===11}{@render servingDish()}{@render ladleStew()}{/if}
