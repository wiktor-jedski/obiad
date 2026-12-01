<svelte:options namespace="svg" />
<script lang="ts">
  import StickBlender from './CannelloniWithPumpkinAndBechamelBlender.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import Storage from './BreadOmeletteLeftovers.svelte';
  import {basil} from './PorotosGranadosChileanBeanStewFood.svelte';
  import {piece} from './ChickenParmentierFood.svelte';
  import {crumb} from './GrilledCornWithGarlicMayoGratedCheeseFood.svelte';
  import {plate} from './PierogiFood.svelte';
  import {sites} from './MejadraKitchen.svelte';
  import {steam} from './ChickenCouscousTools.svelte';
  import {bowl,mix,ease,part} from './ZucchiniKitchen.svelte';
  import {vegetables,morsel,broth,pistou,finished,type Vegetable} from './SummerPistouFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const centerX=158,centerY=122,size=1.19;
  const herbs=[[-21,-4,12],[-4,3,-23],[17,-3,26],[28,4,-32]];
  const mixture=(['cannellini','tomato','garlic'] as const).flatMap((kind,k)=>sites([4,8,11][k]).map(s=>({...s,kind,key:kind+s.i,x:[-31,28,2][k]+s.x*[17,19,12][k],y:[0,0,6][k]+s.y*[6,6,3][k]})));
  const cheese=sites(39);
  const bowls=[{x:243,y:83,s:.73},{x:216,y:142,s:.96}];
  const pickups=[[-.39,-.06],[.44,.05]];
  const byDistance=(x:number,y:number)=>(a:Vegetable,b:Vegetable)=>(a.x-x)**2+(a.y-y)**2-(b.x-x)**2-(b.y-y)**2;
  const left=[...vegetables].sort(byDistance(...pickups[0] as [number,number])).slice(0,12);
  const right=vegetables.filter(s=>!left.includes(s)).sort(byDistance(...pickups[1] as [number,number])).slice(0,12);
  const staying=vegetables.filter(s=>!left.includes(s)&&!right.includes(s));
  const served=[left,right];
  const bowlSites=sites(12);
  const potX=93,potY=108,ps=.81;
  function potPosition(x:number,y:number,taken:number){
    return {x:potX+ps*64*x*(1-.23*taken),y:potY+ps*(13*y*(1-.67*taken)+9*taken)};
  }
</script>

{#snippet mixBowl()}<g transform="translate({centerX} {centerY}) scale({size})">{@render bowl()}</g>{/snippet}
{#snippet blend()}
  {@const add=ease(p,.02,.14)}
  {@const out=ease(p,.29,.395)}
  {@const tip=.45*(ease(p,.09,.18)-out)}
  {@const lx=mix(104,144,add)-40*out}
  {@const ly=mix(74,90,add)-29*out}
  {@const dip=ease(p,.34,.45)-ease(p,.865,.98)}
  {@const run=part(p,.45,.86)}
  {@const spin=run*4*Math.PI}
  {@const smooth=ease(p,.47,.86)}
  {@const bellX=190-32*dip+25*Math.sin(spin)}
  {@const bellY=89+33*dip+4*Math.sin(2*spin)}
  {@render mixBowl()}
  <g transform="translate({centerX} {centerY}) scale({size})">{@render pistou(smooth)}</g>
  {#each mixture as s (s.key)}
    {@const angle=spin*(.7+.05*(s.i%4))}
    {@const dx=s.x*Math.cos(angle)-s.y*3*Math.sin(angle)}
    {@const dy=s.x*.22*Math.sin(angle)+s.y*Math.cos(angle)}
    {#if smooth<1}<g transform="translate({centerX+size*dx*(1-.52*smooth)} {centerY+size*dy*(1-.4*smooth)}) rotate({s.angle+angle*32}) scale({size*(1-smooth)})">
      {#if s.kind==='garlic'}<g transform="scale(1.05)">{@render piece('garlic')}</g>{:else}{@render morsel(s.kind,s.i)}{/if}
    </g>{/if}
  {/each}
  {#if out<1}<g transform="translate({lx} {ly}) rotate({tip*180/Math.PI}) scale(.59) translate(-64 0)" opacity={1-out}>{@render plate()}</g>{/if}
  {#each herbs as h,j (h)}
    {@const at=.15+j*.025}
    {@const slide=ease(p,at-.075,at)}
    {@const fall=part(p,at,at+.10)}
    {@const x=.59*(h[0]-64)*(1-slide)}
    {@const y=.59*h[1]*(1-slide)}
    {#if smooth<1}<g transform="translate({mix(lx+x*Math.cos(tip)-y*Math.sin(tip),centerX+(-17+j*11)*Math.cos(spin+j*.15),fall)} {mix(ly+x*Math.sin(tip)+y*Math.cos(tip),centerY-4+5*Math.sin(spin+j),fall*fall)}) rotate({h[2]+spin*24}) scale({(.37+.05*fall)*(1-smooth)})">{@render basil()}</g>{/if}
  {/each}
  <clipPath id="{id}-bell"><path d="M0 0H320V128H0Z"/></clipPath>
  <g clip-path="url(#{id}-bell)"><g transform="translate({bellX+30*(1-dip)} {bellY}) rotate({11+7*Math.sin(spin)}) scale(.81)" opacity={1-ease(p,.90,.98)}><StickBlender/></g></g>
  {#if run>0 && run<1}<path d="M{bellX-18} {bellY+1}q-5 5 6 6m14 -1q12 -1 13 -5" stroke="#bdc97e" stroke-width="2" opacity={Math.sin(Math.PI*run)}/>{/if}
{/snippet}

{#snippet finishPistou()}
  {@const reach=ease(p,.02,.17)}
  {@const away=ease(p,.40,.52)}
  {@const angle=.56*(ease(p,.11,.235)-away)}
  {@const x=mix(111,146,reach)-35*away}
  {@const y=mix(62,83,reach)-38*away}
  {@const stir=part(p,.43,.93)}
  {@const turn=2*Math.PI*ease(stir,.12,.87)}
  {@const incorporate=ease(stir,.19,.89)}
  {@render mixBowl()}
  <g transform="translate({centerX} {centerY}) scale({size})">{@render pistou(1,incorporate)}</g>
  {#if away<1}<g transform="translate({x} {y}) rotate({angle*180/Math.PI}) scale(.59) translate(-68 0)" opacity={1-away}>{@render bowl()}</g>{/if}
  {#each cheese as s (s.i)}
    {@const at=.19+.12*s.i/cheese.length}
    {@const slide=ease(p,at-.080,at)}
    {@const fall=part(p,at,at+.12)}
    {@const u=.59*(-68+s.x*52)*(1-slide)}
    {@const v=.59*s.y*10*(1-slide)}
    {@const dx=s.x*Math.cos(turn)-s.y*Math.sin(turn)}
    {@const dy=s.x*Math.sin(turn)+s.y*Math.cos(turn)}
    {#if incorporate<1}<g transform="translate({mix(x+u*Math.cos(angle)-v*Math.sin(angle),centerX+size*mix(s.x*22-6,dx*50,stir),fall)} {mix(y+u*Math.sin(angle)+v*Math.cos(angle),centerY+size*mix(s.y*4-1,dy*9,stir),fall*fall)}) rotate({s.angle+turn*21}) scale({(.67+.21*fall)*(1-incorporate)})">{@render crumb('cheese',s.i)}</g>{/if}
  {/each}
  {#if stir>0 && stir<1}
    {@const down=ease(stir,0,.13)-ease(stir,.88,1)}
    <g opacity={Math.min(1,down*4)}><WoodenSpoon x={centerX+37*Math.cos(turn)} y={centerY+8*Math.sin(turn)-35*(1-down)} angle={23+14*Math.cos(turn)}/></g>
  {/if}
{/snippet}

{#snippet serve()}
  {@const trips=2*part(p,.025,.97)}
  {@const k=Math.min(1,Math.floor(trips))}
  {@const t=trips-k}
  {@const dip=ease(t,.02,.18)}
  {@const load=ease(t,.17,.26)}
  {@const lift=ease(t,.26,.39)}
  {@const carry=ease(t,.34,.58)}
  {@const empty=ease(t,.626,.825)}
  {@const tilt=47*(ease(t,.585,.72)-ease(t,.835,.94))}
  {@const back=ease(t,.84,1)}
  {@const taken=(k+load)/2}
  {@const src=potPosition(pickups[k][0],pickups[k][1],k/2)}
  {@const next=potPosition(pickups[1][0],pickups[1][1],.5)}
  {@const b=bowls[k]}
  {@const lx=mix(mix(src.x,b.x-8,carry),next.x,back)}
  {@const ly=mix(mix(src.y-29*(1-dip)-36*lift,b.y-19,carry),next.y-29,back)}
  {@const liquid=ease(t,.615,.69)-ease(t,.78,.825)}
  <g transform="translate({potX} {potY}) scale({ps})"><g transform="scale(1.18) translate(-160 -112)"><SoupVessel fill="#957861"/></g>{@render broth(id+'-left',1-.5*taken,1)}</g>
  {#each staying as s (s.key)}
    {@const pos=potPosition(s.x,s.y,taken)}
    <g transform="translate({pos.x} {pos.y}) rotate({s.angle}) scale({ps})">{@render morsel(s.kind,s.i,1)}</g>
  {/each}
  <g transform="translate({potX} {potY-13}) scale(.68)">{@render steam(0,0,p)}</g>
  {#each bowls as dish,j (dish.x)}
    {@const level=j<k?1:j===k?empty:0}
    <g transform="translate({dish.x} {dish.y}) scale({dish.s})">{@render bowl()}<g transform="scale(.90 .80)">{@render broth(id+'-bowl'+j,level,1)}</g></g>
  {/each}
  {#if liquid>0}<path d="M{lx+13*Math.cos(tilt*Math.PI/180)} {ly+13*Math.sin(tilt*Math.PI/180)}Q{b.x+8} {b.y-15} {b.x+1} {b.y+9*(1-empty)}" stroke={finished} stroke-width={5.8*liquid}/>{/if}
  {#if trips<2}<g transform="translate({lx} {ly}) rotate({tilt}) translate(11 1)" opacity={k===1?1-back:1}><KitchenLadle full={load*(1-empty)} liquid={finished}/></g>{/if}
  {#each served as group,j (group)}
    {#each group as s,n (s.key)}
      {@const pick=ease(trips-j,.165,.265)}
      {@const at=.64+.09*n/11}
      {@const fall=part(trips-j,at,at+.09)}
      {@const srcPos=potPosition(s.x,s.y,taken)}
      {@const land=bowlSites[n]}
      {@const target=bowls[j]}
      <g transform="translate({mix(mix(srcPos.x,lx+land.x*7+6*tilt/47,pick),target.x+52*land.x*target.s,fall)} {mix(mix(srcPos.y,ly+land.y*2+5*tilt/47,pick),target.y+9*land.y*target.s,fall*fall)}) rotate({s.angle+19*Math.sin(fall*Math.PI)}) scale({mix(mix(ps,.42,pick),target.s*.91,fall)})">{@render morsel(s.kind,s.i,1)}</g>
    {/each}
    <g opacity={ease(trips-j,.69,.85)} transform="translate({bowls[j].x} {bowls[j].y-12}) scale(.63)">{@render steam(0,0,p+j*.4)}</g>
  {/each}
{/snippet}

{#snippet chill()}
  {@const pack=part(p,.01,.88)}
  <!-- Keep the shared food tub, lid and refrigerator; this recipe gives a storage limit in days. -->
  <clipPath id="{id}-storage"><path d="M0 105H148V0H320V200H0Z"/></clipPath>
  <g clip-path="url(#{id}-storage)"><Storage step={6} progress={pack}>
    {#snippet leftovers()}
      <g transform="scale(.65 .84)">{@render broth(id+'-remaining',1,1)}
        {#each staying as s (s.key)}<g transform="translate({64*s.x} {13*s.y}) rotate({s.angle})">{@render morsel(s.kind,s.i,1)}</g>{/each}
      </g>
    {/snippet}
  </Storage></g>
  <g opacity={.75*(1-ease(p,.005,.23))} transform="translate(75 146) scale(.68)">{@render steam(0,0,p)}</g>
  <g transform="translate(69 68)" opacity={ease(p,.54,.79)}>
    <rect x="-28" y="-23" width="56" height="46" rx="5" fill="#f2ead3" stroke="#846e58"/>
    <path d="M-27 -12h54v-6q0 -5 -5 -5h-44q-5 0 -5 5Z" fill="#c27355" stroke="none"/>
    <path d="M-15 -27v9m30 -9v9" stroke="#b0beb9" stroke-width="4"/>
    <text x="0" y="11" fill="#535d4d" stroke="none" text-anchor="middle" font-family="system-ui,sans-serif" font-size="16" font-weight="650">≤ 2 d</text>
  </g>
{/snippet}

{#if step===11}{@render blend()}{:else if step===12}{@render finishPistou()}{:else if step===14}{@render serve()}{:else if step===15}{@render chill()}{/if}
