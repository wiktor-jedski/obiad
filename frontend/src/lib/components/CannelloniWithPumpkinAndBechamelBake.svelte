<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import Grease from './PotatoCasseroleAssembly.svelte';
  import { pan,clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { vessel, coating } from './PotatoCasseroleDish.svelte';
  import { plate } from './PierogiFood.svelte';
  import { board,bowl,spoon,ease,mix,part } from './ZucchiniKitchen.svelte';
  import { cream,pasta,puree,sprinkles,tube,scatterBit } from './CannelloniWithPumpkinAndBechamelFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cx=157,cy=129,sx=1.09;
  const bands=[[-60,60,-18],[77,-77,0],[-60,60,18]];
  const gold=$derived(step===24?ease(p,.42,.88):step===25?1:0);
  const split=$derived(step===21?part(p,.69,.79):step>21?1:0);
  const layerP=(i:number)=>i<7?part(p,.055+i*.076,.16+i*.076):part(p,.79+(i-7)*.095,.895+(i-7)*.095);
  const surfaceProgress=$derived(step===19 || step===22?part(p,.03,.95):step>19?1:0);
  const sprTime=$derived(part(p,.015,.96));
  const sprX=(t:number)=>mix(-74,74,part(t,.13,.78));
  function sprinkleTime(t:number,x:number){
    const at=.13+.65*(x+74)/148;
    return part(t,at,at+.18);
  }
  function ladlePass(t:number){
    const n=Math.min(2,Math.floor(t*3)),f=t*3-n;
    const [left,right,row]=bands[n];
    const dishY=cy+row;
    const load=ease(f,.04,.16),fly=ease(f,.16,.36),sweep=ease(f,.36,.78),back=ease(f,.78,1);
    const dx=cx+sx*mix(left,right,sweep);
    return {n,f,sweep,x:mix(mix(72,dx,fly),72,back),y:mix(mix(54-11*(1-load),dishY-8,fly)-25*Math.sin(fly*Math.PI),51,back)-25*Math.sin(back*Math.PI),full:load*(1-sweep),tilt:-44*sweep*(1-back)};
  }
  const wet=$derived(ladlePass(surfaceProgress));
</script>

<defs>
  <clipPath id="{id}-well"><ellipse rx="94.1" ry="31.5" /></clipPath>
  <clipPath id="{id}-sauce">
    {#each bands as b,k (b)}
      {@const f=k<wet.n?1:k===wet.n?wet.sweep:0}
      {@const radius=ease(f,0,.16)}
      {#if f>0}<rect x={Math.min(b[0],mix(b[0],b[1],f))-32*radius} y={b[2]-18*radius} width={Math.abs(b[1]-b[0])*f+64*radius} height={36*radius} rx={32*radius} ry={18*radius} />{/if}
    {/each}
  </clipPath>
</defs>

{#snippet base(sauced:boolean,spreading=false)}
  {@render vessel()}
  <g clip-path="url(#{id}-well)">
    <g opacity=".8">{@render coating(1,false)}</g>
    {#if sauced || spreading}
      <g clip-path={spreading?`url(#${id}-sauce)`:undefined}>
        <ellipse rx="94" ry="31.6" fill={cream} stroke="none" />
        <path d="M-80 -5Q-57 -14 -29 -11T20 -13 M-66 7Q-33 0 -12 4T42 4 M-37 18Q-12 15 7 17T62 12" stroke="#d7c49c" fill="none" stroke-width="2.1" />
        <path d="M-71 -5q17 -6 33 -5M-31 16q17 -3 25 -2M32 6l12 -1" stroke="#fff9e6" fill="none" stroke-width="2.5" />
      </g>
    {/if}
  </g>
{/snippet}

{#snippet sauceBlanket()}
  <path d="M-76 -16Q-80 -25 -60 -24Q-47 -27 -36 -23Q-23 -26 -12 -24Q-5 -33 8 -31Q23 -34 30 -28Q41 -23 53 -24Q63 -26 67 -15L77 10Q83 23 69 22Q58 26 49 21Q39 25 27 22Q14 25 4 21Q-7 25 -17 22Q-29 25 -39 21Q-52 25 -57 19Q-65 18 -68 7Z" fill={`hsl(${44-5*gold} ${67+5*gold}% ${90-13*gold}%)`} stroke="#d4bb91" stroke-width="1.3" />
  <g fill="none" stroke-linecap="round">
    {#each pasta as t (t.i)}
      <path transform="translate({t.x} {t.y})" d="M-11 -16q2 -2 5 -2m-5 5q3 10 9 23" stroke="#fff4cc" stroke-width="2.8" />
      <path transform="translate({t.x} {t.y})" d="M-1 -13q2 6 6 16t4 10" stroke="#cbb07d" stroke-width="1.4" opacity=".65" />
    {/each}
  </g>
  {#if gold>0}
    <g opacity={gold} fill="#c68544" stroke="#e1ab64" stroke-width="1.5">
      <path d="M-61 -15q6 -3 8 1t-2 5q-5 1 -6 -2Zm17 23q7 -5 11 0t-5 5q-5 0 -6 -5ZM-16 -9q4 -3 8 .5l2 3q-5 4 -9 0ZM2 -24q7 -4 11 1t-1 5q-7 1 -10 -6Zm22 28q5 -4 12 -1l2 4q-5 4 -10 3Zm27 -19q6 -4 10 1l.5 3q-6 2 -10 -1Zm13 25q4 -2 7 0l1 3q-6 2 -8 -3Z" />
    </g>
  {/if}
{/snippet}

{#snippet middle(amount:number)}
  {#if amount>0}
    <g fill="none" stroke-linecap="round">
      <path d="M-7 -13Q2 -17 11 -14T31 -13 M-3 -3Q8 -6 18 -3L34 -4 M1 5Q15 1 36 6" stroke={cream} stroke-width="9" pathLength="1" stroke-dasharray="{amount} 2" />
      <path d="M-5 -14q12 -3 22 0T32 -14" stroke="#fff6df" stroke-width="2" pathLength="1" stroke-dasharray="{amount} 2" />
    </g>
  {/if}
{/snippet}

{#snippet dressedDish(partial=false)}
  {@render base(true)}
  {#each pasta as t (t.i)}
    {#if t.i===7}{@render middle(1)}{/if}
    <g transform="translate({t.x} {t.y})">{@render tube(1)}</g>
  {/each}
  <g clip-path={partial?`url(#${id}-sauce)`:undefined}>{@render sauceBlanket()}</g>
  {#if step>=24 && gold<1}
    {#each sprinkles as s (s.i)}
      <g transform="translate({pasta[s.tube].x+s.x} {pasta[s.tube].y+s.y}) scale({1/sx} 1) rotate({s.angle})">{@render scatterBit(s.i,false,gold)}</g>
    {/each}
  {/if}
{/snippet}

{#snippet saucepanLadle()}
  {@const atEnd=ease(surfaceProgress,.94,1)}
  <g opacity={1-atEnd}>
    <g transform="translate(72 54) scale(.43 .46) translate(-160 -113)">{@render pan(160,113,cream)}</g>
    {#if wet.sweep>0 && wet.sweep<1}
      {@const contactY=cy+bands[wet.n][2]}
      {@const tilt=wet.tilt*Math.PI/180}
      <path d="M{wet.x-10*Math.cos(tilt)} {wet.y-10*Math.sin(tilt)}Q{wet.x-6} {wet.y+6} {wet.x} {contactY}" stroke={cream} stroke-width="5.1" fill="none" />
    {/if}
    <g transform="translate({wet.x} {wet.y}) rotate({wet.tilt}) scale(.78) translate(11 1)"><KitchenLadle full={wet.full} liquid={cream} /></g>
  </g>
{/snippet}

{#snippet fillingTubes()}
  {@const time=3*part(p,.025,.97)}
  {@const k=Math.min(2,Math.floor(time))}
  {@const f=time-k}
  {@const scoop=ease(f,.05,.22)}
  {@const carry=ease(f,.23,.55)}
  {@const deposit=ease(f,.56,.78)}
  {@const retreat=ease(f,.79,1)}
  {@const mx=177+37*k}
  {@const x=mix(mix(76,mx,carry),76,retreat)}
  {@const y=mix(mix(111-19*(1-scoop),102,carry)-39*Math.sin(Math.PI*carry),91,retreat)-33*Math.sin(Math.PI*retreat)}
  {@render board()}
  <g transform="translate(75 116) scale(.60 .64)">{@render bowl()}<ellipse rx="63" ry="13" fill="#d47c34" stroke="#b3672f" stroke-width="1" />
    {#each [-33,-8,18,37] as ax,j (ax)}<g transform="translate({ax} {j%2*4-2}) scale({.83+.18*(1-time/3)})">{@render puree()}</g>{/each}
  </g>
  {#each [177,214,251] as tx,i (tx)}
    <g transform="translate({tx} 102) rotate(169) scale(1.38) translate(-6.1 -17.4)">{@render tube(i<k?1:i===k?deposit:0)}</g>
  {/each}
  <g transform="translate({x} {y}) rotate({-17+53*deposit*(1-retreat)}) scale(.78)" opacity={1-ease(p,.94,1)}>
    {@render spoon()}
    {#if scoop>0 && deposit<1}<g transform="translate(0 -3) scale({.85*scoop*(1-deposit)})">{@render puree()}</g>{/if}
  </g>
{/snippet}

{#snippet layTubes()}
  {@const retreat=ease(p,.90,.99)}
  <g transform="translate({87-65*retreat} {58-34*retreat}) scale(.97 .72)" opacity={1-retreat}>{@render plate()}</g>
  <g transform="translate({cx} {cy}) scale({sx} 1)">{@render base(true)}</g>
  {#each pasta as t (t.i)}
    {@const f=layerP(t.i)}
    {@const fly=ease(f)}
    {@const x=mix(44+(t.i%5)*19+t.i%2*3,cx+sx*t.x,fly)}
    {@const y=mix(48+Math.floor(t.i/5)*17,cy+t.y,fly)-26*Math.sin(Math.PI*fly)}
    {#if t.i===7}
      <g transform="translate({cx} {cy}) scale({sx} 1)">{@render middle(split)}</g>
      {#if p>=.66 && p<=.80}
        <g transform="translate({cx-8+49*split} {cy-5-26*(1-ease(p,.66,.69))-22*ease(p,.77,.80)}) rotate(-17) scale(.68)" opacity={ease(p,.66,.69)*(1-ease(p,.77,.8))}>{@render spoon()}<ellipse rx={10*(1-split)} ry={4*(1-split)} fill={cream} stroke="none" /></g>
      {/if}
    {/if}
    <g transform="translate({x} {y}) rotate({-28*(1-fly)}) scale({mix(.65,sx,fly)} {mix(.63,1,fly)})">{@render tube(1)}</g>
  {/each}
{/snippet}

{#snippet sprinkle(herb:boolean)}
  {@const t=sprTime}
  {@const source=sprX(t)}
  {@const leave=ease(t,.81,.99)}
  {#if leave<1}
    <g transform="translate({cx+sx*source+29*leave} {64-31*leave}) rotate({12+23*ease(t,.035,.15)}) translate(-28 0) scale(.40)">
      {@render bowl()}
      {#each sprinkles as s (s.i)}
        {@const at=.13+.65*(pasta[s.tube].x+s.x+74)/148}
        {#if t<=at && (!herb || s.i%3!==0)}<g transform="translate({-47+s.i%12*8.5} {-6+(Math.floor(s.i/12)%4)*3.2}) rotate({s.angle}) scale(1.63)">{@render scatterBit(s.i,herb)}</g>{/if}
      {/each}
    </g>
  {/if}
  {#each sprinkles as s (s.i)}
    {@const tx=pasta[s.tube].x+s.x-(herb?1:0)}
    {@const ty=pasta[s.tube].y+s.y+(herb?1:0)}
    {@const f=sprinkleTime(t,tx)}
    {#if f>0 && (!herb || s.i%3!==0)}<g transform="translate({cx+sx*tx+3*(1-f)} {mix(64,cy+ty,f*f)}) rotate({s.angle+(1-f)*71})">{@render scatterBit(s.i,herb)}</g>{/if}
  {/each}
{/snippet}

{#if step===12}
  <Grease step={7} progress={p} />
{:else if step===19 || step===22}
  <g transform="translate({cx} {cy}) scale({sx} 1)">{#if step===19}{@render base(false,true)}{:else}{@render dressedDish(true)}{/if}</g>
  {@render saucepanLadle()}
{:else if step===20}{@render fillingTubes()}
{:else if step===21}{@render layTubes()}
{:else if step===23}
  <g transform="translate({cx} {cy}) scale({sx} 1)">{@render dressedDish()}</g>
  {@render sprinkle(false)}
{:else if step===24}
  {@const slide=ease(p,.025,.32)}
  {@const door=1-ease(p,.32,.44)+ease(p,.89,.98)}
  <KitchenOven heat={1} {door} setting="190°C">
    <g transform="translate({mix(139,160,slide)} {mix(153,105,slide)}) scale({mix(.97,.66,slide)} {mix(.79,.48,slide)})">{@render dressedDish()}</g>
  </KitchenOven>
  {@render clock(242,176,'30 min',part(p,.4,.89))}
{:else if step===25}
  <g transform="translate({cx} {cy}) scale({sx} 1)">{@render dressedDish()}</g>
  {@render sprinkle(true)}
{/if}
