<svelte:options namespace="svg" />
<script lang="ts">
  import Processor from './FlamicheDough.svelte';
  import {fork} from './CarbonaraFood.svelte';
  import {plate} from './BreadOmeletteFood.svelte';
  import {anchovy,cupPour} from './OssobucoFood.svelte';
  import {basin} from './LazankiWithSauerkrautAndSausageFood.svelte';
  import {towel} from './RatatouilleFood.svelte';
  import {tongs} from './KatsuCoating.svelte';
  import {tap} from './KoshariFood.svelte';
  import {basil,basilBit} from './PorotosGranadosChileanBeanStewFood.svelte';
  import {garlicMash} from './PaprikaCreamPorkStewFood.svelte';
  import {tipPose,feedPose} from './PastaWithMincedMeatAndSpinachFood.svelte';
  import {board,ease,mix,part} from './ZucchiniKitchen.svelte';
  import {crumb,pesto,veg} from './RigatoniWithFennelSausageSauceFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const edges=[-52,-36,-18,0,18,36,55];
  const stacks=[[85,108,.61,-21],[209,108,.65,13],[148,145,.69,-7]];
  const seams=['M-48 -35H1L-4 -14L3 -8L-2 -3L3 3L-2 8L2 12L-4 19L1 34H-48Z','M1 -35H48V34H1L-4 19L2 12L-2 8L3 3L-2 -3L3 -8L-4 -14Z'];
</script>
{#snippet crumble()}
  {@const t=5*part(p,.035,.94)}
  {@const k=Math.min(4,Math.floor(t))}
  {@const f=t-k}
  {@const done=k+Number(f>=.51)}
  {@render board()}
  <g transform="translate(166 121) scale(1.33)">
    <clipPath id="{id}-solid"><rect x={edges[done]} y="-29" width={55-edges[done]} height="50"/></clipPath>
    {#if done<5}<g clip-path="url(#{id}-solid)"><path d="M-51 -4l75 -21 27 9 2 28 -55 6 -48 -4Z" fill="#d4b578" stroke="#9f814f"/><path d="M-51 -4l74 -21 27 9 -49 14 -52 10Z" fill="#f2dea3" stroke="#b79961"/><path d="M-51 -4L51 -16 4 2 -51 14Z" fill="#e9d096" stroke="#c2a374"/>
      <path d="m-15 -6 3 -.7m11 -4 5 -1m12 -6 4 -.6m8 17 2 1m8 -8 3 -.7m-28 15 3 -1" stroke="#c2a56f" stroke-width="1.7"/>
    </g>{/if}
    {#each edges.slice(1) as right,i (right)}
      {#if i<done || done===5}
        {@const free=ease(t,Math.min(i,4)+.51,Math.min(i,4)+.90)}
        {#each [-1,0,1] as r (r)}
          <g transform="translate({(edges[i]+right)/2+(i===5?5:-(6-i)*4.5)*free+r*3} {2+(r*(7+i*.42)+i%2*2)*(1+.38*free)}) rotate({(i*41+r*18)*free}) scale({1+.25*Math.sin(i)})">{@render crumb(i+r+2)}</g>
        {/each}
      {/if}
    {/each}
    {#if p<.986}
      {@const pry=ease(f,.50,.66)-ease(f,.72,.90)}
      {@const down=ease(f,.04,.5)-ease(f,.68,.89)}
      <g transform="translate({mix(edges[k+1],edges[Math.min(k+2,5)],ease(f,.87,1))-4*pry} {-25+26*down}) rotate({-24-17*pry}) scale(.73)" opacity={1-ease(p,.94,.986)}>{@render fork()}</g>
    {/if}
  </g>
{/snippet}
{#snippet rinseDry()}
  {@const water=ease(p,.02,.10)-ease(p,.31,.40)}
  {@const lift=ease(p,.33,.41)}
  {@const move=ease(p,.42,.64)}
  {@const release=ease(p,.62,.70)}
  {@const press=ease(p,.70,.79)-ease(p,.82,.86)+ease(p,.87,.91)-ease(p,.92,.99)}
  {@const dry=ease(p,.79,.92)}
  {@const x=mix(85,226,move)+6*water*Math.sin(p*32)}
  {@const y=mix(123,135,move)-29*Math.sin(Math.PI*move)-7*lift*(1-release)}
  <g transform="translate(-5 31) scale(.57 .82)">{@render basin()}</g>
  {@render tap(90,47,63,water)}
  <g transform="translate(227 139) scale(1.1 .90)">{@render towel(.38*move)}</g>
  <g transform="translate({x} {y}) rotate({-7+12*move}) scale(1.65)">{@render anchovy()}
    {#if dry<1}<path d="M-12 -4q5 -2 9 -1m6 3 6 1" stroke="#c4e3df" fill="none" opacity={(ease(p,.06,.22)-dry)*.95} stroke-width="1.4"/>{/if}
  </g>
  {#if p<.72}<g transform="translate({x+8+20*(1-lift)+14*release} {y-2-29*(1-lift)-19*release}) scale(.69)" opacity={ease(p,.26,.38)-ease(p,.64,.72)}>{@render tongs(1-lift+release)}</g>{/if}
  {#if p>.65 && p<.99}<g transform="translate(226 {98+34*press}) rotate(-7) scale(.77 .67)" opacity={ease(p,.65,.73)-ease(p,.93,.99)}>{@render towel(.68*dry)}</g>{/if}
{/snippet}
{#snippet tear()}
  {@const time=part(p,.03,.95)*3}
  {@render board()}
  {#each seams as d,i (d)}<clipPath id="{id}-leaf{i}"><path {d}/></clipPath>{/each}
  {#each stacks as a,i (a)}
    {@const phase=part(time-i)}
    {@const grip=ease(phase,.07,.29)-ease(phase,.79,.99)}
    {@const split=ease(phase,.35,.76)}
    <g transform="translate({a[0]} {a[1]}) rotate({a[3]}) scale({a[2]})">
      {#each [-1,1] as side (side)}
        <g transform="translate({side*14*split} {side*3*split}) rotate({side*13*split})">
          <g clip-path="url(#{id}-leaf{side<0?0:1})">{@render basil()}</g>
          {#if grip>0}<g transform="translate({side*15} {-3-15*(1-grip)}) scale({side*.73} .73)" opacity={grip}>{@render tongs(1-grip)}</g>{/if}
        </g>
      {/each}
    </g>
  {/each}
{/snippet}
{#snippet process(green:boolean)}
  {@const pour=part(p,.015,green?.40:.32)}
  {@const rim=green?44:62}
  {@const oil=part(p,.31,.47)}
  {@const water=part(p,.47,.60)}
  {@const start=green?.50:.69}
  {@const lid=ease(p,green?.38:.57,start)-ease(p,.90,.995)}
  {@const pulse=Math.sin(part(p,start,.90)*Math.PI*(green?4:8))}
  {@const chop=ease(p,start,.90)}
  {@const jiggle=1.5*pulse}
  <defs>
    <clipPath id="{id}-machine"><rect x="90" y="72" width="155" height="106"/></clipPath>
    <clipPath id="{id}-lid"><path d="M99 77Q99 75 102 75H139L141 57H139V52H174V59H171L175 75H220Q223 76 222 80V87H100Z"/></clipPath>
  </defs>
  <g transform="translate({12+jiggle} 0)" clip-path="url(#{id}-machine)"><Processor step={1} progress={0}/></g>
  {#if pour<1}<g transform={tipPose(pour,145,63,rim,86)} opacity={1-ease(pour,.81,1)}>{@render plate()}</g>{/if}
  {#if green || oil>0}
    <ellipse cx={173+jiggle} cy="128" rx={green?42:42*ease(oil,.22,.85)} ry={green?9:9*ease(oil,.22,.85)} fill="#d8bd69" stroke="#bc9d51" stroke-width=".8" opacity={green?.65:1-.74*chop}/>
  {/if}
  {#if green || chop>0}
    <g transform="translate({173+jiggle} 128) scale({green?1.64:1.64*Math.sqrt(chop)} {green?1:Math.sqrt(chop)})">{@render pesto(green?chop:0)}</g>
  {/if}
  {#if chop<1}
    {#each veg.slice(0,green?22:14) as s (s.i)}
      {@const anch=!green && s.i===1}
      {@const garlic=!green && s.i===2}
      {@const sx=green?s.x*.69:anch?-.70:garlic?.69:.31*s.x}
      {@const sy=green?s.y+.16:anch?-.15:garlic?-.28:.53*s.y+.20}
      <g transform="{feedPose(pour,145,63,rim,sx,sy,s.i/(green?21:13),173+37*s.x+jiggle,123+7*s.y-3*Math.abs(pulse))} rotate({s.angle*(anch||garlic?.3:1)+19*pulse}) scale({(1-.8*chop)*(anch?.93:garlic?.82:green?1.85:1.09)})" opacity={1-ease(chop,.54,1)}>
        {#if green}{@render basilBit(s.i)}{:else if anch}{@render anchovy()}{:else if garlic}{@render garlicMash()}{:else}{@render crumb(s.i)}{/if}
      </g>
    {/each}
  {/if}
  {#if !green && p>=.31 && p<.47}<g opacity={ease(oil,0,.1)-ease(oil,.87,1)}>{@render cupPour(oil,186,52,174,124,'#dbbd57',.63,.65)}</g>{/if}
  {#if !green && p>=.47 && p<.60}<g opacity={ease(water,0,.08)-ease(water,.87,1)}>{@render cupPour(water,194,61,181,125,'#aed2d2',.30,.53)}</g>{/if}
  {#if lid>0}<g transform="translate({12+jiggle+39*(1-lid)} {-40*(1-lid)})" opacity={Math.min(1,3*lid)}><g clip-path="url(#{id}-lid)"><Processor step={2} progress={1}/></g></g>{/if}
  {#if Math.abs(pulse)>.03}<circle cx={208+jiggle} cy="160" r="6.4" fill="#e1ab50" stroke="none" opacity={Math.abs(pulse)}/>{/if}
{/snippet}
{#if step===21}{@render crumble()}{:else if step===22}{@render rinseDry()}{:else if step===24}{@render tear()}{:else if step===25 || step===26}{@render process(step===26)}{/if}
