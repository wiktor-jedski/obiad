<svelte:options namespace="svg" />
<script module lang="ts">
  import { fruit } from './GrilledEggplantWithCoconutMilkFood.svelte';
  import { tomatoHalf } from './ChickenLiverWithChickpeasFood.svelte';
  import { pea } from './ChickenCouscousFood.svelte';
  import { yogurtBowl } from './ShawarmaFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { herbs } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';

  export { aubergine, morsel, sauce, plated, sideBowl, oilTrace };
  export const eggplants = [[99,106,-13],[151,101,5],[199,109,17],[84,127,11],[140,130,-9],[198,130,-8]];
  // Leave gaps between the six whole fruits rather than covering them with an opaque pile.
  const rows = [[6,100,191,95],[11,66,225,116],[11,60,225,123],[8,84,210,137],[8,105,192,145]];
  const field = rows.flatMap(([n,x1,x2,y],r) => Array.from({length:n},(_,i) => [mix(x1,x2,i/(n-1))+1.8*Math.sin(i*3+r), y+2*Math.cos(i*1.8+r)]));
  export const bits = sites(field.length).map(s => ({...s, tomato:s.i%4===0, px:field[(s.i*13)%field.length][0], py:field[(s.i*13)%field.length][1]}));
  export const greens = sites(28);
  export const grains = sites(20);
  export const oilPoint = (t:number) => [mix(74,217,t),118+9*Math.sin(3*Math.PI*t)-2*Math.cos(Math.PI*t)];
  const oilLine = Array.from({length:49},(_,i) => (i?'L':'M')+oilPoint(i/48).join(' ')).join(' ');
</script>

{#snippet aubergine(id:string, brown:number, seasoned:number)}
  {@render fruit(id,brown)}
  {#if seasoned>0}<g opacity={seasoned} stroke="none"><path d="M-25 -5 l3 -1 1 1.8 -3 1Z M17 7 l2.8 -1.1 .9 1.8 -3 1.1Z" fill="#f1e2bc"/><circle cx="11" cy="-7" r="1.7" fill="#302726"/><circle cx="35" cy="1" r="1.5" fill="#342926"/></g>{/if}
{/snippet}

{#snippet morsel(tomato:boolean, i:number, harissa:number, soft:number)}
  {#if tomato}
    <g transform="scale({.55+.18*soft} {.50-.20*soft}) rotate({-14+soft*19})">
      {@render tomatoHalf()}
      {#if soft>0}<g opacity={soft}><path d="M-7 5 Q-1 0 3 2 T14 -2 Q13 12 4 12 Q-3 14 -6 9Z" fill="#c44d30" stroke="none"/><path d="M6 -9 q4 -2 6 2 M2 7 q4 -3 8 -2" fill="none" stroke="#893b27" stroke-width="2.4"/><ellipse cx="10" cy="-.5" rx="1.8" ry="2.4" fill="#804829" stroke="none"/></g>{/if}
    </g>
  {:else}
    <g transform="scale(.93)">{@render pea()}
      {#if harissa>0}<path d="M-4.9 .1 Q-2.6 2.8 .2 2 T4.4 -.8 Q5 3.8 1.6 4.5 Q-2.8 5.3 -4.9 .1Z" fill="#c96935" opacity={harissa*.9} stroke="none"/>{/if}
      {#if i%3===0 && harissa>0}<circle cx="1" cy="-.8" r=".84" fill="#ad4a30" opacity={harissa} stroke="none"/>{/if}
    </g>
  {/if}
{/snippet}

{#snippet sauce(cooked:number, loosened:number)}
  {#if cooked>0}
    <g transform="translate(146 121) scale({(.83+.17*loosened)*Math.sqrt(cooked)} {(.80+.2*loosened)*Math.sqrt(cooked)})" opacity={ease(cooked,0,.24)}>
      <path d="M-89 -2 Q-86 -15 -63 -20 Q-49 -26 -30 -25 C-8 -31 17 -26 34 -26 Q66 -25 83 -12 Q99 0 81 12 Q61 25 36 25 C7 32 -14 25 -33 27 Q-65 24 -75 16 Q-94 10 -89 -2Z" fill={loosened>.5?'#b95636':'#ac4e31'} stroke="#8f452d" stroke-width="1.2"/>
      <path d="M-78 3 q5 8 15 9 m-2 -26 17 -5 m75 41 q12 0 22 -4 m17 -24 9 4" fill="none" stroke="#e48b53" stroke-width="2.1"/>
      <g fill="#f0b06c" opacity={loosened} stroke="none"><ellipse cx="-46" cy="19" rx="4.8" ry="1.3"/><ellipse cx="52" cy="-16" rx="6.4" ry="1.3"/><ellipse cx="14" cy="23" rx="3.6" ry="1.1"/></g>
    </g>
  {/if}
{/snippet}

{#snippet oilTrace(draw:number)}
  {#if draw>0}<path d={oilLine} pathLength="1" stroke-dasharray="1" stroke-dashoffset={1-draw} fill="none" stroke="#efbd5e" stroke-width="2.3"/>{/if}
{/snippet}

{#snippet plated(id:string, parsley:number, oil:number)}
  <g transform="translate(146 122) scale(1.29 1.58)">{@render plate()}</g>
  {@render sauce(1,1)}
  {#each eggplants as [x,y,a] (x)}<g transform="translate({x} {y}) rotate({a}) scale(.46 .44)">{@render aubergine(id,.83,1)}</g>{/each}
  {#each bits as b (b.i)}<g transform="translate({b.px} {b.py}) rotate({b.angle})">{@render morsel(b.tomato,b.i,1,1)}</g>{/each}
  {#each greens as s (s.i)}
    {#if parsley>=(s.x+1)/2}<g transform="translate({146+85*s.x} {119+24*s.y}) rotate({s.angle}) scale(.84)">{@render herbs(s.i)}</g>{/if}
  {/each}
  {@render oilTrace(oil)}
{/snippet}

{#snippet sideBowl(blend:number, seasoning:number, turn=0)}
  {@render yogurtBowl(blend)}
  <g opacity={blend}>
    <ellipse rx="63" ry="13.3" fill="#d0af77" opacity=".26" stroke="none"/>
    <path d="M-46 2 Q-18 -9 15 -5 T44 -1 M-22 8 Q4 10 18 5 Q25 2 37 2" transform="translate({2*Math.sin(turn)} 0)" fill="none" stroke="#bd9b69" stroke-width="1.5" opacity=".72"/>
  </g>
  {#each grains as g (g.i)}
    {#if seasoning>g.i/grains.length}<ellipse cx={g.x*56} cy={g.y*11} rx={g.i%2?1.12:.9} ry=".68" fill={g.i%2?'#61513f':'#fff9e6'} stroke="none"/>{/if}
  {/each}
{/snippet}
