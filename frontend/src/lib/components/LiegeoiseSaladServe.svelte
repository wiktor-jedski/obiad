<svelte:options namespace="svg" />

<script lang="ts">
  import { bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { beat, cupPour } from './PancakeBatter.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { piece, salad, season, eggRound } from './LiegeoiseSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const oil='#d8b450',vinegar='#ddd8a1',mustard='#c79d3c';
  const eggSites=Array.from({length:12},(_,i)=>({i,col:i%6,row:Math.floor(i/6)}));
  const saltSites=[[-37,0],[-12,-5],[6,-8],[27,2],[13,7],[-19,9]];
  const taste=salad.find(s=>s.kind==='potato' && s.i===7)!;
  const finalX=(x:number)=>160+86*x;
  const finalY=(y:number)=>125+19*y;
</script>

{#snippet emulsion(amount:number)}
  {#if amount>0}<g transform="scale({Math.sqrt(amount)})"><ellipse rx="59" ry="12.4" fill="#d9ae53" stroke="#b08b45" stroke-width="1.3"/>
    <path d="M-48 -2 q9 -4 20 -4 M16 6 q12 1 23 -3" fill="none" stroke="#f5dd9b" stroke-width="1.9"/>
    <path d="M-19 2 l1 .3 M-9 -5 l1 .4 M5 1 l1 -.3 M21 -5 l.8 .2 M37 2 l1 .3" stroke="#bf893e" fill="none" stroke-width="1.6"/>
  </g>{/if}
{/snippet}
{#snippet servingBowl()}
  <g transform="translate(160 128) scale(1.50 1.06)">{@render bowl()}
    <path d="M-64 12 Q0 37 64 12 M-62 17 Q0 41 62 17" fill="none" stroke="#ede3bf" stroke-width="1.5"/>
    {#each [-41,-23,0,23,41] as dx,i (dx)}<path d="M-4 0 Q-3 -4 0 -2 Q3 -4 4 0 L0 4Z" transform="translate({dx} {35-7*(dx/41)**2}) rotate({(i-2)*-7})" fill="#e6d9ac" stroke="none"/>{/each}
  </g>
{/snippet}
{#snippet platedSalad()}
  {#each salad as s (s.key)}{#if s.key!==taste.key}<g transform="translate({finalX(s.x)} {finalY(s.y)}) rotate({s.angle})">{@render piece(s.kind,1)}</g>{/if}{/each}
{/snippet}

{#if step===14}
  {@const t=6*part(p,.015,.55)}
  {@const n=Math.min(5,Math.floor(t))}
  {@const f=t-n}
  {@const pour=ease(f,.15,.38)-ease(f,.63,.85)}
  {@const emptied=ease(f,.32,.61)}
  {@const lift=1-ease(f,0,.15)+ease(f,.76,1)}
  {@const olive=Math.min(3,n+(n<3?emptied:0))/3}
  {@const acid=Math.min(2,Math.max(0,n-3+(n>=3 && n<5?emptied:0)))/2}
  {@const dollop=n===5?emptied:0}
  {@const whisk=part(p,.55,.985)}
  {@const blend=ease(whisk,.12,.87)}
  {@const swing=12*Math.sin(whisk*8*Math.PI)*(1-blend)}
  {@const mx=n<3?140:n<5?185:162}
  {@const size=n===5?.61:.89}
  {@const lipY=74-23*lift}
  <g transform="translate(160 125) scale(1.27 1.02)">{@render bowl()}</g>
  <g opacity={1-blend}>
    {#if olive>0}<ellipse cx={145+swing} cy="124" rx={49*Math.sqrt(olive)} ry={11.2*Math.sqrt(olive)} fill={oil} stroke="#baa245" stroke-width="1.3"/>{/if}
    {#if acid>0}<ellipse cx={182-swing} cy="126" rx={37*Math.sqrt(acid)} ry={8*Math.sqrt(acid)} fill={vinegar} stroke="#bab685" stroke-width="1.2"/>{/if}
    {#if dollop>0}<path d="M-7 1 q0 -3 4 -5 l1.6 -2.4 q1.5 3.2 6 3.7 q4.5 .8 3.7 4.7 q-8 4 -15.3 -.3Z" transform="translate({162+swing*.5} {mix(76,124,dollop*dollop)})" fill={mustard} stroke="#a88035" stroke-width="1.15"/>{/if}
  </g>
  {#if blend>0}<g opacity={blend} transform="translate(160 125) scale(1.18 .99)">{@render emulsion(1)}</g>{/if}
  {#if p<.55}<g transform="translate({mx} {lipY}) rotate({-36*pour}) scale({size}) translate(12 -2)" opacity={1-.32*lift}>
    {@render spoon()}
    {#if emptied<1}<ellipse cx={-2-5*emptied} cy="-1.6" rx={11*(1-emptied)} ry={(n===5?4.6:4)*(1-emptied)} transform="rotate(-18)" fill={n<3?oil:n<5?vinegar:mustard} stroke="none"/>{/if}
  </g>
  {#if n<5 && f>.25 && f<.67}
    {@const head=part(f,.25,.39)}
    {@const tail=part(f,.52,.67)}
    <path d="M{mx} {lipY} Q{mx-2} {lipY+14} {mx-1} 124" fill="none" stroke={n<3?oil:vinegar} stroke-width="3.8" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>
  {/if}{/if}
  {#if whisk>0 && whisk<1}<path d="M109 124 Q134 {114+4*Math.sin(whisk*23)} 161 121 T203 119 M166 131 q15 1 28 -2" fill="none" stroke="#f0d68e" stroke-width="2.3" opacity={ease(whisk,.09,.22)-ease(whisk,.81,.94)}/>{/if}
  {#if whisk>0}{@render beat(160,123,whisk,false)}{/if}
{:else if step===15}
  {@const tip=ease(p,.02,.135)-ease(p,.266,.365)}
  {@const amount=ease(p,.128,.267)}
  {@const stow=ease(p,.29,.41)}
  {@const lipX=125+11*tip-180*stow}
  {@const lipY=65+7*tip-23*stow}
  {@const toss=part(p,.48,.96)}
  {@const turn=toss*4*Math.PI}
  {@const blend=ease(toss,.03,.87)}
  {@const nudge=3*Math.sin(turn)*Math.sin(toss*Math.PI)}
  <g transform="translate({lipX} {lipY}) rotate({35*tip}) scale(.57 .56) translate(-71 0)">{@render bowl()}<g transform="translate({58*amount} 0)">{@render emulsion(1-amount)}</g></g>
  <g transform="translate({160+nudge} 125) rotate({nudge*.8}) scale(1.4 1.15)">{@render bowl()}</g>
  {#if amount>0 && blend<1}<ellipse cx="145" cy="122" rx={36*amount} ry={8*amount} fill="#d9ae53" opacity={.88*(1-blend)} stroke="none"/>{/if}
  {#each salad as s (s.key)}
    {@const dx=mix(s.groupX,s.x,blend)}
    {@const dy=mix(s.groupY,s.y,blend)}
    {@const hop=Math.max(0,Math.sin(turn+s.x))*Math.sin(Math.PI*toss)}
    <g transform="translate({160+nudge+77*(dx*Math.cos(turn)-dy*Math.sin(turn))} {121+16*(dy*Math.cos(turn)+dx*Math.sin(turn))-19*hop}) rotate({s.angle+360*toss+22*hop})">{@render piece(s.kind,blend)}</g>
  {/each}
  {#if p>.115 && p<.284}
    {@const head=part(p,.115,.143)}
    {@const tail=part(p,.255,.284)}
    <path d="M{lipX-1} {lipY+2} Q141 86 144 121" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke="#d5ab52" stroke-width="5"/>
  {/if}
  {@render season(part(p,.265,.402),150,121)}{@render season(part(p,.36,.50),173,122,true)}
  {#if toss>0 && toss<1}
    {@const reach=ease(toss,0,.12)-ease(toss,.87,1)}
    <g opacity={reach}><WoodenSpoon x={160+nudge+50*Math.cos(turn)} y={122+7*Math.sin(turn)-30*(1-reach)} angle={12+21*Math.sin(turn)}/></g>
  {/if}
{:else if step===16}
  {@const dip=ease(p,.035,.16)}
  {@const lift=ease(p,.19,.39)}
  {@const tx=160+77*taste.x}
  {@const ty=121+16*taste.y}
  {@const sx=tx+49*lift}
  {@const sy=ty-(ty+26)*lift}
  <g transform="translate(160 125) scale(1.4 1.15)">{@render bowl()}</g>
  {#each salad as s (s.key)}
    {#if s.key!==taste.key || lift===0}<g transform="translate({160+77*s.x} {121+16*s.y}) rotate({s.angle})">{@render piece(s.kind,1)}</g>{/if}
  {/each}
  {#if p<.40}<g transform="translate({sx} {sy-37*(1-dip)}) rotate(6) scale(.8)" opacity={ease(p,.008,.075)}>{@render fork()}</g>
    {#if lift>0}<g transform="translate({sx} {sy}) rotate({taste.angle-27*lift})">{@render piece(taste.kind,1)}</g>{/if}
  {/if}
  {#if p>.41 && p<.67}{@render cupPour(part(p,.41,.67),159,123,vinegar,.11,58)}{/if}
  {@render season(part(p,.61,.8),139,123)}{@render season(part(p,.76,.966),181,122,true)}
  {#each saltSites as pt,i (pt)}<g opacity={ease(p,.66+i*.028,.70+i*.028)}><circle cx={160+pt[0]} cy={122+pt[1]} r="1.05" fill="#fff5da" stroke="none"/><circle cx={184+pt[0]} cy={121+pt[1]} r="1.1" opacity={ease(p,.82+i*.021,.85+i*.021)} fill="#534335" stroke="none"/></g>{/each}
{:else if step===19}
  {@const position=ease(p,.025,.22)}
  {@const tilt=ease(p,.22,.38)}
  {@const leave=ease(p,.76,.92)}
  {@const ax=mix(259,142,position)-203*leave}
  {@const ay=mix(125,75,position)-34*leave}
  {@const sx=mix(1.40,.77,position)}
  {@const sy=mix(1.15,.70,position)}
  {@const a=40*tilt}
  {@const rad=a*Math.PI/180}
  <g transform="translate({310*(1-position)} 0)">{@render servingBowl()}</g>
  <g transform="translate({ax} {ay}) rotate({a}) scale({sx} {sy}) translate(-71 0)">{@render bowl()}</g>
  {#each salad as s (s.key)}{#if s.key!==taste.key}
    {@const at=.36+.145*(1-s.x)+.014*(s.i%4)}
    {@const slide=1-ease(p,at-.14,at)}
    {@const fall=part(p,at,at+.15)}
    {@const dx=(-71+55*s.x)*sx*slide}
    {@const dy=(14*s.y-3.5)*sy*slide}
    <g transform="translate({mix(ax+dx*Math.cos(rad)-dy*Math.sin(rad),finalX(s.x),fall)} {mix(ay+dx*Math.sin(rad)+dy*Math.cos(rad),finalY(s.y),fall*fall)}) rotate({s.angle+a*(1-fall)}) scale({mix(1-.42*position,1,fall)})">{@render piece(s.kind,1)}</g>
  {/if}{/each}
{:else if step===20}
  {@const t=6*part(p,.045,.897)}
  {@const k=Math.min(5,Math.floor(t))}
  {@const f=t-k}
  {@const carry=ease(f,.19,.70)}
  {@const next=Math.min(5,k+1)}
  {@const back=ease(f,.73,1)}
  {@const out=ease(p,.90,.98)}
  {@const x0=(c:number)=>74+(c-2.5)*12.6}
  {@const x1=(c:number)=>160+(c-2.5)*25.4}
  {@const x=mix(mix(x0(k),x1(k),carry),x0(next),back)}
  {@const y=mix(mix(55,124,carry)-25*Math.sin(Math.PI*carry),55,back)-20*Math.sin(Math.PI*back)}
  <g transform="translate({74-147*out} 55) scale(.60 .64)">{@render plate()}</g>
  {@render servingBowl()}{@render platedSalad()}
  {#if p<.96}<g transform="translate({x-147*out} {y+3-10*(1-ease(f,0,.15))-16*Math.sin(Math.PI*back)}) rotate({-14*carry*(1-back)}) scale(.83)" opacity={1-out}>{@render spoon()}</g>{/if}
  {#each eggSites as e (e.i)}
    {@const lifted=ease(t,e.col+.19,e.col+.70)}
    {@const row=e.row?1:-1}
    <g transform="translate({mix(x0(e.col),x1(e.col),lifted)} {mix(55+row*4.4,123+row*8.6+1.6*Math.cos(e.col),lifted)-25*Math.sin(Math.PI*lifted)}) rotate({-6+row*6*lifted}) scale({mix(.38,.70,lifted)} {mix(.39,.63,lifted)})">{@render eggRound(e.col)}</g>
  {/each}
{/if}
