<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import BalloonWhisk from './BalloonWhisk.svelte';
  import { board, bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { cupPour, stream } from './OssobucoFood.svelte';
  import { lemonSqueeze } from './TarbesSaladFood.svelte';
  import { lemonRind, sprinkle, zest } from './ChickenQuinoaGreekSaladFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const curls = sites(24);
  const cx = 176, cy = 140, scale = 1.65;
  const surface = (level:number) => cy + scale*(19 - 38*level);
  const tahini = '#c79a5e', cream = '#e9ce9d', water = '#a2d0da';
  const outline = 'M-32 -3 Q-28 -5 -25 -10 Q-14 -22 5 -19 Q22 -18 28 -7 L34 -4 Q39 1 32 4 L28 5 Q15 21 -4 18 Q-20 18 -27 8 L-33 5 Q-39 1 -32 -3Z';
</script>

{#snippet lemon(rub:number)}
  <path d={outline} fill={`hsl(${48+rub} ${85-31*rub}% ${58+23*rub}%)`} stroke="#a88b3b" stroke-width="1.7" />
  <path d="M-23 -7q6 -8 16 -9m19 21 1 .4m5 -4 1 .2" stroke="#fff0aa" stroke-width="2.4" fill="none" />
  <path d="M-19 -5q12 -10 28 -7 M-20 2q17 -11 34 -7 M-14 8q18 -10 30 -9" stroke="#fff1c8" stroke-width="3.5" fill="none" opacity={rub} />
{/snippet}

{#snippet jug(level:number, color:string)}
  <g transform="translate({cx} {cy}) scale({scale})">{@render measuringCup(level, color)}</g>
{/snippet}

{#snippet inJug(level:number, mixIn=0)}
  {#each curls as c (c.i)}
    <g transform="translate({cx+20*c.x} {surface(level)+2+3*c.y}) rotate({c.angle+17*mixIn}) scale(.75)" opacity={1-.75*mixIn}>{@render zest(c.i)}</g>
  {/each}
{/snippet}

{#snippet grate()}
  {@const t = 4*part(p,.12,.80)}
  {@const k = Math.min(3,Math.floor(t))}
  {@const f = t-k}
  {@const down = ease(f,.02,.57)}
  {@const slide = down-ease(f,.63,.95)}
  {@const enter = ease(p,.015,.12)}
  {@const exit = ease(p,.83,.98)}
  {@render jug(0,'')}
  <defs><pattern id="{id}-rasp" width="6.1" height="5.7" patternUnits="userSpaceOnUse" patternTransform="rotate(12)"><path d="M1 3q1 -3 3 -.8l.6 1.1" fill="#667a7c" stroke="none"/><path d="M.9 3.6q2 1.1 3.4 -.8" stroke="#eff2dd" fill="none" stroke-width=".9"/></pattern></defs>
  {#if exit<1}<g transform="translate({62+91*exit} {-8-112*exit}) scale(.67)" opacity={1-exit}>
    <BoxGrater />
    <path d="M155 47l51 4 -14 95 -62 -7Z" fill="#bac9c8" stroke="none" /><path d="M155 47l51 4 -14 95 -62 -7Z" fill="url(#{id}-rasp)" stroke="none" />
  </g>{/if}
  {#each curls as c (c.i)}
    {@const release = Math.floor(c.i/6)+.14+.069*(c.i%6)}
    {@const drop = part((p-.12)*4/.68,release,release+.47)}
    {#if drop>0}<g transform="translate({mix(174-2*(c.i%6),cx+20*c.x,drop)} {mix(62+4*(c.i%6),surface(0)+2+3*c.y,drop*drop)}) rotate({c.angle+56*(1-drop)}) scale(.75)">{@render zest(c.i)}</g>{/if}
  {/each}
  <g transform="translate({mix(mix(85,169,enter)-12*slide,78,exit)} {mix(mix(88,35,enter)+34*slide,131,exit)}) rotate({(-20+12*slide+k*4)*(1-exit)})">{@render lemon((k+down)/4)}</g>
{/snippet}

{#snippet halveAndJuice()}
  {@const cut = part(p,.045,.195)}
  {@const apart = ease(p,.195,.32)}
  {@const clock = 2*part(p,.33,.965)}
  {@const level = .12*(ease(clock,.49,.79)+ease(clock,1.49,1.79))}
  {@render jug(level,'#ecd78c')}{@render inJug(level)}
  <defs>
    <g id="{id}-zested">{@render lemon(1)}</g>
    <clipPath id="{id}-left"><rect x="-38" y="-24" width="38" height="48" /></clipPath>
    <clipPath id="{id}-right"><rect x="0" y="-24" width="38" height="48" /></clipPath>
  </defs>
  {#each [-1,1] as side,i (side)}
    {@const t = part(clock-i)}
    {@const lift = ease(t,0,.24)}
    {@const press = part(t,.24,1)}
    {@const close = ease(press,.12,.43)-.85*ease(press,.57,.79)}
    {@const leave = ease(press,.79,1)}
    {@const x = mix(78+side*(17+22*apart),cx+side*2,lift)}
    {@const y = mix(131+side*4*apart,76,lift)-16*Math.sin(Math.PI*lift)}
    {#if apart<1}<g opacity={1-apart} transform="translate({78+side*22*apart} {131+side*4*apart})"><use href="#{id}-zested" clip-path="url(#{id}-{i?'right':'left'})" /></g>{/if}
    {#if apart>0 && press<1}
      <g opacity={apart}>
        {@render lemonSqueeze(press,x,y,surface(level),.88)}
        <g transform="translate({x+64*leave} {y-62*leave}) rotate(14) scale({.88*(1-.27*close)} {.88*(1+.07*close)})">{@render lemonRind(1)}</g>
      </g>
    {/if}
  {/each}
  {#if p<.30}<g opacity={1-ease(p,.215,.30)}><ChefKnife transform="translate(78 {92+58*cut-55*ease(p,.195,.28)}) rotate(-104) scale(.64) translate(48 22)" /></g>{/if}
{/snippet}

{#snippet whiskDressing()}
  {@const pour = part(p,.025,.28)}
  {@const added = ease(pour,.25,.79)}
  {@const tilt = ease(pour,.02,.24)-ease(pour,.79,.97)}
  {@const out = ease(pour,.82,1)}
  {@const dilute = part(p,.275,.48)}
  {@const waterIn = ease(dilute,.24,.8)}
  {@const beat = part(p,.465,.79)}
  {@const dip = ease(beat,0,.12)-ease(beat,.85,1)}
  {@const travel = part(beat,.12,.85)*Math.PI*6}
  {@const smooth = ease(beat,.14,.83)}
  {@const season = part(p,.77,.9)}
  {@const aside = ease(p,.91,.995)}
  {@const level = .24+.22*added+.29*waterIn}
  {@const top = surface(level)}
  <g transform="translate({49*aside} {-9*aside})">
    {@render jug(level,`hsl(${48-10*added} ${66-16*smooth}% ${73+6*waterIn}%)`)}
    {@render inJug(level,smooth)}
    {#if added>0}<g transform="translate({cx-3} {top+2}) scale({added})" opacity={1-smooth}>
      <path d="M-19 1 Q-22 -3 -12 -5 Q-5 -14 2 -9 Q7 -11 10 -7 Q21 -6 22 0 Q20 6 2 7 Q-14 7 -19 1Z" fill={tahini} stroke="#aa8053" stroke-width="1" />
      <path d="M-14 -.6q8 -5 16 -3t10 -.4" stroke="#efd39c" stroke-width="1.7" fill="none" />
    </g>{/if}
    {#if waterIn>0}<path d="M{cx-21} {top+3}q5 -5 17 -2t21 -2" fill="none" stroke="#d5e8da" opacity={waterIn*(1-smooth)} stroke-width="3" />{/if}
    {#if smooth>0}<ellipse cx={cx} cy={top+1} rx="27" ry="3.3" fill={cream} stroke="#f9e3b6" stroke-width="1.4" opacity={smooth} />{/if}
    {#if season>0}{#each curls as c (c.i)}{#if c.i%3===0 && season>.48+c.i*.012}<ellipse cx={cx+c.x*18} cy={top+c.y*2} rx="1" ry=".75" stroke="none" fill={c.i%2?'#755a3c':'#fff3c9'}/>{/if}{/each}{/if}
  </g>
  {#if out<1}
    <g transform="translate({152-90*out} {68-57*out}) rotate({42*tilt}) scale(.60) translate(-71 0)" opacity={1-out}>
      {@render bowl()}
      <ellipse cx={52*added} rx={60*(1-added)} ry={11*(1-added)} fill={tahini} stroke="#ad834e" stroke-width={1.3*(1-added)} />
      <path d="M-40 -1Q-9 -10 11 -5T40 -6" stroke="#f4d6a0" fill="none" stroke-width="2.8" opacity={1-added} />
      <g fill="#f2d89d" stroke="#9b845b" stroke-width=".9"><ellipse cx="-18" cy="26" rx="8" ry="3" transform="rotate(-32 -18 26)"/><ellipse cx="-2" cy="29" rx="8" ry="3" transform="rotate(16 -2 29)"/><ellipse cx="9" cy="21" rx="8" ry="3" transform="rotate(-48 9 21)"/></g>
    </g>
    {@render stream(152,68,cx-3,top,tahini,7,ease(pour,.20,.27)-ease(pour,.73,.83))}
  {/if}
  {#if dilute<1}<g opacity={1-ease(dilute,.85,1)} transform="translate({18*(1-ease(dilute,0,.20))} 0)">{@render cupPour(dilute,201,60,cx+3,top,water,.66,.92)}</g>{/if}
  {#if beat>0 && beat<1}<g transform="translate({cx+13*Math.sin(travel)} {top+2+2.6*Math.cos(travel)-27*(1-dip)}) rotate({17+11*Math.sin(travel)}) scale(1.02)" opacity={Math.min(1,3*dip)}><BalloonWhisk /></g>{/if}
  {@render sprinkle(cx,top-62,top,season)}
{/snippet}

{@render board()}
{#if step===1}{@render grate()}{:else if step===2}{@render halveAndJuice()}{:else if step===3}{@render whiskDressing()}{/if}
