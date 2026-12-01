<svelte:options namespace="svg" />
<script lang="ts">
  import { burner, wok } from './KitchenWok.svelte';
  import { spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { plate } from './PierogiFood.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { chicken, meat } from './SweetAndSourChickenFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const cx=144,cy=114;
  const groups=[0,1,2,3,0,1,2,3,3,0,1,2];
  const scoops=[-55,-27,4,39];
  const oilAmount=$derived(step===8?0:step===9?ease(p,.12,.76):step===13?.78+.22*ease(p,.41,.75):step===12?1-.22*ease(p,.27,.87):1);
  const wide=$derived(step===12?ease(p,0,.2):step===13?1-ease(p,0,.28):0);
  const heat=$derived(step===8?ease(p,.02,.36):step===13?1-.43*ease(p,.08,.36):1);
  const swirl=$derived(step===9?Math.sin(part(p,.43,.89)*Math.PI*2):0);
  const cameraSize=$derived(1-.32*wide);
  const cameraX=$derived(-12*wide);
  const cameraY=$derived(52*wide);
  const px=$derived(236+115*(1-wide));
  const py=149;
  const panX=(x:number)=>cameraX+cameraSize*(cx+x);
  const panY=(y:number)=>cameraY+cameraSize*(cy+y);
  const plateX=(x:number)=>px+x*.66;
  const plateY=(y:number)=>py+y*.7;
</script>

{#snippet water()}
  {@const dip=ease(p,.16,.31)-ease(p,.62,.83)}
  {@const fall=part(p,.40,.52)}
  {@const splash=ease(p,.52,.56)-ease(p,.60,.69)}
  <g transform="translate({155+20*(1-dip)} {66-11*(1-dip)}) rotate({3-16*ease(p,.3,.43)}) scale(.83)" opacity={1-ease(p,.61,.8)}>
    {@render spoon()}
    <ellipse rx={8*(1-fall)} ry={3*(1-fall)} fill="#a7dce5" stroke="none"/>
  </g>
  {#if p>=.39 && fall<1}<path d="M0 -5 Q-1 -2 -3 1 Q-4 5 0 5 Q4 5 3 1Z" transform="translate({152-6*fall} {70+42*fall*fall})" fill="#b9e2e8" stroke="#80a9b5" stroke-width="1"/>{/if}
  <g transform="translate(146 114)" opacity={splash} fill="#b1dce3" stroke="#96c9d6" stroke-width="1"><ellipse rx="7.4" ry="2.3"/><path d="m-7 -4 -4 -5 m17 4 4 -4 m-9 4 1 -5" fill="none" stroke-width="2"/></g>
  <g transform="translate(0 {-13*ease(p,.58,.82)})" opacity={ease(p,.52,.61)-ease(p,.69,.88)}>{@render steam(147,114,p)}</g>
{/snippet}

{#snippet loadChicken()}
  {@const tilt=ease(p,.025,.17)}
  {@const leave=ease(p,.39,.53)}
  {@const rest=ease(p,.60,.93)}
  {@const arrange=ease(p,.37,.59)}
  {@const a=48*tilt*Math.PI/180}
  <g transform="translate({80-55*leave} {52-40*leave}) rotate({48*tilt}) scale(.7 .66)" opacity={1-leave}>{@render bowl()}</g>
  {#each meat as s (s.i)}
    {@const delay=(s.i%4)*.027+Math.floor(s.i/4)*.014}
    {@const slide=ease(p,.07+delay,.21+delay)}
    {@const fall=part(p,.21+delay,.34+delay)}
    {@const bx=mix(s.x*.63,49,slide)}
    {@const by=mix(s.y*.60,-2,slide)}
    {@const endX=cx+s.x*(.52+.48*arrange)}
    {@const endY=cy+s.y*(.63+.37*arrange)}
    <g transform="translate({mix(80+bx*Math.cos(a)-by*Math.sin(a),endX,fall)} {mix(52+bx*Math.sin(a)+by*Math.cos(a),endY,fall*fall)}) rotate({s.angle-24*Math.sin(Math.PI*fall)}) scale({.72+.11*fall+(s.i===11?.16*fall:0)})">
      {@render chicken(s.i,1,0,rest)}
    </g>
  {/each}
  {#if p>.31 && p<.64}
    {@const sweep=part(p,.34,.59)}
    {@const dip=ease(p,.31,.36)-ease(p,.58,.64)}
    <g opacity={dip}><WoodenSpoon x={cx+56*Math.sin(2*Math.PI*sweep)} y={cy+4*Math.cos(2*Math.PI*sweep)-20*(1-dip)} angle={22+17*Math.sin(2*Math.PI*sweep)}/></g>
  {/if}
  {#if p>.54}<g opacity={ease(p,.54,.64)}>{@render timer('1 min',rest)}</g>{/if}
{/snippet}

{#snippet flip()}
  {@const turns=4*part(p,.03,.69)}
  {@const g=Math.min(3,Math.floor(turns))}
  {@const f=turns-g}
  {@const lift=Math.sin(Math.PI*part(f,.20,.71))}
  {@const next=Math.min(3,g+1)}
  {@const sx=mix(scoops[g],scoops[next],ease(f,.72,1))}
  {#if p<.79}<g transform="translate({cx+sx+10} {cy+5-14*lift-22*(1-ease(p,.005,.055))+(-29)*ease(p,.68,.77)}) rotate({-16-26*lift}) scale(.88 .78)" opacity={ease(p,0,.035)-ease(p,.68,.78)}>{@render spatula()}</g>{/if}
  {#each meat as s (s.i)}
    {@const roll=part(turns,groups[s.i]+.22,groups[s.i]+.69)}
    {@const front=roll>=.5}
    {@const up=Math.sin(Math.PI*roll)}
    {@const size=s.i===11?.99:.83}
    <g transform="translate({cx+s.x+4*up} {cy+s.y-17*up}) rotate({s.angle+(front?-9:0)}) scale({size} {size*(.16+.84*Math.abs(Math.cos(Math.PI*roll)))})">
      {@render chicken(s.i,front?0:1,front?1:0,1)}
    </g>
  {/each}
  {#if p>.59}<g opacity={ease(p,.59,.70)}>{@render timer('1 min',ease(p,.69,.95))}</g>{/if}
{/snippet}

{#snippet removeChicken()}
  {@const time=4*part(p,.17,.97)}
  {@const g=Math.min(3,Math.floor(time))}
  {@const f=time-g}
  {@const trip=ease(f,.16,.69)}
  {@const lift=Math.sin(Math.PI*trip)}
  {@const reset=ease(f,.74,.98)}
  {@const sx=mix(mix(panX(scoops[g]),plateX(scoops[g]),trip),panX(scoops[Math.min(g+1,3)]),reset)}
  {@const sy=mix(mix(panY(0),py,trip)-41*lift,panY(0),reset)-25*Math.sin(reset*Math.PI)}
  <g transform="translate({px} {py}) scale(1.05 .95)">{@render plate()}</g>
  {#if p>.14 && p<.98}<g transform="translate({sx} {sy+2}) rotate({-15+22*trip}) scale(.79)" opacity={ease(p,.14,.19)-ease(p,.94,.98)}>{@render slotted()}</g>{/if}
  {#each meat as s (s.i)}
    {@const k=groups[s.i]}
    {@const f=part(time,k,k+1)}
    {@const trip=ease(f,.16,.69)}
    {@const lift=Math.sin(Math.PI*trip)}
    <g transform="translate({mix(panX(s.x),plateX(s.x),trip)} {mix(panY(s.y),plateY(s.y),trip)-41*lift}) rotate({s.angle-9+7*trip}) scale({(s.i===11?.99:.83)*mix(cameraSize,.88,trip)})">{@render chicken(s.i,0,1,1)}</g>
  {/each}
  {#if f>.23 && f<.47}
    {@const d=part(f,.23,.47)}
    <path d="M0 -2 Q-3 2 0 3 Q3 2 0 -2Z" transform="translate({panX(scoops[g])+4+8*d} {panY(0)-15+15*d*d})" fill="#eac169" stroke="none"/>
  {/if}
{/snippet}

<g transform="translate({cameraX} {cameraY}) scale({cameraSize})">
  {@render burner(heat)}
  <g transform="translate({cx+9*swirl} {cy-5*Math.abs(swirl)}) rotate({8*swirl})">{@render wok(oilAmount)}</g>
</g>
{#if step===8}{@render water()}
{:else if step===9}<g transform="translate(0 -6)">{@render oilBottle(part(p,.015,.52)*.31)}</g>
{:else if step===10}{@render loadChicken()}
{:else if step===11}{@render flip()}
{:else if step===12}{@render removeChicken()}
{:else if step===13}
  {#if wide>0}
    <g transform="translate({px} {py}) scale(1.05 .95)">{@render plate()}</g>
    {#each meat as s (s.i)}<g transform="translate({plateX(s.x)} {plateY(s.y)}) rotate({s.angle-2}) scale({(s.i===11?.99:.83)*.88})">{@render chicken(s.i,0,1,1)}</g>{/each}
  {/if}
  {#if p>=.28}<g transform="translate(0 -6)">{@render oilBottle(part(p,.28,.84)*.31)}</g>{/if}
  <g fill="none" stroke="#f2d383" stroke-width="1.35" opacity={ease(p,.66,.85)}><path d="M100 {cy+1} q15 -3 23 -2 m44 5 14 -1"/></g>
{/if}
