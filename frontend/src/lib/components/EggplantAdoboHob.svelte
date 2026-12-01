<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { steam, oilBottle } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { part, mix, ease } from './ZucchiniKitchen.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { px, py, dishX, dishY, dishMeatX, dishMeatY, clusters, meat, chips, wedges, chip, pork, wedge, hob, season, saucer, skimmer, fond, arc, scoop, tipped, drop } from './EggplantAdoboFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const chipX=(x:number)=>dishX+.64*(x-px);
  const chipY=(y:number)=>dishY+.72*(y-py);
</script>

{#snippet pourOil(t:number)}
  {#if t<.30}
    <g transform="translate({px-159} {py-120})" opacity={1-ease(t,.215,.30)}>
      {@render oilBottle(Math.min(t,.215))}
    </g>
  {/if}
{/snippet}

{#snippet fryGarlic()}
  {@const load=part(p,.19,.53)}
  {@const source=tipped(57,52,1,load)}
  {@const stir=part(p,.49,.95)}
  {@const spin=stir*Math.PI*4}
  {@const brown=ease(p,.53,.94)}
  {@render hob(.93,ease(p,.025,.17))}
  <!-- Two half-portions: the second saucer stays raw for the braise. -->
  {@render saucer(254,52,.67)}
  {#each chips as s (s.i)}<g transform="translate({254+(s.x-px)*.58} {52+(s.y-py)*.66}) rotate({s.a}) scale(.76)">{@render chip(s.i)}</g>{/each}
  {#if load<1}<g opacity={1-ease(load,.79,1)}>{@render saucer(source.x,source.y,.66,source.a)}</g>{/if}
  {#each chips as s (s.i)}
    {@const at=drop(source,load,(s.x-px)*.58,(s.y-py)*.66,39,s.x,s.y,(s.i%6)*.024)}
    {@const a=.70*Math.sin(spin)}
    {@const x=px+(s.x-px)*Math.cos(a)-(s.y-py)*3.3*Math.sin(a)}
    {@const y=py+(s.x-px)*.22*Math.sin(a)+(s.y-py)*Math.cos(a)}
    <g transform="translate({at.x+x-s.x} {at.y+y-s.y}) rotate({s.a+38*a+(1-at.d)*source.a}) scale({.76+.18*at.d})">{@render chip(s.i,brown)}</g>
  {/each}
  {@render pourOil(1.48*p)}
  {@render bubbles(p,px,py,64,12,.54*ease(p,.42,.66))}
  {#if stir>0 && p<.99}
    {@const down=ease(stir,0,.1)-ease(p,.94,.99)}
    <g opacity={ease(stir,0,.07)-ease(p,.955,.99)}><WoodenSpoon x={px+43*Math.sin(spin)} y={py+7*Math.cos(spin)-32*(1-down)} angle={15-22*Math.sin(spin)}/></g>
  {/if}
{/snippet}

{#snippet liftFood(isGarlic:boolean)}
  {@const time=3*part(p,.02,isGarlic?.77:.94)}
  {@const active=Math.min(2,Math.floor(time))}
  {@const cx=clusters[active]}
  {@const cy=py+(active===1?4:-2)}
  {@const spoon=scoop(time-active,cx,cy,isGarlic?chipX(cx):dishMeatX(cx),isGarlic?chipY(cy):dishMeatY(cy))}
  {@render hob(.73,1)}
  {#if !isGarlic}
    {@render fond(0,.63)}
    {@render saucer(63,dishY,.86)}
    {#each chips as s (s.i)}
      <g transform="translate({63+chipX(s.x)-dishX} {chipY(s.y)}) rotate({s.a}) scale(.78)">{@render chip(s.i,1)}</g>
    {/each}
  {/if}
  {@render saucer(dishX,dishY,.86)}
  {@render skimmer(spoon)}
  {#each isGarlic?chips:meat as s (s.i)}
    {@const x=clusters[s.g]}
    {@const y=py+(s.g===1?4:-2)}
    {@const k=scoop(part(time-s.g),x,y,isGarlic?chipX(x):dishMeatX(x),isGarlic?chipY(y):dishMeatY(y))}
    {@const moved=ease(time-s.g,.24,.71)}
    <g transform="translate({k.foodX+s.dx*mix(1,isGarlic?.64:.66,moved)} {k.foodY+s.dy*mix(1,.72,moved)}) rotate({s.a+k.angle*(1-k.release)}) scale({mix(.94,.78,moved)})">
      {#if isGarlic}{@render chip(s.i,1)}{:else}{@render pork(1)}{/if}
    </g>
  {/each}
  {#if isGarlic}
    {@render season('salt',part(p,.75,.99),dishX,dishY)}
    <g stroke="none" fill="#fff7de" opacity={ease(p,.80,.95)}>{#each chips as s (s.i)}<circle cx={chipX(s.x)-1} cy={chipY(s.y)-1.2} r=".77"/>{/each}</g>
  {/if}
{/snippet}

{#snippet breakPork()}
  {@const load=part(p,.02,.37)}
  {@const source=tipped(62,50,1,load)}
  {@const breaks=3*part(p,.35,.92)}
  {@const group=Math.min(2,Math.floor(breaks))}
  {@const f=breaks-group}
  {@const reach=ease(f,.17,.64)}
  {@const startX=px+(group-1)*11}
  {@render hob(.85)}
  {#if load<1}<g opacity={1-ease(load,.77,1)}>{@render saucer(source.x,source.y,.68,source.a)}</g>{/if}
  {#each meat as s (s.i)}
    {@const clumpX=px+11*(s.g-1)+s.dx*.45}
    {@const clumpY=py+5*Math.sin(s.g*2.7)+s.dy*.49}
    {@const at=drop(source,load,clumpX-px,clumpY-py-3,36,clumpX,clumpY)}
    {@const push=ease(breaks-s.g,.17,.64)}
    <g transform="translate({mix(at.x,s.x,push)} {mix(at.y,s.y,push)}) rotate({s.a*(.22+.78*push)}) scale(.94)">{@render pork(0)}</g>
  {/each}
  {#if breaks>0 && p<.99}
    {@const drawX=mix(startX,clusters[group]+(group===1?12:Math.sign(group-1)*9),reach)}
    {@const x=mix(drawX,px+11*(Math.min(group+1,2)-1),ease(f,.72,1))}
    {@const touch=ease(f,0,.16)-ease(f,.64,.83)}
    <g opacity={ease(p,.35,.38)-ease(p,.92,.99)}><WoodenSpoon {x} y={py-24*(1-touch)+4*reach} angle={16+22*(group-1)*reach}/></g>
  {/if}
{/snippet}

{#snippet searPork()}
  {@const brown=ease(p,.24,.91)}
  {@render hob(.88)}
  {@render fond(0,.63*brown)}
  {#each meat as s (s.i)}
    <g transform="translate({s.x} {s.y}) rotate({s.a}) scale(.94)">{@render pork(brown)}</g>
    <circle cx={s.x-2} cy={s.y-1} r=".83" opacity={(ease(p,.12,.26))*(1-.83*brown)} fill="#fff8e4" stroke="none"/>
  {/each}
  {@render season('salt',part(p,0,.28),px,py)}
  {#if brown>0}<g opacity={.72*brown}>{@render steam(px+13,py-15,p)}</g>{/if}
  {@render clock(247,58,'5 min',brown)}
{/snippet}

{#snippet brownBatches()}
  {@const time=2*part(p,.025,.97)}
  {@const batch=Math.min(1,Math.floor(time))}
  {@const f=time-batch}
  {@const load=part(f,0,.22)}
  {@const source=tipped(59,50,1,load)}
  {@const flips=2*part(f,.33,.56)}
  {@const turning=Math.min(1,Math.floor(flips))}
  {@const turnF=flips-turning}
  {@const roll=ease(turnF,.21,.76)}
  {@const lifts=2*part(f,.65,.99)}
  {@const group=Math.min(1,Math.floor(lifts))}
  {@const side=group?1:-1}
  {@const lift=scoop(lifts-group,px+side*31,py,dishX+side*22,dishY-4+batch*6)}
  {@render hob(.88)}
  {@render fond(0,.67+time*.15)}
  {@render saucer(dishX,dishY,.88)}
  {#each meat as s (s.i)}<g transform="translate({dishMeatX(s.x)} {dishMeatY(s.y)}) rotate({s.a}) scale(.78)">{@render pork(1)}</g>{/each}
  {#if time<1.2}<g opacity={1-ease(time,1.15,1.2)}>{@render saucer(source.x,source.y,.78,source.a)}</g>{/if}
  {#if flips>0 && flips<2}
    <g opacity={ease(turnF,0,.10)-ease(turnF,.86,1)} transform="translate({px+(turning?31:-31)} {py-10*arc(roll)-17*(1-ease(turnF,0,.17))}) rotate({-24*arc(roll)}) scale(1.13)">{@render slotted()}</g>
  {/if}
  {@render skimmer(lift,1.15)}
  {#each wedges as w (w.i)}
    {@const local=part(time-w.batch)}
    {@const inPan=part(local,0,.22)}
    {@const tiltPos=w.batch===1 && time<1?source:tipped(59,50,1,inPan)}
    {@const at=drop(tiltPos,inPan,(w.group?16:-16)+w.dx*.71,(-5+10*w.batch)+w.dy*.64,42,w.panX,w.panY,(w.i%3)*.035)}
    {@const turn=ease(2*part(local,.33,.56)-w.group,.21,.76)}
    {@const move=part(2*part(local,.65,.99)-w.group)}
    {@const dir=w.group?1:-1}
    {@const s=scoop(move,px+dir*31,py,dishX+dir*22,dishY-4+w.batch*6)}
    {@const travel=ease(move,.23,.69)}
    {@const x=at.x+s.foodX-(px+dir*31)-w.dx*.16*travel}
    {@const y=at.y+s.foodY-py-w.dy*.24*travel-10*arc(turn)}
    {@const brown=.51*ease(local,.17,.34)+.49*ease(local,.49,.65)}
    <g transform="translate({x} {y}) rotate({w.a+tiltPos.a*(1-at.d)+14*arc(turn)}) scale({mix(.69,.90,at.d)-.09*travel} {mix(.70,.97,at.d)-.58*arc(turn)-.15*travel})">
      {@render wedge(w.i,brown,0,1)}
    </g>
  {/each}
  {#if batch===1}{@render pourOil(1.25*f)}{/if}
  {#if f>.23 && f<.65}<g opacity={ease(f,.23,.32)-ease(f,.57,.65)}>{@render steam(px,py-13,f)}</g>{/if}
{/snippet}

{#if step===5}{@render fryGarlic()}{:else if step===6}{@render liftFood(true)}{:else if step===7}{@render breakPork()}{:else if step===8}{@render searPork()}{:else if step===9}{@render liftFood(false)}{:else if step===11}{@render brownBatches()}{/if}
