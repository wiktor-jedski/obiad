<svelte:options namespace="svg" />
<script lang="ts">
  import { mix, part, ease, bowl, spoon } from './ZucchiniKitchen.svelte';
  import { casserole, vegetable, veg, beans, oil, liquid, solids, soup, tom, tomatoes, sprigs, greens, kale, soupColor } from './RibollitaFood.svelte';
  import { bean, speck } from './EasyWhiteBeanSoupFood.svelte';
  import { herb } from './BeefBourguignonFood.svelte';
  import { salt } from './RatatouilleFood.svelte';
  import { lid, stream } from './OssobucoFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { pourWater } from './MejadraKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const tau=Math.PI*2;
  const grains=[0,1,2,3,4,5,6,7,8,9];
  const vents=[[-72,3],[-56,-12],[-42,12],[-16,4],[12,-12],[25,14],[57,8],[73,-5]];
</script>
{#snippet cookTime(label:string,elapsed:number)}
  <g class="cook-time">{@render clock(236,167,label,elapsed)}</g>
{/snippet}

{#snippet season(t:number)}
  {#each [0,1] as i (i)}
    {@const h=part(t,i*.43,.56+i*.43)}
    {@const x=132+48*i}
    {@render salt(x,51,h,Boolean(i))}
    {#each grains as j (j)}
      {@const fall=part(h,.12+.048*j,.42+.048*j)}
      {#if fall>0}<g transform="translate({x+(j*13%27-13)*fall} {mix(53,96+(j*7%13),fall*fall)}) rotate({j*19}) scale({1-.33*fall})">{@render speck(j,i?2:3)}</g>{/if}
    {/each}
  {/each}
{/snippet}
{#snippet pourVeg(t:number,rawKale:boolean,stir:number,soft:number)}
  {@const tilt=.62*(ease(t,.045,.27)-ease(t,.78,1))}
  {@const out=ease(t,.74,1)}
  {@const x=91-8*out}
  {@const y=53-14*out}
  {#if out<1}<g transform="translate({x} {y}) rotate({tilt*180/Math.PI}) scale(.61) translate(-65 0)" opacity={1-out}>{@render bowl()}</g>{/if}
  {#each (rawKale?greens:veg) as v (v.i)}
    {@const at=.24+.37*v.i/(rawKale?greens.length:veg.length)}
    {@const slide=ease(t,at-.14,at)}
    {@const fall=part(t,at,at+.18)}
    {@const dx=(-39+32*v.x)*(1-slide)}
    {@const dy=4*v.y*(1-slide)}
    {@const px=(rawKale?86:83)*(v.x*Math.cos(stir)-v.y*Math.sin(stir))}
    {@const py=17*(v.y*Math.cos(stir)+v.x*Math.sin(stir))}
    <g transform="translate({mix(x+dx*Math.cos(tilt)-dy*Math.sin(tilt),160+px,fall)} {mix(y+dx*Math.sin(tilt)+dy*Math.cos(tilt),98+py,fall*fall)}) rotate({v.angle+18*stir}) scale(.83)">
      {#if rawKale}{@render kale(v.i,soft)}{:else}{@render vegetable(v.i,soft)}{/if}
    </g>
  {/each}
{/snippet}
{#snippet stir(t:number,turn:number)}
  {@const down=ease(t,0,.13)-ease(t,.87,1)}
  {#if down>0}<g opacity={Math.min(1,2*down)}><WoodenSpoon x={160+54*Math.cos(turn)} y={97+13*Math.sin(turn)-35*(1-down)} angle={26+18*Math.cos(turn)}/></g>{/if}
{/snippet}
{#snippet heatOil()}
  {@const t=.31*part(p,0,.65)}
  {@const heat=ease(p,.12,.76)}
  {@render casserole(.61*heat)}
  <g transform="translate(160 98)">{@render oil(ease(t,.046,.19))}</g>
  <g transform="translate(160 98) scale(.83) translate(-159 -120)" opacity={1-ease(t,.215,.30)}>{@render oilBottle(Math.min(t,.217))}</g>
  {#each [-45,-11,27] as x,i (x)}
    {@const wave=Math.sin(p*15+i*2)}
    <path d="M{160+x} {96+i*2}q6 {-3+wave} 14 -1t11 -.5" fill="none" stroke="#f7dd82" stroke-width="2" opacity={heat*(.65+.24*wave)}/>
  {/each}
{/snippet}
{#snippet saute()}
  {@const soft=ease(p,.53,.94)}
  {@const turn=tau*(ease(p,.48,.68)+ease(p,.74,.92))}
  {@render casserole(.61)}<g transform="translate(160 98)">{@render oil(1)}</g>
  {@render pourVeg(part(p,.01,.40),false,turn,soft)}
  {@render season(part(p,.335,.54))}
  {@render stir(part(p,.46,.965),turn)}
  {#if soft>0}<g opacity={soft}>{@render steam(111,83,p)}{@render cookTime('5–10 min',soft)}</g>{/if}
{/snippet}
{#snippet addIngredients()}
  {@const tb=part(p,0,.32)}
  {@const tip=.68*(ease(tb,.02,.22)-ease(tb,.74,.98))}
  {@const out=ease(tb,.75,1)}
  {@const lipX=110-16*out}
  {@const lipY=64-10*out}
  {@const tt=part(p,.28,.59)}
  {@const canTip=ease(tt,.03,.24)-ease(tt,.76,.98)}
  {@const canOut=ease(tt,.76,1)}
  {@const cx=194+18*canOut}
  {@const cy=54-8*canOut}
  {@const juice=ease(tt,.23,.72)}
  {@const tw=part(p,.56,.795)}
  {@render casserole(.61)}
  <g transform="translate(160 98)">{@render oil(1)}{@render liquid(juice,ease(tw,.2,.73))}{@render solids(0,false)}</g>
  {#if out<1}<g transform="translate({lipX} {lipY}) rotate({tip*180/Math.PI}) scale(.62) translate(-58 0)" opacity={1-out}>{@render colander()}</g>{/if}
  {#each beans as b (b.i)}
    {@const at=.21+.36*b.i/beans.length}
    {@const drift=1-ease(tb,at-.15,at)}
    {@const d=part(tb,at,at+.19)}
    {@const dx=(-35+28*b.x)*drift}
    <g transform="translate({mix(lipX+dx*Math.cos(tip),160+84*b.x,d)} {mix(lipY+dx*Math.sin(tip)+3*b.y*drift,98+17*b.y,d*d)}) rotate({b.angle}) scale(.77 .67)">{@render bean(b.i)}</g>
  {/each}
  {#if tt>0 && tt<1}<g transform="translate({cx} {cy}) rotate({108*canTip}) scale(.9) translate(-19 0)" opacity={ease(tt,0,.055)*(1-canOut)}>{@render openedCan('tomato',1-juice)}</g>
    {@render stream(cx,cy,187,97,'#c24e37',6,ease(tt,.21,.27)-ease(tt,.72,.80))}{/if}
  {#each tomatoes as xy,i (xy)}
    {@const d=part(tt,.27+.12*i,.49+.12*i)}
    {#if d>0}<g transform="translate({mix(cx,160+xy[0],d)} {mix(cy,98+xy[1],d*d)}) rotate({47*(1-d)}) scale({.3+.7*ease(d,0,.20)})">{@render tom(i)}</g>{/if}
  {/each}
  {#if tw>0 && tw<1}<g opacity={ease(tw,0,.10)-ease(tw,.78,.96)}>{@render pourWater(Math.min(tw,.79),144,99)}</g>{/if}
  {#each sprigs as xy,i (xy)}
    {@const t=part(p,.765+i*.077,.91+i*.077)}
    {@const drop=ease(t,.24,.68)}
    {@const x=mix(125+75*i,160+xy[0],drop)}
    {@const y=mix(43,98+xy[1],drop*drop)}
    {#if t>0}<g transform="translate({x} {y}) rotate({xy[2]})" opacity={ease(t,0,.16)}>{@render herb(i)}</g>{/if}
    {#if t>0 && t<1}<g transform="translate({x-5} {y-2-32*ease(t,.69,1)}) scale(.57)" opacity={ease(t,0,.12)-ease(t,.76,1)}>{@render tongs(ease(t,.66,.82))}</g>{/if}
  {/each}
{/snippet}
{#snippet boiling(cover:boolean)}
  {@const boiling=cover?0:ease(p,.04,.39)-ease(p,.48,.73)}
  {@const lower=cover?1:ease(p,.48,.73)}
  {@const close=cover?ease(p,.03,.19)-ease(p,.31,.43)+ease(p,.80,.92):0}
  {@const sweep=ease(p,.45,.69)}
  {@const ret=ease(p,.69,.78)}
  {@const stirX=102+118*(sweep-ret)}
  {@render casserole(.62+.52*boiling-.30*lower)}
  <g transform="translate(160 98)">{@render liquid(1)}{@render solids(cover?.20*Math.sin(Math.PI*sweep):0)}
    {#each tomatoes as xy,i (xy)}
      {@const crush=cover?ease(sweep,(58+xy[0]-5)/118,(58+xy[0]+8)/118):0}
      <g transform="translate({xy[0]} {xy[1]})">{@render tom(i,crush)}</g>
    {/each}
    {#each sprigs as xy,i (xy)}<g transform="translate({xy[0]} {xy[1]}) rotate({xy[2]})">{@render herb(i,cover?ease(p,.19,.50):0)}</g>{/each}
  </g>
  {#each vents as vent,i (vent)}
    {@const phase=(p*4.5+3*ease(p,.12,.56)+i*.38)%1}
    {@const strength=(i%3===0?1:boiling)*(cover?1:ease(p,.06,.24))}
    {@const r=(2.7+4.5*boiling)*(.58+.65*phase)}
    {#if strength>0}<g transform="translate({160+vent[0]} {98+vent[1]})" opacity={strength*(1-ease(phase,.69,1))}>
      <ellipse rx={r} ry={r*.52} fill="#e99c64" stroke="#f8d4a0" stroke-width="1.5"/>
      <path d="M{-.65*r} 0q1 {-r*.48} {r*.87} {-r*.30}" fill="none" stroke="#fff0c9" stroke-width="1.4"/>
    </g>{/if}
  {/each}
  <g opacity={.35+.60*boiling+.25*lower}>{@render steam(91,77,p)}{@render steam(200,72,p+.31)}</g>
  {#if cover}
    {@const down=ease(p,.42,.46)-ease(p,.775,.82)}
    {#if down>0}<g opacity={down}><WoodenSpoon x={stirX} y={98+5*Math.sin(Math.PI*sweep)-30*(1-down)} angle={29-9*sweep}/></g>{/if}
    {#if close>0}<g transform="translate({160-18*(1-close)} {96-38*(1-close)}) rotate({-7*(1-close)})" opacity={close}>{@render lid()}</g>{/if}
    <g opacity={ease(p,.15,.25)}>{@render cookTime('15–20 min',ease(p,.19,.92))}</g>
  {/if}
{/snippet}
{#snippet removeStems()}
  {@const camera=ease(p,.02,.18)}
  {@const z=mix(1,.75,camera)}
  {@const center=mix(160,115,camera)}
  {@const base=mix(98,109,camera)}
  <g transform="translate({center} {base}) scale({z}) translate(-160 -98)">
    {@render casserole(.32)}<g transform="translate(160 98)">{@render soup()}</g>{@render steam(102,79,p)}
  </g>
  <g transform="translate(257 139) scale(.59)" opacity={camera}>{@render bowl()}</g>
  {#each sprigs as xy,i (xy)}
    {@const t=part(p,.21+i*.37,.59+i*.37)}
    {@const carry=ease(t,.20,.74)}
    {@const x=mix(center+z*xy[0],253+i*8,carry)}
    {@const y=mix(base+z*xy[1],136+i*3,carry)-46*Math.sin(Math.PI*carry)}
    <g transform="translate({x} {y}) rotate({mix(xy[2],i?-15:12,carry)}) scale({mix(z,.90,carry)})">{@render herb(i,1)}</g>
    {#if t>0 && t<1}<g transform="translate({x-4} {y-2-32*(1-ease(t,0,.16))-34*ease(t,.76,.99)}) scale(.72)" opacity={ease(t,0,.08)-ease(t,.82,1)}>{@render tongs(1-ease(t,.08,.20)+ease(t,.73,.81))}</g>{/if}
  {/each}
  {#if camera<1}<g transform="translate({center-18*camera} {base-2-42*camera}) scale({z}) rotate({-7*camera})" opacity={1-camera}>{@render lid()}</g>{/if}
{/snippet}
{#snippet mixGreens()}
  {@const swirl=tau*ease(p,.41,.92)}
  {@render casserole(.32)}<g transform="translate(160 98)">{@render soup(false,swirl)}</g>
  {@render pourVeg(part(p,.02,.54),true,swirl,ease(p,.45,.94))}
  {@render stir(part(p,.37,.98),swirl)}{@render steam(114,79,p)}
{/snippet}
{#snippet taste()}
  {@const dip=ease(p,.04,.22)}
  {@const lift=ease(p,.25,.49)}
  {@const x=mix(207,160,dip)+80*lift}
  {@const y=mix(47,99,dip)-51*lift}
  {@render casserole(.32)}<g transform="translate(160 98)">{@render soup(true)}</g>{@render steam(103,77,p)}
  {#if lift<1}<g transform="translate({x} {y}) rotate({8*lift}) scale(.82)" opacity={1-ease(lift,.88,1)}>{@render spoon()}
    <ellipse transform="rotate(-20)" rx={11*ease(p,.202,.253)} ry={4.9*ease(p,.202,.253)} fill={soupColor} stroke="none"/>
    {#if p>.212}<g transform="scale(.46)" opacity={ease(p,.212,.25)}>{@render bean(1)}</g>{/if}
  </g>{/if}
  {@render season(part(p,.50,.96))}
{/snippet}

{#if step===3}{@render heatOil()}{:else if step===4}{@render saute()}{:else if step===7}{@render addIngredients()}{:else if step===8 || step===9}{@render boiling(step===9)}{:else if step===14}{@render removeStems()}{:else if step===15}{@render mixGreens()}{:else if step===16}{@render taste()}{/if}

<style>
  .cook-time :global(rect) { width: 95px; }
  .cook-time :global(text) { text-anchor: start; transform: translateX(-11px); font-size: 13px; }
</style>
