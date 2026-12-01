<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { pot, bubbles, stream } from './OssobucoFood.svelte';
  import { jug } from './AjiFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { timer } from './PadThai.svelte';
  import { mix, part, ease } from './ZucchiniKitchen.svelte';
  import { bed, beef, bits, brothColor, colors, cover, meats, onion, onions, spice, spices, stock, vegetables } from './BeefMandiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
</script>

{#snippet stir(t:number)}
  {@const a=t*Math.PI*3.25}
  {#if t>0 && t<1}<g opacity={ease(t,0,.1)-ease(t,.9,1)}><WoodenSpoon x={160+51*Math.cos(a)} y={93+11*Math.sin(a)-20*(1-ease(t,0,.09))-19*ease(t,.92,1)} angle={36+11*Math.cos(a)}/></g>{/if}
{/snippet}
{#snippet oiledPot(level:number)}
  {@render pot('#806958')}
  {#if level>0}
    <g transform="translate(159 95) scale({Math.sqrt(level)})">
      <path d="M-61 1 Q-57 -5 -38 -5 C-18 -5 -24 -11 1 -11 Q24 -13 45 -6 Q67 -5 62 1 Q56 6 36 6 Q17 12 -6 9 Q-31 6 -45 8 Q-68 7 -61 1Z" fill="#c7a651" stroke="none"/>
      <path d="M-46 0 q10 -3 19 -2 m47 7 q13 0 23 -4" fill="none" stroke="#ecd38a" stroke-width="1.7"/>
    </g>
  {/if}
{/snippet}
{#snippet addVegetables(isOnion:boolean)}
  {@const oil=isOnion?ease(p,.035,.16):1}
  {@const bring=isOnion?ease(p,.16,.29):1}
  {@const load=isOnion?part(p,.29,.64):part(p,.02,.45)}
  {@const turn=isOnion?part(p,.56,.98):part(p,.40,.96)}
  {@const wilt=ease(turn,.1,.91)}
  {@const a=turn*Math.PI*2}
  {@render burner(160,180,.55+.23*oil)}{@render oiledPot(oil)}
  {#if !isOnion}{@render bed(0,Math.sin(a))}{/if}
  {#if isOnion}<g transform="translate(0 -25)" opacity={1-ease(p,.15,.18)}>{@render oilBottle(.31*part(p,0,.22))}</g>{/if}
  <g transform="translate({-22*(1-bring)} 0)" opacity={bring}>
    {#if load<1}<g opacity={1-ease(load,.84,1)}>{@render feeder(Math.min(load,.84))}</g>{/if}
    {#each (isOnion?onions:vegetables) as s (s.i)}
      {@const offset=isOnion?0:.63}
      {@const theta=offset+Math.sin(a)*.67}
      {@const x=160+(isOnion?80:83)*(s.x*Math.cos(theta)-s.y*Math.sin(theta))}
      {@const y=(isOnion?94:93)+(isOnion?14:17)*(s.y*Math.cos(theta)+s.x*Math.sin(theta))}
      <g transform={transfer(load,s.i,isOnion?onions.length:vegetables.length,x,y,s.angle+20*Math.sin(a),1)}>
        {#if isOnion}{@render onion(s.i,wilt)}{:else}{@render bits(s.i,wilt)}{/if}
      </g>
    {/each}
  </g>
  {@render stir(turn)}
  <g opacity={.6*wilt}>{@render steam(141,74,p)}{@render steam(192,75,p+.2)}</g>
{/snippet}
{#snippet addSpices()}
  {@const tilt=ease(p,.02,.20)}
  {@const leave=ease(p,.49,.65)}
  {@const turn=part(p,.47,.97)}
  {@const move=Math.sin(turn*Math.PI*2)}
  {@render burner(160,180,.69)}{@render oiledPot(1)}{@render bed(1,move)}
  {#if leave<1}<g transform="translate({172-23*leave} {43-10*leave}) rotate({14*tilt}) scale(1.05 .66)" opacity={1-leave}>{@render plate()}</g>{/if}
  {#each spices as s (s.i)}
    {@const k=s.i%7}
    {@const start=.11+.033*k+.016*Math.floor(s.i/7)}
    {@const f=ease(p,start,start+.18)}
    {@const sx=118+17*k+(Math.floor(s.i/7)%3-1)*3.1}
    {@const sy=42+Math.floor(s.i/7)%2*2+(sx-172)*.24*tilt}
    <g transform="translate({mix(sx,160+78*s.x,f)+8*move*s.y} {mix(sy,94+15*s.y,f*f)+2*move*s.x}) rotate({s.angle+move*20}) scale({1.7-.7*f})">{@render spice(s.i)}</g>
  {/each}
  {#each colors as c,i (c)}
    {@const remain=1-ease(p,.10+i*.033,.30+i*.033)}
    {#if remain>0}<path d="M-7 0 Q-6 -3 -3 -4 Q-.5 -8 3 -5 Q6 -4 7 0 Q0 3 -7 0Z" transform="translate({118+i*17} {42+(i-3)*4.1*tilt}) scale({remain})" fill={c} stroke="none" />{/if}
  {/each}
  {@render stir(turn)}
{/snippet}
{#snippet coat()}
  {@const load=part(p,.015,.52)}
  {@const turn=part(p,.45,.97)}
  {@const movement=Math.sin(turn*Math.PI*2)}
  {@render burner(160,180,.64)}{@render oiledPot(1)}{@render bed(2,movement)}
  {#if load<1}<g opacity={1-ease(load,.84,1)}>{@render feeder(Math.min(load,.84))}</g>{/if}
  {#each meats as m,i (m)}
    {@const season=.30+.7*ease(turn,i*.036,.56+i*.036)}
    <g transform={transfer(load,i,meats.length,m[0]+movement*(4+(i%3)*3),m[1]+movement*(i%2?2:-2),(i%3-1)*7+15*movement,.9)}>
      {@render beef(i,season,.35*ease(turn,i*.032,.61+i*.032))}
    </g>
  {/each}
  {@render stir(turn)}<g opacity={.45}>{@render steam(126,69,p)}</g>
{/snippet}
{#snippet braise()}
  {@const angle=ease(p,.035,.17)-ease(p,.49,.58)}
  {@const fill=ease(p,.16,.47)}
  {@const exit=ease(p,.49,.61)}
  {@const closed=ease(p,.56,.77)}
  {@const cook=ease(p,.65,.95)}
  {@render burner(160,180,.64-.32*cook)}{@render oiledPot(1)}
  {@render bed(2)}{@render stock(fill)}
  {#if fill>0}<g opacity={.70*fill}>{#each vegetables as s (s.i)}<g transform="translate({160+83*s.x} {93+17*s.y}) rotate({s.angle}) scale(.76)">{@render bits(s.i,1)}</g>{/each}</g>{/if}
  {#each meats as m,i (m)}<g transform="translate({m[0]} {m[1]+2*fill}) rotate({(i%3-1)*7}) scale(.9)">{@render beef(i,1,.35+.65*cook,fill*.82)}</g>{/each}
  {@render bubbles(p,160,93,83,17,.6*fill*(1-closed))}
  {@render stream(201,51,189,92,brothColor,6.6,ease(p,.145,.20)-ease(p,.43,.485))}
  {#if exit<1}<g transform="translate({201+22*exit} {51-5*exit}) rotate({-64*angle}) scale(.57) translate(40 45)" opacity={1-exit}>{@render jug(1-fill,1,0)}</g>{/if}
  {@render cover(closed,-1)}
  <g opacity={cook*.8}>{@render steam(238,88,p)}</g>
  {#if cook>0}<g opacity={cook} transform="translate(-5 2)">{@render timer('1½–2 h',cook)}</g>{/if}
{/snippet}
{#if step===5}{@render addVegetables(true)}{:else if step===6}{@render addVegetables(false)}{:else if step===7}{@render addSpices()}{:else if step===8}{@render coat()}{:else if step===9}{@render braise()}{/if}
