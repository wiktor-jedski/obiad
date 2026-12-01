<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { ease, mix, part, spoon, onionDie } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { cupPour, paste, bubbles } from './OssobucoFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { pistoOil } from './PistoPan.svelte';
  import { mince } from './CabbageRollFood.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { stirring } from './ChiliConCarneFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const clusters = [[105,111],[171,109],[110,130],[181,128]];
  const crumbs = sites(11);
  const vegetables = sites(43);
  // The spoon pushes leaves to either side of the browned beef as it folds the mound in.
  const beefPockets = [[109,110],[177,122]];
  const leaves = sites(40).map(s=>{
    let restX=146+81*s.x, restY=117+22*s.y;
    for (const [cx,cy] of beefPockets) {
      const dx=(restX-cx)/24, dy=(restY-cy)/10, distance=Math.hypot(dx,dy);
      if (distance>0 && distance<1) {
        restX=cx+24*dx/distance;
        restY=cy+10*dy/distance;
      }
    }
    return {...s,restX,restY};
  }).sort((a,b)=>a.y-b.y);
  const checkedLeaf = leaves.find(s=>s.i===1)!;
  const herbs = sites(22);
  const spices = ['#fcf2d5','#473730','#b94c32','#a77741','#7d8852'];
  const specks = sites(12);
  const seasoningX = [115,174,121,160,185];
  const plateView = $derived(step===13);
  const water = $derived(step===9 ? ease(p,.46,.625) : step===10 ? 1-.34*ease(p,.18,.96) : step===11 ? .66-.6*ease(p,.44,.95) : step===13 ? .06 : 0);
  const wilt = $derived(step===10 ? .72*ease(p,.18,.94) : step===11 ? .72+.28*ease(p,.34,.95) : step===13 ? 1 : 0);
  const saute = $derived(step===8 ? ease(p,.08,.91) : Number(step>8));
  const stir = $derived(step===6 ? part(p,.61,.985) : step===8 ? part(p,.015,.99) : step===9 ? part(p,.815,.992) : step===10 ? part(p,.48,.68) : 0);
  const polar = $derived(.86*Math.sin(stir*Math.PI)*Math.sin(4*stir*Math.PI));
  const turnX = (x:number,y:number) => 146+(x-146)*Math.cos(polar)-(y-120)*3.2*Math.sin(polar);
  const turnY = (x:number,y:number) => 120+(y-120)*Math.cos(polar)+(x-146)*Math.sin(polar)/3.2;
  const work = $derived(step===5 ? part(p,.32,.94)*4 : 4);
  const crumbling = $derived(step===5 ? part(p,.005,.35) : 1);
  const addingVeg = $derived(step===6 ? part(p,.01,.46) : 1);
  const foldVeg = $derived(step===6 ? ease(stir,.10,.9) : 1);
  const tomato = $derived(step===6 ? ease(stir,.1,.9) : Number(step>6));
  const addingLeaf = $derived(step===9 ? part(p,0,.485) : 1);
  const foldLeaf = $derived(step===9 ? ease(stir,.10,.9) : 1);
  const liftLeaf = $derived(step===11 ? ease(p,.245,.31)-ease(p,.355,.415) : 0);
  const heat = $derived(step===10 ? .8-.36*ease(p,0,.14) : step===11 ? .44+.53*ease(p,.36,.53) : .8);
</script>

{#snippet beef()}
  {#each clusters as center,g (center)}
    {@const spread = ease(work,g+.40,g+.85)}
    {@const brown = step===5 ? ease(p,.265+.075*g,.56+.122*g) : 1}
    {#each crumbs as s (s.i)}
      {@const x = center[0]+s.x*mix(10,33,spread)}
      {@const y = center[1]+s.y*mix(4,8.5,spread)}
      <g transform={transfer(crumbling,g*crumbs.length+s.i,44,turnX(x,y),turnY(x,y),s.angle+g*16+spread*22,.96)}>
        {@render mince(brown)}
        <path d="M-5 1 q2 3 6 1 q4 1 6 -2 q1 5 -4 5 q-5 2 -8 -1Z" fill="#8b4b2d" stroke="none" opacity={.75*tomato} />
      </g>
    {/each}
  {/each}
{/snippet}

{#snippet aromatics()}
  {#each vegetables as s (s.i)}
    {@const kind = s.i%8===7 ? 3 : s.i%3}
    {@const x = mix(124+23*s.x+5*kind,146-80*s.x,foldVeg)}
    {@const y = mix(119+9*s.y,120-23*s.y,foldVeg)}
    <g transform={transfer(addingVeg,s.i,43,turnX(x,y),turnY(x,y),s.angle,kind===3?.32:(kind===0? .9:.71))}>
      <g transform="scale(1 {1-.23*saute})" opacity={kind===0?1-.36*saute:1}>
        {#if kind===0}{@render onionDie()}
        {:else if kind===1}
          <path d="M-7 -4 l9 -3 5 4 -.6 7 -8 2 -5 -4Z" fill="#e58c40" stroke="#ac6331" stroke-width="1.3" />
          <path d="M-7 -4 l8 3 6 -2 -5 -4Z" fill="#f7b264" stroke="#c78243" stroke-width="1" />
        {:else if kind===2}{@render chunk('pepper',1)}
        {:else}{@render garlicMash()}{/if}
      </g>
    </g>
  {/each}
{/snippet}

{#snippet addPaste()}
  {@const t = part(p,.345,.635)}
  {@const approach = ease(t,0,.30)}
  {@const tip = ease(t,.29,.51)}
  {@const fall = ease(t,.47,.74)}
  {@const clear = ease(t,.67,1)}
  {#if p>=.345 && t<1}
    <g transform="translate({174+165*(1-approach)+159*clear} {68-23*(1-approach+clear)}) rotate({-37*tip*(1-clear)}) scale(.83)">
      {@render spoon()}
      {#if fall===0}<g transform="translate(-2 -4) scale(.63)">{@render paste()}</g>{/if}
    </g>
  {/if}
  {#if fall>0 && tomato<1}<g transform="translate({mix(170,165,fall)-7*tomato} {mix(67,117,fall*fall)}) scale({.52+.71*tomato} {.57-.32*tomato})" opacity={1-tomato}>{@render paste()}</g>{/if}
{/snippet}

{#snippet seasoning()}
  {#each spices as color,k (color)}
    {@const t = step===7 ? part(p, .005+k*.187, .24+k*.187) : 1}
    {@const x = seasoningX[k]}
    {@const tip = ease(t,.17,.38)}
    {@const pour = ease(t,.28,.74)}
    {@const enter = ease(t,0,.16)}
    {@const leave = ease(t,.75,1)}
    {#if step===7 && t>0 && t<1}
      <g opacity={Math.min(1,enter*3)*(1-leave)}>
        {#if k<2}{@render shaker(x,k===1,t)}
        {:else}
          <g transform="translate({x+64*(1-enter)+70*leave} {64-53*(1-enter+leave)}) rotate({-36*tip}) scale({k===2?.86:.68})">
            {@render spoon()}
            {#if pour<1}<g transform="scale({1-pour})">
              <path d="M-11 0 q0 -3 4 -5 q4 -4 8 -2 q4 -.5 9 2 q-8 7 -21 5Z" fill={color} stroke="none" />
              {#each [-6,0,5] as dx (dx)}<path d="m{dx} -4 2 -1 1 .6" fill="none" stroke={k===2?'#e78253':k===3?'#c29863':'#b6b27a'} stroke-width="1.5" />{/each}
            </g>{/if}
          </g>
        {/if}
      </g>
    {/if}
    {#each specks as s (s.i)}
      {@const fall = part(t,.255+.036*s.i,.50+.036*s.i)}
      {@const dx = 146+72*(s.x*Math.cos(k)-s.y*Math.sin(k))}
      {@const dy = 120+21*(s.x*Math.sin(k)+s.y*Math.cos(k))}
      {#if fall>0}
        <g transform="translate({mix(x+(k<2?3*Math.sin(22*t):-5),turnX(dx,dy),fall)} {mix(65,turnY(dx,dy),fall*fall)}) rotate({s.angle+k*29})" opacity={1-.52*saute}>
          {#if k===4}<path d="M-2.7 0 Q-1 -2.2 1.8 -1.6 Q.7 .6 -1.8 1.2Z" fill={color} stroke="none" />
          {:else}<ellipse rx={k===2?2.3:1.55} ry={k===2?1.35:1.05} fill={color} stroke="none" />{/if}
        </g>
      {/if}
    {/each}
  {/each}
{/snippet}

{#snippet cabbagePiece(i:number)}
  <!-- Broad chopped sections, not shreds. Their layered edges sag into the braising liquid. -->
  <g transform="scale({(i%2===0?1:-1)*(.87+.09*(i%4))*(1-.18*wilt)} {(1-.36*wilt)*(1-(i%3)*.29*foldLeaf)})" stroke-width="1.1">
    <path d="M-11 -3 Q-7 -2 -5 -6 L2 -4 Q6 -4 9 -7 L12 -1 {9+2*wilt} {4+wilt} Q5 2 2 4 L-3 6 Q-5 2 -10 3Z" fill={`hsl(${77-14*wilt} ${40-3*wilt}% ${[72,81,66,76][i%4]-14*wilt}%)`} stroke="#939958" />
    <path d="M-8 -1 Q-5 1 -2 -2 T4 -1 L8 -3 M-1 3 Q3 0 7 1" stroke={wilt>.55?'#c2bb79':'#eff0c4'} stroke-width="1.65" fill="none" />
  </g>
{/snippet}

{#snippet cabbage()}
  {#each leaves as s (s.i)}
    {@const x = mix(136+65*s.x,s.restX,foldLeaf)}
    {@const y = mix(110+s.y*21,s.restY,foldLeaf)+4*wilt-(1-wilt)*(1-s.y*s.y-s.x*s.x)*11}
    {@const lift = s.i===1 ? liftLeaf : 0}
    <g transform={transfer(addingLeaf,s.i,40,turnX(x,y)+3*lift,turnY(x,y)-17*lift,s.angle*(1-.45*wilt)+17*lift,1)}>{@render cabbagePiece(s.i)}</g>
  {/each}
{/snippet}

{#snippet liquids()}
  {@const t = part(p,.395,.675)}
  {@const acid = part(p,.65,.82)}
  {@const tip = ease(acid,.18,.42)-ease(acid,.66,.90)}
  {@const dose = ease(acid,.35,.66)}
  {#if p>=.395 && t<1}<g opacity={ease(t,0,.12)-ease(t,.86,1)}>{@render cupPour(t,183,59,170,114,'#a5ced2',1,.76)}</g>{/if}
  {#if acid>0 && acid<1}
    <g opacity={ease(acid,0,.14)-ease(acid,.79,1)}>
      <g transform="translate(158 70) rotate({-39*tip}) scale(.70)">{@render spoon()}
        <ellipse rx={10*(1-dose)} ry={4*(1-dose)} cy="-2" transform="rotate(-20)" fill="#d5a252" stroke="#b38543" stroke-width=".8" />
      </g>
      {#if dose>0 && dose<1}<path d="M151 74 Q150 90 154 112" fill="none" stroke="#dbb66a" stroke-width={2.2*Math.sin(Math.PI*dose)} />{/if}
    </g>
  {/if}
{/snippet}

{#snippet crumbleSpoon()}
  {@const g = Math.min(3,Math.floor(work))}
  {@const f = work-g}
  {@const next = clusters[Math.min(3,g+1)]}
  {@const hit = ease(f,.02,.43)-ease(f,.60,.86)}
  {@const across = ease(f,.72,1)}
  {#if p>.3 && p<.98}
    <g opacity={ease(p,.30,.34)-ease(p,.94,.98)}><WoodenSpoon x={mix(clusters[g][0],next[0],across)+hit*3} y={mix(clusters[g][1],next[1],across)-25+25*hit} angle={19+13*hit} /></g>
  {/if}
{/snippet}

{#snippet checkCabbage()}
  {@const reach = ease(p,.18,.245)-ease(p,.415,.465)}
  {@const s = checkedLeaf}
  {#if reach>0}
    <g transform="translate({s.restX+3*liftLeaf+39*(1-reach)} {s.restY+4*wilt-(1-wilt)*(1-s.y*s.y-s.x*s.x)*11-17*liftLeaf-29*(1-reach)}) scale(.86)" opacity={Math.min(1,reach*3)}>{@render fork()}</g>
  {/if}
{/snippet}

{#if plateView}
  <g transform="translate(160 130) scale(1.7 1.84)">{@render plate()}</g>
{:else}
  {@render burner(146,169,heat)}<Skillet metalHandle />
{/if}
<g transform={plateView?'translate(160 126) scale(1.03 1.13) translate(-146 -120)':undefined}>
  {#if !plateView}<g opacity={step===5 ? 1-.76*ease(p,.23,.90) : .24}>{@render pistoOil(1)}</g>{/if}
  {#if tomato>0}<ellipse cx="146" cy="121" rx={82*Math.sqrt(tomato)} ry={24*Math.sqrt(tomato)} fill="#a25d3a" opacity={.50+.1*saute} stroke="none" />{/if}
  {#if water>0}<ellipse cx="146" cy="121" rx={mix(69,92,water)} ry={mix(18,28,water)} fill="#bc8252" stroke="#ce995f" stroke-width="1.4" opacity={Math.min(1,water*2.7)} />{/if}
  {#if step===5 && crumbling<1}{@render feeder(crumbling)}{/if}
  {@render beef()}
  {#if step>=6}
    {#if step===6 && addingVeg<1}{@render feeder(addingVeg)}{/if}
    {@render aromatics()}
    {#if step===6}{@render addPaste()}{/if}
  {/if}
  {#if step>=7}{@render seasoning()}{/if}
  {#if step>=9}
    {#if step===9 && addingLeaf<1}{@render feeder(addingLeaf)}{/if}
    {@render cabbage()}
  {/if}
</g>
{#if step===5}
  {@render crumbleSpoon()}
  {#if p>.32}<g opacity={ease(p,.32,.42)}>{@render timer('3–4 min',part(p,.32,.96))}</g>{/if}
{:else if step===8}
  {@render timer('2–3 min',part(p,.035,.97))}
{:else if step===9}
  {@render liquids()}
{:else if step===11}
  {@render checkCabbage()}
{/if}
{#if step>=6 && step<=10}{@render stirring(stir)}{/if}
{#if step===10 || step===11}
  {@const lid = step===10 ? ease(p,.025,.18)-ease(p,.35,.465)+ease(p,.70,.82) : 1-ease(p,.018,.178)}
  {@render bubbles(p,146,121,85,24,step===10?.55:.85*(1-.75*ease(p,.71,.96)))}
  {@render cover(1-lid,step===10?ease(p,.14,.67):1)}
  {#if step===10 || p>.43}<g opacity={step===10?ease(p,.115,.22):ease(p,.43,.54)}>{@render timer(step===10?'30 min':'5–7 min',part(p,step===10?.18:.44,.97))}</g>{/if}
{/if}
{#if step===13}
  {#if p<1}{@render feeder(p)}{/if}
  {#each herbs as s (s.i)}
    <g transform={transfer(p,s.i,herbs.length,160+75*s.x,124+20*s.y,s.angle,.85)}>{@render chopped()}</g>
  {/each}
{/if}
<g opacity={step===5 ? .47*ease(p,.26,.88) : step===13 ? .30 : .43}>{@render steam(141,plateView?97:91,p)}</g>
