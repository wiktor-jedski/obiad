<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { pot,simmer } from './SnertDutchSplitPeaSoupFood.svelte';
  import { shank,stream } from './OssobucoFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { burner,fork } from './CarbonaraFood.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { jug } from './ThaiGreenChickenSoupFood.svelte';
  import { waterPour } from './MolassesBakedBeansFood.svelte';
  import { rangeClock,drips } from './KoshariFood.svelte';
  import { basin,colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { board,bowl,ease,mix,part } from './ZucchiniKitchen.svelte';
  import { aromatics,broth,onionFace,bell,leaves,bone,chunk,cassava } from './VenezuelanSancochoFood.svelte';
  import { meats } from './VenezuelanSancochoSoup.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const start=[[-61,-8],[-44,5],[-25,-8],[-19,5],[-75,6],[-35,12],[-59,11],[-12,-5],[-5,4],[-87,-3]];
  const portions=[...aromatics,[-2,-1]];
  const batches=[0,0,1,1,0,1,1,1,1,2];
  const scale=[.67,.67,.40,.40,.40,.29,.29,.29,.29,.66];
  const water='#a6c8c8';
</script>

{#snippet aromatic(i:number)}
  {#if i<2}<g transform="rotate({i?73:57}) scale(1.48 1)">{@render onionFace(i?1:-1)}</g>
  {:else if i<4}<svg x="-28" y="-24" width="29" height="50" viewBox="-28 -24 29 50" overflow="hidden">{@render bell()}</svg>
  {:else if i===4}<g transform="translate(-25 2) rotate(12)">{@render leaves()}</g>
  {:else if i===9}{@render bone()}{:else}<g transform="rotate({i*31})">{@render garlic()}</g>{/if}
{/snippet}
{#snippet rimLiquid(fill:number,color:string)}
  {#if fill>0}<ellipse cx="160" cy={116-4*fill} rx={60*Math.sqrt(fill)} ry={15*fill} fill={color} stroke="none"/>{/if}
{/snippet}
{#snippet cassavaPot()}<g style="filter: saturate(0)"><SoupVessel fill="#817568"/></g>{/snippet}

{#if step===3}
  {@const tilt=27*(ease(p,.02,.15)-ease(p,.54,.64))}
  {@const rad=tilt*Math.PI/180}
  {@const away=ease(p,.53,.64)}
  {@const t=part(p,.61,.985)}
  {@const tip=ease(t,.06,.27)-ease(t,.78,.92)}
  {@const angle=-51*tip}
  {@const fill=ease(t,.29,.8)}
  {@render pot(0,'#817568')}{@render rimLiquid(fill,broth)}
  {#if away<1}<g transform="translate({135-67*away} {63-21*away}) rotate({tilt}) translate(-48 0) scale(.91 .88)" opacity={1-away}>{@render plate()}</g>{/if}
  {#each start as src,i (src)}
    {@const at=i===9?.395:.14+.024*i}
    {@const slide=ease(p,at-.105,at)}
    {@const fall=part(p,at,at+.124)}
    {@const dx=src[0]*(1-slide)}
    {@const dy=src[1]*(1-slide)}
    {@const dest=i===9?[-4,0]:aromatics[i]}
    {@const sx=135+dx*Math.cos(rad)-dy*Math.sin(rad)}
    {@const sy=63+dx*Math.sin(rad)+dy*Math.cos(rad)}
    <g transform="translate({mix(sx,160+dest[0],fall)} {mix(sy,112+dest[1],fall*fall)}) rotate({tilt*(1-fall)}) scale({i===9?mix(.62,.54,fall):scale[i]*mix(1.4,1,fall)} {i===9?mix(.62,.47,fall):scale[i]*mix(1.4,.85,fall)})">
      {#if i===9}{@render shank(0,0,0,.47)}{:else}{@render aromatic(i)}{/if}
    </g>
  {/each}
  {#if t>0 && t<1}
    <g opacity={ease(t,0,.08)-ease(t,.87,1)}>
      {@render stream(194,59,186,115-3*fill,broth,5.6,ease(t,.23,.33)-ease(t,.75,.83))}
      <g transform="translate(194 59) rotate({angle}) scale(.69) translate(38 43)">{@render jug(id+'-stock',mix(-32,110,fill),-Math.tan(angle*Math.PI/180),broth)}</g>
    </g>
  {/if}
{:else if step===4}
  {@const heat=ease(p,.01,.23)-.64*ease(p,.34,.47)}
  {@const cook=ease(p,.21,.76)}
  {@const probe=.67+.26*ease(p,.795,.917)}
  {@const test=ease(p,.57,.65)-ease(p,.718,.78)}
  {@render pot(heat,broth)}
  {#each aromatics as pos,i (pos)}<g transform="translate({160+pos[0]} {112+pos[1]}) scale({scale[i]} {scale[i]*.85})">{@render aromatic(i)}</g>{/each}
  <g transform="translate(156 112) scale(.54 .47)">{@render shank(cook,0,0,.47)}</g>
  {@render simmer(p,heat)}
  {#if test>0}<g transform="translate({140+5*test} {75+38*test}) scale(.82)" opacity={Math.min(1,3*test)}>{@render fork()}</g>{/if}
  {#if p>.79}<g transform="translate(146 115) scale(.89) translate(-171 -134)">{@render thermometer(probe,'63°C')}</g>{/if}
  {#if p>.31}<g opacity={ease(p,.31,.43)}>{@render rangeClock(59,63,'45–60 min',part(p,.36,.79))}</g>{/if}
{:else if step===7}
  {@const load=part(p,.015,.39)}
  {@const fill=part(p,.34,.69)}
  {@const heat=ease(p,.62,.86)}
  {@const test=ease(p,.84,.925)}
  {@render burner(160,172,heat)}{@render cassavaPot()}{@render rimLiquid(ease(fill,.22,.79),water)}
  {#if load<1}<g opacity={1-ease(load,.76,1)} transform="translate(132 66) rotate({23*(ease(load,.03,.24)-ease(load,.77,.94))}) translate(-38 0) scale(.31 .43) translate(-156 -123)">{@render board()}</g>{/if}
  {#each cassava as pos,i (pos)}
    {@const at=.26+.042*i}
    {@const slide=ease(load,at-.17,at)}
    {@const fall=part(load,at,at+.16)}
    {@const dx=(-37+pos[0]*.78)*(1-slide)}
    {@const dy=pos[1]*.83*(1-slide)}
    {@const a=.4014*(ease(load,.03,.24)-ease(load,.77,.94))}
    <g transform="translate({mix(132+dx*Math.cos(a)-dy*Math.sin(a),160+pos[0],fall)} {mix(66+dx*Math.sin(a)+dy*Math.cos(a),112+pos[1],fall*fall)}) scale({mix(.78,.66,fall)} {mix(.76,.56,fall)})">{@render chunk(0,i)}</g>
  {/each}
  {#if p>.34 && fill<1}{@render waterPour(fill,194,113)}{/if}
  {@render simmer(p,heat)}
  {#if test>0}<g transform="translate(151 {78+37*test}) scale(.8)" opacity={Math.min(1,test*3)}>{@render fork()}</g>{/if}
{:else if step===8}
  {@const lift=ease(p,.015,.28)}
  {@const tilt=46*ease(p,.25,.49)-43*ease(p,.78,.93)}
  {@const rad=tilt*Math.PI/180}
  {@const empty=ease(p,.42,.77)}
  {@const away=ease(p,.81,.99)}
  {@const s=mix(1,.66,lift)}
  {@const lx=mix(225,161,lift)-86*away}
  {@const ly=mix(112,67,lift)-21*away}
  {#if lift<1}<g opacity={1-lift}>{@render burner(160,172,0)}</g>{/if}
  <g opacity={lift}>{@render basin()}<g transform="translate(183 125) scale(.76)">{@render colander()}</g></g>
  <g transform="translate({lx} {ly}) rotate({tilt}) scale({s}) translate(-225 -112)" opacity={1-away}>{@render cassavaPot()}
    {@render rimLiquid(1-empty,water)}
  </g>
  {@render stream(lx,ly,181,125,water,7,ease(p,.38,.47)-ease(p,.73,.81))}
  {#each cassava as pos,i (pos)}
    {@const at=.435+.029*i}
    {@const slide=ease(p,at-.096,at)}
    {@const fall=part(p,at,at+.107)}
    {@const dx=(-65+pos[0])*(1-slide)*s}
    {@const dy=pos[1]*(1-slide)*s}
    <g transform="translate({mix(lx+dx*Math.cos(rad)-dy*Math.sin(rad),183+pos[0]*.75,fall)} {mix(ly+dx*Math.sin(rad)+dy*Math.cos(rad),124+pos[1]*.72,fall*fall)}) rotate({tilt*(1-fall)}) scale({mix(.66*s,.69,fall)} {mix(.56*s,.61,fall)})">{@render chunk(0,i)}</g>
  {/each}
  {@render drips(184,155,p,ease(p,.426,.53)-ease(p,.80,.96))}
  <ellipse cx="184" cy="169" rx={5+14*empty} ry="3.5" fill="none" stroke="#c6e1de" stroke-width="1.3" opacity={ease(p,.46,.54)-ease(p,.79,.96)}/>
{:else if step===13}
  {@const time=3*part(p,.015,.92)}
  {@const group=Math.min(2,Math.floor(time))}
  {@const f=time-group}
  {@const pickup=ease(f,.16,.29)}
  {@const travel=ease(f,.29,.66)}
  {@const drop=ease(f,.665,.8)}
  {@const back=ease(f,.81,1)}
  {@const origin=[132,187,158]}
  {@const x=mix(mix(origin[group],268,travel),origin[Math.min(2,group+1)],back)}
  {@const y=mix(mix(81+31*ease(f,.01,.16),111,travel)-42*Math.sin(Math.PI*travel),81,back)}
  {@const away=ease(p,.92,1)}
  {@const release=group===2?pickup:0}
  {@render pot(.34,broth)}
  {#if release<1}<g transform="translate(156 112) scale(.54 .47)" opacity={1-release}>{@render shank(1,0,0,.47)}</g>{/if}
  {#if release>0}<g opacity={release}>{@render meats()}</g>{/if}
  {@render simmer(p,.33)}
  <g transform="translate({267+93*away} 139) scale(.50 .57)" opacity={1-away}>{@render bowl()}</g>
  {#if p<.92}<g transform="translate({x} {y}) rotate({-14-16*travel-12*drop}) scale(.76)" opacity={ease(p,0,.04)-ease(p,.906,.92)}>{@render slotted()}</g>{/if}
  {#each portions as pos,i (pos)}
    {@const g=batches[i]}
    {@const gather=g<group?1:g===group?pickup:0}
    {@const off=g<group?1:g===group?drop:0}
    {@const sx=mix(160+pos[0],x+(i%3-1)*7,gather)}
    {@const sy=mix(112+pos[1],y-2-i%2*2,gather)}
    <g transform="translate({mix(sx,266+(i%4-1.5)*7+93*away,off)} {mix(sy,137+Math.floor(i/4)*2,off*off)}) scale({scale[i]} {scale[i]*.85})" opacity={(i===9?release:1)*(1-away)}>{@render aromatic(i)}</g>
  {/each}
{/if}
