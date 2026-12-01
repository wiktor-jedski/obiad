<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import BalloonWhisk from './BalloonWhisk.svelte';
  import { burner, counterBase, panToCounter } from './CarbonaraFood.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { oilSpoon } from './GaridesSaganakiFood.svelte';
  import { garlicBit } from './OysterMushroomSoupFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { rosemary } from './BakedGiltheadBreamFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { bit, cream, sauce, broth, jugPour, saucePour } from './MushroomChestnutRotoloFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const ingredients=[...sites(20).map(s=>({...s,kind:'shallot' as const,stage:7})),...sites(12).map(s=>({...s,kind:'nut' as const,stage:8})),...sites(13).map(s=>({...s,kind:'garlic' as const,stage:8})),...sites(27).map(s=>({...s,kind:'wild' as const,stage:9})),...sites(15).map(s=>({...s,kind:'wet' as const,stage:12}))].map(s=>{
    const a=s.stage+s.kind.length, ca=Math.cos(a),sa=Math.sin(a);
    return {...s,px:s.x*ca-s.y*sa,py:s.y*ca+s.x*sa,key:s.kind+s.i,order:((s.i*17+s.stage)%29)/29};
  }).sort((a,b)=>a.py-b.py);
  const sprigs=[[-45,-8,-16],[8,11,7],[53,-6,25]];
  const add=$derived(step===7?part(p,.19,.59):part(p,.025,step===8?.55:.49));
  const stirring=$derived(step===15?0:part(p,step===8?.55:step===14?.42:.65,.94));
  const gloss=$derived(step>14?1:step===14?ease(p,.42,.90):0);
  const off=$derived(step===15?ease(p,.80,.98):0);
  const angle=$derived(2*Math.PI*stirring);
</script>

{#snippet whiskSauce()}
  {@const wine=part(p,.01,.28)}
  {@const stock=part(p,.26,.56)}
  {@const whisk=ease(p,.53,.90)}
  <g transform="translate(147 118) scale(1.12)">{@render bowl()}
    <ellipse rx={45+17*ease(wine,.2,.7)} ry={9+4*ease(wine,.2,.7)} fill={cream} stroke="none"/>
    <path d="M6 -3q12 -10 32 -5q14 1 16 6q2 5 -10 5q-11 -3 -20 1q-15 3 -18 -7Z" fill="#eddfa6" stroke="none" opacity={ease(wine,.2,.72)*(1-whisk)}/>
    <path d="M-48 -2q8 -5 19 -3q24 -4 36 4q-5 5 -17 3q-16 7 -33 2Z" fill={broth} stroke="none" opacity={ease(stock,.2,.72)*(1-whisk)}/>
    <ellipse rx="63" ry="13.5" fill={sauce} stroke="none" opacity={whisk}/>
    {#if whisk>0}<path d="M-42 -2q17 -8 42 -3t26 7q-14 4 -29 2" fill="none" stroke="#e9d1ab" stroke-width="2.1" opacity={Math.sin(whisk*Math.PI)*.8}/>{/if}
  </g>
  {#if wine<1}<g opacity={1-ease(wine,.83,1)}>{@render jugPour(wine,169,61,163,116,'#eaddaa')}</g>{/if}
  {#if p>=.26 && stock<1}<g opacity={1-ease(stock,.83,1)}>{@render jugPour(stock,137,61,134,116,broth)}</g>{/if}
  {#if p>.52 && p<.93}<g transform="translate({147+29*Math.sin(whisk*19)} {119-20*(1-ease(p,.52,.57))+4*Math.cos(whisk*19)}) rotate({19+9*Math.sin(whisk*19)})" opacity={ease(p,.52,.57)-ease(p,.88,.93)}><BalloonWhisk/></g>{/if}
  {#if p>.81}<g opacity={1-ease(p,.97,1)}>{@render seasoning(part(p,.81,.97),'pepper',154,117,43)}</g>{/if}
{/snippet}
{#snippet herbs()}
  {#if step>=8}
    {#each sprigs as s,i (s)}
      {@const transfer=step===8?ease(add,.19+i*.12,.43+i*.12):1}
      {@const remove=step===15?part(p,.02+i*.245,.26+i*.245):0}
      {@const track=ease(remove,.16,.79)}
      {@const x=mix(mix(108+i*4,146+s[0],transfer),96+i*4,track)}
      {@const y=mix(mix(58,120+s[1],transfer*transfer),56+(i-1)*5,track)-22*Math.sin(track*Math.PI)}
      <g transform="translate({x} {y}) rotate({s[2]-16*track}) scale(.61)">{@render rosemary(step>9?1:0)}</g>
      {#if step===15 && remove>0 && remove<1}<g transform="translate({x} {y-2-9*(1-ease(remove,.01,.15))-12*ease(remove,.82,1)}) scale(.62)">{@render tongs(1-ease(remove,.03,.16)+ease(remove,.79,.92))}</g>{/if}
    {/each}
  {/if}
{/snippet}
{#snippet panFood()}
  <Skillet/>
  {@const oil=step===7?ease(p,.075,.18):1}
  <ellipse cx="146" cy="120" rx={82*Math.sqrt(oil)} ry={22*Math.sqrt(oil)} fill={gloss>.1?'#a17a54':'#b89f4e'} opacity={.55+.25*gloss} stroke="none"/>
  {#if step>=12}
    {@const soy=step===12?ease(p,.45,.61):1}
    <path d="M90 121q20 -14 58 -12q28 -2 43 7q22 9 -15 12q-19 6 -59 3q-35 -1 -27 -10Z" fill="#775039" opacity={soy*.80} stroke="none"/>
  {/if}
  {#if step>=14}
    {@const cover=step===14?ease(p,.13,.43):1}
    <ellipse cx={181-35*gloss} cy="121" rx={cover*(28+54*gloss)} ry={cover*(8+13*gloss)} fill={sauce} opacity={cover*(1-.63*gloss)} stroke="none"/>
  {/if}
  {#if [7,8,9,12].includes(step) && add<1}<g transform={tipPose(add,130,65,41,71)} opacity={1-ease(add,.8,1)}>{@render bowl()}</g>{/if}
  {#each ingredients as s (s.key)}
    {#if s.stage<=step}
      {@const active=s.stage===step}
      {@const x=146+77*(s.px*Math.cos(angle)-s.py*Math.sin(angle))}
      {@const y=120+22*(s.py*Math.cos(angle)+s.px*Math.sin(angle))}
      {@const soft=s.stage<step?1:ease(p,.54,.91)}
      <g transform={active?feedPose(add,130,65,41,s.px,s.py,s.order,x,y):`translate(${x} ${y})`}><g transform="rotate({s.angle+12*Math.sin(angle)})">
        {#if s.kind==='shallot'}<ellipse rx={8.6+soft} ry={3.8-.9*soft} fill={soft>.5?'#e2cbab':'#efcbd5'} stroke={soft>.5?'#be9e82':'#aa748a'} stroke-width="1.15"/><ellipse rx="5.1" ry="1.5" fill="none" stroke={soft>.5?'#c5aa8b':'#cfa0b0'} stroke-width=".9"/>
        {:else if s.kind==='garlic'}{@render garlicBit(s.i)}{:else}<g transform="scale({s.kind==='wild'?1.04:.88} {.9-.14*soft})">{@render bit(s.kind,s.i,soft)}</g>{/if}
      </g></g>
    {/if}
  {/each}
  {#if step!==15}{@render herbs()}{/if}
  {#if stirring>0 && stirring<1}<g opacity={ease(stirring,0,.1)-ease(stirring,.9,1)}><WoodenSpoon x={146+53*Math.sin(angle)} y={122+12*Math.cos(angle)} angle={22+11*Math.cos(angle)}/></g>{/if}
  {#if gloss>0}<path d="M90 126q8 3 19 2m25 10q8 1 15 -1m18 -28q8 -1 13 1" stroke="#ecd6ad" stroke-width="1.7" fill="none" opacity={.8*gloss}/>{/if}
  <g transform="translate(126 96)">{@render steam(p,step===7?ease(p,.55,.88)*.62:.58-.3*off)}</g>
{/snippet}

{#if step===13}{@render whiskSauce()}
{:else}
  {#if step===15}
    {@render counterBase(off,.7*(1-off))}
    <g transform={panToCounter(off)}>
      <g transform="translate(100 56) scale(.52 .61)">{@render plate()}</g>
      <g transform="translate({146*off} {-14*Math.sin(Math.PI*off)})">{@render panFood()}</g>
      {@render herbs()}
    </g>
  {:else}
    {@render burner(146,176,.76)}{@render panFood()}
  {/if}
  {#if step===7 && p<.22}{@render oilSpoon(part(p,.0,.22),142,58,118)}{/if}
  {#if step===7 && p>.44 && p<.64}{@render seasoning(part(p,.44,.64),'salt',167,119,38)}{/if}
  {#if step===9 && p>.37 && p<.59}{@render oilSpoon(part(p,.37,.59),169,60,118)}{/if}
  {#if step===9 && p>.54 && p<.72}{@render seasoning(part(p,.54,.72),'pepper',155,119,46)}{/if}
  {#if step===12 && p>.38 && p<.65}{@render oilSpoon(part(p,.38,.65),147,61,119,'#583d2c')}{/if}
  {#if step===14}{@render saucePour(part(p,.015,.55),185,64,181,119,true)}{/if}
  {#if [8,9,12,14].includes(step) && p>.67}<g opacity={ease(p,.67,.76)}>{@render clock(57,44,step===8||step===12?'2 min':step===9?'3 min':'1 min',part(p,.69,.96))}</g>{/if}
{/if}
