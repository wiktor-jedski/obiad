<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, fat } from './CarbonaraFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { bacon } from './ChickenGratinFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { shower, towel } from './RatatouilleFood.svelte';
  import { colander, basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { mushroomFace } from './MushroomCroquetteFood.svelte';
  import { mix, part, ease } from './ZucchiniKitchen.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { sites, minutes } from './MejadraKitchen.svelte';
  import { season } from './LiegeoiseSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const rashers=[[100,103,-6],[169,105,4],[110,125,6],[181,128,-5]];
  const drained=[[205,131,-11],[251,138,-9],[213,150,-11],[256,155,-13]];
  const caps=[[-32,1,-17],[29,-1,13]];
  const slices=sites(10).sort((a,b)=>a.y-b.y);
  const stains=sites(11);
</script>

{#snippet button(clean:number)}
  <path d="M-7 -4q1 10 -3 19q-1 6 8 7q9 2 12 -3q-4 -9 -3 -20Z" fill="#f2e5ce" stroke="#9f8977"/>
  <path d="M-2 4l-2 11m6 -8 2 10" fill="none" stroke="#c6b09b" stroke-width="1.5"/>
  <path d="M-26 -5Q-25 -22 -12 -28q14 -8 26 0q11 6 14 20q2 7 -13 9q-25 5 -40 -3Z" fill="#d5b591" stroke="#92765e"/>
  <path d="M-25 -5q17 7 52 -2q-2 9 -21 9q-24 2 -31 -7Z" fill="#a4836b" stroke="#90715c" stroke-width="1.2"/>
  <path d="M-19 -13q5 -10 14 -12" fill="none" stroke="#f3dec2" stroke-width="2.8"/>
  <g opacity={1-clean} stroke="none" fill="#826b4b"><path d="m-11 -15 4 -2 2 2 -3 2Z m18 -8 3 1 -1 2 -3 0Z m10 11 3 1 -1 2 -2 -.4Z"/><circle cx="-17" cy="-7" r="1.5"/></g>
  <path d="m-16 -12 2 -3m18 -7 2 -.6" fill="none" stroke="#e9f1e4" stroke-width="2" opacity={clean}/>
{/snippet}

{#if step===10}
  {@const frame=ease(p,0,.19)}
  {@const sc=mix(1,.66,frame)}
  {@const cx=mix(146,88,frame)}
  {@const cy=mix(120,115,frame)}
  {@const t=4*part(p,.19,.94)}
  {@const n=Math.min(3,Math.floor(t))}
  {@const phase=t-n}
  {@const sx=(i:number)=>cx+(rashers[i][0]-146)*sc}
  {@const sy=(i:number)=>cy+(rashers[i][1]-120)*sc}
  {@const fx=(i:number,f:number)=>mix(sx(i),drained[i][0],f)}
  {@const fy=(i:number,f:number)=>mix(sy(i),drained[i][1],f)-39*Math.sin(Math.PI*f)}
  <g transform="translate({cx} {cy}) scale({sc}) translate(-146 -120)">{@render burner(146,169,.77*(1-frame))}<Skillet/>{@render fat(1,1)}</g>
  <g transform="translate({mix(269,230,frame)} {mix(151,145,frame)}) scale({mix(.51,.91,frame)} {mix(.51,1.3,frame)})">{@render plate()}</g>
  <g transform="translate(230 {145-124*(1-frame)}) scale(.97 .92) rotate(-5)" opacity={frame}>
    <g transform="translate(1 3) rotate(4)">{@render towel(0)}</g>{@render towel(0)}
    <path d="M-47 -14l7 23m78 -21 10 20 M-34 -15l68 4" fill="none" stroke="#d5cebb" stroke-width="1.4" stroke-dasharray="1 3"/>
  </g>
  {#each rashers as s,i (s)}
    {@const carry=ease(t,i+.23,i+.7)}
    {@const absorbed=ease(t,i+.71,i+1.04)}
    {#if absorbed>0}<ellipse cx={drained[i][0]} cy={drained[i][1]+1} rx={23*absorbed} ry={5.8*absorbed} transform="rotate(-10 {drained[i][0]} {drained[i][1]})" fill="#d6c399" stroke="none"/>{/if}
    <g transform="translate({fx(i,carry)} {fy(i,carry)}) rotate({mix(s[2],drained[i][2],carry)}) scale({mix(sc,.77,carry)})">{@render bacon(1)}</g>
  {/each}
  {#if frame>0 && p<.985}
    {@const carry=ease(phase,.23,.7)}
    {@const back=n<3?ease(phase,.74,1):0}
    {@const next=Math.min(3,n+1)}
    {@const leave=ease(p,.926,.985)}
    <g transform="translate({mix(fx(n,carry),sx(next),back)+32*leave} {mix(fy(n,carry),sy(next),back)-24*Math.sin(back*Math.PI)-16*(1-ease(phase,.02,.22))*(1-back)-44*leave}) scale(.78)" opacity={frame*(1-leave)}>{@render tongs(1-ease(phase,.08,.23)+ease(phase,.70,.81))}</g>
  {/if}
{:else if step===11}
  {@const travel=ease(p,.15,.76)}
  {@const cx=194-63*travel}
  {@const flow=ease(p,.045,.15)-ease(p,.79,.91)}
  {@render basin()}
  <path d="M56 137V57Q56 28 82 28H126V37H84Q66 37 66 58V137Z" fill="#a8b9b8" stroke="#596e70"/>
  <path d="M60 86V58Q60 34 79 33" fill="none" stroke="#e1e9de" stroke-width="2.4"/>
  <path d="M53 138l1-5h14l2 5Z" fill="#90a5a4" stroke="#596e70"/>
  <g transform="translate({cx} 124) scale(1.02 .81)">{@render colander()}</g>
  {#each caps as c,i (c)}
    {@const clean=ease(p,.12+.42*i,.38+.42*i)}
    <g transform="translate({cx+c[0]} {114+c[1]}) rotate({c[2]+9*Math.sin(clean*Math.PI)}) scale(.98 .86)">{@render button(clean)}</g>
  {/each}
  {@render shower(164,39,48,flow)}
  {#each [-27,-8,12,29] as d,i (d)}
    {@const drop=(p*6+i*.24)%1}
    <path d="M{cx+d} {151+13*drop}q0 3 -1 5" fill="none" stroke="#9bc9ce" stroke-width="2.2" opacity={flow*(1-drop*.7)}/>
  {/each}
{:else if step===13}
  {@const tilt=ease(p,.02,.15)}
  {@const clear=ease(p,.30,.42)}
  {@const lipX=139-190*clear}
  {@const lipY=64-32*clear}
  {@const rad=tilt*29*Math.PI/180}
  {@const stir=part(p,.32,.77)}
  {@const angle=stir*2*Math.PI}
  {@const gold=ease(p,.37,.79)}
  {@render burner(146,169,.69)}<Skillet/>{@render fat(1-.48*gold,1)}
  {#if clear<1}<g transform="translate({lipX} {lipY}) rotate({tilt*29}) scale(.66 .67) translate(-78 0)">{@render plate()}</g>{/if}
  {#each slices as s (s.i)}
    {@const at=.103+.012*s.i}
    {@const slide=1-ease(p,at-.075,at)}
    {@const fall=part(p,at,at+.108)}
    {@const dx=(-50+31*s.x)*slide}
    {@const dy=7*s.y*slide}
    {@const tx=146+73*(s.x*Math.cos(angle)-s.y*Math.sin(angle))}
    {@const ty=119+19*(s.y*Math.cos(angle)+s.x*Math.sin(angle))}
    <g transform="translate({mix(lipX+dx*Math.cos(rad)-dy*Math.sin(rad),tx,fall)} {mix(lipY+dx*Math.sin(rad)+dy*Math.cos(rad),ty,fall*fall)}) rotate({s.angle+tilt*29*(1-fall)+34*Math.sin(angle)}) scale({mix(.67,1.26-.16*gold,fall)} {mix(.64,1-.16*gold,fall)})">{@render mushroomFace(gold)}</g>
  {/each}
  {#if stir>0 && stir<1}
    {@const dip=ease(stir,0,.12)-ease(stir,.85,1)}
    <g opacity={dip}><WoodenSpoon x={146+53*Math.cos(angle)} y={117+13*Math.sin(angle)-27*(1-dip)} angle={15+25*Math.sin(angle)}/></g>
  {/if}
  {#if p>.31}<g opacity={ease(p,.31,.51)*.65}>{@render steam(133,94,p)}</g><g opacity={ease(p,.32,.47)-ease(p,.74,.85)}>{@render minutes(5,230,56)}</g>{/if}
  {@render season(part(p,.73,.886),142,119)}{@render season(part(p,.836,.987),160,118,true)}
  {#each stains as s (s.i)}<circle cx={155+s.x*47} cy={118+s.y*14} r=".95" fill="#4c4031" stroke="none" opacity={ease(p,.866+s.i*.004,.916+s.i*.004)}/>{/each}
{/if}
