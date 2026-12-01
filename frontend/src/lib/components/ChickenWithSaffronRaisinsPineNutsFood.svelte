<svelte:options namespace="svg" />
<script module lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oil, fond } from './BeefBourguignonFood.svelte';
  import { chicken, garlic } from './CoqAuVinFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { allium, bubbling } from './BeefPumpkinStewFood.svelte';
  import { saffron } from './LambBiryaniFood.svelte';
  import { raisin } from './LambPilafPlovFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { part, ease, mix, spoon } from './ZucchiniKitchen.svelte';
  export { joint, hob, base, bits, gravy, stock, pine, restingPlate, simmer, legPan };
  // The six cuts keep their positions in the skillet and on the smaller holding plate.
  export const cuts = [[89,120,-10],[147,102,7],[139,134,-5],[201,114,-9],[99,101,6],[193,135,-6]];
  export const onPlate = cuts.map(([x,y,a])=>[218+(x-146)*.64,49+(y-120)*.68,a]);
  export const seasoning = [...cuts,[73,126],[153,143],[203,125],[120,109]];
  const jointIds = [0,1,2,3,6,7];
  const scatter = {onion:sites(37),garlic:sites(17),saffron:sites(20),thyme:sites(21),raisin:sites(22)};
  type Kind = keyof typeof scatter;
  const tossPhase = {onion:0,garlic:1.75,saffron:4.2,thyme:.84,raisin:2.6};
  const flecks = [[-11,-3],[-1,4],[8,-6],[2,-3],[-16,1]];
</script>

{#snippet joint(id:string,i:number,brown:number,braised=0,turn=0,seasoned=true)}
  {@render chicken(id,jointIds[i],brown,braised*.48,turn)}
  {#if seasoned}<g stroke="none" opacity={.88-.36*braised}>
    {#each flecks as f,j (f)}<ellipse cx={f[0]} cy={f[1]} rx={j%2?1.1:1.25} ry=".78" fill={j%2?'#f4e3ba':'#514031'}/>{/each}
  </g>{/if}
{/snippet}
{#snippet hob(heat:number,fat:number,crust:number)}
  {@render burner(146,177,heat)}<Skillet/>
  <g transform="translate(146 120)">{@render oil(fat)}{@render fond(crust)}</g>
{/snippet}
{#snippet gravy(amount:number,rich:number,fromX=146)}
  {#if amount>0}<g transform="translate({fromX} 120) scale({Math.sqrt(amount)})">
    <path d="M-91 1Q-92 -14 -52 -20Q-11 -29 38 -22Q83 -18 92 -3Q98 10 69 18Q39 28 -4 25Q-59 27 -82 14Q-91 9 -91 1Z" fill={`hsl(${39-11*rich} 63% ${57-22*rich}%)`} stroke={`hsl(${37-9*rich} 57% ${48-17*rich}%)`} stroke-width="1.3"/>
    <path d="M-77 -4q12 -10 34 -11m68 33q23 -.4 39 -7" fill="none" stroke={rich>.65?'#dca456':'#efd093'} stroke-width={1.4+rich}/>
  </g>{/if}
{/snippet}
{#snippet stock(load:number,reduce:number)}
  {@render gravy(.57,1)}
  {#if load>0}<g opacity={Math.min(1,load*3)}>{@render gravy(load*(1-.29*reduce),.22+.66*reduce,mix(157,146,load))}</g>{/if}
{/snippet}
{#snippet piece(kind:Kind,i:number,soft:number)}
  {#if kind==='onion'}{@render allium(i,soft)}
  {:else if kind==='garlic'}{@render garlic(i,soft)}
  {:else if kind==='saffron'}{@render saffron(i)}
  {:else if kind==='raisin'}<g transform="scale(.70 .62)">{@render raisin()}</g>
  {:else}<path d="M-3.8 1.4Q-4 -1.6 -.8 -2.6Q2.2 -3.2 4 -2Q3.3 1.3 .8 2Q-1.6 2.8 -3.8 1.4Z" fill={i%3?'#798550':'#939959'} stroke="#545e3b" stroke-width=".7"/>{/if}
{/snippet}
<!-- Food slides to the tilted dish's low rim before falling, then follows the spoon's orbit when stirred. -->
{#snippet bits(kind:Kind,t:number,turn=0,soft=1)}
  {@const big=kind==='onion'||kind==='raisin'}
  {@const x=big?89:130}
  {@const y=big?53:57}
  {@const exiting=ease(t,.76,.98)}
  {@const tilt=(big?22:-29)*ease(t,.035,.23)}
  {@const a=tilt*Math.PI/180}
  {@const k=big?.56:.91}
  {#if exiting<1}<g transform="translate({x-48*exiting} {y-34*exiting}) rotate({tilt}) scale({k})" opacity={1-exiting}>
    {#if big}{@render plate()}{:else}{@render spoon()}{/if}
  </g>{/if}
  {#each scatter[kind] as s (s.i)}
    {@const slide=ease(t,.1+s.i*.007,.23+s.i*.007)}
    {@const fall=part(t,.23+s.i*.007,.48+s.i*.007)}
    {@const dx=mix((big?59:10)*s.x,big?76:-11,slide)*k}
    {@const dy=mix((big?9:4)*s.y-2,0,slide)*k}
    {@const rotation=tossPhase[kind]+2*Math.PI*turn}
    {@const u=s.x*Math.cos(rotation)-s.y*Math.sin(rotation)}
    {@const v=s.y*Math.cos(rotation)+s.x*Math.sin(rotation)}
    <g transform="translate({mix(x+dx*Math.cos(a)-dy*Math.sin(a),146+83*u,fall)} {mix(y+dx*Math.sin(a)+dy*Math.cos(a),120+22*v,fall*fall)}) rotate({s.angle+turn*90}) scale({mix(big?.75:.54,kind==='saffron'?.83:1,fall)})">{@render piece(kind,s.i,soft)}</g>
  {/each}
{/snippet}
{#snippet base()}{@render bits('onion',1)}{@render bits('garlic',1)}{@render bits('saffron',1)}{/snippet}
{#snippet simmer(t:number,strength:number)}<g transform="translate(146 120)">{@render bubbling(t,strength)}</g>{/snippet}
{#snippet restingPlate(juices:number,drain=0)}
  {@render plate()}
  {#if juices>0}<g transform="translate({-72*drain} {3+2*drain}) scale({Math.sqrt(juices)})"><path d="M-56 2Q-54 -5 -25 -7Q-2 -12 23 -6Q53 -9 57 0Q53 7 28 7Q11 12 -23 10Q-51 9 -56 2Z" fill="#b57c42" stroke="#9b6938" stroke-width="1.1"/><path d="M-41 4q10 3 19 2m39 -9 12 .5" stroke="#e9bb78" fill="none" stroke-width="1.5"/></g>{/if}
{/snippet}
{#snippet pine(i:number,gold:number)}
  <path d="M-6 1Q-6 -1.8 -2.6 -3.1Q1.5 -4.7 6.8 -2.2Q8.5 -1 5.3 1.2Q.7 4.5 -3 3.8Q-5.8 3.3 -6 1Z" fill={`hsl(${46-11*gold} ${60+6*gold}% ${85-24*gold-(i%3)*gold*2}%)`} stroke={gold>.55?'#9c672e':'#c3ab7c'} stroke-width="1"/>
  <path d="M-4 -.2Q-.7 -2.3 2 -2" fill="none" stroke={gold>.55?'#f6d590':'#fff3cd'} stroke-width="1.1"/>
{/snippet}
{#snippet legPan(id:string,heat:number,reduce:number,braised:number)}
  {@render hob(heat,.36,.78)}{@render stock(1,reduce)}{@render base()}{@render bits('thyme',1)}{@render bits('raisin',1)}
  {#each cuts as c,i (c)}{#if i<4}<g transform="translate({c[0]} {c[1]}) rotate({c[2]}) scale(.83)">{@render joint(id,i,1,braised,1)}</g>{/if}{/each}
{/snippet}
