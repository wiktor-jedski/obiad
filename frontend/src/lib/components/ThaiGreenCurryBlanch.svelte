<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { steam, cloth } from './PierogiFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { beans, potatoes, vegetables, vegX, vegY, inBasket, morsel, simmerBubbles, type Piece } from './ThaiGreenCurryFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const cx=188, cy=116, scale=1.16, water='#a1c8cc';
  const beanDish={x:156,y:77,r:85,s:.60};
  const plateSites=[[44,117],[58,110],[70,118],[61,132],[76,128],[87,136]];
  const loads=[{x:57,y:117,to:164},{x:75,y:133,to:216}];
  const lip={x:159,y:87,r:61.3,s:.87};
  const colX=204,colY=111;
</script>

{#snippet item(v:Piece,x:number,y:number,a:number,size:number,cook=1)}
  <g transform="translate({x} {y}) rotate({a}) scale({size})">{@render morsel(v,cook)}</g>
{/snippet}
{#snippet pot()}
  <g transform="translate({cx} {cy}) scale({scale}) translate(-160 -112)">{@render burner(160,172,.93)}<SoupVessel fill={water}/></g>
{/snippet}
{#snippet surface(vigour:number)}
  <g transform="translate({cx} {cy}) scale({scale}) translate(-160 -112)">
    <ellipse cx="160" cy="112" rx="60" ry="15" fill={water} stroke="none" opacity=".17"/>
    <path d="M109 113q8 4 16 4.3m50 6q12 -.3 21 -4.8" fill="none" stroke="#e1efe2" stroke-width="1.7"/>
    <g transform="translate(160 112)">{@render simmerBubbles(p,vigour,true)}</g>
  </g>
  <g transform="translate({cx+34} {cy-18})">{@render steam(p,.74*vigour)}</g>
{/snippet}

{#snippet lowerPotatoes()}
  {@const t=2*part(p,.035,.68)}
  {@const n=Math.min(1,Math.floor(t))}
  {@const f=t-n}
  {@const load=loads[n]}
  {@const next=loads[Math.min(n+1,1)]}
  {@const move=ease(f,.11,.62)}
  {@const retreat=ease(f,.71,1)}
  {@const out=ease(p,.65,.76)}
  {@const sx=mix(mix(load.x,load.to,move),next.x,n===0?retreat:0)+19*out}
  {@const sy=mix(mix(load.y+4,cy+4,move)-43*Math.sin(Math.PI*move),next.y+4,n===0?retreat:0)-47*Math.sin(retreat*Math.PI)-39*out}
  {@render pot()}
  {@render surface(.96)}
  <g opacity={1-ease(p,.65,.77)} transform="translate({64-48*ease(p,.65,.77)} 124) scale(.57 .95)">{@render plate()}</g>
  {#if out<1}<g transform="translate({sx} {sy}) rotate({-10*move}) scale(.97)" opacity={1-out}>{@render slotted()}</g>{/if}
  {#each potatoes as v (v.i)}
    {@const trip=Math.floor(v.i/3)}
    {@const l=loads[trip]}
    {@const pass=t-trip}
    {@const lift=ease(pass,.11,.62)}
    {@const slip=ease(pass,.59,.78)}
    {@const site=plateSites[v.i]}
    {@const x=mix(site[0],l.to+(site[0]-l.x)*.89,lift)}
    {@const y=mix(site[1],cy+(site[1]-l.y)*.65,lift)-43*Math.sin(Math.PI*lift)}
    {@render item(v,mix(x,cx+vegX(v),slip),mix(y,cy+vegY(v),slip),v.a,1,.26*slip)}
  {/each}
  {#if p>.58}<g opacity={ease(p,.58,.71)}>{@render clock(263,45,'5 min',part(p,.66,.97))}</g>{/if}
{/snippet}
{#snippet addBeans()}
  {@const t=part(p,.03,.64)}
  {@render pot()}
  {@render surface(.95)}
  {#each potatoes as v (v.i)}{@render item(v,cx+vegX(v),cy+vegY(v),v.a,1,.35)}{/each}
  {#if t<1}<g transform={tipped(t,beanDish)} opacity={1-ease(t,.83,1)}>{@render plate()}</g>{/if}
  {#each beans as v (v.i)}
    {@const pos=transfer(t,beanDish,vegX(v),vegY(v),cx+vegX(v),cy+vegY(v),v.i)}
    {@render item(v,pos.x,pos.y,v.a+pos.turn,mix(.68,.92,pos.fall),ease(p,.56,.95))}
  {/each}
  {#if p>.46}<g opacity={ease(p,.46,.58)}>{@render clock(263,45,'3 min',part(p,.57,.97))}</g>{/if}
{/snippet}
{#snippet drain()}
  {@const setup=ease(p,0,.24)}
  {@const t=part(p,.24,.77)}
  {@const pour=ease(t,.19,.30)-ease(t,.78,.85)}
  {@const level=1-ease(t,.23,.78)}
  {@const aside=ease(p,.77,.98)}
  {@const bx=colX+22*aside}
  {@const by=colY+12*aside-13*Math.sin(Math.PI*aside)}
  {@const px=mix(cx,lip.x-lip.s*lip.r,setup)}
  {@const py=mix(cy,lip.y,setup)}
  {@const sz=mix(scale,lip.s,setup)}
  <g transform="translate({-166*aside} 0)" opacity={setup*(1-aside)}>{@render basin()}</g>
  {#if setup<1}<g transform="translate({cx} {cy}) scale({scale}) translate(-160 -112)" opacity={1-setup}>{@render burner(160,172,.93*(1-setup))}</g>{/if}
  {#if aside>0}<g transform="translate(226 169) scale(1.23 .62)" opacity={aside}>{@render cloth()}</g>{/if}
  <g transform="translate({bx} {by})" opacity={setup}>{@render colander()}</g>
  {@render stream(lip.x,lip.y,colX-20,colY,water,7.3,pour)}
  {#if t<1}<g transform={t===0?`translate(${px} ${py}) scale(${sz}) translate(-160 -112)`:tipped(t,lip)+' translate(-160 -112)'} opacity={1-ease(t,.85,1)}>
    <SoupVessel fill="#888f8c"/>
    <ellipse cx={160+61*(1-level)} cy="112" rx={61*level} ry={15.3*Math.sqrt(level)} fill={water} stroke="none"/>
    {#if setup<1}
      <g transform="translate(160 112)">{@render simmerBubbles(p,1-setup,true)}</g>
      <g transform="translate(189 96)">{@render steam(p,.74*(1-setup))}</g>
    {/if}
  </g>{/if}
  {#each vegetables as v (v)}
    {@const inCol=inBasket(v)}
    {@const pos=transfer(t,lip,vegX(v)/scale,vegY(v)/scale,bx+inCol.x,by+inCol.y,v.i)}
    {@render item(v,setup<1?px+vegX(v)*sz/scale:pos.x,setup<1?py+vegY(v)*sz/scale:pos.y,v.a+pos.turn,mix(v.kind==='bean'?.92:1,.84,setup*(1-pos.fall)),1)}
  {/each}
  {#if t>.25 && aside<.85}<g opacity={ease(t,.25,.49)*(1-ease(p,.72,.90))} fill={water} stroke="#82aab0" stroke-width=".6">
    {#each [-27,-14,-2,12,25] as x,i (x)}
      {@const fall=(p*8+i*.23)%1}
      <ellipse cx={bx+x} cy={by+38+18*fall-x*x*.007} rx="1.35" ry="2.3"/>
    {/each}
  </g>{/if}
  <g transform="translate({bx} {by-8})">{@render steam(p,.65*ease(t,.31,.76))}</g>
{/snippet}

{#if step===6}{@render lowerPotatoes()}{:else if step===7}{@render addBeans()}{:else if step===8}{@render drain()}{/if}
