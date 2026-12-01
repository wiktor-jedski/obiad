<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, stream } from './CarbonaraFood.svelte';
  import { oil, stir } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { oilBottle, steam, thermometer } from './ChickenCouscousTools.svelte';
  import { cupPour, bubbles } from './OssobucoFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { board, bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { jug } from './ThaiGreenChickenSoupFood.svelte';
  import { cheddar, elbow } from './MacaroniPieFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { vegetables, chicken, probePiece, macaroni, shreds, peppers, parsley, aromatic, dicedChicken, roastedStrip, spicePacket, sauce, seasoning } from './ChickenFajitaMacAndCheeseFood.svelte';

  let {step, progress:p}: {step:number; progress:number} = $props();
  const id = $props.id();
  const vegLoad = $derived(step===5 ? part(p,.19,.55) : 1);
  const soft = $derived(step===5 ? ease(p,.45,.91) : 1);
  const push = $derived(step===5 ? 0 : step===6 ? 4*part(p,.025,.53) : 4);
  const chickenLoad = $derived(step===6 ? part(p,.51,.97) : 1);
  const spice = $derived(step===7 ? part(p,0,.55) : +(step>7));
  const salt = $derived(step===7 ? part(p,.54,1) : +(step>7));
  const flips = $derived(step===8 ? 4*part(p,.045,.93) : step>8 ? 4 : 0);
  const creamPour = $derived(step===9 ? part(p,0,.255) : +(step>9));
  const stockPour = $derived(step===9 ? part(p,.25,.53) : +(step>9));
  const pastaLoad = $derived(step===9 ? part(p,.53,.80) : 1);
  const stirring = $derived(step===5 ? part(p,.49,.97) : step===9 ? part(p,.73,.975) : step===11 ? part(p,.38,.97) : 0);
  const mixIn = $derived(step===9 ? ease(stirring,.09,.89) : +(step>9));
  const tender = $derived(step===10 ? ease(p,.08,.82) : +(step>10));
  const cheeseLoad = $derived(step===11 ? part(p,0,.55) : 1);
  const melt = $derived(step===11 ? ease(stirring,.10,.9) : +(step===12));
  const twirl = $derived(2*Math.PI*part(stirring,.12,.87));
  const ca = $derived(Math.cos(twirl));
  const sa = $derived(Math.sin(twirl));
  const spicesAt = (i:number) => .17+.14*(i%4)+.034*Math.floor(i/4);
  const saltAt = (i:number) => .22+.11*(i%4)+.032*Math.floor(i/4);
  const spiceX = (t:number) => 108+76*ease(t,.14,.73);
  const saltX = (t:number) => 113+70*ease(t,.17,.67);
</script>

{#snippet dish(t:number,x:number,y:number,r:number,poultry=false)}
  {@const leave = ease(t,.81,1)}
  {#if t<1}
    <g transform={tipPose(Math.min(t,.81),x-12*leave,y-8*leave,r,poultry?134:71)} opacity={1-leave}>
      {#if poultry}<g class="poultry" transform="translate(-160 -125)">{@render board()}</g>
      {:else}{@render bowl()}{/if}
    </g>
  {/if}
{/snippet}

{#snippet aromatics()}
  {#each vegetables as s (s.i)}
    {@const apart = ease(push,s.sector+.13,s.sector+.79)}
    {@const nx = mix(mix(s.x,s.outerX,apart),s.mixedX,mixIn)}
    {@const ny = mix(mix(s.y,s.outerY,apart),s.mixedY,mixIn)}
    {@const x = 146+90*(nx*ca-ny*sa)}
    {@const y = 120+27*(ny*ca+nx*sa)}
    <g transform={vegLoad===1 ? `translate(${x} ${y})` : feedPose(vegLoad,123,62,39,s.x,s.y,s.i/41,x,y)}>
      <g transform="rotate({s.angle+12*sa})">{@render aromatic(s.i,soft)}</g>
    </g>
  {/each}
{/snippet}

{#snippet meat()}
  {#each chicken as c (c.i)}
    {@const f = part(flips,c.col+.28,c.col+.75)}
    {@const arc = Math.sin(f*Math.PI)}
    {@const brown = .75*ease(f,.18,.77)+.25*tender}
    {@const nx = mix((c.cx-146)/82,c.x,mixIn)}
    {@const ny = mix((c.cy-118)/24,c.y,mixIn)}
    {@const x = 146+82*(nx*ca-ny*sa)}
    {@const y = 118+24*(ny*ca+nx*sa)-18*arc}
    <g transform={chickenLoad===1 ? `translate(${x} ${y})` : feedPose(chickenLoad,125,66,42,(c.cx-146)/45,(c.cy-120)/18,c.i/11,x,y)}>
      <g transform="rotate({c.angle*.37+10*arc+14*sa}) scale({c.size} {c.size*(1-.64*arc)})">
        {@render dicedChicken(brown,ease(spice,spicesAt(c.i)+.15,spicesAt(c.i)+.22),ease(salt,saltAt(c.i)+.15,saltAt(c.i)+.21),melt)}
      </g>
    </g>
  {/each}
{/snippet}

{#snippet elbows()}
  {#each macaroni as s,i (s.i)}
    {@const x = 146+84*(s.x*ca-s.y*sa)}
    {@const y = 119+24*(s.y*ca+s.x*sa)-2*tender}
    <g transform={pastaLoad===1 ? `translate(${x} ${y})` : feedPose(pastaLoad,123,64,43,s.x,s.y,i/(macaroni.length-1),x,y)}>
      <g transform="rotate({s.angle+17*sa}) scale({.69+.14*tender})">{@render elbow(tender,melt,.60*melt)}</g>
    </g>
  {/each}
{/snippet}

{#snippet sweep()}
  {@const k = Math.min(3,Math.floor(push))}
  {@const f = push-k}
  {@const away = ease(f,.08,.76)}
  {@const back = ease(f,.79,1)}
  {@const angle = k*Math.PI/2}
  {#if push>0 && push<4}
    <g opacity={ease(push,0,.085)-ease(push,3.90,4)}>
      <WoodenSpoon x={146+83*Math.cos(angle)*away*(1-back)} y={120+26*Math.sin(angle)*away*(1-back)-11*Math.sin(Math.PI*back)} angle={24+12*Math.cos(angle)*away}/>
    </g>
  {/if}
{/snippet}

{#snippet spices()}
  {@const gone = ease(spice,.84,1)}
  {#if spice<1}<g transform="translate({spiceX(spice)-36*gone} {65-31*gone}) rotate({-20+59*ease(spice,.01,.15)+4*Math.sin(32*spice)})" opacity={1-gone}>{@render spicePacket()}</g>{/if}
  {@const leave = ease(salt,.82,1)}
  {#if salt>0 && salt<1}
    <g transform="translate({saltX(salt)+45*leave} {65-35*leave}) rotate({-5-48*ease(salt,.08,.24)}) scale(.78)" opacity={ease(salt,0,.08)-leave}>
      {@render spoon()}
      <path d="M-12 0q1 -3 4 -4 5 -5 11 -3 5 .4 8 3Q3 2 -12 0Z" transform="scale({1-ease(salt,.19,.68)})" fill="#fff9e6" stroke="#c6bda8" stroke-width="1"/>
    </g>
  {/if}
  {#each chicken as c (c.i)}
    {#each [false,true] as white (white)}
      {@const t = white?salt:spice}
      {@const at = white?saltAt(c.i):spicesAt(c.i)}
      {#each [0,1,2] as bit (bit)}
        {@const release = at+bit*.017}
        {@const fall = part(t,release,release+.155)}
        {#if fall>0 && fall<1}<path d="m-1.4 -.45 1.2 -1.05 1.65 .55 -.65 1.73 -1.5 .05Z" transform="translate({mix(white?saltX(release)-3:spiceX(release),c.cx-4+3.1*bit,fall)} {mix(white?69:65,c.cy-3+(bit%2),fall*fall)}) rotate({bit*36})" fill={white?'#fff9e5':seasoning[(c.i+bit)%4]} stroke={white?'#bcb393':'#975028'} stroke-width=".45"/>{/if}
      {/each}
    {/each}
  {/each}
{/snippet}

{#snippet turner()}
  {@const k = Math.min(3,Math.floor(flips))}
  {@const f = flips-k}
  {@const under = ease(f,.07,.29)}
  {@const arc = Math.sin(Math.PI*part(f,.28,.75))}
  {@const next = ease(f,.80,1)}
  {#if flips>0 && flips<4}<g transform="translate({113+22*k+8*(1-under)+22*next} {131-9*under-18*arc}) rotate({-8-50*arc}) scale(.83)" opacity={ease(flips,0,.10)-ease(flips,3.84,4)}>{@render spatula()}</g>{/if}
{/snippet}

{#snippet stock(t:number)}
  {@const drain = ease(t,.26,.74)}
  {@const tilt = (26*ease(t,.02,.26)+56*drain)*(1-ease(t,.79,.96))}
  {@const slope = Math.tan(tilt*Math.PI/180)}
  {@const level = drain===1 ? 35 : Math.max(-18.5,-32+28*slope)}
  {@const exit = ease(t,.82,1)}
  <g transform="translate({162+65*exit} {62-24*exit}) rotate({-tilt}) scale(.82) translate(40 45)" opacity={1-exit}>
    {@render jug(id+'-stock',level,drain===1?0:slope,'#dca657')}
    {#if t>.26 && t<.77}<path d="M-28 -32 -37 -43 -40 -45" stroke="#dca657" stroke-width="5" fill="none" opacity={ease(t,.26,.32)-ease(t,.71,.77)}/>{/if}
  </g>
  {@render stream('M162 62 Q158 81 148 120',.26,.79,t,'#dca657',5.9)}
{/snippet}

{#snippet addCheese()}
  {@render dish(cheeseLoad,126,64,39)}
  {#if melt<1}{#each shreds as s (s.i)}
    {@const dissolve = ease(melt,.05*(s.i%4),.84+.04*(s.i%5))}
    {@const x = 146+60*(s.x*ca-s.y*sa)}
    {@const y = 117+16*(s.y*ca+s.x*sa)}
    <g transform={cheeseLoad===1 ? `translate(${x} ${y})` : feedPose(cheeseLoad,126,64,39,s.x,s.y,s.i/37,x,y)} opacity={1-dissolve}>
      <g transform="rotate({s.angle+24*sa}) scale({.98-.43*dissolve})">{@render cheddar(s.i)}</g>
    </g>
  {/each}{/if}
{/snippet}

{#snippet toppings()}
  {@const red = part(p,.02,.54)}
  {@const green = part(p,.52,.97)}
  {@render dish(red,128,63,33)}
  {#each peppers as strip,i (strip)}
    <g transform={feedPose(red,128,63,33,strip[0]/59,strip[1]/14,i/(peppers.length-1),146+strip[0],119+strip[1])}>
      <g transform="rotate({strip[2]}) scale(.76)">{@render roastedStrip(i)}</g>
    </g>
  {/each}
  <g transform="translate(292 0) scale(-1 1)">
    {@render dish(green,113,66,26)}
    {#each parsley as s (s.i)}
      <g transform={feedPose(green,113,66,26,s.x,s.y,s.i/21,146+69*s.x,118+17*s.y)}>
        <g transform="rotate({s.angle}) scale(.65)">{@render chopped()}</g>
      </g>
    {/each}
  </g>
{/snippet}

<g transform={step===12?'translate(14 10)':undefined}>
  {#if step===12}
    <g transform="translate(146 124) scale(1.71 1.69)">{@render plate()}</g>
  {:else}
    {@render burner(146,169,step===10 ? mix(.72,.30,ease(p,.02,.14)) : step>10 ? .30 : .72)}
    <Skillet/>
    {@render oil(step===5 ? ease(p,.043,.19) : 1,.68,p)}
  {/if}
  {@render sauce(ease(creamPour,.28,.83),ease(stockPour,.30,.79),tender,melt)}
  {#if step===5}{@render dish(vegLoad,123,62,39)}{/if}
  {@render aromatics()}
  {#if step===6}{@render dish(chickenLoad,125,66,42,true)}{/if}
  {#if step===8}{@render turner()}{/if}
  {#if step>=10 || (step===9 && p>=.52)}
    <g opacity={step===9 ? ease(p,.52,.55) : 1}>
      {#if step===9}{@render dish(pastaLoad,123,64,43)}{/if}
      {@render elbows()}
    </g>
  {/if}
  {#if step>=6}{@render meat()}{/if}
  {#if step===5}<g opacity={1-ease(p,.17,.22)}>{@render oilBottle(part(p,0,.24)*.30)}</g>
  {:else if step===6}{@render sweep()}
  {:else if step===7}{@render spices()}
  {:else if step===9}
    {#if creamPour<1}<g opacity={1-ease(creamPour,.83,1)}>{@render cupPour(creamPour,161,63,158,120,'#faedd6',.50,.84)}</g>{/if}
    {#if stockPour>0 && stockPour<1}<g opacity={ease(stockPour,0,.06)}>{@render stock(stockPour)}</g>{/if}
  {:else if step===10}
    {@render bubbles(p,146,119,86,26,.76)}
    {@render clock(69,53,'20 min',part(p,.025,.80))}
    <g transform="translate({probePiece.fx-171} {probePiece.fy-134})">{@render thermometer(p,'74°C')}</g>
  {:else if step===11}{@render addCheese()}
  {:else if step===12}{@render toppings()}{/if}
  {#if step===5 || step===9 || step===11}{@render stir(stirring)}{/if}
  {#if step===5 || step===8}{@render bubbles(p,146,120,78,21,.41*(step===5 ? soft : 1))}{/if}
  <g opacity={step===5 ? .47*soft : step===10 ? .7 : step===12 ? .24 : .45}>{@render steam(117,94,p)}</g>
</g>
