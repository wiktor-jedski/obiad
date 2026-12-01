<svelte:options namespace="svg" />

<script module lang="ts">
  import { spoon, ease, part } from './ZucchiniKitchen.svelte';
  export { tablespoonOil };
</script>

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { bowl, mix } from './ZucchiniKitchen.svelte';
  import { batterBowl, beat, cupPour } from './PancakeBatter.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { shells, eggContents } from './CrackedEgg.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { shreds, shred, scattered, mound, batterColor, eggMix } from './CarrotPancakesFood.svelte';
  let {step, progress: t}: {step: number; progress: number} = $props();
  const dust = sites(18);
  const dry = [
    {from:45, x:124, start:0, end:.25, size:.36, color:'#fff6dc'},
    {from:152, x:149, start:.18, end:.40, size:.68, color:'#f8f2e7'},
    {from:261, x:185, start:.33, end:.56, size:.45, color:'#eddbb6'}
  ];
  const streaks = [[-32,0,-12],[4,-5,4],[32,2,-9],[-6,6,6]];
</script>

{#snippet tablespoonOil(p: number, x: number, y: number)}
  {@const tilt = ease(p,.05,.27)-ease(p,.69,.86)}
  {@const empty = ease(p,.24,.63)}
  {@const out = ease(p,.71,1)}
  {@const head = part(p,.24,.34)}
  {@const tail = part(p,.63,.73)}
  {#if out<1}
    <g transform="translate({x+28*out} {y-46-12*out}) rotate({-46*tilt}) scale(.79) translate(12 -3)" opacity={1-out}>
      {@render spoon()}
      {#if empty<1}<ellipse transform="rotate(-20)" cy="-1.6" rx={12*(1-empty)} ry={4.6*(1-empty)} fill="#d5b14d" stroke="#b69741" stroke-width=".9" />{/if}
    </g>
  {/if}
  {#if head>tail}<path d="M{x} {y-46} q-2 16 0 46" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke="#dfbb50" stroke-width="3.5" />{/if}
{/snippet}

{#snippet dryBowl()}
  {@const whisk = part(t,.605,1)}
  {@const blend = ease(whisk,.12,.87)}
  {@const salt = part(t,.49,.665)}
  <g transform="translate(158 132)">
    {@render bowl()}
    <g transform="translate({-5*(1-blend)} 1) scale({.91+.26*blend} {1.06-.22*blend})">{@render mound()}</g>
    {#each dry as d,i (d.x)}
      {@const f = part(t,d.start,d.end)}
      <g transform="translate({(d.x-158)*(1-blend)} {-2+(i%2)*2}) scale({[.46,.28,.64][i]})" opacity={1-blend}>{@render mound(ease(f,.44,.74),d.color,i===2)}</g>
    {/each}
    {#if salt>0 && blend<1}
      {#each dust as s (s.i)}
        <rect x={32+s.x*9} y={s.y*3} width="1.7" height="1.5" fill="#fffdf2" stroke="none" opacity={ease(salt,.23+s.i*.018,.36+s.i*.018)*(1-blend)} />
      {/each}
    {/if}
    {#if whisk>0 && whisk<1}<path d="M-48 0 q16 -9 36 -7 m13 12 q21 1 36 -4" transform="translate({3*Math.sin(whisk*24)} 0)" fill="none" stroke="#cabb9b" stroke-width="1.7" opacity={Math.sin(whisk*Math.PI)} />{/if}
  </g>
  {#each dry as d,i (d.x)}
    {@const f = part(t,d.start,d.end)}
    {@const lift = ease(f,.05,.32)}
    {@const gone = ease(f,.75,1)}
    {@const right = i===0 ? 1 : -1}
    {@const edge = i===1 ? -12 : right*63}
    {@const x = mix(d.from+edge*d.size,d.x,lift)+50*right*-gone}
    {@const y = mix(73+(i%2)*3,64,lift)-41*gone}
    {@const tilt = ease(f,.27,.46)-ease(f,.72,.92)}
    {#if f<1}<g transform="translate({x} {y}) rotate({right*57*tilt}) scale({d.size}) translate({-edge} 0)" opacity={1-gone}>
      {#if i===1}{@render spoon()}{:else}{@render bowl()}{/if}
      <g transform="scale({i===1 ? .27 : 1.05})">{@render mound(1-ease(f,.37,.67),d.color,i===2)}</g>
      {#if i===0}<g transform="translate(0 26) rotate(-13)"><path d="M-12 0 q-2 -10 8 -12 q11 -4 17 4 q7 9 -3 13 q-10 5 -19 2Z" fill="#d7ba82" stroke="#977e54" /><path d="M-6 -4 h2 m4 6 h2 m4 -9 h1" stroke="#907b57" stroke-width="2.4" /></g>{/if}
      {#if i===2}<path d="M-14 23 l10 -5 9 5 -10 6Z m0 0 v9 l9 6 v-9 m0 9 10 -6 v-9" fill="#f2e7cd" stroke="#a4987f" stroke-width="1.6" />{/if}
    </g>{/if}
    {#if f>.35 && f<.77}
      {#each dust as s (s.i)}
        {@const fall = part(f,.35+s.i*.016,.49+s.i*.016)}
        {#if fall>0 && fall<1}<ellipse cx={d.x+6*s.x*fall} cy={mix(64,125+s.y*3,fall*fall)} rx={1.2+(i!==1 ? .75 : 0)} ry="1.2" fill={d.color} stroke="none" />{/if}
      {/each}
    {/if}
  {/each}
  {#if t>=.475 && salt<1}
    <g opacity={ease(t,.475,.50)-ease(salt,.74,1)}>{@render shaker(190,false,salt)}</g>
    {#each dust as s (s.i)}
      {@const fall = part(salt,.11+.021*s.i,.38+.021*s.i)}
      {#if fall>0 && fall<1}<circle cx={190+s.x*7*fall} cy={mix(63,129,fall*fall)} r="1.05" fill="#fff8df" stroke="none" />{/if}
    {/each}
  {/if}
  <g class="mixing-whisk">{@render beat(158,125,whisk,false)}</g>
{/snippet}

{#snippet eggBowl()}
  {@const crack = part(t,.015,.27)}
  {@const drop = ease(crack,.27,.58)}
  {@const jug = part(t,.19,.49)}
  {@const milk = ease(jug,.26,.74)}
  {@const oilTime = part(t,.435,.666)}
  {@const oil = ease(oilTime,.32,.72)}
  {@const whisk = part(t,.61,1)}
  {@const blend = ease(whisk,.12,.86)}
  <g transform="translate(158 132)">
    {@render batterBowl(`hsl(${46-4*blend} ${42+31*blend}% ${92-20*blend}%)`,milk*(.8+.2*blend))}
    {#if crack>.27 && blend<1}
      <g transform="translate(-13 {-67+67*drop}) scale({mix(.38,1.05,drop)*(1+.5*blend)} {mix(1.15,.88,drop)*(1-.48*blend)})" opacity={1-blend}>{@render eggContents()}</g>
    {/if}
    {#each dust as s (s.i)}
      {#if s.i%3===0 && oil>0 && blend<1}<ellipse cx={23+14*s.x-20*blend} cy={s.y*5} rx={(2.2+s.i%4)*oil} ry={1.7*oil} opacity={1-blend} fill="#debb5b" stroke="#c5a551" stroke-width=".65" />{/if}
    {/each}
    <path d="M-49 0 Q-38 -9 -12 -7 M9 7 Q39 9 48 1" fill="none" stroke="#d8ad60" stroke-width="2" opacity={Math.sin(whisk*Math.PI)} />
    <ellipse rx="63.7" ry="13" fill={eggMix} stroke="none" opacity={ease(blend,.75,1)} />
  </g>
  {#if crack<1}<g transform="translate(-34 {20*ease(crack,.63,.93)})">{@render shells(crack)}</g>{/if}
  {#if t>=.177}<g opacity={ease(t,.177,.202)}>{@render cupPour(jug,155,132,'#fff7e4',.85,72)}</g>{/if}
  {#if t>=.42}<g opacity={ease(t,.42,.45)}>{@render tablespoonOil(oilTime,181,132)}</g>{/if}
  <g class="mixing-whisk">{@render beat(158,132,whisk,false)}</g>
{/snippet}

{#snippet stirIn()}
  {@const tip = ease(t,.035,.28)-ease(t,.48,.59)}
  {@const out = ease(t,.48,.61)}
  {@const lipX = 121-16*out}
  {@const lipY = 76+9*tip-8*out}
  {@const swirl = 2*Math.PI*2*ease(t,.47,.925)}
  {@const mixed = ease(t,.47,.9)}
  {@const dip = ease(t,.41,.5)-ease(t,.91,.985)}
  <g transform="translate(158 132)">{@render batterBowl(eggMix)}</g>
  {#if out<1}<g transform="translate({lipX} {lipY}) rotate({58*tip}) scale(.64) translate(-68 0)" opacity={1-out}>{@render bowl()}</g>{/if}
  {#each shreds as s (s.i)}
    {@const start = .18+.20*(1-s.x)/2+.018*(s.i%3)}
    {@const slide = ease(t,start-.08,start)}
    {@const fall = part(t,start,start+.11)}
    {@const a = tip*Math.PI*58/180}
    {@const u = (45*s.x-68)*.64*(1-slide)}
    {@const v = (8*s.y-4*(1-Math.abs(s.x)))*.64*(1-slide)}
    {@const spreadX = mix(-22+24*s.x,54*s.x,mixed)}
    {@const spreadY = mix(-1+6*s.y,10*s.y,mixed)}
    {@const x = mix(lipX+u*Math.cos(a)-v*Math.sin(a),158+spreadX*Math.cos(swirl)-5.4*spreadY*Math.sin(swirl),fall)}
    {@const y = mix(lipY+u*Math.sin(a)+v*Math.cos(a),132+spreadX/5.4*Math.sin(swirl)+spreadY*Math.cos(swirl),fall*fall)}
    <g transform="translate({x} {y}) rotate({s.angle+tip*48*(1-fall)+swirl*14}) scale({mix(.64,1,fall)})">{@render shred(s.i)}</g>
  {/each}
  {#if dip>0}<g opacity={Math.min(1,4*dip)}><WoodenSpoon x={158+39*Math.sin(swirl)+34*(1-dip)} y={132+8*Math.cos(swirl)-39*(1-dip)} angle={26+13*Math.sin(swirl)} /></g>{/if}
{/snippet}

{#snippet foldIn()}
  {@const tip = ease(t,.045,.22)-ease(t,.39,.49)}
  {@const gone = ease(t,.40,.52)}
  {@const pour = ease(t,.19,.375)}
  {@const lipY = 72+17*tip-6*gone}
  {@const folds = 2*part(t,.38,.95)}
  {@const pass = Math.min(1,Math.floor(folds))}
  {@const f = folds-pass}
  {@const sweep = ease(f,.13,.69)}
  {@const lift = Math.sin(Math.PI*ease(f,.34,.86))}
  {@const right = pass ? -1 : 1}
  {@const bury = (pass+sweep)/2}
  {@const contact = ease(t,.34,.408)-ease(t,.94,.995)}
  <g transform="translate(158 132)">
    {@render batterBowl(eggMix)}<ellipse rx="63" ry="12.7" fill={batterColor} stroke="none" opacity={bury} />
    {@render scattered(0,bury)}
    {#if pour>0 && bury<1}
      <g transform="translate(-9 -1) scale(.83 .8)">{@render mound(pour*(1-ease(bury,.02,.57)))}</g>
      {#each streaks as s,i (s)}
        {@const left = 1-ease(bury,.12+.12*i,.57+.13*i)}
        {#if left>0}<path transform="translate({s[0]} {s[1]}) rotate({s[2]}) scale({Math.sqrt(left)*pour} {left*pour})" d="M-13 1 q5 -2 9 -2.7 t13 -.4 q6 -.5 7 .1 q-6 2.8 -15 3 q-10 2.7 -14 0Z" fill="#f6ead1" stroke="#ccb99a" stroke-width=".65" />{/if}
      {/each}
    {/if}
  </g>
  {#if gone<1}
    <g transform="translate({126-17*gone} {lipY}) rotate({56*tip}) scale(.67) translate(-68 0)" opacity={1-gone}>
      {@render bowl()}<g transform="translate({36*pour} 0)">{@render mound(1-pour)}</g>
    </g>
    {#each dust as s (s.i)}
      {@const fall = part(t,.164+s.i*.0065,.249+s.i*.0065)}
      {#if fall>0 && fall<1}<ellipse cx={126+19*fall+4*s.x} cy={mix(lipY,126,fall*fall)} rx="2.8" ry="2.1" fill="#f2e5ca" stroke="none" />{/if}
    {/each}
  {/if}
  {#if contact>0}
    {@const reset = ease(f,.8,1)}
    {@const x = 158+right*(mix(47,-32,sweep)-15*reset)}
    {@const y = 131+5*Math.sin(Math.PI*sweep)-14*lift-39*(1-contact)}
    <g opacity={Math.min(1,4*contact)}>
      <WoodenSpoon {x} {y} angle={right*(36-40*sweep-32*reset)} />
      {#if lift>0}<g transform="translate({x} {y+1}) scale({lift} {lift})"><path d="M-12 2 q-3 -5 4 -8 q6 -5 13 -.5 q6 3 6 6 q-4 5 -11 4 q-7 0 -12 -1.5Z" fill={batterColor} stroke="#c5a16b" stroke-width="1" /><path d="M-7 0 q3 -3 5 -1 m4 1 4 -2" fill="none" stroke="#d77b36" stroke-width="1.5" /></g>{/if}
    </g>
  {/if}
{/snippet}

{#if step===2}{@render dryBowl()}{:else if step===5}{@render eggBowl()}{:else if step===6}{@render stirIn()}{:else if step===7}{@render foldIn()}{/if}

<style>
  .mixing-whisk :global(path[fill="none"]:not([stroke])) {
    stroke: #829797;
  }
</style>
