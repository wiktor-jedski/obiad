<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { pot, lid } from './OssobucoFood.svelte';
  import { oil, fond } from './BeefBourguignonFood.svelte';
  import { oilMeasure } from './BakedWhiteSausageWithSauerkrautFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { plate } from './PierogiFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { mix, part, ease, bowl } from './ZucchiniKitchen.svelte';
  import { food, morsel } from './IrishStewFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const px=108,py=120, bx=241,by=131, scale=.72;
  const lots=[[0,3],[3,6],[6,30],[30,33],[33,36],[36,39],[39,42]];
  const bulbs=sites(24);
  const sparse=[[-37,-4],[2,8],[39,-5]];
  function panX(j:number,alliums:boolean){return px+(alliums?bulbs[j].x*56:sparse[j][0]);}
  function panY(j:number,alliums:boolean){return py+(alliums?bulbs[j].y*12:sparse[j][1]);}
</script>

{#snippet heatOil()}
  {@const t=part(p,.035,.69)}
  {@const heat=ease(p,.02,.67)}
  {@const spread=ease(t,.64,.85)}
  {@render burner(151,177,.79*heat)}
  <g transform="translate(248 73) rotate(-38) scale(.60 .64)">{@render lid()}</g>
  <g transform="translate(-9 2)">{@render pot('#8e7962')}<g transform="translate(160 93)">{@render oil(spread*.76)}
    <path d="M-48 1q8 -3 15 -2m31 8q10 3 19 -.5" fill="none" stroke="#fff1b1" stroke-width="2" opacity={.55*ease(p,.66,.85)} transform="translate({3*Math.sin(p*15)} 0)"/>
  </g></g>
  {@render oilMeasure(t,151,95)}
{/snippet}
{#snippet batches()}
  {@const shallots=step===16}
  {@const start=step===15?0:shallots?2:3}
  {@const count=step===15?2:shallots?1:4}
  {@const dose=shallots?part(p,0,.24):0}
  {@const t=count*part(p,shallots?.23:.025,.97)}
  {@const k=Math.min(count-1,Math.floor(t))}
  {@const f=t-k}
  {@const lot=lots[start+k]}
  {@const feed=part(f,.055,.28)}
  {@const tilt=ease(feed,.035,.27)}
  {@const gone=ease(feed,.79,1)}
  {@const a=.33*tilt}
  {@const ax=85-51*gone}
  {@const ay=58-27*gone}
  {@const cook=ease(f,.29,.57)}
  {@const turn=3*part(f,.31,.565)}
  {@const spoonT=part(f,.60,.97)*(shallots?4:1)}
  {@const group=Math.min(shallots?3:0,Math.floor(spoonT))}
  {@const s=spoonT-group}
  {@const gather=ease(s,.08,.23)}
  {@const carry=ease(s,.23,.69)}
  {@const dump=ease(s,.69,.84)}
  {@const back=ease(s,.85,1)}
  {@const scoopX=shallots?px+(group%2?17:-17):px}
  {@const sx=mix(scoopX,bx,carry)}
  {@const sy=mix(py,by-9,carry)-39*Math.sin(Math.PI*carry)}
  {@const stir=part(f,.27,.57)}
  {@const wave=shallots?Math.sin(4*Math.PI*stir)*Math.sin(Math.PI*stir):0}
  <g transform="translate({px} {py}) scale({scale}) translate(-160 -93)">
    {@render burner(160,177,shallots?.85-.32*ease(p,.01,.17):step===17?.60:.84)}{@render pot('#8d755c')}
    <g transform="translate(160 93)">{@render oil(shallots?.38+.31*ease(dose,.64,.85):.62)}{@render fond(step===15?(k+cook)/2:1)}</g>
  </g>
  <g transform="translate({bx} {by}) scale(.91 .86)">{@render bowl()}</g>
  {#each food.slice(0,lot[0]) as b (b.i)}<g transform="translate({bx+53*b.x} {by+11*b.y-2}) rotate({b.angle*.64}) scale({b.size*.75})">{@render morsel(b.kind,b.i,1)}</g>{/each}
  {#if shallots && p<.24}{@render oilMeasure(dose,px,py)}{/if}
  {#if (k>0 || step===17) && f<.11}<g transform="translate({px} {py}) scale(.62) translate(-159 -120)" opacity={1-ease(f,.085,.11)}>{@render oilBottle(.31*part(f,0,.10))}</g>{/if}
  {#if gone<1 && (!shallots || p>=.22)}<g transform="translate({ax} {ay}) rotate({a*180/Math.PI}) scale(.81 .71)" opacity={(k===0?1:ease(f,0,.05))*(1-gone)}>{@render plate()}</g>{/if}
  {#if f>.585 && f<.99}<g transform="translate({mix(sx,scoopX,back)} {mix(sy+3-11*(1-gather),py-9,back)}) rotate({15*dump*(1-back)}) scale(.88)" opacity={ease(f,.585,.615)-ease(f,.96,.99)}>{@render slotted()}</g>{/if}
  {#each food.slice(lot[0],lot[1]) as b,j (b.i)}
    {@const sx0=shallots?panX(j,true)-px:(j-1)*23}
    {@const sy0=shallots?panY(j,true)-py:j%2*4-2}
    {@const at=.14+.25*j/(lot[1]-lot[0])}
    {@const slide=ease(feed,at-.12,at)}
    {@const fall=part(feed,at,at+.38)}
    {@const dx=mix(sx0,38,slide)}
    {@const dy=sy0*(1-slide)}
    {@const flip=shallots?stir:ease(turn,j+.05,j+.77)}
    {@const jg=shallots?Math.floor(j/6):0}
    {@const g=jg<group?1:jg===group?gather:0}
    {@const deposit=jg<group?1:jg===group?dump:0}
    {@const x=mix(mix(mix(ax+dx*Math.cos(a)-dy*Math.sin(a),panX(j,shallots)+wave*4*Math.cos(j),fall),sx+(shallots?(j%3-1)*9:(j-1)*12),g),bx+53*b.x,deposit)}
    {@const y=mix(mix(mix(ay+dx*Math.sin(a)+dy*Math.cos(a),panY(j,shallots)+wave*2*Math.sin(j),fall*fall),sy+(shallots?Math.floor(j%6/3)*4:j%2),g),by+11*b.y-2,deposit)}
    {#if !shallots || p>=.22}<g transform="translate({x} {y-(shallots?0:8*Math.sin(flip*Math.PI))}) rotate({b.angle*.64+(shallots?14*wave:145*Math.sin(Math.PI*flip))}) scale({b.size*.78} {b.size*.78*(shallots?1:1-.56*Math.sin(flip*Math.PI))})" opacity={k===0?1:ease(f,0,.05)}>{@render morsel(b.kind,b.i,shallots?cook:.2*cook+.8*flip)}</g>{/if}
  {/each}
  {#if f>.285 && f<.59}
    {#if shallots}<g opacity={ease(f,.285,.32)-ease(f,.55,.59)}><WoodenSpoon x={px+43*Math.sin(stir*4*Math.PI)} y={py+8*Math.cos(stir*4*Math.PI)} angle={24+12*wave}/></g>
    {:else}
      {@const j=Math.min(2,Math.floor(turn))}
      {@const u=turn-j}
      {@const reset=ease(u,.80,1)}
      <g transform="translate({mix(panX(j,false),panX(Math.min(2,j+1),false),reset)} {mix(panY(j,false),panY(Math.min(2,j+1),false),reset)-8*Math.sin(ease(u,.05,.77)*Math.PI)-7*(1-ease(u,0,.08))}) rotate({9*Math.sin(u*Math.PI)}) scale(.68)" opacity={ease(f,.285,.31)-ease(f,.565,.59)}>{@render tongs(1-ease(u,0,.1)+ease(u,.73,.87))}</g>
    {/if}
  {/if}
  {#if step!==17 && f>.26 && f<.86}<g opacity={ease(f,.26,.31)-ease(f,.65,.86)}>{@render clock(241,62,'4 min',cook)}</g>{/if}
{/snippet}
{#if step===14}{@render heatOil()}{:else if step>=15 && step<=17}{@render batches()}{/if}
