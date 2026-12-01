<svelte:options namespace="svg" />

<script lang="ts">
  import Cutlet, { flake } from './TonkatsuPorkCutlet.svelte';
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { oilBottle, thermometer } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import Rack from './TonkatsuPorkRack.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  let { step, progress: p }: { step: number; progress: number } = $props();
  const inOil = [[113,114],[175,128]];
  const offsets = [[-46,-11],[46,-11],[-46,12],[46,12]];
  const tray = [[199,37],[239,37],[199,53],[239,53]];
  const bubbles = [[-22,-7],[-24,4],[-14,9],[3,12],[23,4],[22,-7],[7,-12]];
  const id = $props.id();
</script>

{#snippet pan(oil: number, heat: number)}
  {@render burner(146,178,heat)}<Skillet />
  {#if oil>0}
    <clipPath id="{id}-oil"><ellipse cx="146" cy="120" rx="96" ry="31" /></clipPath>
    <g clip-path="url(#{id}-oil)">
      <ellipse cx={mix(159,146,oil)} cy="122" rx={95*Math.sqrt(oil)} ry={29.7*Math.sqrt(oil)} fill="#c7a957" fill-opacity=".87" stroke="#9b8451" stroke-width="1.3" />
      <g fill="none" opacity={oil} stroke="#f4db8b" stroke-width="1.55"><path d="M61 123 q10 7 28 9 M115 99 q25 -6 49 -3 M188 143 l16 -4" />
        {#if heat>0}<path opacity={.35+.4*heat} d="M84 118 q7 -3 13 -.5 t12 -.5 M155 137 q8 -3 15 -1 t11 -1" transform="translate({2*Math.sin(p*34)} 0)" />{/if}
      </g>
    </g>
  {/if}
{/snippet}
{#snippet sizzle(x:number,y:number,heat:number,k=1)}
  <g transform="translate({x} {y})" opacity={heat} fill="#fff2c2" fill-opacity=".72" stroke="#fff1bc" stroke-width="1.3">
    {#each bubbles as [dx,dy],i (dx)}
      {@const f=(p*8+i*.23)%1}
      <ellipse cx={k*dx*(1+.1*f)} cy={k*dy-3*f} rx={1.4+1.5*f} ry={1+.9*f} opacity={1-f*.52} />
    {/each}
  </g>
{/snippet}

{#if step===10}
  {@const oil = ease(p,.052,.194)}
  {@const hot = ease(p,.22,.46)}
  {@const fall = ease(p,.60,.735)}
  {@const sink = ease(p,.733,.79)-ease(p,.805,.875)}
  {@render pan(oil,hot)}{@render oilBottle(p)}
  <g opacity={ease(p,.245,.31)*(1-ease(p,.53,.61))}>{@render thermometer(.68+.25*part(p,.245,.48),'180°C')}</g>
  {#if p>=.565}
    {@const x=143+4*fall}
    {@const y=55+65*fall+4.5*sink}
    <g transform="translate({x} {y}) rotate({-24+59*fall}) scale(2.25)" opacity={ease(p,.565,.6)*(1-.9*sink)}>{@render flake(0,.55*ease(p,.81,.94))}</g>
    {#if sink>0}<ellipse cx="147" cy="121" rx={4+7*sink} ry={1+2*sink} fill="none" stroke="#efcf83" stroke-width="1.1" opacity={sink} />{/if}
    {@render sizzle(147,120,ease(p,.79,.875),.57)}
  {/if}
{:else if step===11}
  {@const second = p>=.56}
  {@const phase = second?part(p,.56,.985):part(p,0,.46)}
  {@const between = p>=.46 && !second}
  <g transform="translate(81 48) scale(.66 .66)"><Rack /></g>
  <g transform="translate(219 46) scale(.59 .87)">{@render plate()}</g>
  {@render pan(1,1)}
  {#each tray as [sx,sy],i (tray[i])}
    {@const batch = Math.floor(i/2)}
    {@const k = i%2}
    {@const t = batch===0?part(p,0,.46):part(p,.56,.985)}
    {@const load = ease(t,.01+.118*k,.125+.118*k)}
    {@const flip = ease(t,.315+.085*k,.397+.085*k)}
    {@const unload = batch===0?ease(t,.78+.111*k,.887+.111*k):0}
    {@const x = mix(mix(sx,inOil[k][0],load),81+.66*offsets[i][0],unload)}
    {@const y = mix(mix(sy,inOil[k][1],load),48+.66*offsets[i][1],unload)-11*Math.sin(Math.PI*load)-14*Math.sin(Math.PI*flip)-18*Math.sin(Math.PI*unload)}
    {@const brown = (flip>.5?.79:.17*ease(t,.21+.06*k,.32+.06*k))+.21*ease(t,.48,.56)}
    {@const lift = Math.sin(Math.PI*flip)+Math.sin(Math.PI*unload)}
    {#if (flip>0 && flip<1) || (unload>0 && unload<1)}
      <g transform="translate({x+9} {y+3}) rotate(21) scale(.61)" opacity={Math.min(1,lift*8)}>{@render spatula()}</g>
    {/if}
    <g transform="translate({x} {y}) rotate({(k?5:-5)*load*(1-unload)}) scale({mix(mix(.52,.9,load),.62,unload)} {mix(mix(.40,.63,load),.46,unload)*(1-.92*Math.sin(Math.PI*flip))})"><Cutlet coating={3} {brown} /></g>
    {#if load>.8 && unload<.3}{@render sizzle(inOil[k][0],inOil[k][1],ease(load,.8,1)*(1-ease(unload,0,.3)),1.12)}{/if}
    {#if load>0 && load<1}<g transform="translate({x+10} {y-2}) rotate(17) scale(.58)" opacity={Math.min(1,8*Math.sin(Math.PI*load))}>{@render tongs(0)}</g>{/if}
  {/each}
  {#if !between && phase>.18 && phase<.59}
    <g opacity={ease(phase,.18,.22)*(1-ease(phase,.55,.59))}>{@render clock(50,87,'1½ min',phase<.4?part(phase,.20,.34):part(phase,.42,.57))}</g>
  {/if}
  {#if !between && phase>.50}
    {@const k = phase<.676?0:1}
    {@const insert = k===0?ease(phase,.50,.535)-ease(phase,.646,.676):ease(phase,.676,.711)-(second?0:ease(phase,.852,.886))}
    <g transform="translate({inOil[k][0]-171} {inOil[k][1]-134})">{@render thermometer(.68+.20*insert,'63°C')}</g>
  {/if}
  {#if between}<g opacity={1-ease(p,.543,.56)} transform="translate(-21 -12)">{@render thermometer(.68+.24*part(p,.46,.501),'180°C')}</g>{/if}
{:else if step===12}
  {@const zoom = ease(p,.02,.245)}
  {@const rackX = mix(81,199,zoom)}
  {@const rackY = mix(48,121,zoom)}
  {@const rackK = mix(.66,.93,zoom)}
  {@const panK = mix(1,.50,zoom)}
  {@const panX = -12*zoom}
  {@const panY = 9*zoom}
  <g transform="translate({panX} {panY}) scale({panK})">{@render pan(1,1-zoom)}</g>
  {@const rackHeight = rackK*(1+.14*zoom)}
  <g transform="translate({rackX} {rackY}) scale({rackK} {rackHeight})"><Rack /></g>
  {#each offsets as [dx,dy],i (offsets[i])}
    {@const k=i%2}
    {@const drop=i<2?1:ease(p,.245+.236*k,.475+.236*k)}
    {@const x=mix(panX+panK*inOil[k][0],rackX+dx*rackK,drop)}
    {@const y=mix(panY+panK*inOil[k][1],rackY+dy*rackHeight,drop)-31*Math.sin(Math.PI*drop)}
    {#if drop>0 && drop<1}
      <g transform="translate({x+9} {y+3}) rotate(21) scale({.48+.2*drop})" opacity={Math.min(1,Math.sin(drop*Math.PI)*9)}>{@render spatula()}</g>
    {/if}
    <g transform="translate({x} {y}) scale({mix(panK*.9,.94*rackK,drop)} {mix(panK*.63,.70*rackK,drop)})"><Cutlet coating={3} brown={1} /></g>
    {#if drop>0 && drop<1}
      {#each [-5,1,7] as d,j (d)}
        {@const drip=part(drop,.10+j*.13,.43+j*.13)}
        {#if drip>0 && drip<1}<ellipse cx={x+d} cy={y+6+22*drip*drip} rx="1" ry="2.3" fill="#d5b35e" stroke="none" opacity={1-drip} />{/if}
      {/each}
    {/if}
  {/each}
  {#if p>.69}<g opacity={ease(p,.69,.76)}>{@render clock(220,67,'5 min',part(p,.73,.975))}</g>{/if}
{/if}
