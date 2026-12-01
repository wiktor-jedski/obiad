<svelte:options namespace="svg" />

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { timer } from './PadThai.svelte';
  import { pot, cupPour, stream, bubbles } from './OssobucoFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { beef, vegetables, apricots, onions, grains, ingredient, panMarks, liquid, onionBit, crustyBread, stockColor } from './CarbonadaCriollaFood.svelte';
  let {step,progress:p}:{step:number;progress:number} = $props();
  const groups = [beef,vegetables,apricots];
  const ladleLoads = [
    [{s:beef[1],x:-16,y:-5},{s:vegetables[4],x:17,y:-5},{s:vegetables[5],x:42,y:1}],
    [{s:beef[6],x:7,y:2},{s:vegetables[6],x:-39,y:1},{s:apricots[2],x:-15,y:7}]
  ];
  const shot = $derived(step===5 ? ease(p,0,.17) : 1);
  const onionT = $derived(step===5 ? part(p,.12,.49) : 1);
  const vegT = $derived(step===6 ? part(p,0,.44) : 1);
  const returnT = $derived(step===7 ? part(p,0,.32) : 1);
  const fruitT = $derived(step===7 ? part(p,.76,.99) : 1);
  const pourClock = $derived(2*part(p,.32,.76));
  const stock = $derived(step<7 ? 0 : step===7 ? .5*(ease(pourClock,.24,.8)+ease(pourClock,1.24,1.8)) : 1);
  const cook = $derived(step===9 ? ease(p,.04,.94) : step===10 ? 1 : 0);
  const wilt = $derived(step===5 ? ease(p,.48,.92) : 1);
  const stir = $derived(step===5 || step===6 ? part(p,.43,.94) : 0);
  const wave = $derived(Math.sin(stir*4*Math.PI));
  const framing = $derived(step===10 ? ease(p,.01,.19) : 0);
  const hero = $derived(step===10 ? ease(p,.835,.985) : 0);
  const px = $derived(mix(106,160,shot)-83*framing-197*hero);
  const py = $derived(mix(113,98,shot)+4*framing);
  const scale = $derived(.71+.25*shot-.45*framing);
  const bx = $derived(383-165*framing-92*hero);
  const by = $derived(133-19*hero);
  const bs = $derived(.79+.40*hero);
  const clock = $derived(2*part(p,.19,.825));

  function returnX(t:number) { return mix(341,184,ease(t,0,.18))+86*ease(t,.82,1); }
  function returnY(t:number) { return 53+52*(1-ease(t,0,.18))-28*ease(t,.82,1); }
  function returnAngle(t:number) { return -32*(ease(t,.12,.34)-ease(t,.82,1)); }
  function parkedX(i:number) {return ((i%5)-2)*17/.88;}
  function parkedY(i:number) {return (-6+Math.floor(i/5)*12+(i%2===0 ? 0 : 2))/.92;}
</script>

{#snippet seasoning(pepper:boolean,t:number)}
  {@const x=pepper?183:131}
  {#if step===8 && t<1 && (t>0 || !pepper)}<g opacity={1-ease(t,.83,1)}>{@render shaker(x,pepper,t)}</g>{/if}
  {#each grains as g (g.i)}
    {@const at=.08+.029*g.i}
    {@const fall=ease(t,at,at+.21)}
    {#if fall>0}<path d="M-1.25 .2 l1.1 -1.35 1.35 1.05 -1.1 1.1Z" fill={pepper?'#4c352a':'#fff4d4'} stroke="none" opacity={pepper?1:1-.73*ease(t,at+.21,at+.34)} transform="translate({mix(x+5*Math.sin(at*7*Math.PI),x+35*g.x,fall)} {mix(64+3*Math.sin(at*9*Math.PI),93+14*g.y,fall*fall)}) rotate({g.angle+45*fall})" />{/if}
  {/each}
{/snippet}

{#snippet parkedPlate()}
  <g transform="translate({358.6+65*shot} 109.9) scale({.88/.71} {.92/.71})">
    {@render plate()}
    {#each beef as s,i (s)}<g transform="translate({parkedX(i)} {parkedY(i)}) rotate({s.angle}) scale(.61 .545)">{@render ingredient('beef',0)}</g>{/each}
  </g>
{/snippet}

{#snippet chuckReturning()}
  {@const tilt=returnAngle(returnT)}
  {@const rad=tilt*Math.PI/180}
  {#if returnT<1}<g transform="translate({returnX(returnT)} {returnY(returnT)}) rotate({tilt}) scale(.78) translate(58 0)" opacity={1-ease(returnT,.84,1)}>{@render plate()}</g>{/if}
  {#each beef as s,i (s)}
    {@const at=.29+.04*i}
    {@const slide=1-ease(returnT,at-.14,at)}
    {@const fall=ease(returnT,at,at+.16)}
    {@const dx=(58+parkedX(i))*.78*slide}
    {@const dy=parkedY(i)*.78*slide}
    <g transform="translate({mix(returnX(returnT)+dx*Math.cos(rad)-dy*Math.sin(rad),s.x,fall)} {mix(returnY(returnT)+dx*Math.sin(rad)+dy*Math.cos(rad),s.y,fall*fall)}) rotate({s.angle+tilt*(1-fall)}) scale({mix(.56,s.size,fall)})">{@render ingredient('beef',cook,stock)}</g>
  {/each}
{/snippet}

{#snippet loadedPieces(group:number,t:number,loading:boolean)}
  {#each groups[group] as s,i (s)}
    {#if step!==10 || s.scoop<0}
      {@const x=s.x+4*wave*Math.sin(i+.4)}
      {@const y=s.y+2.6*wave*Math.cos(i)}
      {@const a=s.angle+8*wave}
      <g transform={loading ? transfer(t,i,groups[group].length,x,y,a,s.size) : `translate(${x} ${y}) rotate(${a}) scale(${s.size})`}>
        {@render ingredient(s.kind,cook,stock)}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet cooktop()}
  <g transform="translate({px} {py}) scale({scale}) translate(-160 -93)">
    {@render burner(160,177,step===10?0:step>=9?.28:.65)}
    {@render pot('#aa8563')}{@render panMarks(1)}
    {@render liquid(stock,cook)}
    {#if step<7}{@render parkedPlate()}{/if}
    {#if step===5 && p>.09 && onionT<1}<g opacity={ease(p,.09,.12)}>{@render feeder(onionT)}</g>{/if}
    {#if step>5 || p>.09}
      <g opacity={(step===5?ease(p,.09,.12):1)*(1-.73*stock)}>
        {#each onions as s (s.i)}
          {@const dx=160+84*s.x+5*wave*Math.cos(s.i)}
          {@const dy=93+16*s.y+2*wave*Math.sin(s.i)}
          <g transform={step===5 ? transfer(onionT,s.i,onions.length,dx,dy,s.angle,.88) : `translate(${dx} ${dy}) rotate(${s.angle}) scale(.88)`}><g transform="scale({1-.05*wilt} {1-.23*wilt})">{@render onionBit(wilt)}</g></g>
        {/each}
      </g>
    {/if}
    {#if step>=6}
      {#if step===6 && vegT<1}{@render feeder(vegT)}{/if}
      {@render loadedPieces(1,vegT,step===6)}
    {/if}
    {#if step>=7}
      {#if step===7 && returnT<1}{@render chuckReturning()}{:else}{@render loadedPieces(0,1,false)}{/if}
      {#if step===7 && p>=.32 && p<.76}
        {@const k=Math.min(1,Math.floor(pourClock))}
        {@const t=pourClock-k}
        <g opacity={ease(t,0,.07)-ease(t,.89,1)}>{@render cupPour(t,201,57,180,94,'#b67c47',1,.84)}</g>
      {/if}
      {#if step>7 || p>=.76}
        <g opacity={step===7?ease(p,.76,.78):1}>
          {#if step===7 && fruitT<1}{@render feeder(fruitT)}{/if}
          {@render loadedPieces(2,fruitT,step===7)}
        </g>
      {/if}
    {/if}
    {#if step>=8}
      {@render seasoning(false,step===8?part(p,0,.52):1)}
      {@render seasoning(true,step===8?part(p,.48,.99):1)}
    {/if}
    {#if step===5 || step===6}
      {@const approach=ease(p,.41,.5)}
      {@const leave=ease(p,.9,.98)}
      <g opacity={approach-leave}><WoodenSpoon x={158+45*wave} y={93+8*Math.cos(stir*4*Math.PI)-24*(1-approach)-24*leave} angle={32+15*Math.cos(stir*4*Math.PI)} /></g>
    {/if}
    {#if step===9}{@render bubbles(p,160,93,82,17,.59)}{/if}
    <g transform="translate(161 73) scale(.78)">{@render steam(p,step===5?wilt*.62:step<=7?.52:step===9?.85:.68)}</g>
  </g>
{/snippet}

{#snippet service()}
  {@const level=.5*(ease(clock,.64,.87)+ease(clock,1.64,1.87))}
  <g transform="translate({bx} {by}) scale({bs})">
    {@render bowl()}
    {#if level>0}
      <ellipse cx={-6*(1-level)} rx={63*Math.sqrt(level)} ry={13.5*Math.sqrt(level)} fill={stockColor(1)} stroke="none" />
      <g fill="none" stroke="#d49b64" stroke-width="1.2" opacity={level}><path d="M-45 3 q5 2 9 .5 M-11 -7 q8 -1 13 0 M22 7 q7 1 11 -.7"/></g>
    {/if}
  </g>
  {#if hero>0}
    <g transform="translate({356-108*hero} 147) scale(.87)">{@render plate()}<g transform="translate(0 -5) rotate(-8) scale(1.12)">{@render crustyBread()}</g></g>
  {/if}
  {#each ladleLoads as batch,b (batch)}
    {@const t=part(clock-b)}
    {@const dip=ease(t,.025,.22)}
    {@const carry=ease(t,.24,.59)}
    {@const empty=ease(t,.63,.88)}
    {@const back=ease(t,.89,.999)}
    {@const x0=px+(b? -7:7)*scale}
    {@const y0=py+(b?4:-2)*scale}
    {@const x=mix(mix(x0,bx-5,carry),x0,back)}
    {@const y=mix(mix(y0-25*(1-dip),by-29,carry)-32*Math.sin(Math.PI*carry),y0-25,back)-20*Math.sin(Math.PI*back)}
    {@const angle=51*empty*(1-back)}
    {#if clock>=b && clock<b+1 && framing>.95}
      <g opacity={ease(t,0,.065)-ease(t,.95,1)}>
        {@render stream(x+11*Math.cos(angle*Math.PI/180),y+11*Math.sin(angle*Math.PI/180),bx+4,by,stockColor(1),5.2,Math.sin(empty*Math.PI))}
        <g transform="translate({x} {y}) rotate({angle}) translate(11 1)"><KitchenLadle full={ease(t,.16,.24)*(1-empty)} liquid={stockColor(1)} /></g>
      </g>
    {/if}
    {#each batch as v,j (v)}
      {@const scoop=ease(t,.154,.24)}
      {@const slip=ease(t,.63+j*.041,.785+j*.041)}
      {@const size=mix(v.s.size*scale,.45,scoop)}
      {@const tx=mix(mix(px+(v.s.x-160)*scale,x+(j-1)*8,scoop),bx+bs*v.x,slip)}
      {@const ty=mix(mix(py+(v.s.y-93)*scale,y-2+(j%2)*2,scoop),by+bs*v.y,slip*slip)}
      <g transform="translate({tx} {ty}) rotate({v.s.angle+angle*(1-slip)}) scale({mix(size,(v.s.kind==='beef'?.9:.85)*bs,slip)})">{@render ingredient(v.s.kind,1,1-.75*scoop*(1-slip))}</g>
    {/each}
  {/each}
  {#if level>0}<g transform="translate({bx} {by-10*bs}) scale({bs})">{@render steam(p,.88*level)}</g>{/if}
{/snippet}

{@render cooktop()}
{#if step===9}{@render timer('1–2 h',cook)}{:else if step===10}{@render service()}{/if}
