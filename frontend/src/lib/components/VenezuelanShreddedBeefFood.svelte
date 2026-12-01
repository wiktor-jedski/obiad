<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { wedge } from './LambRoganJoshFood.svelte';
  import { tomatoRound } from './OmeletWithHamAndVegetablesFood.svelte';
  import { pepperRibbon } from './PaprikaCreamPorkStewFood.svelte';
  import { jug } from './ThaiGreenChickenSoupFood.svelte';
  import { quantity } from './MolassesBakedBeansFood.svelte';
  import { mix, ease, part } from './ZucchiniKitchen.svelte';
  export { definitions, cut, grain, wedge, broth, braise, strand, vegetable, pile, stockJug, pourStock };
  export const stock='#a46a37';
  export const cuts=[-92,-46,0,45,92];
  export const pieces=[0,1,2,3];
  export const center=(i:number)=>(cuts[i]+cuts[i+1])/2;
  export const inPot=[[111,96,-12],[148,89,6],[183,102,-9],[200,90,8]];
  export const onions=[[129,101,47],[169,92,-76],[207,99,69],[143,94,-37]];
  export const onPlate=[[-34,-16,-7],[34,-16,11],[-34,15,7],[34,15,-9]];
  export const veg=sites(27), fibers=sites(44);
  const fiberRows=Array.from({length:10},(_,i)=>i);
  const outline='M-89 2Q-92 -6 -82 -10Q-62 -14 -48 -12Q-28 -18 -8 -16Q12 -21 29 -15Q44 -17 59 -12Q82 -14 89 -4Q94 5 78 11Q60 17 42 13Q28 17 10 14Q-9 20 -29 14Q-51 18 -65 11Q-83 14 -89 2Z';
</script>

{#snippet definitions(id:string)}
  <defs>
    <clipPath id="{id}-outline"><path d={outline}/></clipPath>
    {#each pieces as i (i)}<clipPath id="{id}-cut{i}"><rect x={cuts[i]} y="-24" width={cuts[i+1]-cuts[i]} height="52"/></clipPath>{/each}
    {#each [false,true] as cooked (cooked)}<g id="{id}-steak{+cooked}">
      <path d={outline} transform="translate(0 3)" fill={cooked?'#70412d':'#9b4942'} stroke={cooked?'#5e3a2a':'#843f3a'} stroke-width="2"/>
      <path d={outline} fill={cooked?'#a56c48':'#c57068'} stroke={cooked?'#734936':'#924945'} stroke-width="1.7"/>
      <g clip-path="url(#{id}-outline)" fill="none">
        {#each fiberRows as row (row)}
          <path d="M-95 {-21+4.4*row}q17 4 33 0t33 1.3t32 -1.5t30 .8t33 0t34 -1" stroke={cooked?(row%3?'#875337':'#d19769'):(row%3?'#ae5552':'#eed0b7')} stroke-width={row%3?1.1:1.75}/>
        {/each}
        <path d="M-90 4q16 4 28 0t24 1m13 -16q10 3 21 1m26 19q13 2 23 -1t28 0" stroke={cooked?'#dca479':'#f6c6b5'} stroke-width="2"/>
      </g>
    </g>{/each}
  </defs>
{/snippet}
{#snippet cut(id:string,i:number,cooked:boolean,edge=1)}
  <g transform="translate({-center(i)} 0)"><g clip-path="url(#{id}-cut{i})"><use href="#{id}-steak{+cooked}"/>
    {#if edge>0 && i!==0}<path d="M{cuts[i]+.7} {-11-(i===2?4:0)}v{24+(i===2?6:0)}" stroke={cooked?'#74452f':'#9b4642'} stroke-width="1.6" opacity={edge}/>{/if}
  </g></g>
{/snippet}
{#snippet grain(i:number)}
  {#if i%3===0}<path d="m-2.6 -.7 2-1.6 2.4 .9 -.4 2.2 -2.7 .6Z" fill="#f2e4b7" stroke="#b79d75" stroke-width=".6"/>
  {:else}<ellipse rx={i%3===1?1.35:1.15} ry="1" fill={i%3===1?'#fff5d8':'#45362d'} stroke="none"/>{/if}
{/snippet}
{#snippet broth(amount:number)}
  {#if amount>0}<g transform="translate(160 {100-4*amount}) scale({Math.sqrt(amount)})"><ellipse rx="76" ry="17.4" fill={stock} stroke="#845432" stroke-width="1.4"/><path d="M-59 -3q14 -6 31 -6m43 19q20 .5 34 -3" fill="none" stroke="#d7a163" stroke-width="1.7"/></g>{/if}
{/snippet}
{#snippet braise(id:string,cooked:boolean,amount=1,without=-1)}
  {@render broth(amount)}
  {#each inPot as pos,i (pos)}{#if without!==i}<g transform="translate({pos[0]} {pos[1]}) rotate({pos[2]}) scale(.75 .44)">{@render cut(id,i,cooked)}</g>{/if}{/each}
  {#each onions as pos (pos)}<g transform="translate({pos[0]} {pos[1]}) rotate({pos[2]}) scale(.40 .29)" opacity={cooked?.86:1}>{@render wedge()}</g>{/each}
{/snippet}
{#snippet strand(i:number,sauce=0)}
  <g transform="scale({i%3===1?-1:1} 1)">
    <path d={i%2?'M-14 .6l4 -.8q5 -5 11 -3l3 -1.6 7 -.7 -4.5 2.2 6.5 -.6 -5 2.4q-5 1 -8 .4q-4 -.5 -8 3.5l-6 1.4 4.3 -2.7Z':'M-14 -2l7 1.5q6 2.8 13 -1.1l8 -.8 -5.8 2.5 6.4 -.8 -6.4 2.8q-8 3.8 -15 .5l-7 -.8 3 -.9Z'} fill={`hsl(${24-8*sauce} ${38+14*sauce}% ${39+i%4*3-5*sauce}%)`} stroke="#75432f" stroke-width=".85"/>
    <path d={i%2?'M-8 1q5 -3 9 -3l5 -.5':'M-8 .5q7 3 14 -.6'} stroke={`hsl(${29-4*sauce} 54% ${62+3*sauce}%)`} stroke-width={1+.35*sauce} fill="none"/>
  </g>
{/snippet}
{#snippet vegetable(k:number,soft=0,i=0)}
  {#if k===0}<g transform="scale(1 {1-.38*soft})" fill="none" stroke-linecap="round">
    <path d="M-14 3Q-7 -8 2 -6Q9 -5 14 0" stroke={soft?'#c5a366':'#c3ab80'} stroke-width="4.9"/><path d="M-14 3Q-7 -8 2 -6Q9 -5 14 0" stroke={soft?'#e7c992':'#faf0c8'} stroke-width="2.8"/>
  </g>
  {:else if k===1}<g transform="scale(.82 {1-.37*soft})">{@render pepperRibbon(i)}</g>
  {:else}<g transform="scale(1 {1-.36*soft})">{#if soft<1}<g opacity={1-soft} transform="scale(.84 .55)">{@render tomatoRound()}</g>{/if}{#if soft>0}<path d="M-13 1Q-9 -6 -3 -5Q2 -3 8 -6Q16 -6 12 0Q7 7 1 4Q-4 3 -8 5Q-14 6 -13 1Z" fill="#ce6546" stroke="#a44c34" stroke-width="1.3" opacity={soft}/>{/if}</g>{/if}
{/snippet}
{#snippet pile(sauce:number,amount=1,phase=0)}
  {#each veg as v (v.i)}{#if v.i<12*amount}<g transform="translate({54*v.x+2*Math.sin(phase+v.i)*Math.sin(phase)} {12*v.y}) rotate({v.angle*.6}) scale(.82 .85)">{@render vegetable(v.i%3,1,v.i)}</g>{/if}{/each}
  {#each fibers as v (v.i)}{#if v.i<fibers.length*amount}<g transform="translate({53*v.x+2*Math.sin(phase+v.i)*Math.sin(phase)} {12*v.y-4*(1-v.x*v.x)}) rotate({v.angle*.69+7*Math.sin(phase)}) scale(.86 .9)">{@render strand(v.i,sauce)}</g>{/if}{/each}
  {#each [2,6,9,13,16,20,24] as i (i)}{#if i<veg.length*amount}<g transform="translate({54*veg[i].x} {12*veg[i].y}) rotate({veg[i].angle}) scale(.61 .55)">{@render vegetable(i%3,1,i)}</g>{/if}{/each}
{/snippet}
{#snippet stockJug(id:string,level:number,angle=0)}
  {@const slope=-Math.tan(angle*Math.PI/180)}
  {@render jug(id,mix(35,-33,level)-Math.min(18,15*slope),slope,stock)}
{/snippet}
{#snippet pourStock(id:string,t:number,lipX:number,lipY:number,destX:number,destY:number,level=1,remaining=0,label='')}
  {@const angle=-51*(ease(t,.02,.22)-ease(t,.68,.89))}
  {@const head=part(t,.22,.33)}
  {@const tail=part(t,.63,.75)}
  {#if t>0 && t<1}<g opacity={ease(t,0,.07)-ease(t,.89,1)}>
    <g transform="translate({lipX} {lipY-10*ease(t,.83,1)}) rotate({angle}) scale(.60) translate(40 45)">{@render stockJug(id,mix(level,remaining,ease(t,.22,.65)),angle)}</g>
    {#if label}{@render quantity(lipX-58,lipY-12,label)}{/if}
  </g>{/if}
  {#if head>tail}<path d="M{lipX} {lipY}Q{destX} {lipY+6} {destX} {destY}" fill="none" stroke={stock} stroke-width="4.6" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
{/snippet}
