<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { cover, steam, thermometer } from './ChickenCouscousTools.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { plate } from './PierogiFood.svelte';
  import { timer } from './PadThai.svelte';
  import { ring } from './PorkGyozaFood.svelte';
  import { sesame } from './SesameCucumberSaladFood.svelte';
  import { pourCup } from './SweetAndSourChickenFood.svelte';
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { dip, dumpling } from './RicePaperDumplingsFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const panSpots=[[105,108,-8],[165,105,6],[116,133,4],[171,134,-5]];
  const traySpots=[[101,35],[132,35],[108,51],[140,51]];
  const cookedSpots=[[97,119,4],[151,119,-8],[96,150,-7],[149,149,8]];
  const bubbles=sites(26), garnish=sites(21);
</script>

{#snippet pan(oil:number,heat:number,hot:number,t:number)}
  {@render burner(146,160,heat)}<Skillet/>
  {#if oil>0}
    <ellipse cx="146" cy="121" rx={90*Math.sqrt(oil)} ry={27*Math.sqrt(oil)} fill="#bba150" fill-opacity=".62" stroke="#d3b86e" stroke-width="1.3"/>
    <path d="M77 128q18 11 44 12m41 -43q17 0 29 4" fill="none" stroke="#e8cb85" stroke-width="1.7" opacity={ease(oil,.75,1)}/>
    {#each [-57,-18,28,59] as dx,i (dx)}<path d="M{146+dx} {117+(i%2)*10}q{5+3*Math.sin(t*21+i)} -2 12 .2t11 -.5" fill="none" stroke="#edda9d" stroke-width="1.3" opacity={hot*(.5+.22*Math.cos(t*22+i))}/>{/each}
  {/if}
{/snippet}
{#snippet sizzle(x:number,y:number,t:number,strength:number,offset:number)}
  {#if strength>0}{#each bubbles.slice(0,10) as s (s.i)}
    {@const f=(t*4+.137*s.i+offset*.13)%1}
    {@const a=s.i*2.4+offset}
    <ellipse cx={x+(18+3*f)*Math.cos(a)} cy={y+(10+2*f)*Math.sin(a)-3*f} rx={.9+1.5*f} ry={.5+f} fill="none" stroke="#fff0ad" stroke-width="1.1" opacity={strength*(1-f)}/>
  {/each}{/if}
{/snippet}
{#snippet scoop(x:number,y:number,s:number,tilt:number,opacity:number)}
  <g transform="translate({x} {y}) rotate({tilt}) scale({s})" {opacity}>{@render slotted()}</g>
{/snippet}

{#if step===19}
  {@const t=part(p,.035,.61)}
  {@const oil=ease(t,.32,.82)}
  {@const heat=ease(p,.16,.65)}
  {@render pan(oil,heat,ease(p,.61,.95),p)}
  {#if t<1}{@render pourCup(t,151,63,146,121,'#e0bd68',.32,1.08)}
    <text x="235" y="46" fill="#ebdbb3" stroke="none" font-size="11" text-anchor="middle" opacity={1-ease(t,.2,.52)}>75 ml</text>{/if}
  <!-- Magnify the low oil line at the rim; the dashed mark is one third of the wall height. -->
  {#if p>.58}<g transform="translate(236 35)" opacity={ease(p,.58,.7)}>
    <path d="M-36 -6L-29 20q1 6 7 6h44q6 0 7 -6l7 -26" fill="#505c5b" stroke="#b2c1bb" stroke-width="2"/>
    <path d="M-28 19q28 2 56 0l-1 3q-1 2 -5 2h-44q-5 0 -6 -5Z" fill="#e2bf65" stroke="none"/>
    <path d="M-30 15h60" fill="none" stroke="#dddcc7" stroke-width="1.5" stroke-dasharray="3 3"/>
    <text x="40" y="19" stroke="none" fill="#ece3ce" font-size="15">⅓</text>
  </g>{/if}
{:else if step>=20 && step<=23}
  {@const elapsed=step===20?part(p,.37,.93):step===22?part(p,.30,.95):part(p,.30,.65)}
  {@const plateAway=step===20?ease(p,.36,.44):1}
  {@render pan(1,1,1,p)}
  {#if plateAway<1}<g transform="translate({121-16*plateAway} {45-7*plateAway}) scale(.69 .89)" opacity={1-plateAway}>{@render plate()}<path d="M-34 -4q25 -2 65 0m-61 8q28 -2 57 0" fill="none" stroke="#ebd791" stroke-width="3"/></g>{/if}
  {#each panSpots as [px,py,angle],i (px)}
    {@const load=step===20?part(4*part(p,.015,.37),i,i+1):1}
    {@const add=ease(load,.16,.78)}
    {@const flip=step===21?part(p,.035+i*.225,.244+i*.225):step>21?1:0}
    {@const turn=ease(flip,.23,.74)}
    {@const jump=Math.sin(turn*Math.PI)}
    {@const sx=mix(traySpots[i][0],px,add)+jump*4}
    {@const sy=mix(traySpots[i][1],py,add)-21*Math.sin(add*Math.PI)-30*jump}
    {@const base=step===20?ease(p,.37,.92):1}
    {@const toasted=turn>.50?1:0}
    {@const second=step>=23?1:step===22?ease(p,.3,.92):0}
    {@const peek=step===20 && i===3?ease(p,.79,.93):0}
    {@render sizzle(px,py,p,ease(add,.93,1)*(1-jump),i)}
    {#if load>0 && load<1}
      {@const seat=ease(load,0,.16)-ease(load,.80,1)}
      {@render scoop(sx+18*(1-seat),sy+3,.60+.18*add,32,seat)}
    {:else if peek>0}
      {@render scoop(px+15*(1-peek),py+6,.76,9,peek)}
    {/if}
    {#if step===21 && flip>0 && flip<1}
      {@const approach=ease(flip,0,.24)-ease(flip,.77,1)}
      {@render scoop(sx+39*(1-approach),sy+5-9*(1-approach),.88,12-46*jump,Math.min(1,approach*3))}
    {/if}
    <g transform="translate({sx} {sy-2*peek}) rotate({angle+jump*10}) scale({mix(.49,.81,add)} {mix(.28,.50,add)*Math.max(.15,Math.abs(Math.cos(Math.PI*turn)))-.06*peek})">
      {@render dumpling(toasted,turn>.5?second:base,i===0)}
      {#if peek>0}<path d="M-22 16q17 4 43 -1l-.2 6q-8 9 -34 9 -8 -.4 -10 -4Z" fill="#c68c41" stroke="#936b37" stroke-width="1.3" opacity={peek}/><path d="M-12 24l5 1m5 -1 4 .3m4 -1 5 -1" stroke="#985b2f" stroke-width="2.3" fill="none" opacity={peek}/>{/if}
    </g>
  {/each}
  {#if step===20 && p>.35}<g opacity={ease(p,.35,.42)}>{@render timer('3–5 min',elapsed)}</g>{/if}
  {#if step===22}{@const lid=ease(p,.025,.31)}{@render cover(1-lid,part(p,.3,.9))}{@render timer('3–4 min',elapsed)}{/if}
  {#if step===23}
    {@const lift=ease(p,.03,.30)}
    <g opacity={lift*(1-ease(p,.54,.88))}>{@render steam(141,90,p)}</g>
    {@render cover(lift,1-lift*.55)}
    {@render timer('1–2 min',elapsed)}
    {@render thermometer(p,'71°C')}
  {/if}
{:else if step===24}
  {@const measures=4*part(p,.02,.435)}
  {@const index=Math.min(3,Math.floor(measures))}
  {@const t=measures-index}
  {@const seeds=part(p,.44,.60)}
  {@const onions=part(p,.595,.75)}
  {@const stir=part(p,.75,.96)}
  {@const level=(index+ease(t,.35,.82))/4}
  <g transform="translate(47 43) scale(.34) translate(-146 -120)">{@render pan(1,1,1,p)}{#each panSpots as [x,y,a],i (x)}<g transform="translate({x} {y}) rotate({a}) scale(.8 .50)">{@render dumpling(1,1,i===0)}</g>{/each}</g>
  <g transform="translate(165 135) scale(1.02 .96)">{@render dip(level,ease(onions,.55,.92),ease(seeds,.55,.92),stir*Math.PI*2)}</g>
  {#if measures<4}
    {@const soy=index<2}
    {@const color=soy?'#53352a':'#e3dbb3'}
    {@const x=soy?143:172}
    {@const tilt=ease(t,.06,.36)}
    {@const head=part(t,.22,.35)}
    {@const tail=part(t,.69,.82)}
    <g transform="translate({x} 82) rotate({-44*tilt}) scale(1.05)" opacity={1-ease(t,.84,1)}>
      {@render spoon()}
      <ellipse cy="-1" rx={12*(1-ease(t,.22,.69))} ry={5*(1-ease(t,.22,.69))} fill={color} stroke="none"/>
    </g>
    {#if head>tail}<path d="M{x-7} {89+45*tail}L{x-7} {89+45*head}" fill="none" stroke={color} stroke-width="3"/>{/if}
  {/if}
  {#each [false,true] as green (green)}
    {@const t=green?onions:seeds}
    {@const move=ease(t,0,.27)}
    {@const tilt=ease(t,.22,.48)}
    {@const x=mix(green?55:262,green?106:219,move)}
    {@const y=mix(green?102:98,88,move)}
    {#if t<1}<g transform="translate({x} {y-16*ease(t,.83,1)}) rotate({(green?27:-27)*tilt}) scale(.5 .61)" opacity={1-ease(t,.83,1)}>{#if green}{@render plate()}{:else}{@render bowl()}{/if}</g>{/if}
    {#each garnish as s (s.i)}
      {#if (s.i%3===0)===green}
        {@const spill=part(t,.32+s.i*.012,.57+s.i*.012)}
        {#if spill<1}<g transform="translate({mix(x+s.x*22,165+s.x*48,spill)} {mix(y-3+s.y*4,134+s.y*8,spill*spill)}) rotate({s.angle+spill*61}) scale(1.24)">{#if green}{@render ring(s.i)}{:else}{@render sesame(s.i)}{/if}</g>{/if}
      {/if}
    {/each}
  {/each}
  {#if p>.74 && p<.99}<g transform="translate({166+36*Math.sin(stir*2*Math.PI)} {134+7*Math.cos(stir*2*Math.PI)-23*(1-ease(p,.74,.78))+(-29)*ease(p,.94,.99)}) rotate(8) scale(.79)" opacity={ease(p,.74,.78)-ease(p,.94,.99)}>{@render spoon()}</g>{/if}
{:else if step===25}
  {@const slide=ease(p,.035,.17)}
  {@const sauce=ease(p,.71,.96)}
  {@const exit=ease(p,.79,.95)}
  {#if exit<1}<g transform="translate({118-15*exit} {58-7*exit}) scale(.54) translate(-146 -120)" opacity={1-exit}>{@render pan(1,0,0,p)}</g>{/if}
  <g transform="translate({128-8*(1-slide)} {139+12*(1-slide)}) scale(1.58 1.57)">{@render plate()}</g>
  {#each cookedSpots as target,i (target)}
    {@const take=part(p,.16+i*.147,.32+i*.147)}
    {@const carry=ease(take,.18,.81)}
    {@const seat=ease(take,0,.17)-ease(take,.82,1)}
    {@const x=mix(118+(panSpots[i][0]-146)*.54,target[0],carry)}
    {@const y=mix(58+(panSpots[i][1]-120)*.54,target[1],carry)-23*Math.sin(carry*Math.PI)}
    {#if take>0 && take<1}{@render scoop(x+24*(1-seat),y+3,.64+.15*carry,7,seat)}{/if}
    <g transform="translate({x} {y}) rotate({mix(panSpots[i][2],target[2],carry)}) scale({mix(.44,.94,carry)} {mix(.28,.60,carry)})">{@render dumpling(1,1,i===0)}</g>
  {/each}
  {#if sauce>0}<g transform="translate({258+10*(1-sauce)} {118-9*Math.sin(Math.PI*sauce)}) scale(.64 .70)" opacity={sauce}>{@render dip(1,1,1)}</g>{/if}
{/if}
