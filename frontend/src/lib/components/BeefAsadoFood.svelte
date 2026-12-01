<svelte:options namespace="svg" />
<script module lang="ts">
  import { roast } from './BeefStewFood.svelte';
  import { bay, bubbles, pot } from './OssobucoFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { aromatics, aromatic, slice } from './BeefCalderetaFood.svelte';
  import Skillet from './Skillet.svelte';
  import { mix } from './ZucchiniKitchen.svelte';
  export { definitions, joint, carving, seasoning, braiser, pan, veg, mist };
  export const oil = '#d6ad47', marinade = '#93482e', sauce = '#9b5031', reduced = '#81412b';
  export const parts = Array.from({length:10}, (_,i)=>i);
  export const roots = [0,1,2,3,4];
  export const boardX = (i:number) => 57+19*i;
  export const boardY = (i:number) => 125+(i%2)*3;
  export const plateX = (i:number) => 78+13*i;
  export const plateY = (i:number) => 128+5*Math.sin(i*Math.PI/9);
  export const vegX = (i:number, carrot:boolean) => (carrot ? 219 : 209)+9*i;
  export const vegY = (i:number, carrot:boolean) => (carrot ? 142 : 111)+(i%2)*5;
  const leaves = [[-53,3,-15],[47,-6,25],[-37,-8,8],[42,8,-11]];
  const pepper = Array.from({length:25},(_,i)=>{const a=i*2.4,r=Math.sqrt((i+.6)/25);return [r*Math.cos(a),r*Math.sin(a)];});
</script>

{#snippet definitions(id:string)}
  <defs>
    <g id="{id}-joint" transform="translate(-158 -116)">{@render roast()}</g>
    <filter id="{id}-coating" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values=".78 0 0 0 0  0 .70 0 0 0  0 0 .55 0 0  0 0 0 1 0"/></filter>
    <filter id="{id}-braised" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values=".69 .10 0 0 -.03  .15 .55 0 0 -.055  .06 .24 .35 0 -.065  0 0 0 1 0"/></filter>
  </defs>
{/snippet}

{#snippet joint(id:string, coat:number, cooked:number, reverse=false)}
  <g transform="scale({reverse?-1:1} 1)">
    <use href="#{id}-joint"/>
    {#if coat>0}<use href="#{id}-joint" filter="url(#{id}-coating)" opacity={coat}/>{/if}
    {#if cooked>0}<use href="#{id}-joint" filter="url(#{id}-braised)" opacity={cooked}/>{/if}
    <g opacity={coat} stroke="none" fill="#9f4d2e"><path d="M-71 -14q12 4 24 -3t26 -4q-12 4 -19 9t-24 4Z M17 0q12 -10 23 -11t23 -6q-5 7 -18 9t-23 11Z"/><path d="M-62 -11q9 2 17 -2m89 4 9 -3" fill="none" stroke="#e1a16e" stroke-width="2"/></g>
  </g>
{/snippet}

<!-- Thin carving with a cooked interior, striations and a narrow outer bark. -->
{#snippet carving(i:number)}
  {@const size=.82+.17*Math.sin((i+.5)*Math.PI/10)}
  <g transform="scale({size})"><path d="M-8 -22q7 -3 13 3q7 9 6 22q0 12 -5 19q-4 4 -9 1q-9 -6 -11 -19q-3 -17 0 -23Z" fill="#81432f" stroke="#67412e" stroke-width="1.4"/>
    <path d="M-9 -21q4 -3 10 2q8 8 8 23q0 12 -6 18q-5 4 -11 -5q-5 -9 -6 -21q-1 -12 5 -17Z" fill="#bb8165" stroke="#915d43" stroke-width="1.2"/>
    <path d="M-9 -12q3 7 11 10m-13 -2q3 8 13 12m-10 -1q3 6 9 8" stroke="#e0aa88" stroke-width="1.45" fill="none"/>
  </g>
{/snippet}

{#snippet seasoning(amount:number, swirl=0, size=1)}
  <g transform="scale({size})" opacity={amount}>
    {#each leaves as l,i (l)}<g transform="translate({l[0]*Math.cos(swirl)-l[1]*3*Math.sin(swirl)} {l[1]*Math.cos(swirl)+l[0]*.15*Math.sin(swirl)}) rotate({l[2]+12*Math.sin(swirl+i)}) scale(.59)">{@render bay()}</g>{/each}
    {#each pepper as s,i (s)}<path d="m-1.6 -.4 1 -1.3 2 .7 .1 1.3 -2 1Z" transform="translate({60*(s[0]*Math.cos(swirl)-s[1]*Math.sin(swirl))} {10*(s[1]*Math.cos(swirl)+s[0]*Math.sin(swirl))}) rotate({i*51})" fill="#4c3930" stroke="none"/>{/each}
  </g>
{/snippet}

{#snippet mist(x:number,y:number,t:number,strength:number)}
  {#if strength>0}<g transform="translate({x} {y}) scale(1.35 1.1)">{@render steam(t,strength)}</g>{/if}
{/snippet}

{#snippet braiser(level:number,color:string,boil:number,t:number,pouring=false)}
  {@render pot('#85725d')}
  {#if level>0}
    <g transform="translate({160+(pouring?92*(1-Math.sqrt(level)):0)} {98-5*level}) scale({Math.sqrt(level)})"><ellipse rx="94" ry="22.8" fill={color} stroke="none"/>
      {@render seasoning(1,0,1.3)}<path d="M-87 4q8 4 18 5m115 8 15 -3" fill="none" stroke="#dd9e6d" stroke-width="1.7"/></g>
    {@render bubbles(t,160,94,83,17,boil)}
  {/if}
{/snippet}

{#snippet pan(oilLevel:number,liquid:number,reduce:number,onions:number,soft:number,swirl:number,boil:number,t:number)}
  <Skillet/>
  {#if oilLevel>0}<g transform="translate(146 120) scale({Math.sqrt(oilLevel)})"><ellipse rx="91" ry="28" fill={oil} stroke="none"/><path d="M-78 -4q11 -9 32 -11m76 36 23 -5" stroke="#ffe49a" fill="none"/></g>{/if}
  {#if liquid>0}<g transform="translate({mix(91,146,liquid)} {120+3*reduce}) scale({Math.sqrt(liquid)*(1-.18*reduce)} {Math.sqrt(liquid)*(1-.39*reduce)})"><ellipse rx="94" ry="30" fill={sauce} stroke="none"/><ellipse rx="94" ry="30" fill={reduced} stroke="none" opacity={reduce}/><path d="M-81 -4q11 -9 29 -12m75 41q15 -1 28 -4" stroke="#d78a56" fill="none" stroke-width="1.6"/></g>{/if}
  {#if onions>0}{#each aromatics as s (s.i)}
    {@const r=(1-.20*reduce)}
    <g transform="translate({146+76*r*(s.x*Math.cos(swirl)-s.y*Math.sin(swirl))} {120+22*r*(s.y*Math.cos(swirl)+s.x*Math.sin(swirl))}) rotate({s.angle}) scale(.71)" opacity={onions*(1-.53*liquid)}>{@render aromatic(s.i,soft)}</g>
  {/each}{/if}
  {#if boil>0}{@render bubbles(t,146,121,84-20*reduce,23-6*reduce,boil)}{/if}
{/snippet}

{#snippet veg(i:number,carrot:boolean,brown:number)}
  <g transform="scale({carrot?.62+i*.115:i===0||i===4?.76:.95})">{@render slice(carrot?'carrot':'potato',brown,i)}</g>
{/snippet}
