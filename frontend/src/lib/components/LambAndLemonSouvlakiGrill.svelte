<svelte:options namespace="svg" />
<script lang="ts">
  import CurryKebabs from './CurryKebabs.svelte';
  import { board, bowl, spoon, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { timer } from './PadThai.svelte';
  import { pita, yogurtBowl } from './ShawarmaFood.svelte';
  import { disc, onionArc, wedgelip } from './FalafelPitaFood.svelte';
  import { chunks, dressing, gold, kebab, lamb, reservedDish, slots, stick } from './LambAndLemonSouvlakiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const rows=[0,1];
  const salad=[[-61,-8],[-44,-19],[-21,-20],[5,-22],[33,-18],[57,-11],[-56,7],[56,7]];
</script>

{#snippet thread()}
  {@const t=8*part(p,.035,.94)}
  {@render board()}
  <g transform="translate(69 53) scale(.67 .64)">{@render bowl()}{@render dressing(1)}</g>
  {#each rows as row (row)}
    <g transform="translate(169 {102+39*row})">{@render stick()}</g>
  {/each}
  {#each chunks as c (c.i)}
    {@const row=Math.floor(c.i/4)}
    {@const f=t-(row*4+3-c.i%4)}
    {@const lift=ease(f,.04,.45)}
    {@const slide=ease(f,.46,.91)}
    {@const x=mix(69+.67*c.x,84,lift)+(169+slots[c.i%4]-84)*slide}
    {@const y=mix(53+.64*c.y,102+39*row,lift)-12*Math.sin(Math.PI*lift)}
    <g transform="translate({x} {y}) scale({c.size*mix(.67,1.17,lift)} {c.size*mix(.57,1,lift)})">{@render lamb(c.i,1)}</g>
    {#if f>0 && f<1}<g transform="translate({x} {y-2-9*(1-ease(f,0,.09))+(-14)*ease(f,.92,1)}) scale(.50)" opacity={ease(f,0,.10)-ease(f,.91,1)}>{@render tongs(1-ease(f,0,.1)+ease(f,.91,1))}</g>{/if}
  {/each}
{/snippet}

{#snippet grill()}
  {@const dip=ease(p,.405,.455)}
  {@const travel=ease(p,.46,.53)}
  {@const across=ease(p,.53,.63)}
  {@const nextRow=ease(p,.63,.675)}
  {@const back=ease(p,.675,.775)}
  {@const lift=ease(p,.775,.83)}
  <CurryKebabs step={5} progress={1}/>
  <g transform="translate(54 44) scale(.76 .69)">{@render reservedDish(.91-.26*dip)}</g>
  <g transform="translate(224 8) scale(.74)" opacity={ease(p,.12,.19)-ease(p,.76,.83)}>{@render timer('2–3 min',part(p,.14,.72))}</g>
  {#each rows as row (row)}
    {@const lower=ease(p,.02+.048*row,.15+.04*row)}
    {@const flip=ease(p,.285+.066*row,.414+.062*row)}
    {@const rock=Math.sin(flip*Math.PI)}
    {@const brown=.24*ease(p,.17,.34)+.59*flip+.17*ease(p,.49,.79)}
    <g transform="translate({150+11*(1-lower)} {98+31*row-26*(1-lower)-9*rock}) rotate({-4-7*rock})">
      {@render kebab(row,brown,flip,Math.PI*flip)}
      {#each slots as x,j (x)}
        {@const order=row?3-j:j}
        {@const shine=order===0?ease(row?nextRow:travel,.87,1):ease(row?back:across,order/3-.08,Math.min(1,order/3+.08))}
        <path d="M-7 -4q3 -2 6 -2m2 1 4 -1" transform="translate({x} -1)" stroke="#edd58e" stroke-width="2.2" opacity={shine} fill="none"/>
      {/each}
      {#if lower<1 || rock>.01}<g transform="translate(73 0) scale(.51)" opacity={Math.max(1-ease(lower,.85,1),Math.min(1,5*rock))}>{@render tongs(0)}</g>{/if}
    </g>
  {/each}
  {#if p>.40 && lift<1}
    {@const sweep=across-back}
    {@const x=mix(54,103+94*sweep,travel)-12*lift}
    {@const y=mix(28+16*dip,97+31*nextRow-6.6*sweep,travel)-18*Math.sin(Math.PI*travel)-7*Math.sin(Math.PI*nextRow)-35*lift}
    <g transform="translate({x} {y}) rotate({18+14*sweep}) scale(.70) translate(0 -5)" opacity={ease(p,.40,.44)-lift}>{@render brushHead()}<path d="M-10 4l5 1 3 -.8 6 1 4 -.6" stroke={gold} stroke-width="2" opacity={dip*(1-.28*across-.30*back)} fill="none"/></g>
  {/if}
  <g transform="translate(166 127) scale(.96) translate(-171 -134)">{@render thermometer(.68+.32*ease(p,.797,.96),'63°C')}</g>
{/snippet}

{#snippet rest()}
  {@const elapsed=part(p,.32,.96)}
  <g transform="translate(159 125) scale(1.71 1.95)">{@render plate()}</g>
  {#each rows as row (row)}
    {@const lay=ease(p,.02+.10*row,.22+.10*row)}
    <g transform="translate({159+52*(1-lay)} {111+26*row-46*(1-lay)}) rotate({-5-8*(1-lay)})">
      {@render kebab(row,1,1)}
      {#if lay<1}<g transform="translate(69 0) scale(.55)" opacity={1-ease(lay,.9,1)}>{@render tongs(0)}</g>{/if}
    </g>
  {/each}
  <g transform="translate(166 91)">{@render steam(p,.70-.63*elapsed)}</g>
  <g transform="translate(5 6)" opacity={ease(p,.22,.35)}>{@render timer('≥ 3 min',elapsed)}</g>
{/snippet}

{#snippet warm()}
  {@const load=ease(p,.035,.26)}
  {@const turn=ease(p,.36,.60)}
  {@const lift=Math.sin(Math.PI*turn)}
  {@const serve=ease(p,.72,.94)}
  {@const x=mix(mix(196,107,load),246,serve)}
  {@const y=mix(mix(56,112,load)-14*Math.sin(Math.PI*load)-19*lift,146,serve)-26*Math.sin(Math.PI*serve)}
  <g transform="translate(-14 19) scale(.83)"><CurryKebabs step={5} progress={1}/></g>
  <g transform="translate(246 149) scale(.98 1.53)">{@render plate()}</g>
  <g transform="translate({x} {y}) rotate({-5*(1-load)+4*lift}) scale(.98 {.87*(1-.89*lift)})">
    {@render pita(turn<.5?0:1)}
    <g fill="none" stroke="#b08145" stroke-width="2.1" opacity={.72*ease(turn,.48,.86)}><path d="M-34 -8l9 -3m4 10 13 -4m5 9 10 -3m13 -10 8 -2m-11 20 9 -3"/></g>
  </g>
  {#if p<.963}<g transform="translate({x+42} {y+4-8*lift}) rotate(4) scale(.58)" opacity={Math.max(1-ease(p,.24,.31),ease(p,.31,.38)-ease(p,.6,.66),ease(p,.67,.73)-ease(p,.935,.963))}>{@render tongs(0)}</g>{/if}
  <g transform="translate({x} {y-19})">{@render steam(p,.65*ease(p,.45,.76))}</g>
{/snippet}

{#snippet saladPiece(i:number)}
  {#if i%4===0}<g transform="rotate(-20) scale(.74 .59)">{@render disc(false)}</g>
  {:else if i%4===1}<g transform="scale(.72)">{@render wedgelip()}</g>
  {:else if i%4===2}<g transform="rotate(23) scale(.65)">{@render onionArc()}</g>
  {:else}<path d="M-5 -3l6 -2 5 2v6l-6 3 -5 -3Z" fill="#ebe9d8" stroke="#aaa591" stroke-width="1"/><path d="m-4 -2 5 2 4 -2M1 0v5" stroke="#c6c1ac" stroke-width=".9" fill="none"/>{/if}
{/snippet}

{#snippet tzatziki()}
  <path d="M-16 1q-3 -4 3 -6q3 -6 9 -5q3 -5 7 -2q2 3 6 3q8 1 9 6q1 6 -9 8q-8 3 -15 .5q-8 0 -10 -4Z" fill="#f7f3e5" stroke="#b8b8a0" stroke-width="1.3"/>
  <path d="M-11 -.5q7 -4 12 -3m2 4 5 -1.6" stroke="#d8d6bf" fill="none" stroke-width="1.7"/>
  <path d="m-5 1 2 -1m6 -5 1.7 -.5m3 8 2 -1" stroke="#668653" fill="none" stroke-width="1.7"/>
{/snippet}

{#snippet serve()}
  {@const clear=ease(p,.52,.67)}
  {@const tip=ease(p,.62,.75)-ease(p,.82,.91)}
  {@const spoonTravel=ease(p,.82,.90)}
  {@const dollop=ease(p,.904,.956)}
  <g transform="translate(159 {56-89*clear}) scale(1.26 1.07)" opacity={1-clear}>{@render plate()}</g>
  <g transform="translate(159 134) scale(1.68 2.40)">{@render plate()}</g>
  <g transform="translate(159 131) scale(1.60 1.35)">{@render pita(1)}</g>
  {#each rows as row (row)}
    {@const t=part(p,.015+row*.25,.31+row*.25)}
    {@const arrive=ease(t,.02,.40)}
    {@const pull=ease(t,.43,.92)}
    {@const x=mix(159,157,arrive)}
    {@const y=mix(49+14*row,123+16*row,arrive)-11*Math.sin(Math.PI*arrive)}
    <g transform="translate({x} {y}) rotate({-4-2*arrive}) scale({mix(.73,.88,arrive)})">
      {@render kebab(row,1,1,0,295*pull)}
      {#if t>.28 && t<1}
        {@const brace=ease(t,.28,.42)-ease(t,.89,1)}
        <g transform="translate(59 {-32*(1-brace)}) rotate(-30) scale(.83)" opacity={brace}>{@render fork()}</g>
      {/if}
    </g>
  {/each}
  <g transform="translate({52+28*tip} {49-7*tip}) rotate({31*tip}) scale(.52)">{@render bowl()}</g>
  {#each salad as loc,i (loc)}
    {@const group=i%4}
    {@const st=.665+.012*group}
    {@const carry=ease(p,st,st+.11)}
    {@const sx=52+loc[0]*.37+28*tip}
    {@const sy=48+loc[1]*.17-7*tip+loc[0]*.13*tip}
    <g transform="translate({mix(sx,159+loc[0],carry)} {mix(sy,132+loc[1],carry*carry)-5*Math.sin(Math.PI*carry)}) rotate({i*11+23*carry}) scale({.59+.40*carry})">{@render saladPiece(i)}</g>
  {/each}
  <g transform="translate(265 50) scale(.54 .54)">{@render yogurtBowl(0)}<path d="m-25 -5 4 -.7m11 10 4 -1m27 -5 3 -1" fill="none" stroke="#6e9160" stroke-width="2.6"/></g>
  {#if dollop>0}<g transform="translate(160 131) scale({dollop})">{@render tzatziki()}</g>{/if}
  {#if p>.763 && p<.987}
    {@const enter=ease(p,.763,.82)}
    {@const leave=ease(p,.95,.987)}
    {@const x=mix(265,160,spoonTravel)+31*leave}
    {@const y=mix(50-15*(1-enter),129,spoonTravel)-25*Math.sin(Math.PI*spoonTravel)-30*leave}
    <g transform="translate({x} {y}) rotate({-32*dollop}) scale(.87)" opacity={enter-leave}>
      {@render spoon()}
      <g transform="scale({.65*(1-dollop)})" opacity={ease(p,.802,.824)}>{@render tzatziki()}</g>
    </g>
  {/if}
{/snippet}

{#if step===12}{@render thread()}
{:else if step===13}<CurryKebabs step={5} progress={p}/>
{:else if step===14}{@render grill()}
{:else if step===15}{@render rest()}
{:else if step===16}{@render warm()}
{:else if step===17}{@render serve()}{/if}
