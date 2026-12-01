<svelte:options namespace="svg" />
<script lang="ts">
  import { board, spoon, bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { roller } from './PierogiDough.svelte';
  import { flour } from './PierogiFood.svelte';
  import { beat } from './PancakeBatter.svelte';
  import { yolk } from './CarbonaraEggs.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import Skillet from './Skillet.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import { closed, eggBowl, excess, portion, round, spoonful, stamps } from './JamaicanBeefPattiesFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const fillingBed=[[-47,-7],[-18,-12],[12,-12],[40,-7],[-61,2],[-34,-1],[-5,-2],[23,-2],[55,4]];
  const scoops=[[-34,8],[-5,13],[25,8]];
</script>

{#if step===17}
  {@const stir=part(p,.29,.85)}
  {@const mixed=ease(stir,.11,.84)}
  {@const aside=ease(p,.85,.98)}
  {@const water=ease(p,.10,.26)}
  <g transform="translate({-50*aside} {3*aside})">
    <g transform="translate(161 128)">{@render eggBowl(mixed)}{@render yolk(-13+14*Math.sin(stir*12)*(1-mixed),-1,1.76*(1-mixed))}
      <ellipse cx="25" cy="1" rx={16*water} ry={4.5*water} fill="#b3d2c8" stroke="none" opacity={.75*(1-mixed)}/>
    </g>
    {#if p<.35}<g transform="translate({189+44*ease(p,.23,.35)} {72-23*ease(p,.23,.35)}) rotate({-46*ease(p,.03,.13)}) scale(.87)" opacity={1-ease(p,.23,.35)}>{@render spoon()}
      <ellipse rx={12*(1-water)} ry={4*(1-water)} fill="#aacdd5" stroke="none"/>
    </g>{/if}
    {#each [0,.025,.048] as lag (lag)}
      {@const fall=part(p,.095+lag,.212+lag)}
      {#if fall>0 && fall<1}<path transform="translate({182+45*lag} {75+49*fall*fall})" d="M0 -3 q-4 5 0 6 q4 -1 0 -6Z" fill="#9cc7d1" stroke="#80aab4" stroke-width=".7"/>{/if}
    {/each}
    {@render beat(160,126,stir)}
  </g>
{:else}
  {@render board()}{@render flour()}
  {#if step===18}
    {@const spread=ease(p,.13,.86)}
    {@const press=part(p,.13,.86)}
    {@const lift=1-ease(p,.025,.14)+ease(p,.86,.98)}
    <g transform="translate(162 122)">
      {#if spread<.25}<g opacity={1-ease(spread,0,.25)} transform="scale({1.9+.9*spread} {1.7-.85*spread})">{@render portion()}</g>{/if}
      <g transform="scale({.46+.54*spread} {.35+.65*spread})" opacity={ease(spread,0,.2)}>{@render round(0)}</g>
    </g>
    {#if p<.99}<g transform="translate(162 {122-(8+23*spread)*Math.cos(press*4*Math.PI)-39*lift}) rotate(-6) scale(.80)" opacity={1-ease(p,.89,.99)}>{@render roller()}</g>{/if}
    {#if p>.83}<g opacity={ease(p,.83,.97)}>
      <path d="M97 177 v7 m0 -3.5 h130 m0 -3.5 v7" fill="none" stroke="#f0d9a8" stroke-width="2"/>
      <rect x="138" y="175" width="48" height="19" rx="5" fill="#f7e9c9" stroke="#554735" stroke-width="1.3"/>
      <text x="162" y="189" fill="#3d3224" stroke="none" text-anchor="middle" font-family="system-ui,sans-serif" font-size="13" font-weight="650">13 cm</text>
    </g>{/if}
  {:else if step===19}
    {@const time=3*part(p,.025,.96)}
    {@const n=Math.min(2,Math.floor(time))}
    {@const f=time-n}
    {@const travel=ease(f,.16,.53)-ease(f,.75,.99)}
    {@const tip=ease(f,.48,.66)-ease(f,.71,.88)}
    {@const slide=ease(f,.53,.69)}
    {@const tx=[138,163,186][n]}
    {@const ty=n===1?106:109}
    {@const sx=mix(69+.46*scoops[n][0],tx+4,travel)}
    {@const sy=mix(60+.46*scoops[n][1],ty-11,travel)-21*Math.sin(travel*Math.PI)+3*tip}
    <g transform="translate(69 60) scale(.46) translate(-146 -120)"><Skillet metalHandle/>
      <g transform="translate(146 120)">
        {#each fillingBed as spot (spot)}<g transform="translate({spot[0]} {spot[1]})">{@render spoonful()}</g>{/each}
        {#each scoops as spot,i (spot)}
          {#if i>n || (i===n && f<=.05)}<g transform="translate({spot[0]} {spot[1]})">{@render spoonful()}</g>{/if}
        {/each}
      </g>
    </g>
    <g transform="translate(162 122)">{@render round(n+Number(slide===1))}</g>
    {#if p<.99}<g transform="translate({sx} {sy}) rotate({-37*tip}) scale(.86)" opacity={1-ease(p,.95,.99)}>{@render spoon()}</g>{/if}
    {#if f>.05 && slide<1}<g transform="translate({mix(sx,tx,slide)} {mix(sy-4*travel,ty,slide*slide)}) scale({mix(.46,1,travel)})">{@render spoonful()}</g>{/if}
  {:else if step===20}
    {@const dip=ease(p,.045,.18)}
    {@const lift=ease(p,.20,.31)}
    {@const travel=ease(p,.29,.44)}
    {@const trace=part(p,.439,.94)}
    {@const a=Math.PI*(1+2*trace)}
    <g transform="translate(61 64) scale(.52)">{@render bowl()}<ellipse rx="57" ry="11" fill="#b1d6d9" stroke="#83a8b0" stroke-width="1.6"/>
      {#if dip>0 && lift<1}<ellipse cx="9" rx={3+19*dip} ry={1+4*dip} fill="none" stroke="#e7f3e7" stroke-width="2.3" opacity={1-lift}/>{/if}
    </g>
    <g transform="translate(162 122)">{@render round(3,trace)}</g>
    {#if dip>0 && p<.98}
      {@const dx=mix(66,162+61*Math.cos(a),travel)}
      {@const dy=mix(63-17*lift,122+39*Math.sin(a),travel)-13*Math.sin(travel*Math.PI)}
      <path d="M0 -7 C-1 -3 -5 -1 -4 2 Q-3 6 1 5 Q6 3 4 -1Z" transform="translate({dx} {dy}) scale({(.63+.27*lift-.31*trace)*dip})" fill="#a2c9d1" stroke="#739da7" stroke-width="1.3" opacity={1-ease(p,.93,.98)}/>
    {/if}
  {:else if step===21}
    {@const fold=ease(p,.06,.67)}
    {@const press=ease(p,.65,.95)}
    <g transform="translate(162 122)">
      {#if fold>.84}<g opacity={ease(fold,.84,1)}>{@render excess()}</g>{/if}
      {#if fold<1}{@render round(3,1,fold)}{:else}{@render closed(press,0)}{/if}
      {#if press>0 && press<1}<ellipse cx={-62*Math.cos(Math.PI*press)} cy={-40*Math.sin(Math.PI*press)+1} rx="5.1" ry="2.3" fill="#b08b51" stroke="none" opacity={.62*Math.sin(Math.PI*press)}/>{/if}
    </g>
  {:else if step===22}
    {@const time=stamps.length*part(p,.01,.65)}
    {@const n=Math.min(8,Math.floor(time))}
    {@const f=time-n}
    {@const s=stamps[n]}
    {@const next=stamps[Math.min(8,n+1)]}
    {@const shift=ease(f,.72,1)}
    {@const down=ease(f,.06,.43)-ease(f,.51,.73)}
    {@const contact=ease(p,.72,.84)}
    {@const loose=ease(p,.84,.99)}
    <defs><clipPath id="{id}-trim"><rect x="64.5" y="-18" width="19" height="32"/></clipPath></defs>
    <g transform="translate(162 122)">
      {#if contact<1}{@render excess()}{:else}<g transform="translate({22*loose} {7*loose}) rotate({34*loose} 65 0)"><g clip-path="url(#{id}-trim)">{@render excess()}</g></g>{/if}
      {@render closed(1,n+ease(f,.425,.53))}
      {#if p<.70}<g transform="translate({mix(s.x,next.x,shift)} {mix(s.y,next.y,shift)-14*(1-down)-8*Math.sin(shift*Math.PI)-20*ease(p,.65,.70)}) rotate({mix(s.angle,next.angle,shift)-24}) scale(.86)" opacity={1-ease(p,.65,.70)}>{@render fork()}</g>{/if}
    </g>
    {#if p>.675 && p<.985}<g opacity={ease(p,.675,.72)-ease(p,.90,.985)}><ChefKnife transform="translate(226.5 {87+40*contact-30*ease(p,.86,.97)}) rotate(-104) scale(.62) translate(48 22)"/></g>{/if}
  {/if}
{/if}
