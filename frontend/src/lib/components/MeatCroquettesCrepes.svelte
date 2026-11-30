<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import ThinPancake from './ThinPancake.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { sieve, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { beat, cupPour, batterBowl } from './PancakeBatter.svelte';
  import { grain } from './MeatCroquettesFood.svelte';
  import { shells, eggContents } from './CrackedEgg.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const batter='#e9d8a7';
  const dust=grain.slice(0,20);
  const pockets=grain.slice(3,18);
</script>

{#snippet flour(used:number)}
  {#if used<1}<g transform="scale({1-used*.91} {1-used*.89})" opacity={1-ease(used,.81,1)}>
    <path d="M-54 4 Q-55 -4 -39 -9 Q-31 -18 -21 -16 Q-10 -25 0 -21 Q12 -24 27 -14 Q43 -14 48 -6 Q63 2 52 6 Q24 14 2 12 Q-24 16 -54 4Z" fill="#f2e7cb" stroke="#cabb99"/>
    {#each dust as g (g.i)}<path d="M{g.x*49} {g.y*11-4} l2 -1" stroke={g.i%3?'#dac9a8':'#fff9e7'} stroke-width="1.5"/>{/each}
    <path d="M19 -8 l4 -3 2 1 4 -3 9 6 -6 3Z" fill="#fff7de" stroke="#d5c6a9" stroke-width=".8"/>
  </g>{/if}
{/snippet}
{#snippet lump()}<path d="M-4 1 q0 -3 2 -3 q4 -4 5 1 l2 2Z" fill="#f4e3ba" stroke="#c3a97a" stroke-width="1"/>{/snippet}
{#snippet oilFilm(amount=1)}
  <g opacity={amount} stroke="none">
    <ellipse cx="146" cy="120" rx="93" ry="29" fill="#d2bb7d" opacity=".19"/>
    <path d="M75 132 q22 7 47 7 m33 -37 q27 -1 46 5" fill="none" stroke="#dac891" stroke-width="1.7" opacity=".64"/>
  </g>
{/snippet}
{#if step===20}
  {@const milk=ease(p,.23,.47)}
  {@const water=ease(p,.55,.80)}
  {@const blend=ease(p,.29,.94)}
  <g transform="translate(153 128)">{@render batterBowl(`hsl(47 ${36+18*blend}% ${92-13*blend}%)`,.49*milk+.51*water)}{@render flour(blend)}
    {#each dust as g (g.i)}<g transform="translate({g.x*(30+21*blend)} {g.y*9}) scale({milk*(1-blend)*1.24})">{@render lump()}</g>{/each}
  </g>
  {#if p<.24}
    {@const tip=ease(p,.03,.13)}
    <g transform="translate(143 {78-20*ease(p,.17,.24)}) rotate({33*tip}) scale(.79)" opacity={1-ease(p,.17,.24)}>{@render spoon()}
      <ellipse cy="-2" rx={11*(1-tip)} ry="3" fill="#fff9e6" stroke="none"/>
    </g>
    {#each dust as g (g.i)}{@const drop=part(p,.055+.003*g.i,.115+.003*g.i)}{#if drop>0 && drop<1}<circle cx={142+g.x*(8+10*drop)} cy={79+36*drop*drop} r="1.5" fill="#fff9e7" stroke="#afa58b" stroke-width=".5"/>{/if}{/each}
  {/if}
  {#if p>.16 && p<.57}{@render cupPour(part(p,.16,.57),124,126,'#faf4df',.83)}{/if}
  {#if p>.48 && p<.91}{@render cupPour(part(p,.48,.91),173,126,'#acced4',.77)}
    {#each [0,1,2,3] as i (i)}{@const f=(p*7+i*.24)%1}<circle cx={169+3*Math.sin(i+f*7)} cy={80+f*43} r="1.2" fill="#edf5ed" stroke="none" opacity={ease(p,.57,.62)-ease(p,.75,.81)}/>{/each}
  {/if}
  {@render beat(152,126,part(p,.25,.98))}
{:else if step===21 || step===31}
  {@const three=step===31}
  {@const whip=three?ease(p,.08,.91):ease(p,.46,.94)}
  {@const out=three?ease(p,.85,1):0}
  <g transform="translate({mix(158,84,out)} {mix(128,135,out)}) scale({1-.17*out} {1+.06*out})">
    {#if three}{@render plate()}<ellipse rx="65" ry="14" fill={`hsl(44 ${40+39*whip}% ${77-13*whip}%)`} stroke="#b69b54" stroke-width="1.3"/>
    {:else}{@render batterBowl(`hsl(46 ${42+18*whip}% ${82-7*whip}%)`)}{/if}
    {#each (three?[-31,0,29]:[-20,18]) as dx,i (dx)}
      {@const drop=three?1:ease(p,.10+i*.18,.24+i*.18)}
      {#if (three || p>.10+i*.18) && whip<1}<g transform="translate({dx*(1-.39*whip)+10*whip*Math.sin(i+whip*9)} {mix(-62,(i%2)*4-2,drop*drop)}) rotate({whip*(i%2?109:-108)}) scale({.73+.16*whip} {.68-.33*whip})" opacity={1-whip}>{@render eggContents()}</g>{/if}
      {#if !three && p>=i*.18 && p<i*.18+.32}<g transform="translate({dx} -64) scale(.75) translate(-179 -58)">{@render shells(part(p,i*.18,.32+i*.18))}</g>{/if}
    {/each}
    {#if whip>0 && whip<1}<path d="M-46 1 Q-26 -11 4 -6 T33 1 Q19 9 -10 6 T-39 3" fill="none" stroke="#d9a64a" stroke-width="2.3" opacity={Math.sin(whip*Math.PI)}/>{/if}
  </g>
  {@render beat(158,127,three?part(p,0,.89):part(p,.41,.98))}
{:else if step===22}
  {@const tilt=ease(p,.055,.23)-ease(p,.64,.82)}
  {@const poured=ease(p,.22,.71)}
  {@const sieveUp=ease(p,.72,.95)}
  {@const flow=ease(p,.18,.27)-ease(p,.65,.75)}
  <g transform="translate(161 142)">{@render batterBowl(batter,poured)}</g>
  {#if p>.25 && p<.90}{#each [-1,0,1] as i (i)}<path d="M{161-55*sieveUp+i*5} {133-23*sieveUp} l1 {10+19*sieveUp}" fill="none" stroke={batter} stroke-width={(ease(p,.25,.32)-ease(p,.75,.90))*(i?1.9:3.3)}/>{/each}{/if}
  <g transform="translate({161-55*sieveUp} {106-23*sieveUp}) scale(.8)">{@render sieve()}
    <ellipse rx={51*flow} ry={8*flow} fill={batter} stroke="none"/>
    {#each dust.slice(0,8) as g (g.i)}{@const drop=ease(p,.23+g.i*.044,.33+g.i*.044)}{#if drop>0}<g transform="translate({g.x*34*drop} {-35+35*drop*drop+g.y*6})">{@render lump()}</g>{/if}{/each}
  </g>
  {#if p<.83}<g transform="translate({149-102*ease(p,.69,.83)} {53-45*ease(p,.69,.83)}) rotate({43*tilt}) scale(.68) translate(-67 0)" opacity={1-ease(p,.69,.83)}>{@render batterBowl(batter,1-poured)}</g>{/if}
  {#if flow>0}<path d="M149 53 Q161 66 159 103" stroke={batter} stroke-width={5.8*flow} fill="none"/>{/if}
{:else if step===23}
  {@const brush=part(p,.15,.83)*3}
  {@const row=Math.min(2,Math.floor(brush))}
  {@const along=ease(brush-row,0,.91)}
  {@const x=146+(row===1?-71:60)*(2*along-1)}
  {@const y=108+row*12+3*Math.sin(Math.PI*along)}
  {@render burner(146,170,ease(p,0,.26))}<Skillet/>
  {@render oilFilm(ease(p,.31,.89))}
  {#each [-12,0,12] as dy,i (dy)}
    {@const swiped=ease(brush-i,0,.91)}
    {#if swiped>0}<path d="M{146+(i===1?71:-60)} {120+dy} q{i===1?-71:60} 6 {i===1?-142:120} 0" pathLength="1" stroke-dasharray="{swiped} 2" fill="none" stroke="#e0ca85" stroke-width="6" opacity={.35*(1-ease(p,.67,.91))}/>{/if}
  {/each}
  {#if p<.97}<g transform="translate({x} {y-5-29*(1-ease(p,.03,.15)+ease(p,.83,.97))}) rotate({-14+12*Math.sin(Math.PI*along)}) scale(.78)" opacity={1-ease(p,.86,.97)}>{@render brushHead()}</g>{/if}
{:else if step===24}
  {@const reframe=ease(p,0,.14)-ease(p,.79,.99)}
  {@const stir=part(p,.12,.28)}
  {@const carry=ease(p,.29,.55)}
  {@const tiltLadle=ease(p,.52,.62)-ease(p,.72,.83)}
  {@const poured=ease(p,.58,.75)}
  {@const spread=ease(p,.70,.97)}
  {@const roll=8*Math.sin(spread*Math.PI*2)}
  {@const bx=mix(-64,58,reframe)}
  {@const px=mix(146,194,reframe)}
  {@const x=mix(bx+13*Math.sin(stir*Math.PI*4),px,carry)}
  {@const y=mix(123+3*Math.cos(stir*Math.PI*4),69,carry)-17*Math.sin(Math.PI*carry)}
  <g transform="translate({px} {120+3*reframe}) scale({mix(1,.78,reframe)}) translate(-146 -120)">{@render burner(146,170,1)}<g transform="rotate({roll} 146 120)"><Skillet/>{@render oilFilm()}
    {#if poured>0}<g transform="translate({146+roll*1.6} 120) scale({Math.sqrt(poured)*(.36+.64*spread)} {Math.sqrt(poured)*(.43+.57*spread)})"><ThinPancake brown={0}/><ellipse rx="59" ry="16" fill="#f1e2bb" opacity=".72" stroke="none"/></g>{/if}
  </g></g>
  <g transform="translate({bx} 125) scale(.59)">{@render batterBowl(batter,.96-.18*carry)}{#if stir>0 && stir<1}<path d="M-44 1 q12 -10 41 -8 t32 8 q-9 5 -33 4" fill="none" stroke="#ccb782" stroke-width="2"/>{/if}</g>
  {#if p<.86}<g transform="translate({x-10*(1-carry)+40*ease(p,.77,.87)} {y-30*ease(p,.77,.87)}) rotate({17*Math.sin(stir*Math.PI*4)-40*tiltLadle}) scale(.86) translate(24 1)" opacity={1-ease(p,.77,.86)}><KitchenLadle full={ease(p,.22,.29)*(1-poured)} liquid={batter}/></g>{/if}
  {#if p>.55 && p<.77}<path d="M{px} 69 q-4 18 0 54" stroke={batter} fill="none" stroke-width={4.6*(ease(p,.55,.61)-ease(p,.70,.77))}/>{/if}
{:else if step===25}
  {@const set=ease(p,.05,.80)}
  {@const check=ease(p,.64,.84)-ease(p,.85,.98)}
  {@render burner(146,170,1)}<Skillet/>{@render oilFilm()}
  {#if check>0}<g transform="translate({235-22*check} 129) rotate(-8) scale(.61)" opacity={check}>{@render spatula()}</g>{/if}
  <g transform="translate(146 120)"><ThinPancake brown={.04+.21*set}/>
    <ellipse cy="-1" rx={66*(1-set)} ry={18*(1-set)} fill="#f2e3b9" stroke="none"/>
    {#each pockets as g (g.i)}{@const dry=ease(p,.08+.025*g.i,.40+.026*g.i)}<g transform="translate({g.x*74} {g.y*19})"><ellipse rx={5.4*(1-dry)} ry={1.6*(1-dry)} fill="#fff2cd" stroke="none"/><ellipse rx={1.4*dry} ry={.8*dry} fill="#b99a66" stroke="none"/></g>{/each}
    <path d="M49 18 Q75 {13-4*check} 86 {-4-5*check} Q87 {8-2*check} 78 {12+check} Q66 19 49 18Z" fill="#c79151" stroke="#ae814a" stroke-width="1.25" opacity={set}/>
  </g>
{:else if step===26}
  {@const under=ease(p,.04,.22)-ease(p,.72,.88)}
  {@const lift=ease(p,.18,.43)-ease(p,.54,.73)}
  {@const turn=ease(p,.35,.69)}
  {@render burner(146,170,1)}<Skillet/>{@render oilFilm()}
  {#if under>0}<g transform="translate({225-52*under} {128-35*lift-22*(1-under)}) rotate(-13) scale(.76)" opacity={under}>{@render spatula()}</g>{/if}
  <g transform="translate(146 {120-35*lift}) rotate({-8*Math.sin(turn*Math.PI)}) scale(1 {Math.cos(turn*Math.PI)})"><ThinPancake brown={turn<.5?.25:.75}/></g>
{:else if step===27}
  {@const frame=ease(p,0,.17)}
  {@const px=mix(146,84,frame)}
  {@const py=mix(120,115,frame)}
  {@const size=mix(1,.69,frame)}
  {@const refill=ease(p,.40,.55)}
  {@const dry=ease(p,.54,.66)}
  {@const flip=ease(p,.64,.74)}
  {@const panTilt=6*Math.sin(refill*2*Math.PI)}
  <g transform="translate({px} {py}) scale({size}) translate(-146 -120)">
    {@render burner(146,170,1)}<g transform="rotate({panTilt} 146 120)"><Skillet/>{@render oilFilm()}</g>
  </g>
  <g transform="translate({mix(397,239,frame)} 145) scale(.81)">{@render plate()}
    {#each [0,1,2] as layer (layer)}<g transform="translate({layer%2*2} {-2-layer*2.7}) scale(.81 .54)"><ThinPancake brown={.7}/></g>{/each}
  </g>
  {#each [0,1] as i (i)}
    {@const move=i?ease(p,.78,.96):ease(p,.17,.37)}
    {@const lift=Math.sin(move*Math.PI)}
    {@const x=mix(px,239,move)}
    {@const y=mix(py,137-i*2.8,move)-28*lift-(i?15*Math.sin(Math.PI*flip):0)}
    {@const turn=i?Math.cos(flip*Math.PI):1}
    {@const growing=i?Math.sqrt(refill):1}
    {#if growing>0}
      {@const flipTool=i?ease(p,.61,.65)-ease(p,.73,.77):0}
      {@const support=i?ease(p,.75,.79)-ease(p,.96,1):ease(p,.13,.17)-ease(p,.37,.41)}
      {#if support+flipTool>0}<g transform="translate({x+15+27*(1-support-flipTool)} {y+5}) rotate(-12) scale(.57)" opacity={support+flipTool}>{@render spatula()}</g>{/if}
      <g transform="translate({x} {y}) rotate({i?panTilt:0}) scale({mix(size,.66,move)*growing} {mix(size,.44,move)*growing*turn})"><ThinPancake brown={i && flip<.5?.25*dry:.75}/></g>
    {/if}
  {/each}
  {#if p>.36 && p<.57}
    {@const tip=ease(p,.37,.43)-ease(p,.51,.56)}
    <g transform="translate(84 65) rotate({-42*tip}) scale(.72) translate(24 1)" opacity={ease(p,.36,.4)-ease(p,.52,.57)}><KitchenLadle full={1-refill} liquid={batter}/></g>
    <path d="M84 65 q-3 15 0 50" fill="none" stroke={batter} stroke-width={3.5*(ease(p,.40,.43)-ease(p,.50,.54))}/>
  {/if}
{/if}
