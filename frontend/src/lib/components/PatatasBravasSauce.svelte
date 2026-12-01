<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { onions, openedCan, stirring } from './ChiliConCarneFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { bite } from './StuffedPepperFood.svelte';
  import { paste } from './OssobucoFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { liddedBowl } from './PrawnFennelBisqueFood.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cloves=sites(19), tomatoes=sites(24), grains=sites(18), boils=sites(22);
  const spices=[{x:109,color:'#c05a2c',size:1.04},{x:143,color:'#922e27',size:.59},{x:176,color:'#fff6df',size:.66},{x:202,color:'#fffcf0',size:.67}];
  const ice=[[-49,1,-12],[-28,-9,21],[14,-10,8],[47,-1,-10],[34,8,15],[-13,11,-22],[-47,8,16]];
  const level=$derived(step===3?ease(p,.195,.398):1);
  const pulp=$derived(step===5?ease(p,.18,.94):step>5?1:0);
  const stir=$derived(step===3?part(p,.71,.99):step===4?part(p,.14,.53):0);
  const roll=$derived(step===4?ease(p,.14,.86):step===5?1-.83*ease(p,.02,.28):0);
</script>

{#snippet sauceSurface()}
  {#if level>0}
    <g transform="translate({mix(126,146,level)} 120) scale({Math.sqrt(level)})">
      <ellipse rx={93-4*pulp} ry={30-2.8*pulp} fill={`rgb(${190-21*pulp},${70-14*pulp},${43-10*pulp})`} stroke="#90412e" stroke-width="1.2"/>
      <path d="M-79 -4 q8 -7 21 -9 M-42 19 q10 4 22 3 M58 14 q8 -2 14 -6" stroke="#e98d65" stroke-width="1.8"/>
    </g>
  {/if}
  {#each tomatoes as s (s.i)}
    {@const at=.185+.157*s.i/(tomatoes.length-1)}
    {@const drop=step===3?part(p,at,at+.076):1}
    {@const swirl=.68*Math.sin(stir*4*Math.PI)*Math.sin(stir*Math.PI)}
    {@const tx=146+80*(s.x*Math.cos(swirl)-s.y*Math.sin(swirl))}
    {@const ty=120+22*(s.y*Math.cos(swirl)+s.x*Math.sin(swirl))}
    {#if drop>0}<g transform="translate({mix(126,tx,drop)} {mix(62,ty,drop*drop)}) rotate({s.angle+swirl*45})">
      {#if pulp<1}<g opacity={1-pulp} transform="scale({1-.49*pulp} {.92-.56*pulp})">{@render bite('tomato')}</g>{/if}
      {#if pulp>0}<path d="M-5 0 q-2 -2 2 -3 l4 .4 q3 -.5 4 2 l-4 2 -4 .1Z" fill="#c35638" stroke="#a74b32" stroke-width=".65" opacity={pulp}/>{/if}
    </g>{/if}
  {/each}
{/snippet}

{#snippet spice(k:number)}
  {@const t=part(p,.41+.058*k,.575+.058*k)}
  {@const s=spices[k]}
  {@const tilted=ease(t,.06,.33)-ease(t,.73,.96)}
  {@const away=ease(t,.67,1)}
  {@const dissolve=ease(p,.75+k*.015,.88+k*.02)}
  {#if t>0 && t<1}
    <g opacity={ease(t,0,.1)*(1-away)}>
      {#if k===3}<g transform="translate(0 {-25*away})">{@render shaker(s.x,false,t)}</g>
      {:else}<g transform="translate({s.x+14*away} {65-10*away}) rotate({25-38*tilted}) scale({.9*s.size})">{@render spoon()}
        <path d="M-12 0 q1 -6 8 -6 q4 -4 10 -1 l4 3 q-2 5 -11 6Z" fill={s.color} stroke={k===2?'#b4a57e':'#8c4330'} stroke-width="1.15" opacity={1-ease(t,.27,.54)}/>
      </g>{/if}
    </g>
  {/if}
  {#if t>0 && dissolve<1}
    {#each grains as g (g.i)}
      {@const at=.27+g.i*.014}
      {@const fall=part(t,at,at+.24)}
      {#if fall>0}<path d="m-1.6 -.6 1.7 -.7 1.3 1 -.7 1.2 -1.6 .1Z" fill={s.color} stroke={k>1?'#bcaa88':'#8f432c'} stroke-width=".5" opacity={1-dissolve} transform="translate({s.x+g.x*mix(3,14+14*dissolve,fall)} {mix(66,119+6*g.y,fall*fall)}) rotate({g.angle}) scale({s.size+.15})"/>{/if}
    {/each}
  {/if}
{/snippet}

{#if step===6}
  {@const dip=ease(p,.035,.23)}
  {@const cool=ease(p,.19,.52)}
  {@const seal=ease(p,.51,.64)}
  {@const store=ease(p,.64,.81)}
  {@const close=ease(p,.85,.985)}
  {@const edge=mix(310,158,close)}
  {@const skew=12*(1-close)+8*Math.sin(Math.PI*close)}
  {@const x=mix(80,216,store)}
  {@const y=mix(101+32*dip,121,store)-29*Math.sin(Math.PI*store)}
  <clipPath id="{id}-cabinet"><path d="M150 8 H283 V59 H276 V174 H283 V190 H150Z"/></clipPath>
  <g clip-path="url(#{id}-cabinet)">{@render fridge()}</g>
  <g transform="translate(80 146) scale(.99 .76)">{@render bowl()}<ellipse rx="63" ry="13.5" fill="#98cbd4" stroke="none"/>
    {#each ice as c (c)}<g transform="translate({c[0]} {c[1]}) rotate({c[2]})"><rect x="-6" y="-3" width="13" height="8" rx="2" fill="#d7edf0" stroke="#78a6af" stroke-width=".9"/><path d="M-3 -1 h5" stroke="#fafff7" stroke-width="1.3"/></g>{/each}
  </g>
  <g transform="translate({x} {y}) scale({mix(.78,.53,store)})">{@render liddedBowl('#ab402b',seal,0)}
    <g opacity={1-.72*seal}>{#each tomatoes as s (s.i)}<path d="M-2.7 .3 q2.8 -2.6 5.3 -.5" transform="translate({s.x*57} {s.y*6.6})" stroke="#d7774c" stroke-width="1.2"/>{/each}</g>
  </g>
  {#if cool<1}<g opacity={.88*(1-cool)}>{@render steam(x,y-11,p)}</g>{/if}
  <g transform="matrix({(276-edge)/118} {-skew/118} 0 1 276 60)">
    <path d="M0 0 H-118 V112 H0Z M-9 10 V99 H-99 V10Z" fill="#dbe6db" fill-rule="evenodd" vector-effect="non-scaling-stroke"/>
    <rect x="-99" y="10" width="90" height="89" fill="#a5cbce" fill-opacity=".26" stroke="#9db3b0" vector-effect="non-scaling-stroke"/>
    <path d="M-108 14 v23" stroke="#788c89" stroke-width="3.5"/>
  </g>
  {#if store>0}<g opacity={store}>{@render clock(89,80,'≤24 h',store)}</g>{/if}
{:else}
  {@render burner(146,169,step===3?.8:step===4?.8+.2*roll:.22+.78*(1-ease(p,.02,.28)))}
  <Skillet metalHandle/>
  {#if level<1}
    <g opacity={1-level}><ellipse cx="146" cy="120" rx="90" ry="25" fill="#d5aa42" stroke="none" opacity=".15"/>{@render onions()}</g>
  {/if}
  {#if step===3}
    {@const unload=ease(p,.02,.165)}
    {@const leave=ease(p,.15,.24)}
    {#if leave<1}<g transform="translate({83-65*leave} {62-24*leave}) rotate({21*ease(p,.015,.07)}) scale(.44)" opacity={1-leave}>{@render plate()}</g>{/if}
    {#each cloves as s (s.i)}
      {@const slide=ease(unload,s.i*.019,s.i*.019+.25)}
      {@const fall=ease(unload,s.i*.019+.25,s.i*.019+.61)}
      <g transform="translate({mix(mix(83+24*s.x,113,slide),146+69*s.x,fall)} {mix(mix(60+3*s.y,71,slide),120+19*s.y,fall*fall)}) rotate({s.angle})" opacity={1-level}>{@render bite('garlic')}</g>
    {/each}
  {/if}
  {@render sauceSurface()}
  {#if step===3}
    {@const tip=ease(p,.13,.19)-ease(p,.36,.41)}
    {@const pour=ease(p,.178,.206)-ease(p,.35,.393)}
    {@const leave=ease(p,.382,.445)}
    {#if p>.109 && leave<1}<g opacity={ease(p,.109,.15)*(1-leave)} transform="translate({126-40*leave} {62-47*leave}) rotate({110*tip}) scale(.91) translate(-19 0)">{@render openedCan('tomato',1-level)}</g>{/if}
    {#if pour>0}<path d="M126 62 Q129 84 {mix(126,141,level)} 120" stroke="#c45b3c" stroke-width={5.8*pour}/>{/if}
    {@const fall=ease(p,.422,.50)}
    {@const mixIn=ease(p,.72,.87)}
    {#if p>.354 && p<.55}<g transform="translate({86+25*ease(p,.355,.405)-13*ease(p,.504,.55)} {69-6*ease(p,.504,.55)}) rotate({15-49*ease(p,.399,.449)}) scale(.82)" opacity={ease(p,.354,.393)-ease(p,.504,.55)}>{@render spoon()}</g>{/if}
    {#if p>.354 && mixIn<1}<g transform="translate({86+25*ease(p,.355,.405)+5*fall+16*mixIn} {mix(67,117,fall*fall)}) scale({.59+.33*mixIn} {.59-.28*mixIn})" opacity={ease(p,.354,.393)*(1-mixIn)}>{@render paste()}</g>{/if}
    {#each spices as s,k (s.x)}{@render spice(k)}{/each}
  {/if}
  {#if roll>0}
    {#each boils as b (b.i)}
      {@const f=(p*(step===4?4.8:3.3)+b.i*.337)%1}
      {@const strength=b.i%4===0?Math.sqrt(roll):ease(roll,.20,.85)}
      <ellipse cx={146+80*b.x} cy={120+20*b.y-1.5*f} rx={1.6+(2.2+3.1*roll)*f} ry={.85+(1.2+1.6*roll)*f} fill={f<.62?'#d47249':'none'} stroke="#ffc79b" stroke-width={1.2+.45*roll} opacity={Math.sin(Math.PI*f)*strength}/>
    {/each}
  {/if}
  <g opacity={.28+.59*roll}>{@render steam(141,90,p)}</g>
  {@render stirring(stir)}
  {#if step===5}<g opacity={ease(p,.09,.22)}>{@render clock(263,173,'10 min',part(p,.2,.96))}</g>{/if}
{/if}
