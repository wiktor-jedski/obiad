<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './KitchenWok.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { ring } from './PotatoSaladFood.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { wedge, curd, juice, oil, eggSites, tomatoes, foldedX, swivel, world, slide, rice, garnish } from './ChineseTomatoEggStirFryFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const layout=[[-50,-17],[-25,-18],[0,-19],[25,-18],[50,-17],[-67,-7],[-45,-7],[-23,-7],[0,-7],[23,-7],[45,-7],[67,-7],[-72,6],[-48,6],[-24,6],[0,6],[24,6],[48,6],[72,6],[-55,16],[-33,18],[-11,18],[11,18],[33,18],[55,16]].map(([x,y],i)=>({x,y,i,egg:i%2===0,food:i>>1,angle:(i*17)%47-23}));
  const salts=[{x:108,color:'#dca841',small:false},{x:146,color:'#fff9ec',small:false},{x:185,color:'#c4b5a0',small:true}];
  const turn8=2.3;
  const turn9=1.48;
  const stir=$derived(step===8?ease(p,.539,.928):step===10?ease(p,.51,.932):0);
  const tomatoTurn=$derived(step===8?turn8*stir:turn8);
  const toss=$derived(step===9?part(p,.535,.936):0);
  const kick=$derived(Math.sin(Math.PI*((toss*2)%1))**2);
  const combine=$derived(step===10?ease(stir,.09,1):Number(step>10));
  const stirCycle=$derived(2*Math.PI*stir);
  const seasoning=$derived(step===9?ease(p,.54,.91):Number(step>9));

  // Serving uses the same pan coordinates as the finished stir-fry, including each onion ring.
  const lift=$derived(step===12?ease(p,.356,.553):0);
  const away=$derived(step===12?ease(p,.875,.999):0);
  const pan=$derived({x:146+67*lift+183*away,y:120-45*lift-61*away,k:1-.32*lift,a:-24*lift+14*away});
  const dishX=$derived(mix(-144,148,lift));
  function serveTime(x:number){const at=.534+.153*(x+74)/148; return part(p,at,at+.194);}
  function servingSpot(x:number,y:number,t:number){
    const lip=world(pan,-92,2+y*.39);
    return slide(t,world(pan,x,y),lip,{x:dishX-48+x*.87,y:147+y*.99});
  }
  // Prep plate sits just above the skillet. Its near edge is the common pour point.
  const trip=$derived(step===8?part(p,.203,.592):part(p,.014,.557));
  const tip=$derived(ease(trip,.06,.25)-ease(trip,.8,.96));
  const arrive=$derived(ease(trip,0,.13));
  const retreat=$derived(ease(trip,.804,1));
  const source=$derived({x:83-151*(1-arrive+retreat),y:49-12*(1-arrive+retreat),a:24*tip,k:.74});
  function pourTime(x:number){const start=.23+.22*(1-(x+70)/140);return part(trip,start,start+.329);}
</script>

{#snippet panBody()}
  <g transform="translate(-146 -120)"><Skillet/></g>
{/snippet}
{#snippet food(egg:boolean,i:number)}{#if egg}{@render curd(i)}{:else}{@render wedge(1)}{/if}{/snippet}
{#snippet finished()}
  {#each layout as s (s.i)}<g transform="translate({s.x} {s.y}) rotate({s.angle}) scale({s.egg?.77:.82})">{@render food(s.egg,s.food)}</g>{/each}
{/snippet}
{#snippet fryingSpoon()}
  {@const down=ease(stir,0,.11)-ease(stir,.88,1)}
  {#if down>0}<g opacity={Math.min(1,down*4)}><WoodenSpoon x={146+57*Math.sin(stirCycle)} y={120+16*Math.cos(stirCycle)-32*(1-down)} angle={33+15*Math.sin(stirCycle)}/></g>{/if}
{/snippet}
{#snippet sourcePlate()}
  {#if trip>0 && trip<1}<g transform="translate({source.x} {source.y}) rotate({source.a}) scale({source.k})">{@render plate()}</g>{/if}
{/snippet}

{#if step===8 || step===9}
  {@const softness=step===8?ease(stir,.05,.96):1}
  {@const twist=tomatoTurn+turn9*ease(toss)}
  {@const dx=-8*kick}
  {@const dy=-12*kick}
  {@const a=-8*kick}
  {@render burner(.65)}
  <g transform="translate({146+dx} {120+dy}) rotate({a})">
    {@render panBody()}
    <g transform="translate(-146 -120)">{@render oil(step===8?ease(p,.046,.179):1,true)}</g>
    {@render juice(.8*softness+.20*seasoning)}
  </g>
  {#if step===8}{@render sourcePlate()}{/if}
  {#each tomatoes as w (w.i)}
    {@const spun=swivel(w.x,w.y,twist)}
    {@const where=world({x:146+dx,y:120+dy,k:1,a},spun.x,spun.y-12*kick)}
    {@const t=step===8?pourTime(w.x):1}
    {@const from=world(source,w.x*.91,w.y*.79)}
    {@const spot=step===8?slide(t,from,world(source,79,.24*w.y),where):where}
    {#if step===9 || trip>0}<g transform="translate({spot.x} {spot.y}) rotate({w.angle+a+twist*5+(1-t)*source.a-12*kick}) scale({mix(.65,.94,t)})">{@render wedge(softness)}</g>{/if}
  {/each}
  {#if step===8}
    {@render oilBottle(p)}{@render fryingSpoon()}
    <g opacity={ease(stir,.08,.23)}>{@render clock(263,51,'3 min',stir)}</g>
  {:else}
    {#each salts as s,i (s.x)}
      {@const at=.008+i*.17}
      {#if p>=at && seasoning<1}<g transform="translate({dx} {dy}) rotate({a} 146 120)" opacity={1-seasoning}>{@render powder(part(p,at,at+.178),s.x,119,s.color,s.small)}</g>{/if}
    {/each}
    <g opacity={ease(p,.51,.61)}>{@render clock(263,51,'1 min',toss)}</g>
  {/if}
{:else if step===10}
  {@render burner(.65)}<Skillet/>
  <g transform="translate(146 120)">{@render juice(1)}</g>
  {@render sourcePlate()}
  {#each tomatoes as w (w.i)}
    {@const s=layout[2*w.i+1]}
    {@const pos=swivel(w.x,w.y,turn8+turn9+2.3*stir)}
    <g transform="translate({146+mix(pos.x,s.x,combine)} {120+mix(pos.y,s.y,combine)}) rotate({mix(w.angle+5*(turn8+turn9),s.angle,combine)}) scale({mix(.94,.82,combine)})">{@render wedge(1)}</g>
  {/each}
  {#each eggSites as e (e.i)}
    {@const s=layout[2*e.i]}
    {@const t=pourTime(e.x)}
    {@const pos=swivel(foldedX(e.x),e.y,2.3*stir)}
    {@const to={x:146+mix(pos.x,s.x,combine),y:120+mix(pos.y,s.y,combine)}}
    {@const spot=slide(t,world(source,.86*foldedX(e.x),.83*e.y),world(source,79,.24*e.y),to)}
    {#if trip>0}<g transform="translate({spot.x} {spot.y}) rotate({mix(e.angle+source.a*(1-t),s.angle,combine)}) scale({mix(.65,mix(.9,.77,combine),t)})">{@render curd(e.i)}</g>{/if}
  {/each}
  {@render fryingSpoon()}
  <g opacity={ease(stir,.09,.24)}>{@render clock(263,51,'2 min',stir)}</g>
  {#if stir>.5}<g opacity={ease(stir,.5,.9)*.69}>{@render steam(141,88,stir)}</g>{/if}
{:else if step===11}
  {@const dip=ease(p,.018,.213)}
  {@const liftSpoon=ease(p,.235,.498)}
  {@const sample=ease(p,.19,.243)}
  {@const exit=ease(p,.43,.552)}
  {@render burner(.62)}<Skillet/>
  <g transform="translate(146 120)">{@render juice(1)}{@render finished()}</g>
  <g opacity=".55">{@render steam(140,90,p)}</g>
  {#if exit<1}<g transform="translate({193-39*dip+82*liftSpoon} {65+58*dip-68*liftSpoon-32*exit}) rotate({-17+13*liftSpoon}) scale(.83)" opacity={1-exit}>
    {@render spoon()}
    {#if sample>0}<g transform="scale({sample})"><ellipse rx="11" ry="4.7" transform="rotate(-20)" fill="#d77243" stroke="none"/><g transform="translate(0 -.5) rotate(-17) scale(.39)">{@render curd(2)}</g></g>{/if}
  </g>{/if}
  {#if p>.58}<g opacity={1-ease(p,.90,.986)}>{@render powder(part(p,.58,.914),151,119,'#fff9e6',true)}</g>{/if}
{:else if step===12}
  {@const plateFlow=ease(p,.596,.844)}
  {@const panDrain=ease(p,.543,.792)}
  {@const garnishTip=ease(p,.024,.104)-ease(p,.286,.36)}
  {@const bowlOut=ease(p,.289,.368)}
  <g opacity={1-ease(lift,0,.28)}>{@render burner(.62*(1-lift))}</g>
  {#if lift>0}<g transform="translate({dishX} 150)"><g transform="scale(1.54 1.59)">{@render plate()}</g><g transform="translate(65 -1) scale(.93)">{@render rice()}</g><g transform="translate(-48 -3) scale(.87 .99)">{@render juice(plateFlow)}</g></g>{/if}
  {#if plateFlow>0 && panDrain<1}
    {@const lip=world(pan,-94,4)}
    <path d="M{lip.x} {lip.y} Q{lip.x-10} {lip.y+14} {dishX-45} 147" fill="none" stroke="#cd633a" stroke-width={5*Math.sin(Math.PI*panDrain)}/>
  {/if}
  <g transform="translate({pan.x} {pan.y}) rotate({pan.a}) scale({pan.k})">{@render panBody()}{@render juice(1-panDrain)}</g>
  {#each layout as s (s.i)}
    {@const t=serveTime(s.x)}
    {@const spot=servingSpot(s.x,s.y,t)}
    <g transform="translate({spot.x} {spot.y}) rotate({s.angle+pan.a*(1-t)}) scale({mix(pan.k,.94,t)*(s.egg?.77:.82)})">{@render food(s.egg,s.food)}</g>
  {/each}
  {#if bowlOut<1}
    <g transform="translate({135-74*bowlOut} {56-34*bowlOut}) rotate({44*garnishTip}) scale(.42) translate(-71 0)">
      {@render bowl()}
      {#each garnish as g (g.i)}
        {#if p<.097+.009*g.i}<g transform="translate({48*g.x+10*garnishTip} {10*g.y}) rotate({g.angle}) scale(1.24)">{@render ring(1+g.i%2)}</g>{/if}
      {/each}
    </g>
  {/if}
  {#each garnish as g (g.i)}
    {@const at=.097+.009*g.i}
    {#if p>=at}
      {@const fall=part(p,at,at+.091)}
      {@const base=layout[(g.i*11)%25]}
      {@const spot=servingSpot(base.x+g.x*3,base.y-2,serveTime(base.x))}
      <g transform="translate({mix(135,spot.x,fall)} {mix(56,spot.y,fall*fall)}) rotate({g.angle+51*fall}) scale({.83*mix(pan.k,.95,serveTime(base.x))})">{@render ring(g.i%4===0?0:1+g.i%2)}</g>
    {/if}
  {/each}
  {#if plateFlow>.5}<g opacity={ease(plateFlow,.5,1)*.70}>{@render steam(dishX+64,124,p)}{@render steam(dishX-50,118,p)}</g>{/if}
{/if}
