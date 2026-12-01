<svelte:options namespace="svg" />

<script lang="ts">
  import { bowl, board, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { cupPour, beat } from './PancakeBatter.svelte';
  import { shaker, tongs } from './KatsuCoating.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { dressing, leaf, greens, potatoHalf, topping } from './WarmRoastAsparagusSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const vinegar='#944e4c',oil='#d6b852',mustard='#c6a346';
  const grains=Array.from({length:14},(_,i)=>({i,dx:(i*17)%19-9,dy:(i*13)%7-3}));
</script>

{#snippet season(t:number, pepper:boolean)}
  {@const x=pepper?179:139}
  {#if t>0 && t<1}<g opacity={ease(t,0,.12)-ease(t,.78,1)}>{@render shaker(x,pepper,t)}</g>{/if}
  {#each grains as g (g.i)}
    {@const at=.1+.038*g.i}
    {@const fall=part(t,at,at+.30)}
    {#if fall>0}<ellipse cx={x+Math.sin(at*7*Math.PI)*5+g.dx*fall} cy={mix(65,118+g.dy,fall*fall)} rx="1.2" ry=".85" fill={pepper?'#534133':'#fff1d2'} stroke="none"/>{/if}
  {/each}
{/snippet}

{#if step===13}
  {@const v=part(p,0,.20)}
  {@const o=part(p,.17,.36)}
  {@const d=part(p,.32,.49)}
  {@const mustardFall=ease(d,.24,.63)}
  {@const sal=part(p,.405,.54)}
  {@const pep=part(p,.495,.625)}
  {@const whisk=part(p,.585,.97)}
  {@const blended=ease(whisk,.16,.89)}
    {@const wine=ease(v,.22,.71)}
    {@const olive=ease(o,.22,.71)}
    {@const swirl=Math.sin(whisk*8*Math.PI)*(1-blended)}
  <g transform="translate(160 121) scale(1.24 1.1)">{@render bowl()}</g>
  <g opacity={1-blended}>
    {#if wine>0}<ellipse cx={144+swirl*13} cy="121" rx={47*Math.sqrt(wine)} ry={11.4*Math.sqrt(wine)} fill={vinegar} stroke="#813e41" stroke-width="1"/>{/if}
    {#if olive>0}<ellipse cx={184-swirl*12} cy="120" rx={43*Math.sqrt(olive)} ry={9.8*Math.sqrt(olive)} fill={oil} stroke="#bc9c49" stroke-width="1"/><path d="M163 116 q12 -4 23 -2" fill="none" opacity={olive} stroke="#f3df8a" stroke-width="2"/>{/if}
    {#if d>0}<path d="M-8 1 q0 -4 4 -5 l2 -2 q1 3 6 3 q5 1 4 5 q-9 4 -16 -1Z" transform="translate({155+swirl*9} {mix(70,119,mustardFall*mustardFall)}) scale({1-.4*blended} {1-.30*mustardFall})" fill={mustard} stroke="#a88b3b" stroke-width="1.1"/>{/if}
    {@render season(sal,false)}{@render season(pep,true)}
  </g>
  {#if blended>0}<g transform="translate(160 121) scale(1.24 1.1)" opacity={blended}>{@render dressing(1)}</g>{/if}
  {#if v<1}{@render cupPour(v,148,121,vinegar,.44,58)}{/if}
  {#if p>=.17 && o<1}{@render cupPour(o,186,120,oil,.44,60)}{/if}
  {#if p>=.32 && d<1}<g transform="translate({155+45*ease(d,.58,.98)} {70-45*ease(d,.58,.98)}) rotate({-46*mustardFall}) scale(-.64 .64)">{@render spoon()}</g>{/if}
  {#if whisk>0 && whisk<1}
    {@const stir=ease(whisk,.08,.28)-ease(whisk,.79,.92)}
    <path d="M108 122 Q135 {108+4*Math.sin(whisk*24)} 165 118 T214 120 M168 127 q14 2 28 -1" fill="none" stroke="#e8cb88" opacity={stir*.85} stroke-width="2.4"/>
    {@render beat(160,118,whisk)}
  {/if}
{:else if step===14}
  {@const tip=ease(p,.025,.13)-ease(p,.24,.36)}
  {@const separated=ease(p,.13,.255)}
  {@const stow=ease(p,.25,.38)}
  {@const shift=ease(p,.255,.40)}
  {@const cx=160-22*shift}
  {@const lipX=cx+88+3*tip}
  {@const lipY=121-52*tip}
  {@const wave=part(p,.64,.965)}
  {@const pulse=Math.sin(4*Math.PI*wave)*Math.sin(Math.PI*wave)}
  {@const rx=267+14*stow}
  {@const ry=119-22*stow}
  <g transform="translate({rx} {ry}) scale(.44 .56)">{@render bowl()}{@render dressing(separated)}</g>
  <g transform="translate({lipX+4*pulse} {lipY-2*Math.abs(pulse)}) rotate({23*tip+4*pulse}) scale(1.24 1.1) translate(-71 0)">
    {@render bowl()}<g transform="translate({(69-62*Math.sqrt(1-.5*separated))*tip} 0)">{@render dressing(1-.5*separated)}</g>
  </g>
  {#if p>.117 && p<.27}
    {@const flow=ease(p,.117,.15)-ease(p,.243,.27)}
    <path d="M{lipX-4} {lipY+2} Q{rx-4} {lipY+7} {rx} {mix(lipY+2,ry,flow)}" fill="none" stroke="#bd924b" stroke-width={5.5*flow}/>
  {/if}
  {@const trayIn=ease(p,.31,.405)-ease(p,.64,.73)}
  {@const plateTip=ease(p,.37,.45)-ease(p,.65,.72)}
  {@const angle=27*plateTip*Math.PI/180}
  {@const edgeX=149-227*(1-trayIn)}
  {@const edgeY=45+29*plateTip}
  <g transform="translate({edgeX} {edgeY}) rotate({27*plateTip}) scale(.75 .61) translate(-85 0)">{@render plate()}</g>
  {#each greens as g (g.i)}
    {@const at=.45+.055*(1-g.x)+.005*(g.i%3)}
    {@const slide=1-ease(p,at-.08,at)}
    {@const fly=part(p,at,at+.085)}
    {@const dx=(-64+g.x*46)*slide}
    {@const dy=g.y*7*slide}
    {@const sx=edgeX+dx*Math.cos(angle)-dy*Math.sin(angle)}
    {@const sy=edgeY+dx*Math.sin(angle)+dy*Math.cos(angle)}
    {@const r=wave*2*Math.PI}
    {@const localX=g.x*Math.cos(r)-g.y*Math.sin(r)}
    {@const localY=g.y*Math.cos(r)+g.x*Math.sin(r)}
    {@const hop=Math.max(0,Math.sin(4*Math.PI*wave+.8*g.x))*Math.sin(Math.PI*wave)}
    <g transform="translate({mix(sx,cx+localX*72+4*pulse,fly)} {mix(sy,119+localY*15-21*hop,fly*fly)}) rotate({g.angle+27*plateTip*(1-fly)+wave*180+32*hop}) scale({mix(.49,.65,fly)})">{@render leaf(ease(wave,.12,.87))}</g>
  {/each}
  {#if p>.62 && p<.98}
    {@const reach=ease(p,.62,.68)-ease(p,.92,.98)}
    <g transform="translate({cx+24+32*Math.cos(wave*4*Math.PI)} {117+6*Math.sin(wave*4*Math.PI)-43*(1-reach)}) scale(.75)" opacity={reach}>{@render tongs(.46+.42*Math.cos(wave*4*Math.PI))}</g>
  {/if}
{:else if step===18}
  {@const tip=ease(p,.03,.13)-ease(p,.23,.32)}
  {@const pour=ease(p,.12,.23)}
  {@const away=ease(p,.27,.39)}
  {@const boardOut=ease(p,.605,.70)}
  {@const boardTip=ease(p,.205,.31)-ease(p,.605,.70)}
  {@const angle=17*boardTip*Math.PI/180}
  {@const boardWidth=.81-.2*boardTip}
  {@const edgeX=258-89*boardTip-315*boardOut}
  {@const edgeY=38+48*boardTip}
  {@const wave=part(p,.63,.95)}
  {@const pulse=Math.sin(Math.PI*4*wave)*Math.sin(Math.PI*wave)}
  {@const lipX=207+50*(1-tip)+120*away}
  {@const lipY=80-9*tip-38*away}
  <g transform="translate({edgeX} {edgeY}) rotate({17*boardTip}) scale({boardWidth} .53) translate(-281 -120)">{@render board()}</g>
  <g transform="translate({152+3*pulse} {127-2*Math.abs(pulse)}) rotate({3.5*pulse}) scale(1.43 1.10)">{@render bowl()}{@render dressing(.70*pour)}</g>
  <g transform="translate({lipX} {lipY}) rotate({-39*tip}) scale(.44 .56) translate(71 0)">
    {@render bowl()}<g transform="translate({-(69-62*Math.sqrt(1-pour))*tip} 0)">{@render dressing(1-pour)}</g>
  </g>
  {#if p>.11 && p<.255}
    {@const flow=ease(p,.11,.138)-ease(p,.222,.255)}
    <path d="M{lipX+2} {lipY+1} Q{lipX-12} {lipY+7} 187 {mix(lipY+4,126,flow)}" stroke="#b78c48" fill="none" stroke-width={4.5*flow}/>
  {/if}
  {#each topping as h (h.i)}
    {@const potato=Math.floor(h.i/2)}
    {@const side=h.i%2?1:-1}
    {@const at=.31+(3-potato%4)*.043+Math.floor(potato/4)*.017}
    {@const slide=1-ease(p,at-.085,at)}
    {@const drop=part(p,at,at+.115)}
    {@const dx=boardWidth*(71+(potato%4)*59+side*7-281)*slide}
    {@const dy=.53*(88+21.4*Math.floor(potato/4)-120)*slide}
    {@const sx=edgeX+dx*Math.cos(angle)-dy*Math.sin(angle)}
    {@const sy=edgeY+dx*Math.sin(angle)+dy*Math.cos(angle)}
    {@const sideTurn=wave*2*Math.PI}
    {@const x=h.x*Math.cos(sideTurn)-h.y*Math.sin(sideTurn)}
    {@const y=h.y*Math.cos(sideTurn)+h.x*Math.sin(sideTurn)}
    {@const hop=Math.max(0,Math.sin(wave*4*Math.PI+h.x*.7))*Math.sin(Math.PI*wave)}
    <g transform="translate({mix(sx,152+78*x+3*pulse,drop)} {mix(sy,125+15*y-16*hop,drop*drop)}) rotate({mix(side*9+17*boardTip,h.a+38*hop,drop)}) scale({mix(.49,.51,drop)*mix(-side,1,ease(drop,.25,.68))} {mix(.43,.51,drop)})">{@render potatoHalf(ease(wave,.05,.85))}</g>
  {/each}
  {#if p>.60 && p<.975}
    {@const reach=ease(p,.60,.69)-ease(p,.92,.975)}
    <g opacity={reach}><WoodenSpoon x={152+53*Math.cos(wave*Math.PI*4)} y={125+5*Math.sin(wave*Math.PI*4)-40*(1-reach)} angle={15+20*Math.sin(wave*Math.PI*4)}/></g>
  {/if}
  <g opacity={ease(p,.27,.6)*.58}>{@render steam(141,105,p)}</g>
{/if}
