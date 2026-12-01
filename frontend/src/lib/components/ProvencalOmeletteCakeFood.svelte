<svelte:options namespace="svg" />
<script module lang="ts">
  import { eggs } from './FavaFood.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { ring } from './PotatoSaladFood.svelte';
  import { basilBit } from './PorotosGranadosChileanBeanStewFood.svelte';
  export { bite, veggies, omelette, batter, jug, season, filling, herb };
  export const sites = Array.from({length:39}, (_,i) => {
    const r=Math.sqrt((i+.5)/39), a=i*2.39996;
    return {i,x:r*Math.cos(a),y:r*Math.sin(a),angle:(i*43)%174-87};
  });
</script>

{#snippet bite(red:boolean,i:number,soft=1)}
  {#if !red && i%4===0}
    <g transform="scale(.7 .59)">{@render ring(i)}</g>
  {:else if red && i%7===1}
    <path d="M-2.6 -.8l2-1.6 3.2 1.2-.7 2-2.5.8Z" fill="#e6d39e" stroke="#b6a371" stroke-width=".6"/>
  {:else if red}
    <path d={i%3?'M-4 -.8l2.4-2.4 4.7.7 .9 2.7-3 1.6-4.1-.6Z':'M-4 -1l2-2 2 1 4-.3-1 2.7-6 .7Z'} fill={i%4?'#c75238':'#a53f2a'} stroke="#90412d" stroke-width=".7"/><path d="M-2 -.7l2-.5" stroke="#ea8a62" stroke-width=".7"/>
  {:else}
    <path d="M-3.8 -.9l2.8-2 4.4 1 .3 3.2-3.8 1.2-3.5-1.3Z" fill={i%3?'#acbd73':'#789955'} stroke="#677b43" stroke-width=".7"/><path d="M-3.7 -1l2.8-2 4.2 1-3.3 1.7Z" fill={soft>.5?'#c4c98a':'#d7e4a6'} stroke="none"/>
  {/if}
{/snippet}

{#snippet veggies(red:boolean,rx:number,ry:number,turn=0,soft=1)}
  {#each sites as s (s.i)}
    <g transform="translate({rx*(s.x*Math.cos(turn)-s.y*Math.sin(turn))} {ry*(s.x*Math.sin(turn)+s.y*Math.cos(turn))}) rotate({s.angle+turn*27}) scale({.78+.12*(s.i%3)})">{@render bite(red,s.i,soft)}</g>
  {/each}
{/snippet}

{#snippet omelette(red:boolean,set=1,brown=.7)}
  {@render eggs(1,set,brown)}
  <ellipse rx="86" ry="25.4" fill={red?'#d77447':'#b8b45d'} opacity={red?.43:.23} stroke="none" />
  {@render veggies(red,80,22)}
  <g stroke="#fff0ad" fill="none" opacity={1-set} stroke-width="1.7"><path d="M-65 -9q13 -6 22 -6 M26 14q21 -2 29 -6 M-4 -19l12 .2"/></g>
{/snippet}

{#snippet batter(red:boolean|null,amount=1,turn=0)}
  {@render bowl()}
  {#if amount>0}
    <g transform="translate(0 {3*(1-amount)}) scale({Math.sqrt(amount)} {Math.sqrt(amount)})">
      <ellipse rx="63" ry="13.5" fill={red?'#edb265':'#eec061'} stroke="#ca9a55" stroke-width="1"/>
      {#if red!==null}<g transform="scale(.76 .69)">{@render veggies(red,74,16,turn)}</g>{/if}
      <path d="M-50 -4q11-4 23-5 M24 8q9 -.3 15-2" stroke="#fee59f" fill="none" stroke-width="1.3"/>
    </g>
  {/if}
{/snippet}

{#snippet jug(red:boolean,level:number)}
  {@render measuringCup(level,red?'#e6aa61':'#e6bb60')}
  {#each sites.slice(0,20) as s (s.i)}
    {#if 17-34*(s.y+1)/2>19-38*level+1.6}
      <g transform="translate({13.5*s.x} {17-34*(s.y+1)/2}) rotate({s.angle}) scale(.39)">{@render bite(red,s.i)}</g>
    {/if}
  {/each}
{/snippet}

{#snippet season(t:number,x:number,y:number,width:number)}
  {#each [-1,1] as side,k (side)}
    {@const phase=part(t,k*.35,.62+k*.35)}
    {#if phase>0 && phase<1}<g opacity={ease(phase,0,.1)-ease(phase,.85,1)} transform="translate({x+side*15} {y-48}) scale(.73) translate(0 -61)">{@render shaker(0,k===1,phase)}</g>{/if}
    {#each sites.slice(0,13) as s (s.i)}
      {@const fall=part(phase,.11+s.i*.041,.37+s.i*.041)}
      {#if fall>0}<circle cx={x+mix(side*15+3*Math.sin(s.i),width*s.x,fall)} cy={y+mix(-46,7*s.y,fall*fall)} r={k?1.05:1.35} fill={k?'#483d32':'#fff4cf'} stroke="none"/>{/if}
    {/each}
  {/each}
{/snippet}

{#snippet herb(i:number)}
  {#if i%3===0}{@render basilBit(i)}{:else}<path d="M-2.9 -1l4.8-.6 .7 2.4-5 .6Z" fill={i%2?'#66904b':'#488247'} stroke="#527443" stroke-width=".55"/>{/if}
{/snippet}

{#snippet filling(herbed:number,rx=62,ry=13)}
  <ellipse {rx} {ry} fill="#fff5d9" stroke="#cabb9d" stroke-width="1.1"/>
  <path d="M{-.78*rx} {-.2*ry}q{.18*rx} {-ry*.45} {.44*rx} {-ry*.44} M{.19*rx} {.65*ry}q{rx*.2} 0 {rx*.31} {-ry*.28}" fill="none" stroke="#ded0ab" stroke-width="1.5"/>
  {#if herbed>0}<g opacity={herbed}>{#each sites as s (s.i)}<g transform="translate({rx*.92*s.x} {ry*.84*s.y}) rotate({s.angle}) scale(.53)">{@render herb(s.i)}</g>{/each}</g>{/if}
{/snippet}
