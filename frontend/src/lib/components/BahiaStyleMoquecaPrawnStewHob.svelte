<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import PadThaiBite from './PadThaiBite.svelte';
  import { burner, grain } from './RisottoPot.svelte';
  import { ease, mix, part, bowl } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { bubbles, plate } from './PierogiFood.svelte';
  import { crescent } from './BakedWhiteSausageWithOnionAndApplesFood.svelte';
  import { pepperRibbon } from './PaprikaCreamPorkStewFood.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { bite } from './StuffedPepperFood.svelte';
  import { salt } from './RatatouilleFood.svelte';
  import { prawnInk, prawn, prawns, pour, spoonDose, seasoning } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  type Food='onions'|'pepper'|'tomato'|'prawns'|'herbs';
  const positions={onions:sites(21),pepper:sites(10),tomato:sites(16),prawns:sites(prawns.length),herbs:sites(19)};
  const specks=sites(27), rice=sites(53);
  const ladled=[6,1];
  const doses=[
    {kind:'chilli',start:.25,end:.38,x:152},
    {kind:'paprika',start:.38,end:.49,x:163},
    {kind:'paprika',start:.49,end:.60,x:163},
    {kind:'garlic',start:.60,end:.725,x:174},
  ] as const;
  const milk=$derived(step<9?0:step===9?ease(p,.42,.76):1);
  const reduced=$derived(step<10?0:step===10?ease(p,.14,.95):1);
  const marinated=$derived(step<11?0:step===11?ease(p,.17,.48):1);
  const cooked=$derived(step<12?0:step===12?ease(p,.14,.92):1);
  const soften=$derived(step===7?ease(p,.57,.97):1);
  const turn=$derived(step===7?ease(p,.57,.95):step===8?ease(p,.72,.96):0);
  const serve=$derived(step===13?ease(p,.21,.38):0);
  const serving=$derived(step===13?2*part(p,.40,.96):0);
  const potX=$derived(mix(160,84,serve)), potY=$derived(mix(117,94,serve)), size=$derived(mix(1.24,.82,serve));
  const depth=$derived(4.5*reduced-2.6*marinated);
  const level=$derived(112+depth);
  const sauce=$derived(`hsl(${mix(12,26,milk)-5*reduced} ${mix(61,74,milk)}% ${mix(46,71,milk)-12*reduced+2*marinated}%)`);
  const gentle=$derived(step===10?ease(p,.025,.3):step===11?.4:step===12?1:0);
  function amount(kind:Food) {
    if(kind==='onions')return step===7?part(p,.245,.585):1;
    if(kind==='pepper')return step===8?part(p,0,.255):1;
    if(kind==='tomato')return step===9?part(p,0,.34):1;
    if(kind==='prawns')return step===11?part(p,0,.61):1;
    return step===13?part(p,0,.235):0;
  }
  function dx(kind:Food,i:number) { return kind==='prawns'?prawns[i][0]:positions[kind][i].x*(kind==='pepper'?45:52); }
  function dy(kind:Food,i:number) { return kind==='prawns'?prawns[i][1]:positions[kind][i].y*10; }
</script>

{#snippet morsel(kind:Food,i:number)}
  {#if kind==='onions'}
    {#if i%3===0}<g transform="scale(.7 .77)">{@render crescent(soften)}</g>
    {:else}<g transform="scale(.62)"><PadThaiBite kind="onion"/></g>{/if}
  {:else if kind==='pepper'}<g transform="scale(.53 .68)">{@render pepperRibbon(i)}</g>
  {:else if kind==='tomato'}<g transform="scale(.72)">{@render bite('tomato')}</g>
  {:else if kind==='prawns'}<g transform="scale(.64 .52)">{@render prawn(id)}</g>
  {:else}<g transform="scale(.77)">{@render chopped()}</g>{/if}
{/snippet}

<!-- The tip of each prep bowl stays at its pouring point. Both food and marinade
     move in its coordinate system until they cross that lip. -->
{#snippet transfer(kind:Food)}
  {@const t=amount(kind)}
  {@const angle=36*ease(t,.11,.31)}
  {@const a=angle*Math.PI/180}
  {@const leave=ease(t,.78,1)}
  {@const enter=kind==='onions'?ease(t,0,.09):1}
  {@const lipX=132-34*(1-enter)-64*leave}
  {@const lipY=64-15*(1-enter)-54*leave}
  {@const b=kind==='herbs'?.42:.62}
  {#if t<1}
    <g transform="translate({lipX} {lipY}) rotate({angle}) scale({b}) translate(-65 0)" opacity={enter*(1-leave)}>
      {@render bowl()}
      {#if kind==='prawns'}
        {@const drain=ease(t,.23,.70)}
        <ellipse cx={50*drain} rx={61*(1-drain)} ry={13*(1-drain)} fill="#d5dc9c" opacity=".8" stroke="none" />
      {/if}
    </g>
    {#if kind==='prawns' && t>.22 && t<.77}
      {@const head=ease(t,.22,.33)}
      {@const tail=ease(t,.66,.77)}
      <path d="M132 64 Q143 77 149 {level}" fill="none" stroke="#dce4aa" stroke-width="3.8" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>
    {/if}
  {/if}
  {#each positions[kind] as s (s.i)}
    {@const i=s.i}
    {@const start=.24+.37*i/(positions[kind].length-1)}
    {@const slide=ease(t,start-.14,start)}
    {@const drop=part(t,start,start+.18)}
    {@const x=dx(kind,i)}
    {@const y=dy(kind,i)}
    {@const x0=(x-65)*(1-slide)*b}
    {@const y0=(y-2)*(1-slide)*b}
    {@const swirl=turn*2*Math.PI}
    {@const endX=160+x*Math.cos(swirl)-y*3.7*Math.sin(swirl)}
    {@const endY=level+y*Math.cos(swirl)+x/4.5*Math.sin(swirl)}
    {@const taken=kind==='prawns' && step===13 && ((i===ladled[0] && serving>=.25)||(i===ladled[1] && serving>=1.25))}
    {#if !taken}
      <g transform="translate({mix(lipX+x0*Math.cos(a)-y0*Math.sin(a),endX,drop)} {mix(lipY+x0*Math.sin(a)+y0*Math.cos(a),endY,drop*drop)}) rotate({(kind==='prawns'?prawns[i][2]:s.angle*.50)+angle*(1-drop)+9*Math.sin(swirl)}) scale({mix(b,1,drop)})" opacity={enter*(kind==='onions'?1-.54*milk:kind==='pepper'?1-.19*milk:1)}>
        {@render morsel(kind,i)}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet saltPan(t:number)}
  {@render salt(178,62,t)}
  {#each specks as s (s.i)}
    {@const f=part(t,.13+.02*s.i,.36+.02*s.i)}
    {#if f>0 && f<1}<g transform="translate({178+s.x*9*f} {63+49*f*f}) scale(.72)">{@render seasoning('salt',s.i)}</g>{/if}
  {/each}
{/snippet}
{#snippet pot()}
  <g transform="translate(160 169)">{@render burner(step!==13 && (step!==7 || p>.02))}</g>
  <SoupVessel fill={step<9?'#846c53':'#915c42'} />
  <clipPath id="{id}-mouth"><ellipse cx="160" cy="112" rx="60.3" ry="14.9" /></clipPath>
  <g clip-path="url(#{id}-mouth)">
    {#if step<=9}
      {@const oil=step===7?ease(p,.04,.22):1}
      <ellipse cx="159" cy="116" rx={57*oil} ry={12*oil} fill="#d6bd69" stroke="#aa8e4f" stroke-width="1"/>
      <path d="M121 114 q11 -5 22 -6 M170 124 q16 0 25 -4" stroke="#fff0aa" opacity={oil} fill="none" stroke-width="1.7"/>
    {/if}
    {#if step>=9}
      {@const tomatoSauce=step===9?ease(p,.11,.45):1}
      <ellipse cx="160" cy={level} rx="61.4" ry="15.6" fill={sauce} stroke="#be7548" stroke-width="1.1" opacity={tomatoSauce} />
      {#if milk>0 && reduced<1}<g fill="none" stroke="#fff0cf" opacity={.88*(1-reduced)*milk}>
        <path d="M177 111 q17 -3 25 0 t-4 5 q-9 2 -21 .5 t-17 1.5 q-4 2 -15 1" stroke-width={1.4+1.6*milk} />
        <path d="M137 109 q-12 0 -18 3 M169 105 q6 -1 13 .2" stroke-width="1.8"/>
      </g>{/if}
    {/if}
  </g>
  {#if step>7 || p>=.245}{@render transfer('onions')}{/if}
  {#if step>=8}{@render transfer('pepper')}
    {#each specks as s (s.i)}
      {@const dose=doses[s.i%3===0?3:s.i%3===1?0:1+s.i%2]}
      {@const kind=dose.kind}
      {@const t=step!==8?1:part(p,dose.start,dose.end)}
      {@const landed=ease(t,.43+.033*(s.i%13),.50+.033*(s.i%13))}
      {@const spread=step===8?ease(p,.72,.935):1}
      <g transform="translate({mix(dose.x-7+s.x*7,160+51*s.x,spread)} {level+mix(2*s.y,10*s.y,spread)}) rotate({s.angle}) scale(.83)" opacity={landed*(1-.64*milk)}>{@render seasoning(kind,s.i)}</g>
    {/each}
  {/if}
  {#if step>=9}{@render transfer('tomato')}{/if}
  {#if step>=11}{@render transfer('prawns')}{/if}
  {#if step===13}{@render transfer('herbs')}{/if}
  {#if gentle>0}<g transform="translate(0 {depth})">{@render bubbles(p,gentle*.81)}</g>{/if}
  {#if step===7}
    {#if p<.24}<g transform="translate(0 -5)">{@render oilBottle(.30*part(p,0,.24))}</g>{/if}
  {:else if step===8}
    {#each doses as dose (dose.start)}
      {#if p>=dose.start && p<dose.end}{@render spoonDose(dose.kind,part(p,dose.start,dose.end),dose.x,85,level)}{/if}
    {/each}
  {:else if step===9}
    {#if p>=.34 && p<.80}{@render pour(part(p,.34,.80),179,69,level,'#fff2d6',.89)}
    {:else if p>=.80}{@render saltPan(part(p,.80,.98))}{/if}
  {:else if step===11 && p>=.61 && p<.98}{@render pour(part(p,.61,.98),170,66,level,'#d7e9a1',.79,true)}{/if}
  {#if (step===7 && p>=.565 && p<.99) || (step===8 && p>=.72 && p<.99)}
    {@const reach=ease(p,step===7?.565:.72,step===7?.60:.75)-ease(p,.95,.99)}
    <g opacity={reach}><WoodenSpoon x={160+28*Math.cos(turn*2*Math.PI)} y={level-1+7*Math.sin(turn*2*Math.PI)-22*(1-reach)} angle={22+14*Math.sin(turn*2*Math.PI)} /></g>
  {/if}
  {#if step>=10}<g opacity={step===10?gentle:step===11?.45:.74}>{@render steam(141,90,p)}</g>{/if}
{/snippet}

{#snippet plated()}
  <g transform="translate(226 149) scale(1.16 1.23)">{@render plate()}</g>
  <g transform="translate(256 145)">
    <path d="M-23 4 Q-25 -2 -19 -7 Q-16 -13 -9 -12 Q-3 -18 3 -14 Q11 -16 16 -9 Q22 -8 25 -.5 Q29 4 22 7 Q0 16 -23 4Z" fill="#f5ebcc" stroke="#b3a282" stroke-width="1.3"/>
    {#each rice as s (s.i)}<g transform="translate({22*s.x} {10*s.y-2}) rotate({s.angle}) scale(.70 .68)">{@render grain(0,1)}</g>{/each}
  </g>
  {#each ladled as which,j (which)}
    {@const f=part(serving,j,j+1)}
    {@const pool=ease(f,.69,.88)}
    {@const x=200+13*j}
    {@const y=148+j*4}
    {#if pool>0}
      <g transform="translate({x} {y}) scale({pool})">
        <path d="M-22 0 Q-23 -7 -12 -10 Q-7 -14 3 -12 Q12 -13 21 -10 Q36 -7 33 -.5 Q32 8 15 10 Q7 13 -4 10 Q-18 10 -22 5Z" fill={sauce} stroke="#b8653d" stroke-width="1.1"/>
        <g transform="translate(13 -2) scale(.48)">{@render pepperRibbon(1)}</g>
        <g transform="translate(-13 2) scale(.62)">{@render bite('tomato')}</g>
        <g transform="translate(4 5) scale(.64)">{@render chopped()}</g>
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet serveStew()}
  {#each ladled as which,j (which)}
    {@const f=part(serving,j,j+1)}
    {@const reach=ease(f,.02,.23)}
    {@const travel=ease(f,.31,.62)}
    {@const tip=ease(f,.61,.78)-ease(f,.84,.96)}
    {@const release=part(f,.70,.85)}
    {@const sx=potX+size*prawns[which][0]}
    {@const sy=potY+size*(depth+prawns[which][1])}
    {@const tx=200+j*13}
    {@const ty=148+j*4}
    {@const lx=mix(sx,tx-7,travel)}
    {@const ly=mix(sy-22*(1-reach),114,travel)-25*Math.sin(Math.PI*travel)-24*ease(f,.85,1)}
    {#if serving>j && serving<j+1}
      {@const flow=ease(f,.65,.71)-ease(f,.80,.86)}
      {#if flow>0}<path d="M{lx+9} {ly+5*tip} Q{tx+4} {ly+10} {tx} {mix(ly+5,ty,ease(f,.65,.70))}" fill="none" stroke={sauce} stroke-width={6*flow}/>{/if}
      <g transform="translate({lx} {ly}) rotate({37*tip}) scale(.94) translate(11 1)" opacity={ease(f,0,.05)-ease(f,.91,1)}><KitchenLadle full={ease(f,.19,.28)-ease(f,.66,.83)} liquid={sauce} /></g>
    {/if}
    {#if f>=.25}
      <g transform="translate({mix(lx,tx,release)} {mix(ly-2,ty-1,release*release)}) rotate({prawns[which][2]+24*release}) scale({mix(.54,.67,release)} {mix(.45,.55,release)})">{@render prawn(id)}</g>
      <g transform="translate({mix(lx,tx,release)-4} {mix(ly-2,ty-1,release*release)-3}) scale(.57)">{@render chopped()}</g>
    {/if}
  {/each}
{/snippet}

{@render prawnInk(id,cooked)}
{#if step===13 && serve>0}<g transform="translate({104*(1-serve)} {30*(1-serve)})" opacity={serve}>{@render plated()}</g>{/if}
<g transform="translate({potX} {potY}) scale({size}) translate(-160 -112)">{@render pot()}</g>
{#if step===7 && p>.58}<g opacity={ease(p,.58,.67)}>{@render timer('5 min',part(p,.58,.98))}</g>
{:else if step===10}<g opacity={ease(p,.08,.23)}>{@render timer('10 min',part(p,.13,.98))}</g>
{:else if step===12}{@render timer('3 min',part(p,.04,.97))}
{:else if step===13 && serving>0}{@render serveStew()}{/if}
