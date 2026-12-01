<svelte:options namespace="svg" />

<script module lang="ts">
  import { tray } from './FalafelPitaFood.svelte';
  import { ease, mix, bowl } from './ZucchiniKitchen.svelte';
  import { mince } from './CabbageRollFood.svelte';
  import { scallion } from './SichuanEggplantFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  export { portion, spoonful, round, closed, tin, eggBowl, excess, wetRim };
  export const places = Array.from({length:10}, (_,i) => ({i, x:77+i%5*40, y:i<5?99:129}));
  export const stamps = Array.from({length:9}, (_,i) => {
    const a = Math.PI*(i+.54)/9.08;
    return {x:-60*Math.cos(a), y:-39*Math.sin(a), angle:Math.atan2(-.73*Math.cos(a), Math.sin(a))*180/Math.PI};
  });
  export const pastryColor = '#eaca79';
  export const roundLine = 'M-65 0 A65 43 0 0 1 65 0 A65 43 0 0 1 -65 0Z';
  export const edge = 'M-62 0 A62 40 0 0 1 62 0';
  const crust = 'M-65 0 C-61 -24 -34 -44 -1 -44 C31 -46 61 -26 65 0 Q38 9 3 6 Q-37 10 -65 0Z';
  const crumbs = sites(11);
  const freckles = sites(21);
</script>

{#snippet portion()}
  <path d="M-15 3 Q-17 -3 -12 -9 Q-7 -15 3 -13 Q13 -13 16 -4 Q20 3 12 7 Q-4 12 -15 3Z" fill={pastryColor} stroke="#aa8248" stroke-width="1.55"/>
  <path d="M-10 -5 q7 -6 15 -5 m3 14 5 -2" fill="none" stroke="#fae4a0" stroke-width="1.8"/>
{/snippet}

{#snippet spoonful()}
  <path d="M-18 2 Q-19 -5 -12 -6 Q-10 -11 -4 -9 Q2 -14 7 -10 Q13 -11 14 -6 Q21 -4 18 2 Q16 8 6 8 Q-9 10 -18 2Z" fill="#865039" stroke="#6e4733" stroke-width="1.2"/>
  {#each crumbs as s (s.i)}
    <g transform="translate({14*s.x} {6.2*s.y-1}) rotate({s.angle}) scale(.50)">{@render mince(1)}</g>
    {#if s.i%3===0}<g transform="translate({12*s.x} {4*s.y-1}) rotate({s.angle}) scale(.37)">{@render scallion(s.i,1)}</g>{/if}
  {/each}
{/snippet}

{#snippet wetRim(amount:number)}
  {#if amount>0}<path d="M-61 0 A61 39 0 0 1 61 0 A61 39 0 0 1 -61 0" pathLength="1" stroke-dasharray="{amount} 2" fill="none" stroke="#f9f2cf" stroke-width="3.4" opacity=".91"/>{/if}
{/snippet}

{#snippet round(load:number,wet=0,fold=0)}
  {@const y=43*Math.cos(fold*Math.PI)-9*Math.sin(fold*Math.PI)}
  <path d={fold===0?roundLine:'M-65 0 A65 43 0 0 1 65 0 Q30 8 0 5 Q-40 9 -65 0Z'} fill={pastryColor} stroke="#ad844b"/>
  {#if fold===0}{@render wetRim(wet)}
  {:else if wet>0}<path d={edge} fill="none" stroke="#f9f2cf" stroke-width="3" opacity={wet*.9}/>{/if}
  {#if fold>0 && y>0}<path d="M-65 0 C-62 {y*.63} -35 {y} 0 {y} S62 {y*.63} 65 0" fill={pastryColor} stroke="#ab8248" />{/if}
  {#each [-24,1,24] as x,i (x)}
    {@const deposited=Math.min(1,Math.max(0,load-i))}
    {#if deposited>0}<g transform="translate({x} {-13-3*(i%2)}) scale({Math.sqrt(deposited)})">{@render spoonful()}</g>{/if}
  {/each}
  {#if fold>0 && y<=0}<path d="M-65 0 C-62 {y*.62} -34 {y} -1 {y} C32 {y-2} 61 {y*.61} 65 0 Q38 {9*fold} 3 {6*fold} Q-37 {10*fold} -65 0Z" fill={pastryColor} stroke="#ad844b"/>{/if}
{/snippet}

{#snippet excess()}
  <path d="M60 -11 Q66 -7 67 -6 L71 -6 L70 -3 Q76 -4 77 0 Q73 4 66 3 L61 3Z" fill={pastryColor} stroke="#ad844b" stroke-width="1.45"/>
{/snippet}

{#snippet closed(seal=1,crimps=9,wash=0,gold=0)}
  <path d={crust} fill={`hsl(${43-11*gold-4*wash*(1-gold)} ${69+9*wash}% ${70-13*gold-4*wash}%)`} stroke={gold>.55?'#925a2a':'#ab8046'} stroke-width="2"/>
  <path d="M-61 1 Q-30 6 -1 3 Q35 5 61 0" fill="none" stroke="#b58743" stroke-width="1.5" opacity=".8"/>
  <path d="M-37 -16 Q-28 -27 -13 -30 M5 -32 q10 0 18 4" fill="none" stroke="#fff1b1" stroke-width={2.2+wash} opacity={.48+.38*wash-.21*gold}/>
  {#if wash>0 && gold<1}<path d="M-47 -7 Q-36 -23 -21 -25 M-10 -28 Q3 -32 15 -28 M25 -23 Q36 -20 43 -13" fill="none" stroke="#fff1bc" stroke-width="4" opacity={.88*wash*(1-gold)}/>{/if}
  {#if seal>0}<path d={edge} pathLength="1" fill="none" stroke="#ba8d4a" stroke-width="2.3" stroke-dasharray="{seal} 2" />{/if}
  {#each stamps as s,i (s)}
    {#if crimps>i}<g transform="translate({s.x} {s.y}) rotate({s.angle})" opacity={Math.min(1,crimps-i)}>
      {#each [-4.3,-1.45,1.45,4.3] as x (x)}<path d="M{x} -1.6 l0 4.7" stroke={gold>.5?'#975b2b':'#a97c42'} stroke-width="1.25"/>{/each}
    </g>{/if}
  {/each}
  {#if gold>0}<g opacity={gold}>{#each freckles as f (f.i)}
    <ellipse cx={45*f.x} cy={-16+17*f.y} rx={1.6+f.i%3} ry={.9+f.i%2} fill={f.i%3?'#bd792f':'#a86427'} stroke="none"/>
  {/each}<path d="M-43 -8 q7 3 15 1 m15 -9 q10 3 18 0 m12 6 q7 1 10 -2" fill="none" stroke="#f7cb75" stroke-width="2.2"/></g>{/if}
{/snippet}

{#snippet tin(parchment:boolean)}
  {@render tray()}
  {#if parchment}<path d="M63 80 L97 82 Q163 80 216 82 L249 80 L267 137 L252 136 Q181 139 121 136 L47 138Z" fill="#f2e7cb" stroke="#b7ac91" stroke-width="1.15"/><path d="m63 80 6 8 10 -4 m168 50 9 -4 11 7" stroke="#d5c6a9" fill="none" stroke-width="1.2"/>{/if}
{/snippet}

{#snippet eggBowl(mixed:number)}
  {@render bowl()}
  <ellipse rx={mix(47,60,mixed)} ry={mix(9,12,mixed)} fill={`hsl(${47-3*mixed} ${48+36*mixed}% ${82-18*mixed}%)`} stroke="#b9a36a" stroke-width="1.2"/>
  {#if mixed>0}<path d="M-39 1 Q-28 -5 -12 -4 M11 5 Q27 7 39 1" fill="none" stroke="#ffeb9f" stroke-width={2*mixed} />{/if}
{/snippet}
