<svelte:options namespace="svg" />
<script lang="ts">
  import { burner } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { pot, ring, jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { puree, milk, bowlful, reserve, liquid } from './ThaiPumpkinSoupFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const grains=sites(15);
  const portions=[{x:82,y:124},{x:238,y:127}];
  const topping=[[-25,3,14],[-9,-5,-19],[14,5,21],[32,-2,-12]];
  // Match the falling thread to the growing milk spiral, including its endpoint.
  const coil=Array.from({length:61},(_,i)=>{
    const t=i/60, a=2*Math.PI*1.52*t+.65;
    return {x:(4+41*t)*Math.cos(a),y:(1+9*t)*Math.sin(a),s:0};
  });
  for(let i=1;i<coil.length;i++)coil[i].s=coil[i-1].s+Math.hypot(coil[i].x-coil[i-1].x,coil[i].y-coil[i-1].y);
  const line='M'+coil.map(q=>q.x.toFixed(2)+' '+q.y.toFixed(2)).join(' L');
  function tip(t:number){
    const k=Math.min(59,Math.floor(t*60)), f=t*60-k;
    return {x:mix(coil[k].x,coil[k+1].x,f),y:mix(coil[k].y,coil[k+1].y,f),s:mix(coil[k].s,coil[k+1].s,f)};
  }
</script>

{#snippet taste()}
  {@const reach=ease(p,.02,.081)}
  {@const draw=ease(p,.101,.224)}
  {@const x=175-16*reach-82*draw}
  {@const y=55+56*reach-69*draw}
  {#if p<.245}<g transform="translate({x} {y}) rotate({-10*reach+42*draw}) scale(.89)" opacity={1-ease(p,.209,.245)}>
    {@render spoon()}
    <ellipse rx={10.8*ease(p,.081,.105)} ry={4.6*ease(p,.081,.105)} cy="-1.6" transform="rotate(-20)" fill={puree} stroke="none"/>
  </g>{/if}
{/snippet}
{#snippet season()}
  {#each [false,true] as dark,j (dark)}
    {@const at=.24+.146*j}
    {@const t=part(p,at,at+.146)}
    {@const x=145+j*27}
    {#if t>0 && t<1}<g opacity={ease(t,0,.1)-ease(t,.78,1)}>{@render shaker(x,dark,t)}</g>{/if}
    {#each grains as g (g.i)}
      {@const fall=part(t,.13+.033*g.i,.40+.033*g.i)}
      {#if fall>0}<path d="m-.6 -.6 1.4 .3" transform="translate({x+mix(2*g.x,19*g.x,fall)} {mix(63,110+5*g.y,fall*fall)}) rotate({g.angle})" stroke={dark?'#604632':'#fff4d8'} stroke-width={dark?1.7:1.55} opacity={dark?1:1-.89*ease(p,.48,.66)}/>{/if}
    {/each}
  {/each}
  {@const squeeze=part(p,.54,.754)}
  {@const press=ease(squeeze,.17,.42)-ease(squeeze,.67,.91)}
  {#if squeeze>0 && squeeze<1}<g transform="translate(166 {63+5*press}) rotate(161) scale({.94+.14*press} {.94-.29*press})" opacity={ease(squeeze,0,.11)-ease(squeeze,.86,1)}>{@render limeHalf()}</g>
    {#each [-6,0,6] as dx,i (dx)}{@render jet(squeeze,.26+i*.04,.57+i*.025,165+dx,75,160+dx,111,'#d7dc88',2.2)}{/each}
  {/if}
  {@const sugar=part(p,.755,.98)}
  {#if sugar>0 && sugar<1}<g transform="translate({162+26*ease(sugar,.77,1)} {66-21*ease(sugar,.77,1)}) rotate({-39*ease(sugar,.1,.32)}) scale(.8)" opacity={ease(sugar,0,.10)-ease(sugar,.81,1)}>{@render spoon()}</g>{/if}
  {#each grains as g (g.i)}
    {@const f=part(sugar,.23+.027*g.i,.53+.027*g.i)}
    {#if sugar>0 && f<1}<path d="m-1.4 -1 1.3 -.8 1.6 1.1 -1.3 1.2Z" transform="translate({mix(162+g.x*8,155+15*g.x,f)} {mix(65+g.y*3,111+4*g.y,f*f)}) rotate({g.angle})" fill="#f7eccd" stroke="#c6b995" stroke-width=".45" opacity={ease(sugar,0,.09)}/>{/if}
  {/each}
{/snippet}
{#snippet garnish()}
  {@const first=part(p,.065,.25)}
  {@const second=part(p,.34,.53)}
  {@const pass=ease(p,.26,.335)}
  {@const left=tip(first)}
  {@const right=tip(second)}
  {@const x=mix(82+left.x,238+right.x,pass)}
  {@const y=mix(124+left.y,127+right.y,pass)}
  {@const tilt=ease(p,.01,.055)-ease(p,.249,.28)+ease(p,.305,.337)-ease(p,.53,.567)}
  {@const leave=ease(p,.54,.61)}
  {#each portions as b,i (b.x)}
    <g transform="translate({b.x} {b.y})">
      {@render bowlful(1)}
      {#if (i?second:first)>0}<path d={line} fill="none" stroke={milk} stroke-width="3.4" stroke-dasharray="{i?right.s:left.s} 999"/>{/if}
    </g>
  {/each}
  {#if leave<1}
    <g transform="translate({x+5+36*leave} {y-46-17*Math.sin(Math.PI*pass)-27*leave}) rotate({-65*tilt}) scale(.66) translate(27 25)" opacity={1-leave}>{@render reserve(.62*(1-(first+second)/2))}</g>
    {#if p<.28}{@render jet(part(p,.051,.267),0,.92,x+5,y-46,x,y,milk,2.7)}{:else if p>=.325}{@render jet(part(p,.325,.551),0,.91,x+5,y-46,x,y,milk,2.7)}{/if}
  {/if}
  {@const enter=ease(p,.56,.63)}
  {@const move=ease(p,.76,.83)}
  {@const exit=ease(p,.949,.995)}
  {@const cx=mix(82,238,move)}
  {@const tiltDish=33*(ease(p,.622,.657)-ease(p,.746,.78)+ease(p,.821,.865))}
  {@const lipX=cx+9+37*(1-enter)+36*exit}
  {@const lipY=76-18*(1-enter)-10*Math.sin(Math.PI*move)-24*exit}
  {#if enter>0 && exit<1}<g transform="translate({lipX} {lipY}) rotate({tiltDish}) translate(-36 0) scale(.54 .66)" opacity={enter-exit}>{@render plate()}</g>{/if}
  {#each portions as b,j (b.x)}
    {#each topping as h,i (h)}
      {@const at=(j?.859:.651)+.018*i}
      {@const slip=ease(p,at-.028,at)}
      {@const fall=part(p,at,at+.054)}
      {@const dx=(-37+(i-1.5)*9+7*j)*(1-slip)}
      {@const dy=(-4+j*7)*(1-slip)}
      {@const a=tiltDish*Math.PI/180}
      {#if enter>0}<g transform="translate({mix(lipX+dx*Math.cos(a)-dy*Math.sin(a),b.x+h[0],fall)} {mix(lipY+dy*Math.cos(a)+dx*Math.sin(a),b.y+h[1],fall*fall)}) rotate({h[2]+38*(1-fall)}) scale(.87)" opacity={enter}>{@render ring(i+j)}</g>{/if}
    {/each}
  {/each}
{/snippet}
{#if step===17}
  {@render burner(160,183,.36)}{@render pot('#837363')}
  <g transform="translate(160 110)">{@render liquid(1,puree)}</g>
  <g opacity=".55">{@render steam(133,89,p)}</g>
  {@render taste()}{@render season()}
{:else if step===19}{@render garnish()}{/if}
