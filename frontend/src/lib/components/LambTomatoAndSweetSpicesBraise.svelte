<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { burner, counterBase } from './CarbonaraFood.svelte';
  import { pot, stream, bubbles } from './OssobucoFood.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { longGrain } from './CurryRiceWithChickenFood.svelte';
  import { cilantro } from './BengaliChickenCurryWithPotatoesFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { sites, pourWater } from './MejadraKitchen.svelte';
  import { liner, fennelBed, fennelSites, rolls, roll, sauce, slice } from './LambTomatoAndSweetSpicesFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const rice=sites(49), garnish=sites(14);
  const servings=[
    {fennel:false,source:12,x:220,y:134,a:-19},
    {fennel:false,source:11,x:221,y:150,a:-12},
    {fennel:true,source:11,x:188,y:140,a:-66},
    {fennel:true,source:10,x:196,y:152,a:-49},
  ];
</script>

{#snippet mat()}
  <svg x="-67" y="-16" width="134" height="34" viewBox="131.83 149.26 103.18 26.18" overflow="hidden">{@render counterBase(1,0)}</svg>
{/snippet}

{#snippet base(removedFennel=0)}
  <g transform="translate(-160 -93)">{@render pot('#88786b')}</g>
  <clipPath id="{id}-base"><ellipse rx="93" ry="22.5"/></clipPath>
  <g clip-path="url(#{id}-base)">{@render liner()}{@render fennelBed(removedFennel)}</g>
{/snippet}
{#snippet parcel(i:number,done:number)}<g transform="translate({rolls[i][0]} {rolls[i][1]}) rotate({(i%3-1)*3}) scale(.61 .59)">{@render roll(done)}</g>{/snippet}
{#snippet fullPan(level:number,done:number,omit=0,removedFennel=0)}
  {@render base(removedFennel)}
  {#if level>0}<ellipse rx="92" ry="22" fill={done>.5?'#975037':'#b95135'} stroke="none" opacity={Math.min(1,level*3)}/>{/if}
  {#each rolls as s,i (s)}{#if i<rolls.length-omit}{@render parcel(i,done)}{/if}{/each}
  {#if level>0}
    <ellipse rx={92*Math.min(1,Math.sqrt(level)*1.32)} ry={22*Math.min(1,Math.sqrt(level)*1.32)} fill={done>.5?'#b15935':'#c66445'} stroke="none" opacity={level*.83}/>
    <path d="M-79 -1 q7 -3 13 -4 m13 17 q9 2 17 1 m50 -27 q11 -1 18 2 m13 17 q9 0 15 -3" fill="none" stroke="#efb37c" stroke-width="1.7" opacity={level}/>
  {/if}
{/snippet}
{#snippet weight(lift:number)}
  {#if lift<1}<g transform="translate({22*lift} {-105*lift-1}) rotate({7*lift}) scale(1.13 .82)" opacity={1-ease(lift,.75,1)}>
    {@render plate()}<ellipse rx="28" ry="6.4" fill="#d5ded2" stroke="#9aaea1" stroke-width="1.6"/><ellipse cy="-.5" rx="25" ry="4.7" fill="#e6ece0" stroke="none"/>
  </g>{/if}
{/snippet}
{#snippet lid(lift:number,fog:number)}<g transform="scale(1.04 .84) translate(-146 -120)">{@render cover(lift,fog)}</g>{/snippet}
{#snippet pack()}
  {@const run=part(p,.035,.965)*rolls.length}
  <g transform="translate(202 111) scale(.83 .98)">{@render base()}</g>
  <g transform="translate(54 132) scale(.65 1.05)">{@render plate()}</g>
  {#each rolls as s,i (s)}
    {@const f=run-i}
    {@const fly=ease(f,.16,.71)}
    {@const sx=54+(i%3-1)*17}
    {@const sy=139-Math.floor(i/3)*6}
    {@const x=mix(sx,202+.83*s[0],fly)}
    {@const y=mix(sy,111+.98*s[1],fly)-33*Math.sin(fly*Math.PI)}
    <g transform="translate({x} {y}) rotate({mix(-66,(i%3-1)*3,fly)}) scale({mix(.49,.506,fly)} {mix(.45,.578,fly)})">{@render roll(0,1-ease(f,.32,.68))}</g>
  {/each}
  {#if run<rolls.length}{@const k=Math.floor(run)}{@const f=run-k}{@const fly=ease(f,.16,.71)}{@const exit=ease(f,.74,1)}
    <g transform="translate({mix(54+(k%3-1)*17,202+.83*rolls[k][0],fly)} {mix(139-Math.floor(k/3)*6,111+.98*rolls[k][1],fly)-33*Math.sin(fly*Math.PI)-15*(1-ease(f,0,.15))-12*exit}) scale(.58)" opacity={1-exit}>{@render tongs(1-ease(f,.035,.16)+exit)}</g>
  {/if}
{/snippet}
{#snippet flood()}
  {@const first=part(p,.035,.53)}
  {@const water=part(p,.60,.96)}
  {@const tip=ease(first,.035,.25)-ease(first,.75,.93)}
  {@const sauceAmt=ease(first,.23,.70)}
  {@const waterAmt=ease(water,.2,.76)}
  {@const depth=.43*sauceAmt+.57*waterAmt}
  <g transform="translate(160 104)">{@render fullPan(depth,0)}</g>
  {#if p<.55}
    <g transform="translate(165 {49-17*ease(first,.82,1)}) rotate({-46*tip}) scale(.65) translate(63 0)" opacity={1-ease(first,.83,1)}>
      {@render saucepan(id,1-sauceAmt,'#aa4b31',1)}
      {#if sauceAmt<1}<g transform="translate({-55*sauceAmt} 0) scale({Math.sqrt(1-sauceAmt)})">{@render sauce(1)}</g>{/if}
    </g>
    {@render stream(165,49,157,104,'#b85436',8,ease(first,.19,.30)-ease(first,.69,.79))}
  {/if}
  {#if p>=.60}{@render pourWater(water,177,104,.48)}{/if}
{/snippet}
{#snippet covered()}
  {@const cook=step===22}
  {@const boil=cook?ease(p,.04,.28):0}
  {@const lower=cook?ease(p,.28,.46):0}
  {@const done=cook?ease(p,.44,.95):0}
  {@const heat=cook?.30+.70*boil-.76*lower:0}
  {@const plateLift=cook?0:1-ease(p,.04,.45)}
  {@const coverLift=cook?0:1-ease(p,.48,.92)}
  {#if cook}{@render burner(160,184,heat)}{/if}
  <g transform="translate(160 102)">
    {@render fullPan(1-.91*done,done)}
    {#if cook}{@render bubbles(p,0,0,83,18,.89*boil-.69*lower)}{/if}
    {@render weight(plateLift)}{@render lid(coverLift,boil*(1-.5*lower))}
    {#if cook}<g opacity={boil*(1-.72*lower)}>{@render steam(77,-9,p)}{@render steam(-70,-9,p+.2)}</g>{/if}
  </g>
  {#if cook && lower>0}<g opacity={lower}>{@render clock(63,47,'70 min',part(p,.40,.96))}</g>{/if}
{/snippet}
{#snippet rest()}
  {@const move=ease(p,.055,.49)}
  {@const cool=ease(p,.43,.98)}
  {@const lift=ease(p,.50,.66)}
  {@const uncover=ease(p,.65,.82)}
  <g transform="translate({160-104*move} 183) scale({1-.25*move})">{@render burner(0,0,0)}</g>
  <g transform="translate({322-109*move} {181-6*move}) scale(.83 .77)" opacity={move}>{@render mat()}</g>
  <g transform="translate({160+53*move} {101+13*move-22*Math.sin(move*Math.PI)}) scale({1-.25*move})">
    {@render fullPan(.09,1)}{@render weight(uncover)}{@render lid(lift,.48*(1-lift))}
    <g opacity={.88-.70*cool}>{@render steam(45,-18,p)}{@render steam(-39,-17,p+.1)}</g>
  </g>
{/snippet}
{#snippet riceMound()}
  <path d="M-28 3 Q-31 -5 -21 -7 Q-16 -15 -10 -12 Q-3 -18 4 -14 Q14 -17 19 -10 Q29 -10 28 -3 Q35 5 24 8 Q14 14 2 10 Q-11 13 -20 9 Q-27 9 -28 3Z" fill="#eadeb7" stroke="#bca783" stroke-width="1.3"/>
  {#each rice as s (s.i)}<g transform="translate({26*s.x} {9*s.y-2}) rotate({s.angle}) scale(.65)">{@render longGrain(s.i,1,.09)}</g>{/each}
  <path d="m-7 -11 8 -2 5 4 -9 3Z" fill="#f2cb75" stroke="#cda25d" stroke-width=".9"/>
  {#each [-12,9,17] as x,i (x)}<ellipse cx={x} cy={i*3-5} rx="4.5" ry="1.9" transform="rotate({i*20-25} {x} {i*3-5})" fill="#bf935c" stroke="#956f43" stroke-width=".8"/>{/each}
{/snippet}
{#snippet dinner()}
  {@const finish=step===25}
  {@const bring=finish?1:ease(p,.02,.29)}
  {@const run=finish?4:4*part(p,.30,.96)}
  {@const lifted=Math.min(servings.length,Math.floor(run+.78))}
  {@const panScale=.60}
  {@const sx=mix(-94,94,bring)}
  {@const sy=99-13*Math.sin(bring*Math.PI)}
  {@const saucing=finish?part(p,.015,.69):0}
  {@const scatter=finish?part(p,.65,.96):0}
  {@const pour=ease(saucing,.60,.85)}
  {@const sxL=mix(sx+22,223,ease(saucing,.26,.60))}
  {@const syL=mix(sy,102,ease(saucing,.26,.60))-29*Math.sin(Math.PI*ease(saucing,.26,.60))-19*(1-ease(saucing,.035,.15))}
  <!-- Two places at the table: hot pan on a woven mat, serving plate beside it. -->
  <path d="M0 154 Q85 128 160 126 L320 114 V200 H0Z" fill="#cfad86" stroke="#ae8c67" stroke-width="1.3"/>
  <g transform="translate(94 149) scale(.72 .78)">{@render mat()}</g>
  <g transform="translate({sx} {sy}) scale({panScale})">{@render fullPan(.09,1,Math.min(2,lifted),Math.max(0,lifted-2))}<g opacity=".26">{@render steam(-22,-19,p)}</g></g>
  <g transform="translate(226 146) scale(1.22 1.48)">{@render plate()}</g>
  {#if pour>0}<g transform="translate(211 144) scale({Math.sqrt(pour)})"><path d="M-38 -1 Q-43 -8 -27 -12 Q-16 -19 -2 -15 Q16 -20 34 -12 Q44 -9 45 0 Q49 9 31 12 Q18 18 2 14 Q-12 18 -25 12 Q-40 12 -38 -1Z" fill="#ae5839" stroke="#984a31" stroke-width="1.1"/><path d="M-29 -6 q8 -4 17 -4 m21 20 q13 0 18 -4" stroke="#e9a76e" fill="none" stroke-width="1.7"/></g>{/if}
  <g transform="translate(262 141) rotate(8) scale(.98)">{@render riceMound()}<g opacity=".22">{@render steam(0,-12,p)}</g></g>
  {#each servings as s,i (s)}
    {@const f=part(run-i)}
    {@const carry=ease(f,.22,.71)}
    {@const from=s.fennel?fennelSites[s.source]:rolls[s.source]}
    {@const ox=sx+panScale*from[0]}
    {@const oy=sy+panScale*from[1]}
    {@const x=mix(ox,s.x,carry)}
    {@const y=mix(oy,s.y,carry)-37*Math.sin(Math.PI*carry)}
    {#if run>=i && run<i+1}
      {@const leave=ease(f,.75,1)}
      <g transform="translate({x+13*leave} {y+1-16*(1-ease(f,0,.22))-25*leave}) rotate(6) scale(.63)" opacity={1-leave}>{@render slotted()}</g>
    {/if}
    {#if lifted>i}<g transform="translate({x} {y}) scale({s.fennel?mix(panScale,.75,carry):mix(panScale*.61,.70,carry)} {s.fennel?mix(panScale*.67,.89,carry):mix(panScale*.59,.71,carry)}) rotate({mix(s.fennel?from[2]+55:(s.source%3-1)*3,s.a,carry)})">
      {#if s.fennel}<g transform="scale({mix(1.32,1,carry)} {mix(1.22,1,carry)})">{@render slice(s.source)}</g>{:else}
        {@render roll(1)}
        {#if pour>0}<path d="M-16 -4 q6 -5 16 -2 t16 -1 l-4 4 q-4 3 -12 0 t-13 1Z" fill="#ad5838" stroke="none" opacity={.70*ease(pour,.08+.25*i,.7+.25*i)}/>{/if}
      {/if}
    </g>{/if}
  {/each}
  {#if finish}
    {#if saucing<1}<g transform="translate({sxL+14*ease(saucing,.88,1)} {syL-24*ease(saucing,.88,1)}) rotate({-44*pour}) scale(.86) translate(11 1)" opacity={1-ease(saucing,.87,1)}><KitchenLadle full={ease(saucing,.14,.25)*(1-pour)} liquid="#ab5638"/></g>{/if}
    {@render stream(215,107,213,135,'#ad5939',4.1,ease(saucing,.61,.68)-ease(saucing,.82,.89))}
    {#if scatter>0}
      {@const approach=ease(scatter,0,.19)}
      {@const leave=ease(scatter,.67,1)}
      {@const gx=226+46*(1-approach)}
      {@const gy=62-19*(1-approach)}
      <g transform="translate({gx+42*leave} {gy-23*leave}) rotate({-42*ease(scatter,.18,.52)}) scale(.9)" opacity={approach*(1-leave)}>{@render spoon()}</g>
      {#each garnish as s (s.i)}
        {@const fall=part(scatter,.23+.30*s.i/14,.65+.34*s.i/14)}
        <g transform="translate({mix(gx+6*s.x,221+31*s.x,fall)} {mix(gy-2+3*s.y,143+14*s.y,fall*fall)}) rotate({(1-fall)*80+s.angle}) scale(.61)" opacity={approach}>{@render cilantro(s.i,0)}</g>
      {/each}
    {/if}
  {/if}
{/snippet}
{#if step===19}{@render pack()}{:else if step===20}{@render flood()}{:else if step===21 || step===22}{@render covered()}{:else if step===23}{@render rest()}{:else if step===24 || step===25}{@render dinner()}{/if}
