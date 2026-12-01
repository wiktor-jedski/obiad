<svelte:options namespace="svg" />
<script lang="ts">
  import Cooker from './BlackBeansHotpotCooker.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { spoon, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { steam, oilBottle } from './ChickenCouscousTools.svelte';
  import { veg,fibers,vegetable,strand,pourStock,pile,grain } from './VenezuelanShreddedBeefFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bubbles=[[-53,-3],[-32,4],[-14,-8],[6,9],[26,-4],[45,3],[57,-1]];
  const measures=[{type:'worcester',color:'#553321'},{type:'worcester',color:'#553321'},{type:'purée',color:'#af392a'},{type:'ketchup',color:'#c5442e'},{type:'cumin',color:'#98652f'}];
  function spot(x:number,y:number,angle:number,rx:number,ry:number){return {x:160+rx*(x*Math.cos(angle)-y*Math.sin(angle)),y:96+ry*(y*Math.cos(angle)+x*Math.sin(angle))};}
</script>

{#snippet oil(amount:number,hot=0)}
  {#if amount>0}<g transform="translate(161 98) scale({Math.sqrt(amount)})"><path d="M-48 2Q-53 -5 -27 -7Q-12 -10 8 -6Q24 -7 42 -4Q53 -.4 42 3Q28 9 9 6Q-10 5 -19 7Q-43 9 -48 2Z" fill="#d5b04e" stroke="#aa8c42" stroke-width="1.2"/><path d="M-35 .6q10 -4 23 -4m19 7q13 1 24 -3" fill="none" stroke="#f9df92" stroke-width="1.4"/>{#if hot>0}<path d="M-29 .5q7 -3 13 -2m22 3q8 1 13 -1" fill="none" stroke="#fff0ab" stroke-width="1.8" opacity={hot}/>{/if}</g>{/if}
{/snippet}
{#snippet sauce(liquid:number,coat:number)}
  {#if liquid>0}<g transform="translate(160 96) scale({Math.sqrt(liquid)})"><ellipse rx="76" ry="17.5" fill={`hsl(${26-12*coat} ${49+9*coat}% ${47-8*coat}%)`} stroke="#935336" stroke-width="1.2"/><path d="M-63 -3q12 -6 22 -6m71 19q12 -1 20 -4" stroke="#dc9866" stroke-width="1.5" fill="none"/></g>{/if}
{/snippet}
{#snippet vegetables(soft:number,swirl=0)}
  {#each veg as v (v.i)}
    {@const s=spot(v.x,v.y,swirl,59,12)}
    <g transform="translate({s.x} {s.y}) rotate({v.angle*.54+8*Math.sin(swirl)}) scale(.79 .67)">{@render vegetable(v.i%3,soft,v.i)}</g>
  {/each}
{/snippet}
{#snippet meat(coat:number,swirl=0,amount=1)}
  {#each fibers as v (v.i)}{#if v.i<fibers.length*amount}
    {@const s=spot(v.x,v.y,swirl,56,12)}
    <g transform="translate({s.x} {s.y-2-2*coat*(1-v.x*v.x)}) rotate({v.angle*.72+9*Math.sin(swirl)}) scale(.79 {.77+.24*coat})">{@render strand(v.i,coat)}</g>
  {/if}{/each}
  {#each [4,9,16,20,25] as i (i)}{#if i<veg.length*amount}
    {@const s=spot(veg[i].x,veg[i].y,swirl,58,12)}
    <g transform="translate({s.x} {s.y}) rotate({veg[i].angle*.55}) scale(.54 .49)">{@render vegetable(i%3,1,i)}</g>
  {/if}{/each}
{/snippet}
{#snippet simmer(t:number,strength=1)}
  {#each bubbles as b,i (b)}
    {@const f=(t*4+.27*i)%1}
    <ellipse cx={160+b[0]} cy={96+b[1]-1.4*f} rx={1+2.7*f} ry={.65+1.5*f} stroke="#f0bc88" fill="none" stroke-width="1.1" opacity={strength*(1-f)}/>
  {/each}
{/snippet}
{#snippet stir(t:number,opacity:number)}
  {#if opacity>0}<g opacity={opacity}><WoodenSpoon x={161+43*Math.sin(t)} y={97-5.8*Math.cos(t)-24*(1-opacity)} angle={19+14*Math.sin(t)}/></g>{/if}
{/snippet}
{#snippet heatOil()}
  {@const loaded=ease(p,.12,.33)-ease(p,.39,.56)}
  {@const tilt=ease(p,.34,.47)-ease(p,.62,.75)}
  {@const hot=ease(p,.70,.955)}
  <Cooker display={p<.07?'OFF':hot===1?'HOT':'SAUTÉ'}>{@render oil(ease(p,.45,.65),hot)}</Cooker>
  <g transform="translate(151 60) scale(.52) translate(-159 -120)" opacity={1-ease(p,.31,.39)}>{@render oilBottle(.30*part(p,.035,.43))}</g>
  {#if p<.80}<g transform="translate({151+38*ease(p,.69,.80)} {60-12*ease(p,.69,.80)}) rotate({-48*tilt}) scale(.85)" opacity={1-ease(p,.69,.8)}>{@render spoon()}{#if loaded>0}<ellipse rx={13*Math.sqrt(loaded)} ry={5.8*Math.sqrt(loaded)} fill="#d8af43" stroke="#a48a39" stroke-width=".9"/>{/if}</g>{/if}
  {#if p>.40 && p<.63}<path d="M147 64q-3 13 3 34" stroke="#e9c256" fill="none" stroke-width="3.4" pathLength="1" stroke-dasharray="{part(p,.40,.46)-part(p,.55,.63)} 2" stroke-dashoffset={-part(p,.55,.63)}/>{/if}
  {#if hot>0}<g transform="translate(154 95)" opacity={.60*hot} stroke="#d7b76c" fill="none"><path d="M-16 -5q-5 -6 -1 -12t0 -10 m18 21q-4 -5 0 -12t1 -9" stroke-width="1.5"/></g>{/if}
{/snippet}
{#snippet addVegetables()}
  {@const tilt=29*(ease(p,.05,.17)-ease(p,.50,.61))}
  {@const r=tilt*Math.PI/180}
  {@const leave=ease(p,.49,.63)}
  {@const soft=ease(p,.57,.97)}
  {@const swirl=soft*Math.PI*2}
  <Cooker display={p<.12?'HOT':'SAUTÉ'}>{@render oil(1,1)}</Cooker>
  {#if p<.16}<g transform="translate(190 129)" opacity={1-ease(p,.11,.16)} stroke="#e2ac50" fill="none" stroke-width="2"><path d="M10 -9q5 6 0 12m4 -15q8 8 1 18"/></g>{/if}
  {#if leave<1}<g transform="translate({91-55*leave} {47-20*leave}) rotate({tilt}) scale(.58 .67)" opacity={1-leave}>{@render plate()}</g>{/if}
  {#each veg as v (v.i)}
    {@const at=.115+.0077*(26-v.i)}
    {@const slide=ease(p,at,at+.067)}
    {@const fall=part(p,at+.067,at+.193)}
    {@const sx=mix(-22+v.i%3*21+v.x*10,44,slide)}
    {@const sy=mix(v.y*6,0,slide)}
    {@const s=spot(v.x,v.y,swirl,59,12)}
    <g transform="translate({mix(91-55*leave+sx*Math.cos(r)-sy*Math.sin(r),s.x,fall)} {mix(47-20*leave+sx*Math.sin(r)+sy*Math.cos(r),s.y,fall*fall)}) rotate({mix(tilt+v.angle,v.angle*.54+8*Math.sin(swirl),fall)}) scale({mix(.49,.79,fall)} {mix(.45,.67,fall)})">{@render vegetable(v.i%3,soft,v.i)}</g>
  {/each}
  {@render stir(swirl,ease(p,.47,.59)-ease(p,.88,1))}
  {#if soft>0}<g opacity={.53*soft}>{@render steam(141,84,p)}</g>{/if}
{/snippet}
{#snippet addMeat()}
  {@const tilt=25*(ease(p,.04,.16)-ease(p,.53,.64))}
  {@const r=tilt*Math.PI/180}
  {@const leave=ease(p,.53,.68)}
  {@const swirl=ease(p,.55,.95)*Math.PI*2}
  <Cooker display="SAUTÉ">{@render oil(1,1)}{@render vegetables(1,swirl)}</Cooker>
  {#if leave<1}<g transform="translate({92-60*leave} {47-18*leave}) rotate({tilt}) scale(.68 .83)" opacity={1-leave}>{@render plate()}</g>{/if}
  {#each fibers as v (v.i)}
    {@const at=.10+.0056*(43-v.i)}
    {@const slide=ease(p,at,at+.085)}
    {@const fall=part(p,at+.085,at+.216)}
    {@const sx=mix(v.x*38,50,slide)}
    {@const sy=mix(v.y*9,0,slide)}
    {@const s=spot(v.x,v.y,swirl,56,12)}
    <g transform="translate({mix(92-60*leave+sx*Math.cos(r)-sy*Math.sin(r),s.x,fall)} {mix(47-18*leave+sx*Math.sin(r)+sy*Math.cos(r),s.y-2,fall*fall)}) rotate({v.angle*.72+tilt*(1-fall)+9*Math.sin(swirl)}) scale({mix(.66,.79,fall)} {mix(.66,.77,fall)})">{@render strand(v.i)}</g>
  {/each}
  {@render stir(swirl,ease(p,.46,.59)-ease(p,.90,.99))}
{/snippet}
{#snippet measure(k:number,t:number)}
  {@const m=measures[k]}
  {@const angle=-51*(ease(t,.06,.24)-ease(t,.67,.89))}
  {@const full=1-ease(t,.25,.60)}
  {@const x=163+(k%2?7:-7)}
  {@const y=55}
  {@const h=part(t,.25,.36)}
  {@const tail=part(t,.59,.69)}
  {#if t>0 && t<1}<g opacity={ease(t,0,.065)-ease(t,.88,1)}>
    {#if k===3}<g transform="translate({x} {y}) rotate({angle}) scale(.65) translate(27 25)">{@render measuringCup(.25*full,m.color)}</g>
    {:else}<g transform="translate({x+6} {y-2}) rotate({angle}) scale({k===2?.77:.66})">{@render spoon()}
      {#if full>0}<g transform="scale({Math.sqrt(full)})">
        {#if k===2}<path d="M-13 3q-2 -5 5 -8q1 -5 6 -4q5 -3 7 0q6 0 7 5q0 7 -10 8q-8 3 -15 -1Z" fill={m.color} stroke="#8e3227"/><path d="M-7 -2q4 -4 9 -3" fill="none" stroke="#d46c47" stroke-width="1.7"/>
        {:else if k===4}<path d="M-13 1q8 -11 15 -10q8 2 11 8q-5 7 -17 7Z" fill={m.color} stroke="#876137"/>{#each [-7,-2,3,7] as j (j)}<circle cx={j} cy={j%3-2} r=".95" fill="#d5a866" stroke="none"/>{/each}
        {:else}<ellipse rx="12.5" ry="5.1" fill={m.color} stroke="#4c3429" stroke-width="1" transform="rotate(-20)"/><path d="M-6 0l6 -2" fill="none" stroke="#a87b50" stroke-width="1.3"/>{/if}
      </g>{/if}
    </g>{/if}
    {#if k===2}
      {@const drop=part(t,.32,.61)}
      {#if drop>0 && drop<1}<path d="M-6 -4q2 -5 6 -4q5 1 6 7q0 6 -5 7q-6 1 -7 -3Z" transform="translate({x} {mix(y,95,drop*drop)})" fill={m.color} stroke="#9b362a"/>{/if}
    {:else if k===4}{#each [0,1,2,3,4,5,6,7,8] as i (i)}
      {@const drop=part(t,.26+i*.026,.42+i*.026)}
      {#if drop>0 && drop<1}<ellipse cx={x+(i%3-1)*3*drop} cy={mix(y,96,drop*drop)} rx="1.6" ry="1.1" fill={m.color} stroke="none"/>{/if}
    {/each}
    {:else if h>tail}<path d="M{x} {y}Q{x-4} 68 {x-4} 96" stroke={m.color} stroke-width={k===3?5.4:2.9} fill="none" pathLength="1" stroke-dasharray="{h-tail} 2" stroke-dashoffset={-tail}/>{/if}
  </g>{/if}
{/snippet}
{#snippet seasonSauce()}
  {@const stockTime=part(p,.012,.22)}
  {@const time=5*part(p,.218,.82)}
  {@const turn=ease(p,.80,.98)*Math.PI*2}
  {@const dark=ease(p,.45,.96)}
  <Cooker display="SAUTÉ">{@render oil(1)}{@render sauce(.99*ease(stockTime,.28,.74),dark)}{@render vegetables(1,turn)}{@render meat(dark,turn)}
    {#each measures as m,i (m)}
      {@const f=ease(time-i,.36,.72)}
      {#if f>0 && turn<6.28}<g transform="translate({158+(i%2?8:-6)} 96) scale({Math.sqrt(f)*(1-.85*part(turn,0,6.28))})" opacity={1-part(turn,0,6.28)}>
        {#if i===4}{#each [-6,-3,1,4,7] as x (x)}<circle cx={x} cy={x%3} r="1.6" fill={m.color} stroke="none"/>{/each}
        {:else}<path d="M-10 0q1 -4 7 -3q8 -3 14 0q1 5 -8 6q-8 1 -13 -3Z" transform="scale({i===3?1.5:.85} 1)" fill={m.color} stroke="none"/>{/if}
      </g>{/if}
    {/each}
  </Cooker>
  {@render pourStock(id+'-sauce',stockTime,170,54,164,97,1,.25,'1½ cups')}
  {#each measures as m,i (m)}{@render measure(i,part(time-i))}{/each}
  {@render stir(turn,ease(p,.78,.85)-ease(p,.955,1))}
{/snippet}
{#snippet simmerSauce()}
  {@const t=part(p,.02,.97)}
  {@const swirl=t*Math.PI*4}
  {@const dry=ease(p,.32,.60)}
  {@const splash=part(p,.59,.82)}
  {@const loosen=ease(splash,.30,.75)}
  <Cooker display="SIMMER">{@render sauce(.99-.59*dry+.54*loosen,1)}{@render vegetables(1,swirl)}{@render meat(1,swirl)}{@render simmer(t,.68)}</Cooker>
  <g opacity=".55">{@render steam(133,86,t)}</g>
  {@render stir(swirl,ease(p,.02,.10)-ease(p,.54,.60)+ease(p,.77,.84)-ease(p,.925,1))}
  {@render pourStock(id+'-splash',splash,181,54,177,96,.25,.15)}
  {@render clock(59,42,'2–3 min',t)}
{/snippet}
{#snippet tasteAndServe()}
  {@const dip=ease(p,.025,.10)}
  {@const lift=ease(p,.115,.22)}
  {@const set=part(p,.215,.49)*2}
  {@const shift=ease(p,.47,.60)}
  {@const cx=mix(160,77,shift)}
  {@const cy=mix(96,87,shift)}
  {@const size=mix(1,.68,shift)}
  {@const time=2*part(p,.59,.965)}
  {@const donated=(ease(time,.10,.20)+ease(time,1.10,1.20))*.27}
  <g transform="translate({cx} {cy}) scale({size}) translate(-160 -96)"><Cooker display="WARM">{@render sauce(.94-donated*.3,1)}{@render vegetables(1)}{@render meat(1,0,1-donated)}{@render simmer(p,.42)}</Cooker></g>
  {#if p<.235}<g transform="translate({mix(199,162,dip)+43*lift} {mix(53,96,dip)-51*lift}) rotate({-12-10*lift}) scale(.80)" opacity={1-ease(p,.195,.235)}>{@render spoon()}{#if p>.09}<ellipse rx={10*ease(p,.09,.13)} ry="3.6" fill="#9d5033" stroke="none" transform="rotate(-18)"/>{/if}</g>{/if}
  {#each [0,1] as i (i)}
    {@const t=part(set-i)}
    {#if t>0 && t<1}<g opacity={ease(t,0,.14)-ease(t,.84,1)} transform="translate(0 1)">{@render shaker(158+6*i,i===1,t)}</g>
      {#each [0,1,2,3,4,5,6,7] as j (j)}
        {@const f=part(t,.15+.056*j,.37+.056*j)}
        {#if f>0}<g transform="translate({158+i*6+(j%4-1.5)*6*f} {mix(62,95+j%3*2,f*f)})" opacity={1-ease(t,.85,1)}>{@render grain(i===1?2:1)}</g>{/if}
      {/each}
    {/if}
  {/each}
  {#if shift>0}<g transform="translate({222+103*(1-shift)} 133) scale(.91 1.25)" opacity={shift}>{@render plate()}</g>{/if}
  {#each [0,1] as i (i)}
    {@const f=part(time-i)}
    {@const scoop=ease(f,.10,.20)}
    {@const move=ease(f,.20,.63)}
    {@const tip=ease(f,.63,.75)}
    {@const back=ease(f,.80,1)}
    {@const x=mix(76,214+i*14,move)}
    {@const y=mix(88,116+i*6,move)-29*Math.sin(Math.PI*move)}
    {#if tip>0}<g transform="translate({214+i*14} {128+i*4}) rotate({i?5:-5}) scale({.59*Math.sqrt(tip)} {.71*Math.sqrt(tip)})">{@render pile(1)}</g>{/if}
    {#if p>=.59 && time>=i && (time<i+1 || (i===1 && p<.99))}
      <g transform="translate({mix(x,76,back)} {mix(y-17*(1-ease(f,0,.10)),69,back)-20*Math.sin(Math.PI*back)}) rotate({25*tip*(1-back)}) scale(.85) translate(11 0)" opacity={1-ease(p,.965,.99)}>
        <KitchenLadle full={scoop*(1-tip)} liquid="#9e5337"/>
        {#if scoop>0 && tip<1}<g transform="translate(-11 -4) scale({.24*Math.sqrt(scoop*(1-tip))} {.40*Math.sqrt(scoop*(1-tip))})">{@render pile(1)}</g>{/if}
      </g>
    {/if}
  {/each}
  {#if time>.74}<g opacity={.62*ease(time,.74,.91)}>{@render steam(215,118,p)}</g>{/if}
{/snippet}

{#if step===19}{@render tasteAndServe()}
{:else}<g transform="translate(160 94) scale(1.13) translate(-160 -94)">
  {#if step===14}{@render heatOil()}{:else if step===15}{@render addVegetables()}{:else if step===16}{@render addMeat()}{:else if step===17}{@render seasonSauce()}{:else if step===18}{@render simmerSauce()}{/if}
</g>{/if}
