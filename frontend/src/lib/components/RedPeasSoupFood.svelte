<svelte:options namespace="svg" />
<script module lang="ts">
  import { kidney } from './CabbageAndMincedMeatCasseroleFood.svelte';
  import { coin, cube } from './BeefStewFood.svelte';
  import { ring } from './PotatoSaladFood.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { sprig, bubbling } from './BeefPumpkinStewFood.svelte';
  import { onionDie, mix, ease } from './ZucchiniKitchen.svelte';
  import { steam } from './PierogiFood.svelte';
  import { pan } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { sites } from './MejadraKitchen.svelte';

  export { morsel, wedge, spinner, broth, contents, stovetop, activity, finalSoup };
  export const kinds = ['beef','bean','carrot','scallion','pepper','onion','garlic','thyme','allspice','blackPepper'] as const;
  type Kind = typeof kinds[number];
  const counts = [4,20,5,7,5,6,3,4,6,16];
  const layout = sites(counts.reduce((sum,n)=>sum+n,0));
  let slot=0;
  export const pieces=kinds.flatMap((kind,g)=>Array.from({length:counts[g]},(_,i)=>{
    const s=layout[slot++*37%layout.length];
    return {kind,i,g,x:s.x*69,y:s.y*14,angle:s.angle*.65,key:kind+i};
  }));
  export type Piece=typeof pieces[number];
  export const potatoes=[[-41,-2,13],[25,-7,-18],[-18,9,-25],[43,5,31],[-55,5,-12],[-12,-9,21],[4,2,-8],[60,-2,-18]];
  export const dumplings=[[-37,-7,-12],[3,-7,8],[42,-2,-21],[-33,8,12],[13,7,-13]];
  export const creamy='#b27567';
  export function swirl(x:number,y:number,angle:number){return [x*Math.cos(angle)-y*4.6*Math.sin(angle),y*Math.cos(angle)+x/4.6*Math.sin(angle)];}
</script>

{#snippet morsel(s:Piece, cooked=0)}
  {#if s.kind==='bean'}
    {@const cracked=s.i%3===0?ease(cooked,.54,.97):0}
    <g transform="scale(.86 .73)">
      {#if cracked<1}<g opacity={1-cracked}>{@render kidney()}</g>{/if}
      {#if cracked>0}<g opacity={cracked} stroke-width="1.05" stroke="#884a41">
        <path d="M-7 0Q-7 -5 -.2 -6L-1 -3 .4 -1 -2 1 -2 3Q-7 4 -7 0Z" fill="#b46a57"/>
        <path d="M.4 -6Q9 -6 8 1Q7 6 2 5L0 2 2 -1 .6 -3Z" transform="translate({2*cracked} .5)" fill="#d59678"/>
        <path d="m1 -4 1 1m1 3-.8 2" stroke="#efbf9d"/>
      </g>{/if}
    </g>
  {:else if s.kind==='beef'}<g transform="scale(.65 .48)">{@render cube(cooked,.52)}</g>
  {:else if s.kind==='carrot'}<g transform="scale(.51 .55)">{@render coin()}</g>
  {:else if s.kind==='scallion'}<g transform="scale(.76)">{@render ring(s.i)}</g>
  {:else if s.kind==='pepper'}<g transform="scale(.49 .51)">{@render chunk('pepper',1,cooked)}</g>
  {:else if s.kind==='onion'}<g transform="scale(.66)">{@render onionDie()}</g>
  {:else if s.kind==='garlic'}<g transform="scale(.59)"><path d="M-8 1q-3 -6 3 -8l2 3 3 -4 6 2 1 5 -4 1 1 3 -7 2Z" fill="#eee0b5" stroke="#ac956e" stroke-width="1.3"/></g>
  {:else if s.kind==='thyme'}<g transform="scale(.59 .67)">{@render sprig(cooked)}</g>
  {:else if s.kind==='allspice'}<circle r="2.4" fill="#72503e" stroke="#4c362c" stroke-width=".8"/><path d="M-1.1 -.6q.4 -1 1.4 -.8" stroke="#cab087" fill="none" stroke-width=".8"/>
  {:else}<path d="m-1 -.5 1 -1 1.2 1.2 -1.3 1Z" fill="#423632" stroke="none"/>{/if}
{/snippet}

{#snippet wedge(cook=0)}
  <path d="M-14 3Q-13 -6 -3 -12Q4 -14 15 1L4 9Q-6 10 -14 3Z" fill={cook?'#e4bb83':'#bf995f'} stroke="#9f784e" stroke-width="1.35"/>
  <path d="M-14 3Q-9 -4 -3 -12Q3 -9 15 1Q2 1 -5 6Z" fill={cook?'#f5d69f':'#fcdfab'} stroke="#b49565" stroke-width="1.1"/><path d="m-8 1 6 -7" fill="none" stroke="#fff0c9" stroke-width="1.3"/>
{/snippet}

{#snippet spinner(cook=0)}
  <g transform="scale({1+.09*cook} {1+.27*cook})"><path d="M-22 4C-19 1 -12 -3 -4 -5C4 -7 12 -5 21 -3Q23 -2 18 -1C11 -1 6 2 -.5 4Q-13 7 -22 5Z" fill={cook?'#f3d9b8':'#f1dab0'} stroke="#ad8969" stroke-width="1.55"/><path d="M-12 2Q-4 -2 3 -2" fill="none" stroke="#fff0d4" stroke-width="1.5"/></g>
{/snippet}

{#snippet broth(water:number,soft:number,milk:number)}
  {#if water>0}
    <g transform="translate({15*(1-water)} {4*(1-water)}) scale({Math.sqrt(water)})">
      <ellipse rx="81" ry="18.7" fill={`rgb(${mix(mix(156,139,soft),178,milk)} ${mix(mix(181,74,soft),117,milk)} ${mix(mix(171,65,soft),103,milk)})`} stroke="none"/>
      <path d="M-72 -.5q7 -3 13 -3.2m70 -11q9 0 15 1.2m13 24q9 -1 13 -3" stroke={milk?'#e6b09b':'#d7c6ad'} fill="none" stroke-width="1.5"/>
    </g>
  {/if}
{/snippet}

{#snippet contents(water:number,soft:number,milk:number,turn=0)}
  {@render broth(water,soft,milk)}
  {#each pieces as s (s.key)}
    {@const pose=swirl(s.x,s.y,turn)}
    <g transform="translate({pose[0]} {pose[1]}) rotate({s.angle+12*Math.sin(turn)})" opacity={1-water*(s.i%3===1?.67:s.kind==='thyme'?.59:.17)}>{@render morsel(s,soft)}</g>
  {/each}
{/snippet}

{#snippet stovetop(flame:number)}{@render burner(160,177,flame)}{@render pan(160,103,'#7f7060')}{/snippet}
{#snippet activity(p:number,strength:number)}
  <g transform="translate(160 103) scale(.93 .98)">{@render bubbling(p*(.69+.87*strength),strength)}</g>
  {#if strength>.65}
    {@const roll=(strength-.65)/.35}
    {#each [-57,-24,9,38,61] as x,i (x)}
      {@const rise=(p*7+i*.37)%1}
      <g transform="translate({160+x} {102+(i%3-1)*7})" opacity={roll*Math.sin(Math.PI*rise)}>
        {#if rise<.6}
          {@const r=4+6*rise}
          <path d="M{-r} 0Q{-r*.7} {-2*r} 0 {-r}Q{r*.8} {-r} {r} 0Q0 3 {-r} 0Z" fill="#ce957a" stroke="#f8d3ad" stroke-width="1.6"/>
        {:else}
          <ellipse rx={7+12*(rise-.6)} ry={2+4*(rise-.6)} fill="none" stroke="#f7cfac" stroke-width="1.8"/>
        {/if}
      </g>
    {/each}
  {/if}
  {#each [-43,11,45] as dx,i (dx)}<g transform="translate({160+dx} {91+3*(i%2)}) scale(.8 {1+.25*strength})">{@render steam(p+i*.27,.26+.61*strength)}</g>{/each}
{/snippet}
{#snippet finalSoup(spun:number,turn=0)}
  {@render contents(1,1,1,turn)}
  {#each potatoes as sp (sp)}{@const pt=swirl(sp[0],sp[1],turn)}<g transform="translate({pt[0]} {pt[1]}) rotate({sp[2]}) scale(.65 .58)">{@render wedge(1)}</g>{/each}
  {#if spun>=0}{#each dumplings as d (d)}{@const pt=swirl(d[0],d[1],turn)}<g transform="translate({pt[0]} {pt[1]}) rotate({d[2]}) scale(.69 .72)">{@render spinner(spun)}</g>{/each}{/if}
{/snippet}
