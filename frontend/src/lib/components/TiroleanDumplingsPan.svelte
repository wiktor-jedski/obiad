<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, counterBase, panToCounter, stream } from './CarbonaraFood.svelte';
  import { butter } from './BeefStroganoffFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { butterPool, dumpling, filling, fillingBit, portions } from './TiroleanDumplingsFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const foam=Array.from({length:29},(_,i)=>({x:67*Math.cos(2.4*i)*Math.sqrt((i+.5)/29),y:17*Math.sin(2.4*i)*Math.sqrt((i+.5)/29)}));
  const order=[0,3,1,2];
</script>

{#snippet cook()}
  {@const melt=step===3?ease(p,.04,.32):1}
  {@const add=step===3?part(p,.24,.71):part(p,.015,.39)}
  {@const stir=step===3?part(p,.61,.985):part(p,.57,.79)}
  {@const swirl=2*Math.PI*ease(stir,.08,.91)}
  {@const dip=ease(stir,.01,.15)-ease(stir,.90,.998)}
  {@const translucent=step===3?ease(p,.63,.94):1}
  {@const fried=step===4?ease(p,.58,.79):0}
  {@const off=step===4?ease(p,.80,.97):0}
  <g transform="translate(0 -8)">{@render counterBase(off,.54*(1-off))}</g>
  <g transform="{panToCounter(off)} translate({146*off} {-18*Math.sin(Math.PI*off)})">
    <Skillet/>
    <g transform="translate(146 120)" opacity=".46">{@render butterPool(melt,0)}</g>
    {#if melt<1}<g transform="translate(146 119) scale({1-melt})">{@render butter()}</g>{/if}
    {#if add<1 && (step===4 || p>=.21)}<g opacity={step===3?ease(p,.21,.25):1} transform={tipPose(add,130,68,42,67)}>{@render plate()}</g>{/if}
    {#each filling as b (b.i)}
      {@const x=146+74*(b.x*Math.cos(swirl)-b.y*Math.sin(swirl))}
      {@const y=120+21*(b.x*Math.sin(swirl)+b.y*Math.cos(swirl))}
      {#if (step===3 && b.kind==='shallot') || (step===4 && b.kind==='ham')}
        <g opacity={step===3?ease(p,.21,.25):1} transform="{feedPose(add,130,68,42,b.x,b.y,b.i/51,x,y)} rotate({b.angle+swirl*22}) scale({b.kind==='ham'?.94:.87})">{@render fillingBit(b.kind,b.i,b.kind==='ham'?fried:translucent)}</g>
      {:else if step===4 && b.kind==='shallot'}
        <g transform="translate({x} {y}) rotate({b.angle+swirl*22}) scale(.87)">{@render fillingBit(b.kind,b.i,1)}</g>
      {:else if step===4 && b.kind==='parsley'}
        {@const batch=b.i%8===1?0:1}
        {@const t=part(p,.29+.155*batch,.47+.155*batch)}
        {@const release=.20+.18*(b.x+1)}
        {@const fall=part(t,release,release+.29)}
        {@const source=batch?165:127}
        <g opacity={ease(t,0,.1)} transform="translate({mix(source+b.x*8,x,fall)} {mix(71+b.y*2,y,fall*fall)}) rotate({b.angle+swirl*22})">{@render fillingBit('parsley',b.i)}</g>
      {/if}
    {/each}
    {#if step===4}{#each [0,1] as batch (batch)}
      {@const t=part(p,.29+.155*batch,.47+.155*batch)}
      {#if t>0 && t<1}<g opacity={ease(t,0,.10)-ease(t,.78,1)} transform="translate({batch?165:127} 71) rotate({-46*ease(t,.08,.34)}) scale(.87) translate(12 -3)">{@render spoon()}
        <g opacity={1-ease(t,.20,.64)}>{#each [-6,0,6] as dx,i (dx)}<g transform="translate({dx} {-2-i%2})">{@render fillingBit('parsley',i)}</g>{/each}</g>
      </g>{/if}
    {/each}{/if}
    {#if dip>0}<g opacity={Math.min(1,dip*4)}><WoodenSpoon x={146+52*Math.cos(swirl)} y={121+15*Math.sin(swirl)-41*(1-dip)} angle={26+19*Math.sin(swirl)}/></g>{/if}
    <g transform="translate(159 96)">{@render steam(p,step===3?.46*translucent:.35+.23*fried)}</g>
  </g>
{/snippet}

{#snippet brownButter()}
  {@const melt=ease(p,.07,.46)}
  {@const brown=ease(p,.48,.94)}
  {@const froth=ease(p,.21,.49)-.77*ease(p,.69,.95)}
  {@render burner(146,169,.61)}<Skillet/>
  <g transform="translate(146 120)">
    {@render butterPool(melt,brown)}
    {#if melt<1}<g transform="scale({1.47*(1-melt)})">{@render butter()}</g>{/if}
    {#each foam as q,i (q)}
      {@const f=(p*4+i*.29)%1}
      <ellipse cx={q.x*Math.sqrt(melt)} cy={q.y*Math.sqrt(melt)} rx={(1+2.9*f)*froth} ry={(1+1.4*f)*froth} fill="#f9dfa2" stroke="#cdac67" stroke-width={froth*.8} opacity={.88-.4*f}/>
    {/each}
  </g>
{/snippet}

{#snippet serve()}
  {@const ladling=part(p,.015,.65)*4}
  {@const k=Math.min(3,Math.floor(ladling))}
  {@const f=ladling-k}
  {@const h=part(p,.665,.945)}
  {@const hero=ease(p,.945,1)}
  {@const px=mix(211,160,hero)}
  {@const py=137}
  {@const zoom=1+.38*hero}
  {@const ball=portions[k]}
  {@const leavePan=ease(f,.22,.52)}
  {@const returnPan=ease(f,.80,1)}
  {@const travel=leavePan*(1-returnPan)}
  {@const tx=211+ball.px}
  {@const ty=py+ball.py-19*ball.size}
  {@const sx=mix(70,tx,travel)}
  {@const sy=mix(123,ty-31,travel)-24*Math.sin(travel*Math.PI)-17*(1-ease(f,0,.15)+ease(f,.92,1))}
  {@const load=ease(f,.09,.22)-ease(f,.55,.72)}
  {@const tip=ease(f,.50,.55)-ease(f,.75,.81)}
  <g transform="translate({68-212*hero} 126) scale(.51) translate(-146 -120)"><Skillet/>
    <g transform="translate(146 120)">{@render butterPool(1-.84*(k+ease(f,.1,.22))/4,1)}</g>
  </g>
  <g transform="translate({px} {py}) scale({zoom})">
    <g transform="scale(1.38 1.19)">{@render plate()}</g>
    {#each portions as v,i (v)}
      {@const coat=ease(ladling,i+.64,i+.78)}
      {#if coat>0}<ellipse cx={v.px+4} cy={v.py+13*v.size} rx={(18+4*v.size)*coat} ry={4.6*coat} fill="#bc8246" stroke="none" opacity=".77"/>{/if}
    {/each}
    {#each portions as v,i (v)}
      {@const coat=ease(ladling,i+.606,i+.757)}
      <g transform="translate({v.px} {v.py}) scale({v.size})">
        {@render dumpling(i,1,1)}
        {#if coat>0}<g transform="translate(0 -17) scale({Math.sqrt(coat)} {coat})">
          <path d="M-12 6 Q-9 -.5 -2 -1.1 Q6 -2 12 4 Q16 7 11 8 Q7.5 8 8.3 14 Q8.8 19 6.3 20 Q4.7 20 5.3 14 Q5.6 8.5 1.5 10 Q-3.5 12 -5.2 8 Q-8 7 -10 8 Q-15 9 -12 6Z" fill="#c68c45" stroke="#ad783e" stroke-width=".65" fill-opacity=".87"/>
          <path d="M-9.2 5 Q-6.7 2 -3.1 2 M5.4 4 l2.8 1.2" stroke="#ffe2a1" fill="none" stroke-width="1.5"/>
        </g>{/if}
      </g>
    {/each}
    {#each order as j,index (j)}
      {@const v=portions[j]}
      {#each [-6,1,7,-2] as dx,n (dx)}
        {@const at=.08+.21*index+.019*n}
        {@const drop=part(h,at,at+.15)}
        {#if drop>0}<g transform="translate({v.px+dx*v.size*drop} {mix(-71,v.py+(-11+n*3)*v.size,drop*drop)}) rotate({j*26+n*38}) scale(.82)">{@render fillingBit('parsley',j+n)}</g>{/if}
      {/each}
    {/each}
  </g>
  {#if p<.66}
    <g opacity={1-ease(p,.644,.66)} transform="translate({sx+10*tip} {sy-7*tip}) rotate({-42*tip})">
      {@render spoon()}{#if load>0}<ellipse rx={12*load} ry={5*load} transform="rotate(-20)" fill="#b27b3d" stroke="#cc9652" stroke-width=".9"/>{/if}
    </g>
    {@render stream(`M${tx} ${ty-31} Q${tx+1} ${ty-23} ${tx} ${ty+2}`,.55,.75,f,'#b67c39',3.3)}
  {/if}
  {#if h>0 && h<1}
    {@const move=3*part(h,.09,.735)}
    {@const idx=Math.min(2,Math.floor(move))}
    {@const x=mix(portions[order[idx]].px,portions[order[idx+1]].px,ease(move-idx,.32,1))}
    <g transform="translate({px+x} {py-71}) rotate({-24+5*Math.sin(h*35)}) scale(.85)" opacity={ease(h,0,.08)-ease(h,.87,1)}>
      {@render spoon()}{#each [-8,-3,2,7] as dx,i (dx)}<g transform="translate({dx} {-1-i%2*2})" opacity={1-ease(h,.13*i,.35+.14*i)}>{@render fillingBit('parsley',i)}</g>{/each}
    </g>
  {/if}
{/snippet}

{#if step===3 || step===4}{@render cook()}{:else if step===16}{@render brownButter()}{:else if step===17}{@render serve()}{/if}
