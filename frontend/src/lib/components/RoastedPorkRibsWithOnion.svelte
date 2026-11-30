<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './RoastedPorkRibsWithOnionPrep.svelte';
  import { portion, roaster, onions, cover, gloss, sections } from './RoastedPorkRibsWithOnionFood.svelte';
  import ChickenTikkaMasala from './ChickenTikkaMasala.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { cupPour } from './OssobucoFood.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const lanes = [128,191];
  const torn = 'M6 -11 L11 -13 14 -10 18 -13 21 -10 27 -12 30 21 5 21 8 15 5 11 8 6 6 2 9 -3Z';
  const heatOilStep = 5;
</script>

{#snippet brownBatches()}
  <g transform="translate(88 56) scale(.92 1.09)">{@render plate()}</g>
  <g transform="translate(120 127) scale(.78) translate(-146 -120)"><ChickenTikkaMasala step={heatOilStep} progress={1} /></g>
  <g transform="translate(252 142) scale(.88 1.12)">{@render plate()}</g>
  {#each sections as i (i)}
    {@const col = i%2}
    {@const batch = Math.floor(i/2)}
    {@const t = part(p*2-batch)}
    {@const load = ease(t,.012+col*.115,.127+col*.115)}
    {@const flip = ease(t,.35+col*.15,.49+col*.15)}
    {@const take = ease(t,.73+col*.125,.85+col*.125)}
    {@const lift = Math.sin(Math.PI*flip)}
    {@const faceTurn = col===0 ? ease(take,.10,.9) : 0}
    {@const panX = 96+48*col}
    {@const x = mix(mix(68+39*col,panX,load),232+39*col,take)}
    {@const y = mix(mix(50+batch*16,126,load),135+17*batch,take)-21*Math.sin(Math.PI*load)-14*lift-22*Math.sin(Math.PI*take)}
    {@const size = .64+.23*(load-take)}
    {@const boneSide = flip<.5 || faceTurn>=.5}
    {@const toast = flip>=.5 ? .82+.18*ease(t,.6,.77) : .15*ease(t,.24,.42)}
    <g transform="translate({x} {y}) rotate({(col ? 5 : -5)+6*Math.sin(Math.PI*take)}) scale({size} {(.48+.19*(load-take))*(1-.82*(lift+Math.sin(Math.PI*faceTurn)))})">
      {@render portion(toast,boneSide)}
    </g>
    {#if load>0 && load<1 || flip>0 && flip<1 || take>0 && take<1}
      <g transform="translate({x+8} {y+1}) scale(.59)">
        {#if load<1}{@render fork()}{:else}{@render tongs(.14)}{/if}
      </g>
    {/if}
    {#if load===1 && take===0}
      <g transform="translate({panX} 108) scale(.66)">{@render steam(t,.55*ease(t,.18,.35))}</g>
    {/if}
  {/each}
{/snippet}

<!-- The fork carries an actual piece of the top rib away, exposing the pale bone underneath. -->
{#snippet pullingRib(pull: number)}
  <clipPath id="{id}-rest"><path d={'M-35 -37H38V25H-35Z '+torn} clip-rule="evenodd" /></clipPath>
  <clipPath id="{id}-bite"><path d={torn} /></clipPath>
  <path d="M16 -17 Q20 -13 17 -2 L13 13 Q10 16 7 13 Q12 1 12 -7Z" fill="#e4cca4" stroke="#947151" stroke-width="1.1" />
  <g clip-path="url(#{id}-rest)">{@render portion(1,true,1,1)}{@render gloss(.55)}</g>
  <g transform="translate({38*pull} {-27*pull}) rotate({-16*pull} 15 4)" clip-path="url(#{id}-bite)">
    {@render portion(1,false,1,1)}{@render gloss(.55)}
    <path d="M6 -5 l7 1 m-8 5 8 -1 m-8 7 7 -2" stroke="#e0ac79" fill="none" stroke-width="1.6" opacity={pull} />
  </g>
{/snippet}

{#snippet layingRib(i: number, upper: boolean, t: number, oil: number, roast: number, swapped: boolean, pull: number)}
  {@const start = upper ? .585+.18*i : .005+.15*i}
  {@const arrive = ease(t,start,start+.135)}
  {@const leave = ease(t,start+.137,start+.179)}
  {@const cx = lanes[i]+(upper ? (i ? -2 : 3) : 0)}
  {@const cy = upper ? 85 : 103}
  {@const x = cx+(1-arrive)*(i ? 63 : -64)}
  {@const y = mix(36,cy,arrive)}
  {#if t>=start || i===0 && !upper}
    <g transform="translate({x} {y}) rotate({i ? 5 : -6}) scale(1.02 .69)">
      {#if pull>=0 && upper && i===1}{@render pullingRib(pull)}
      {:else}{@render portion(1,upper===swapped,1,roast)}{#if upper}{@render gloss(oil)}{/if}{/if}
    </g>
    {#if leave<1}<g transform="translate({x+7} {y-9*leave}) rotate(36) scale(.72)" opacity={1-leave}>{@render tongs(.08+.85*leave)}</g>{/if}
  {/if}
{/snippet}

{#snippet assembled(t: number, water = 0, oil = 0, roast = 0, swapped = false, pull = -1)}
  {@render roaster(water,roast)}
  {#each lanes as x,i (x)}{@render layingRib(i,false,t,oil,roast,swapped,pull)}{/each}
  {@render onions(part(t,.30,.57),roast)}
  {#each lanes as x,i (x)}{@render layingRib(i,true,t,oil,roast,swapped,pull)}{/each}
{/snippet}


{#snippet boilingWater()}
  {@const t = part(p,.03,.91)}
  {@render assembled(1,ease(t,.22,.78))}
  <g opacity={1-ease(p,.88,1)}>
    {@render cupPour(t,106,46,87,97,'#a5cbce',1,.84)}
    <g transform="translate(118 38) scale(.6)">{@render steam(p,.91*(1-ease(t,.73,.92)))}</g>
  </g>
{/snippet}

{#snippet drizzle()}
  {@const flow = part(p,.20,.63)}
  {@render roaster(1)}
  {#each lanes as x,i (x)}{@render layingRib(i,false,1,0,0,false,-1)}{/each}
  {@render onions(1)}
  {#each lanes as x,i (x)}{@render layingRib(i,true,1,part(flow,i*.5,i*.5+.5),0,false,-1)}{/each}
  <g transform="translate({mix(109,208,flow)} {84+2*Math.sin(flow*Math.PI*3)}) scale(.67) translate(-159 -120)" opacity={1-ease(p,.69,.8)}>{@render oilBottle(.31*p)}</g>
{/snippet}

{#snippet swapLayers()}
  {@const open = ease(p,0,.12)}
  {@const widen = ease(p,.04,.16)-ease(p,.91,1)}
  <g transform="translate({160-43*widen} {93+22*widen}) scale({1-.26*widen}) translate(-160 -93)">
    {#if widen>0}<g transform="translate(333 110) scale(.83 1)" opacity={widen}>{@render plate()}</g>{/if}
    {@render roaster(1,.55)}
    {#each lanes as lane,i (lane)}
      {@const away = ease(p,.11+.12*i,.222+.12*i)}
      {@const t = part(p,.36+.27*i,.625+.27*i)}
      {@const lifted = ease(t,0,.32)-ease(t,.7,.98)}
      {@const back = ease(t,.27,.68)}
      {@const ux = mix(mix(lane+(i ? -2 : 3),311+42*i,away),lane,back)}
      {@const uy = mix(mix(85,109,away),103,back)-25*Math.sin(Math.PI*away)-22*Math.sin(Math.PI*back)}
      {@const bx = lane-12*lifted+(i ? -2 : 3)*ease(t,.7,.99)}
      {@const by = mix(103,85,ease(t,.7,.98))-45*lifted}
      {#if t===0}
        <g transform="translate({lane} 103) rotate({i ? 5 : -6}) scale(1.02 .69)">{@render portion(1,true,1,.5)}</g>
      {/if}
      {#if back>0}
        <g transform="translate({ux} {uy}) rotate({i ? 5 : -6}) scale(1.02 .69)">{@render portion(1,false,1,.55)}{@render gloss(.55)}</g>
      {/if}
      <svg x={i===0 ? 57 : 159} y="68" width={i===0 ? 102 : 104} height="50" viewBox="{i===0 ? 57 : 159} 68 {i===0 ? 102 : 104} 50" overflow="hidden">{@render onions(1,.55)}</svg>
      {#if back===0}<g transform="translate({ux} {uy}) rotate({i ? 5 : -6}) scale(1.02 .69)">{@render portion(1,false,1,.55)}{@render gloss(.65)}</g>{/if}
      {#if t>0}
        <g transform="translate({bx} {by}) rotate({(i ? 5 : -6)-8*lifted}) scale(1.02 .69)">{@render portion(1,true,1,.55)}</g>
      {/if}
      {#if away>0 && away<1 || back>0 && back<1}
        <g transform="translate({ux+8} {uy}) scale(.65)">
          {#if back>0}{@render fork()}{:else}{@render tongs(.12)}{/if}
        </g>
      {/if}
      {#if lifted>0}<g transform="translate({bx-7} {by}) scale(-.71 .71)">{@render tongs(.1)}</g>{/if}
    {/each}
    <g transform="translate(161 73) scale(.8)">{@render steam(p,open*.63)}</g>
    {#if open<1}<g opacity={1-ease(open,.8,1)}>{@render cover(open)}</g>{/if}
  </g>
{/snippet}

{#snippet roast(final: boolean)}
  {@const shut = ease(p,.025,final ? .15 : .31)}
  {@const insert = ease(p,final ? .15 : .32,final ? .32 : .68)}
  {@const close = ease(p,final ? .32 : .68,final ? .42 : .86)}
  {@const reopen = final ? ease(p,.53,.62) : 0}
  {@const remove = final ? ease(p,.62,.75) : 0}
  {@const uncover = final ? ease(p,.735,.84) : 0}
  {@const pull = final ? ease(p,.885,.985) : 0}
  {@const back = insert-remove}
  {@const offscreen = 352*(1-ease(p,.06,final ? .20 : .35))-352*remove}
  {@const door = 1-close+reopen}
  {@const heated = final ? .55+.45*ease(p,.42,.55) : .55*ease(p,.86,1)}
  <g transform="translate({offscreen} 0)">
    <KitchenOven heat={1} {door} setting="180°C" timing={final && p>=.50 ? '~2½ h total' : '~1½ h'}>
      <g transform="translate({160-offscreen} {mix(100,86,back)}) scale({mix(1,.47,back)}) translate(-160 -93)">
        {@render assembled(1,1,.65,heated,final,final && uncover>0 ? pull : -1)}
        {#if uncover>0}
          <g transform="translate(160 74)">{@render steam(p,uncover*.9)}</g>
          {@const contact = ease(p,.82,.885)}
          <g transform="translate({207+40*pull+13*(1-contact)} {89-16*pull-29*(1-contact)}) rotate(-8) scale(.77)" opacity={contact}>{@render fork()}</g>
        {/if}
        {#if uncover<1}<g opacity={1-ease(uncover,.82,1)}>{@render cover(1-shut+uncover)}</g>{/if}
      </g>
    </KitchenOven>
  </g>
{/snippet}

<g stroke="#493a2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=4}<Prep {step} progress={p} />
  {:else if step===5}<ChickenTikkaMasala step={heatOilStep} progress={p} />
  {:else if step===6}{@render brownBatches()}
  {:else if step===7}<KitchenOven heat={ease(p,.13,.86)} setting="180°C" />
  {:else if step===8}{@render assembled(p)}
  {:else if step===9}{@render boilingWater()}
  {:else if step===10}{@render drizzle()}
  {:else if step===11}{@render roast(false)}
  {:else if step===12}{@render swapLayers()}
  {:else if step===13}{@render roast(true)}{/if}
</g>
