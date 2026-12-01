<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { egg } from './MushroomCroquetteFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { bubbles } from './PierogiFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { pod, season, wedge } from './LiegeoiseSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const potatoes = Array.from({length:12},(_,i)=>({i,batch:Math.floor(i/3),j:i%3,x:(Math.floor(i/3)-1.5)*22+((i%3)%2-.5)*11,y:(Math.floor(i%3/2)-.5)*10+2*Math.cos(i),angle:(i*61)%130-65}));
  const beans=sites(10);
  const water='#a9c5be';
</script>

{#snippet starchyWater()}
  <ellipse cx="160" cy="112" rx="60.4" ry="15" fill={water} stroke="none" opacity=".27"/>
  <path d="M102 113 C128 123 172 128 218 112 Q209 126 164 127 Q125 128 102 117Z" fill="#c4d2bd" stroke="none" opacity=".55"/>
{/snippet}
{#snippet steamPot(t:number,heat:number)}
  {@render bubbles(t,heat)}
  {#if heat>0}<g opacity={heat}>{@render steam(157,93,t)}</g>{/if}
{/snippet}
{#snippet wetPotato(a:number,s=.63)}
  <g transform="rotate({a}) scale({s}) translate(6 2)">{@render wedge()}</g>
{/snippet}

{#if step===3 || step===8}
  {@const potato=step===3}
  {@const hot=potato?ease(p,.45,.79):.84+.16*ease(p,.45,.78)}
  {@const tip=ease(p,.02,.18)}
  {@const away=ease(p,.48,.61)}
  {@const ax=128-172*away}
  {@const ay=65-26*away}
  {@const a=(potato?27:38)*tip}
  {@const rad=a*Math.PI/180}
  {@const check=potato?ease(p,.75,.83)-ease(p,.92,.99):0}
  {@const lift=potato?ease(p,.833,.88)-ease(p,.91,.948):0}
  <g transform="translate({ax} {ay}) rotate({a}) scale(.72 .64) translate({potato?-82:-60} 0)">{#if potato}{@render plate()}{:else}{@render colander()}{/if}</g>
  {@render burner(160,172,hot)}<SoupVessel fill={water}/>
  {#if potato}
    {#each potatoes as v (v.i)}
      {@const at=.16+.021*(11-v.i)}
      {@const slide=1-ease(p,at-.14,at)}
      {@const drop=part(p,at,at+.135)}
      {@const dx=(-56+.62*v.x)*slide}
      {@const dy=v.y*.68*slide}
      <g transform="translate({mix(ax+dx*Math.cos(rad)-dy*Math.sin(rad),160+v.x,drop)} {mix(ay+dx*Math.sin(rad)+dy*Math.cos(rad),109+v.y,drop*drop)-(v.i===6?17*lift:0)+hot*Math.sin(28*p+v.i)*.80})">{@render wetPotato(v.angle+a*(1-drop))}</g>
    {/each}
  {:else}
    {#each beans as v (v.i)}
      {@const at=.15+.026*(9-v.i)}
      {@const slide=1-ease(p,at-.13,at)}
      {@const drop=part(p,at,at+.14)}
      {@const dx=(-43+22*v.x)*slide}
      {@const dy=4*v.y*slide}
      <g transform="translate({mix(ax+dx*Math.cos(rad)-dy*Math.sin(rad),160+v.x*30,drop)} {mix(ay+dx*Math.sin(rad)+dy*Math.cos(rad),112+8*v.y,drop*drop)+hot*drop*Math.sin(26*p+v.i)*.8}) rotate({mix(v.angle*.33+a,v.angle*.44,drop)}) scale(.56 .62)">{@render pod(ease(p,.40,.83))}</g>
    {/each}
  {/if}
  {@render starchyWater()}{@render steamPot(p,hot)}
  {#if potato}{@render season(part(p,.43,.63),170,111)}
    {#if check>0}<g transform="translate({160+potatoes[6].x} {109+potatoes[6].y-17*lift-35*(1-check)}) scale(.72)" opacity={check}>{@render fork()}</g>{/if}
  {/if}
{:else if step===4}
  {@const hot=ease(p,.32,.78)}
  <g transform="translate(80 95) scale(.66) translate(-160 -112)">
    {@render burner(160,171,.75)}<SoupVessel fill={water}/>
    {#each potatoes as v (v.i)}<g transform="translate({160+v.x} {109+v.y})">{@render wetPotato(v.angle)}</g>{/each}
    {@render starchyWater()}{@render steamPot(p,.68)}
  </g>
  <g transform="translate(216 121) scale(.94) translate(-160 -112)">
    {@render burner(160,171,hot)}<SoupVessel fill="#a1c9ce"/>
    <clipPath id="{id}-egg-pan"><path d="M94 30 H226 V112 H221 C219 132 101 132 99 112 H94Z"/></clipPath>
    {#each [140,179] as x,i (x)}
      {@const at=.02+i*.18}
      {@const lower=ease(p,at,at+.21)}
      {@const retreat=ease(p,at+.21,at+.32)}
      {#if retreat<1}<g transform="translate({x+2+25*retreat} {65+51*lower-39*retreat}) scale(.49)" opacity={1-retreat}>{@render spoon()}</g>{/if}
      <g clip-path="url(#{id}-egg-pan)"><g transform="translate({x} {61+54*lower+hot*Math.sin(23*p+i*3)}) rotate({i?14:-20}) scale(.64)">{@render egg(true)}</g></g>
    {/each}
    <ellipse cx="160" cy="112" rx="60.5" ry="15.2" fill="#9dc6ca" stroke="none" opacity=".56"/>
    {#if hot>0}<path d="M129 112 q10 2 21 0 M168 116 q12 2 23 -1" fill="none" stroke="#d7e4dc" stroke-width="1.3" opacity={hot}/>{/if}
    {@render steamPot(p,hot)}
  </g>
{:else if step===5}
  {@const t=4*part(p,.035,.94)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@const collect=ease(f,.07,.22)}
  {@const carry=ease(f,.25,.58)}
  {@const empty=ease(f,.58,.73)}
  {@const back=ease(f,.75,1)}
  {@const sx=91+.87*(k-1.5)*22}
  {@const nx=91+.87*(Math.min(3,k+1)-1.5)*22}
  {@const dx=226+(k-1.5)*13}
  {@const spoonX=mix(mix(sx,dx,carry),nx,back)}
  {@const spoonY=mix(mix(110+7*(1-collect),121,carry)-39*Math.sin(Math.PI*carry),112,back)-25*Math.sin(Math.PI*back)}
  <g transform="translate(91 111) scale(.87) translate(-160 -112)">
    {@render burner(160,171,.30)}<SoupVessel fill={water}/>
    {#each potatoes as v (v.i)}
      {#if v.batch>k || (v.batch===k && carry===0)}
        <g transform="translate({160+v.x} {109+v.y})">{@render wetPotato(v.angle)}</g>
      {/if}
    {/each}
    {@render starchyWater()}{@render steamPot(p,.52)}
  </g>
  <g transform="translate(230 137) scale(.79 .86)">{@render plate()}</g>
  {#if p<.975}<g transform="translate({spoonX} {spoonY}) rotate({-24*empty*(1-back)}) scale(.86)" opacity={1-ease(p,.925,.975)}>{@render slotted()}</g>{/if}
  {#each potatoes as v (v.i)}
    {#if v.batch<k || (v.batch===k && carry>0)}
      {@const fly=v.batch<k?1:carry}
      {@const fall=v.batch<k?1:empty}
      {@const lx=(v.j%2-.5)*12}
      {@const ly=(Math.floor(v.j/2)-.5)*6}
      {@const sourceX=91+.87*v.x}
      {@const sourceY=111+.87*(-3+v.y)}
      <g transform="translate({mix(mix(sourceX,226+(v.batch-1.5)*13+lx,fly),230+(v.batch-1.5)*23+lx,fall)} {mix(mix(sourceY,119+ly,fly)-39*Math.sin(Math.PI*fly),133+ly+1.4*Math.cos(v.i),fall*fall)})">{@render wetPotato(v.angle+15*fall,.56)}</g>
    {/if}
  {/each}
  {#if carry>0 && carry<1}<g fill="#a7c7c7" stroke="none">{#each [-9,3,11] as d,i (d)}
    {@const drop=(carry*2+i*.33)%1}
    <ellipse cx={spoonX+d} cy={spoonY+6+13*drop} rx="1.2" ry="2.3" opacity={Math.sin(Math.PI*drop)*(1-carry)}/>
  {/each}</g>{/if}
{:else if step===9}
  {@const tilt=ease(p,.02,.18)}
  {@const away=ease(p,.43,.57)}
  {@const ax=139-195*away}
  {@const ay=78-22*away}
  {@const rad=52*tilt*Math.PI/180}
  {@const stream=ease(p,.12,.17)-ease(p,.39,.45)}
  {@const level=1-ease(p,.15,.43)}
  {@const run=ease(p,.44,.53)-ease(p,.84,.96)}
  {@const rinse=ease(p,.50,.84)}
  {@const cx=195-21*rinse}
  {@render basin()}
  <g transform="translate({cx} 118) scale(1.09 .86)">{@render colander()}</g>
  {#if stream>0}<path d="M{ax} {ay} Q162 82 185 116" fill="none" stroke="#a4c4bf" stroke-width={9*stream}/><path d="M{ax} {ay} Q162 82 185 116" fill="none" stroke="#dadfcd" stroke-width={2*stream}/>{/if}
  <g transform="translate({ax} {ay}) rotate({52*tilt}) scale(.73) translate(-223 -112)"><SoupVessel fill="#888e84"/>
    {#if level>0}<ellipse cx={160+61*(1-level)} cy="112" rx={61*level} ry={15.5*Math.sqrt(level)} fill={water} stroke="none"/>{/if}
  </g>
  {#each beans as b (b.i)}
    {@const at=.16+.021*b.i}
    {@const slide=1-ease(p,at-.13,at)}
    {@const drop=part(p,at,at+.12)}
    {@const dx=.73*(-63+30*b.x)*slide}
    {@const dy=.73*(8*b.y-1)*slide}
    <g transform="translate({mix(ax+dx*Math.cos(rad)-dy*Math.sin(rad),cx+26*b.x,drop)} {mix(ay+dx*Math.sin(rad)+dy*Math.cos(rad),116+6*b.y,drop*drop)}) rotate({mix(52*tilt+b.angle*.4,b.angle*.38,drop)}) scale({mix(.43,.75,drop)} .58)">{@render pod(1)}</g>
  {/each}
  <g opacity={1-ease(p,.45,.62)}>{@render steam(174,100,p)}</g>
  <g opacity={ease(p,.42,.49)}>{@render shower(184,40,61,run)}</g>
  <g fill="#9cc9ce" stroke="none" opacity={Math.max(run,stream)}>
    {#each [-23,-14,-2,9,24] as x,i (x)}
      {@const fall=(p*6+i*.21)%1}
      <ellipse cx={cx+x} cy={151+18*fall} rx="1.5" ry="3" opacity={Math.sin(Math.PI*fall)}/>
    {/each}
  </g>
{/if}
