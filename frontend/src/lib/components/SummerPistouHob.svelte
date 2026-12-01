<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import {burner,measuringCup} from './CarbonaraFood.svelte';
  import {steam,oilBottle} from './ChickenCouscousTools.svelte';
  import {clock} from './BlackBeanMeatStewFeijoadaFood.svelte';
  import {bubbling} from './BeefPumpkinStewFood.svelte';
  import {plate} from './PierogiFood.svelte';
  import {stream} from './OssobucoFood.svelte';
  import {part,ease,mix,bowl} from './ZucchiniKitchen.svelte';
  import {sites} from './MejadraKitchen.svelte';
  import {vegetables,morsel,broth,surface,pistou,orbit,paste,gold,type Kind,type Vegetable} from './SummerPistouFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const base=vegetables.filter(s=>s.kind==='leek'||s.kind==='courgette');
  const additions:Kind[]=['cannellini','pod','tomato'];
  const batches=additions.map((kind,k)=>({kind,pieces:vegetables.filter(s=>s.kind===kind),held:k===0?4:k===2?8:0,x:55+k*104}));
  const plateSites=sites(base.length);
  const sourceSites=batches.map(b=>sites(b.pieces.length+b.held));
  const px=160,py=114;
</script>

{#snippet pot(heat:number)}
  {@render burner(px,184,heat)}
  <g transform="translate({px} {py}) scale(1.18) translate(-160 -112)"><SoupVessel fill="#98775c"/></g>
{/snippet}
{#snippet vapour(amount:number)}<g opacity={amount}>{@render steam(px+13,py-15,p)}</g>{/snippet}
{#snippet spoon(t:number,angle:number)}
  {@const dip=ease(t,0,.13)-ease(t,.86,1)}
  {#if dip>0}<g opacity={Math.min(1,dip*4)}><WoodenSpoon x={px+37*Math.cos(angle)} y={py+8*Math.sin(angle)-33*(1-dip)} angle={28+13*Math.cos(angle)}/></g>{/if}
{/snippet}
{#snippet contents(level:number,green:number,soft:number,swirl=0,baseOnly=false)}
  <g transform="translate({px} {py})">{@render broth(id+'-stock',level,green)}{@render surface(soft,swirl,baseOnly)}</g>
{/snippet}
{#snippet oilFilm(amount:number)}
  <g transform="translate(159 119) scale({amount})" stroke="none">
    <path d="M-40 1Q-34 -3 -20 -3Q-7 -6 1 -3Q10 -1 23 -4Q32 -5 40 -2Q35 1 23 1Q7 6 -4 3Q-19 1 -29 4Q-35 5 -40 1Z" fill="#c6a066" opacity=".8"/>
    <path d="M-30 1q7 -2 14 -2m27 2 10 -2" fill="none" stroke="#f3d99e" stroke-width="1.5"/>
  </g>
{/snippet}
{#snippet saute()}
  {@const oil=ease(p,.05,.176)}
  {@const reach=ease(p,.19,.32)}
  {@const leave=ease(p,.48,.60)}
  {@const a=.54*(ease(p,.25,.355)-leave)}
  {@const lipX=mix(114,144,reach)-30*leave}
  {@const lipY=mix(64,78,reach)-43*leave}
  {@const turn=2*Math.PI*ease(p,.53,.90)}
  {@const soft=ease(p,.55,.95)}
  {@render pot(.65*ease(p,0,.12))}
  {@render oilFilm(oil)}
  {#if leave<1}<g transform="translate({lipX} {lipY}) rotate({a*180/Math.PI}) scale(.78) translate(-66 0)" opacity={1-leave}>{@render plate()}</g>{/if}
  {#each base as s,j (s.key)}
    {@const at=.31+.12*j/(base.length-1)}
    {@const slide=ease(p,at-.075,at)}
    {@const drop=part(p,at,at+.10)}
    {@const site=plateSites[j]}
    {@const dx=(-66+54*site.x)*.78*(1-slide)}
    {@const dy=10*site.y*.78*(1-slide)}
    {@const pos=orbit(s,turn*(1-soft))}
    <g transform="translate({mix(lipX+dx*Math.cos(a)-dy*Math.sin(a),px+pos.x,drop)} {mix(lipY+dx*Math.sin(a)+dy*Math.cos(a),py+pos.y,drop*drop)}) rotate({s.angle+19*Math.sin(turn)*drop}) scale({.78+.22*drop})">{@render morsel(s.kind,s.i,soft)}</g>
  {/each}
  <g opacity={1-ease(p,.15,.19)}>{@render oilBottle(.30*part(p,0,.21))}</g>
  {@render spoon(part(p,.49,.93),turn)}
  {#if p>.52}<g opacity={ease(p,.52,.62)}>{@render clock(70,49,'5 min',soft)}</g>{/if}
  {@render vapour(.63*soft)}
{/snippet}
{#snippet stock()}
  {@const reach=ease(p,.03,.20)}
  {@const fill=ease(p,.24,.81)}
  {@const away=ease(p,.82,.97)}
  {@const lipX=mix(232,185,reach)+63*away}
  {@const lipY=mix(64,69,reach)-36*away}
  {@const tilt=-64*(ease(p,.09,.26)-ease(p,.81,.94))}
  {@render pot(.54)}
  {@render oilFilm(1-fill)}
  <g transform="translate({px} {py})">{@render broth(id+'-stock',fill,0)}{@render surface(1,.32*Math.sin(fill*Math.PI),true)}</g>
  {@render stream(lipX,lipY,173,py+4*(1-fill),gold,6.6,ease(p,.215,.265)-ease(p,.79,.836))}
  {#if away<1}<g transform="translate({lipX} {lipY}) rotate({tilt}) scale(1.05) translate(27 25)" opacity={1-away}>{@render measuringCup(1-fill,gold)}</g>{/if}
  <g opacity={.75*(1-fill)} transform="translate({lipX+25} {lipY-7}) scale(.63)">{@render steam(0,0,p)}</g>
  {@render vapour(.52+.3*fill)}
{/snippet}
{#snippet addVegetables()}
  {@render pot(.48)}{@render contents(1,0,1,0,true)}
  {#each batches as b,k (b.kind)}
    {@const t=part(p*3-k)}
    {@const reach=ease(t,.025,.22)-ease(t,.77,.97)}
    {@const sign=k===2?-1:1}
    {@const angle=sign*.53*(ease(t,.15,.32)-ease(t,.75,.93))}
    {@const scale=.56}
    {@const lipX=mix(b.x+sign*64*scale,px+(k-1)*15,reach)}
    {@const lipY=mix(43,75,reach)}
    <g transform="translate({lipX} {lipY}) rotate({angle*180/Math.PI}) scale({scale}) translate({-sign*64} 0)">{@render bowl()}</g>
    {#each sourceSites[k] as src,j (src.i)}
      {@const food=b.pieces[j] as Vegetable|undefined}
      {@const reserved=!food}
      {@const at=.27+.28*j/(b.pieces.length-1)}
      {@const slide=reserved?0:ease(t,at-.10,at)}
      {@const fall=reserved?0:part(t,at,at+.16)}
      {@const x=(-sign*64+src.x*49)*scale*(1-slide)}
      {@const y=9*src.y*scale*(1-slide)}
      <g transform="translate({mix(lipX+x*Math.cos(angle)-y*Math.sin(angle),px+64*(food?.x??0),fall)} {mix(lipY+x*Math.sin(angle)+y*Math.cos(angle),py+13*(food?.y??0),fall*fall)}) rotate({mix(src.angle+angle*180/Math.PI,food?.angle??0,fall)}) scale({.72+.28*fall})">{@render morsel(b.kind,j)}</g>
    {/each}
  {/each}
  {@render vapour(.58)}
{/snippet}
{#snippet simmer()}
  {@const heat=ease(p,.025,.27)}
  {@const soft=ease(p,.25,.94)}
  {@render pot(.46-.12*heat)}
  <g transform="translate({px} {py})">{@render broth(id+'-simmer',1,0)}
    {#each vegetables as s (s.key)}
      {@const sway=.03*Math.sin(16*p+s.i)*heat*(1-soft)}
      {@const pos=orbit(s,sway)}
      <g transform="translate({pos.x} {pos.y}) rotate({s.angle+sway*25})">{@render morsel(s.kind,s.i,s.kind==='leek'||s.kind==='courgette'?1:soft)}</g>
    {/each}
    <g transform="scale(.76 .85)">{@render bubbling(p,.50*heat)}</g>
  </g>
  {@render vapour(.61+.26*heat)}
  <g transform="translate(68 45)">
    <g transform="scale(1.45 1.15)">{@render clock(0,0,'',soft)}</g>
    <text x="10" y="4.3" text-anchor="middle" fill="#574b3e" stroke="none" font-family="system-ui,sans-serif" font-weight="700" font-size="12">5–8 min</text>
  </g>
{/snippet}
{#snippet finishSoup()}
  {@const reach=ease(p,.02,.17)}
  {@const out=ease(p,.39,.51)}
  {@const tip=36*(ease(p,.12,.24)-out)}
  {@const poured=ease(p,.19,.385)}
  {@const lx=mix(109,147,reach)-38*out}
  {@const ly=mix(59,77,reach)-37*out}
  {@const stir=part(p,.40,.77)}
  {@const theta=2*Math.PI*ease(stir,.11,.84)}
  {@const stirred=ease(stir,.11,.9)}
  {@const heat=ease(p,.70,.97)}
  {@render pot(.4)}
  <g transform="translate({px} {py})">{@render broth(id+'-finish',1,stirred)}
    {#if poured>0 && stirred<1}<g transform="translate({-5+11*Math.sin(theta)} {2*Math.sin(theta*2)}) scale({poured*(.43+.75*stirred)} {poured*(.52+.32*stirred)})" opacity={1-stirred}>{@render pistou(1,1)}</g>{/if}
    {@render surface(1,.68*Math.sin(theta))}
    {#if stirred>0 && stirred<1}<path d="M-48 1Q-32 10 -5 5T40 2" stroke="#97a453" stroke-width={3*(1-stirred)} opacity={Math.sin(Math.PI*stirred)}/>{/if}
    <g transform="scale(.76 .85)">{@render bubbling(p,.32*heat)}</g>
  </g>
  {#if out<1}<g transform="translate({lx} {ly}) rotate({tip}) scale(.74) translate(-68 0)" opacity={1-out}>{@render bowl()}<g transform="translate({53*poured} 0) scale({1-poured} {1-poured})">{@render pistou(1,1)}</g></g>{/if}
  {@render stream(lx,ly,155,py+1,paste,8.5,ease(p,.185,.225)-ease(p,.36,.404))}
  {@render spoon(stir,theta)}{@render vapour(.73)}
  {#if heat>0}<g opacity={ease(heat,0,.24)}>{@render clock(68,45,'1 min',heat)}</g>{/if}
{/snippet}

{#if step===7}{@render saute()}{:else if step===8}{@render stock()}{:else if step===9}{@render addVegetables()}{:else if step===10}{@render simmer()}{:else if step===13}{@render finishSoup()}{/if}
