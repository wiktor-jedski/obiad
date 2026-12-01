<svelte:options namespace="svg" />
<script module lang="ts">
  import { burner } from './CarbonaraFood.svelte';
  import { oilBottle, thermometer } from './ChickenCouscousTools.svelte';
  import { cover } from './BeefMandiFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { cupPour, bubbles } from './OssobucoFood.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { salt } from './RatatouilleFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { part, ease, mix, bowl } from './ZucchiniKitchen.svelte';
  import { pan, food, stir, pieceOfLamb, aromatics, meatSites } from './LambBiryaniFood.svelte';
  export { lambPan };
  const crystals=sites(15);
  const base=(water:number,brown:number)=>`hsl(${mix(25,21,brown)+6*water*brown} ${mix(44,55,brown)}% ${mix(60,35,brown)+(5+20*brown)*water}%)`;
</script>
<script lang="ts">
  let {step,progress:p}:{step:number;progress:number}=$props();
  const off=$derived(step===12?ease(p,.02,.28):step===13?1-ease(p,.02,.23):step===16?ease(p,.58,.77):0);
  const heat=$derived(step===8?.62*ease(p,0,.26):step===14?.62-.31*ease(p,.04,.32):step>=15?.31:.62);
  const size=$derived(1-.27*off);
  const body=$derived(`translate(${160+52*off} ${93+14*off-12*Math.sin(Math.PI*off)}) scale(${size}) translate(-160 -93)`);
</script>

{#snippet sauce(water:number,brown:number)}
  {@const shade=base(water,brown)}
  {@render pan(base(0,brown))}
  <ellipse cx="160" cy="93" rx={82+11*water} ry={12.1+4*water} fill={shade} stroke="none"/>
  <g opacity={.88-.49*water}>
    {#each aromatics as s (s.key)}
      {#if s.kind!=='paste' && s.kind!=='ginger' && (s.kind==='chili'||s.i%2===0)}<g transform="translate({160+80*s.x} {93+12*s.y}) rotate({s.angle*.56}) scale(.79 .69)">{@render food(s.kind,s.i,1)}</g>{/if}
    {/each}
  </g>
  {#if water>0}<ellipse cx="160" cy="93" rx={82+11*water} ry={12+4*water} fill={shade} opacity={water*.40} stroke="none"/>{/if}
  {#if water>0}
    <g transform="translate(160 93) scale({.73+.27*water} {.60+.40*water})" fill="none" stroke="#f5d6a1" stroke-width="2" opacity={.88*water}>
      <path d="M-83 -2q9 -5 22 -5m-8 12q11 4 22 4m75 3q22 1 43 -5m-19 -15q8 0 15 2"/>
    </g>
  {/if}
{/snippet}
{#snippet lambPan(water:number,brown:number,load=1,wave=0,level=0)}
  {@render sauce(water,brown)}
  {#if load<1}<g transform={tipPose(load,142,55,45,67)} opacity={1-ease(load,.81,1)}>{@render plate()}</g>{/if}
  {#each meatSites as at,i (at)}
    {@const x=160+(at[0]-160)*(.88+.12*level)+3.6*wave*Math.cos(i)}
    {@const y=86+(at[1]-93)*(.68+.06*level)+1.4*wave*Math.sin(i)}
    <g transform={load===1?`translate(${x} ${y})`:feedPose(load,142,55,45,(at[0]-160)/68,(at[1]-93)/16,i/11,x,y)}>{@render pieceOfLamb(i,brown,.75*water)}</g>
  {/each}
{/snippet}
{#snippet early()}
  {@const oil=step===8?ease(p,.065,.24):1}
  {@const loading=part(p,step===8?.29:.025,step===11?.36:.51)}
  {@const saute=part(p,step===11?.67:.47,.96)}
  {@const motion=Math.sin(saute*4*Math.PI)}
  {@const tan=step===9?ease(p,.48,.9):step>9?1:0}
  {@const red=step===10?ease(p,.50,.92):step>10?1:0}
  {@render pan('#837563')}
  {#if oil>0}<ellipse cx="160" cy="93" rx={92*Math.sqrt(oil)} ry={16*Math.sqrt(oil)} fill="#d6ae5a" stroke="none"/><path d="M87 90q14 -4 28 -4m52 18q20 0 34 -3" fill="none" stroke="#f2d594" opacity={oil}/>{/if}
  <ellipse cx="160" cy="93" rx="90" ry="15.8" fill="#c49f63" stroke="none" opacity={.92*tan}/>
  <ellipse cx="160" cy="93" rx="90" ry="15.8" fill="#be733e" stroke="none" opacity={.70*red}/>
  {#if step===8 && p<.32}<g transform="translate(0 -27)">{@render oilBottle(p)}</g>{/if}
  {#if step>8 || p>=.28}
    {#if loading<1}<g transform={tipPose(loading,142,58,43,67)} opacity={1-ease(loading,.82,1)}>{@render plate()}</g>{/if}
    {#each aromatics as s (s.key)}
      {#if s.stage<=step}
        {@const current=s.stage===step}
        {@const t=current?loading:1}
        {@const c=current?ease(saute,.01,.75):1}
        {@const x=160+78*s.x+5*motion*Math.cos(s.i)}
        {@const y=93+12*s.y+1.6*motion*Math.sin(s.i)}
        {@const rank=s.stage===9?({'paste':.02,'ginger':.55,'chili':.23,'garlic':.78}[s.kind as 'paste'|'ginger'|'chili'|'garlic']??0)+s.order*.17:s.order}
        <g transform={t===1?`translate(${x} ${y})`:feedPose(t,142,58,43,s.x,s.y,rank,x,y)}><g transform="rotate({s.angle*.57+10*motion}) scale(.96 .90)" opacity={s.kind==='paste'||s.kind==='ginger'?1-.88*c:1}>{@render food(s.kind,s.i,c)}</g></g>
      {/if}
    {/each}
  {/if}
  {#if step===11}
    <g opacity={1-.86*ease(saute,.10,.9)}>
      {#if p>=.33}{@render powder(part(p,.33,.51),149,93,'#916137')}{/if}
      {#if p>=.49}{@render powder(part(p,.49,.69),176,93,'#ae432a',true)}{/if}
    </g>
  {/if}
  {@render bubbles(p,160,93,76,11,.22*oil)}
  {@render stir(saute)}
  {#if step===9 && saute>0}<g opacity={ease(saute,0,.15)}>{@render clock(45,40,'1 min',saute)}</g>{/if}
{/snippet}
{#snippet yogurt()}
  {@const load=part(p,.29,.62)}
  {@const white=ease(load,.24,.68)}
  {@const blend=ease(p,.61,.92)}
  {@const turn=part(p,.53,.97)}
  {@const motion=Math.sin(4*Math.PI*turn)}
  {@render pan('#ba7a43')}
  {#each aromatics as s (s.key)}
    {#if s.kind!=='paste' && s.kind!=='ginger'}<g transform="translate({160+78*s.x+4*motion*Math.cos(s.i)} {93+12*s.y+motion*Math.sin(s.i)}) rotate({s.angle*.57}) scale(.96 .90)" opacity={1-.45*blend}>{@render food(s.kind,s.i,1)}</g>{/if}
  {/each}
  <ellipse cx="160" cy="93" rx="91" ry="15.8" fill={base(0,0)} stroke="none" opacity={.60*blend}/>
  {#if p>.27 && load<1}<g transform={tipPose(load,158,59,38,71)} opacity={ease(p,.27,.31)*(1-ease(load,.82,1))}>{@render bowl()}<ellipse rx={63*(1-white)} ry={13*(1-white)} fill="#fff7de" stroke="none"/></g>{/if}
  {#if load>.24 && load<.74}<path d="M158 59Q161 68 152 92" stroke="#fff5de" stroke-width={7*(ease(load,.24,.32)-ease(load,.63,.74))} fill="none"/>{/if}
  <g opacity={1-blend} transform="translate(152 93) scale({white})"><path d="M-30 2q-3 -5 7 -6q9 -8 19 -3q13 -4 22 1q15 0 10 7q-9 5 -19 3q-12 5 -23 1q-12 2 -16 -3Z" fill="#fff5d9" stroke="#d5ba95" stroke-width="1.1"/></g>
  <path d="M101 93c22 -11 91 -12 96 -1s-77 12 -72 2s50 -8 54 -4" stroke="#fff1cd" fill="none" stroke-width={1+4*(1-blend)} opacity={white*(1-blend)*ease(turn,0,.20)}/>
  {@render stir(turn)}
{/snippet}
{#snippet lamb()}
  {@const load=part(p,.23,.53)}
  {@const season=part(p,.49,.68)}
  {@const liquid=part(p,.60,.83)}
  {@const turn=part(p,.76,.98)}
  {#if p<.23}{@render sauce(0,0)}{:else}{@render lambPan(ease(liquid,.22,.79),0,load,Math.sin(turn*4*Math.PI))}{/if}
  {#if p>.49 && season<1}{@render salt(145,48,season)}{/if}
  {#if season>0}{#each crystals as s (s.i)}
    {@const f=part(season,.18+.024*s.i,.43+.024*s.i)}
    {#if f>0}<circle cx={mix(145+2*s.x,155+48*s.x,f)} cy={mix(50,93+10*s.y,f*f)} r="1.3" fill="#fff2cd" stroke="none" opacity={1-ease(p,.66,.85)}/>{/if}
  {/each}{/if}
  {#if p>.59 && liquid<1}<g opacity={ease(p,.59,.614)*(1-ease(liquid,.84,1))}>{@render cupPour(liquid,175,55,171,94,'#afd4d1',.50,.75)}</g>{/if}
  {@render stir(turn)}
{/snippet}

<g transform="translate({160-101*off} {156+3*off}) scale({1-.31*off})">{@render burner(0,0,heat)}</g>
<g transform={body}>
  {#if step<=11}{@render early()}
  {:else if step===12}{@render yogurt()}
  {:else if step===13}{@render lamb()}
  {:else if step===14}
    {@const lid=ease(p,.09,.38)}
    {@const braise=ease(p,.37,.96)}
    {@render lambPan(1-.24*braise,braise)}{@render bubbles(p,160,94,83,13,.4*(1-lid))}{@render cover(lid,-1)}
    <g transform="translate({mix(158,237,lid)} {mix(76,85,lid)}) scale(.74)">{@render steam(p,.48)}</g>
  {:else if step===15}
    {@const lid=1-ease(p,.01,.24)}
    {@const dry=ease(p,.26,.92)}
    {@render lambPan(.76*(1-dry),1)}{@render bubbles(p,160,93,80,13,.5*(1-lid)*(1-.9*dry))}
    <g transform="translate(160 79)">{@render steam(p,(1-lid)*(.8-.42*dry))}</g>{@render cover(lid,-1)}
  {:else if step===16}
    {@render lambPan(0,1)}
    {#if p<.58}<g transform="translate(-5 -38)">{@render thermometer(.66+.26*(ease(p,.02,.21)-ease(p,.48,.58)),'63°C')}</g>{/if}
    <g transform="translate(153 76)">{@render steam(p,.45-.25*off)}</g>
  {/if}
</g>
{#if step===14 && p>.31}<g opacity={ease(p,.31,.41)}>{@render clock(45,40,'1 h',part(p,.39,.96))}</g>{/if}
{#if step===16 && p>.75}<g opacity={ease(p,.75,.80)}>{@render clock(66,48,'3 min',part(p,.79,.98))}</g>{/if}
