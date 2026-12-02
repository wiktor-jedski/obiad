<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { sesame, chilli } from './SesameCucumberSaladFood.svelte';
  import { ring } from './PotatoSaladFood.svelte';
  import { zest } from './ChilliPrawnLinguineFood.svelte';
  import { ease, mix } from './ZucchiniKitchen.svelte';
  export { loin, slice, dressing, saladBit, mound, aromatics };
  export const spiceSites=sites(28), seedSites=sites(40);
  export const greens=sites(121).map(s=>({...s,kind:[0,1,0,2,0,1,3,4,0,5,6,2,7,0,8][s.i%15]}));
  export const cuts=Array.from({length:14},(_,i)=>i);
  export const cutSize=(i:number)=>.57+.43*Math.sin(Math.PI*(i+1)/15)**.6;
  export const lined=(i:number)=>({x:67+(i%7)*30,y:127+Math.floor(i/7)*27});
  export const inBowl=(i:number)=>({x:(i%7-3)*14+2*(i%2),y:-9+Math.floor(i/7)*12-1.6*Math.cos(i)});
  export const onPlatter=(i:number)=>({x:-61+(i%7)*20+(i>=7?5:0),y:-15+(i>=7?14:0)+2.5*Math.sin(i*.65)});
</script>

{#snippet loin(brown:number,oil=0,reverse=false)}
  <path d="M-79 4Q-72 -2 -66 -6Q-47 -19 -19 -20Q9 -23 38 -18Q66 -17 75 -7Q84 5 71 14Q56 24 28 20Q2 18 -25 17Q-51 15 -66 12Q-79 10 -79 4Z" fill={`rgb(${mix(217,157,brown)} ${mix(138,86,brown)} ${mix(130,53,brown)})`} stroke={brown>.5?'#76472f':'#a1645a'} stroke-width="2"/>
  <g transform="scale(1 {reverse?-1:1})"><path d="M-65 4Q-44 -9 -14 -12Q11 -15 34 -10 M-48 8Q-28 -2 -3 -3Q26 -7 52 -3 M-7 11Q29 2 65 6" fill="none" stroke={brown>.5?'#c0885d':'#edb6aa'} stroke-width="2"/>
    <g opacity={brown} fill="none" stroke="#714328" stroke-width="3.5"><path d="m-57 2 7 8m5 -18 13 19m2 -24 15 22m4 -24 13 22m5 -24 14 23m5 -23 12 23m8 -19 10 16"/></g>
    <path d="M-49 -1Q-33 -10 -12 -10m16 0q20 -4 33 0m-8 14 18 -1" fill="none" stroke="#f6d29c" stroke-width="2.6" opacity={oil*.88}/>
  </g>
{/snippet}
{#snippet slice(i:number, coat=0)}
  <g transform="scale({cutSize(i)})" stroke-width="1.05">
    <path d="M-12 -4Q-2 -10 9 -7Q17 -4 17 2Q16 9 4 11Q-8 13 -15 7Q-21 1 -12 -4Z" fill="#9d6444" stroke="#75492f"/>
    <path d="M-14 -4Q-5 -11 9 -8Q16 -6 16 -1Q17 5 6 8Q-6 11 -14 5Q-19 1 -14 -4Z" fill={coat>.4?'#dca789':'#ecc5ac'} stroke="#b48063"/>
    <path d="M-9 -3Q-2 -7 6 -5 M-11 0Q-4 -3 2 -2 M1 3q4 -3 9 -2" fill="none" stroke="#f5d6bd" stroke-width="1.2"/>
    {#if coat>0}<g opacity={coat}><path d="M-14 3Q-7 9 2 7Q12 6 15 0" fill="none" stroke="#ab7138" stroke-width="1.9"/><g transform="translate(1 -3) scale(.58)">{@render sesame(i)}</g><g transform="translate(8 1) rotate(-35) scale(.52)">{@render sesame(i+1)}</g></g>{/if}
  </g>
{/snippet}
{#snippet aromatics(stem:boolean,i:number)}
  {#if stem}<path d="m-3 -1.7 5.3 -.5 .5 2.8 -5.3 .8Z" fill="#8dab59" stroke="#6b8446" stroke-width=".6"/>{:else}<g transform="scale(1.35)">{@render chilli(i)}</g>{/if}
{/snippet}
{#snippet dressing(amount:number,seeded=1,spin=0,dark=1)}
  {#if amount>0}<g transform="scale({Math.sqrt(amount)})">
    <ellipse rx="63" ry="13.7" fill={`rgb(${mix(181,144,dark)} ${mix(151,94,dark)} ${mix(85,50,dark)})`} stroke="#a47b49" stroke-width="1"/>
    <path d="M-51 -3q13 -5 26 -4m49 16q17 -1 23 -4" stroke="#e1bc7d" fill="none" stroke-width="1.6"/>
    {#each seedSites as s (s.i)}{#if s.i<seeded*seedSites.length}
      <g transform="translate({54*(s.x*Math.cos(spin)-s.y*Math.sin(spin))} {10*(s.x*Math.sin(spin)+s.y*Math.cos(spin))}) rotate({s.angle+spin*45}) scale(.78)">{@render sesame(s.i)}</g>
    {/if}{/each}
  </g>{/if}
{/snippet}
{#snippet saladBit(kind:number,i:number)}
  {#if kind===0}<path d="M-15 1q8 -5 15 -2t16 -1q-8 6 -17 3Q-9 -1 -15 3Z" fill={i%3?'#e1e9b5':'#b8cc92'} stroke="#93ab71" stroke-width=".82"/>
  {:else if kind===1 || kind===2}<path d="m-13 -.4 25 -2 1.8 2.8 -25 2.1Z" fill={kind===1?'#e0eeb8':'#c3d795'} stroke={kind===1?'#658c53':'#8fa96a'} stroke-width=".85"/><path d="m-11 .2 22 -1.7" stroke={kind===1?'#85a763':'#deebaf'} stroke-width=".85"/>
  {:else if kind===3}<g transform="scale(.7)">{@render ring(i)}</g>
  {:else if kind===4}<ellipse rx="4.9" ry="2.8" fill="#f1e5b3" stroke="#b1ac71" stroke-width="1.1"/><ellipse rx="2.5" ry="1.2" fill="none" stroke="#c5b88a" stroke-width=".8"/>
  {:else if kind===5}{@render aromatics(false,i)}
  {:else if kind===6 || kind===7}<path d={kind===6?'M-5 0l1-3 3 1 2-2 2 3 -2 3 -4 1Z':'M-6 0l3-3 3 1 2-2 3 1-3 5-4 1Z'} fill={kind===6?'#5e8b44':'#44855b'} stroke="#42643b" stroke-width=".8"/>
  {:else}{@render zest(i)}{/if}
{/snippet}
{#snippet mound(turn:number,lift:number,gloss:number)}
  {#each greens as s (s.i)}
    {@const dx=s.x*Math.cos(turn)-s.y*Math.sin(turn)}
    {@const dy=s.x*Math.sin(turn)+s.y*Math.cos(turn)}
    {@const jump=lift*(.28+.72*(1+Math.sin(2.4*s.i+turn))*.5)}
    <g transform="translate({dx*(78+7*jump)} {dy*18-11*(1-Math.abs(dx))-33*jump}) rotate({s.angle+turn*9+jump*33})">
      {@render saladBit(s.kind,s.i)}
      {#if gloss>0 && s.i%7===0}<g opacity={ease(gloss,0,1)} transform="translate(3 1) scale(.67)">{@render sesame(s.i)}</g>{/if}
    </g>
  {/each}
{/snippet}
