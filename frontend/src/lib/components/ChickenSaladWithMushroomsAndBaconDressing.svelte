<svelte:options namespace="svg" />

<script lang="ts">
  import { board, bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import { shallot as bulb } from './ChickenParmentierFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { beat } from './PancakeBatter.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { season } from './LiegeoiseSaladFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { shred, shallot, dressing } from './ChickenSaladWithMushroomsAndBaconFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const xs=Array.from({length:11},(_,i)=>-50+10*i);
  const ys=[-15,-4,4,15];
  const cuts=[107,115,137,145];
  const portions=[{x:44,to:124,color:'#f4e3a8',size:1.04},{x:120,to:163,color:'#fff6dc',size:1.2},{x:195,to:188,color:'#c69b42',size:.77},{x:266,to:207,color:'#c79b57',size:.79}];
  const pinches=sites(12);
  const shreds=sites(24).map(s=>({...s,kind:'chicken',key:'c'+s.i}));
  const dice=sites(17).map(s=>({...s,kind:'shallot',key:'s'+s.i}));
  const pieces=[...shreds,...dice].sort((a,b)=>a.y-b.y);
</script>

{#snippet cream(j:number)}
  {#if j===3}<ellipse rx="18" ry="4.8" fill={portions[j].color} stroke="#ae824a" stroke-width="1"/>
  {:else}
    <path d="M-18 2q-3 -5 5 -7q7 -1 9 -7q2 5 10 5q9 0 11 5q6 5 -2 7q-14 3 -29 0Z" fill={portions[j].color} stroke={['#c5ad79','#c9bea4','#9d7837'][j]} stroke-width="1.25"/>
    <path d="M-11 -.4q3 -4 9 -4q5 -1 6 -3" fill="none" stroke={j===2?'#e4bf64':'#fff9e6'} stroke-width="1.5"/>
    {#if j===2}<path d="M-8 1h.5 m6 -3 h.3 m7 3 h.5" fill="none" stroke="#987433" stroke-width="1.3"/>{/if}
  {/if}
{/snippet}
{#snippet mixingBowl()}<g transform="translate(164 130) scale(1.37 1)">{@render bowl()}</g>{/snippet}
{#snippet sauce()}<g transform="translate(164 130) scale(1.33 1.03)">{@render dressing()}</g>{/snippet}
{#snippet specks(amount:number)}
  {#each pinches as s (s.i)}<circle cx={164+s.x*61} cy={129+s.y*9.5} r={s.i%3===0?1.12:.9} fill="#68513f" stroke="none" opacity={amount}/>{/each}
{/snippet}

{#if step===5}
  {@const along=4*part(p,.035,.35)}
  {@const across=9*part(p,.42,.94)}
  {@const turned=ease(p,.35,.42)}
  {@const phase=turned<1?along:across}
  {@const n=Math.min(turned<1?3:8,Math.floor(phase))}
  {@const f=phase-n}
  {@const down=ease(f,.06,.47)-ease(f,.55,.81)}
  {@const shift=ease(f,.81,1)}
  {@render board()}
  <defs><g id="{id}-bulb" transform="scale(2 1)">{@render bulb()}</g></defs>
  {#each [111,141] as cy,h (cy)}
    {#each ys.slice(0,-1) as y,r (y)}
      {@const gap=r===0?-3*ease(along,h*2+.47,h*2+.80):r===2?3*ease(along,h*2+1.47,h*2+1.80):0}
      {#each xs.slice(0,-1) as x,c (x)}
        {@const hit=Math.min(c,8)+.47}
        {@const apart=ease(across,hit,hit+.36)}
        {@const drift=(h*3+r*5+c*3)%7-3}
        <clipPath id="{id}-dice{h}-{r}-{c}"><rect {x} {y} width="10" height={ys[r+1]-y}/></clipPath>
        <g transform="translate({160+((c-9)*3+drift)*apart} {cy+gap+((r-1)*2.1+drift*.75)*apart}) rotate({(drift*6)*apart} {x+5} {y+4})">
          <use href="#{id}-bulb" clip-path="url(#{id}-dice{h}-{r}-{c})"/>
        </g>
      {/each}
    {/each}
  {/each}
  {#if p<.986}
    {@const col=Math.min(8,Math.floor(across))}
    {@const tipX=mix(110,160+mix(xs[col+1],xs[Math.min(9,col+2)],ease(across-col,.81,1)),turned)}
    {@const tipY=mix(mix(cuts[Math.min(3,n)],cuts[Math.min(3,n+1)],shift),161,turned)-24*(1-down)}
    <g opacity={1-ease(p,.94,.986)}>
      <ChefKnife transform="translate({tipX} {tipY}) rotate({mix(-15,-105,turned)}) scale({mix(1.28,.86,turned)}) translate(48 22)"/>
    </g>
  {/if}
{:else if step===6}
  {@const t=4*part(p,.035,.61)}
  {@const stir=part(p,.61,.97)}
  {@const blend=ease(stir,.1,.79)}
  {@render mixingBowl()}
  {#each portions as v,j (v.x)}
    {@const f=part(t,j,j+1)}
    {@const reach=ease(f,.01,.28)}
    {@const tip=ease(f,.2,.4)}
    {@const released=ease(f,.38,.72)}
    {@const leave=ease(f,.77,1)}
    {@const sign=j<2?1:-1}
    {@const x=mix(v.x,v.to,reach)}
    {@const y=53-9*Math.sin(Math.PI*reach)}
    {@const rim=j===3?0:20*sign}
    {#if leave<1}<g transform="translate({x} {y-55*leave}) rotate({sign*55*tip})" opacity={1-leave}>
      {#if j===3}<g transform="scale(.73) translate(27 25)">{@render measuringCup(.7*(1-released),v.color)}</g>
      {:else}<g transform="translate({-rim} 0) scale(.34 .42)">{@render bowl()}</g>
        {#if released<1}<g transform="translate({-rim*(1-released)} {-1}) scale({v.size*(1-released)} {.72*(1-released)})">{@render cream(j)}</g>{/if}
      {/if}
    </g>{/if}
    {#if j===3 && f>.38 && f<.77}
      {@const head=part(f,.38,.49)}
      {@const tail=part(f,.64,.77)}
      <path d="M{x} {y}Q{x-4} 81 {v.to-2} 128" stroke={v.color} stroke-width="4.3" fill="none" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>
    {/if}
    {#if released>0 && blend<1}
      {@const landed=j===3?1:ease(f,.45,.77)}
      <g transform="translate({v.to+(j%2?1:-1)*10*Math.sin(stir*16)*blend} {mix(y+3,130,landed*landed)}) scale({v.size*Math.sqrt(released)*(1+.43*landed)} {v.size*Math.sqrt(released)*(1-.32*landed)})" opacity={1-blend}>{@render cream(j)}</g>
    {/if}
  {/each}
  {#if blend>0}<g opacity={blend}>{@render sauce()}</g>{/if}
  {#if stir>0 && stir<1}<path d="M111 128q18 -8 48 -4t48 -1 M143 135q11 3 28 1" stroke="#fff0c8" stroke-width="2.3" fill="none" opacity={Math.sin(Math.PI*stir)}/>{/if}
  {@render beat(164,127,stir)}
{:else if step===7}
  {@const dip=ease(p,.02,.12)}
  {@const rise=ease(p,.14,.29)}
  {@const add=part(p,.62,.86)}
  {@const drop=ease(add,.28,.69)}
  {@const stir=part(p,.83,.98)}
  {@render mixingBowl()}{@render sauce()}{@render specks(ease(p,.49,.64))}
  {#if rise<1}<g transform="translate({153+51*rise} {130-44*(1-dip)-154*rise}) scale(.83)">{@render spoon()}
    {#if dip>.88}<ellipse cy="-1.6" rx="9.6" ry="4.1" transform="rotate(-20)" fill="#ecdba8" stroke="#c2ac82" stroke-width=".7"/>{/if}
  </g>{/if}
  {@render season(part(p,.285,.48),151,129)}{@render season(part(p,.435,.64),181,130,true)}
  {#if add>0 && add<1}
    {@const leave=ease(add,.68,1)}
    <g transform="translate({167+29*leave} {68-35*leave}) rotate({-27*ease(add,.05,.38)}) scale(.74)" opacity={1-leave}>{@render spoon()}
      <g transform="scale({.53*(1-drop)})">{@render cream(2)}</g>
    </g>
  {/if}
  {#if drop>0 && stir<1}<g transform="translate({166-4*drop} {mix(66,128,drop*drop)}) scale({.55*drop})" opacity={1-ease(stir,.06,.86)}>{@render cream(2)}</g>{/if}
  {@render beat(164,128,stir)}
{:else if step===8}
  {@const tip=ease(p,.04,.16)}
  {@const clear=ease(p,.42,.55)}
  {@const fold=part(p,.48,.96)}
  {@const a=fold*Math.PI*4}
  {@const sx=146-180*clear}
  {@const sy=69-33*clear}
  {@const rad=tip*25*Math.PI/180}
  {@render mixingBowl()}{@render sauce()}{@render specks(1)}
  {#if clear<1}<g transform="translate({sx} {sy}) rotate({25*tip}) scale(.69 .72) translate(-79 0)">{@render plate()}</g>{/if}
  {#each pieces as s (s.key)}
    {@const isChicken=s.kind==='chicken'}
    {@const start=.11+.008*(isChicken?s.i:10+s.i)}
    {@const slide=1-ease(p,start-.084,start)}
    {@const fall=part(p,start,start+.11)}
    {@const dx=((isChicken?-69:-32)+17*s.x)*slide}
    {@const dy=5*s.y*slide}
    {@const group=(isChicken?-.28:.44)*(1-ease(fold,.04,.74))}
    {@const px=(s.x*(.72+.21*fold)+group)}
    {@const py=s.y*(.67+.27*fold)}
    {@const bump=16*Math.max(0,Math.sin(a+s.x*1.6))*Math.sin(Math.PI*fold)}
    {@const tx=164+76*(px*Math.cos(a)-py*Math.sin(a))}
    {@const ty=128+10.5*(px*Math.sin(a)+py*Math.cos(a))-bump}
    <g transform="translate({mix(sx+dx*Math.cos(rad)-dy*Math.sin(rad),tx,fall)} {mix(sy+dx*Math.sin(rad)+dy*Math.cos(rad),ty,fall*fall)}) rotate({s.angle+25*tip*(1-fall)+15*Math.sin(a)}) scale({mix(.62,.95,fall)})">
      {#if isChicken}{@render shred(ease(fold,.09,.76))}{:else}{@render shallot(s.i)}{/if}
    </g>
  {/each}
  {#if fold>0 && fold<1}
    {@const dip=ease(fold,0,.09)-ease(fold,.90,1)}
    <g opacity={dip}><WoodenSpoon x={164+58*Math.cos(a)} y={127+9*Math.sin(a)-27*(1-dip)-6*Math.max(0,Math.sin(a))} angle={17+24*Math.sin(a)}/></g>
  {/if}
{/if}
