<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import CrushGarlic from './ChiliConCarnePrep.svelte';
  import { spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { lemonSqueeze } from './TarbesSaladFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { film } from './BrownStewChickenFood.svelte';
  import { timer } from './PadThai.svelte';
  import { chicken, marinade, bowlSites, yogurtBowl } from './ShawarmaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cumin='#a27340';
  const spiceMeasures=[
    [113,'#b89b66',false],[136,cumin,false],[159,'#ada772',false],
    [182,'#ac4431',true],[200,'#cf6037',true],[208,'#cf6037',true],
  ] as const;
</script>

{#snippet mixBowl(sauce:boolean)}
  {@const stir=part(p,sauce?.53:.66,.94)}
  {@const angle=stir*Math.PI*5.5}
  {@const juice=part(p,sauce?.32:.40,sauce?.54:.56)}
  {@const oil=.30*part(p,.535,.69)}
  <g transform="translate(160 124) scale(1.16)">
    {#if sauce}{@render yogurtBowl(ease(stir,.11,.95))}
    {:else}
      {@render bowl()}
      {#if juice>.46}<ellipse cx="-6" rx={31*ease(juice,.46,.74)} ry={6.8*ease(juice,.46,.74)} fill="#e3ce7b" stroke="none"/>{/if}
      {#if oil>.045}<ellipse rx={63*ease(oil,.045,.20)} ry={13.7*ease(oil,.045,.20)} fill="#d8af51" stroke="none"/>{/if}
      {#if stir>0}<g opacity={ease(stir,0,.8)}>{@render marinade()}</g>{/if}
    {/if}
  </g>
  {#if sauce}
    {@const tip=ease(p,.025,.11)}
    {@const drop=ease(p,.09,.19)}
    {#if p<.24}<g transform="translate({122+15*tip-37*ease(p,.15,.24)} {76-5*tip-30*ease(p,.15,.24)}) rotate({-44*tip}) scale(.88)" opacity={1-ease(p,.16,.24)}>{@render spoon()}</g>{/if}
    <g transform="translate({122+15*tip+2*drop+18*stir*Math.sin(angle)} {mix(72-5*tip,122,drop)+4*stir*Math.cos(angle)}) scale(.86)" opacity={1-stir}>{@render garlicMash()}</g>
    {#if p>=.17}<g opacity={1-stir}>{@render powder(part(p,.17,.35),178,124,cumin,true)}</g>{/if}
  {:else}
    {#each spiceMeasures as measure,i (measure)}
      {@const f=spiceMeasures.length*part(p,.008,.42)-i}
      {#if f>=0}<g transform="translate({13*stir*Math.sin(angle+i)} {2*stir*Math.cos(angle+i)})" opacity={1-stir}>{@render powder(part(f),measure[0],124-2*(i%2),measure[1],measure[2])}</g>{/if}
    {/each}
    {#if p>=.535 && oil<.30}{@render oilBottle(oil)}{/if}
  {/if}
  {#if juice>0 && juice<1}{@render lemonSqueeze(juice,sauce?159:151,70,123,.87)}{/if}
  {#if stir>0 && stir<1}
    <path d="M{159+32*Math.sin(angle)} {123+6*Math.cos(angle)} q-17 4 -30 0" fill="none" stroke={sauce?'#fffdf4':'#e7aa68'} stroke-width="2.3" opacity={Math.sin(Math.PI*stir)}/>
  {/if}
  {@const dip=ease(p,sauce?.495:.63,sauce?.545:.68)-ease(p,.935,.995)}
  {#if dip>0}<g opacity={Math.min(1,dip*4)}><WoodenSpoon x={160+39*Math.sin(angle)} y={124+7*Math.cos(angle)-38*(1-dip)} angle={30+14*Math.sin(angle)}/></g>{/if}
{/snippet}

{#snippet coat()}
  {@const t=4*part(p,.05,.46)}
  {@const turns=4*part(p,.47,.95)}
  {@const away=ease(p,.44,.53)}
  <g transform="translate(160 124) scale(1.16)">{@render bowl()}{@render marinade()}</g>
  {#if away<1}<g transform="translate(73 62) scale(.71 .84)" opacity={1-away}>{@render plate()}</g>{/if}
  {#each bowlSites as dst,i (dst)}
    {@const f=t-i}
    {@const load=ease(f,.15,.77)}
    {@const flip=ease(turns-i,.17,.82)}
    {@const lift=Math.sin(flip*Math.PI)}
    {@const x=mix(73+dst[0]*.91,160+dst[0]*1.16,load)}
    {@const y=mix(62+dst[1]*.83,124+dst[1]*1.16,load)-22*Math.sin(Math.PI*load)-14*lift}
    <g transform="translate({x} {y}) rotate({dst[2]+9*lift}) scale({mix(.86,1.05,load)} {mix(.70,.82,load)*(1-.89*lift)})">{@render chicken(.24*load+.76*ease(flip,.3,.76))}</g>
    {#if (f>0 && f<1) || (turns>i && turns<i+1)}
      {@const beat=turns>0?turns-i:f}
      {@const grip=ease(beat,0,.15)-ease(beat,.82,1)}
      <g transform="translate({x} {y-2-8*(1-grip)}) rotate(-7) scale(.68)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>
    {/if}
  {/each}
{/snippet}

{#snippet refrigerate(sauce:boolean)}
  {@const cover=ease(p,.04,.26)}
  {@const reveal=ease(p,.25,.44)}
  {@const stow=ease(p,.44,.69)}
  {@const close=ease(p,.70,.85)}
  <clipPath id="{id}-cabinet"><path d="M150 0H281V59H276V199H150Z"/></clipPath>
  <g transform="translate({178*(1-reveal)} 0)" clip-path="url(#{id}-cabinet)">{@render fridge()}</g>
  <g transform="translate({mix(mix(160,84,reveal),218,stow)} {mix(124,118,stow)-17*Math.sin(Math.PI*stow)}) scale({mix(mix(1.16,.91,reveal),.39,stow)})">
    {#if sauce}{@render yogurtBowl(1)}{:else}{@render bowl()}{@render marinade()}
      {#each bowlSites as dst (dst)}<g transform="translate({dst[0]} {dst[1]}) rotate({dst[2]}) scale(.91 .71)">{@render chicken(1)}</g>{/each}
    {/if}
    <g transform="translate({14*(1-cover)} {-48*(1-cover)})" opacity={.5+.5*cover}>{@render film()}</g>
  </g>
  {@const edge=mix(306,157,close)}
  <g transform="translate({178*(1-reveal)} 0)">
    <path d="M276 60 L{edge} {61+11*(1-close)} V{173+10*(1-close)} L276 173Z" fill="#c7d7cc" stroke="#79918e"/>
    {#if edge>276}<path d="M277 102l{edge-278} {10*(1-close)}v7l{278-edge} {-10*(1-close)}Z M277 139l{edge-278} {10*(1-close)}v7l{278-edge} {-10*(1-close)}Z" fill="#b2c7bd" stroke="#98ada5"/>
    {:else}<path d="M{edge+10} 74v18" stroke="#79908d" stroke-width={3.5*close}/>{/if}
  </g>
  <g transform="translate(32 40)" opacity={ease(p,.69,.8)}>{@render timer(sauce?'≤ 3 d':'≤ 24 h',part(p,.75,.98))}
    {#if !sauce}<path d="M77 19a10 10 0 1 0 12 13q-13 2 -12 -13Z" fill="#e2d6a5" stroke="#8f866a" stroke-width="1"/>{/if}
  </g>
{/snippet}

{#if step===1}{@render mixBowl(false)}{:else if step===2}{@render coat()}{:else if step===3 || step===6}{@render refrigerate(step===6)}{:else if step===4}<CrushGarlic step={6} progress={p}/>{:else if step===5}{@render mixBowl(true)}{/if}
