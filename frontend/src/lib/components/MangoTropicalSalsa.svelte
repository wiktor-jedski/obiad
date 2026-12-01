<svelte:options namespace="svg" />

<script lang="ts">
  import Dice from './MangoTropicalSalsaDice.svelte';
  import CilantroPrep from './GrilledCornWithGarlicMayoGratedCheesePrep.svelte';
  import { salsa, bite, picked } from './MangoTropicalSalsaBowl.svelte';
  import { pourCup } from './SweetAndSourChickenFood.svelte';
  import { measure } from './SzechuanBeefFood.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { timer } from './PadThai.svelte';
  import { cover } from './ChickenCouscousTools.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const chips = [[30,-7,-43],[43,-13,15],[61,-9,-18],[76,-4,45],[55,3,68],[15,5,-27],[34,10,14],[74,12,-33],[52,17,-6]];
  const kernels = [[-9,-23,14],[4,-23,-10],[2,-16,15],[-4,-13,-35],[7,-19,-10],[.8,-7,31]];
  const cargo = [[-4,-9],[4,-13],[-2,-19]];
</script>

{#snippet lid(up:number)}
  {#if up<1}<g transform="translate({26*up} {-65*up}) rotate({-10*up}) scale(.735 .55) translate(-146 -120)" opacity={1-ease(up,.67,1)}>{@render cover(0,0)}</g>{/if}
{/snippet}

{#snippet mixBowl()}
  {@const herbs = part(p,.02,.28)}
  {@const juice = part(p,.18,.44)}
  {@const salt = part(p,.38,.55)}
  {@const pepper = part(p,.47,.65)}
  {@const stir = 2*part(p,.61,.94)}
  {@const spoon = ease(p,.56,.63)-ease(p,.94,.995)}
  <g transform="translate(160 128) scale(1.23)">
    {@render salsa(herbs,ease(juice,.34,.81),ease(salt,.49,.79),ease(pepper,.49,.79),stir,spoon)}
  </g>
  {#if p<.48}
    {@const away = ease(p,.40,.48)}
    <g transform="translate({270+54*away} {148-5*away}) rotate(-17) scale(.66)" opacity={1-away}>{@render limeHalf()}</g>
  {/if}
  {#if p<.44}
    <g transform="translate({22*(1-ease(p,0,.18))} {-9*(1-ease(p,0,.18))})">{@render pourCup(juice,215,61,181,119,'#d7e784',1/3,.74)}</g>
  {/if}
  {#if p>.35 && p<.55}<g opacity={ease(p,.35,.38)}>{@render measure(salt,131,70,151,121,'#fff6da',.84,true)}</g>{/if}
  {#if p>.44 && p<.65}<g opacity={ease(p,.44,.47)}>{@render measure(pepper,193,66,181,121,'#493b31',.84,true)}</g>{/if}
{/snippet}

{#snippet chill()}
  {@const seal = ease(p,.03,.29)}
  {@const room = ease(p,.29,.48)}
  {@const shelf = ease(p,.48,.69)}
  {@const shut = ease(p,.70,.82)}
  {@const cold = ease(p,.82,.99)}
  <defs>
    <g id="{id}-fridge">{@render fridge()}</g>
    <clipPath id="{id}-cabinet"><path d="M0 0 H320 V58 H276 V200 H0Z"/></clipPath>
    <clipPath id="{id}-insideDoor"><rect x="276" y="58" width="40" height="131"/></clipPath>
  </defs>
  {#if room>0}
    <g transform="translate({169*(1-room)} 0)">
      <use href="#{id}-fridge" clip-path="url(#{id}-cabinet)"/>
      {#if shut<.25}<g transform="translate(276 0) scale({1-shut*4} 1) translate(-276 0)"><use href="#{id}-fridge" clip-path="url(#{id}-insideDoor)"/></g>{/if}
    </g>
  {/if}
  <g transform="translate({mix(mix(160,77,room),217,shelf)} {mix(mix(128,133,room),116,shelf)-10*Math.sin(Math.PI*shelf)}) scale({mix(mix(1.23,.90,room),.432,shelf)})">
    {@render salsa()}{@render lid(1-seal)}
  </g>
  {#if shut>.25}
    {@const face = (shut-.25)/.75}
    <!-- Swing the front across the shelf. The cold glass still shows the covered salsa inside. -->
    <g transform="translate(276 60) scale({face} 1)">
      <path d="M0 0 H-115 V111 H0Z M-9 10 V99 H-105 V10Z" fill="#d5ded2" fill-rule="evenodd"/>
      <rect x="-105" y="10" width="96" height="89" rx="3" fill="#adcfd1" fill-opacity=".36" stroke="#8da8a7" stroke-width="1.6"/>
      <path d="M-91 35 l14 -16 m-9 24 7 -8 M-35 86 l11 -14" fill="none" stroke="#e7f2e7" stroke-width="2.3"/>
      <path d="M-109 29 v25" stroke="#738783" stroke-width="4"/>
    </g>
  {/if}
  {#if cold>0}<g opacity={ease(p,.82,.87)} transform="translate(34 31) scale(1.1)">{@render timer('15–20 min',cold/3)}</g>{/if}
{/snippet}

<!-- Pivot at the dipping corner; blistered masa, toasted edges and a curled side. -->
{#snippet tortilla(i:number)}
  <path d="M-.8 .1 Q-6 -4 -16 -18 Q-20 -24 -16 -27 Q-4 -31 14 -28 Q21 -27 17 -20 L4 -2 Q1 .5 -.8 .1Z" fill={i%3?'#e4ad55':'#edc16e'} stroke="#aa723c" stroke-width="1.35"/>
  <path d="M-16 -23 Q-5 -29 14 -25 Q17 -25 18 -27 Q12 -29 4 -29 Q-6 -30 -15 -27Z" fill="#f4d893" stroke="none"/>
  <path d="M-1 -1 Q10 -9 16 -23 Q13 -16 4 -4Z" fill="#b78444" stroke="none"/>
  {#each kernels as k (k)}
    <g transform="translate({k[0]+(i%3-1)*.8} {k[1]}) rotate({k[2]})"><ellipse rx="1.3" ry=".8" fill="#b98544" stroke="none"/><path d="M-1 1 h1.5" fill="none" stroke="#f7db97" stroke-width=".8"/></g>
  {/each}
{/snippet}

{#snippet serve()}
  {@const lift = ease(p,.02,.24)}
  {@const present = ease(p,.15,.46)}
  {@const bx = mix(160,111,present)}
  {@const by = mix(124,119,present)-10*Math.sin(Math.PI*present)}
  {@const bs = mix(1.08,.76,present)}
  {@const px = mix(455,160,present)}
  {@const take = ease(p,.46,.61)}
  {@const dip = ease(p,.60,.68)}
  {@const load = ease(p,.67,.72)}
  {@const back = ease(p,.72,.95)}
  {@const contact = p>=.67}
  {@const tipX = mix(mix(px+38,bx+27*bs,take),px+40,back)}
  {@const tipY = mix(mix(148,by-17,take)-27*Math.sin(Math.PI*take)+16*dip,149,back)-43*Math.sin(Math.PI*back)}
  {@const rot = mix(mix(-18,26,take),-12,back)}
  {@const squash = mix(mix(.68,1,take),.65,back)}
  <g transform="translate({px} 143) scale(1.52 1.98)">{@render plate()}</g>
  {#each chips as c, i (c)}
    <g transform="translate({px+c[0]} {136+c[1]}) rotate({c[2]}) scale(1.04 .79)">{@render tortilla(i)}</g>
  {/each}
  <g transform="translate({bx} {by}) scale({bs})">{@render salsa(1,1,1,1,2,0,contact)}{@render lid(lift)}</g>
  <g transform="translate({tipX} {tipY}) rotate({rot}) scale(1 {squash})">{@render tortilla(9)}</g>
  {#if contact}
    {#each picked as s, i (s.i)}
      {@const a = rot*Math.PI/180}
      {@const dx = cargo[i][0]}
      {@const dy = cargo[i][1]*squash}
      <g transform="translate({mix(bx+bs*s.end.x,tipX+dx*Math.cos(a)-dy*Math.sin(a),load)} {mix(by+bs*s.end.y,tipY+dx*Math.sin(a)+dy*Math.cos(a),load)}) rotate({mix(s.i%3*9-9,rot,load)}) scale({mix(bs,.65,load)})">
        {@render bite(s.kind,s.i)}
      </g>
    {/each}
  {/if}
{/snippet}

<g stroke="#493e33" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<Dice progress={p}/>
  {:else if step===2}<CilantroPrep step={5} progress={p}/>
  {:else if step===3}{@render mixBowl()}
  {:else if step===4}{@render chill()}
  {:else if step===5}{@render serve()}{/if}
</g>
