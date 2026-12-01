<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import Rack from './TonkatsuPorkRack.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oilBottle, thermometer } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { timer } from './PadThai.svelte';
  import { part, mix, ease } from './ZucchiniKitchen.svelte';
  import { paper, wing, wings, grip } from './ExtraCrispyChickenWingsFood.svelte';

  let {step, progress:p, id}:{step:number;progress:number;id:string}=$props();
  const cx=205, cy=94, paperX=66, paperY=111;
  const checkX=61, checkY=96;
  const bubbleSites=[[-16,-7],[-19,2],[-13,8],[-1,7],[10,2],[16,-6],[8,-9]];
  const toOil=(i:number)=>wings[i].px+cx;
  const oilY=(i:number)=>wings[i].py+cy;
</script>

{#snippet pan(oil:number,heat:number)}
  <g transform="translate({cx} {cy})">
    <g transform="translate(0 76) scale(1.05 1)">{@render burner(0,0,heat)}</g>
    <g transform="scale(1.17 1.28) translate(-160 -112)"><SoupVessel fill="#675a4b"/></g>
    <!-- Look down into the deep pan. The near wall occludes the lower oil surface. -->
    <ellipse rx="76" ry="37.5" fill="#edc599" stroke="#503d31" stroke-width="2.1"/>
    <ellipse rx="72.7" ry="34.3" fill="#786c59" stroke="#705341" stroke-width="1.5"/>
    <g clip-path="url(#{id}-mouth)">
      <ellipse cy="42" rx="68" ry="32" fill="#554c42" stroke="#91816a" stroke-width="1.5"/>
      <path d="M-61 -9 q4 -7 14 -11 m7 -2 9 -3" fill="none" stroke="#9b8973" stroke-width="2.2"/>
      {#if oil>0}
        <ellipse cy="26" rx={71*Math.sqrt(oil)} ry={34*Math.sqrt(oil)} fill="#d5b258" stroke="#a88b4c" stroke-width="1.5"/>
        <g transform="translate(0 23) scale({Math.sqrt(oil)})" stroke="#f7dc86" stroke-width="1.6" fill="none">
          <path d="M-51 -6 q5 -6 21 -10 M33 -13 q13 2 19 6"/>
          {#if heat>0}<path opacity={Math.min(1,heat)} transform="translate({1.8*Math.sin(p*32)} 0)" d="M-47 1q8 -3 13 -.5t11 -1m19 4q6 -3 12 -1.5t11 -1.1"/>{/if}
        </g>
      {/if}
    </g>
    <g transform="translate(0 82)" stroke="#535052" stroke-width="1.3">
      <rect x="-16" y="-6" width="32" height="12" rx="5" fill="#8c8d89"/>
      <path d="M-10 -.5l1.5 -1.5 M0 -5v1.5 M10 -.5l-1.5 -1.5" stroke="#e1e2d9"/>
      <circle r="5.1" cy="1" fill="#48474b"/><path d="M0 1v-3.7" transform="rotate({mix(-66,65,part(heat,0,1.3))} 0 1)" stroke="#eedcbd" stroke-width="1.6"/>
    </g>
  </g>
{/snippet}

{#snippet foam(x:number,y:number,hot:number)}
  {#if hot>0}<g transform="translate({x} {y})" opacity={hot} fill="#f2d48a" stroke="#fff0c2" stroke-width="1.15">
    {#each bubbleSites as b,i (b)}
      {@const f=(p*8+i*.23)%1}
      <ellipse cx={b[0]*(1+.17*f)} cy={b[1]*(1+.13*f)-3*f} rx={.75+1.6*f} ry={.56+1.04*f} fill-opacity=".55" opacity={1-.58*f}/>
    {/each}
  </g>{/if}
{/snippet}

{#snippet rack(x:number,y:number,k:number)}
  <g transform="translate({x} {y}) scale({k} {k})"><Rack/></g>
{/snippet}

{#snippet drainer(x:number)}
  <g transform="translate({x} {paperY+3}) scale(.75 1.76)">{@render plate()}</g>
  <g transform="translate({x+1} {paperY+4}) rotate(-4) scale(.99 1.78)">{@render paper()}</g>
  <g transform="translate({x} {paperY}) scale(.97 1.88)">{@render paper()}</g>
{/snippet}

{#snippet stain(x:number,y:number,amount:number)}
  {#if amount>0}<g transform="translate({x} {y+1}) scale({Math.sqrt(amount)})" opacity=".77" stroke="none" fill="#d0bd8a">
    <path d="M-24 0q1 -6 8 -8q6 -3 13 .3q9 -1 16 -2q8 1 6 6q-4 5 -12 7q-6 5 -13 3q-16 5 -18 -6Z"/>
    <ellipse cx="20" cy="4" rx="2.5" ry="1.4"/>
  </g>{/if}
{/snippet}

{#snippet drips(x:number,y:number,f:number)}
  {#each [-9,3,7] as dx,i (dx)}
    {@const drop=part(f,.20+i*.105,.43+i*.108)}
    {#if drop>0 && drop<1}<ellipse cx={x+dx} cy={y+6+13*drop*drop} rx="1.05" ry={1.8+drop*.5} fill="#d9b560" stroke="none" opacity={1-drop}/>{/if}
  {/each}
{/snippet}

{#snippet cleanGrip(x:number,y:number,pinch:number,angle=0)}
  <g transform="translate({x+11} {y-2-12*(1-pinch)}) rotate({angle}) scale(.73)" opacity={Math.min(1,4*pinch)}>
    {@render tongs(1-pinch)}
    <rect x="37" y="-60" width="14" height="23" rx="6" transform="rotate(39 44 -49)" fill="#83bbb2" stroke="#375951"/>
    <circle cx="44" cy="-52" r="2" fill="#cde3d5" stroke="none"/>
  </g>
{/snippet}

{#snippet checkTemperature(insert:number)}
  {#if insert>0}
    <!-- The probe enters the meaty lobe, left of the narrow joint. -->
    <g transform="translate({checkX-17} {checkY-3}) translate(-171 -134)" opacity={Math.min(1,4*insert)}>
      {@render thermometer(.75+.17*insert,'74°C')}
    </g>
  {/if}
{/snippet}

<defs><clipPath id="{id}-mouth"><ellipse rx="72.2" ry="33.8"/></clipPath></defs>

{#if step===7}
  {@const frame=ease(p,0,.24)}
  {@const size=mix(1,.51,frame)}
  {@const x=mix(175,63,frame)}
  {@const y=mix(142,101,frame)}
  {@const pour=.30*part(p,.22,.71)}
  {@const oil=ease(pour,.065,.201)}
  {@const heat=.70*ease(p,.61,.90)}
  {@render rack(x,y,size)}
  {#each wings as w (w)}<g transform="translate({x+w.rx*size} {y+w.ry*size}) rotate({w.a}) scale({1.08*size})">{@render wing(id,1,1,1)}</g>{/each}
  <g transform="translate({234*(1-frame)} 0)">{@render pan(oil,heat)}</g>
  {#if p>=.22 && pour<.30}<g transform="translate({cx-159} {cy+24-120})" opacity={ease(p,.22,.245)}>{@render oilBottle(pour)}</g>{/if}
  <!-- Side section: the dashed half-capacity mark stays above the actual oil line. -->
  <g transform="translate(64 45)" opacity={ease(p,.31,.43)} stroke-linejoin="round">
    <path d="M-29 -14l4 28q1 4 6 4h38q5 0 6 -4l4 -28" fill="#645c51" stroke="#e2d4b8" stroke-width="2.7"/>
    {#if oil>0}<path d="M{-20-4*oil} {15-13*oil}q20 -.9 {40+8*oil} 0L22 14q0 2 -5 2h-34q-5 0 -5 -2Z" fill="#ddbb64" stroke="none"/>{/if}
    <path d="M-30 0H32" stroke="#f1e4c7" stroke-width="1.35" stroke-dasharray="3 3"/>
    <text x="37" y="4.5" font-size="13" font-family="sans-serif" fill="#eee3ce" stroke="none">½</text>
  </g>
{:else if step===8}
  {@const time=3*part(p,.035,.67)}
  {@render rack(63-136*ease(p,.69,.89),101,.51)}
  {@render pan(1,.70)}
  {#each wings as w,i (w)}
    {@const f=part(time-i)}
    {@const load=ease(f,.11,.86)}
    {@const x=mix(63+w.rx*.51,toOil(i),load)}
    {@const y=mix(101+w.ry*.51,oilY(i),load)-30*Math.sin(Math.PI*load)}
    {@const brown=ease(p,.29+i*.21,.80+i*.071)}
    <g transform="translate({x} {y}) rotate({w.a+11*Math.sin(Math.PI*load)}) scale({mix(.551,.89,load)})">{@render wing(id,1,1,1,brown)}</g>
    {@render foam(x,y,ease(load,.94,1))}
    {#if f>0 && f<1}{@render grip(x,y,ease(f,.01,.11)-ease(f,.86,1))}{/if}
  {/each}
{:else if step===9}
  {@const arrival=ease(p,0,.16)}
  {@const time=3*part(p,.155,.75)}
  {@render pan(1,.70*(1-ease(p,.75,.80)))}
  {@render drainer(paperX-144*(1-arrival))}
  {#each wings as w,i (w)}{@render stain(paperX+w.tx,paperY+w.ty,ease(time,i+.87,i+1)*(.73+.27*ease(p,.75,.98)))}{/each}
  {#each wings as w,i (w)}
    {@const f=part(time-i)}
    {@const load=ease(f,.1,.88)}
    {@const x=mix(toOil(i),paperX+w.tx,load)}
    {@const y=mix(oilY(i),paperY+w.ty,load)-33*Math.sin(Math.PI*load)}
    {@render foam(toOil(i),oilY(i),1-ease(load,0,.12))}
    <g transform="translate({x} {y}) rotate({w.a}) scale(.89)">{@render wing(id,1,1,1,1)}</g>
    {#if f>0 && f<1}{@render drips(x,y,f)}{@render grip(x,y,ease(f,.01,.1)-ease(f,.88,1))}{/if}
  {/each}
  <g transform="translate(22 -12)" opacity={ease(p,.80,.85)}>{@render timer('≥ 10 min',part(p,.85,.99))}</g>
{:else if step===10}
  {@const high=ease(p,.035,.20)}
  {@const time=3*part(p,.18,.57)}
  {@const clear=ease(p,.62,.80)}
  {@const lift=ease(p,.72,.82)}
  {@const insert=ease(p,.824,.925)}
  {@render pan(1,1.30*high)}
  {@render drainer(paperX-150*clear)}
  {#each wings as w (w)}{@render stain(paperX+w.tx-150*clear,paperY+w.ty,1)}{/each}
  {#each wings as w,i (w)}
    {@const f=part(time-i)}
    {@const load=ease(f,.10,.9)}
    {@const lifted=i===2?lift:0}
    {@const x=mix(mix(paperX+w.tx,toOil(i),load),checkX,lifted)}
    {@const y=mix(mix(paperY+w.ty,oilY(i),load)-27*Math.sin(Math.PI*load),checkY,lifted)-43*Math.sin(Math.PI*lifted)}
    {@const gold=ease(p,.37+i*.103,.694+i*.033)}
    <g transform="translate({x} {y}) rotate({w.a}) scale({.89+.31*lifted})">{@render wing(id,1,1,1,1,gold)}</g>
    {@render foam(toOil(i),oilY(i),ease(load,.94,1)*(1-lifted))}
    {#if f>0 && f<1}{@render grip(x,y,ease(f,0,.10)-ease(f,.9,1))}{/if}
    {#if i===2 && p>.68}
      {@const pinch=ease(p,.68,.72)}
      {@render cleanGrip(x,y,pinch,55)}
    {/if}
  {/each}
  {@render checkTemperature(insert)}
{:else if step===11}
  {@const arrive=ease(p,0,.10)}
  {@const time=3*part(p,.085,.48)}
  {@const clear=ease(p,.51,.64)}
  {@const serve=3*part(p,.64,.925)}
  {@const centre=ease(p,.925,1)}
  {@const dx=mix(211,160,centre)}
  {@const dy=126}
  {@const size=mix(.97,1.30,centre)}
  <g transform="translate({235*clear} 0)">{@render pan(1,1.30*(1-ease(p,.48,.51)))}</g>
  {#if clear>0}<g transform="translate({dx+160*(1-clear)} {dy}) scale({size} {1.52*size})">{@render plate()}</g>{/if}
  {@render drainer(paperX-145*(1-arrive)-145*centre)}
  {#each wings as w,i (w)}
    {@const order=(i+1)%3}
    {@render stain(paperX+w.tx-145*centre,paperY+w.ty,ease(time,order+.9,order+1)*(.7+.3*ease(p,.48,.64)))}
  {/each}
  {#each wings as w,i (w)}
    {@const order=(i+1)%3}
    {@const f=part(time-order)}
    {@const drain=ease(f,.10,.90)}
    {@const plating=part(serve-i)}
    {@const place=ease(plating,.08,.91)}
    {@const x=mix(mix(i===2?checkX:toOil(i),paperX+w.tx,drain),dx+w.rx*.81*size,place)}
    {@const y=mix(mix(i===2?checkY:oilY(i),paperY+w.ty,drain),dy+w.ry*1.52*size,place)-22*Math.sin(Math.PI*drain)-31*Math.sin(Math.PI*place)}
    {@const k=mix(mix(i===2?1.20:.89,.89,drain),size*1.14,place)}
    {#if i!==2}{@render foam(toOil(i),oilY(i),1-ease(drain,0,.13))}{/if}
    <g transform="translate({x} {y}) rotate({w.a}) scale({k})">{@render wing(id,1,1,1,1,1)}</g>
    {#if i===2 && f<1}
      {@const pinch=1-ease(f,.90,1)}
      {@render cleanGrip(x,y,pinch,55*(1-drain))}
    {:else if f>0 && f<1}{@render cleanGrip(x,y,ease(f,.01,.10)-ease(f,.90,1))}{/if}
    {#if f>0 && f<1}{@render drips(x,y,f)}{/if}
    {#if plating>0 && plating<1}{@render cleanGrip(x,y,ease(plating,.01,.08)-ease(plating,.91,1))}{/if}
  {/each}
  {@render checkTemperature(1-ease(p,0,.085))}
{/if}
