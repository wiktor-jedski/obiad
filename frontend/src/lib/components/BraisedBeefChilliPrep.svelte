<svelte:options namespace="svg" />
<script lang="ts">
  import Processor from './FlamicheDough.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { peeledOnion } from './OnionPrep.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { joint, mince, onion } from './BraisedBeefChilliFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const produce=[[-31,-8,-31,-11],[-5,-15,0,-13],[22,-7,31,-10],[-33,3,-20,1],[-13,4,-5,2],[9,4,12,1],[32,4,26,2]];
  const dish={x:156,y:56,r:67,s:.83};
</script>
{#snippet bulb(i:number)}
  {#if i<3}<g transform="scale(.34) translate(-148 -115)">{@render peeledOnion()}</g>
  {:else}<g transform="rotate(25) scale(.34)">{@render garlic()}</g>{/if}
{/snippet}
{#if step===2}
  {@const lift=ease(p,.08,.28)}
  {@const carry=ease(p,.23,.81)}
  {@const lower=ease(p,.80,.95)}
  {@render fridge()}
  <g transform="translate(77 157) scale(.55 .40) translate(-160 -125)">{@render board()}</g>
  <g transform="translate(78 82) scale(.88)">{@render plate()}{#each produce as s,i (s)}<g transform="translate({s[0]} {s[1]})">{@render bulb(i)}</g>{/each}</g>
  <g transform="translate({mix(218,77,carry)} {mix(132,156,carry)-12*lift+12*lower}) scale({mix(.65,.94,carry)})">
    {@render plate()}<g transform="translate(0 -8) scale(.78)">{@render joint(id,0)}</g>
  </g>
{:else if step===3}
  {@const load=part(p,.015,.39)}
  {@const away=ease(load,.86,1)}
  {@const close=ease(p,.39,.50)-ease(p,.91,.98)}
  {@const cycles=part(p,.50,.88)*3}
  {@const pulse=Math.min(2,Math.floor(cycles))}
  {@const f=cycles-pulse}
  {@const turn=ease(f,.04,.68)}
  {@const cut=(pulse+turn)/3}
  {@const blade=Math.sin(2*Math.PI*turn)}
  {@const shake=1.6*blade}
  <defs>
    <clipPath id="{id}-base"><rect x="95" y="72" width="145" height="104"/></clipPath>
    <clipPath id="{id}-lid"><rect x="100" y="51" width="122" height="36"/></clipPath>
    <clipPath id="{id}-cut"><rect x="113" y="67" width="126" height="63"/></clipPath>
  </defs>
  <g transform="translate({19+shake} 0)" clip-path="url(#{id}-base)"><Processor step={1} progress={0}/></g>
  {#if away<1}<g transform="translate({-52*away} {-16*away})" opacity={1-away}><g transform={tipped(load,dish)}>{@render plate()}</g></g>{/if}
  {#each produce as s,i (s)}
    {@const pos=transfer(load,dish,s[0],s[1],180+s[2],i<3?118:127,i)}
    {@const x=pos.x+shake}
    {@const y=pos.y+(i<3?25.5:10.8)*cut}
    {#if cut<1}<g clip-path={pos.fall===1?`url(#${id}-cut)`:undefined}><g transform="translate({x} {y}) rotate({pos.turn+blade*3}) scale({mix(dish.s,1,pos.fall)})">{@render bulb(i)}</g></g>{/if}
  {/each}
  {#each mince as s (s.i)}
    {@const origin=s.i%11<9?Math.floor(s.i%11/3):3+(s.i%4)}
    {@const released=ease(cut,s.i/58,s.i/58+.055)}
    {@const row=Math.floor(s.i/11)}
    {@const px=(s.i%11-5)*7.4+(row%2)*2}
    {@const py=123+row*3.7}
    {#if released>0}<g transform="translate({180+mix(produce[origin][2],px,released)+shake} {mix(130,py,released)-.8*Math.abs(blade)}) rotate({s.angle+20*blade}) scale(.74)" opacity={Math.min(1,3*released)}>{@render onion(s.i,0)}</g>{/if}
  {/each}
  {#if cycles>0 && cycles<3}<path d="M{148+shake} 130q20 {blade*4} 31 -2q14 {-4*blade} 32 -1q-12 5 -33 5Z" fill="#b2bdbe" stroke="#697c7f" stroke-width="1"/>{/if}
  {#if cycles>0 && cycles<3}<circle cx={215+shake} cy="160" r="6.8" fill="#e2ac59" opacity={Math.abs(blade)} stroke="none"/>{/if}
  {#if close>0}<g transform="translate({19+shake+75*(1-close)} {-57*(1-close)})" opacity={Math.min(1,close*3)}><g clip-path="url(#{id}-lid)"><Processor step={2} progress={1}/></g></g>{/if}
{/if}
