<svelte:options namespace="svg" />

<script lang="ts">
  import { butter, garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { chips, columns, rows, layers, localX, localY, sprinkle, cursor, coating, vessel, surface, potatoRound, flake } from './PotatoCasseroleDish.svelte';

  let {step, progress:p}: {step:number; progress:number} = $props();
  const id = $props.id();
  const salt = Array.from({length:22},(_,i)=>i);
  const cx = 157, cy = 129, sx = 1.09;
  const load = $derived(part(p,.045,.93)*2);
  const layer = $derived(Math.min(1,Math.floor(load)));
  const f = $derived(load-layer);
  const batch = $derived(Math.min(4,Math.floor(part(f,0,.70)*5)));
  const trip = $derived(part(f,0,.70)*5-batch);
  const tx = (col:number,row:number,l:number) => cx+sx*localX(l,col,row);
  const ty = (col:number,row:number,l:number) => cy+localY(l,col,row);
  const gx = (col:number) => 77+(col-2)*10.3;
  const gy = (l:number,row:number) => 66+(l-1)*3.1+row*2.7;
  const xSalt = (time:number) => mix(-77,77,part(time,.08,.82));
</script>

<defs><clipPath id="{id}-inside"><ellipse rx="94" ry="31.5" /></clipPath></defs>

{#snippet base(buttered=1, rubbed=1)}
  {@render vessel()}
  <g clip-path="url(#{id}-inside)">
    <g opacity=".8">{@render coating(buttered,false)}</g>
    {@render coating(rubbed,true)}
  </g>
{/snippet}

{#if step===7 || step===8}
  {@const garlic = step===8}
  {@const action = part(p,.19,.84)}
  {@const pos = cursor(action)}
  {@const approach = ease(p,.04,.19)}
  {@const exit = ease(p,.84,.99)}
  {@const x = cx+sx*pos.x}
  {@const y = cy+pos.y}
  <g transform="translate({cx} {cy}) scale({sx} 1)">
    {@render base(garlic ? 1 : action,garlic ? action : 0)}
  </g>
  {#if garlic}
    {#if exit<1}<g transform="translate({x+32*exit} {y-5-42*(1-approach)-30*exit}) rotate({-14+.09*pos.x}) scale(.89)" opacity={1-exit}>
      {@render spoon()}
      {#if action<1}<g transform="translate(-3 1) scale({.94*(1-action)})">{@render garlicMash()}</g>{/if}
    </g>{/if}
  {:else}
    {#if action<1}<g transform="translate({x} {y-2}) scale({.86*(1-action)})">{@render butter()}</g>{/if}
    {#if exit<1}<g transform="translate({x+37*exit} {y-5-39*(1-approach)-29*exit}) rotate({14+.13*pos.x}) scale(.94)" opacity={1-exit}>
      {@render brushHead()}
    </g>{/if}
  {/if}
{:else if step===9}
  {@const seasoning = part(f,.70,1)}
  {@const retreat = ease(p,.9,.99)}
  <g transform="translate({78-10*retreat} {68-12*retreat}) scale(.68 .66)" opacity={1-retreat}>{@render plate()}</g>
  <g transform="translate({cx} {cy}) scale({sx} 1)">{@render base()}</g>
  {#each layers as l (l)}
    {#each columns as colX,col (colX)}
      {@const age = (load-l)*5/.70-col}
      {@const move = ease(age,.09,.65)}
      {@const fan = ease(age,.38,.77)}
      {#if l===layer && col===batch && f<.70 && p<.93}
        {@const returnTrip = ease(trip,.70,1)}
        {@const nextCol = Math.min(4,col+1)}
        <g transform="translate({mix(mix(gx(col),cx+sx*colX,move),gx(nextCol),returnTrip)} {mix(mix(gy(l,0)+5,cy+4,move)-27*Math.sin(move*Math.PI),gy(l,0)+5,returnTrip)-13*Math.sin(returnTrip*Math.PI)}) rotate({-8-7*move+25*returnTrip}) scale(.80)" opacity={ease(p,0,.04)*(1-(col===4 ? returnTrip : 0))}>
          {@render spatula()}
        </g>
      {/if}
      {#each rows as row (row)}
        {@const x = mix(gx(col),cx+sx*colX,move)+(tx(col,row,l)-cx-sx*colX)*fan}
        {@const y = mix(gy(l,row),cy,move)+(ty(col,row,l)-cy)*fan-27*Math.sin(move*Math.PI)}
        <g transform="translate({x} {y}) rotate({mix(-9+col*2,(col+row)*2,fan)}) scale({mix(.78,1.09*sx,move)} {mix(.79,.99,move)})">{@render potatoRound()}</g>
      {/each}
    {/each}
    {#each salt as i (i)}
      {@const pos = sprinkle(i,l)}
      {@const start = .08+.74*i/21}
      {@const t = part(load-l,.70,1)}
      {@const fall = part(t,start,start+.13)}
      {#if fall>0}<circle cx={cx+sx*pos.x} cy={mix(73,cy+pos.y,fall*fall)} r={1.6-.38*fall} fill="#fffdf3" stroke="#af9465" stroke-width=".58" />{/if}
    {/each}
  {/each}
  {#if seasoning>0 && seasoning<1}
    <g transform="translate(0 9)" opacity={ease(seasoning,0,.10)-ease(seasoning,.87,1)}>{@render shaker(cx+sx*xSalt(seasoning),false,seasoning)}</g>
  {/if}
{:else if step===11}
  {@const carry = ease(p,.01,.17)}
  {@const tip = ease(p,.11,.24)-ease(p,.76,.88)}
  {@const sweep = ease(p,.22,.74)}
  {@const lipX = mix(77,226,sweep)}
  {@const lipY = 69-9*(1-carry)-14*ease(p,.87,1)}
  {@const fill = part(p,.23,.77)}
  {@const poolLeft = -75.3-25*Math.min(1,fill*5)}
  {@const poolWidth = Math.max(0,(lipX-2-cx)/sx+34*fill-poolLeft)}
  {@const poolHeight = 72*Math.min(1,fill*4.5)}
  {@const head = part(p,.19,.24)}
  {@const tail = part(p,.75,.80)}
  <defs>
    <clipPath id="{id}-spread"><rect x={poolLeft} y={-poolHeight/2} width={poolWidth} height={poolHeight} rx={Math.min(16,poolWidth/2)} /></clipPath>
  </defs>
  <g transform="translate({cx} {cy}) scale({sx} 1)">
    {@render base()}{@render surface(0)}
    {#if fill>0}<g clip-path="url(#{id}-spread)">{@render surface(Math.min(1,fill*8.5))}</g>{/if}
  </g>
  {#if head>tail}
    <path d="M{lipX} {lipY} Q{lipX-4} {lipY+18} {lipX-2} {cy-1}" stroke="#d5c3a2" fill="none" stroke-width="7.6" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} />
    <path d="M{lipX} {lipY} Q{lipX-4} {lipY+18} {lipX-2} {cy-1}" stroke="#fff0cb" fill="none" stroke-width="5.1" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} />
    {#if head===1 && tail<1}<ellipse cx={lipX-2} cy={cy-1} rx={4.5+2*Math.sin(p*70)} ry="2.2" fill="#fff2cd" stroke="none" />{/if}
  {/if}
  <g transform="translate({lipX-9*ease(p,.83,1)} {lipY}) rotate({-46*tip}) scale(.64) translate(68 0)" opacity={1-ease(p,.88,1)}>
    {@render bowl()}
    {#if fill<1}
      <ellipse cx={-17*fill} cy={1+3*fill} rx={62*(1-fill)} ry={13*(1-fill)} fill="#f7ead0" stroke="#d4c09c" stroke-width="1" />
      {#each [-25,3,17] as dx (dx)}<circle cx={dx*(1-fill)-17*fill} cy={2+(dx%3)} r={1.1*(1-fill)} fill="#8e795b" stroke="none" />{/each}
    {/if}
  </g>
{:else if step===12}
  {@const toss = part(p,.11,.86)}
  {@const travel = -75+154*toss}
  {@const exit = ease(p,.85,1)}
  <g transform="translate({cx} {cy}) scale({sx} 1)">{@render base()}{@render surface(1)}</g>
  <g transform="translate({cx+sx*travel-12+46*exit} {71-30*exit}) rotate({8*ease(p,.03,.13)}) scale(.76)" opacity={1-exit}>{@render spoon()}</g>
  {#each chips as chip,i (chip)}
    {@const at = .9*(chip.x+75)/153}
    {@const fall = ease(toss,at,at+.08)}
    <g transform="translate({mix(cx+sx*travel-12+(i%4-1.5)*2.1,cx+sx*chip.x,fall)} {mix(69-(i%3)*1.2,cy+chip.y-1,fall*fall)}) rotate({mix(i*11,chip.a,fall)}) scale({mix(.72,1,fall)})">{@render flake(i)}</g>
  {/each}
{/if}
