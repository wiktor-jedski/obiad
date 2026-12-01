<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { burner, measuringCup } from './CarbonaraFood.svelte';
  import { kettle } from './BeefStewFood.svelte';
  import { pot } from './MacaroniPieFood.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { crystals } from './IrishStewFood.svelte';
  import { rangeClock } from './KoshariFood.svelte';
  import { feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { crumb, grated, nest, portions, sauce, water } from './FettucineAlfredoFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const rad = Math.PI/180;
</script>

{#snippet starchyWater(level:number, lip=0)}
  {#if level>0}
    {@const r = Math.sqrt(level)}
    <ellipse cx={lip*(1-r)} rx={61*r} ry={14.5*r} fill={water} stroke="none" />
  {/if}
{/snippet}

{#snippet waterSurface(level:number, t:number)}
  <ellipse rx={60*Math.sqrt(level)} ry={14*Math.sqrt(level)} fill={water} opacity={.39*level} stroke="none" />
  <g fill="none" stroke="#eff9eb" stroke-width="1.3" opacity={level}>
    {#each [-47,-31,10,42] as dx,i (dx)}
      {@const f = (t*3+i*.29)%1}
      <ellipse cx={dx} cy={i%2 ? 7 : -6} rx={1.4+2.7*f} ry={.8+1.3*f} opacity={1-.78*f} />
    {/each}
  </g>
{/snippet}

<!-- The rim is the pivot. Each portion slides in its source vessel, then falls and opens out. -->
{#snippet transfer(t:number, lipX:number, lipY:number, rim:number, angle:number, size:number, destX:number, destY:number, destSize:number, wet:number)}
  {#each portions as side, i (side)}
    {@const at = .29+.23*i}
    {@const slip = ease(t,at-.25,at)}
    {@const fall = part(t,at,at+.28)}
    {@const dx = (-rim+24*side*size)*(1-slip)}
    {@const dy = 1.5*side*size*(1-slip)}
    {@const x = lipX+dx*Math.cos(angle*rad)-dy*Math.sin(angle*rad)}
    {@const y = lipY+dx*Math.sin(angle*rad)+dy*Math.cos(angle*rad)}
    {@const stretch = Math.sin(Math.PI*fall)}
    <g transform="translate({mix(x,destX+24*side*destSize,fall)} {mix(y,destY+1.5*side*destSize,fall*fall)}) rotate({angle*(1-fall)+15*stretch}) scale({mix(.78*size,.78*destSize,fall)*(1-.32*stretch)} {mix(.70*size,.70*destSize,fall)*(1+1.35*stretch)})">{@render nest(0,wet,side>0)}</g>
  {/each}
{/snippet}

{#snippet stream(x:number,y:number,tx:number,ty:number,flow:number)}
  {#if flow>0}
    {@const d = `M${x} ${y} Q${mix(x,tx,.6)} ${y+8} ${tx} ${ty}`}
    <path {d} fill="none" stroke="#92b8bc" stroke-width={6.8*flow} /><path {d} fill="none" stroke="#daeae2" stroke-width={3.7*flow} />
  {/if}
{/snippet}

{#snippet cook()}
  {@const load = part(p,.03,.35)}
  {@const plateTilt = 30*ease(load,0,.26)}
  {@const plateAway = ease(load,.80,1)}
  {@const fill = ease(p,.59,.79)}
  {@const tip = ease(p,.54,.60)-ease(p,.79,.84)}
  {@const enter = ease(p,.50,.56)}
  {@const away = ease(p,.80,.88)}
  {@const lipX = 196+20*(1-enter+away)}
  {@const lipY = 69-5*(1-enter+away)}
  {@render burner(154,178,.3+.44*fill)}
  <g transform="translate(154 120) scale(1.05)">{@render pot('#817c6e')}{@render starchyWater(fill)}</g>
  {#if plateAway<1}<g transform="translate({113-11*plateAway} {70-8*plateAway}) rotate({plateTilt}) translate(-48 0) scale(.72)" opacity={1-plateAway}>{@render plate()}</g>{/if}
  {@render transfer(load,113,70,48,plateTilt,.77,154,120,1.05,0)}
  {#if p>=.26 && p<.58}
    {#each [0,1] as i (i)}
      {#if p>=.26+i*.145 && p<.42+i*.145}<g opacity={ease(p,.26+i*.145,.276+i*.145)}>{@render crystals(part(p,.26+i*.145,.42+i*.145),165-16*i,71,120,23)}</g>{/if}
    {/each}
  {/if}
  <g transform="translate(154 120) scale(1.05)">{@render waterSurface(fill,p)}</g>
  {@render stream(lipX,lipY,177,119,ease(p,.58,.61)-ease(p,.772,.80))}
  {#if enter>0 && away<1}
    <g transform="translate({lipX} {lipY}) rotate({-46*tip}) scale(.61) translate(66 42)" opacity={enter-away}>
      {@render kettle(.85-.73*fill,.65,p,id+'-kettle',tip)}
    </g>
  {/if}
  <g transform="translate(145 99)">{@render steam(p,fill*.9)}</g>
  {#if p>.80}<g opacity={ease(p,.80,.86)}>{@render rangeClock(226,49,'3–4 min',part(p,.82,.98))}</g>{/if}
{/snippet}

{#snippet reserve()}
  {@const dip = ease(p,.06,.24)}
  {@const lift = ease(p,.31,.60)}
  {@const empty = ease(p,.65,.82)}
  {@const tilt = 47*(ease(p,.60,.69)-ease(p,.83,.9))}
  {@const away = ease(p,.85,.98)}
  {@const x = mix(128,229,lift)+34*away}
  {@const y = 81+37*dip-37*lift-30*Math.sin(Math.PI*lift)-18*away}
  {@render burner(99,169,.45)}
  <g transform="translate(99 117) scale(.95)">
    {@render pot(water)}
    {#each portions as side (side)}<g transform="translate({24*side} {1.5*side}) scale(.78 .70)">{@render nest(0,.35,side>0)}</g>{/each}
    {@render waterSurface(1,p)}
  </g>
  <g transform="translate(91 94)">{@render steam(p,.75)}</g>
  <g transform="translate(242 137) scale(1.08)">{@render measuringCup(.59*empty,water)}</g>
  {@render stream(x+10*Math.cos(tilt*rad),y+9*Math.sin(tilt*rad),237,157-23*empty,ease(p,.64,.69)-ease(p,.80,.84))}
  {#if away<1}<g transform="translate({x} {y}) rotate({tilt}) translate(11 1)" opacity={1-away}><KitchenLadle full={ease(p,.20,.30)-empty} liquid={water} /></g>{/if}
{/snippet}

{#snippet drain()}
  {@const t = part(p,.07,.72)}
  {@const tilt = 31*ease(t,.02,.28)}
  {@const away = ease(p,.69,.84)}
  {@const level = 1-ease(t,.19,.82)}
  {@render basin()}
  <g transform="translate({137-9*away} {74-3*away}) rotate({tilt}) translate(-53 0) scale(.82)" opacity={1-away}>{@render pot('#827e72')}{@render starchyWater(level,61)}</g>
  <g transform="translate(86 57)">{@render steam(p,.6*(1-ease(t,0,.32)))}</g>
  <g transform="translate(207 122) scale(.92)">{@render colander()}</g>
  {@render stream(137,74,191,119,ease(t,.16,.25)-ease(t,.74,.84))}
  {@render transfer(t,137,74,53,tilt,.82,207,122,.94,.82)}
  {#if p>.18 && p<.96}
    {@const flow = ease(p,.18,.27)-ease(p,.68,.96)}
    {#each [-23,-14,-4,9,20] as dx,i (dx)}
      {@const drop = (p*5+i*.27)%1}
      <path d="M{207+dx} {164+drop*9}q-3 4 -.6 5q3 0 .6 -5Z" fill="#b9d8d5" stroke="#83a8ac" stroke-width=".8" opacity={flow} />
    {/each}
  {/if}
  <path d="M211 165 q-3 5 -.8 5 q3 0 .8 -5Z" fill={water} stroke="#719497" stroke-width="1" opacity={ease(t,.5,.8)} />
  <g transform="translate(207 103)">{@render steam(p,.6*ease(t,.3,.7))}</g>
{/snippet}

{#snippet combine()}
  {@const t = part(p,.04,.48)}
  {@const tip = ease(t,.015,.29)}
  {@const tilt = 32*tip}
  {@const lipY = 59+17*tip}
  {@const away = ease(t,.81,1)}
  {@const scatter = part(p,.51,.95)}
  {@const enter = ease(p,.47,.54)}
  {@const bowlAway = ease(scatter,.81,1)}
  {@render burner(141,178,0)}
  <g transform="translate(141 119) scale(1.09)">{@render saucepan(id,.95,sauce)}</g>
  <g transform="translate(140 100)">{@render steam(p,.42)}</g>
  {#if away<1}<g transform="translate({129-12*away} {lipY-3*away}) rotate({tilt}) translate(-50 0) scale(.83)" opacity={1-away}>{@render colander()}</g>{/if}
  {@render transfer(t,129,lipY,50,tilt,.83,141,119,1.09,.75)}
  {#if p>.47}
    <g opacity={enter}>
      {#if bowlAway<1}<g transform="translate({121-12*bowlAway} {68-9*bowlAway}) rotate({35*ease(scatter,.04,.24)}) translate(-39 0) scale({39/71})" opacity={1-bowlAway}>{@render bowl()}</g>{/if}
      {#each grated as s (s.i)}
        <g transform={feedPose(scatter,121,68,39,s.x,s.y,s.i/44,141+52*s.x,118+10*s.y-5*(1-s.x*s.x))}>
          <g transform="rotate({s.angle}) scale(.76)">{@render crumb(s.i)}</g>
        </g>
      {/each}
    </g>
  {/if}
{/snippet}

{#if step===5}{@render cook()}{:else if step===6}{@render reserve()}{:else if step===7}{@render drain()}{:else if step===8}{@render combine()}{/if}
