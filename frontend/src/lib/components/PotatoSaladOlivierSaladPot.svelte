<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { bubbles, steam } from './PierogiFood.svelte';
  import { sites, pourWater } from './MejadraKitchen.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { vinegarFlask } from './SweetAndSourChickenFood.svelte';
  import { colander, basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { tubers, bite } from './PotatoSaladOlivierSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const peas=sites(35).sort((a,b)=>a.y-b.y);
  const grains=sites(17);
  const s=1.16, cx=165, cy=112;
  const px=(x:number)=>cx+s*x*51;
  const py=(y:number)=>cy+s*y*10.4;
  const load=$derived(part(p,.015,.52));
  const water=$derived(step===4?ease(p,.62,.9):1);
  const heat=$derived(ease(p,.02,.28));
  const medium=$derived(ease(p,.41,.58));
  const bubbling=$derived(heat*(1-.5*medium));
  const target=tubers.find(t=>t.kind==='potato' && t.x>.45)!;
  const sampled=$derived(step===6?ease(p,.78,.88)-ease(p,.92,.99):0);
</script>

{#snippet measure(t:number, vinegar:boolean)}
  {@const inPan=ease(t,.04,.31)}
  {@const tilt=ease(t,.31,.49)-ease(t,.73,.85)}
  {@const empty=ease(t,.40,.73)}
  {@const leave=ease(t,.81,1)}
  {@const x=mix(vinegar?249:73,162,inPan)+65*leave}
  {@const y=66-12*Math.sin(Math.PI*inPan)-8*leave}
  <g opacity={1-leave} transform="translate({x} {y}) rotate({-48*tilt}) scale(.83)">
    {@render spoon()}
    {#if empty<1}<g transform="scale({1-empty})">
      {#if vinegar}<ellipse rx="8" ry="3.3" fill="#edebc3" stroke="#b0b794" stroke-width="1"/>
      {:else}<path d="M-12 3q4 -5 7 -6q5 -7 10 -3l7 3q-9 10 -24 6Z" fill="#fff7de" stroke="#c6bda8" stroke-width="1.1"/>{/if}
    </g>{/if}
  </g>
  {#if vinegar}
    {@const head=part(t,.41,.53)}
    {@const tail=part(t,.65,.77)}
    {#if head>tail}<path d="M157 76q-7 11 -7 34" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke="#eae6b4" stroke-width="3.7"/>{/if}
    {#if head===1 && tail<1}<ellipse cx="150" cy="110" rx={3+7*tail} ry={1+1.5*tail} stroke="#eef3d8" fill="none"/>{/if}
  {:else}
    {#each grains as g (g.i)}
      {@const fall=part(t,.41+.28*g.i/17,.55+.28*g.i/17)}
      {#if fall>0 && fall<1}<circle cx={157+6*g.x*fall} cy={76+35*fall*fall+3*g.y} r="1.55" fill="#fff7e2" stroke="#c7bca4" stroke-width=".45"/>{/if}
    {/each}
  {/if}
{/snippet}

{#snippet pot()}
  {@const test=ease(p,.66,.78)-ease(p,.92,1)}
  <g transform="translate({cx} {cy}) scale({s}) translate(-160 -112)">
    {@render burner(160,170,step===6?heat*(.93-.45*medium):0)}<SoupVessel fill="#9b8876"/>
    {#if water>0}<ellipse cx="160" cy={112+3*(1-water)} rx={61*Math.sqrt(water)} ry={15*Math.sqrt(water)} fill="#9dbfc0" stroke="none"/>{/if}
  </g>
  {#if step===4 && load<1}<g transform={tipPose(load,133,66,47,71)}>{@render bowl()}</g>{/if}
  {#each tubers as v (v.i)}
    {@const pick=v.i===target.i?sampled:0}
    {@const tx=px(v.x)}
    {@const ty=py(v.y)-(step===6?Math.sin(31*p+v.i)*bubbling:0)-19*pick}
    <g transform={step===4?feedPose(load,133,66,47,v.x,v.y,v.i/27,tx,ty):`translate(${tx} ${ty})`}>
      <g transform="rotate({v.angle*.32}) scale({.99+.08*pick})">{@render bite(v.kind,v.i)}</g>
    </g>
  {/each}
  <g transform="translate({cx} {cy}) scale({s}) translate(-160 -112)" opacity={water}>
    <ellipse cx="160" cy="112" rx={61*Math.sqrt(water)} ry={15.3*Math.sqrt(water)} fill="#b2d8d9" opacity=".4" stroke="none"/>
    <path d="M106 113q6 4 14 4 m42 7q12 0 23 -3 m10 -17q7 1 11 4" fill="none" stroke="#e1eeea" stroke-width="1.7"/>
    {#if step===6}{@render bubbles(p,bubbling)}<g transform="translate(153 95)">{@render steam(p,bubbling)}</g>{/if}
  </g>
  {#if step===4 && p>.51}{@render pourWater(part(p,.51,.955),cx+12,cy)}
  {:else if step===5}
    <g transform="translate(260 92) scale(.83)">{@render vinegarFlask()}</g>
    {#if p<=.49}{@render measure(part(p,.015,.49),false)}{:else}{@render measure(part(p,.49,.97),true)}{/if}
  {:else if step===6}
    <g opacity={ease(p,.32,.49)}>{@render clock(70,54,'~15 min',part(p,.40,.85))}</g>
    {#if test>0}<g transform="translate({px(target.x)+24*(1-test)} {py(target.y)-37*(1-test)-19*sampled}) scale(.72)" opacity={Math.min(1,test*3)}>{@render fork()}</g>{/if}
  {/if}
{/snippet}

{#snippet drain(canned:boolean)}
  {@const setup=canned?1:ease(p,0,.20)}
  {@const t=part(p,canned?.015:.20,canned?.84:.77)}
  {@const flow=ease(t,.19,.32)-ease(t,.68,.85)}
  {@const rx=205}
  {@const ry=119}
  {@const rim=canned?23:48}
  {@const lipX=canned?140:143}
  {@const lipY=canned?64:76}
  {@const scale=mix(s,rim/61,setup)}
  {@const potX=mix(cx,lipX-rim,setup)}
  {@const potY=mix(cy,lipY,setup)}
  <g opacity={setup}>{@render basin()}<g transform="translate({rx} {ry})">{@render colander()}</g></g>
  {#if !canned && setup<1}<g opacity={1-setup} transform="translate({cx} {cy}) scale({s}) translate(-160 -112)">{@render burner(160,170,.45*(1-setup))}</g>{/if}
  {#if t<1}
    {#if canned}
      <g transform="translate({lipX-95*ease(t,.84,1)} {lipY-24*ease(t,.84,1)}) rotate({104*ease(t,.04,.30)}) translate({-rim} 0) scale({rim/19})" opacity={1-ease(t,.84,1)}>
        {@render openedCan('bean',0)}
        <path d="M-18 9q18 5 36 0v22q-18 6 -36 0Z" fill="#adc092" stroke="#738568" stroke-width=".9"/>
        <path d="M-12 24Q-5 10 12 16Q7 29 -12 24Z" fill="#5a844d" stroke="#4c7447" stroke-width=".9"/>
        {#each [-6,0,6] as x (x)}<g transform="translate({x} {20-x*.17}) scale(.65)">{@render bite('pea',x)}</g>{/each}
        <ellipse rx={16*(1-ease(t,.19,.72))} ry={3.5*(1-ease(t,.19,.72))} fill="#b9c9a6" stroke="none"/>
      </g>
    {:else}
      <g transform={setup===1?tipPose(t,lipX,lipY,rim,61)+' translate(-160 -112)':`translate(${potX} ${potY}) scale(${scale}) translate(-160 -112)`}>
        <SoupVessel fill="#8f8e7c"/>
        <ellipse cx={160+60*ease(t,.2,.77)} cy="112" rx={61*(1-ease(t,.2,.77))} ry={15*(1-ease(t,.2,.77))} fill="#adcacc" stroke="none"/>
      </g>
    {/if}
  {/if}
  {@render stream(lipX,lipY,rx-23,ry,canned?'#c3cea9':'#a2cacf',6.8,flow)}
  {#if canned}
    {#each peas as v (v.i)}
      {@const release=.24+v.i/34*.36}
      {@const slip=ease(t,release-.17,release)}
      {@const fall=part(t,release,release+.19)}
      {@const a=104*ease(t,.04,.30)*Math.PI/180}
      {@const dx=(-rim+v.x*rim*.76)*(1-slip)}
      {@const dy=v.y*rim*.19*(1-slip)}
      <g transform="translate({mix(lipX+dx*Math.cos(a)-dy*Math.sin(a),rx+v.x*49,fall)} {mix(lipY+dx*Math.sin(a)+dy*Math.cos(a),ry+v.y*9-3,fall*fall)}) scale({.58+.47*fall})">{@render bite('pea',v.i)}</g>
    {/each}
  {:else}
    {#each tubers as v (v.i)}
      <g transform={setup===1?feedPose(t,lipX,lipY,rim,v.x*51/(61*.76),v.y*10.4/(61*.22),v.i/27,rx+v.x*49,ry+v.y*9-4):`translate(${potX+scale*v.x*51} ${potY+scale*v.y*10.4})`}>
        <g transform="rotate({v.angle*.32}) scale({.99*scale/s+.35*ease(t,.29,.80)})">{@render bite(v.kind,v.i)}</g>
      </g>
    {/each}
    {#if t<.77}
      {@const waterLeft=1-ease(t,.20,.77)}
      <g transform={setup===1?tipPose(t,lipX,lipY,rim,61)+' translate(-160 -112)':`translate(${potX} ${potY}) scale(${scale}) translate(-160 -112)`}>
        <ellipse cx={220-60*waterLeft} cy="112" rx={61*waterLeft} ry={15.3*waterLeft} fill="#b2d8d9" opacity=".4" stroke="none"/>
      </g>
    {/if}
    <g transform="translate({mix(potX,rx,ease(t,.21,.76))} {mix(potY-14,ry-13,ease(t,.21,.76))})">{@render steam(p,.68*(1-ease(p,.78,.98)))}</g>
  {/if}
  {#each [-27,-14,0,14,24] as x,i (x)}
    {@const d=(p*7+i*.23)%1}
    <path d="M0 -3q-3 3 -.6 4.8q2.8 .8 .6 -4.8Z" transform="translate({rx+x} {148+17*d})" stroke="none" fill={canned?'#d0d5ae':'#c3e2e5'} opacity={flow*(1-d*.7)}/>
  {/each}
{/snippet}
{#if step===7 || step===12}{@render drain(step===12)}{:else}{@render pot()}{/if}
