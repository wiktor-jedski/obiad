<svelte:options namespace="svg" />
<script lang="ts">
  import {pot} from './MacaroniPieFood.svelte';
  import {burner} from './CarbonaraFood.svelte';
  import {oilBottle,steam} from './ChickenCouscousTools.svelte';
  import {bubbles} from './OssobucoFood.svelte';
  import {source,sprinkle,rangeClock} from './KoshariFood.svelte';
  import {feedPose} from './PastaWithMincedMeatAndSpinachFood.svelte';
  import {basin,colander} from './LazankiWithSauerkrautAndSausageFood.svelte';
  import {slotted} from './BeefStewTools.svelte';
  import {bowl,ease,mix,part} from './ZucchiniKitchen.svelte';
  import {pasta,tube} from './RigatoniWithFennelSausageSauceFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const deg=Math.PI/180;
  const bowls=[[184,95,.77],[231,144,.89]];
</script>
{#snippet boil()}
  {@const load=part(p,.36,.78)}
  {@const hot=ease(p,.08,.36)}
  {@const soften=ease(p,.55,.95)}
  {@render burner(151,170,.55+.35*hot)}
  <g transform="translate(151 113) scale(1.08)">{@render pot('#a2c9ca')}</g>
  {#if p<.30}{@render sprinkle(part(p,0,.26),163,112,'#fff9e6',.97)}{/if}
  {#if p>=.30}<g opacity={ease(p,.30,.36)}>{@render source(load,131,62,43)}
    {#each pasta as s (s.i)}
      <g transform="{feedPose(load,131,62,43,s.x,s.y,s.i/27,151+53*s.x+soften*Math.sin(16*p+s.i),112+9*s.y)} rotate({s.angle+soften*4*Math.sin(12*p+s.i)}) scale(.75)">{@render tube(soften)}</g>
    {/each}
  </g>{/if}
  {@render bubbles(p,151,113,59,12,hot)}<g opacity={hot}>{@render steam(170,93,p)}</g>
  <g opacity={ease(p,.59,.78)}>{@render rangeClock(251,42,'12–14 min',soften)}</g>
{/snippet}
{#snippet drainReturn()}
  {@const move=ease(p,.4,.64)}
  {@const px=mix(133,195,move)}
  {@const py=mix(71,129,move)}
  {@const size=mix(.78,1,move)}
  {@const tilt=36*(ease(p,.025,.14)-ease(p,.38,.61))}
  {@const water=1-ease(p,.12,.43)}
  {@const lift=ease(p,.52,.73)}
  {@const out=ease(p,.93,1)}
  {@const bx=mix(161,143,lift)+67*out}
  {@const by=mix(118,84,lift)-40*out}
  {@const bt=-43*(ease(p,.63,.76)-ease(p,.93,1))}
  {@const stream=ease(p,.11,.17)-ease(p,.39,.45)}
  <g opacity={1-move}>{@render basin()}</g>
  <g transform="translate({px} {py}) rotate({tilt}) scale({size}) translate(-65 0)">
    {@render pot('#918477')}
    {#if water>0}<clipPath id="{id}-water"><ellipse rx="60" ry="15"/></clipPath><rect x={60-122*water} y="-15" width="122" height="30" clip-path="url(#{id}-water)" fill="#a2c9ca" stroke="none"/>{/if}
  </g>
  {#if stream>0}<path d="M133 71Q161 78 184 118" fill="none" stroke="#9ac8cf" stroke-width={7*stream}/><path d="M133 71Q162 78 185 118" fill="none" stroke="#d7e9de" stroke-width={2*stream}/>{/if}
  <g transform="translate({bx} {by}) rotate({bt}) scale(.82) translate(60 0)" opacity={1-out}>{@render colander()}</g>
  {#if p>.18 && p<.55}<g opacity={ease(p,.18,.23)-ease(p,.44,.55)}>{#each [-18,-11,0,9,21] as dx,i (dx)}<path d="M{211+dx} {153+19*((p*8+i*.23)%1)**2}q-3 4 -.6 5q3 0 .6 -5Z" fill="#a3ced0" stroke="#799fa5" stroke-width=".6"/>{/each}</g>{/if}
  {#each pasta as s (s.i)}
    {@const at=.12+.14*s.i/27}
    {@const slip=ease(p,at-.075,at)}
    {@const fall=part(p,at,at+.135)}
    {@const back=.715+.106*s.i/27}
    {@const slide=ease(p,back-.11,back)}
    {@const drop=part(p,back,back+.118)}
    {@const dx=(-65+s.x*50)*size*(1-slip)}
    {@const dy=10*s.y*size*(1-slip)}
    {@const ex=(60+49*s.x)*.82*(1-slide)}
    {@const ey=(8*s.y-2)*.82*(1-slide)}
    {@const sx=px+dx*Math.cos(tilt*deg)-dy*Math.sin(tilt*deg)}
    {@const sy=py+dx*Math.sin(tilt*deg)+dy*Math.cos(tilt*deg)}
    {@const cx=bx+ex*Math.cos(bt*deg)-ey*Math.sin(bt*deg)}
    {@const cy=by+ex*Math.sin(bt*deg)+ey*Math.cos(bt*deg)}
    <g transform="translate({mix(mix(sx,cx,fall),130+50*s.x,drop)} {mix(mix(sy,cy,fall*fall),129+10*s.y-2,drop*drop)}) rotate({s.angle+tilt*(1-fall)+bt*fall*(1-drop)}) scale(.75)">{@render tube()}</g>
  {/each}
{/snippet}
{#snippet tossOil()}
  {@const oil=ease(p,.09,.41)}
  {@const beat=part(p,.4,.92)*2}
  {@const phase=beat-Math.floor(beat)}
  {@const toss=Math.sin(Math.PI*phase)}
  {@const px=145-7*Math.sin(phase*Math.PI*2)}
  {@const py=123-11*toss}
  <g transform="translate({px} {py}) rotate({-8*Math.sin(phase*Math.PI*2)}) scale(1.15)">{@render pot('#938576')}
    {#each pasta as s (s.i)}
      {@const turn=beat*Math.PI}
      <g transform="translate({50*(s.x*Math.cos(turn)-s.y*Math.sin(turn))} {10*(s.x*Math.sin(turn)+s.y*Math.cos(turn))-2-(13+14*(s.x+1))*toss*toss}) rotate({s.angle+beat*180}) scale(.8)">{@render tube(1,oil)}</g>
    {/each}
    {#if oil>0 && p<.57}<g opacity={oil*(1-ease(p,.40,.57))}><path d="M10 -2q7 -5 16 -1t11 -1m-45 8q9 2 17 -.5" stroke="#f3d16f" stroke-width="2.7" fill="none"/></g>{/if}
  </g>
  <g transform="translate(-3 -2)">{@render oilBottle(.30*part(p,.01,.46))}</g>
{/snippet}
{#snippet portions()}
  {@const time=part(p,.02,.94)*4}
  {@const k=Math.min(3,Math.floor(time))}
  {@const f=time-k}
  {@const target=bowls[k%2]}
  {@const fly=ease(f,.22,.69)}
  {@const back=ease(f,.84,1)}
  {@const sx=mix(75,target[0],fly)-back*(target[0]-75)}
  {@const sy=mix(111,target[1]-15,fly)-32*Math.sin(Math.PI*fly)+back*(111-target[1]+15)-25*Math.sin(Math.PI*back)}
  <g transform="translate(75 112) scale(.80)">{@render pot('#938576')}</g>
  {#each bowls as b (b)}<g transform="translate({b[0]} {b[1]}) scale({b[2]})">{@render bowl()}</g>{/each}
  {#if p<.97}<g transform="translate({sx} {sy+2-16*(1-ease(f,0,.15))*(k===0?1:0)}) scale(.82)" opacity={1-ease(p,.91,.97)}>{@render slotted()}</g>{/if}
  {#each pasta as s (s.i)}
    {@const n=s.i%4}
    {@const phase=part(time-n)}
    {@const gather=ease(phase,.03,.22)}
    {@const move=ease(phase,.22,.69)}
    {@const release=ease(phase,.69,.86)}
    {@const dest=bowls[n%2]}
    <g transform="translate({mix(mix(75+38*s.x,75+10*s.x,gather),dest[0]+s.x*(10+39*release)*dest[2],move)} {mix(mix(110+7*s.y,109+4*s.y,gather),dest[1]-16+13*release+s.y*(3+8*release),move)-32*Math.sin(Math.PI*move)}) rotate({s.angle+12*move}) scale({.65+.1*move})">{@render tube(1,1)}</g>
  {/each}
{/snippet}
{#if step===16}{@render boil()}{:else if step===18}{@render drainReturn()}{:else if step===19}{@render tossOil()}{:else if step===20}{@render portions()}{/if}
