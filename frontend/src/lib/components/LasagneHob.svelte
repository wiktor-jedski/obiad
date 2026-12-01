<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { bowl, spoon, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { oilBottle, thermometer } from './ChickenCouscousTools.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { tap } from './KoshariFood.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { mince } from './CabbageRollFood.svelte';
  import { paste, bubbles, stream } from './OssobucoFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { baconBit, aromatic, red } from './LasagneFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bacon=sites(18), mirepoix=sites(42), garlic=sites(13), beef=sites(64), tomatoes=sites(30);
  const clumps=[[110,117],[158,108],[180,124],[131,131]];
  const oil=$derived(step===3?ease(p,.096,.43):1);
  const softened=$derived(step===6?ease(p,.37,.91):Number(step>6));
  const stir=$derived(step===6||step===7?part(p,.40,.91):step===9?part(p,.33,.89):step===12?part(p,.65,.95):0);
  const spin=$derived(stir*Math.PI*4);
  const addBeef=$derived(step===8?part(p,0,.32):1);
  const breaking=$derived(step===8?4*part(p,.34,.92):4);
  const twoCans=$derived(step===10?2*part(p,.035,.94):step>10?2:0);
  const rinse=$derived(step===11?2*part(p,.055,.94):step>11?2:0);
  const coat=$derived(step===9?ease(stir,0,.94):Number(step>9));
  const liquid=$derived((ease(twoCans,.29,.80)+ease(twoCans,1.29,1.80))*.5);
  const water=$derived((ease(rinse,.71,.89)+ease(rinse,1.71,1.89))*.5);
  const reduce=$derived(step===13?ease(p,.08,.67):0);
  const small=$derived(step===11?ease(p,0,.09)-ease(p,.94,1):0);
  const pos=(x:number,y:number)=>[146+74*(x*Math.cos(spin)-y*Math.sin(spin)),120+16*(x*Math.sin(spin)+y*Math.cos(spin))];
  const panAt=$derived(`translate(${mix(146,191,small)} ${mix(120,126,small)}) scale(${mix(1,.72,small)}) translate(-146 -120)`);
</script>

{#snippet transfer(t:number,kind:'bacon'|'veg'|'garlic')}
  {@const list=kind==='bacon'?bacon:kind==='veg'?mirepoix:garlic}
  {@const cx=kind==='garlic'?148:156}
  {@const r=kind==='garlic'?29:43}
  {#if t<1}<g transform={tipPose(Math.min(t,.86),cx,70,r,71)} opacity={1-ease(t,.80,1)}>{@render bowl()}</g>{/if}
  {#each list as s (s.i)}
    {@const xy=pos(kind==='garlic'?-s.y:s.x,kind==='garlic'?s.x:s.y)}
    <g transform={feedPose(t,cx,70,r,s.x,s.y,s.i/(list.length-1),xy[0],xy[1])}>
      <g transform="rotate({s.angle}) scale({kind==='bacon'?.96:kind==='veg'?.89:.96})">
        {#if kind==='bacon'}{@render baconBit(s.i,step===5?ease(p,.37,.89):1)}
        {:else}{@render aromatic(s.i,softened,kind==='garlic')}{/if}
      </g>
    </g>
  {/each}
{/snippet}

{#snippet meat()}
  {#if addBeef<1}<g transform={tipPose(Math.min(addBeef,.86),150,62,46,71)} opacity={1-ease(addBeef,.81,1)}>{@render bowl()}</g>{/if}
  {#each beef as s (s.i)}
    {@const g=s.i%4}
    {@const split=ease(breaking,g+.23,g+.77)}
    {@const xy=pos(-s.x,s.y)}
    {@const x=mix(clumps[g][0]+12*s.x,xy[0],split)}
    {@const y=mix(clumps[g][1]+6*s.y,xy[1],split)}
    {@const done=step===8?ease(p,.33+.052*g,.66+.067*g):1}
    <g transform={feedPose(addBeef,150,62,46,s.x,s.y,(g+s.i/64)/4,x,y)}>
      <g transform="rotate({s.angle*split}) scale({.88-.16*liquid} {.88-.29*liquid})">
        {@render mince(done)}
        {#if done<1}<path d="M-5 -2q2 -2 5 0t6 0 M-4 1q2 -1.5 4 0t4 .2" stroke="#f9b9af" fill="none" stroke-width="1.25" opacity={1-done}/>{/if}
        <path d="M-5 1q3 2 6 1q3 .5 6 -1q-2 4 -5 4q-5 1 -7 -1Z" fill="#99412d" stroke="none" opacity={.88*coat}/>
      </g>
    </g>
  {/each}
{/snippet}

{#snippet surface()}
  {@render burner(146,184,step===3?ease(p,.055,.555):step===13?.40:.72)}
  <g transform="translate(146 120) scale(1.40 1.13)">{@render saucepan(id,0,'')}</g>
  {#if oil>0}
    <g transform="translate(146 120) scale({Math.sqrt(oil)})">
      <path d="M-68 1Q-61 -8 -34 -8Q-12 -7 2 -10Q23 -14 48 -8Q71 -4 67 2Q63 10 36 8Q16 6 -4 10Q-36 15 -59 8Q-70 5 -68 1Z" fill="#d2ac53" fill-opacity=".51" stroke="#c4a259" stroke-width="1"/>
    </g>
  {/if}
  {#if liquid>0}<ellipse cx={mix(137,146,liquid)} cy="120" rx={(81+water)*Math.sqrt(liquid)} ry={(17+water-reduce)*Math.sqrt(liquid)} fill={`hsl(${12+2*water} 59% ${44+4*water-8*reduce}%)`} stroke="#a34b33" stroke-width="1.2"/>{/if}
  {#if step>=5}<g opacity={1-.43*liquid}>{@render transfer(step===5?part(p,0,.47):1,'bacon')}</g>{/if}
  {#if step>=6}<g opacity={1-.37*liquid}>{@render transfer(step===6?part(p,0,.48):1,'veg')}</g>{/if}
  {#if step>=7}<g opacity={1-.40*liquid}>{@render transfer(step===7?part(p,0,.43):1,'garlic')}</g>{/if}
  {#if step>=8}{@render meat()}{/if}
  {#if step>=10}
    {#each tomatoes as s (s.i)}
      {@const i=s.i%2}
      {@const start=i+.28+.38*(Math.floor(s.i/2)/14)}
      {@const drop=part(twoCans,start,start+.18)}
      {@const xy=pos(s.y,-s.x)}
      {#if drop>0}<g transform="translate({mix(i?170:128,xy[0],drop)} {mix(65,xy[1],drop*drop)}) rotate({s.angle}) scale({.72-.16*reduce} {.65-.23*reduce})">{@render chunk('tomato',s.i)}</g>{/if}
    {/each}
  {/if}
  {#if step>=11 && water>0}<g opacity={.75*water-.26*reduce} fill="none" stroke="#e49a68" stroke-width="1.65"><path d="M74 121q9 -5 16 -5m-5 11q9 3 19 3m83 -20q11 1 17 4m-54 21q12 1 20 -1"/></g>{/if}
{/snippet}

{#snippet breakingUp()}
  {@const group=Math.min(3,Math.floor(breaking))}
  {@const beat=breaking-group}
  {@const press=ease(beat,.035,.25)-ease(beat,.63,.84)}
  {@const cross=ease(beat,.77,1)}
  {@const next=clumps[Math.min(3,group+1)]}
  {@const reach=ease(p,.29,.34)-ease(p,.92,.99)}
  <g opacity={reach}><WoodenSpoon x={mix(clumps[group][0],next[0],cross)+8*press} y={mix(clumps[group][1],next[1],cross)-20*(1-press)-23*(1-reach)} angle={19+16*press}/></g>
{/snippet}

{#snippet tomatoCans()}
  {#each [0,1] as i (i)}
    {@const f=part(twoCans-i)}
    {@const carry=ease(f,.01,.23)}
    {@const tip=ease(f,.12,.28)-ease(f,.77,.94)}
    {@const away=ease(f,.82,1)}
    {@const x=mix(59+i*51,i?170:128,carry)+away*99}
    {@const y=mix(48,65,carry)-48*away}
    {@const flow=ease(f,.26,.33)-ease(f,.73,.81)}
    {#if flow>0}{@render stream(x,y,x,120,'#bc4a31',9,flow)}{/if}
    {#if f<1}<g transform="translate({x} {y}) rotate({116*tip}) scale(.89) translate(-19 0)" opacity={1-away}>{@render openedCan('tomato',1-ease(f,.28,.81))}</g>{/if}
  {/each}
{/snippet}

{#snippet rinsings()}
  {@const f=rinse-Math.min(1,Math.floor(rinse))}
  <g opacity={small}>{@render tap(77,28,21,ease(f,.10,.14)-ease(f,.30,.34))}</g>
  {#each [0,1] as i (i)}
    {@const t=part(rinse-i)}
    {@const load=ease(t,0,.10)}
    {@const filled=ease(t,.12,.31)}
    {@const spin=ease(t,.34,.53)*Math.PI*4}
    {@const lift=ease(t,.54,.69)}
    {@const pour=ease(t,.61,.72)-ease(t,.86,.97)}
    {@const empty=ease(t,.72,.90)}
    {@const dx=mix(mix(35+45*i,74,load)+6*Math.sin(spin),179,lift)}
    {@const dy=mix(mix(106,62,load)+2*(1-Math.cos(spin)),78,lift)}
    {@const lipX=dx+17.1}
    {#if t<1}<g opacity={small*(1-ease(t,.90,.995))}>
      {#if t>.70}{@render stream(lipX,dy,196,124,'#d9815b',5.7,ease(t,.70,.74)-ease(t,.86,.90))}{/if}
      <g transform="translate({lipX} {dy}) rotate({112*pour+8*Math.sin(spin)}) scale(.9) translate(-19 0)">
        {@render openedCan('tomato',.11*(1-empty))}
        <path d="M-14 -.8q4 2.7 8 1.2m11 -1 5 -1.1" stroke="#bf4c34" stroke-width="2.3" fill="none" opacity={1-ease(t,.36,.53)}/>
        <path d="M7 8q5 0 8 -2v25l-8 2Z" fill="#deebe7" stroke="#829998" stroke-width="1"/>
        {#if filled>0 && empty<1}
          {@const h=12*filled*(1-empty)}
          <path d="M8 {32-h}l6 -1.7v{h}l-6 1.7Z" fill={`hsl(${mix(190,17,ease(t,.32,.52))} 49% 69%)`} stroke="none"/>
          <ellipse rx="14" ry="2.8" fill={t>.42?'#cf916f':'#a7cdd0'} opacity={filled*(1-empty)*.93} stroke="none"/>
        {/if}
      </g>
    </g>{/if}
  {/each}
{/snippet}

{#snippet spoonDose(honey:boolean)}
  {@const begin=ease(p,.0,.13)}
  {@const tip=ease(p,.12,.22)-ease(p,.31,.40)}
  {@const land=ease(p,.19,.32)}
  {@const out=ease(p,.31,.40)}
  {@const x=150+33*(1-begin)+25*out}
  {@const y=65-14*(1-begin)-8*out}
  {#if out<1}<g transform="translate({x} {y}) rotate({-41*tip}) scale(.80)" opacity={1-out}>
    {@render spoon()}
    {#if honey}<ellipse rx={12*(1-land)} ry={5*(1-land)} transform="rotate(-20)" fill="#e6a739" stroke="#ba842e" stroke-width="1.1"/>
    {:else if land===0}<g transform="scale(.60)">{@render paste()}</g>{/if}
  </g>{/if}
  {#if honey}
    {#if p>.17 && p<.35}{@render stream(145,66,143,mix(66,120,ease(p,.17,.22)),'#e1a239',3.3,ease(p,.17,.22)-ease(p,.31,.35))}{/if}
    {#if p>.215}<path d="M132 118q6 -4 15 -2q12 3 4 6q-8 3 -18 -1" transform="translate(142 119) scale({ease(p,.215,.33)*(1-stir)}) translate(-142 -119)" fill="#d89a39" stroke="#edb858" stroke-width="1.4"/>{/if}
  {:else if land>0 && coat<1}<g transform="translate(148 {mix(66,119,land*land)}) scale({.55+coat} {.55-.24*coat})" opacity={1-coat}>{@render paste()}</g>{/if}
{/snippet}

<g transform={panAt}>{@render surface()}
  {#if step===3}
    <g transform="translate(-13 0)">{@render oilBottle(.32*part(p,0,.65))}</g>
    <g opacity={ease(p,.49,.93)} stroke="#f1dca4" fill="none" stroke-width="1.8"><path d="M86 120q9 -5 22 -5m48 11q12 0 21 -3m-46 -10 10 -.6"/></g>
  {:else if step===8}{@render breakingUp()}
  {:else if step===9 || step===12}{@render spoonDose(step===12)}{/if}
  {#if step===12 && p>.34}
    <g opacity={1-.72*stir}>{@render seasoning(part(p,.34,.54),'salt',134,117,43)}
    {#if p>.51}{@render seasoning(part(p,.51,.70),'pepper',161,122,40)}{/if}</g>
  {/if}
  {#if step===10}{@render tomatoCans()}{/if}
  {#if stir>0 && stir<1}
    {@const dip=ease(stir,0,.1)-ease(stir,.90,1)}
    <g opacity={Math.min(1,dip*3)}><WoodenSpoon x={146+51*Math.cos(spin)} y={120+12*Math.sin(spin)-24*(1-dip)} angle={23+11*Math.cos(spin)}/></g>
  {/if}
  {#if step===5 || step===13}{@render bubbles(p,146,120,72,16,step===13?.72:.49*ease(p,.36,.58))}{/if}
  {#if step>5}<g transform="translate(123 96)">{@render steam(p,step===13?.70:.28)}</g>{/if}
</g>
{#if step===11}{@render rinsings()}{/if}
{#if [6,7,8,9,13].includes(step)}
  {@render clock(271,161,step===6?'5 min':step===8?'~6 min':step===13?'20 min':'1 min',part(p,.29,step===13?.67:.93))}
{/if}
{#if step===13}
  <g transform="translate(0 -14)">{@render thermometer(.68+.32*part(p,.67,.95),'71°C')}</g>
{/if}
