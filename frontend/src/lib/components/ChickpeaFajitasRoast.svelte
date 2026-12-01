<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { metalTray } from './WarmRoastAsparagusSaladFood.svelte';
  import { foil } from './CheeseBurekFood.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { board, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { beans, chickpea } from './ChickpeaFajitasFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#snippet sheet()}
  <g transform="translate(10 35) scale(.94 .69)">{@render foil()}</g>
{/snippet}
{#snippet tray(oil:number,spice:number,brown:number,toss:number)}
  {@render metalTray()}{@render sheet()}
  {#each beans as b (b.i)}
    {@const sweep=2*toss}
    {@const jump=Math.abs(Math.sin(Math.PI*sweep))}
    {@const x=160+b.x*98}
    {@const y=117+b.y*33}
    {@const coated=ease(toss,.08+Math.abs(b.x)*.2,.87)}
    <g transform="translate({x+(8+b.i%4)*jump+3*Math.sin(b.i)*toss} {y-jump*(4+b.i%5*2)}) rotate({b.angle+155*sweep}) scale(1.34)">
      {@render chickpea(oil*Math.max(coated,Math.max(0,1-Math.hypot((x-159)/45,(y-120)/18))),spice*Math.max(coated,Math.max(0,1-Math.hypot((x-159)/40,(y-120)/22))),brown)}
    </g>
  {/each}
{/snippet}
{#snippet dry()}
  {@const t=3*part(p,.035,.91)}
  {@const n=Math.min(2,Math.floor(t))}
  {@const f=t-n}
  {@const down=ease(f,.04,.43)-ease(f,.60,.92)}
  {@const away=ease(p,.91,.995)}
  {@render board()}
  <g transform="translate(159 124) scale(1.90 1.86)">{@render towel(0)}</g>
  {#each beans as b (b.i)}
    {@const group=b.x<-.30?0:b.x<.30?1:2}
    {@const wet=1-ease(t,group+.39,group+.58)}
    <g transform="translate({159+89*b.x} {124+24*b.y}) rotate({b.angle}) scale(1.34)">
      {#if wet>0}<ellipse cx=".8" cy="3.2" rx="6.7" ry="3.5" fill="#9fbec1" stroke="none" opacity={wet*.78}/>{/if}
      {@render chickpea(0,0,0)}
      <path d="M-2.7 .3q1-1 2.2-.8" stroke="#e1f4ee" stroke-width="1.5" fill="none" opacity={wet}/>
    </g>
  {/each}
  <g transform="translate({104+55*(n+ease(f,.76,1)*(n<2?1:0))+38*away} {54+65*down-25*away}) rotate({-4+4*down}) scale(.79 {1.15-.27*down})" opacity={1-away}>
    {@render towel(ease(t,.39,2.52))}
  </g>
{/snippet}
{#snippet coat()}
  {@const t=ease(p,.54,.935)}
  {@const tip=ease(p,.25,.35)-ease(p,.46,.54)}
  {@const out=ease(p,.47,.56)}
  {@const powder=ease(p,.34,.47)}
  {@const shake=Math.sin(t*4*Math.PI)}
  <g transform="translate({11*shake} {-4*Math.abs(shake)}) rotate({4.3*shake} 160 121)">
    {@render tray(ease(p,.045,.20),powder,0,t)}
    <ellipse cx="159" cy="121" rx={14*ease(p,.045,.19)} ry={3.5*ease(p,.045,.19)} fill="#d5b44e" stroke="none" opacity={.65*(1-ease(t,0,.4))}/>
  </g>
  {@render oilBottle(1.17*p)}
  {#if p>=.22 && p<.56}
    <g transform="translate({186-23*tip+39*out} {63+4*tip-30*out}) rotate({-33*tip}) scale(.87)" opacity={ease(p,.22,.26)-out}>
      {@render spoon()}<path d="M-11 0 Q-10 -4 -6 -6 Q-2 -12 3 -8 L11 -5 Q6 0 -11 0Z" fill="#b84d2a" stroke="#923e26" stroke-width="1" opacity={1-powder}/>
    </g>
    {#each beans as b (b.i)}
      {@const fall=part(p,.325+b.i*.002,.386+b.i*.002)}
      {#if fall>0 && fall<1}<circle cx={mix(158,158+23*b.x,fall)} cy={mix(68,119+9*b.y,fall*fall)} r={1+b.i%2*.25} fill="#b6522d" stroke="none"/>{/if}
    {/each}
  {/if}
{/snippet}
{#snippet roast()}
  {@const insert=ease(p,.045,.18)}
  {@const half=ease(p,.35,.43)-ease(p,.57,.65)}
  {@const finish=ease(p,.82,.955)}
  {@const rack=insert-.55*half-finish}
  {@const door=1-ease(p,.18,.24)+ease(p,.29,.35)-ease(p,.65,.70)+ease(p,.76,.82)}
  {@const halfway=part(p,.43,.57)}
  {@const shake=Math.sin(halfway*Math.PI*4)}
  {@const brown=.46*ease(p,.23,.43)+.54*ease(p,.67,.91)}
  {#snippet load()}
    <g transform="translate({160+8*shake} {mix(144,105,rack)-4*Math.abs(shake)}) scale({mix(1,.70,rack)} {mix(.79,.33,rack)}) rotate({4*shake}) translate(-160 -117)">
      {@render tray(1,1,brown,1+halfway)}
    </g>
  {/snippet}
  <KitchenOven heat={1} {door} setting="200°C" timing="20–25 min">
    {#if rack>=.999}{@render load()}{/if}
  </KitchenOven>
  {#if rack<.999}{@render load()}{/if}
{/snippet}

{#if step===2}
  {@const lay=ease(p,.06,.86)}
  {@render metalTray()}
  <!-- Lay down the far edge first; the folds open toward the near rim. -->
  <g transform="translate({-21*(1-lay)} {-33*(1-lay)}) rotate({-8*(1-lay)} 57 75)">
    <clipPath id="{id}-laid"><rect x="21" y="60" width={45+220*lay} height="110"/></clipPath>
    <g clip-path="url(#{id}-laid)">{@render sheet()}</g>
    {#if lay<1}<g transform="translate({68+214*lay} 73) skewX(9) scale({1-lay} 1)">
      <path d="M0 0q7-11 17-5q9 3 6 13l8 73q-1 8-11 11q-11 3-13-7Z" fill="#b5c3c6" stroke="#73888e"/>
      <path d="M5 0l8 73m4-76 9 73" fill="none" stroke="#e7edec" stroke-width="2.6"/>
      <ellipse cx="18" cy="84" rx="11" ry="7" fill="#dce4e1" stroke="#7c8f93"/><ellipse cx="18" cy="84" rx="5" ry="3" fill="#738085"/>
    </g>{/if}
  </g>
{:else if step===4}{@render dry()}{:else if step===5}{@render coat()}{:else if step===6}{@render roast()}{/if}
