<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { peeledOnion } from './OnionPrep.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { board, bowl, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { oil } from './BeefBourguignonFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { sprinkle, ring, rings, rangeClock } from './KoshariFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const edges=[167,180,189,198,207,216,231];
  const cuts=edges.length-2;
  const dust=sites(32);
  const panSpots=[[-48,-8],[-44,-9],[-15,-10],[-11,-11],[22,-9],[26,-10],[50,3],[54,2],[-33,8],[-29,7],[6,9],[10,8]];
  const dishSpots=[[-27,-5],[-31,1],[-28,7],[-20,4],[-3,-7],[1,0],[3,7],[-5,4],[22,-6],[29,-1],[21,7],[26,5]];
  const boardX=(i:number)=>57+i*35;
  function grip(n:number,f:number,removing:boolean){
    const k=2*n;
    const fromX=removing?181+panSpots[k][0]*.78:76+dishSpots[k][0];
    const fromY=removing?123+panSpots[k][1]*.83:104+dishSpots[k][1];
    const toX=removing?76+dishSpots[k][0]:181+panSpots[k][0]*.78;
    const toY=removing?104+dishSpots[k][1]:123+panSpots[k][1]*.83;
    const move=ease(f,.23,.72);
    return {x:mix(fromX,toX,move),y:mix(fromY,toY,move)-36*Math.sin(Math.PI*move),move};
  }
</script>

{#snippet bulb()}
  <g transform="translate(199 111) rotate(90) scale(.83) translate(-148 -115)">{@render peeledOnion()}</g>
{/snippet}
{#snippet slice()}
  {@const t=cuts*part(p,.035,.68)}
  {@const n=Math.min(cuts-1,Math.floor(t))}
  {@const f=t-n}
  {@const done=n+Number(f>=.52)}
  {@const apart=ease(p,.71,.96)}
  {@render board()}
  {#if done<cuts}
    <clipPath id="{id}-rest"><rect x={edges[done]} y="70" width="75" height="84"/></clipPath>
    <g clip-path="url(#{id}-rest)">{@render bulb()}</g>
  {/if}
  {#each edges.slice(1) as right,i (right)}
    {#if i<done || done===cuts}
      {@const at=Math.min(i,cuts-1)}
      {@const move=ease(t-at,.52,.99)}
      {@const mid=(edges[i]+right)/2}
      {@const x=mix(mid,boardX(i),move)}
      {@const y=mix(111,120,move)-8*Math.sin(Math.PI*move)}
      <clipPath id="{id}-slice{i}"><rect x={edges[i]} y="73" width={right-edges[i]} height="79"/></clipPath>
      {#if move<1}<g transform="translate({x-mid} {y-111})" opacity={1-ease(move,.17,.59)}><g clip-path="url(#{id}-slice{i})">{@render bulb()}</g></g>{/if}
      <g opacity={ease(move,.17,.59)}>
        {#each [false,true] as inner (inner)}
          {@const r=rings[i*2+Number(inner)]}
          <g transform="translate({x+(inner?5:0)*apart} {y+(inner?23:-14)*apart}) scale({r.size*mix(.32,1,move)} {r.size*mix(2.6,1,move)})">{@render ring(r.i)}</g>
        {/each}
      </g>
    {/if}
  {/each}
  {#if p<.74}
    {@const down=ease(f,.055,.52)-ease(f,.59,.85)}
    {@const edge=mix(edges[n+1],edges[Math.min(cuts,n+2)],ease(f,.84,1))}
    <g opacity={1-ease(p,.675,.74)}><ChefKnife transform="translate({edge} {80+63*down}) rotate({-40-52*down}) scale(.72) translate(48 22)"/></g>
  {/if}
{/snippet}
{#snippet flourRings()}
  {@const load=part(p,.18,.51)}
  {@const toss=part(p,.5,.75)}
  {@const lift=ease(p,.74,.85)}
  {@const shaking=ease(p,.82,.86)-ease(p,.94,.98)}
  {@const dx=shaking*6*Math.sin(p*130)}
  {@const y=139-35*lift}
  {@const bowlLift=7*Math.sin(toss*2*Math.PI)}
  {#if load<1}<g transform={tipPose(load,130,83,49,67)} opacity={1-ease(load,.81,1)}>{@render plate()}</g>{/if}
  <g transform="translate(193 {139-bowlLift}) scale(.98 .83)">{@render bowl()}
    <path d="M-59 2 Q-56 -6 -37 -5 Q-17 -13 -3 -12 Q13 -17 29 -6 Q47 -8 60 2 Q31 15 0 12 Q-36 13 -59 2Z" fill="#f2e7d0" stroke="#c5b799" stroke-width="1.1"/>
    {#each dust as d (d.i)}<ellipse cx={d.x*49} cy={d.y*7} rx="1.5" ry=".8" fill="#d5c6a9" stroke="none"/>{/each}
  </g>
  {#if lift>0}<g transform="translate({193+dx} {y}) scale(.77 .67)" opacity={ease(lift,0,.4)}>{@render sieve()}</g>{/if}
  {#each rings as r (r.i)}
    {@const bounce=Math.abs(Math.sin(toss*2*Math.PI))*(18+4*(r.i%4))}
    {@const x=193+dishSpots[r.i][0]*1.17+dx}
    {@const yy=mix(137+dishSpots[r.i][1]*.88-bounce-bowlLift,y+dishSpots[r.i][1]*.81,lift)}
    <g transform="{feedPose(load,130,83,49,dishSpots[r.i][0]/38,dishSpots[r.i][1]/11,r.i/11,x,yy)} rotate({(r.i%3-1)*11+23*Math.sin(toss*2*Math.PI)}) scale({r.size*.90})">{@render ring(r.i,ease(p,.46,.74))}</g>
  {/each}
  {#if load<.97}<g opacity={1-ease(load,.47,.97)}>{@render sprinkle(part(p,.01,.20),79,83,'#fff9e6')}</g>{/if}
  {#if shaking>0}{#each dust as d (d.i)}
    {@const g=(p*6+d.i*.29)%1}
    <circle cx={193+29*d.x+dx*(1-g)} cy={y+23+15*g} r={1.35-.45*g} fill="#f4ead7" stroke="#c2b599" stroke-width=".45" opacity={shaking*(1-g*.55)}/>
  {/each}{/if}
{/snippet}

{#snippet oilPan(amount:number,hot:number)}
  {@render burner(146,170,hot*.86)}<Skillet/>
  <g transform="translate({159-13*amount} 120) scale(1.03 1.36)">{@render oil(amount)}</g>
  {#if hot>0 && amount>.4}<path d="M82 119q10 -4 23 -4m44 19q17 1 32 -3m8 -19 11 2" fill="none" stroke="#fff0ad" stroke-width="1.8" opacity={hot*(.58+.18*Math.sin(p*18))} transform="translate({2*Math.sin(p*18)} 0)"/>{/if}
{/snippet}
{#snippet fry(removing:boolean)}
  {@const time=6*part(p,.025,removing?.94:.60)}
  {@const n=Math.min(5,Math.floor(time))}
  {@const f=time-n}
  {@const stir=removing?0:part(p,.60,.965)}
  {@const turn=Math.sin(stir*4*Math.PI)}
  {@const brown=removing?1:ease(p,.60,.965)}
  {@const g=grip(n,f,removing)}
  <g transform="translate(181 123) scale(.78 .83) translate(-146 -120)">{@render oilPan(1,1)}</g>
  {#if removing}<g transform="translate(72 105) scale(.70 .68)">{@render plate()}</g>
  {:else}<g transform="translate(76 105) scale(.60 .64)">{@render sieve()}</g>{/if}
  {#each rings as r (r.i)}
    {@const gf=grip(r.slice,part(time-r.slice),removing)}
    {@const k=2*r.slice}
    {@const from=dishSpots[r.i]}
    {@const dest=panSpots[r.i]}
    {@const pos=removing?1-gf.move:gf.move}
    {@const x=gf.x+mix(from[0]-dishSpots[k][0],(dest[0]-panSpots[k][0])*.78,pos)+8*turn*(dest[1]/13)}
    {@const y=gf.y+mix(from[1]-dishSpots[k][1],(dest[1]-panSpots[k][1])*.83,pos)-3*turn*(dest[0]/60)}
    <g transform="translate({x} {y}) rotate({9*(r.i%3-1)+turn*12}) scale({r.size*(.83-.06*brown)})">{@render ring(r.i,1,brown)}</g>
    {#if !removing && pos===1 && p<.92}
      {@const rise=(p*6+r.i*.37)%1}
      <g fill="none" stroke="#ffebac" stroke-width="1.25" opacity={.77*(1-rise)}><ellipse cx={x-8} cy={y-2*rise} rx={1.5+rise*2.7} ry={.8+rise}/><circle cx={x+10} cy={y+1-rise} r={1.3+rise*.6}/></g>
    {/if}
  {/each}
  {#if time<6}
    {@const raise=(1-ease(f,.01,.19))+ease(f,.74,.96)}
    {@const next=grip(Math.min(5,n+1),0,removing)}
    {@const reset=ease(f,.78,1)}
    <g transform="translate({mix(g.x,next.x,reset)} {mix(g.y,next.y,reset)-22*raise-2}) scale(.66)" opacity={1-(n===5?ease(f,.78,1):0)}>{@render tongs(1-ease(f,.12,.23)+ease(f,.72,.83))}</g>
  {/if}
  {#if !removing && stir>0}
    {#if stir<1}<g opacity={ease(stir,0,.06)-ease(stir,.94,1)}><WoodenSpoon x={181+38*turn} y={122+7*Math.cos(stir*4*Math.PI)} angle={22+14*turn}/></g>{/if}
    {@render rangeClock(59,47,'15–20 min',stir)}
  {/if}
{/snippet}
{#if step===14}{@render slice()}
{:else if step===15}{@render flourRings()}
{:else if step===16}{@render oilPan(ease(p,.06,.27)*(.56+.44*ease(p,.27,.87)),ease(p,.02,.78))}{@render oilBottle(p)}
{:else if step===17 || step===18}{@render fry(step===18)}{/if}
