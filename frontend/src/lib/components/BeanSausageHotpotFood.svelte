<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { bean } from './EasyWhiteBeanSoupFood.svelte';
  import { liquid } from './MolassesBakedBeansFood.svelte';
  import { ease, part } from './ZucchiniKitchen.svelte';

  export { butterBean, link, bedOfLinks, bedOfBeans, tomato };
  export const beans = sites(31);
  export const links = [[-34,-11,-5],[6,-12,1],[45,-8,8],[-59,0,-12],[-19,0,3],[28,2,-2],[-34,11,7],[9,12,-5]];
  export const sauce = '#ac412a';
  export const cookedSauce = '#953b26';
  export const roll = (work:number, i:number) => ease(work-i,.23,.71);
  export const rise = (work:number, i:number) => 8*Math.sin(Math.PI*roll(work,i));
  export const xAt = (x:number,y:number,a:number) => x*Math.cos(a)-y*Math.sin(a);
  export const yAt = (x:number,y:number,a:number) => y*Math.cos(a)+x*Math.sin(a);
</script>

{#snippet butterBean(i:number,plump=1)}
  <g transform="scale(1.16 .92)">{@render bean(i,plump)}</g>
{/snippet}

{#snippet link(brown:number,turn=1)}
  <!-- The ends stay round as the curved link rolls over its long axis. -->
  {@const bend=-3*Math.cos(Math.PI*turn)}
  {@const spine=`M-13 0Q0 ${2*bend} 13 0`}
  <g stroke-linecap="round">
    <path d="m-14 0-5-2 1 4Zm28 0 5-2-1 4Z" fill="#c69a72" stroke="#654532" stroke-width="1"/>
    <path d={spine} fill="none" stroke="#63402e" stroke-width="8.6"/>
    <path d={spine} fill="none" stroke={`hsl(${23+6*brown} ${36+20*brown}% ${85-31*brown}%)`} stroke-width="6.8"/>
    <path d="M-12 -1.6 Q-5 {bend-2.6} 1 {bend-2.1}" fill="none" stroke="#f4d0a1" stroke-width="1.25"/>
    <path d="m-7 {bend*.7-1.6} 1.5 2.6m5 -2.1 1.5 2.5m4 -2.8 1.3 2" fill="none" stroke="#8a512e" stroke-width="1.5" opacity={brown}/>
  </g>
{/snippet}

{#snippet bedOfLinks(work=8,swirl=0,first=0,end=links.length)}
  {#each links as spot,i (spot)}
    {#if i>=first && i<end}
      {@const turned=roll(work,i)}
      <g transform="translate({xAt(spot[0],spot[1]*3.6,swirl)} {yAt(spot[0]/3.6,spot[1],swirl)-rise(work,i)}) rotate({spot[2]+10*Math.sin(swirl)+12*Math.sin(Math.PI*turned)})">
        {@render link(.19*part(work,0,2)+.81*turned,turned)}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet bedOfBeans(swirl=0,skip=0)}
  {#each beans as b (b.i)}
    {#if b.i>=skip}<g transform="translate({74*xAt(b.x,b.y,swirl)} {15.7*yAt(b.x,b.y,swirl)}) rotate({b.angle+swirl*24}) scale(.69 .61)">{@render butterBean(b.i)}</g>{/if}
  {/each}
{/snippet}

{#snippet tomato(fill:number,deep=false)}
  {@render liquid(fill,deep?cookedSauce:sauce,1,25)}
  {#if fill>0}<g transform="translate({25*(1-fill)} 0) scale({fill})" fill="none" stroke-linecap="round">
    <path d="M-70 -2q10 -4 15 -4m34 22 8 1m53 -28 6 1m-15 24 7 -1" stroke="#db7650" stroke-width="1.6"/>
    <path d="m-57 9 2 0m35 -21 3 -1m17 18 2 0m51 -11 2 1m-27 -12 3 0" stroke="#823620" stroke-width="1.8"/>
  </g>{/if}
{/snippet}
