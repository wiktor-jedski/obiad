<svelte:options namespace="svg" />

<script module lang="ts">
  import { board } from './ZucchiniKitchen.svelte';
  import { flour } from './PierogiFood.svelte';
  export { counter };
</script>

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { roller } from './PierogiDough.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { doughHalf, filling, ring } from './CheeseBurekFood.svelte';
  let {id,step,progress:p,second=false}:{id:string;step:number;progress:number;second?:boolean}=$props();
  const cx=158, cy=114;
  const batches=$derived(second?2:6), dollops=24;
  const rim=Array.from({length:dollops},(_,i)=>({i, a:Math.PI-i*2*Math.PI/dollops}));
  const strokes=[[-39,-13],[28,-13],[-43,-3],[43,-3],[-38,8],[37,8],[-22,16],[22,16]];
  const strokeEnds=strokes.slice(1);
  function ellipse(x:number,y:number,rx:number,ry:number) {
    return `M${x-rx} ${y} a${rx} ${ry} 0 1 0 ${2*rx} 0 a${rx} ${ry} 0 1 0 ${-2*rx} 0Z`;
  }
  function wedge(t:number) {
    const a=Math.PI-t*2*Math.PI;
    return `M0 0 H-155 A155 155 0 ${t>.5?1:0} 0 ${155*Math.cos(a)} ${155*Math.sin(a)}Z`;
  }
</script>

{#snippet counter()}
  <g transform="translate(160 109) scale(1.09 1.49) translate(-160 -119)">{@render board()}</g>
  <g opacity=".77">{@render flour()}</g>
  <g fill="none" stroke="#c3996f" stroke-width="1.3"><path d="M53 109 q16 -3 38 -2 t35 -1 m-62 29 q21 -2 41 1 t65 -1 m-7 -50 q22 -3 38 0 t39 0 M126 157 q28 -2 43 0" /></g>
{/snippet}

{#snippet sheet(rx:number,ry:number,thin:number,oil=0,holeX=0,holeY=0,holeCenter=0)}
  <path d={ellipse(0,0,rx,ry)+(holeX>0?ellipse(holeCenter,0,holeX,holeY):'')} fill-rule="evenodd" fill="#fff1cd" fill-opacity={.95-.52*thin} stroke="#b69b74" stroke-width="1.5" />
  <path d="M{-rx*.81} {-ry*.47} q{rx*.24} {-ry*.43} {rx*.46} {-ry*.4} M{rx*.83} {ry*.44} q{-rx*.13} {ry*.29} {-rx*.33} {ry*.35}" fill="none" stroke="#fff2cd" stroke-width="1.6" opacity=".8" />
  {#if oil>0 && thin<1}<g opacity={oil*(1-thin)} fill="none" stroke="#d5b05a" stroke-width="1.9"><path d="M-30 -10 q16 -4 39 -2 M-28 2 q13 -2 30 -1 m6 10 15 -2" /></g>{/if}
{/snippet}

{#snippet savedHalf()}
  <g transform="translate(264 52) scale(.43)">{@render bowl()}
    {#if second}<g transform="scale(2 .72)">{@render filling()}</g>
    {:else}<g transform="translate(-18 -1) rotate(9) scale(.96 .86)">{@render doughHalf(`${id}-saved`,1)}</g>{/if}
  </g>
{/snippet}

{#snippet patches(amount:number)}
  {#each rim as site (site.i)}
    {@const landed=ease(amount,site.i/dollops,(site.i+.8)/dollops)}
    {#if landed>0}<g transform="translate({98*Math.cos(site.a)} {45*Math.sin(site.a)}) rotate({Math.atan2(-45*Math.cos(site.a),98*Math.sin(site.a))*180/Math.PI}) scale({landed*.55} {landed*.53})">{@render filling()}</g>{/if}
  {/each}
{/snippet}

{#if step===8 || step===10}
  {@const big=step===10}
  {@const flatten=ease(p,.12,.87)}
  {@const sweepAngle=part(p,.12,.87)*(second?2:4)*Math.PI}
  {@const lift=1-ease(p,.02,.12)+ease(p,.87,.98)}
  {@const rx=big?mix(52,111,flatten):mix(26,52,flatten)}
  {@const ry=big?mix(24,54,flatten):mix(14,24,flatten)}
  {@render counter()}{@render savedHalf()}
  <g transform="translate({cx} {cy})">
    {#if !big && flatten<.72}
      <g transform="translate({(second?-14:14)*(1-flatten)} 0) scale({.83+flatten*.3} {.72-flatten*.24})" opacity={1-ease(flatten,0,.72)}>
        {@render doughHalf(`${id}-working`,second?1:-1)}
      </g>
    {/if}
    <g opacity={big?1:ease(flatten,0,.72)}>{@render sheet(rx,ry,big?flatten:0,big?1:0)}</g>
    <g transform="translate({17*Math.sin(sweepAngle)} {-ry*.72*Math.cos(sweepAngle)-26*lift}) rotate({-5+4*Math.sin(sweepAngle)}) scale({big?.83:.68})" opacity={1-ease(p,.91,.99)}>{@render roller()}</g>
  </g>
{:else if step===9}
  {@const run=part(p,.19,.88)*(strokes.length-1)}
  {@const k=Math.min(strokes.length-2,Math.floor(run))}
  {@const f=run-k}
  {@const enter=ease(p,.045,.19)}
  {@const x=mix(strokes[k][0],strokes[k+1][0],f)}
  {@const y=mix(strokes[k][1],strokes[k+1][1],f)}
  {@render counter()}{@render savedHalf()}
  <g transform="translate(56 56) scale(.39)">{@render bowl()}<ellipse rx="63" ry="13" fill="#dec166" stroke="#bc9d53" /></g>
  <g transform="translate({cx} {cy})">{@render sheet(52,24,0)}
    <clipPath id="{id}-round"><ellipse rx="51" ry="23" /></clipPath>
    <g clip-path="url(#{id}-round)" stroke="#e1bf72" stroke-width="11" fill="none" opacity=".57">
      {#each strokeEnds as to,i (i)}
        {@const a=part(run-i)}
        {#if a>0}<path d="M{strokes[i]} L{mix(strokes[i][0],to[0],a)} {mix(strokes[i][1],to[1],a)}" />{/if}
      {/each}
    </g>
    <path d="M-30 -10 q16 -4 39 -2 M-28 2 q13 -2 30 -1 m6 10 15 -2" fill="none" stroke="#fff4bc" stroke-width="2" opacity={run/7} />
  </g>
  <g transform="translate({mix(56,cx+x,enter)} {mix(56,cy+y,enter)-18*Math.sin(Math.PI*enter)-29*ease(p,.88,.99)}) rotate(19) scale(.74) translate(0 -5)" opacity={1-ease(p,.92,1)}>{@render brushHead()}</g>
{:else if step===11}
  {@const t=batches*part(p,.035,.94)}
  {@const batch=Math.min(batches-1,Math.floor(t))}
  {@const f=t-batch}
  {@const go=ease(f,.04,.32)-ease(f,.77,1)}
  {@const put=ease(f,.32,.76)}
  {@const a=Math.PI-(batch+put*(1-batches/dollops))*2*Math.PI/batches}
  {@const remaining=Math.sqrt((second?.5:1)-.5*(batch+put)/batches)}
  {@const bowlX=second?264:57}
  {@render counter()}
  <g transform="translate({cx} {cy})">{@render sheet(111,54,1)}{@render patches((batch+put)/batches)}</g>
  <g transform="translate({bowlX} 52) scale(.53)">{@render bowl()}{#if remaining>0}<g transform="scale({2.27*remaining} {.83*remaining})">{@render filling()}</g>{/if}</g>
  <g transform="translate({mix(bowlX,cx+98*Math.cos(a),go)} {mix(50,cy+45*Math.sin(a)-3,go)-5*Math.sin(Math.PI*go)}) rotate({4-go*(16+24*put)}) scale(.7)" opacity={1-ease(p,.94,1)}>
    {@render spoon()}{#if put<1}<g transform="translate(0 -3) scale({.72*(1-put)})">{@render filling()}</g>{/if}
  </g>
{:else if step>=12 && step<=14}
  {@const roll=step===12?part(p,.035,.32):1}
  {@const brush1=step===12?part(p,.32,.5):1}
  {@const turn2=step===12?ease(p,.51,.73):1}
  {@const brush2=step===12?part(p,.74,.96):1}
  {@const slit=step===12?0:step===13?ease(p,.25,.67):1}
  {@const open=step===14?ease(p,.065,.91):0}
  {@const rx=98-10*turn2-10*open}
  {@const ry=45-5*turn2-5*open}
  {@const holeX=mix(18*slit,rx,open)}
  {@const holeY=mix(2.4*slit,ry,open)}
  {@render counter()}
  <g transform="translate({cx} {cy})">
    {#if roll<1}
      <clipPath id="{id}-loose"><path d={'M-155 -155H155V155H-155Z '+wedge(roll)} transform="scale(1 .46)" clip-rule="evenodd" /></clipPath>
      <g clip-path="url(#{id}-loose)">{@render sheet(111,54,1)}{@render patches(1)}</g>
    {/if}
    {#if roll>0}
      <g transform="scale({rx/100} {ry/46})">
        {#if roll<1}
          <clipPath id="{id}-wrapped"><path d={wedge(roll)} transform="scale(1 .46)" /></clipPath>
          <g clip-path="url(#{id}-wrapped)">{@render sheet(100,46,1)}{@render ring(0)}</g>
        {:else}
          {#if open<1}{@render sheet(100,46,1,0,holeX*100/rx,holeY*46/ry,-18*(1-slit)*100/rx)}{/if}
          {@render ring(0,0,Math.max(brush1,brush2))}
        {/if}
      </g>
    {/if}
    {#if step===12}
      {#if roll>0 && roll<1}
        {@const a=Math.PI-2*Math.PI*roll}
        <g transform="translate({rx*Math.cos(a)} {ry*Math.sin(a)}) rotate({Math.atan2(ry*Math.cos(a),-rx*Math.sin(a))*180/Math.PI})"><path d="M-10 4 q-1 -8 3 -12 q7 -4 15 1 q-6 -1 -7 5 q-5 5 -11 6Z" fill="#fae9c2" stroke="#bc9c6e" /></g>
      {/if}
      {#if (p>=.30 && p<=.52)||(p>=.72 && p<.99)}
        {@const t=p<.52?brush1:brush2}
        {@const a=Math.PI-2*Math.PI*t}
        {@const lift=p<.52?1-ease(p,.30,.32)+ease(p,.5,.52):1-ease(p,.72,.74)+ease(p,.96,.99)}
        <path d={ellipse(0,0,rx,ry)} fill="none" stroke="#ebc463" stroke-width="2.3" pathLength="1" stroke-dasharray="{t} 2" />
        <g transform="translate({rx*Math.cos(a)} {ry*Math.sin(a)-20*lift}) rotate(21) scale(.65) translate(0 -5)" opacity={1-lift}>{@render brushHead()}</g>
      {/if}
    {:else if step===13}
      {@const approach=ease(p,.035,.25)}
      {@const exit=ease(p,.69,.94)}
      <g opacity={1-exit}><ChefKnife transform="translate({-18+36*slit+24*exit} {-32*(1-approach)-34*exit}) rotate(-39) scale(.68) translate(48 22)" /></g>
    {/if}
  </g>
{/if}
