<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import Skillet from './Skillet.svelte';
  import { spoon } from './StuffedPepperFood.svelte';
  import { pepperInterior } from './RatatouilleFood.svelte';
  import { filling } from './StuffedPepperWithSpinachSkillet.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { tin } from './RadishPieFood.svelte';
  import { clock, pan } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { steam } from './PierogiFood.svelte';

  let {step, progress:p, id}: {step:number;progress:number;id:string} = $props();
  const halves = [0,1];
  const sauce = '#b74f38';
</script>

{#snippet half(load:number, roast=0)}
  <g transform="scale(1 {1-.1*roast})">
    {@render pepperInterior(id,1,1)}
    {#if load>0}<g transform="translate({-16*(1-load)} {-1.4*load}) scale({Math.sqrt(load)} {Math.sqrt(load)*(1-.08*roast)})">{@render filling()}</g>{/if}
    {#if roast>0}
      <g fill="none" opacity={roast} stroke="#786242" stroke-width="2.6"><path d="M-48 12l2 4m5 7 6 2 M15 25l9 -2m14 -42 6 2M-34 -25l3 -1" /></g>
    {/if}
  </g>
{/snippet}

{#snippet linedDish(roast:number)}
  {@render tin()}
  <!-- Paper rises above the far rim in creased corners; the near edge stays inside the dish. -->
  <path d="M-90 -11l7 -20 18 2 17 -8 18 5 38 -2 17 -3 24 6 23 -4 5 13 13 6 1 11-9 12-15 5-11 7-25 1-15 4-24 -2-21 1-19 -5-15 -1-12 -8-12 -4 4 -8Z" fill={`hsl(43 43% ${88-9*roast}%)`} stroke="#b5a488" stroke-width="1.3" />
  <path d="M-83 -30l7 14 -6 15m149 -31 1 14 9 10 M-62 17l12 1 9 7m109 -8 -9 4 -15 2" stroke="#c5b493" stroke-width="1.3" fill="none" />
{/snippet}

{#snippet dishWithHalves(roast:number)}
  {@render linedDish(roast)}
  {#each halves as i (i)}
    <g transform="translate({i ? 42 : -42} {i ? 2 : -1}) rotate({i ? 7 : -6}) scale(.72 .71)">{@render half(1,roast)}</g>
  {/each}
{/snippet}

{#snippet stuff()}
  {@const time = part(p,.025,.97)*4}
  {@const k = Math.min(3,Math.floor(time))}
  {@const f = time-k}
  {@const target = Math.floor(k/2)}
  {@const transfer = ease(f,.18,.58)-ease(f,.76,.99)}
  {@const pick = ease(f,.05,.19)-ease(f,.58,.75)}
  {@const sourceX=65+14*(k%2)}
  {@const targetX=105+target*106+(k%2?7:-9)}
  {@render board()}
  <g transform="translate(73 58) scale(.5 .51) translate(-146 -120)"><Skillet /></g>
  {#each [0,1,2,3] as j (j)}
    {@const left = 1-ease(time-j,.05,.19)}
    {#if left>0}<g transform="translate({61+(j%2)*18} {55+Math.floor(j/2)*6}) scale({.37*left} {.42*left})">{@render filling()}</g>{/if}
  {/each}
  {#each halves as i (i)}
    {@const amount=(ease(time-2*i,.58,.75)+ease(time-2*i-1,.58,.75))/2}
    <g transform="translate({105+106*i} 130) rotate({i?6:-5}) scale(.88 .84)">{@render half(amount)}</g>
  {/each}
  {#if p<.975}
    <g transform="translate({mix(sourceX,targetX,transfer)} {mix(56+Math.floor(k/2)*5,125,transfer)-19*Math.sin(Math.PI*transfer)-6*(1-ease(f,.01,.07))}) rotate({17*ease(f,.54,.73)-17*ease(f,.78,.99)}) scale(.80)" opacity={1-ease(p,.94,.975)}>
      {@render spoon()}
      {#if pick>0}<g transform="translate(0 {-2+6*ease(f,.58,.75)}) scale({.33*Math.sqrt(pick)} {.42*Math.sqrt(pick)})">{@render filling()}</g>{/if}
    </g>
  {/if}
{/snippet}

{#snippet place()}
  <g transform="translate(160 140) scale(1.13 .98)">{@render linedDish(0)}</g>
  {#each halves as i (i)}
    {@const f=part(p,i*.47,.52+i*.47)}
    {@const travel=ease(f,.18,.77)}
    {@const x=mix(91+126*i,160+(i?42:-42)*1.13,travel)}
    {@const y=mix(64,140+(i?2:-1)*.98,travel)-25*Math.sin(Math.PI*travel)}
    <g transform="translate({x} {y}) rotate({(i?7:-6)}) scale({mix(.86,.814,travel)} {mix(.79,.696,travel)})">{@render half(1)}</g>
    {#if f>0 && f<1}<g transform="translate({x-30} {y+5-16*(1-ease(f,.02,.15))-20*ease(f,.78,.98)}) rotate(-24) scale(.8)" opacity={ease(f,0,.08)-ease(f,.83,.99)}>{@render tongs(.13+.9*(1-ease(f,.05,.18))+.7*ease(f,.77,.91))}</g>{/if}
  {/each}
{/snippet}

{#snippet bake()}
  {@const insert=ease(p,.025,.30)}
  {@const roast=ease(p,.42,.90)}
  {@const door=1-ease(p,.30,.43)+ease(p,.87,.98)}
  <KitchenOven setting="200°C" heat={1} {door}>
    <g transform="translate(160 {mix(150,114,insert)}) scale({mix(1.10,.77,insert)} {mix(.78,.32,insert)})">{@render dishWithHalves(roast)}</g>
  </KitchenOven>
  {#if p>.31}<g opacity={ease(p,.31,.43)}>{@render clock(263,164,'30 min',part(p,.40,.91))}</g>{/if}
{/snippet}

{#snippet serve()}
  {@const scoop=ease(p,.585,.67)}
  {@const cross=ease(p,.67,.80)}
  {@const pour=ease(p,.815,.91)}
  {@const leave=ease(p,.92,.99)}
  <g transform="translate(74 59) scale(.59 .52)">{@render linedDish(1)}</g>
  <g transform="translate(242 57) scale(.48 .43)">{@render pan(0,0,'#805449')}<ellipse rx={73-4*scoop} ry="15" fill={sauce} stroke="#9b4936" stroke-width="1.3" /></g>
  <g transform="translate(160 141) scale(1.43 1.77)">{@render plate()}</g>
  {#if pour>0}
    <clipPath id="{id}-pool"><ellipse cx="160" cy="141" rx="99" ry="28" /></clipPath>
    <g clip-path="url(#{id}-pool)"><ellipse cx="161" cy="148" rx={80*Math.sqrt(pour)} ry={22*Math.sqrt(pour)} fill={sauce} stroke="#a34532" stroke-width="1.4" /></g>
  {/if}
  {#each halves as i (i)}
    {@const f=part(p,.015+i*.275,.285+i*.275)}
    {@const move=ease(f,.14,.82)}
    {@const x=mix(74+(i?42:-42)*.59,112+94*i,move)}
    {@const y=mix(59+(i?2:-1)*.52,136+i*2,move)-29*Math.sin(Math.PI*move)}
    {#if f>0 && f<1}<g transform="translate({x-4} {y+4+5*move}) rotate(50) scale({.50+.32*move})" opacity={ease(f,.01,.13)-ease(f,.83,.99)}>{@render spoon()}</g>{/if}
    <g transform="translate({x} {y}) rotate({i?8:-9}) scale({mix(.425,.88,move)} {mix(.369,.86,move)})">{@render half(1,1)}</g>
    {#if move>.8}<g transform="translate({x} {y-16})" opacity={ease(move,.8,1)*.7}>{@render steam(p,1)}</g>{/if}
  {/each}
  {#if p>.56 && leave<1}
    {@const x=mix(242,161,cross)+42*leave}
    {@const y=mix(57-12*(1-scoop),125,cross)-24*Math.sin(Math.PI*cross)-38*leave}
    {#if pour>0 && pour<1}<path d="M{x+2} {y+4}Q{x+3} {y+15} 161 148" stroke={sauce} stroke-width={5*Math.sin(Math.PI*pour)+1} fill="none" />{/if}
    <g transform="translate({x} {y}) rotate({40*pour}) scale(.84) translate(11 1)" opacity={ease(p,.56,.585)-leave}><KitchenLadle full={scoop*(1-pour)} liquid={sauce} /></g>
  {/if}
{/snippet}

{#if step===10}{@render stuff()}{:else if step===11}{@render place()}{:else if step===12}{@render bake()}{:else if step===20}{@render serve()}{/if}
