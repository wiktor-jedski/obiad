<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, measuringCup } from './CarbonaraFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { paste } from './ChickenCouscousFood.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { timer } from './PadThai.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { tin } from './SamlarKariKhmerRedCurryFood.svelte';
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { pot, chillies, brothSurface, jet, scatter, stock, fried, swirl } from './LaksaKingPrawnNoodlesFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const spread=$derived(step===5?ease(p,.50,.92):Number(step>5));
  const diluted=$derived(step===7?ease(p,.214,.53):Number(step>7));
  const milk=$derived(step===8?ease(p,.23,.69):Number(step>8));
  const mixed=$derived(step===7?ease(p,.53,.90):Number(step>7));
  const chilliLoad=$derived(step===4?part(p,.29,.70):1);
  const oil=$derived(step===4?ease(p,.077,.206):1);
  const stir=$derived(step===5?part(p,.51,.92):step===7?part(p,.54,.93):step===9?part(p,.61,.90):0);
  const simmer=$derived(step===4?.42*ease(p,.63,.88):step===5?.44:step===8?ease(p,.57,.91):step===9?.82:0);
  const pasteSites=[[-23,-2,1.12],[13,3,1.12],[35,-4,.79]];
  const amber='#986037';
</script>

{#snippet pasteMeasure()}
  {#each pasteSites as s,i (s)}
    {@const q=part(p,.01+i*.155,.19+i*.155)}
    {@const fall=part(q,.39,.69)}
    {@const tip=ease(q,.12,.43)}
    {@const leave=ease(q,.68,1)}
    {@const x=160+s[0]}
    {@const sy=64}
    {#if p>=.01+i*.155 || i===0}
      {#if q<1}<g transform="translate({x+32*leave} {sy-3*leave}) rotate({15-41*tip}) scale(.82)" opacity={1-leave}>{@render spoon()}</g>{/if}
      {#if spread<1}
        <g transform="translate({x-3*tip+16*Math.sin(stir*4*Math.PI)*spread} {mix(sy-2,110+s[1],fall*fall)}) rotate({-35*tip*(1-fall)}) scale({s[2]*(1+.73*spread)} {s[2]*(1-.62*spread)})" opacity={1-spread}>{@render paste()}</g>
      {/if}
    {/if}
  {/each}
{/snippet}
{#snippet stockPour()}
  {@const firstTip=ease(p,.02,.15)}
  {@const angle=33*firstTip+48*ease(p,.15,.51)-81*ease(p,.54,.69)}
  {@const away=ease(p,.54,.69)}
  {#if away<1}
    {@render jet(p,.15,.46,169,74,156,111,stock,5.8)}
    <g transform="translate({169+23*away} {43+31*firstTip-22*away}) rotate({-angle}) scale(.97) translate(27 25)" opacity={1-away}>
      {@render measuringCup(0,stock)}
      <clipPath id="{id}-jug"><path d="M-25 -24 L-16 -22 H20 L16 19 Q0 23 -15 19 L-19 -17Z"/></clipPath>
      {#if p<.52}
        <g clip-path="url(#{id}-jug)" opacity={1-ease(p,.48,.52)} style="mix-blend-mode:multiply">
          <g transform="translate(-27 -25) rotate({angle})"><rect x="-90" y={17.4*(1-firstTip)} width="180" height="120" fill={stock} stroke="none"/></g>
        </g>
      {/if}
    </g>
  {/if}
{/snippet}
{#snippet coconut()}
  {@const tip=ease(p,.03,.19)-ease(p,.50,.66)}
  {@const out=ease(p,.54,.71)}
  {#if out<1}
    {@render jet(p,.17,.48,179,54,170,109,'#fff2d6',7.1)}
    <g transform="translate({179+52*out} {54-10*out}) rotate({-105*tip}) scale(1.08) translate(18 0)" opacity={1-out}>{@render tin('coconut',1-ease(p,.18,.52))}</g>
  {/if}
{/snippet}
{#snippet fishSauce()}
  {@const leave=ease(p,.50,.62)}
  {#if leave<1}
    <g transform="translate({70-50*leave} {74-15*leave}) scale(.52)" opacity={1-leave}>
      {@render bowl()}<ellipse rx="63" ry="13.7" fill={amber} stroke="none"/>
      <path d="M-24 26 L-15 20 L-16 25 Q-2 12 13 22 Q20 25 21 27 Q4 38 -15 29 L-23 34Z" fill="#d9e8d4" stroke="#477577" stroke-width="1.5"/><circle cx="11" cy="24.7" r="1.6" fill="#477577" stroke="none"/>
    </g>
  {/if}
  {#each [-1,1] as side,i (side)}
    {@const q=part(p,i*.25,.26+i*.25)}
    {@const scoop=ease(q,.05,.24)}
    {@const travel=ease(q,.26,.60)}
    {@const emptied=ease(q,.63,.84)}
    {@const out=ease(q,.84,.99)}
    {@const x=mix(70,157+side*13,travel)}
    {@const y=74-16*(1-scoop)-21*Math.sin(Math.PI*travel)-7*travel}
    {#if (i===0 || p>=.25) && q<1}
      <g transform="translate({x+14*out} {y-6*out}) rotate({-45*emptied}) scale(.68)" opacity={1-out}>
        {@render spoon()}<ellipse cy="-1.6" rx={11*scoop*(1-emptied)} ry={4*scoop*(1-emptied)} transform="rotate(-16)" fill={amber} stroke="none"/>
      </g>
      {@render jet(q,.62,.78,x-5,y+1,x-7,110,amber,2.9)}
    {/if}
    <ellipse cx={150+side*13} cy="110" rx={9*emptied*(1+stir)} ry={3.3*emptied} fill={amber} opacity={.83*(1-ease(stir,0,.65))} stroke="none"/>
  {/each}
{/snippet}

{@render burner(160,182,step===4?.74*ease(p,0,.15):step===8?.72+.22*simmer:.74)}
{@render pot('#897665')}
{#if oil>0}<g transform="translate(160 111) scale({Math.sqrt(oil)})"><ellipse rx="70" ry="15.7" fill="#dcb85e" stroke="#be9451" stroke-width="1.4"/><path d="M-56 -2 q7 -5 16 -5 m27 16 q12 1 23 -.5" fill="none" stroke="#f5dc8e" stroke-width="2"/></g>{/if}
{#if spread>0}<ellipse cx="160" cy="111" rx={70*Math.sqrt(spread)} ry={16*Math.sqrt(spread)} fill={fried} stroke="none"/>{/if}
{#if diluted>0}
  <ellipse cx={mix(156,160,diluted)} cy="110" rx={77.2*Math.sqrt(diluted)} ry={19.2*Math.sqrt(diluted)} fill={`rgb(${mix(207,187,mixed)} ${mix(171,96,mixed)} ${mix(102,49,mixed)})`} stroke="none"/>
  {#if step===7}{@render swirl(stir,fried,diluted*(1-.82*mixed))}{/if}
  {@render brothSurface(milk)}
{/if}
{#if step===8}
  <clipPath id="{id}-liquid"><ellipse cx="160" cy="110" rx="77" ry="19.4"/></clipPath>
  <g clip-path="url(#{id}-liquid)"><g transform="translate(170 109) scale({ease(p,.235,.45)}) translate(-170 -109)">{@render swirl(part(p,.23,.83),'#fff2cf',1-ease(p,.49,.83),170,109)}</g></g>
{/if}
{#if step===4 && p>=.29}{@render scatter(chilliLoad)}{/if}
{#if step!==4 || p>=.29}{@render chillies(stir,step===4?ease(p,.64,.92):1,diluted,chilliLoad)}{/if}
{@render bubbles(p,160,110,66,14,simmer)}
{#if step===4}
  <g transform="translate(0 -8)">{@render oilBottle(p)}</g>
{:else if step===5}{@render pasteMeasure()}
{:else if step===7}{@render stockPour()}
{:else if step===8}{@render coconut()}
{:else if step===9}
  {@render fishSauce()}
  {#if p>.49}<g opacity={1-.86*ease(p,.72,.95)}>{@render seasoning(part(p,.49,.78),'salt',176,111,23)}</g>{/if}
{/if}
{#if step===5 || step===7 || step===9}
  {@const start=step===5?.46:step===7?.49:.57}
  {@const reach=ease(p,start,start+.07)-ease(p,.91,.995)}
  {#if reach>0}
    {@render swirl(stir,step===9?'#bd773e':'#f1ab66',.67*Math.sin(stir*Math.PI))}
    <g opacity={Math.min(1,reach*4)}><WoodenSpoon x={160+43*Math.sin(4*Math.PI*stir)+26*(1-reach)} y={110-8*Math.cos(4*Math.PI*stir)-42*(1-reach)} angle={20+14*Math.sin(stir*4*Math.PI)}/></g>
  {/if}
{/if}
{#if step===4 || step===5}
  {@const start=step===4?.63:.53}
  {#if p>start}<g opacity={ease(p,start,start+.08)}>{@render timer('1 min',part(p,start,.98))}</g>{/if}
{:else if step===8 || step===9}<g opacity={simmer}>{@render steam(133,88,p)}{@render steam(185,86,p+.3)}</g>{/if}
