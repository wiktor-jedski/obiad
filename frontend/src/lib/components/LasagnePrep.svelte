<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import GarlicPrep from './ChickenParmentierPrep.svelte';
  import { scissors } from './LasagneFood.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { bacon } from './ChickenGratinFood.svelte';
  import { shreds, shred } from './CarrotPancakesFood.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const columns=Array.from({length:12},(_,i)=>i);
  const rows=[-1,0,1];
  const strips=Array.from({length:9},(_,i)=>i);
  const orange=shreds.filter(s=>!s.zest);
</script>

{#snippet celery(t:number)}
  {@const slits=2*part(t,.02,.28)}
  {@const chops=11*part(t,.30,.94)}
  {@const current=Math.min(10,Math.floor(chops))}
  {@const phase=chops-current}
  {@const n=current+Number(phase>=.56)}
  <defs><g id="{id}-celery">
    <path d="M0 -7 Q22 -4 57 -8 Q83 -11 104 -12 Q111 -11 109 -4 L107 7 Q100 11 92 6 Q56 12 4 9 Q-2 7 0 -7Z" fill="#accd78" stroke="#6e8a4c" stroke-width="1.7"/>
    <path d="M3 -4Q39 0 101 -9 M4 0Q41 4 98 -4 M5 6Q30 8 95 1" stroke="#e1e9aa" stroke-width="1.6" fill="none"/>
  </g></defs>
  {#each rows as row (row)}
    {@const top=row<0?-14:row===0?-3:3}
    {@const height=row<0?11:row===0?6:11}
    {@const split=row===-1?ease(slits,.66,.85):row===1?ease(slits,1.66,1.85):0}
    <g transform="translate(0 {row*3.1*split})">
      {#each columns as c (c)}
        {@const x=-2+c*9.5}
        {@const sep=ease(chops,Math.min(c,10)+.56,Math.min(c,10)+.82)}
        {@const cy=top+height/2}
        {@const dx=(-12+12.6*(c%6)+3*row+2*Math.sin(c*2+row)-x-4.75)*sep}
        {@const dy=((c<6?-12:12)+row*8+2*Math.sin(c*3)-cy-row*3.1*split)*sep}
        <clipPath id="{id}-cell{row}-{c}"><rect {x} y={top} width="9.5" height={height}/></clipPath>
        <g transform="translate({dx} {dy}) rotate({(c*29+row*23)%71*sep-31*sep} {x+4.75} {cy})"><use href="#{id}-celery" clip-path="url(#{id}-cell{row}-{c})"/></g>
      {/each}
    </g>
  {/each}
  {#if t>0 && t<.30}
    {@const cut=Math.min(1,Math.floor(slits))}
    {@const beat=slits-cut}
    {@const travel=ease(beat,.07,.69)-ease(beat,.78,1)}
    <ChefKnife transform="translate({mix(-1,109,travel)} {(cut?3:-3)-7*Math.sin(Math.PI*part(beat,.75,1))}) rotate(9) scale(-.44 .44) translate(48 22)"/>
  {:else if t>=.30 && t<.985}
    {@const down=ease(phase,.06,.56)-ease(phase,.59,.83)}
    <g opacity={1-ease(t,.94,.985)}><ChefKnife transform="translate({-2+9.5*(current+1+ease(phase,.83,1)*Number(n<11))} {-18+34*down}) rotate(-98) scale(.40) translate(48 22)"/></g>
  {/if}
{/snippet}

{#if step===1}
  <g transform="translate(-5 -3) scale(.59)" class:knife-away={p>=.285}>
    <OnionPrep action="dice" progress={part(p,.01,.27)}/>
  </g>
  <g transform="translate(140 -3) scale(.59)">{@render board()}</g>
  <g transform="translate(189 72) scale(.9)">{@render celery(part(p,.285,.60))}</g>
  <g transform="translate(20 74) scale(.88 .61)">{@render board()}</g>
  {#each [0,1] as i (i)}
    {@const t=part(p,.61+i*.18,.79+i*.18)}
    <g transform="translate({i?125:18} 72) scale(.57)" class="just-garlic" class:knife-away={t===0}>
      <GarlicPrep step={8} progress={t}/>
    </g>
  {/each}
{:else if step===2}
  {@const rub=4*part(p,.13,.86)}
  {@const pass=Math.min(3,Math.floor(rub))}
  {@const f=rub-pass}
  {@const down=ease(f,.045,.67)}
  {@const stroke=down-ease(f,.70,1)}
  {@const length=141*(1-(pass+down)/4)}
  {@const approach=ease(p,.02,.13)}
  {@const leave=ease(p,.87,.98)}
  {@render board()}
  <g transform="translate({38*leave} {-15*leave})" opacity={1-leave}><BoxGrater/></g>
  {#if length>.01}<g transform="translate({mix(30,178-15*stroke-length*.82,approach)} {mix(104,63+53*stroke,approach)}) scale(.82)"><clipPath id="{id}-root"><rect x="-1" y="-17" width={1+length} height="34"/></clipPath><g clip-path="url(#{id}-root)">{@render carrot()}</g></g>{/if}
  {#each orange as s (s.i)}
    {@const beat=s.i/orange.length*4}
    {@const launch=Math.floor(beat)+.14+.50*(beat%1)}
    {@const fall=part(rub,launch,launch+.33)}
    {#if fall>0}<g transform="translate({mix(176-14*(beat%1),155+47*s.x,fall)} {mix(68+49*(beat%1),155+10*s.y-5*(1-Math.abs(s.x)),fall*fall)}) rotate({mix(64,s.angle,fall)}) scale(1.1)">{@render shred(s.i)}</g>{/if}
  {/each}
{:else if step===4}
  {@const time=2*part(p,.035,.94)}
  {@render board()}
  <defs><g id="{id}-rasher" transform="translate(162 0) scale(2.16 1.48)">{@render bacon(0)}</g></defs>
  {#each [106,144] as y,row (y)}
    {@const cuts=8*part(time-row)}
    {@const index=Math.min(7,Math.floor(cuts))}
    {@const f=cuts-index}
    <g transform="translate(0 {y})">
      {#each strips as i (i)}
        {@const x=93+i*15.3}
        {@const off=ease(cuts,Math.min(i,7)+.54,Math.min(i,7)+.86)}
        <clipPath id="{id}-bacon{row}-{i}"><rect {x} y="-15" width="15.3" height="30"/></clipPath>
        <g transform="translate({(i===8?4:-(8-i)*4.5)*off} {(i%2?2:-2)*off})"><use href="#{id}-rasher" clip-path="url(#{id}-bacon{row}-{i})"/></g>
      {/each}
    </g>
    {#if row===Math.min(1,Math.floor(time)) && p<.99}
      {@const close=ease(f,.04,.54)-ease(f,.59,.84)}
      <g transform="translate({93+15.3*(index+1+Number(index<7)*ease(f,.84,1))} {y-16-5*(1-close)}) scale(.94)" opacity={1-ease(p,.94,.99)}>{@render scissors(close)}</g>
    {/if}
  {/each}
{/if}
<style>
  .knife-away :global(g[stroke='#342d27']), .just-garlic > :global(path), .just-garlic > :global(ellipse) { display:none; }
</style>
