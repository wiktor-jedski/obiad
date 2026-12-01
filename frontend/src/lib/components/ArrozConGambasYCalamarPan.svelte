<svelte:options namespace="svg" />
<script lang="ts">
  import type { Snippet } from 'svelte';
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, counterBase, panToCounter } from './CarbonaraFood.svelte';
  import { cover, oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { ease, mix, part, bowl, spoon, onionDie } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { grain } from './RisottoPot.svelte';
  import { pistoOil } from './PistoPan.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { tipped, transfer, type Lip } from './KungPoPrawnsFood.svelte';
  import { ring, mantle } from './PortugueseFishStewCaldeiradaDePeixeFood.svelte';
  import { shell, meat } from './PrawnFennelBisqueFood.svelte';
  import { bay, bubbles, paste } from './OssobucoFood.svelte';
  import { saffron } from './LambBiryaniFood.svelte';
  import { salt } from './RatatouilleFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { pour } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { pourJug } from './FishStewWithRouilleFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const onions = sites(32), grains = sites(118), squid = sites(18), peeled = sites(21), threads = sites(8), crystals = sites(14);
  const reserved = [[101,114,-9],[157,135,174],[201,116,-16]];
  const feeder: Lip = {x:135,y:60,s:.72,r:69};
  const dryFeed: Lip = {x:140,y:61,s:.85,r:69};
  const wine = '#e6d49a', stock = '#c99250', water = '#a4cdcf';
  function stage(n:number,a:number,b:number) { return step===n ? part(p,a,b) : Number(step>n); }
  const oil = $derived(ease(stage(4,.05,.22)));
  const onionTime = $derived(stage(4,.24,.62));
  const soft = $derived(ease(stage(4,.56,.95)));
  const riceTime = $derived(stage(5,.21,.53));
  const tomato = $derived(ease(stage(5,.67,.91)));
  const wineTime = $derived(stage(6,0,.62));
  const stockTime = $derived(stage(7,0,.40));
  const waterTime = $derived(stage(7,.40,.66));
  const topUp = $derived(stage(9,.65,.85));
  const squidTime = $derived(stage(8,0,.43));
  const prawnTime = $derived(stage(10,.20,.63));
  const plump = $derived(.14*ease(stage(7,.55,.95))+.78*ease(stage(9,.29,.82))+.08*ease(stage(12,.21,.89)));
  const pink = $derived(ease(stage(12,.27,.87)));
  const wet = $derived(.53*ease(wineTime,.35,.72)-.33*ease(stage(6,.50,.96))+.65*ease(stockTime,.35,.74)+.15*ease(waterTime,.35,.74)-.14*ease(stage(7,.67,.96))-.79*ease(stage(9,.30,.64))+.20*ease(topUp,.35,.72)-.15*ease(stage(9,.85,.98))-.12*ease(stage(12,.28,.94)));
  const peek = $derived(step===9 ? ease(p,.59,.65)-ease(p,.84,.9) : 0);
  const lift = $derived(step===9 ? 1-ease(p,.16,.33)+.42*peek : step===10 ? ease(p,.015,.19) : step===12 ? 1-ease(p,.03,.22) : step===13 ? ease(p,.46,.58) : 1);
  const heat = $derived(step===4 ? .53*ease(p,0,.11) : step<=8 ? .53 : step===9 ? .53+.47*ease(p,0,.13)-.67*ease(p,.26,.4) : step===13 ? .33*(1-ease(p,.02,.16)) : .33);
  const stir = $derived(step===4 ? part(p,.55,.93) : step===5 ? part(p,.66,.95) : step===8 ? part(p,.38,.72) : step===10 ? part(p,.59,.94) : 0);
  const turn = $derived(2*Math.PI*stir);
  const sweep = $derived(.78*Math.sin(turn));
  const cs = $derived(Math.cos(sweep));
  const sn = $derived(Math.sin(sweep));
  const boil = $derived(step===6 ? ease(p,.32,.49)*.87 : step===7 ? .38+.24*ease(p,.52,.79) : step===8 ? .45 : step===9 ? .45+.55*ease(p,.01,.14)-.74*ease(p,.27,.43) : step>=10 && step<=12 ? .26 : 0);
  const move = $derived(ease(stage(13,.02,.23)));
  const frame = $derived(ease(stage(13,.44,.63)));
  const trip = $derived(ease(stage(13,.70,.90)));
  const tip = $derived(ease(stage(13,.89,.95)));
  const sx = $derived(mix(194,319,trip));
  const sy = $derived(mix(120,184,trip)-43*Math.sin(Math.PI*trip));
  const dishCamera = $derived(`translate(${-83*frame} ${-8*frame})`);
  const panMove = $derived(`${panToCounter(move)} translate(${146*move} ${-19*Math.sin(Math.PI*move)})`);

  function panPoint(x:number,y:number) {
    const dx=x-146, dy=(y-120)*3.5;
    return {x:146+dx*cs-dy*sn,y:120+(dx*sn+dy*cs)/3.5};
  }
  // The portion at the right of the pan travels on the spoon, including its toppings.
  function carried(x:number,y:number) {
    if (!trip || ((x-194)/30)**2+((y-120)/18)**2>1) return {x,y};
    return {x:sx+(x-194)*(1-.18*trip),y:sy+(y-120)*(1-.26*trip)+6*tip};
  }
</script>

{#snippet batch(t:number, lip:Lip, pieces:typeof grains, rx:number, ry:number, food:Snippet<[number]>, enter:boolean)}
  {@const arriving = enter ? 1-ease(t,0,.10) : 0}
  <g transform="translate({-22*arriving} {-25*arriving})" opacity={1-arriving}>
    {#if t < 1}<g transform="{tipped(t,lip)} translate({-26*ease(t,.86,1)} {-49*ease(t,.86,1)})" opacity={1-ease(t,.86,1)}>{@render bowl()}</g>{/if}
    {#each pieces as s (s.i)}
      {@const pos = panPoint(146+s.x*rx,120+s.y*ry)}
      {@const end = carried(pos.x,pos.y)}
      {@const spot = t<1 ? transfer(t,lip,54*s.x,10*s.y,end.x,end.y,s.i) : {x:end.x,y:end.y,turn:0}}
      <g transform="translate({spot.x} {spot.y}) rotate({s.angle+sweep*32+spot.turn})">{@render food(s.i)}</g>
    {/each}
  </g>
{/snippet}
{#snippet onion(_i:number)}
  <g transform="scale(.73 {.73-.25*soft})" opacity={1-.22*soft}>{@render onionDie()}</g>
{/snippet}
{#snippet riceGrain(i:number)}
  {@const tint = tomato*(.76+.08*(i%3))}
  <g transform="scale(.90)" opacity={1-.54*wet*(i%4?1:.35)}>
    {@render grain(tomato,plump)}
    {#if tint>0}<ellipse rx={3.5+plump} ry={1.6+.54*plump} fill={i%3?'#e4a344':'#f1bd61'} stroke="none" opacity={tint}/>{/if}
  </g>
{/snippet}
{#snippet calamari(i:number)}
  <g transform="scale({i%6===5?.58:.62} .63)">
    {#if i%6===5}<g transform="translate(-49 0)" clip-path="url(#{id}-end)">{@render mantle(0)}</g>
    {:else}{@render ring(ease(stage(9,.17,.73)))}{/if}
  </g>
{/snippet}
{#snippet shrimp(_i:number)}<g transform="scale(.33 .37)">{@render meat(pink)}</g>{/snippet}

{#snippet aromatics()}
  {@const t = stage(5,0,.22)}
  {@const tilt = ease(t,.08,.36)}
  {@const gone = ease(t,.75,.99)}
  {#if t<1}<g transform="translate({114-45*gone} {65-38*gone}) rotate({27*tilt}) scale(.44 .50)" opacity={1-gone}>{@render plate()}</g>{/if}
  {@const leaf = ease(t,.25,.68)}
  {@const target = panPoint(91,117)}
  <g transform="translate({mix(112,target.x,leaf)} {mix(62,target.y,leaf*leaf)}) rotate({24*tilt+20*leaf+sweep*25}) scale(.93)">{@render bay()}</g>
  {#each threads as s (s.i)}
    {@const f = ease(t,.32+.025*s.i,.68+.026*s.i)}
    {@const loc = panPoint(140+48*s.x,120+16*s.y)}
    {@const dst = carried(loc.x,loc.y)}
    <g transform="translate({mix(128+4*s.x,dst.x,f)} {mix(62+3*s.y,dst.y,f*f)}) scale(.86)" opacity={1-.50*tomato}>{@render saffron(s.i)}</g>
  {/each}
{/snippet}
{#snippet pasteDose(t:number, x:number)}
  {@const angle=ease(t,.08,.35)}
  {@const gone=ease(t,.72,.98)}
  {@const fall=part(t,.31,.71)}
  {@const pos=panPoint(x-8,120)}
  <g opacity={step===5 ? ease(t,0,.07) : 0}>
    {#if t<1}<g transform="translate({x+29*gone} {70-30*gone}) rotate({-46*angle}) scale(.80)" opacity={1-gone}>{@render spoon()}</g>{/if}
    {#if tomato<1}<g transform="translate({mix(x,pos.x,fall)} {mix(69,pos.y,fall*fall)}) scale({.48+.38*tomato} {.46-.20*tomato})" opacity={1-tomato}>{@render paste()}</g>{/if}
  </g>
{/snippet}
{#snippet season(t:number,pepper:boolean)}
  {@const x=pepper?179:125}
  {@render salt(x,66,t,pepper)}
  {#each crystals as s (s.i)}
    {@const f=part(t,.10+.026*s.i,.51+.026*s.i)}
    {#if f>0 && f<1}<circle cx={x-1+mix(4*s.x,27*s.x,f)} cy={mix(66,119+12*s.y,f*f)} r={pepper?1.25:1.55} fill={pepper?'#554438':'#fff7dd'} stroke="none"/>{/if}
  {/each}
{/snippet}
{#snippet wholePrawns()}
  {@const run=3*stage(11,.06,.91)}
  {@const enter=step===11 ? 1-ease(p,0,.065) : 0}
  {@const away=step===11 ? ease(p,.91,.99) : 1}
  {#if away<1}<g transform="translate({237+49*enter+67*away} {55-29*enter-39*away}) scale(.80 .74)" opacity={1-enter-away}>{@render plate()}</g>{/if}
  {#each reserved as site,i (site)}
    {@const f=part(run-i)}
    {@const movePrawn=ease(f,.16,.77)}
    {@const dest=carried(site[0],site[1])}
    {@const x=mix(209+29*i+49*enter,dest.x,movePrawn)}
    {@const y=mix(52+(i%2)*7-29*enter,dest.y,movePrawn)-25*Math.sin(Math.PI*movePrawn)}
    {@const a=mix(i===1?162:-12,site[2],movePrawn)}
    <g transform="translate({x} {y}) rotate({a}) scale(.52)" opacity={1-enter}>{@render meat(pink)}{@render shell(pink)}</g>
    {#if step===11 && f>0 && f<1}
      {@const grip=ease(f,0,.16)}
      {@const letGo=ease(f,.77,1)}
      <g transform="translate({x+12*(1-grip)+14*letGo} {y-5-17*(1-grip)-21*letGo}) rotate(9) scale(.64)" opacity={Math.min(1,grip*3)*(1-letGo)}>{@render tongs(1-grip+letGo)}</g>
    {/if}
  {/each}
{/snippet}

<defs><clipPath id="{id}-end"><rect x="44" y="-24" width="17" height="48"/></clipPath></defs>
<g transform={dishCamera}>
  {#if step===13}{@render counterBase(move,heat)}{:else}{@render burner(146,177,heat)}{/if}
  <g transform={panMove}>
    {#if frame>0}<g transform="translate({319+70*(1-frame)} 190) scale(.90 1)" opacity={frame}>{@render plate()}</g>{/if}
    <Skillet metalHandle />
    <g transform="translate(10 5)" opacity={1-.57*soft}>{@render pistoOil(oil)}</g>
    {#if step>=5 && riceTime>.56}
      {@const mass=ease(riceTime,.56,.89)}
      <path d="M-95 0 Q-95 -11 -71 -17 Q-53 -27 -28 -25 Q-7 -32 8 -28 Q35 -31 51 -24 Q72 -22 80 -16 Q97 -10 95 1 Q92 13 70 17 Q59 23 38 24 Q10 31 -5 27 Q-26 31 -41 23 Q-67 23 -73 17 Q-93 13 -95 0Z" transform="translate(146 120) scale({mass})" fill={`color-mix(in srgb,#dfc595,#cc8b3c ${tomato*100}%)`} stroke="#ab854e" stroke-width="1.1"/>
    {/if}
    {#if wet>.001}
      {@const reach=step===6 ? ease(wineTime,.35,.72) : 1}
      <ellipse cx={mix(155,146,reach)} cy="120" rx={(81+15*wet)*reach} ry={(23.7+7*wet)*reach} fill={`color-mix(in srgb,#dfbd73,#cc994e ${100*ease(stockTime,.35,.74)}%)`} fill-opacity={Math.min(.94,wet*1.3)} stroke="#c0904a" stroke-opacity={wet} stroke-width="1.3"/>
    {/if}
    {#if trip>0}
      <ellipse cx="194" cy="120" rx={26*trip} ry={12*trip} fill="#b57838" stroke="#b78749" stroke-width="1"/>
    {/if}
    {#if step===13 && p>=.60 && p<.99}
      {@const grip=ease(p,.60,.7)}
      {@const exit=ease(p,.95,.99)}
      <g transform="translate({sx+15*(1-grip)+28*exit} {sy+4-27*(1-grip)-36*exit}) rotate({-28*tip}) scale(1.65 1.18)" opacity={grip-exit}>{@render spoon()}</g>
    {/if}
    {#if trip>0}
      <g transform="translate({sx} {sy+6*tip}) scale({trip})"><path d="M-25 1Q-26 -5 -18 -6Q-10 -13 -3 -9Q8 -13 14 -6Q22 -7 25 0Q31 6 18 9Q4 14 -10 10Q-27 11 -25 1Z" fill="#d79944" stroke="#ad783c"/></g>
    {/if}
    {#if step>4 || p>=.24}{@render batch(onionTime,feeder,onions,82,21,onion,true)}{/if}
    {#if step>=5}
      {#if step>5 || p>=.21}{@render batch(riceTime,dryFeed,grains,91,25.4,riceGrain,true)}{/if}
      {@render aromatics()}
      {#if step===5 && p>=.46}{@render pasteDose(stage(5,.46,.58),170)}{/if}
      {#if step===5 && p>=.565}{@render pasteDose(stage(5,.565,.69),185)}{/if}
    {/if}
    {#if step>=8}{@render batch(squidTime,feeder,squid,81,20,calamari,false)}{/if}
    {#if step>10 || (step===10 && p>=.20)}{@render batch(prawnTime,dryFeed,peeled,81,19,shrimp,true)}{/if}
    {#if step>=11}{@render wholePrawns()}{/if}
    {#if boil>.01}{@render bubbles(p*(step===9?1.5:1),146,120,85,23,boil)}{/if}
    {#if stir>0 && stir<1}
      {@const touch=ease(stir,0,.09)-ease(stir,.90,1)}
      <g opacity={Math.min(1,touch*3)}><WoodenSpoon x={146+53*Math.cos(turn)} y={121+13*Math.sin(turn)-29*(1-touch)} angle={22+19*Math.cos(turn)}/></g>
    {/if}
    {#if step===4}{@render oilBottle(.31*part(p,0,.29))}
    {:else if step===6}
      {#if wineTime<1}
        {@const away=ease(wineTime,.75,1)}
        <g transform="translate({36-40*away} 69) rotate(-5) scale(.83)" opacity={1-away}>
          <path d="M-5 -43h10v20q0 6 7 11 4 3 4 9v35q0 4 -5 5h-21q-5 -1 -5 -5V-2q0 -6 5 -10 5 -4 5 -10Z" fill="#80915c" stroke="#546345"/>
          <path d="M-6 -45h12v10h-12Z" fill="#bba35c" stroke="#766b49"/>
          <path d="M-13 0q13 3 27 0v19q-14 3 -27 0Z" fill="#f3e7c5" stroke="#c3b080"/>
          <g fill="#a2a557" stroke="#79834e" stroke-width=".8"><circle cx="-3" cy="8" r="3"/><circle cx="3" cy="8" r="3"/><circle cy="12.5" r="3"/><circle cy="16" r="1.7"/></g>
          <path d="M0 6q0 -5 5 -6M-11 24v6" stroke="#d3d5a5" fill="none"/>
        </g>
        {@render pourJug(wineTime,161,53,wine,.8)}
      {/if}
    {:else if step===7}
      {#if waterTime<1}
        {@const broth=stockTime<1}
        {@const t=broth?stockTime:waterTime}
        <g class="recipe-measure">{@render pour(t,broth?151:164,broth?49:58,119,broth?stock:water,broth?1.10:.68)}</g>
        <text x="106" y="46" opacity={1-ease(t,.75,1)} text-anchor="middle" fill="#f3e8cc" stroke="none" font-family="system-ui,sans-serif" font-size="15" font-weight="600">{broth?'650 ml':'150 ml'}</text>
      {/if}
    {:else if step===8}
      {@render season(part(p,.69,.84),false)}{@render season(part(p,.83,.98),true)}
    {/if}
    {#if step>=9 && lift<1}<g transform="translate({-45*peek} 0)">{@render cover(lift,step===13 ? 1-ease(p,.22,.52) : .22+.66*(1-lift))}</g>{/if}
    {#if step===9 && p>=.65 && topUp<1}<g class="recipe-measure">{@render pour(topUp,204,62,118,water,.47)}</g>{/if}
    {#if step>=4}
      {@const vapor=step===4?.65*soft:step===13?.55*(1-ease(p,.17,.63)):.43+.19*boil}
      <g opacity={vapor}>{@render steam(lift<.18?76:121,lift<.18?103:96,p)}</g>
    {/if}
  </g>
</g>

{#if (step===4 && p>.61) || (step===7 && p>.66)}
  {@render clock(254,50,'5 min',ease(p,.64,.96))}
{:else if (step===5 && p>.73) || (step===6 && p>.55)}
  {@render clock(254,50,'1–2 min',ease(p,step===5?.73:.55,.96))}
{:else if step===9 && p>.31}{@render clock(269,31,'12 min',ease(p,.31,.96))}
{:else if step===12 && p>.18}{@render clock(254,49,'5–6 min',ease(p,.18,.91))}
{:else if step===13 && p>.22 && p<.56}<g opacity={ease(p,.22,.27)-ease(p,.46,.56)}>{@render clock(243,45,'2 min',ease(p,.26,.47))}</g>{/if}

<style>
  .recipe-measure :global(text) { display: none; }
</style>
