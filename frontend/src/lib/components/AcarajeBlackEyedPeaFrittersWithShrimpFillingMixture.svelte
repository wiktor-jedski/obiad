<svelte:options namespace="svg" />
<script lang="ts">
  import Processor from './FlamicheDough.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon, bowl, sieve, board, mix, part, ease } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { halfMoon } from './ThaiRiceNoodleSaladFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { tap } from './KoshariFood.svelte';
  import { onionBit } from './RadishPieFood.svelte';
  import { spatula } from './FettucineAlfredoFood.svelte';
  import { powderSpoon } from './FlamicheFood.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { pea, pod, puree, fritter } from './AcarajeBlackEyedPeaFrittersWithShrimpFillingFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const legumes=sites(35), small=sites(12), onion=sites(19);
  const blendPeas=[...legumes.map(b=>({...b,kind:0,key:'b'+b.i})),{i:0,x:-.64,y:-.39,angle:-24,kind:1,key:'garlic'}, {i:1,x:.47,y:-.44,angle:14,kind:2,key:'pepper'}];
  const blendSpices=[[0,8,-.52,-.30],[1,8,.35,.40],[2,8,.53,-.42],[3,2,-.33,.58],[4,9,-.08,-.32]].flatMap(([kind,n,x,y])=>sites(n).map(b=>({...b,kind,key:`${kind}-${b.i}`,x:x+.27*b.x,y:y+.36*b.y})));
  const portions=Array.from({length:16},(_,i)=>({i,x:130+40*(i%4)+Math.floor(i/4)*1.6,y:90+21.5*Math.floor(i/4)}));
  const at=(i:number)=>i===0?0:.24+(i-1)*.049;
  const rollTime=(i:number,p:number)=>part(p,at(i)+.004,at(i)+(i===0?.232:.049));
</script>

{#snippet processorDefs()}
  <defs>
    <clipPath id="{id}-machine"><rect x="90" y="72" width="155" height="106"/></clipPath>
    <clipPath id="{id}-lid"><path d="M-59 -43q0 -3 5 -3h32l4 -19h-1v-4h31v4h-2l3 19h41q5 0 5 5v2q0 4 -5 4H-54q-6 0 -6 -5Z"/></clipPath>
    <clipPath id="{id}-jug"><path d="M-59 -40q3 -10 59 -10q47 0 57 7v9q25 -3 20 24q-2 17 -24 16l-1 13q-43 13 -101 -1Z"/></clipPath>
  </defs>
{/snippet}
{#snippet process(bean:boolean)}
  {@const load=part(p,.015,.44)}
  {@const close=ease(p,.405,.53)-ease(p,.89,.985)}
  {@const fine=ease(p,.535,.89)}
  {@const spin=Math.sin(6*Math.PI*fine)}
  {@const batch=bean?blendPeas:blendSpices}
  {@render processorDefs()}
  <g transform="translate({21+1.25*spin} 3)" clip-path="url(#{id}-machine)"><Processor step={1} progress={0}/></g>
  {#if load<1}<g transform={tipPose(load,151,66,59,67)}>{@render plate()}</g>{/if}
  {#if fine>0}<g transform="translate({182+spin} 132) scale({.37+.57*fine} {.48+.64*fine})" opacity={Math.min(1,fine*2.7)}>{@render puree(bean)}</g>{/if}
  {#if fine<1}{#each batch as b,i (b.key)}
    <g transform="{feedPose(load,151,66,59,b.x,b.y,i/(batch.length-1),182+b.x*40,129+b.y*9)} translate({spin*(3+3*b.y)} {spin*2*b.x}) rotate({b.angle+25*spin}) scale({1-.8*fine})" opacity={1-fine}>
      {#if bean}
        {#if b.kind===0}<g transform="scale(.72)">{@render pea()}</g>{:else if b.kind===1}<g transform="scale(.62)">{@render garlic()}</g>{:else}<g transform="scale(.44 .67)">{@render pod(true)}</g>{/if}
      {:else if b.kind===0}<g transform="scale(.80 .85)">{@render halfMoon()}</g>
      {:else if b.kind===1}<path d="m-4 -1 3 -3 5 1 .8 4 -4 1.5 -4 -1Z" fill="#dec28c" stroke="#ad895b" stroke-width=".9"/>
      {:else if b.kind===2}<path d="m-5 -2 6 -1.5 4 2.4 -1 3 -5 -1 -4 1Z" fill="#d16141" stroke="#a14630" stroke-width=".9"/>
      {:else if b.kind===3}<g transform="scale(.55)">{@render garlic()}</g>
      {:else}<circle r="1.3" fill="#fffaeb" stroke="#c5bfaa" stroke-width=".55"/>{/if}
    </g>
  {/each}{/if}
  <circle cx={217+spin} cy="163" r="6" fill="#e2a947" stroke="none" opacity={Math.abs(spin)}/>
  {#if close>0}<g transform="translate({182+spin+64*(1-close)} {125-45*(1-close)}) rotate({14*(1-close)})" opacity={Math.min(1,close*4)} clip-path="url(#{id}-lid)"><g transform="translate(-161 -122)"><Processor step={2} progress={1}/></g></g>{/if}
{/snippet}
{#snippet rinse()}
  {@const flow=ease(p,.56,.63)-ease(p,.88,.94)}
  {@const shake=flow*Math.sin(p*32)}
  <path d="M29 151L51 139H268L289 151Q279 181 254 183H65Q39 181 29 151Z" fill="#c6d6d3" stroke="#849b9b"/>
  <path d="M43 154Q62 173 81 173H245Q264 173 274 154Z" fill="#9cadaa" stroke="#aec1be"/>
  <ellipse cx="170" cy="171" rx="17" ry="4" fill="#6b817f" stroke="#d5ded2"/>
  {@render tap(154,39,72,flow)}
  <g transform="translate({160+6*shake} 120)">{@render sieve()}</g>
  {#each [0,1] as h (h)}
    {@const t=part(p,.012+.27*h,.27+.27*h)}
    {@const tilt=ease(t,.06,.24)}
    {@const away=ease(t,.79,1)}
    {@const lx=h?213:112}
    {@const sign=h?-1:1}
    {#if away<1}<g transform="translate({lx-sign*54*away} {57-30*away}) scale({sign} 1) rotate({110*tilt}) translate(-19 0)" opacity={1-away}>
      {@render openedCan('bean',1-ease(t,.24,.77))}
      <rect x="-12" y="14" width="24" height="16" rx="6" fill="#e4be9e" stroke="none"/><g transform="translate(0 22) scale(1.38)">{@render pea()}</g>
    </g>{/if}
    {@const brine=ease(t,.21,.33)-ease(t,.73,.81)}
    {#if brine>0}<path d="M{lx} 57Q{lx+sign*7} 69 {lx+sign*16} 119" fill="none" stroke="#c4b381" stroke-width={5.5*brine}/>{/if}
    {#each legumes as b (b.i)}
      {@const fall=part(t,.23+.39*b.i/35,.39+.39*b.i/35)}
      {#if fall>0}<g transform="translate({mix(lx,160+49*b.x+6*shake,fall)} {mix(57,117+8.7*b.y-2.2*h,fall*fall)}) rotate({b.angle+16*h}) scale(.61)">{@render pea()}</g>{/if}
    {/each}
  {/each}
  {#each small as b (b.i)}
    {@const wet=(ease(p,.08,.14)-ease(p,.52,.56))*.62+flow}
    {@const d=(p*8+b.i*.28)%1}
    <path d="M{159+6*shake+30*b.x} {152+14*d}l.4 4" fill="none" stroke={flow>0?'#99cdd4':'#c3b38a'} stroke-width="1.9" opacity={wet*Math.sin(Math.PI*d)}/>
  {/each}
{/snippet}
{#snippet mixBatter()}
  {@const tip=ease(p,.01,.095)}
  {@const dump=ease(p,.10,.29)}
  {@const out=ease(p,.29,.37)}
  {@const lipX=139-140*out}
  {@const lipY=76-40*out}
  {@const dice=part(p,.31,.52)}
  {@const fold=ease(p,.748,.964)}
  {@render processorDefs()}
  <g transform="translate(166 137) scale(1.16 .92)">{@render bowl()}</g>
  {#if dump>0}<g transform="translate(166 136) scale({1.34*Math.sqrt(dump)} {1.26*Math.sqrt(dump)})">{@render puree(true,fold)}</g>{/if}
  {#if out<1}<g transform="translate({lipX} {lipY}) rotate({12+72*tip}) scale(.67) translate(-55 40)" opacity={1-out}>
    <g clip-path="url(#{id}-jug)"><g transform="translate(-161 -122)"><Processor step={1} progress={0}/></g></g>
    {#if dump<1}<g transform="translate({25*dump} {8-35*dump}) scale({.95*(1-dump)} {1-dump})">{@render puree(true)}</g>{/if}
  </g>{/if}
  {#if p<.333}<g transform="translate({lipX} {lipY}) rotate({12+72*tip}) scale(.62) translate(-55 40)" opacity={1-ease(p,.29,.333)}>{@render spatula(-16+69*dump,7-43*dump,22)}</g>{/if}
  {#each small as b (b.i)}
    {@const drop=part(p,.086+.012*b.i,.147+.012*b.i)}
    {#if drop>0 && drop<1}<g transform="translate({mix(139,160+13*b.x,drop)} {76+57*drop*drop}) scale(.18 .30)">{@render puree(true)}</g>{/if}
  {/each}
  {#if p>=.30 && dice<1}<g transform={tipPose(dice,151,77,43,67)} opacity={ease(p,.30,.32)}>{@render plate()}</g>{/if}
  {#if p>=.30 && fold<1}{#each onion as b (b.i)}<g transform="{feedPose(dice,151,77,43,b.x,b.y,b.i/18,142+24*b.x,135+6*b.y)} translate({33*fold} {3*Math.sin(fold*7)}) rotate({b.angle}) scale(.96)" opacity={ease(p,.30,.32)*(1-fold)}>{@render onionBit()}</g>{/each}{/if}
  {#each ['#f7edd1','#f7edd1','#eee9db','#c85a38','#fff6dc'] as color,j (j)}
    {@const t=part(p,.495+.049*j,.569+.049*j)}
    {@const x=150+j*9}
    {#if t>0 && t<1}<g transform="translate({x} 131) scale({j<2?1.13:.77}) translate({-x} -131)">{@render powderSpoon(t,x,131,color)}</g>{/if}
    {#if t>.25 && fold<1}<ellipse cx={x+8*fold} cy={131+(j%2)*4} rx={(j<2?11:5)*ease(t,.25,.89)} ry={(j<2?4:2.6)*ease(t,.25,.89)} fill={color} stroke="none" opacity={1-fold}/>{/if}
  {/each}
  {#if p>.739 && p<.99}{@const reach=ease(p,.74,.775)-ease(p,.95,.99)}<g opacity={Math.min(1,reach*4)}><WoodenSpoon x={166+47*Math.sin(fold*12)} y={134+7*Math.cos(fold*12)-38*(1-reach)} angle={22+16*Math.sin(fold*12)}/></g>{/if}
{/snippet}
{#snippet roll()}
  {@const done=portions.reduce((n,b)=>n+ease(rollTime(b.i,p),.05,.23),0)}
  {@render board()}
  <g transform="translate(60 114) scale(.67 .78)">{@render bowl()}{#if done<16}<g transform="scale({1.10*Math.sqrt(1-done/16)} {1.38*Math.sqrt(1-done/16)})">{@render puree(true,1)}</g>{/if}</g>
  {#each portions as b (b.i)}
    {@const f=rollTime(b.i,p)}
    {@const pick=ease(f,.06,.20)}
    {@const move=ease(f,.20,.53)}
    {@const roll=ease(f,.54,.91)}
    {@const x=mix(64,b.x-17,move)+17*roll}
    {@const y=mix(110,b.y,move)-29*Math.sin(Math.PI*move)-2*Math.abs(Math.sin(roll*Math.PI*2))}
    {#if f>0 && f<.67}<g transform="translate({x-24*ease(f,.53,.67)} {y+3-13*(1-pick)-16*ease(f,.53,.67)}) scale(-.65 .69)" opacity={ease(f,0,.06)-ease(f,.53,.67)}>{@render spoon()}</g>{/if}
    {#if pick>0}<g transform="translate({x} {y}) rotate({roll*280+b.i*19}) scale({.59*pick})">{@render fritter(0,b.i,roll)}</g>{/if}
  {/each}
{/snippet}
{#if step===5 || step===11}{@render process(step===11)}{:else if step===10}{@render rinse()}{:else if step===13}{@render mixBatter()}{:else if step===14}{@render roll()}{/if}
