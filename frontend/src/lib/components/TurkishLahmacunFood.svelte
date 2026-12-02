<svelte:options namespace="svg" />
<script module lang="ts">
  import { mince } from './CabbageRollFood.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { scallion } from './SichuanEggplantFood.svelte';
  import { crescent } from './TunaNicoiseFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  export { veg, beef, garnishBit, flatbread, bakingTray, ball };
  export const rounds=[[111,96],[207,96],[109,137],[209,137]];
  export const garnishSites=sites(10), crumbs=sites(39);
  export const mealDust=Array.from({length:94},(_,i)=>({x:64+(i%14)*14+(i%3)*1.8-4*Math.floor(i/48),y:79+Math.floor(i/14)*12+(i*7%5),i})).sort((a,b)=>a.x-b.x);
  const islands=sites(30);
  const edge='M-47 -1C-47 -9 -32 -16 -18 -18Q-1 -23 15 -18C33 -18 45 -11 48 -3Q51 5 39 11Q28 19 10 18Q-7 22 -21 17Q-36 17 -44 9Q-49 5 -47 -1Z';
  const coat='M-43 0Q-43 -6 -37 -7Q-32 -13 -24 -12Q-15 -18 -9 -15Q2 -19 9 -15Q17 -17 22 -13Q32 -14 36 -9Q44 -9 43 -3Q48 1 42 5Q41 10 29 10Q25 16 15 13Q7 17 0 14Q-11 17 -16 13Q-26 15 -29 10Q-39 11 -39 7Q-45 5 -43 0Z';
</script>

{#snippet ball()}
  <path d="M-16 2Q-17 -7 -10 -12Q-3 -18 7 -14Q17 -11 18 0Q20 9 10 12Q-3 16 -13 10Q-17 8 -16 2Z" fill="#eedbb3" stroke="#ad906b"/>
  <path d="M-11 -5Q-6 -12 2 -11 M6 9q6 0 8 -5" stroke="#fff0cf" stroke-width="1.7" fill="none"/>
{/snippet}
{#snippet veg(kind:number,i:number)}
  {#if kind===0}<path d="M-4 -1l2 -3 5 .4 1.6 3.2 -2.2 2.8 -4.5 .5Z" fill={i%2?'#e78259':'#eb9a72'} stroke="#b6644b" stroke-width="1"/>
  {:else if kind===1}<path d="M-3.1 -2.2l5.5 -.4 .9 3.9 -5.9 .8Z" fill="#82a65b" stroke="#4f7844" stroke-width=".9"/>
  {:else if kind===2}<g transform="scale(.60 .80)">{@render scallion(i)}</g>
  {:else}<g transform="scale(.68)">{@render chopped()}</g>{/if}
{/snippet}
{#snippet beef(turn=0)}
  <path d="M-53 2Q-58 -5 -45 -8Q-43 -15 -25 -13Q-20 -19 -7 -15Q1 -20 11 -15Q24 -18 31 -10Q45 -10 46 -5Q59 -1 51 5Q40 13 27 9Q19 16 4 12Q-8 17 -20 10Q-40 14 -44 7Z" fill="#ce8073" stroke="#a66558"/>
  {#each crumbs as s (s.i)}
    <g transform="translate({49*s.x+3*Math.sin(turn)*s.y} {-1+12*s.y-2*(1-s.x*s.x)}) rotate({s.angle+12*Math.sin(turn)}) scale(.79 .67)">{@render mince(0)}</g>
  {/each}
{/snippet}
{#snippet garnishBit(i:number)}
  {#if i%3===0}<g transform="scale(.49 .44)">{@render crescent()}</g>
  {:else}<path d="M-5 0l1 -2 1.6 .1 .4 -2.1 2.2 1.1 .9 -1 2.3 1.9 -.4 1.7 -2.5 1 -.1 2 -1.9 -.5 -1.6 1 -1.3 -2Z" fill={i%2?'#5c954c':'#76a453'} stroke="#477a3f" stroke-width=".7"/>{/if}
{/snippet}
{#snippet flatbread(spread:number,baked=0,garnish=0,shine=0)}
  <path d={edge} fill={`hsl(${41-7*baked} 62% ${84-19*baked}%)`} stroke={`hsl(${34-10*baked} 42% ${60-22*baked}%)`} stroke-width={1.6+baked*.6}/>
  <path d="M-38 -8q6 -5 13 -5m42 29q9 -1 15 -5M-26 12l5 2" fill="none" stroke={baked?'#bc7f43':'#f9ebce'} stroke-width="1.8"/>
  {#if spread>0}<g transform="scale({Math.sqrt(spread)} {Math.sqrt(spread)})">
    <path d={coat} fill={`hsl(${10+7*baked} 48% ${63-21*baked}%)`} stroke={`hsl(18 43% ${49-19*baked}%)`} stroke-width="1.25"/>
    {#each islands as s (s.i)}<g transform="translate({39*s.x} {13*s.y}) rotate({s.angle}) scale(.53 .51)">
      {#if s.i%3!==1}{@render mince(baked)}{:else}{@render veg(s.i%4,s.i)}{/if}
    </g>{/each}
  </g>{/if}
  {#if baked>0}<g opacity={baked} fill="#82472d" stroke="none"><ellipse cx="-35" cy="10" rx="3.2" ry="1.2"/><ellipse cx="25" cy="-13.6" rx="2.3" ry="1"/><path d="M-18 -16l5 -1.6 2 .8 -6 2Z M30 12l5 -2 2 .5 -4 2Z"/></g>{/if}
  {#each garnishSites as s (s.i)}{#if garnish>(s.i+.5)/10}<g transform="translate({35*s.x} {11*s.y}) rotate({s.angle})">{@render garnishBit(s.i)}</g>{/if}{/each}
  {#if shine>0}<g opacity={shine} fill="#f5cb86" stroke="none"><ellipse cx="-5.8" cy="1.5" rx="2.2" ry=".8"/><ellipse cx="4" cy="-1.6" rx="1.65" ry=".83"/></g>{/if}
{/snippet}
{#snippet bakingTray(dust=1)}
  <g transform="translate(0 -35) scale(1 1.38)">{@render tray()}</g>
  {#each mealDust as s (s.i)}{@const land=ease(dust,(s.x-60)/225,(s.x-58)/225+.06)}
    {#if land>0}<ellipse cx={s.x} cy={s.y} rx={1.4*land} ry={.85*land} fill={s.i%3?'#dfbd72':'#f5d992'} stroke="#ac8c55" stroke-width=".4"/>{/if}
  {/each}
{/snippet}
