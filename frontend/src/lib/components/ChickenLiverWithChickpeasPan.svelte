<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { pistoOil } from './PistoPan.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { oilBottle, thermometer, steam } from './ChickenCouscousTools.svelte';
  import { pea } from './ChickenCouscousFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { ease, mix, part, bowl, spoon, onionDie } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { liver, tomatoHalf } from './ChickenLiverWithChickpeasFood.svelte';

  let {step, progress: p}: {step: number; progress: number} = $props();
  type Food = {kind: 'onion'|'pea'|'tomato'|'liver'; i: number; x: number; y: number; angle: number; sx: number; sy: number};
  const onions: Food[] = sites(28).map(s=>({kind:'onion',i:s.i,x:146+79*s.x,y:120+22*s.y,angle:s.angle+26,sx:.71,sy:.59}));
  const meat: Food[] = [[97,123,-13,.54,.49],[145,106,12,.55,.49],[182,132,-9,.73,.68]].map(([x,y,angle,sx,sy],i)=>({kind:'liver',i,x,y,angle,sx,sy}));
  const peas: Food[] = [[75,111],[101,106],[134,97],[174,98],[194,106],[214,110],[224,121],[210,132],[194,143],[158,141],[141,139],[123,144],[106,137],[92,138],[75,127],[124,127],[132,117],[153,121],[178,115],[195,119],[112,117],[162,108]].map(([x,y],i)=>({kind:'pea',i,x,y,angle:i*41%112-56,sx:1,sy:.94}));
  const halves: Food[] = [[91,107],[116,100],[171,103],[207,107],[218,123],[202,136],[155,143],[132,133],[108,143],[71,120],[118,116],[151,119]].map(([x,y],i)=>({kind:'tomato',i,x,y,angle:i*41%112-56,sx:.55,sy:.47}));
  const additions = [...peas,...halves];
  const all = [...onions,...additions,...meat].sort((a,b)=>a.kind==='onion' && b.kind!=='onion' ? -1 : b.kind==='onion' && a.kind!=='onion' ? 1 : a.y-b.y);
  const spiceColors = ['#b77842','#fff2cc','#372d24'];
  const grains = sites(15);
  const swing = $derived(step===8 ? part(p,.36,.92) : step===9 ? part(p,.48,.92) : step===10 ? part(p,.36,.68) : 0);
  const onionSoft = $derived(step===8 ? ease(p,.37,.9) : 1);
  const plateTip = $derived(28*ease(p,.015,.15));
  const brown = $derived(step===9 ? .45*ease(p,.42,.94) : step===10 ? .45+.55*ease(p,.42,.83) : 1);
  const raisePan = $derived(step===11 ? ease(p,.59,.76) : 0);
  const tiltPan = $derived(step===11 ? ease(p,.72,.84) : 0);
  const retreat = $derived(step===11 ? ease(p,.978,1) : 0);
  const panX = $derived(146-80*raisePan);
  const panY = $derived(120-55*raisePan-5*retreat);
  const panScale = $derived(1-.42*raisePan);
  const panAngle = $derived(30*tiltPan);
  const theta = $derived(panAngle*Math.PI/180);
  const cos = $derived(Math.cos(theta));
  const sin = $derived(Math.sin(theta));
  const spiceTime = (j:number) => j===0 ? part(p,.095,.24) : j===1 ? part(p,.245,.405) : part(p,.41,.58);

  function pose(a: Food) {
    const push = Math.sin(Math.PI*swing)*Math.sin(11*swing+.6*a.i);
    let x = a.x+push*(a.kind==='liver'?6:4), y = a.y+2.6*push, angle=a.angle+7*push, sx=a.sx, sy=a.sy;
    if ((step===8 && a.kind==='onion') || (step===9 && a.kind==='liver')) {
      const meatPiece=a.kind==='liver';
      const startX=meatPiece ? (a.i-1)*33 : (a.x-146)*.43;
      const startY=meatPiece ? -3-Math.sin(a.i*2)*4 : (a.y-120)*.33-2;
      const at=.10+.14*(34-startX)/68;
      const roll=ease(p,at-.075,at), drop=part(p,at,at+.18);
      const dx=mix(startX,56,roll), dy=mix(startY,0,roll);
      const tilt=plateTip*Math.PI/180;
      x=mix(86+dx*Math.cos(tilt)-dy*Math.sin(tilt),x,drop);
      y=mix(63+dx*Math.sin(tilt)+dy*Math.cos(tilt),y,drop*drop);
      if (meatPiece) {
        angle=mix(-9+a.i*8+plateTip,angle,drop)+16*push;
        sx=mix(.40,sx*(1+.10*(1-brown/.45)),drop); sy=mix(.36,sy*(1-.09*(1-brown/.45)),drop);
      } else {
        angle+=plateTip*(1-drop)-26*(1-onionSoft);
        sx=mix(.89,sx,onionSoft); sy=mix(.9,sy,onionSoft);
      }
    }
    if (step===10 && (a.kind==='tomato'||a.kind==='pea')) {
      const side=a.kind==='pea'?1:-1;
      const order=(a.i*.618+(side>0?.19:.03))%1;
      const at=.10+.19*order;
      const roll=ease(p,at-.075,at), drop=part(p,at,at+.135);
      const tip=24*ease(p,.015,.15)*Math.PI/180;
      const dx=mix(side*19+15*Math.cos(a.i*2.4),47,roll);
      const dy=mix(-4+4*Math.sin(a.i*2.4),.2,roll);
      x=mix(85+dx*Math.cos(tip)-dy*Math.sin(tip),x,drop);
      y=mix(63+dx*Math.sin(tip)+dy*Math.cos(tip),y,drop*drop);
      angle+=40*Math.sin(drop*Math.PI); sx*=.8+.2*drop; sy*=.8+.2*drop;
    }
    if (raisePan>0) {
      // Slide each morsel down the tilted metal to the common lip before it lands.
      const order=part((223-a.x)/155)*.055+(a.i%4)*.009;
      const slide=ease(p,.75+order,.817+order), fall=part(p,.817+order,.895+order);
      const dx=mix(x-146,94,slide), dy=mix(y-120,0,slide);
      x=mix(panX+panScale*(dx*cos-dy*sin),168+.89*(a.x-146),fall);
      y=mix(panY+panScale*(dx*sin+dy*cos),140+.81*(a.y-120),fall*fall);
      angle+=panAngle*(1-fall); sx*=mix(panScale,.91,fall); sy*=mix(panScale,.88,fall);
    }
    return {x,y,angle,sx,sy};
  }
</script>

{#snippet measureOil()}
  {@const t = part(p,.03,.87)*3}
  {@const k = Math.min(2,Math.floor(t))}
  {@const f = t-k}
  {@const tip = ease(f,.48,.62)-ease(f,.77,.88)}
  {@const carry = ease(f,.33,.52)-ease(f,.82,1)}
  {@const fill = ease(f,.08,.30)-ease(f,.56,.77)}
  {@const stream = ease(f,.55,.62)-ease(f,.74,.80)}
  {@const x = 119+29*carry}
  {@const y = 84-6*carry}
  {@render burner(146,169,.8*ease(p,.03,.72))}<Skillet metalHandle />
  {@render pistoOil((k+ease(f,.61,.8))/3)}
  {#if p<.95}
    <g opacity={1-ease(p,.87,.95)}>
      {#if f<.4}<g transform="translate(119 83) scale(.66) translate(-159 -120)">{@render oilBottle(part(f,0,.39)*.30)}</g>{/if}
      <g transform="translate({x} {y}) rotate({42*tip}) scale(.79)">{@render spoon()}
        <ellipse cx={3*tip} cy="-1.6" rx={10.8*fill} ry={4.6*fill} transform="rotate(-20)" fill="#e4c15d" stroke="#b69643" stroke-width=".8"/>
      </g>
      {#if stream>0}<path d="M{x+7} {y+5} Q{x+11} 101 151 115" stroke="#e9c66c" fill="none" stroke-width={3.7*stream} />{/if}
    </g>
  {/if}
  <g stroke="#f6e5ad" stroke-width="1.2" opacity={.5*ease(p,.58,.91)} fill="none"><path d="M114 116 q7 -3 13 -2 M161 112 q7 -2 14 -.3 M148 120 l8 -.4" /></g>
{/snippet}

{#snippet spiceTools()}
  {#if p<.25}
    {@const scoop=ease(p,.01,.045)-ease(p,.05,.085)}
    {@const carry=ease(p,.045,.123)}
    {@const tip=ease(p,.122,.157)}
    {@const retreat=ease(p,.208,.25)}
    <g transform="translate({63-20*carry} 67) scale(.43 .49)" opacity={1-ease(carry,.5,1)}>
      {@render bowl()}<path d="M-59 0 Q-34 -12 -20 -10 Q-6 -19 11 -14 Q37 -9 58 -1 Q10 15 -59 0Z" fill="#a3653c" stroke="#875330" />
      <g transform="translate(12 20) rotate(-17)" stroke="#875235" stroke-width="1.5">
        <path d="M-36 -5 L8 -5 Q16 -5 16 1 Q15 6 8 6 L-36 6Z" fill="#bf8452"/><ellipse cx="-36" cy=".5" rx="4.7" ry="5.5" fill="#c9925f"/><path d="M-37 3 q-2 -4 1 -5 q2 0 1 3 M-29 -2 H8" fill="none"/>
      </g>
    </g>
    <g transform="translate({mix(62,142,carry)+24*retreat} {mix(48+17*scoop,58,carry)-17*retreat}) rotate({41*tip}) scale(.73)" opacity={1-retreat}>
      {@render spoon()}
      <g opacity={ease(p,.027,.059)-ease(p,.129,.19)}><path d="M-9 2 Q-10 -2 -5 -5 Q-1 -8 3 -6 Q7 -5 7 -3 Q4 1 -4 3Z" fill="#ab6940" stroke="#895334" stroke-width="1.2"/><path d="m-5 -2 2 -1 m3 -1 1 0" stroke="#da9f64" /></g>
    </g>
  {/if}
  {#each [1,2] as j (j)}
    {@const t=spiceTime(j)}
    {#if t>0 && t<1}<g opacity={ease(t,0,.12)-ease(t,.88,1)}>{@render shaker(124+48*t,j===2,t)}</g>{/if}
  {/each}
{/snippet}

{#snippet seasonGrains()}
  {#each spiceColors as color,j (color)}
    {@const t=spiceTime(j)}
    {#each grains as g (g.i)}
      {@const fall=part(t,(j===0?.21:.12)+g.i*.031,.48+g.i*.03)}
      {#if fall>0}
        {@const m=pose(meat[(g.i+j)%3])}
        {@const u=(g.x*24-3)*m.sx}
        {@const v=(-6+g.y*11)*m.sy}
        {@const a=m.angle*Math.PI/180}
        {@const startX=j===0?148:124+48*(.12+g.i*.031)+4*Math.sin(g.i*2)}
        <ellipse cx={mix(startX,m.x+u*Math.cos(a)-v*Math.sin(a),fall)} cy={mix(j===0?61:64,m.y+u*Math.sin(a)+v*Math.cos(a),fall*fall)} rx={(j===0?1.6:1.13)*(.67+.33*m.sx)} ry={j===0?.87:.74} fill={color} stroke="none" />
      {/if}
    {/each}
  {/each}
{/snippet}

{#if step===7}{@render measureOil()}
{:else if step>=8 && step<=11}
  {#if raisePan<1}<g opacity={1-raisePan}>{@render burner(146,169,(step===8?.8:.72)*(1-raisePan))}</g>{/if}
  {#if raisePan>0}<g opacity={raisePan} transform="translate(168 144) scale(1.13 1.24)">{@render plate()}</g>{/if}
  <g opacity={1-retreat} transform="translate({panX} {panY}) rotate({panAngle}) scale({panScale}) translate(-146 -120)">
    <Skillet metalHandle />
    <ellipse cx="146" cy="120" rx="90" ry="25" fill="#d5aa42" stroke="none" opacity={.15*(step===8?swing:1)} />
    {#if step===8 && swing<1}<g opacity={1-swing}>{@render pistoOil(1)}</g>{/if}
  </g>
  {#if (step===8 || step===9) && p<.48}
    {@const out=ease(p,.35,.48)}
    <g opacity={1-out} transform="translate({86-16*out} {63-12*out}) rotate({plateTip}) scale(.67)">{@render plate()}</g>
  {:else if step===10 && p<.48}
    {@const out=ease(p,.35,.48)}
    <g opacity={1-out} transform="translate({85-16*out} {63-12*out}) rotate({24*ease(p,.015,.15)}) scale(.67 .57)">{@render bowl()}</g>
  {/if}
  {#each all as item (item.kind+item.i)}
    {#if step>=10 || item.kind==='onion' || (step===9 && item.kind==='liver')}
      {@const v = pose(item)}
      <g transform="translate({v.x} {v.y}) rotate({v.angle}) scale({v.sx} {v.sy})">
        {#if item.kind==='onion'}<g opacity={1-.38*onionSoft}>{@render onionDie()}</g>
        {:else if item.kind==='liver'}{@render liver(brown)}
        {:else if item.kind==='pea'}{@render pea()}
        {:else}<g transform="scale({item.i%2?-1:1} {1-.12*(brown-.45)/.55})">{@render tomatoHalf()}</g>{/if}
      </g>
    {/if}
  {/each}
  {#if swing>0 && swing<1}
    {@const a=swing*Math.PI*3}
    <g opacity={ease(swing,0,.09)-ease(swing,.88,1)}><WoodenSpoon x={146+53*Math.sin(a)} y={117+13*Math.cos(a)-24*(1-ease(swing,0,.10))-28*ease(swing,.88,1)} angle={26+13*Math.sin(a)} /></g>
  {/if}
  {#if raisePan<1}<g opacity={.36*(step===8 || step===9 ? ease(p,.36,.63) : 1)*(1-raisePan)}>{@render steam(141,95,p)}</g>{/if}
  {#if step===10}{@render thermometer(p)}
  {:else if step===11}{@render seasonGrains()}{@render spiceTools()}{/if}
{/if}
