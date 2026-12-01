<svelte:options namespace="svg" />
<script module lang="ts">
  import { drumstick } from './BakedChickenDrumsticksWithPotatoesFood.svelte';
  import { foil } from './CheeseBurekFood.svelte';
  import { metalTray } from './WarmRoastAsparagusSaladFood.svelte';
  import { bowl, part } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  export { leg, sauce, dippingBowl, linedTray, sheet, glaze };
  export const legs = Array.from({length:8},(_,i) => {
    const col=i%4, row=Math.floor(i/4);
    return {i,x:74+57*col,y:94+38*row,a:-12+(i%3)*3,
      bx:98+41*col+2*row,by:74+20*row,ba:-15+(i%3)*6};
  });
  export const slashStarts = [-28,-9];
  const flesh='M-39 6 C-43 -4 -37 -15 -25 -19 C-15 -24 -2 -22 6 -17 C14 -12 23 -10 32 -13 L36 -4 C26 2 17 1 11 8 C4 14 -1 22 -15 23 C-26 24 -35 18 -39 6Z';
  const flecks=sites(31);
</script>

{#snippet sauce(rx:number,ry:number)}
  <ellipse {rx} {ry} fill="#ab4327" stroke="#903b23" stroke-width="1"/>
  <path d="M{-rx*.85} 0 q{rx*.14} {-ry*.74} {rx*.39} {-ry*.64} m{rx*.77} {ry*1.17} q{rx*.22} {-ry*.08} {rx*.32} {-ry*.42}" fill="none" stroke="#f09949" stroke-width="1.7"/>
  {#each flecks as f (f.i)}<path d="M-1.6 .5q1-1.7 3-.8" transform="translate({f.x*rx*.91} {f.y*ry*.84}) rotate({f.angle})" fill="none" stroke={['#f5be64','#8e3823','#db772f'][f.i%3]} stroke-width="1.55"/>{/each}
{/snippet}
{#snippet dippingBowl(amount=1)}
  <g transform="translate(160 85) scale(1.7 1.94)">{@render bowl()}
    {#if amount>0}<g transform="scale({Math.sqrt(amount)})">{@render sauce(61,14)}</g>{/if}
  </g>
{/snippet}
{#snippet sheet()}
  <g transform="translate(10 35) scale(.94 .69)">{@render foil()}</g>
{/snippet}
{#snippet linedTray()}{@render metalTray()}{@render sheet()}{/snippet}

{#snippet glaze(amount:number,roast:number)}
  {#if amount>0}<g opacity={amount}>
    <path d="M-34 -8q6-10 15-8q8 2 15-.2q9-2 17 4q-3 6-14 8q-8 1-13 8q-5 5-9 2q-3-3 0-7q1-4-3-3q-7 4-8-4Z" fill={roast>.65?'#93421e':'#ac4027'} stroke="#994126" stroke-width="1.2"/>
    <path d="M-27 -12q3-2 7-2m10 3q4 .7 7-1" fill="none" stroke={roast>.65?'#e4a453':'#ffb255'} stroke-width="2.4"/>
  </g>{/if}
{/snippet}
{#snippet leg(id:string,cut=0,coat=0,extra=0,roast=0,turned=false)}
  {@render drumstick(id,0,roast,turned)}
  {#if coat>0}<g opacity={coat}>
    <path d={flesh} fill="#d96338" fill-opacity={.47-.28*roast} stroke="#995735" stroke-width="1.2"/>
    <path d="M-34 -4q3-10 13-12m5-.5q6-1 10 1 M-3 12q5-7 12-9" fill="none" stroke={roast>.6?'#ebaf69':'#ffc398'} stroke-width="2.3"/>
    {#each flecks.slice(0,14) as f (f.i)}<ellipse cx={-14+21*f.x} cy={15*f.y} rx={f.i%3?1.5:2} ry=".9" fill={f.i%3?'#a84424':'#f3c079'} stroke="none"/>{/each}
  </g>{/if}
  {@render glaze(extra,roast)}
  {#if roast>0}
    <g opacity={roast} fill="#743d26" stroke="none">
      <path d="M-39 3q2 13 12 16l6 1-5-4-7-3ZM-12 21q9-2 16-9l-3 6q-6 5-13 3ZM3-16l12 5 8 .5q-9 3-20-5.5Z"/>
      <path d="m-31-8 3-3 4 .5-2 2.5Zm18-7 4-1 3 2-5 1ZM-19 9l4-1 2 2-4 2Z"/>
    </g>
  {/if}
  {#each slashStarts as sx,j (sx)}
    {@const open=part(cut-j)}
    {#if open>0}
      <g transform="translate({sx} -12)">
        <path d="M0 0Q{2.1*open} {12.5*open} {10*open} {23*open}Q{9*open} {11*open} 0 0Z" fill={roast>.6?'#804126':coat>.5?'#994325':'#bb7469'} stroke={roast>.6?'#884628':coat>.5?'#a74d31':'#b77a70'} stroke-width="1.15"/>
        <path d="M-.8 1Q{1.3*open} {13*open} {9*open} {23.5*open}" fill="none" stroke={roast>.6?'#e9ad72':coat>.5?'#efa668':'#f9d5bf'} stroke-width="1.65"/>
      </g>
    {/if}
  {/each}
{/snippet}
