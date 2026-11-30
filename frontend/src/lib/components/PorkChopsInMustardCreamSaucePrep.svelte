<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionWork from './RoastedPorkRibsWithOnionPrep.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { mallet } from './PorkChopsInMustardCreamSauceTools.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { cap, chop, chops, dish, onions } from './PorkChopsInMustardCreamSauceFood.svelte';

  let {step, progress: t}: {step: number; progress: number} = $props();
  const id = $props.id();
  const row = [[77,105],[160,105],[241,105],[77,145],[160,145],[241,145]];
  const scraps = [[86,53],[144,53],[202,53],[109,67],[167,67],[225,67]];
  function seam(u: number) {
    // The top edge of the loin: the knife follows the cream-coloured cap, not the centre of the meat.
    const heights = [-2,-14,-18.7,-17,-15.6,-7];
    const k = Math.min(4,Math.floor(5*u));
    return mix(heights[k],heights[k+1],5*u-k);
  }
</script>

{#snippet trim()}
  {@const time = part(t,.025,.94)*6}
  {@const n = Math.min(5,Math.floor(time))}
  {@const f = time-n}
  {@const cut = ease(f,.13,.67)}
  {@const lift = ease(f,.67,.83)}
  {@const leave = ease(f,.84,1)}
  {@const next = row[Math.min(5,n+1)]}
  {@render board()}
  <g transform="translate(156 53) scale(1.46 .8)">{@render plate()}</g>
  <defs><g id={id+'-cap'}>{@render cap()}</g></defs>
  {#each row as s,i (s)}
    {@const progress = ease(time-i,.13,.67)}
    {@const cutX = mix(-37,38,progress)}
    {@const off = ease(time-i,.67,.83)}
    <g transform="translate({s[0]} {s[1]})">
      {@render chop()}
      <g transform="scale(.82 .9)">
        {#if progress<1}
          <clipPath id={id+'-fat'+i}><rect x={cutX} y="-32" width={42-cutX} height="38" /></clipPath>
          <use href={'#'+id+'-cap'} clip-path={'url(#'+id+'-fat'+i+')'} />
        {/if}
        {#if progress>0}
          <clipPath id={id+'-strip'+i}><rect x="-42" y="-32" width={cutX+42} height="38" /></clipPath>
          <g transform="translate({(scraps[i][0]-s[0])*off/.82} {((scraps[i][1]-s[1])*off-11*Math.sin(Math.PI*off))/.9}) scale({1-.4*off}) rotate({4*progress*(1-off)} {cutX} {seam(progress)})"><use href={'#'+id+'-cap'} clip-path={'url(#'+id+'-strip'+i+')'} /></g>
        {/if}
      </g>
    </g>
  {/each}
  {@const approach = ease(f,.01,.13)}
  {@const x = mix(mix(row[n][0]+mix(-37,38,cut)*.82,scraps[n][0]+38*.82*.60,lift),next[0]-(n<5?30:-5),leave)}
  {@const y = mix(mix(row[n][1]+seam(cut)*.9-23*(1-approach),scraps[n][1]-4,lift)-11*Math.sin(Math.PI*lift),next[1]-26,leave)-12*Math.sin(leave*Math.PI)}
  <ChefKnife transform="translate({x} {y}) rotate(-39) scale(.43) translate(48 22)" />
{/snippet}
{#snippet flatten()}
  {@const time = part(t,.03,.94)*6}
  {@const n=Math.min(5,Math.floor(time))}
  {@const f=time-n}
  {@const swing=ease(f,.06,.37)-ease(f,.43,.65)+ease(f,.67,.79)-ease(f,.82,.98)}
  {@const move=ease(f,.83,1)}
  {@render board()}
  {#each row as point,i (point)}
    {@const flat=.55*ease(time-i,.32,.4)+.45*ease(time-i,.75,.81)}
    <g transform="translate({point[0]} {point[1]}) scale(1 .88)">{@render chop(flat)}</g>
  {/each}
  <g transform="translate({mix(row[n][0]-8+16*ease(f,.46,.66),row[Math.min(5,n+1)][0]-8,move)} {mix(row[n][1],row[Math.min(5,n+1)][1],move)-37*(1-swing)-6}) rotate({-10+7*swing}) scale(.78)" opacity={1-ease(t,.94,1)}>{@render mallet()}</g>
{/snippet}

{#snippet arrange(onion: boolean)}
  {@const time=part(t,.03,.94)*6}
  {@const n=Math.min(5,Math.floor(time))}
  {@const f=time-n}
  {@const travel=ease(f,.16,.71)}
  {@const release=ease(f,.72,.95)}
  {@const withdraw=ease(t,.87,1)}
  {@const source=(i:number) => [109+(i%3)*49,42+Math.floor(i/3)*15]}
  <g transform="translate(160 {58-69*withdraw}) scale(.65 .48) translate(-160 -121)" opacity={1-withdraw}>
    {#if onion}<g transform="translate(160 109) scale(1.81 1.7)">{@render plate()}</g>{:else}{@render board()}{/if}
  </g>
  {@render dish()}
  {#each chops as c,i (c)}
    {@const a=ease(time-i,.16,.71)}
    {@const from=source(i)}
    {#if onion}<g transform="translate({c[0]} {c[1]}) scale(.77 .61)">{@render chop(1)}</g>{/if}
    <g transform="translate({mix(from[0],c[0],a)} {mix(from[1],c[1],a)-Math.sin(Math.PI*a)*15}) scale({mix(.54,.77,a)} {mix(.43,.61,a)})">
      {#if onion}{@render onions(i)}{:else}{@render chop(1)}{/if}
    </g>
  {/each}
  {@const src=source(n)}
  {@const back=source(Math.min(5,n+1))}
  {@const x=mix(mix(src[0],chops[n][0],travel),back[0],release)}
  {@const y=mix(mix(src[1],chops[n][1],travel)-Math.sin(travel*Math.PI)*15,back[1]-9,release)}
  <g transform="translate({x+5} {y-5*(1-ease(f,0,.15))-12*Math.sin(release*Math.PI)}) scale(.56)" opacity={1-ease(t,.89,.98)}>{@render tongs(1-ease(f,.025,.15)+ease(f,.71,.83))}</g>
{/snippet}

{#if step===1}{@render trim()}
{:else if step===2}{@render flatten()}
{:else if step===3}{@render arrange(false)}
{:else if step===4 || step===5}<OnionWork step={step-1} progress={t} />
{:else if step===6}{@render arrange(true)}{/if}
