<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import Grill from './FrenchOnionSoupGrill.svelte';
  import { broth, onion, onions, crock, toast, grated, shreds, stockColor } from './FrenchOnionSoupFood.svelte';
  import { part, ease, mix, bowl } from './ZucchiniKitchen.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { pot } from './OssobucoFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { cover } from './ChickenCouscousTools.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const bowls = [83,237];
  const trayX = [80,132,184,236];
  const bowlDX = [-15,15];
</script>

{#snippet grillTray(browning:number)}
  <g transform="scale(1 .60) translate(-160 -112)">{@render tray()}</g>
  {#each trayX as x,i (x)}<g transform="translate({x-160} {i%2?2:-2}) rotate({i%2?6:-5}) scale(.72)">{@render toast(browning)}</g>{/each}
{/snippet}

{#snippet makeToast()}
  {@const load=ease(p,.23,.39)-ease(p,.80,.94)}
  {@const camera=ease(p,.03,.20)-ease(p,.88,1)}
  {@const z=mix(.56,1,camera)}
  {@const fx=mix(82,160,camera)}
  {@const fy=mix(62,115,camera)}
  {@const door=ease(p,.11,.21)-ease(p,.41,.50)+ease(p,.69,.78)-ease(p,.945,.998)}
  {@const brown=ease(p,.43,.74)}
  <g transform="translate({fx} {fy}) scale({z}) translate(-160 -115)">
    <KitchenOven heat={ease(p,.015,.19)} {door} setting="Grill">
      {#if load===1}<g transform="translate(160 116) scale(.74 .38)">{@render grillTray(brown)}</g>{/if}
    </KitchenOven>
  </g>
  {#if load<1}<g transform="translate({mix(160,fx,load)} {mix(141,fy+z,load)-5*Math.sin(Math.PI*load)}) scale({mix(1.09,.74*z,load)} {mix(1.09,.38*z,load)})">{@render grillTray(brown)}</g>{/if}
{/snippet}

{#snippet plainCrock(x:number,full:number,heat:number)}
  <g transform="translate({x} 135) scale(.91)">
    <g transform="translate(0 41) scale(.65 .65)">{@render plate()}</g>
    {@render crock(full)}
    {#if heat>0}<g transform="translate(0 -10)">{@render steam(p,heat)}</g>{/if}
  </g>
{/snippet}

{#snippet ladleSoup()}
  {@const time=4*part(p,.12,.965)}
  {@const n=Math.min(3,Math.floor(time))}
  {@const f=time-n}
  {@const goal=bowls[Math.floor(n/2)]}
  {@const take=ease(f,.045,.18)}
  {@const carry=ease(f,.20,.49)-ease(f,.81,1)}
  {@const tip=ease(f,.50,.66)-ease(f,.77,.87)}
  {@const empty=ease(f,.59,.78)}
  {@const x=mix(153,goal-9,carry)}
  {@const y=mix(68,94,carry)-17*Math.sin(Math.PI*carry)-8*(1-take)}
  {@const spill=part(f,.58,.68)}
  {@const end=part(f,.73,.81)}
  <g transform="translate(158 68) scale(.65) translate(-160 -93)">
    {@render pot('#88694d')}
    <g transform="translate(160 {93+(n+take)*.45}) scale({1-.013*(n+take)})">
      {@render broth(1)}
      {#each onions as s (s.i)}{#if s.i%3===0}<g transform="translate({75*s.x} {15*s.y}) rotate({s.angle*.5}) scale(.78)">{@render onion(s.i,1,1)}</g>{/if}{/each}
      {@render steam(p,.72)}
    </g>
    {#if p<.13}
      {@const lift=ease(p,0,.13)}
      <g transform="translate(160 93) scale(1.04 .91) translate(-146 -120)" opacity={1-ease(lift,.55,1)}>{@render cover(.24*lift,1)}</g>
    {/if}
  </g>
  {#each bowls as bx,i (bx)}
    {@const level=part((n+empty)/2-i)}
    {@render plainCrock(bx,level,.68*level)}
  {/each}
  {#if p>.09}
    <g opacity={ease(p,.09,.13)-ease(p,.96,1)}>
      <g transform="translate({x} {y}) rotate({45*tip}) scale(.95) translate(11 1)">
        <KitchenLadle full={take*(1-empty)} liquid={stockColor}/>
        {#if take>0 && empty<1}<g transform="translate(-11 -1) scale(.45 .38)" opacity={take*(1-empty)}>{@render onion(n,1,1)}</g>{/if}
      </g>
      {#if spill>end}<path d="M{x+10} {y+7*tip} Q{goal+3} {y+18} {goal} 135" pathLength="1" stroke={stockColor} stroke-width="4.6" stroke-dasharray="{spill-end} 2" stroke-dashoffset={-end} fill="none"/>{/if}
    </g>
  {/if}
{/snippet}

{#snippet buildToppings()}
  <!-- Two slices float on the left crock; the other two stay on the grill tray. -->
  {@const time=step===12 ? 2*part(p,.06,.94) : 2}
  <g transform="translate(160 57) scale(1 .67) translate(-160 -112)">{@render tray()}</g>
  {#each bowls as x (x)}{@render plainCrock(x,1,.42)}{/each}
  {#each trayX as bx,i (bx)}
    {@const f=i<2?part(time-i):0}
    {@const lift=ease(f,.16,.71)}
    {@const tx=i<2?bowls[0]+bowlDX[i]*.91:bx}
    {@const x=mix(bx,tx,lift)}
    {@const y=mix(56,135+(i%2?1:-1),lift)-26*Math.sin(Math.PI*lift)}
    {@const contact=ease(f,.02,.15)-ease(f,.72,.95)}
    {@const z=mix(.72,.53,lift)}
    {#if step===12 && contact>0}<g transform="translate({x+8+32*(1-contact)} {y+4+4*(1-contact)}) rotate(19) scale(.66)" opacity={contact}>{@render spatula()}</g>{/if}
    <g transform="translate({x} {y}) rotate({mix(i%2?6:-5,i%2?12:-12,lift)}) scale({z})">{@render toast(1)}</g>
  {/each}
  {#if step===13}
    {#each trayX as bx,i (bx)}
      {@const f=part(4*part(p,.015,.97)-i)}
      {@const targetX=i<2?83+.91*bowlDX[i]:bx}
      {@const targetY=i<2?135+(i?1:-1):56}
      {@const z=i<2?.53:.72}
      {@const tip=ease(f,.06,.25)-ease(f,.82,.98)}
      {@const raised=ease(f,0,.08)-ease(f,.89,1)}
      {@const lipX=targetX-6}
      {@const lipY=targetY-26}
      {#if f>0 && f<1}<g transform="translate({lipX} {lipY}) rotate({38*tip}) scale(.36) translate(-65 0)" opacity={raised}>{@render bowl()}</g>{/if}
      {#each shreds as s (s.i)}
        {@const at=.24+.39*s.i/shreds.length}
        {@const slide=ease(f,at-.14,at)}
        {@const fall=part(f,at,at+.19)}
        {@const dx=(-23+17*s.x)*(1-slide)}
        {@const dy=4*s.y*(1-slide)}
        {@const a=.663*tip}
        {#if f>0}<g transform="translate({mix(lipX+dx*Math.cos(a)-dy*Math.sin(a),targetX+24*z*s.x,fall)} {mix(lipY+dx*Math.sin(a)+dy*Math.cos(a),targetY+z*(8*s.y-5*(1-s.x*s.x-s.y*s.y)),fall*fall)}) rotate({s.angle}) scale({z})" opacity={Math.max(raised,fall)}>{@render grated(s.i)}</g>{/if}
      {/each}
    {/each}
  {/if}
{/snippet}

{#if step===10}{@render makeToast()}
{:else if step===11}{@render ladleSoup()}
{:else if step===12 || step===13}{@render buildToppings()}
{:else if step===14}<Grill {p}/>{/if}
