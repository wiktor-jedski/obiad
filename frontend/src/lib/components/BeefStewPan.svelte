<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import OssobucoPrep from './OssobucoPrep.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { timer } from './PadThai.svelte';
  import { part, ease, mix, spoon } from './ZucchiniKitchen.svelte';
  import { pot, paste, cupPour, skilletPour, bubbles } from './OssobucoFood.svelte';
  import { cube, meats, stew, water } from './BeefStewFood.svelte';
  let { step, progress: p }: {step: number; progress: number} = $props();
  const onions = Array.from({length:44}, (_,i)=>{const a=i*2.4,r=Math.sqrt((i+.5)/44);return [146+81*r*Math.cos(a),120+24*r*Math.sin(a)];});
  const cloves = Array.from({length:24}, (_,i)=>{const a=1+i*2.4,r=Math.sqrt((i+.5)/24);return [146+72*r*Math.cos(a),121+21*r*Math.sin(a)];});
  const crusts = [[72,116],[92,110],[132,102],[153,110],[189,107],[205,123],[117,132],[151,141],[179,132],[88,128],[110,119],[160,126]];
  const panSpots = [[57,131],[90,115],[107,135]];
  const batchOrder = [0,1,2,3,4,5,6,7,8];
  const powders = Array.from({length:32},(_,i)=>i);
</script>

{#snippet fond(loose: number)}
  {#each crusts as xy,i (xy)}
    <path d="M-5 -1 l3 -2 5 1 4 2 -4 2 -5 -.5Z" fill="#67412e" stroke="none" opacity={1-.68*loose} transform="translate({xy[0]+(i%2 ? 10 : -11)*loose} {xy[1]+4*Math.sin(i)*loose}) rotate({i*38+24*loose}) scale({1-.49*loose})" />
  {/each}
{/snippet}
{#snippet searBatches()}
  {@const t = part(p,.035,.97)*3}
  {@const k = Math.min(2,Math.floor(t))}
  {@const f = t-k}
  {@const drop = ease(f,.04,.22)}
  {@const brown = ease(f,.24,.53)}
  {@const gather = ease(f,.54,.67)}
  {@const travel = ease(f,.68,.89)}
  {@const settle = ease(f,.88,.97)}
  {@const sx = mix(83,234,travel)}
  {@const sy = mix(128,112,travel)-42*Math.sin(travel*Math.PI)}
  <g transform="translate(81 127) scale(.66) translate(-146 -120)">
    {@render burner(146,177,.9)}<Skillet />
    <ellipse cx="146" cy="120" rx="88" ry="28" fill="#b39a54" stroke="#c6ae6b" />
    <g opacity={(k+brown)/3}>{@render fond(0)}</g>
    {@render bubbles(p,146,121,73,20,drop*(1-gather)*.74)}
  </g>
  <g transform="translate(239 118) scale(.54) translate(-160 -93)">{@render pot('#806448')}
    {#each batchOrder as i (i)}{#if i<k*3}<g transform="translate({meats[i][0]} {meats[i][1]}) rotate({(i%3-1)*11}) scale(.98 .83)">{@render cube(1)}</g>{/if}{/each}
  </g>
  {#if drop<1}<g transform="translate(65 {53-18*drop}) rotate({-4+28*drop}) scale(.62 .53)" opacity={1-ease(f,.16,.22)}>{@render plate()}</g>{/if}
  {#if f>.50 && settle<1}
    <g transform="translate({sx} {sy+6-13*(1-ease(f,.50,.61))-17*settle}) rotate({-10*settle}) scale(.94)" opacity={ease(f,.50,.57)-ease(f,.94,.98)}>{@render slotted()}</g>
  {/if}
  {#each panSpots as xy,i (xy)}
    {@const dx = (i-1)*9.1}
    {@const onSpoon = sx+dx}
    {@const intoPanX = mix(51+i*13,xy[0],drop)}
    {@const intoPanY = mix(50+(i%2)*4,xy[1],drop)}
    {@const dest = meats[k*3+i]}
    {@const x = mix(mix(intoPanX,onSpoon,gather),239+.54*(dest[0]-160),settle)}
    {@const y = mix(mix(intoPanY,sy+(i%2)*3,gather),118+.54*(dest[1]-93),settle)}
    <g transform="translate({x} {y}) rotate({(i-1)*11+Math.sin(brown*Math.PI)*18}) scale({mix(.62,.54,travel)} {mix(.6,.45,travel)})">{@render cube(brown)}</g>
  {/each}
  <g transform="translate(85 108) scale(.67)">{@render steam(p,drop*(1-gather)*brown)}</g>
{/snippet}

{#snippet onion(wilt: number, red: number)}
  <path d="M-5 -2 l5 -2 5 2 -.5 5 -5 1 -4.5 -2Z" fill="#f4e3b2" stroke="#a5956d" stroke-width=".85" />
  <path d="M-5 -2 l5 -2 5 2 -.5 5 -5 1 -4.5 -2Z" fill="#c7ab6c" opacity={wilt*.76} stroke="none" />
  <path d="M-3 -1 l4 1 3 -1" fill="none" stroke="#f9ebbf" stroke-width="1" />
  {#if red>0}<path d="M-5 -2 l5 -2 5 2 -.5 5 -5 1 -4.5 -2Z" fill="#b2512c" stroke="none" opacity={red*.75} />{/if}
{/snippet}

{#snippet panCooking()}
  {@const addingOnions = step===10}
  {@const addingGarlic = step===11}
  {@const addingPaste = step===12}
  {@const addingSpice = step===13}
  {@const deglaze = step===14}
  {@const stirred = ease(p,addingSpice ? .42 : .35,.9)}
  {@const motion = part(p,addingSpice ? .4 : .34,.92)*Math.PI*(addingSpice ? 6 : 4)}
  {@const red = step<12 ? 0 : addingPaste ? stirred : 1}
  {@const paprika = addingSpice ? ease(p,.37,.87) : deglaze ? 1 : 0}
  {@const poured = deglaze ? ease(p,.105,.385) : 0}
  {@const loosen = deglaze ? stirred : 0}
  {@render burner(146,177,addingSpice ? .65 : .85)}<Skillet />
  <ellipse cx="146" cy="120" rx="88" ry="28" fill="#b09959" stroke="#c7ac65" />
  <ellipse cx="146" cy="120" rx="88" ry="28" fill="#bc6339" stroke="none" opacity={red} />
  <ellipse cx="146" cy="120" rx="89" ry="29" fill="#ac532f" stroke="none" opacity={paprika*.85} />
  {#if deglaze}<ellipse cx="146" cy="120" rx={91*Math.sqrt(poured)} ry={29*Math.sqrt(poured)} fill="#bd885a" stroke="none" /><ellipse cx="146" cy="120" rx="91" ry="29" fill="#ad6b43" opacity={loosen} stroke="none" />{/if}
  {@render fond(loosen)}
  {#if addingOnions && p<.44}
    {@const empty = ease(p,.27,.42)}
    <g transform="translate({104-42*empty} {55-40*empty}) rotate({18*ease(p,.04,.22)}) scale(.72 .64)" opacity={1-empty}>{@render plate()}</g>
  {/if}
  {#if addingGarlic && p<.4}
    <ChefKnife transform={`translate(${138-77*ease(p,.28,.40)} ${73-63*ease(p,.28,.4)}) rotate(${-5-17*ease(p,.05,.22)}) scale(.76)`} />
  {/if}
  {#each onions as xy,i (xy)}
    {@const fall = addingOnions ? ease(p,.05+.004*i,.18+.004*i) : 1}
    {@const wilt = addingOnions ? stirred : 1}
    {@const x = mix(104+(i*19%58-29),xy[0],fall)+Math.sin(motion)*6*Math.cos(i)}
    {@const y = mix(53+(i*7%10-5),xy[1],fall)+Math.sin(motion)*2*Math.sin(i)}
    <g transform="translate({x} {y}) rotate({i*41+fall*14}) scale({1-.12*wilt} {.97-.22*wilt})" opacity={1-.15*wilt-.22*poured}>{@render onion(wilt,red)}</g>
  {/each}
  {#if step>=11}{#each cloves as xy,i (xy)}
    {@const drop = addingGarlic ? ease(p,.056+.005*i,.19+.005*i) : 1}
    <path d="M-2.7 -1.3 l3.6 -1.2 1.7 2.7 -3.1 1.4Z" fill={red>.5 ? '#d49153' : '#f6e5b3'} stroke="#b0986e" stroke-width=".75" transform="translate({mix(126+i*13%25,xy[0],drop)+3*Math.sin(motion)*Math.cos(i)} {mix(58+i*7%6,xy[1],drop)+1.4*Math.sin(motion)*Math.sin(i)}) rotate({i*31})" />
  {/each}{/if}
  {#if addingPaste}
    {@const drop = ease(p,.13,.31)}
    {@const leave = ease(p,.23,.38)}
    {#if leave<1}<g transform="translate({153+24*leave} {65-70*leave}) rotate({41*ease(p,.05,.22)}) scale(.91)">{@render spoon()}</g>{/if}
    {#if stirred<1}<g transform="translate({150+18*stirred*Math.sin(motion)} {mix(62,119,drop)}) scale({.73+1.6*stirred} {.72-.33*stirred})" opacity={1-stirred}>{@render paste()}</g>{/if}
  {/if}
  {#if addingSpice}
    {#each [0,1] as dose (dose)}
      {@const t = part(p,dose*.18,.22+dose*.18)}
      {@const amount = dose ? .55 : 1}
      {#if (dose===0 || p>=.18) && t<1}
        <g transform="translate({138+26*dose} {65-25*ease(t,.78,1)}) rotate({52*ease(t,.07,.45)}) scale(.77)" opacity={1-ease(t,.76,1)}>
          {@render spoon()}<path d="M-13 1 Q-12 -4 -6 -5 Q-2 -10 3 -8 Q8 -8 12 -5 Q9 0 -7 3Z" fill="#b94125" stroke="#8f3c23" stroke-width="1" transform="scale({amount*(1-ease(t,.17,.73))})" />
        </g>
      {/if}
      {#each powders as i (i)}
        {@const fall = ease(t,.18+i*.008,.48+i*.009)}
        {#if fall>0}<ellipse cx={mix(138+dose*26,139+dose*19+i*17%28-14,fall)+stirred*Math.sin(i)*42} cy={mix(65,118+i*7%14-7,fall)+stirred*Math.cos(i)*8} rx={2.2*amount} ry={1.35*amount} fill="#b84527" stroke="none" opacity={1-.57*stirred} />{/if}
      {/each}
    {/each}
  {/if}
  {#if deglaze && p<.47}
    {@const t = part(p,0,.46)}
    <g opacity={1-ease(p,.4,.47)}>{@render cupPour(t,108,66,119,120,water)}<g transform="translate(123 48) scale(.7)">{@render steam(t,.8*(1-poured))}</g></g>
  {/if}
  {@render bubbles(p,146,120,78,23,step>=14 ? .72*poured : .52)}
  {#if p>.3 && p<.98}
    {@const scrapeX = deglaze ? mix(80,210, .5-.5*Math.cos(motion)) : 147+52*Math.sin(motion)}
    <g opacity={ease(p,.3,.39)-ease(p,.9,.98)}><WoodenSpoon x={scrapeX} y={119+11*Math.cos(motion)} angle={31+13*Math.cos(motion)} /></g>
  {/if}
  <g transform="translate(150 92) scale(.83)">{@render steam(p,deglaze ? poured : .5)}</g>
  {#if step>=11 && step<=13}<g transform="translate(2 2) scale(.85)">{@render timer(addingGarlic ? '30 s' : addingPaste ? '1 min' : '10–15 s',stirred)}</g>{/if}
{/snippet}

{#snippet transferSauce()}
  {@const t = part(p,0,.95)}
  {@const amount = ease(t,.29,.80)}
  {@const tip = ease(t,.04,.3)-ease(t,.84,1)}
  {@render stew(.37*amount,.08,0)}
  <g opacity={1-ease(p,.84,.99)}>
    {@render skilletPour(t,118,57,131,94,'#b4764e')}
    <g transform="translate(118 57) rotate({-38*tip}) scale(.47) translate(-44 -118)">
      {#each onions as xy,i (xy)}
        {@const slide = ease(t,.1,.3+i*.008)}
        {#if slide<1}<g transform="translate({mix(xy[0],45,slide)} {mix(xy[1],118,slide)}) rotate({i*41}) scale(.85 .65)">{@render onion(1,1)}</g>{/if}
      {/each}
    </g>
    {#each [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15] as i (i)}
      {@const f = part(t,.30+i*.019,.40+i*.019)}
      {#if f>0 && f<1}<path d="M-2 -1 l3 -.5 1 2 -3 .7Z" transform="translate({mix(118,131,f)+2*Math.sin(i)} {mix(58,94,f*f)})" fill="#da9f64" stroke="none" />{/if}
    {/each}
  </g>
  <g transform="translate(137 80)">{@render steam(p,amount*.65)}</g>
{/snippet}

{#if step===8}<OssobucoPrep step={7} progress={p} />
{:else if step===9}{@render searBatches()}
{:else if step>=10 && step<=14}{@render panCooking()}
{:else if step===15}{@render transferSauce()}
{/if}
