<svelte:options namespace="svg" />
<script lang="ts">
  import { burner } from './CarbonaraFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { foundations } from './ChickenBasquaiseFood.svelte';
  import { pot, stream } from './OssobucoFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { part, ease, mix, bowl } from './ZucchiniKitchen.svelte';
  import { cuts, portion, chopped, bits, mixingBowl, sauce } from './BrownStewChickenFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
</script>

{#snippet oilHeating()}
  {@const t=.30*part(p,.035,.61)}
  {@const hot=ease(p,.45,.90)}
  {@render burner(160,180,.85*ease(p,.02,.28))}
  {@render foundations(ease(t,.05,.22))}
  <g transform="translate(0 -27)">{@render oilBottle(t)}</g>
  <g opacity={hot} fill="none" stroke="#ffe2a0" stroke-width="2">
    {#each [-1,0,1] as j (j)}
      {@const wave=Math.sin(p*32+j*2)}
      <path d="M{111+(j+1)*25+4*wave} {92+j*8} q7 {-3+wave} 15 -.7 t15 -1"/>
    {/each}
  </g>
{/snippet}

{#snippet batches()}
  {@const t=3*part(p,.025,.966)}
  <g transform="translate(94 109) scale(.63) translate(-160 -93)">{@render burner(160,180,.84)}{@render foundations(1,ease(t,.35,2.7))}</g>
  <g transform="translate(236 48) scale(.86 .92)">{@render plate()}</g>
  <g transform="translate(236 146) scale(.86 .92)">{@render plate()}</g>
  {#each cuts as c,i (c)}
    {@const b=Math.floor(i/2)}
    {@const n=i%2}
    {@const f=part(t-b)}
    {@const load=part(f,n*.15,n*.15+.15)}
    {@const land=ease(load,.10,.85)}
    {@const flip=part(f,.35+n*.14,.49+n*.14)}
    {@const flipUp=Math.sin(Math.PI*flip)}
    {@const take=part(f,.65+n*.16,.81+n*.16)}
    {@const move=ease(take,.10,.86)}
    {@const panX=94+(n?24:-23)}
    {@const panY=109+(n?4:-3)}
    {@const x=mix(mix(236+c.x*.95,panX,land),236+c.x*.95,move)}
    {@const y=mix(mix(48+c.y*.93,panY,land)-25*Math.sin(land*Math.PI)-6*flipUp,146+c.y*.97,move)-36*Math.sin(move*Math.PI)}
    {@const brown=.18*ease(f,.30,.39)+.63*ease(flip,.39,.61)}
    {@const grip=Math.max(ease(load,0,.1)-ease(load,.85,1),ease(flip,0,.13)-ease(flip,.85,1),ease(take,0,.1)-ease(take,.86,1))}
    <g transform="translate({x} {y}) rotate({c.a+10*flipUp}) scale(.79 {.79*(1-.80*flipUp)})">{@render portion(id,i,brown,.75-.48*brown)}</g>
    {#if grip>0}<g transform="translate({x} {y-2-9*(1-grip)}) rotate({n?-17:4}) scale(.56)" opacity={Math.min(1,grip*3)}>{@render tongs(1-grip)}</g>{/if}
    {#if land===1 && move===0 && flipUp<.8}
      <g transform="translate({panX} {panY})" fill="none" stroke="#f9d984" stroke-width="1" opacity={.55+.33*Math.sin(p*74)}><ellipse cx="-15" cy="4" rx="2.5" ry="1.2"/><ellipse cx="8" cy="7" rx="1.6" ry=".8"/></g>
    {/if}
  {/each}
{/snippet}

{#snippet drainOil()}
  {@const tilt=ease(p,.105,.36)-ease(p,.755,.975)}
  {@const discard=ease(p,.36,.78)}
  {@const bx=113+13*tilt}
  {@const by=104-42*tilt}
  {@const deg=32*tilt}
  {@const rad=deg*Math.PI/180}
  {@const lipX=bx+99*.77*Math.cos(rad)}
  {@const lipY=by+99*.77*Math.sin(rad)}
  {@const flow=ease(p,.32,.42)-ease(p,.731,.801)}
  <g transform="translate(113 104) scale(.77) translate(-160 -93)">{@render burner(160,180,0)}</g>
  <g transform="translate(221 155) scale(.49)">{@render bowl()}{#if discard>0}<ellipse rx={34*Math.sqrt(discard)} ry={6.7*Math.sqrt(discard)} fill="#ce9b49" stroke="none"/>{/if}</g>
  {@render stream(lipX,lipY,221,155,'#d7ad54',4.4,flow)}
  <g transform="translate({bx} {by}) rotate({deg}) scale(.77) translate(-160 -93)">
    {@render pot('#99784e')}
    <ellipse cx="160" cy="93" rx="92" ry="22" fill="#d1a459" opacity=".24" stroke="none"/>
    {#if discard<1}
      {@const radius=(92-19*tilt)*Math.sqrt(1-discard)}
      <ellipse cx={160+tilt*(92-radius)} cy="93" rx={radius} ry={(22-7*tilt)*Math.sqrt(1-discard)} fill="#d5a74a" stroke="none"/>
    {/if}
    <path d="M89 91 q11 -6 33 -7 m55 25 q21 0 34 -5" fill="none" stroke="#e7c582" stroke-width="1.8"/>
    {#each bits.slice(0,12) as b (b.i)}<path d="M{160+78*b.u*1.6} {93+28*b.v} l4 -1 1 1 -4 1Z" fill="#945e39" stroke="none"/>{/each}
  </g>
{/snippet}

{#snippet returnChicken()}
  {@const t=6*part(p,.02,.42)}
  {@const marinade=part(p,.47,.69)}
  {@const carrot=part(p,.77,.95)}
  {@const center=ease(p,.41,.53)}
  {@const px=mix(106,160,center)}
  {@const py=mix(103,93,center)}
  {@const s=mix(.70,1,center)}
  <g transform="translate({px} {py}) scale({s}) translate(-160 -93)">
    {@render burner(160,180,.52)}{@render pot('#aa854f')}
    {#if marinade>0}<ellipse cx="160" cy="93" rx={92*Math.sqrt(marinade)} ry={22*Math.sqrt(marinade)} fill={sauce} stroke="none"/>{/if}
    <path d="M83 94 q5 -5 19 -7 m99 15 q9 -1 16 -4" stroke={marinade>.5?'#b47a4c':'#dfbb76'} fill="none" stroke-width="2"/>
  </g>
  {#if p<.48}<g transform="translate({236+162*ease(p,.41,.48)} 134) scale(.86 .99)">{@render plate()}</g>{/if}
  {#each cuts as c,i (c)}
    {@const f=part(t-i)}
    {@const move=ease(f,.11,.86)}
    {@const x=mix(236+c.x*.95,px+c.x*1.33*s,move)}
    {@const y=mix(134+c.y*.96,py+c.y*1.12*s,move)-32*Math.sin(move*Math.PI)}
    <g transform="translate({x} {y}) rotate({c.a}) scale({mix(.78,.82*s,move)})">{@render portion(id,i,.81,.41+.42*marinade)}</g>
    {#if f>0 && f<1}<g transform="translate({x} {y-2-10*(1-ease(f,0,.11))-11*ease(f,.86,1)}) scale(.57)" opacity={ease(f,0,.09)-ease(f,.88,1)}>{@render tongs(1-ease(f,.02,.11)+ease(f,.86,.96))}</g>{/if}
  {/each}
  {#each [false,true] as isCarrot (isCarrot)}
    {@const load=isCarrot?carrot:marinade}
    {@const start=isCarrot?.7:.405}
    {@const end=isCarrot?.995:.745}
    {@const enter=ease(p,start,start+.045)}
    {@const leave=ease(p,end-.05,end)}
    {@const lipX=isCarrot?143:151}
    {@const lipY=isCarrot?68:66}
    {#each bits as b (b.i)}
      {#if (b.k===5)===isCarrot}
        {@const drop=part(load,.03+(b.i%7)*.059,.60+(b.i%7)*.059)}
        {#if drop>0}<g transform="translate({mix(lipX,px+b.u*85*s,drop)} {mix(lipY,py+b.v*18*s,drop*drop)}) rotate({b.a+43*(1-drop)}) scale({.73*s})">{@render chopped(b.k,b.i)}</g>{/if}
      {/if}
    {/each}
    {#if enter>0 && leave<1}
      {@const tip=ease(p,start+.022,start+.086)-ease(p,end-.068,end-.012)}
      <g transform="translate({lipX+55*(1-enter)+35*leave} {lipY-10*(1-enter)-8*leave}) rotate({-53*tip}) scale(.49) translate(71 0)" opacity={enter-leave}>
        {@render mixingBowl(isCarrot?0:1-load,true)}
        {#each bits as b (b.i)}{#if (b.k===5)===isCarrot && load<.03+(b.i%7)*.059}<g transform="translate({57*b.u} {11*b.v}) rotate({b.a})">{@render chopped(b.k,b.i)}</g>{/if}{/each}
      </g>
      {#if !isCarrot}{@render stream(lipX,lipY,px+14,py,sauce,4.2,ease(load,0,.12)-ease(load,.82,.99))}{/if}
    {/if}
  {/each}
{/snippet}

{#if step===6}{@render oilHeating()}{:else if step===8}{@render batches()}{:else if step===9}{@render drainOil()}{:else if step===10}{@render returnChicken()}{/if}
