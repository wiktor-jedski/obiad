<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, wok, bowl } from './KitchenWok.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { eggContents, shells } from './CrackedEgg.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { ease, part, mix, spoon } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { bite, paste, noodle, prawnSites, nestSites, garnishSites, vegetables, eggSites } from './MeeGorengMamakFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const garlic=sites(14), onions=sites(9);
  const plateLip={x:-12,y:-47,r:67,s:.73};
  const garlicLip={x:-32,y:-60,r:30,s:.86};
  const onionLip={x:-1,y:-63,r:30,s:.91};
  const noodleLip={x:-12,y:-32,r:67,s:.92};
  const coatTargets=[-29,3,33];
  const stir=$derived(step===13?part(p,.71,.96):step===14?part(p,.39,.95):step===15?part(p,.41,.95):0);
  const onionT=$derived(step===13?part(p,.33,.54):1);
  const garlicT=$derived(step===13?part(p,.12,.34):1);
  const pasteT=$derived(step===13?part(p,.52,.73):1);
  const prawnT=$derived(step===14?part(p,.02,.44):1);
  const vegT=$derived(step===15?part(p,.02,.46):1);
  const noodleT=$derived(step===16?part(p,.015,.25):1);
  const toss=$derived(step===16?part(p,.63,.95):0);
  const hop=$derived(Math.abs(Math.sin(toss*2*Math.PI)));
  const panSwing=$derived(7*Math.sin(toss*4*Math.PI));
  const push=$derived(step===17?ease(p,.04,.22):0);
  const fold=$derived(step===17?ease(p,.73,.96):0);
  const side=$derived(push*(1-fold));
  function movement(x:number,y:number){
    const angle=.60*Math.sin(stir*Math.PI*4);
    return {x:x*Math.cos(angle)-y*3.1*Math.sin(angle),y:y*Math.cos(angle)+x/3.6*Math.sin(angle)};
  }
</script>

{#snippet dose(source:typeof plateLip,t:number,large:boolean)}
  {#if t<1}<g transform={tipped(t,source)} opacity={1-ease(t,.81,.99)}>{#if large}{@render plate()}{:else}{@render bowl()}{/if}</g>{/if}
{/snippet}
{#snippet bed()}
  {@const spread=step===13?ease(p,.71,.94):1}
  {@const stirA=stir*Math.PI*4}
  {#if step===13 && p>.12 && p<.342}{@render dose(garlicLip,garlicT,false)}{/if}
  {#if step===13 && p>.33 && p<.547}{@render dose(onionLip,onionT,false)}{/if}
  {#if pasteT>0}
    {@const drop=part(pasteT,.34,.68)}
    {@const lip=1-ease(pasteT,.18,.39)}
    {#if step===13 && pasteT<1}<g transform="translate({26+6*lip} {-63-8*lip}) rotate({16+47*(1-lip)}) scale(.9)" opacity={1-ease(pasteT,.75,1)}>{@render spoon()}</g>{/if}
    <g transform="translate({mix(25+6*lip,9-9*spread,drop)} {mix(-62-8*lip,0,drop*drop)}) scale({.69+2.80*spread} {.65+1.00*spread})">{@render paste(1)}</g>
    {#if spread>0}<g transform="translate({4*Math.sin(stirA)} 0)" opacity={.75*spread} stroke="#bb7546" fill="none" stroke-width="2"><path d="M-48 0q16 -7 33 -5m17 12q14 1 36 -5"/></g>{/if}
  {/if}
  {#each [garlic,onions] as batch,j (batch)}
    {@const t=j?onionT:garlicT}
    {@const src=j?onionLip:garlicLip}
    {#if step!==13 || p>(j?.33:.12)}
      {#each batch as v (v.i)}
        {@const loc=movement(v.x*(j?66:53),v.y*(j?13:10))}
        {@const pos=transfer(t,src,22*v.x,4*v.y,loc.x,loc.y,v.i)}
        <g transform="translate({pos.x} {pos.y}) rotate({v.angle+pos.turn+10*Math.sin(stirA)}) scale({j?.88:.81})">{@render bite(j?'onion':'garlic',step===13?stir:1)}</g>
      {/each}
    {/if}
  {/each}
{/snippet}
{#snippet prawns()}
  {#if step===14}{@render dose(plateLip,prawnT,true)}{/if}
  {#each prawnSites as v,i (v)}
    {@const loc=movement(v[0],v[1])}
    {@const pos=transfer(prawnT,plateLip,v[0]*.90,v[1],loc.x,loc.y,i)}
    <g transform="translate({pos.x} {pos.y-24*hop}) rotate({v[2]+pos.turn-23*hop})">{@render bite('prawn',step===14?ease(p,.42,.90):1)}</g>
  {/each}
{/snippet}
{#snippet additions()}
  {#if step===15}{@render dose(plateLip,vegT,true)}{/if}
  {#each garnishSites as v,i (v)}
    {@const loc=movement(v[0],v[1])}
    {@const pos=transfer(vegT,plateLip,.82*v[0],.85*v[1],loc.x,loc.y,i)}
    <g transform="translate({pos.x-6*hop} {pos.y-(24+i%5*2)*hop}) rotate({(i%4-1.5)*12+pos.turn+hop*(i%2?24:-20)}) scale(.86)">{@render bite(vegetables[i])}</g>
  {/each}
{/snippet}
{#snippet nests()}
  {#if step===16}{@render dose(noodleLip,noodleT,true)}{/if}
  {#each nestSites as v,i (v)}
    {@const loc=transfer(noodleT,noodleLip,v[0]*.72,v[1],v[0],v[1],i)}
    {@const stain=step===16?.32*ease(p,.32+.115*i,.37+.115*i)+.68*ease(toss,.04,.93):1}
    <g transform="translate({loc.x-hop*(5+i*4)} {loc.y-hop*(29+i*6)}) rotate({v[2]+loc.turn+hop*(i%2?12:-12)}) scale({.84+.16*loc.fall} {.72+.20*loc.fall})">{@render noodle(stain,.94+.06*Math.cos(toss*Math.PI*4))}</g>
  {/each}
{/snippet}
{#snippet soySpoons()}
  {@const timing=3*part(p,.255,.625)}
  {@const n=Math.min(2,Math.floor(timing))}
  {@const f=timing-n}
  {@const to=ease(f,.17,.42)-ease(f,.77,1)}
  {@const scoop=ease(f,.045,.15)-ease(f,.52,.68)}
  {@const tip=ease(f,.42,.53)-ease(f,.71,.81)}
  {@const x=mix(-76,coatTargets[n]+5,to)}
  {@const y=mix(-66,-46,to)-12*Math.sin(Math.PI*to)}
  {#if p>=.24 && p<.65}<g opacity={ease(p,.24,.255)-ease(p,.625,.65)}>
    <g transform="translate(-76 -65) scale(.80)">{@render bowl('#875e49',.91-.43*(n+ease(f,.06,.17))/3)}</g>
    <g transform="translate({x} {y}) rotate({6-50*tip}) scale(.66)">{@render spoon()}
      <ellipse cx={-1-3*tip} rx={11*scoop} ry={4.5*scoop} fill="#875e49" transform="rotate(-20)" stroke="none"/>
    </g>
    {@render stream(x-5,y+5,coatTargets[n],0,'#80533d',3.3,ease(f,.50,.55)-ease(f,.67,.73))}
  </g>{/if}
{/snippet}
{#snippet egg()}
  {@const eggT=part(p,.23,.49)}
  {@const fall=ease(eggT,.29,.72)}
  {@const beat=part(p,.46,.70)}
  {@const scramble=ease(beat,.12,.82)}
  {@const scrambleA=beat*3*Math.PI}
  {#if p>.215}
    {#if eggT<1}<g transform="translate(43 -60) scale(.79) translate(-179 -58)" opacity={ease(p,.215,.24)}>{@render shells(eggT)}</g>{/if}
    {#if fall>0 && scramble<1}<g transform="translate({43+4*Math.sin(scrambleA)} {mix(-56,4,fall*fall)}) scale({(.3+.81*fall)*(1-.52*scramble)} {.4+.65*fall})" opacity={1-scramble}>{@render eggContents()}</g>{/if}
    {#if scramble>0}{#each eggSites as v,i (v)}
      {@const rad=2.4*i+scrambleA*.2}
      {@const fromX=43+16*Math.cos(rad)*Math.sqrt((i+.5)/7)}
      {@const fromY=3+8*Math.sin(rad)}
      <g transform="translate({mix(fromX,v[0],fold)} {mix(fromY,v[1],fold)-10*Math.sin(fold*Math.PI)}) rotate({i*31+22*Math.sin(scrambleA)*(1-fold)}) scale({.79*scramble})">{@render bite('egg')}</g>
    {/each}{/if}
  {/if}
{/snippet}

{@render burner(step===13?.40+.60*ease(p,0,.14):1)}
<g transform="translate({144-5*hop} {117-7*hop}) rotate({panSwing})">
  {@render wok(step===13?ease(p,.02,.13):1)}
  <g transform="translate({-39*side} {-1.3*side}) scale({1-.49*side} {1+.03*side})">
    {@render bed()}
    {#if step===14 || step===15}{@render prawns()}{/if}
    {#if step===15}{@render additions()}{/if}
    {#if step>=16}
      {@const turned=step===16?ease(toss,.07,.29):1}
      {#if turned<1}{@render prawns()}{@render additions()}{/if}
      {@render nests()}
      {#if turned>0}<g opacity={turned}>{@render additions()}{@render prawns()}</g>{/if}
    {/if}
  </g>
  {#if step===16}{@render soySpoons()}{/if}
  {#if step===17}{@render egg()}{/if}
  {#if stir>0 && stir<1}
    {@const a=stir*4*Math.PI}
    <g opacity={ease(stir,0,.10)-ease(stir,.90,1)}><WoodenSpoon x={45*Math.sin(a)} y={6*Math.cos(a)} angle={26+18*Math.sin(a)}/></g>
  {:else if step===17}
    {@const beating=part(p,.465,.705)}
    {@const pushTool=ease(p,.005,.05)-ease(p,.21,.26)}
    {@const beatTool=ease(p,.445,.485)-ease(p,.70,.74)}
    {@const foldTool=ease(p,.705,.755)-ease(p,.94,.99)}
    {#if pushTool>0}<g opacity={pushTool}><WoodenSpoon x={54-77*push} y={5-27*(1-pushTool)} angle={34-8*push}/></g>{/if}
    {#if beatTool>0}<g opacity={beatTool}><WoodenSpoon x={43+11*Math.sin(beating*Math.PI*5)} y={5+4*Math.cos(beating*Math.PI*5)-18*(1-beatTool)} angle={22+11*Math.sin(beating*Math.PI*5)}/></g>{/if}
    {#if foldTool>0}<g opacity={foldTool}><WoodenSpoon x={43-80*fold+16*Math.sin(fold*2*Math.PI)} y={6-11*Math.sin(fold*Math.PI)-20*(1-foldTool)} angle={25-19*fold}/></g>{/if}
  {/if}
  <g transform="translate(-4 -22)">{@render steam(p,step===13?.45*stir:.46)}</g>
</g>
{#if step===13 && p<.16}<g transform="translate(-15 -3)">{@render oilBottle(.31*part(p,0,.16))}</g>{/if}
{#if (step===15 && stir>0) || (step===16 && toss>0)}<g opacity={ease(step===15?stir:toss,0,.13)}>{@render clock(255,44,step===15?'30 s':'1 min',step===15?stir:toss)}</g>{/if}
