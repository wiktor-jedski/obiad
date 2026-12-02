<svelte:options namespace="svg" />
<script lang="ts">
  import { steam } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { timer } from './PadThai.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { sheetDefs, sheet } from './RicePaperDumplingsFood.svelte';
  import { mix, part, ease } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const papers=[0,1];
  const cooling=$derived(step===7);
  const frame=$derived(cooling?ease(p,.02,.22):0);
  const bx=$derived(mix(203,73,frame));
  const by=$derived(mix(127,119,frame));
  const size=$derived(mix(1,.72,frame));
</script>

{@render sheetDefs(id)}
<g transform="translate({bx} {by}) scale({size})">
  <g transform="scale(1.40 1.48)">{@render plate()}</g>
  <ellipse rx="82" ry="25" fill="#a2cacf" stroke="#799e9f" stroke-width="1.5"/>
  <path d="M-71 -4q12 -10 33 -13m75 34 21 -5" fill="none" stroke="#e9f6ec" stroke-width="2"/>
</g>
{#if !cooling}
  <g transform="translate(57 128) rotate(-6)">
    <path d="M-37 -29l5 2 6 -2 6 2 6 -2 7 2 6 -2 6 2 6 -2 6 2 7 -2v63l-9 -2 -5 2 -6 -2 -6 2 -6 -2 -6 2 -7 -2 -5 2 -7 -2Z" fill="#c88763" stroke="#8c624b"/>
    <rect x="-28" y="-21" width="57" height="42" rx="8" fill="#b9cac3" stroke="#a07956"/>
    <g transform="scale(.35 .26)">{@render sheet(id)}</g>
    <text y="31" text-anchor="middle" stroke="none" fill="#412e26" font-size="9.8" font-weight="bold">100 g</text>
  </g>
{:else}
  <g transform="translate({215+205*(1-frame)} 118) scale(1.42 2.98)">{@render towel(.25*ease(p,.35,.85))}</g>
{/if}
{#each papers as i (i)}
  {@const t=cooling?part(p,.22+i*.34,.57+i*.34):part(p,.02+i*.23,.37+i*.23)}
  {@const carry=ease(t,.18,.79)}
  {@const grip=ease(t,0,.18)-ease(t,.79,.96)}
  {@const push=cooling?1:carry}
  {@const out=cooling?carry:0}
  {@const sx=mix(60+3*i,bx+(i?10:-10)*size,push)}
  {@const sy=mix(121-3*i,by+(i?2:-2)*size,push)}
  {@const air=Math.sin(carry*Math.PI)}
  {@const x=mix(sx,209+10*i,out)}
  {@const y=mix(sy,90+53*i,out)-48*air}
  {@const angle=(cooling?-18:22)*air}
  {@const wide=mix(mix(.48,.91*size,push),.86,out)}
  {@const tall=mix(mix(.15,.256*size,push),.37,out)+.29*air}
  <g transform="translate({x} {y}) rotate({angle}) skewX({14*air}) scale({wide} {tall})">{@render sheet(id)}</g>
  {#if !cooling || out<.11}<g transform="translate({bx+(i?10:-10)*size} {by+(i?2:-2)*size}) scale({size})" opacity={.32*ease(push,.91,1)*(1-ease(out,0,.10))}><ellipse rx="59" ry="16.7" fill="#99c8ca" stroke="none"/><path d="M-51 -4q12 -6 23 -6m36 24 15 -2" fill="none" stroke="#e8f5e8" stroke-width="2.2"/></g>{/if}
  {#if cooling && carry>.04 && carry<.75}{#each [-4,9] as d,j (d)}
    {@const drip=part(t,.31+j*.07,.57+j*.06)}
    {#if drip>0 && drip<1}<path d="M0 -3q4 5 1 6q-4 0 -1 -6Z" transform="translate({bx+13+d+24*drip} {mix(by-30,by+3,drip*drip)})" fill="#b7dfe1" stroke="#8eb2b4" stroke-width=".8"/>{/if}
  {/each}{/if}
  {#if t>0 && t<1}<g transform="translate({x-14*wide+16*(1-grip)} {y-45*tall-21*(1-grip)}) rotate(-14) scale(.66)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>{/if}
{/each}
<g opacity={cooling?.7*(1-ease(p,.30,.9)):.64}>{@render steam(bx,by-25*size,p)}</g>
{#if !cooling}<g opacity={ease(p,.46,.59)}>{@render timer('30 s',part(p,.58,.96))}</g>{/if}
