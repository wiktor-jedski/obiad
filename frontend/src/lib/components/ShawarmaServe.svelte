<svelte:options namespace="svg" />
<script lang="ts">
  import { board, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { ribbon } from './FalafelPitaFood.svelte';
  import { tomatoRound } from './OmeletWithHamAndVegetablesFood.svelte';
  import { rolled } from './ChickenTortillaFood.svelte';
  import { pita, yogurtBowl, strip, cuts } from './ShawarmaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const six=[0,1,2,3,4,5];
  const strands=[0,1,2,3,4,5,6];
  const leaves=[[-27,4,12],[-20,0,-13],[-12,6,9],[-3,1,19],[7,4,-9],[17,-1,22],[26,5,-12]];
  const reds=[[-20,3,-10],[0,2,8],[21,3,-8]];
  const meat=[[-27,1,64],[-10,7,67],[10,1,63],[27,6,72]];
  const toppings=[...leaves.map((v,i)=>({kind:'leaf',v,i,batch:i<4?0:1})),...reds.map((v,i)=>({kind:'red',v,i,batch:2+i})),...meat.map((v,i)=>({kind:'meat',v,i,batch:i<2?5:6}))];
  const cx=158, cy=125, zoom=1.69;
</script>

{#snippet vegetables()}
  {#each strands as i (i)}<g transform="translate({-22+(i%4)*8} {-2+Math.floor(i/4)*4}) rotate({-17+13*(i%3)}) scale(.73 .57)">{@render ribbon(i)}</g>{/each}
  {#each [0,1,2] as i (i)}<g transform="translate({13+i*8} {-3+i*2}) rotate({-14+i*9}) scale(.74 .57)">{@render tomatoRound()}</g>{/each}
{/snippet}

{#snippet platter()}
  {@const zoomOut=ease(p,.005,.17)}
  {@const size=mix(1,.46,zoomOut)}
  {@const bx=mix(160,148,zoomOut)}
  {@const by=mix(120,58,zoomOut)}
  {@const time=4*part(p,.19,.81)}
  {@const remove=ease(p,.81,.92)}
  {@const side=ease(p,.15,.46)}
  <g transform="translate({bx} {by-100*remove}) scale({size}) translate(-160 -120)">{@render board()}</g>
  <g transform="translate({mix(421,183,zoomOut)} 141) scale(1.17 1.53)">{@render plate()}</g>
  <g transform="translate({53-113*(1-side)} 101) scale(.74 .65)">
    {#each six as i (i)}<g transform="translate({i%2*2} {-i*5.2}) rotate({i%2?2:-2})">{@render pita(i)}</g>{/each}
  </g>
  <g transform="translate({256+122*(1-side)} 83)"><g transform="scale(.60 .86)">{@render plate()}</g>{@render vegetables()}</g>
  <g transform="translate({49-115*(1-side)} 145) scale(.45 .47)">{@render yogurtBowl(1)}</g>
  {#each cuts as g (g)}
    {@const f=time-g}
    {@const gather=ease(f,.11,.26)}
    {@const fly=ease(f,.28,.75)}
    {@const lay=ease(f,.74,.89)}
    {@const sx=bx+(107+g%2*116-160)*size}
    {@const sy=by+(102+Math.floor(g/2)*40-120)*size}
    {@const dx=183+(g%2?14:-15)}
    {@const dy=138+Math.floor(g/2)*11-6*(g%2)}
    {@const x=mix(sx,dx,fly)}
    {@const y=mix(sy,dy,fly)-19*Math.sin(Math.PI*fly)}
    {#each cuts as i (i)}
      {@const off=(-45+(i+.5)*22.5+(i===3?4:-(3-i)*2.65))*.94}
      {@const w=.58+.42*Math.sin((i+.5)*Math.PI/4)}
      <g transform="translate({x+mix(off*size*(1-.63*gather),(i-1.5)*8,lay)} {y+mix(1.8*size,(i%2)*2.7,lay)}) rotate({(44+g*6+i%2*7)*fly}) scale({mix(1.22*size,.96,fly)} {mix(.926*size*w,.89*w,fly)})">{@render strip(i)}</g>
    {/each}
    {#if f>0 && f<1}
      {@const grip=ease(f,0,.15)-ease(f,.78,1)}
      <g transform="translate({x} {y-2-9*(1-grip)}) rotate(5) scale(.67)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>
    {/if}
  {/each}
{/snippet}

{#snippet sauce(amount:number)}
  {#if amount>0}
    <g transform="scale({Math.sqrt(amount)} {Math.sqrt(amount)})">
      <path d="M-43 1q-2 -6 7 -10q8 -6 23 -6q10 -4 24 -1q17 -1 23 4q13 4 11 11q2 8 -13 12q-13 6 -29 5q-17 2 -29 -4q-14 -4 -17 -11Z" fill="#f5efdd" stroke="#d7c6a9" stroke-width=".9"/>
      <path d="M-32 1q-1 -8 19 -11m39 5q9 7 -5 12q-17 5 -33 2m4 -8q6 -4 15 -2" fill="none" stroke="#ddd2ba" stroke-width="1.3"/>
      <path d="m-24 -4 1 -.4m5 10 1.1 .2m24 -12 .9 .3m6 11 .8 -.5m14 -4 .6 -.3m-34 2 .8 -.5" fill="none" stroke="#b19671" stroke-width="1.4"/>
    </g>
  {/if}
{/snippet}
{#snippet servePlate()}<g transform="translate({cx} {cy+2}) scale(1.34 2.67)">{@render plate()}</g>{/snippet}

{#snippet spread()}
  {@const dip=ease(p,.03,.13)}
  {@const carry=ease(p,.18,.37)}
  {@const spread=ease(p,.38,.91)}
  {@const turn=spread*Math.PI*5}
  {@const pick=ease(p,.13,.18)}
  {@const leave=ease(p,.92,.995)}
  {@const x=mix(69,158,carry)+62*Math.sqrt(spread)*Math.sin(turn)+45*leave}
  {@const y=mix(49,125,carry)-23*Math.sin(carry*Math.PI)+21*Math.sqrt(spread)*Math.cos(turn)-17*(1-dip)-37*leave}
  {@render servePlate()}
  <g transform="translate({cx} {cy}) scale({zoom})">{@render pita(0)}{@render sauce(.048*ease(p,.365,.40)+.952*spread)}</g>
  <g transform="translate(67 50) scale(.52 .56)">{@render yogurtBowl(1)}</g>
  {#if leave<1}<g transform="translate({x} {y}) rotate({-8+14*Math.sin(turn)}) scale(.83)" opacity={1-leave}>
    {@render spoon()}
    {#if pick>0}<g transform="rotate(-20) scale({pick*(1-ease(p,.37,.45))})"><path d="M-12 0q1 -6 9 -7q3 1 7 -1q8 3 6 8q-8 7 -21 3Z" fill="#f9f4e3" stroke="#d6cbb8" stroke-width="1.2"/></g>{/if}
  </g>{/if}
{/snippet}

{#snippet topping(kind:string,i:number)}
  {#if kind==='leaf'}<g transform="scale(.70 .60)">{@render ribbon(i)}</g>
  {:else if kind==='red'}<g transform="scale(.72 .53)">{@render tomatoRound()}</g>
  {:else}<g transform="scale(.74 .70)">{@render strip(i)}</g>{/if}
{/snippet}
{#snippet loadedPita()}
  {@render pita(0)}{@render sauce(1)}
  {#each toppings as a (a)}<g transform="translate({a.v[0]} {a.v[1]}) rotate({a.v[2]})">{@render topping(a.kind,a.i)}</g>{/each}
{/snippet}

{#snippet load()}
  {@const appear=ease(p,0,.105)}
  {@const time=7*part(p,.105,.935)}
  {@const clear=ease(p,.935,1)}
  {@const trayY=48-93*(1-appear+clear)}
  {@render servePlate()}
  <g transform="translate({cx} {cy}) scale({zoom})">{@render pita(0)}{@render sauce(1)}</g>
  <g transform="translate({67-120*appear} 50) scale(.52 .56)">{@render yogurtBowl(1)}</g>
  <g transform="translate(87 {trayY}) scale(.52 .72)">{@render plate()}</g><g transform="translate(221 {trayY}) scale(.72 .76)">{@render plate()}</g>
  {#each toppings as a (a)}
    {@const f=time-a.batch}
    {@const carry=ease(f,.15,.76)}
    {@const group=a.batch===0?-19:a.batch===1?17:a.batch===5?-18:18}
    {@const target=a.kind==='red'?a.v[0]:mix(group+.33*(a.v[0]-group),a.v[0],ease(f,.73,.92))}
    {@const sx=a.kind==='leaf'?202+a.v[0]*.39:a.kind==='red'?245+a.v[0]*.41:87+a.v[0]*.74}
    {@const sy=trayY+a.v[1]*.54}
    {@const x=mix(sx,cx+target*zoom,carry)}
    {@const y=mix(sy,cy+a.v[1]*zoom,carry)-17*Math.sin(Math.PI*carry)}
    <g transform="translate({x} {y}) rotate({a.v[2]}) scale({mix(.96,zoom,carry)})">{@render topping(a.kind,a.i)}</g>
  {/each}
  {#if time>0 && time<7}
    {@const b=Math.floor(time)}
    {@const f=time-b}
    {@const mid=[-19,17,-20,0,21,-18,18][b]}
    {@const sx=b<2?202+mid*.39:b<5?245+mid*.41:87+mid*.74}
    {@const carry=ease(f,.15,.76)}
    {@const grip=ease(f,0,.15)-ease(f,.76,.98)}
    <g transform="translate({mix(sx,cx+mid*zoom,carry)} {mix(trayY+1,cy+3*zoom,carry)-17*Math.sin(Math.PI*carry)-9*(1-grip)}) rotate(4) scale(.68)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>
  {/if}
{/snippet}

{#snippet roll()}
  {@const turn=ease(p,.035,.86)}
  {@const edge=mix(32,-30,turn)}
  {@const curl=ease(turn,0,.35)}
  {@const expose=ease(turn,.42,.67)}
  {@const settle=ease(p,.85,.98)}
  {@render servePlate()}
  <g transform="translate({cx} {cy+27*settle}) rotate({-8*settle}) scale({zoom})">
    {#if turn<1}
      <clipPath id="{id}-flat"><rect x="-61" y="-32" width="124" height={edge+32}/></clipPath>
      <g clip-path="url(#{id}-flat)">{@render loadedPita()}</g>
    {/if}
    {#if turn>0}
      <g transform="translate(0 {edge+4*curl}) scale({Math.sqrt(curl)*1.02} {curl*(.74+.55*expose)})">
        {@render rolled(0,0)}
        <g opacity={expose}>
          <ellipse cx="43" cy="-.5" rx="5.6" ry="8.5" fill="#f1e4c4" stroke="none"/>
          <path d="M41 -8q6 0 5 7l-4 -1 -3 -3Z" fill="#df7954" stroke="#b35b3d" stroke-width=".65"/>
          <path d="M38 -2q3 -4 4 0l2 1q1 -3 4 -3l-.2 3q-2 2 -3 1l-2 2 -2 -2 -3 1Z" fill="#a3c26c" stroke="#73974e" stroke-width=".6"/>
          <path d="M40 1q3 -2 6 1l-.5 4 -3 1 -2 -2Z" fill="#d9b182" stroke="#99683f" stroke-width=".8"/>
          <path d="m42 3 2 1" stroke="#f4d8ac"/>
        </g>
      </g>
    {/if}
  </g>
{/snippet}

{#if step===13}{@render platter()}{:else if step===14}{@render spread()}{:else if step===15}{@render load()}{:else if step===16}{@render roll()}{/if}
