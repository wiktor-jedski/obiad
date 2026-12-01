<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { shrimp } from './JamaicanPepperShrimpFood.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { pour } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { bowl, ease, mix, part, sieve } from './ZucchiniKitchen.svelte';
  import { bubbles, stream } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { anatomy, body, legs, armour, fish, stock } from './GaridesSaganakiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#if step===1}
  {@const load=part(p,0,.33)}
  {@const dish={x:148,y:60+23*ease(load,.02,.34),s:.78,r:71}}
  {@const water=part(p,.31,.60)}
  {@const level=ease(water,.27,.73)}
  {@const boil=ease(p,.58,.77)}
  {@const pink=ease(p,.62,.94)}
  {@const broth=`color-mix(in srgb, #a6c4bd, ${stock} ${100*pink}%)`}
  {@render burner(164,178,boil)}
  <g transform="translate(164 113) scale(1.17) translate(-160 -112)"><SoupVessel fill="#837367"/></g>
  {#if level>0}<ellipse cx="164" cy="113" rx={70*Math.sqrt(level)} ry={17.2*Math.sqrt(level)} fill={broth} stroke="none"/>{/if}
  {#if load<1}<g transform="translate({-9*ease(load,.8,1)} -1) {tipped(load,dish)}" opacity={1-ease(load,.80,1)}>{@render bowl()}<ellipse rx="64" ry="14" fill="#e1e9d8" stroke="none"/></g>{/if}
  {#each fish as [x,y,a],i (x)}
    {@const s=transfer(load,dish,x*1.1,y,164+1.23*x,113+1.15*y,i)}
    <g transform="translate({s.x} {s.y+boil*.8*Math.sin(28*p+i)}) rotate({a+s.turn}) scale({mix(.38,.47,s.fall)}) translate(18 -2)">{@render shrimp(pink,0)}</g>
  {/each}
  {#if level>0}<ellipse cx="164" cy="113" rx={70*Math.sqrt(level)} ry={17.2*Math.sqrt(level)} fill={broth} opacity=".22" stroke="none"/>{/if}
  {#if water>0 && water<1}{@render pour(water,202,59,114,'#a5c6c3',.80)}{/if}
  {#if boil>0}{@render bubbles(p,164,113,60,12,boil)}<g opacity={boil}>{@render steam(160,94,p)}{@render clock(256,51,'5 min',pink)}</g>{/if}
{:else if step===2}
  {@const drain=part(p,.03,.69)}
  {@const lip={x:166,y:58+33*ease(drain,.02,.34),s:.91,r:61}}
  {@const setAside=ease(p,.67,.91)}
  {@const basketX=mix(186,78,setAside)}
  {@const basketY=101+23*setAside-14*Math.sin(Math.PI*setAside)}
  {@const liquid=ease(drain,.24,.79)}
  {@const out=ease(drain,.82,1)}
  <g transform="translate(186 144) scale(.91)">{@render bowl()}
    {#if liquid>0}<ellipse rx={63*Math.sqrt(liquid)} ry={13.5*Math.sqrt(liquid)} fill={stock} stroke="none"/><path d="M-42 -4 q8 -4 17 -4" stroke="#fae0b0" opacity={liquid} fill="none"/>{/if}
  </g>
  {#if drain>0 && drain<1}
    {#each [-12,-3,8] as dx (dx)}{@render stream(186+dx,127,186+dx*.74,144,stock,2.4,ease(drain,.20,.27)-ease(drain,.73,.85))}{/each}
  {/if}
  <g transform="translate({basketX} {basketY}) scale(.79)">{@render sieve()}</g>
  {#if drain<1}
    {@render stream(lip.x,lip.y,184,100,stock,6.6,ease(drain,.16,.28)-ease(drain,.70,.79))}
    <g transform="translate({-9*out} {-2*out}) {tipped(drain,lip)}" opacity={1-out}>
      <g transform="translate(-160 -112)"><SoupVessel fill="#837367"/></g>
      <ellipse cx={53*liquid} rx={60*(1-liquid)} ry={14.5*(1-liquid)} fill={stock} stroke="none"/>
    </g>
  {/if}
  {#each fish as [x,y,a],i (x)}
    {@const s=transfer(drain,lip,x,y,186+x*.82,100+y*.81,i)}
    <g transform="translate({s.x+basketX-186} {s.y+basketY-101}) rotate({a+s.turn}) scale(.36) translate(18 -2)">{@render shrimp(1,0)}</g>
  {/each}
  <g opacity={ease(drain,.50,.92)*(1-.70*setAside)}>{@render steam(basketX,basketY-9,p)}</g>
{:else if step===8}
  {@const cool=1-ease(p,0,.22)}
  {@const leg=ease(p,.29,.43)}
  {@const shell=ease(p,.63,.87)}
  {@const lx=-3*leg}
  {@const ly=40*leg-8*Math.sin(Math.PI*leg)}
  {@const sx=13*shell}
  {@const sy=51*shell-12*Math.sin(Math.PI*shell)}
  {@render anatomy(id)}
  <g transform="translate(151 88) scale(1.48 1.53)">{@render plate()}</g>
  <g transform="translate(159 160) scale(1.04 1.10)">{@render plate()}</g>
  <g transform="translate(174 77) scale(1.65)">
    {@render body(id)}
    <g transform="translate({lx} {ly})">{@render legs()}</g>
    <g transform="translate({sx} {sy}) translate(1 -9) rotate({-11*shell}) scale({1-.12*shell} {1-.43*shell}) translate(-1 9)">{@render armour(id)}</g>
  </g>
  {#if cool>0}<g opacity={cool}>{@render steam(133,52,p)}{@render steam(185,49,p+.36)}</g>{/if}
  {#if p>=.15 && p<.55}
    {@const pinch=ease(p,.15,.29)}
    {@const leave=ease(p,.44,.55)}
    <g transform="translate({174+1.65*(-28+lx)+15*leave} {77+1.65*(8+ly)-18*(1-pinch)-29*leave}) rotate(55) scale(.71)" opacity={pinch-leave}>{@render tongs(1-pinch+leave)}</g>
  {:else if p>=.52 && p<.98}
    {@const grip=ease(p,.52,.63)}
    {@const leave=ease(p,.87,.98)}
    <g transform="translate({174+1.65*(sx+1)+19*leave} {77+1.65*(sy-9)-16*(1-grip)-25*leave}) rotate(11) scale(.86)" opacity={grip-leave}>{@render tongs(1-grip+leave)}</g>
  {/if}
{/if}
