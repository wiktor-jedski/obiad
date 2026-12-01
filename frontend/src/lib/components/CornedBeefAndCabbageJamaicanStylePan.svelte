<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, counterBase, panToCounter } from './CarbonaraFood.svelte';
  import { part, ease, mix, bowl, spoon } from './ZucchiniKitchen.svelte';
  import { pistoOil } from './PistoPan.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { plate } from './PierogiFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { riceMound } from './LambBiryaniFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { bonnet, bonnetCap } from './MangoChowFood.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { pile, pressedBeef, beefTin, sauce, morsel, type Bite, type Kind } from './CornedBeefAndCabbageJamaicanStyleFood.svelte';

  let {step,progress:p}: {step:number;progress:number} = $props();
  const id=$props.id();
  const addedAt:Record<Kind,number>={aromatic:5,garlic:6,cabbage:7,tomato:8,thyme:8,beef:8};
  const pressX=[123,138,153,168];
  const sample=pile.find(s=>s.kind==='beef' && s.i===1)!;
  const pour=$derived(step===8 ? part(p,.27,.54) : part(p,0,.40));
  const stirring=$derived(step<=7 ? part(p,.37,.96) : step===8 ? part(p,.80,.986) : step===9 ? part(p,.58,.98) : 0);
  const orbit=$derived(ease(stirring,.09,.91)*Math.PI*2*(step===8 ? 1 : step===7 ? 2.5 : 2));
  const push=$derived(.51*Math.sin(orbit)*Math.sin(Math.PI*stirring));
  const stx=$derived(146+50*Math.cos(orbit));
  const sty=$derived(119+14*Math.sin(orbit));
  const tender=$derived(step===5 ? ease(p,.39,.94) : 1);
  const wilt=$derived(step<7 ? 0 : step===7 ? ease(p,.4,.96) : 1);
  const glaze=$derived(step<9 ? 0 : step===9 ? ease(stirring,.08,.91) : 1);
  const heat=$derived(step===10 ? mix(.80,.47,ease(p,.02,.22)) : step>10 ? 0 : .80);
  const off=$derived(step===10 ? ease(p,.73,.975) : Number(step>10));
  const stage=$derived(step===12 ? ease(p,.02,.17) : 0);
  const finish=$derived(step===12 ? ease(p,.86,.992) : 0);
  const moving=$derived(step===12 ? 3*part(p,.17,.855) : 0);
  const cameraX=$derived(-9*stage);
  const cameraY=$derived(-46*stage);
  const plateX=$derived(150+10*finish);
  const plateY=$derived(160-37*finish);
  const zoom=$derived(.89+.45*finish);
  const press=$derived(step===8 ? 4*part(p,.535,.811) : 4);
  const slideOut=$derived(step===8 ? ease(p,.075,.209) : 1);
  const fall=$derived(step===8 ? part(p,.16,.256) : 1);
  const slabY=$derived(47+34*slideOut+34*fall*fall);
  const grains=[
    ...sites(20).map(s=>({x:162+53*s.x,y:119+7*s.y,salt:false})),
    ...[-5,1,7].map((dx,i)=>({x:142+dx,y:119+(i%2)*2,salt:true})),
  ].map(s=>({...s,u:(s.x-146)/79,v:(s.y-120)/23,angle:0}));
  const sampleLift=$derived(step===11 ? ease(p,.175,.365) : Number(step===12));
  const spicePepper=$derived(step===11 ? part(p,.405,.738) : 1);
  const spiceSalt=$derived(step===11 ? part(p,.747,.975) : 1);
  const sx=(x:number)=>146-75*off+(x-146+146*off)*(1-.23*off)+cameraX;
  const sy=(y:number)=>120+(y-120-12*Math.sin(Math.PI*off))*(1-.23*off)+cameraY;
  function ready(s:Bite){return step>=addedAt[s.kind];}
  function loading(s:Bite){return step===addedAt[s.kind] && s.kind!=='beef';}
  function released(lane:number){return ease(press,lane+.37,lane+.76);}
  function spot(s:Bite){
    const fresh=step===addedAt[s.kind];
    const spread=fresh ? ease(stirring,.07,.87) : 1;
    const u=s.u*Math.cos(push)-s.v*Math.sin(push), v=s.u*Math.sin(push)+s.v*Math.cos(push);
    const r2=s.u*s.u+s.v*s.v;
    const cx=s.kind==='thyme'?157:s.kind==='tomato'?118:s.kind==='garlic'?153:140;
    const x=mix(cx,146,spread)+u*mix(s.kind==='garlic'?13:s.kind==='cabbage'?54:37,79,spread);
    const y=120+v*mix(s.kind==='garlic'?5:15,23,spread)-(s.kind==='cabbage'?(4+15*(1-wilt))*(1-r2):s.kind==='thyme'?4:0);
    if(s.kind==='beef'){
      const split=released(s.lane);
      return {x:mix(pressX[s.lane]+s.v*5,x,split),y:mix(slabY+4*s.v,y-2,split)};
    }
    return {x,y};
  }
  const centers=[-47,0,47];
  function server(group:number,f:number){
    const reach=ease(f,.04,.18)-ease(f,.81,.97), lift=ease(f,.25,.65);
    return {x:mix(sx(146+centers[group]),plateX+centers[group]*.45,lift), y:mix(sy(120),plateY-7,lift)-29*Math.sin(Math.PI*lift)-24*(1-reach)};
  }
  function onPlate(s:{u:number;v:number;angle:number},dest:{x:number;y:number}){
    const g=s.u<-.28?0:s.u>.28?2:1, t=part(moving,g,g+1), scoop=ease(t,.17,.25), drop=ease(t,.65,.81);
    const utensil=server(g,t);
    const x=mix(sx(dest.x),utensil.x+11*(s.u-centers[g]/79),scoop);
    const y=mix(sy(dest.y),utensil.y-3+4*s.v,scoop);
    return `translate(${mix(x,plateX+53*s.u*zoom,drop)} ${mix(y,plateY+(13*s.v-11*(1-s.u*s.u))*zoom,drop)}) rotate(${s.angle+13*(scoop-drop)}) scale(${mix(.77,zoom,drop)})`;
  }
</script>

{#snippet meatBlock()}
  <!-- The spoon presses across the block. Each fissure releases fibrous flakes locally. -->
  <defs>
    <g id="{id}-loaf">{@render pressedBeef()}</g>
    {#each [-34,-16,0,16] as left,j (left)}
      {@const right=j===3?34:left===-34?-16:left+16}
      <clipPath id="{id}-part{j}"><path d="M{left} -21 H{right} l2 9 -3 8 3 6 -2 17 H{left} l2 -17 -3 -6 3 -8Z" /></clipPath>
    {/each}
  </defs>
  {#each pressX as x,j (x)}
    {@const open=released(j)}
    {#if open<1}<g transform="translate({146+2.5*open} {slabY+open*2})" opacity={1-open}><use href="#{id}-loaf" clip-path="url(#{id}-part{j})" /></g>{/if}
  {/each}
  {#if p<.282}
    {@const leave=ease(p,.207,.28)}
    <g transform="translate({146+3*Math.sin(p*98)*(1-slideOut)+79*leave} {62-91*leave}) rotate({-4+4*slideOut+19*leave})">{@render beefTin()}</g>
  {/if}
  {#if p>.517 && p<.825}
    {@const idx=Math.min(3,Math.floor(press))}
    {@const f=press-idx}
    {@const reach=ease(f,.02,.37)-ease(f,.64,.85)}
    <g opacity={ease(p,.517,.535)-ease(p,.811,.825)}><WoodenSpoon x={mix(pressX[idx],pressX[Math.min(3,idx+1)],ease(f,.78,1))+3*reach} y={77+35*reach} angle={22+9*reach} /></g>
  {/if}
{/snippet}

{#snippet dose(t:number,hot:boolean,spread:number)}
  {@const bx=hot?247:54}
  {@const by=66}
  {@const dx=hot?168:136}
  {@const slide=ease(t,.18,.49)}
  {@const dip=ease(t,.04,.16)-ease(t,.18,.36)}
  {@const roll=ease(t,.48,.63)}
  {@const drop=ease(t,.575,.78)}
  {@const leave=ease(t,.79,1)}
  {@const x=mix(bx,dx,slide)}
  {@const y=by-16+16*dip+36*slide-8*Math.sin(Math.PI*slide)}
  {#if leave<1}
    <g transform="translate({bx} {by-9*leave}) scale(.40)" opacity={1-leave}>{@render bowl()}
      <ellipse cy={1+1.6*slide} rx={56-7*slide} ry={10-2*slide} fill={hot?'#d47239':'#b7422f'} stroke="none" />
      <g transform="translate(0 26) scale(.63)">{#if hot}{@render bonnet()}{@render bonnetCap()}{:else}{@render whole('tomato')}{/if}</g>
    </g>
    <g transform="translate({x+18*leave} {y-16*leave}) rotate({-44*roll*(1-leave)}) scale({hot?.65:.89})" opacity={1-leave}>{@render spoon()}</g>
  {/if}
  {#if spread<1 && t>.11}
    <g opacity={ease(t,.11,.17)*(1-spread)} transform="translate({mix(x-3*roll,dx-3,drop)+9*spread} {mix(y-3,117,drop*drop)}) rotate({-32*roll*(1-drop)}) scale({(hot?.65:.83)+.8*spread} {(hot?.65:.83)-.32*spread})">{@render sauce(hot)}</g>
  {/if}
{/snippet}

{#snippet littleSalt(t:number)}
  {#if t<1}<g transform="translate(0 {-29*(1-ease(t,0,.17)+ease(t,.66,.97))})" opacity={ease(t,0,.12)-ease(t,.78,1)}>{@render shaker(140,false,t*.44)}</g>{/if}
  {#each [-5,1,7] as dx,i (dx)}
    {@const f=part(t,.27+i*.049,.59+i*.049)}
    {#if f>0}<path d="m-1.6 .1 1.5 -1.6 1.8 1.1 -1.3 1.7Z" transform="translate({142+dx*f} {63+56*f*f+(i%2)*2*f})" fill="#fff6dd" stroke="#baac92" stroke-width=".6" />{/if}
  {/each}
{/snippet}

{#snippet panContents()}
  {@render pistoOil(step===5?1-.69*ease(p,.07,.83):.31)}
  {#if glaze>0}<ellipse cx="146" cy="120" rx={79*Math.sqrt(glaze)} ry={23*Math.sqrt(glaze)} fill="#a86543" opacity={.49*glaze} stroke="none" />{/if}
  {#if step<=7 && pour<1}{@render feeder(pour)}{/if}
  {#if step===8 && p>=.254 && pour<1}<g opacity={ease(p,.254,.27)}>{@render feeder(pour)}</g>{/if}
  {#each pile as s (s.key)}
    {#if ready(s) && !(s.kind==='beef' && step===8 && released(s.lane)===0) && !(s.key===sample.key && step===11 && p>=.175)}
      {@const pos=spot(s)}
      {@const toLoad=loading(s)}
      {@const joined=s.kind==='tomato' || s.kind==='thyme'}
      {@const opacity=step===8 && joined ? ease(p,.254,.27) : step===8 && s.kind==='beef' ? released(s.lane) : 1}
      <g {opacity} transform={toLoad ? transfer(pour,s.i+(s.kind==='thyme'?14:0),joined?16:s.n,pos.x,pos.y,s.angle+20*push,1) : `translate(${pos.x} ${pos.y}) rotate(${s.angle+20*push})`}>
        {@render morsel(s,s.kind==='aromatic'?tender:s.kind==='thyme'||s.kind==='tomato'?Number(step>8):wilt,glaze)}
      </g>
    {/if}
  {/each}
  {#if step===8}{@render meatBlock()}{/if}
  {#if step===9}
    {@render dose(part(p,.01,.305),false,glaze)}
    {#if p>.30}<g opacity={ease(p,.30,.326)}>{@render dose(part(p,.326,.61),true,glaze)}</g>{/if}
  {/if}
  {#if stirring>0 && stirring<1}
    {@const reach=ease(stirring,0,.10)-ease(stirring,.91,1)}
    <g opacity={Math.min(1,reach*4)}><WoodenSpoon x={stx+23*(1-reach)} y={sty-33*(1-reach)} angle={20+13*Math.cos(orbit)} /></g>
  {/if}
  {#if step===11}
    {@const pos=spot(sample)}
    {@const dip=ease(p,.018,.172)}
    {@const x=pos.x-33*(1-dip)+62*sampleLift}
    {@const y=pos.y-35*(1-dip)-195*sampleLift}
    {#if p<.402}<g transform="translate({x} {y}) scale(.73)" opacity={ease(p,.005,.054)}>{@render spoon()}
      {#if p>=.175}<g transform="translate(0 -3) scale(1.37)">{@render morsel(sample,1,1)}</g>{/if}
    </g>{/if}
    {#if p>.39}<g opacity={ease(p,.39,.405)}>{@render seasoning(spicePepper,'pepper',162,119,53)}</g>{/if}
    {#if p>.746}{@render littleSalt(spiceSalt)}{/if}
  {/if}
{/snippet}

{#if off>0}
  <g transform="translate({cameraX} {cameraY-8})" opacity={1-finish}>{@render counterBase(off,heat*(1-off))}</g>
{:else}{@render burner(146,169,heat)}{/if}
<g transform="translate({cameraX} {cameraY}) {panToCounter(off)} translate({146*off} {-12*Math.sin(Math.PI*off)})" opacity={1-finish}>
  <Skillet metalHandle />
  {#if step!==12}{@render panContents()}{:else}
    {@render pistoOil(.31)}
    <ellipse cx="146" cy="120" rx="79" ry="23" fill="#a86543" opacity={.49*(1-.73*moving/3)} stroke="none" />
  {/if}
  {#if step>=5 && step!==12}
    <g opacity={step===5 ? .4*ease(p,.19,.52) : step===10 ? .42+.36*ease(p,.20,.71)-.29*off : .42}>{@render steam(141,88,p)}</g>
  {/if}
</g>
{#if step===5 || step===6 || step===7 || step===10}
  {@const show=step===10 ? ease(p,.12,.27)-ease(p,.74,.90) : ease(p,.39,.48)}
  <g opacity={show}>{@render timer(step===6?'1 min':'3–5 min',part(p,step===10?.22:.42,step===10?.73:.97))}</g>
{/if}
{#if step===12}
  <g transform="translate({plateX} {plateY}) scale({zoom})" opacity={stage}>
    <g transform="scale(1.25 1.65)">{@render plate()}</g>
    <g transform="translate(0 -1)">{@render riceMound(65,20,1)}</g>
  </g>
  {#if moving>0 && moving<3}
    {@const g=Math.min(2,Math.floor(moving))}
    {@const f=moving-g}
    {@const u=server(g,f)}
    <g transform="translate({u.x} {u.y}) rotate({8+23*ease(f,.61,.8)}) scale(.79)" opacity={ease(f,.005,.13)-ease(f,.84,.99)}>{@render slotted()}</g>
  {/if}
  {#each pile as s (s.key)}
    {#if s.key!==sample.key}<g transform={onPlate(s,spot(s))}>{@render morsel(s,1,1)}</g>{/if}
  {/each}
  {#each grains as s (s)}
    <g transform={onPlate(s,s)}>
      {#if s.salt}<path d="m-1.6 .1 1.5 -1.6 1.8 1.1 -1.3 1.7Z" fill="#fff6dd" stroke="#baac92" stroke-width=".6" />
      {:else}<ellipse rx="1.55" ry="1.05" fill="#4e4031" stroke="#71513d" stroke-width=".45" />{/if}
    </g>
  {/each}
  <g opacity={.49*(1-ease(moving,0,3))}>{@render steam(sx(141),sy(88),p)}</g>
  <g opacity={.58*ease(moving,.35,1.9)}>{@render steam(plateX,plateY-20*zoom,p)}</g>
{/if}
