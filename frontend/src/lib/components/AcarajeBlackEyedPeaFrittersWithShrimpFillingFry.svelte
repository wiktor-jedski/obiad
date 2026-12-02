<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oilBottle, thermometer } from './ChickenCouscousTools.svelte';
  import { breadCube } from './TiroleanDumplingsFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { paper } from './ExtraCrispyChickenWingsFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { rangeClock } from './KoshariFood.svelte';
  import { fritter } from './AcarajeBlackEyedPeaFrittersWithShrimpFillingFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const slots=[[-54,-3],[-13,-7],[25,-4],[58,4]];
  const docks=[[-30,-14],[17,-13],[-22,10],[25,10]];
  const foam=[[-12,-1],[-9,4],[-3,7],[4,6],[10,3],[11,-1],[7,-6],[-5,-6]];
</script>

{#snippet pot(x:number,y:number,k:number,level=1,heat=1)}
  {@const surface=42-39*level}
  <g transform="translate({x} {y}) scale({k})">
    {@render burner(0,55,heat)}
    <path d="M-78 -29Q-122 -49 -111 -18Q-107 -8 -80 -7M78 -29Q122 -49 111 -18Q107 -8 80 -7" fill="none" stroke="#573d33" stroke-width="8"/>
    <path d="M-78 -29Q-122 -49 -111 -18Q-107 -8 -80 -7M78 -29Q122 -49 111 -18Q107 -8 80 -7" fill="none" stroke="#df9565" stroke-width="4"/>
    <path d="M-86 -41Q0 -69 86 -41L80 34Q77 51 0 52Q-77 51 -80 34Z" fill="#b66146" stroke="#533a30" stroke-width="2.5"/>
    <!-- A cutaway shows the bottom as well as the rim: the oil rises only halfway. -->
    <clipPath id="{id}-inside"><path d="M-79 -39Q0 -62 79 -39L74 29Q73 43 0 44Q-73 43 -74 29Z"/></clipPath>
    <g clip-path="url(#{id}-inside)">
      <rect x="-81" y="-56" width="162" height="102" fill="#745e50"/>
      {#if level>0}
        <path d="M-78 {surface}H78V46H-78Z" fill="#bd8739" stroke="none"/>
        <ellipse cy={surface} rx="78" ry={10*level} fill="#dfb95d" stroke="#997334"/>
        <path d="M-57 {surface-2}q9 -3 20 -2m61 7q13 2 24 -1" fill="none" stroke="#f8dfa1" opacity={level}/>
      {/if}
    </g>
    <ellipse cy="-41" rx="85" ry="12" fill="none" stroke="#efbc91" stroke-width="3"/>
  </g>
{/snippet}
{#snippet sizzle(x:number,y:number,k:number,energy:number)}
  {#if energy>0}<g transform="translate({x} {y}) scale({k})" opacity={energy} fill="none" stroke="#fff0ad" stroke-width="1.3">
    {#each foam as b,i (b)}{@const q=(p*11+i*.32)%1}<ellipse cx={b[0]+q*Math.sin(i)} cy={b[1]-2*q} rx={1+1.6*q} ry={.8+.9*q} opacity={.32+.68*Math.sin(q*Math.PI)}/>{/each}
  </g>{/if}
{/snippet}
{#snippet skimmer(x:number,y:number,k:number,f:number,flip=1)}
  {@const reach=ease(f,.01,.16)-ease(f,.81,.99)}
  {#if f>0 && f<1}<g transform="translate({x-flip*6*(1-reach)} {y+4*k-16*(1-reach)}) scale({flip*.87*k} {.95*k})" opacity={reach}>{@render slotted()}</g>{/if}
{/snippet}
{#snippet heatOil()}
  {@const level=ease(p,.047,.206)}
  {@const heat=ease(p,.22,.66)}
  {@const temp=Math.round(mix(22,180,heat))}
  {@const test=ease(p,.57,.70)}
  {@const remove=ease(p,.89,.98)}
  {@const x=mix(210,133,test)+42*remove}
  {@const y=mix(62,115,test)-18*Math.sin(Math.PI*test)-30*remove}
  {@render pot(132,112,.93,level,heat)}
  <g transform="translate(-25 {mix(31,-5,level)})">{@render oilBottle(p)}</g>
  {#if level>0}<g opacity={ease(level,.85,1)}>
    <path d="M201 115H226m-5 0v36m-5 0h10" stroke="#eee3bb" fill="none" stroke-width="2"/>
    <rect x="228" y="116" width="45" height="22" rx="4" fill="#f3e8c9" stroke="#76674e"/>
    <text x="250" y="132" text-anchor="middle" font-size="13" font-weight="bold" font-family="system-ui,sans-serif" fill="#40372e" stroke="none">8 cm</text>
  </g>{/if}
  {#if p>.263}<g transform="translate(-7 -12)">{@render thermometer(.68+.25*ease(p,.263,.47),`${temp}°C`)}</g>{/if}
  {#if p>.52}
    {@const lift=ease(p,.70,.75)-ease(p,.83,.88)}
    <g transform="translate({x+8*lift} {y+3-15*lift}) scale(-.73 .73)" opacity={ease(p,.52,.57)*(1-lift)}>{@render spoon()}</g>
    <g transform="translate({x} {y}) rotate({-17+13*test}) scale(1.22)" opacity={ease(p,.52,.57)}>{@render breadCube(0,test)}</g>
    {@render sizzle(x,y,1.08,ease(p,.695,.74)*(1-remove))}
  {/if}
{/snippet}
{#snippet firstBatch(drain:boolean)}
  {@const reframe=drain?ease(p,.002,.22):0}
  {@const cx=mix(132,87,reframe)}
  {@const cy=mix(112,126,reframe)}
  {@const k=mix(.93,.68,reframe)}
  {@const plateExit=drain?1:ease(p,.53,.65)}
  {@render pot(cx,cy,k)}
  {#if !drain && plateExit<1}<g transform="translate({218+149*plateExit} 52) scale(1.05 .83)">{@render plate()}</g>{/if}
  {#if drain}<g transform="translate({240+165*(1-reframe)} 136) scale(1.18 1.53)">{@render paper(0)}</g>{/if}
  {#each slots as s,i (s)}
    {@const entry=drain?1:part(p,.02+i*.125,.14+i*.125)}
    {@const leave=drain?part(p,.19+.185*i,.382+.185*i):0}
    {@const move=ease(entry,.16,.80)}
    {@const carry=ease(leave,.16,.80)}
    {@const fry=drain?1:ease(p,.532,.936)}
    {@const sx=cx+s[0]*k}
    {@const sy=cy+s[1]*k}
    {@const x=mix(mix(175+27*i,sx,move),240+docks[i][0],carry)}
    {@const y=mix(mix(50+3*(i%2),sy,move)-17*Math.sin(Math.PI*move),136+docks[i][1],carry)-40*Math.sin(Math.PI*carry)}
    {@const size=mix(.63,.67*k/.93,move)+.13*carry}
    {#if carry>.78}<ellipse cx={240+docks[i][0]} cy={139+docks[i][1]} rx={16*carry} ry={6*carry} fill="#c9ad73" opacity={.46*ease(carry,.78,1)} stroke="none"/>{/if}
    {@render skimmer(x,y,1,drain?leave:entry,drain?1:-1)}
    <g transform="translate({x} {y-2+2*Math.sin(i+p*13)*fry*(1-carry)}) scale({size})">{@render fritter(fry,i)}</g>
    {@render sizzle(sx,sy+3,k*1.21,ease(entry,.72,.90)*(1-ease(carry,.008,.18)))}
    {#if carry>.04 && carry<.60}{#each [0,1,2] as d (d)}{@const q=part(carry,.04+d*.09,.31+d*.1)}{#if q>0 && q<1}<ellipse cx={x-5+d*3} cy={mix(y+8,sy+6,q*q)} rx="1.3" ry="2.4" fill="#d5b059" stroke="none"/>{/if}{/each}{/if}
  {/each}
  {#if !drain && p>.50}<g opacity={ease(p,.50,.57)}>{@render rangeClock(59,42,'4–5 min',ease(p,.54,.936))}</g>{/if}
{/snippet}
{#snippet warm()}
  {@const stage=ease(p,.005,.14)}
  {@const rack=ease(p,.191,.265)}
  {@const batchTime=part(p,.302,.977)*3}
  {@const cycle=batchTime-Math.min(2,Math.floor(batchTime))}
  {@const door=1-ease(p,.26,.30)+ease(cycle,.61,.72)-ease(cycle,.95,1)}
  {@const cx=mix(87,76,stage)}
  {@const cy=mix(126,131,stage)}
  {@const k=mix(.68,.57,stage)}
  {@const ovenX=229+170*(1-stage)}
  {@const paperX=233}
  {@const paperY=mix(136,161,stage)}
  {@const trayX=mix(189,ovenX,rack)}
  {@const trayY=mix(104,81,rack)}
  {@const trayScale=mix(.63,.48,rack)}
  {@render pot(cx,cy,k,1,1-ease(p,.922,.972))}
  <g transform="translate({70-149*(1-stage)} 53) scale(.93 .80)">{@render plate()}</g>
  <g transform="translate({paperX} {paperY}) scale(1.42 1.31)">{@render paper(.22)}</g>
  <g transform="translate({ovenX} 79) scale(.68) translate(-160 -106)">
    <KitchenOven setting="190°C" fanSetting="170°C" heat={1} {door}>
      {#snippet children()}
        <g transform="translate(160 106) scale({1/.68}) translate({-ovenX} -79)">
          <g transform="translate({trayX} {trayY}) scale({trayScale}) translate(-160 -113)" opacity={ease(p,0,.05)}>{@render tray()}</g>
          {#each docks as d,i (d)}
            {@const transfer=part(p,.007+.045*i,.057+.045*i)}
            {@const lift=ease(transfer,.17,.80)}
            {@const x=mix(mix(240,paperX,stage)+d[0],trayX+(i-1.5)*45*trayScale,lift)}
            {@const y=mix(paperY+d[1],trayY-22*trayScale,lift)-16*Math.sin(lift*Math.PI)}
            {@render skimmer(x,y,.73,transfer)}
            <g transform="translate({x} {y}) scale({mix(.62,.35,rack)})">{@render fritter(1,i)}</g>
          {/each}
          {#each [0,1,2] as batch (batch)}
            {@const t=part(batchTime-batch)}
            {#each slots as s,i (s)}
              {@const pair=Math.floor(i/2)}
              {@const entry=part(t,.003+.163*pair,.161+.163*pair)}
              {@const leave=part(t,.528+.106*pair,.644+.106*pair)}
              {@const load=part(t,.754+.088*pair,.852+.088*pair)}
              {@const lower=ease(entry,.17,.80)}
              {@const drain=ease(leave,.16,.81)}
              {@const carry=ease(load,.10,.85)}
              {@const oilX=cx+s[0]*k}
              {@const oilY=cy+s[1]*k}
              {@const drainX=paperX-31+21*i}
              {@const drainY=paperY+(i%2)*5}
              {@const fx=mix(33+24*i-149*(1-stage),oilX,lower)}
              {@const fy=mix(44+batch*7,oilY,lower)-13*Math.sin(Math.PI*lower)}
              {@const x=mix(mix(fx,drainX,drain),trayX+(i-1.5)*45*trayScale,carry)}
              {@const y=mix(mix(fy,drainY,drain)-31*Math.sin(Math.PI*drain),trayY+(-8+14*batch)*trayScale,carry)-16*Math.sin(Math.PI*carry)}
              {#if drain>.75}<ellipse cx={drainX} cy={drainY+3} rx="10" ry="4" opacity={.45*ease(drain,.75,1)} stroke="none" fill="#c8ae77"/>{/if}
              {#if i%2===0}{@render skimmer(x+8,y,.68,entry,-1)}{@render skimmer(x+8,y,.68,leave)}{@render skimmer(x+8,y,.68,load)}{/if}
              <g transform="translate({x} {y}) scale({mix(.46,.35,carry)})">{@render fritter(ease(t,.323,.526),4+4*batch+i)}</g>
              {@render sizzle(oilX,oilY+2,.63,lower*(1-ease(drain,.005,.1)))}
            {/each}
          {/each}
        </g>
      {/snippet}
    </KitchenOven>
  </g>
{/snippet}
{#if step===15}<KitchenOven heat={ease(p,.045,.93)} setting="190°C" fanSetting="170°C"/>
{:else if step===16}{@render heatOil()}
{:else if step===17 || step===18}{@render firstBatch(step===18)}
{:else if step===19}{@render warm()}{/if}
