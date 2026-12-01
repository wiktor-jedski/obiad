<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import MeltButter from './SweetPastaWithTwarog.svelte';
  import { board, bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { wetMark } from './TarbesSaladFood.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { garnish } from './PotatoSaladFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { bird, pan } from './ChickenWithHerbsFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const grains=sites(18);
  const parsley=sites(24);
  const trims=[
    {x:41,y:-6,x2:44,y2:6,dx:25,dy:-12,tail:true},
    {x:-29,y:35,x2:-7,y2:40,dx:-45,dy:-11,tail:false},
  ];
  const pats=[[-28,-9],[-8,14],[36,19]];
</script>

{#snippet rawBoard()}<g class="raw-board">{@render board()}</g>{/snippet}
{#snippet excess(tail:boolean)}
  {#if tail}
    <path d="M38 -7 Q47 -8 52 -4 Q59 -.5 64 -.5 Q61 6 54 8 Q45 10 39 5Z" fill="#ebc5a5" stroke="#a77e66"/>
    <path d="M44 -3 q9 0 13 3" fill="none" stroke="#ffe2ba" stroke-width="2.3"/>
  {:else}
    <path d="M-30 33 Q-20 38 -7 37 Q-4 42 -10 46 Q-14 50 -18 46 Q-23 51 -26 45 Q-34 46 -32 40Z" fill="#f0d7a4" stroke="#b89b72"/>
    <path d="M-29 40 q2 -3 6 1 q3 -4 7 0" fill="none" stroke="#fff0c8" stroke-width="2.3"/>
  {/if}
{/snippet}
{#snippet trim()}
  {@const t=2*part(p,.035,.94)}
  {@render rawBoard()}
  <g transform="translate(150 112) scale(1.34 1.05)">
    {@render bird(id)}
    {#each trims as v,i (v)}
      {@const f=t-i}
      {@const cut=ease(f,.16,.60)}
      {@const away=ease(f,.61,.90)}
      {@const x=mix(v.x,v.x2,cut)}
      {@const y=mix(v.y,v.y2,cut)}
      <!-- Sweep through the root; the cut side then slides clear of the bird. -->
      <clipPath id="{id}-attached{i}">{#if v.tail}<rect x="35" y={mix(-10,12,cut)} width="37" height="25"/>{:else}<rect x={mix(-35,-3,cut)} y="29" width="37" height="25"/>{/if}</clipPath>
      <clipPath id="{id}-loose{i}">{#if v.tail}<rect x="35" y="-10" width="37" height={22*cut}/>{:else}<rect x="-35" y="29" width={32*cut} height="25"/>{/if}</clipPath>
      {#if cut<1}<g clip-path="url(#{id}-attached{i})">{@render excess(v.tail)}</g>{/if}
      {#if cut>0}<g transform="translate({v.dx*away} {v.dy*away}) rotate({(v.tail?-20:14)*away} {x} {y})"><g clip-path="url(#{id}-loose{i})">{@render excess(v.tail)}</g></g>{/if}
    {/each}
  </g>
  {#each trims as v,i (v)}
    {@const f=t-i}
    {#if f>=0 && f<.99}
      {@const cut=ease(f,.16,.60)}
      {@const x=150+1.34*mix(v.x,v.x2,cut)}
      {@const y=112+1.05*mix(v.y,v.y2,cut)}
      <g opacity={1-ease(f,.77,.99)}><ChefKnife transform="translate({x} {y-33*(1-ease(f,0,.16))-34*ease(f,.60,.91)}) rotate({v.tail?-57:173}) scale(.70) translate(48 22)"/></g>
    {/if}
  {/each}
{/snippet}

{#snippet dry()}
  {@const t=3*part(p,.025,.97)}
  {@render rawBoard()}
  <g transform="translate(150 112) scale(1.34 1.05)">
    {@render bird(id)}
    {#each pats as [x,y],i (x)}
      <g opacity={1-ease(t-i,.36,.48)}>{@render wetMark(x-7,y+3)}{@render wetMark(x+4,y-4)}</g>
    {/each}
  </g>
  {#each pats as [x,y],i (x)}
    {@const f=t-i}
    {#if f>=0 && f<1}
      {@const contact=ease(f,.04,.36)-ease(f,.57,.91)}
      <g transform="translate({150+1.34*x+10*(1-contact)} {112+y-40*(1-contact)}) rotate({-14+i*10}) scale(.64 {.90-.27*contact})" opacity={ease(f,-.03,.12)-ease(f,.86,1)}>
        {@render towel(ease(t,.35,2.52))}
        <path d="M-31 -8 l4 2 -1 3 m14 -5 4 2 -1 3 m14 -5 4 2 -1 3 m14 -5 4 2 -1 3 M-23 4 l4 2 m16 -2 4 2 m16 -2 4 2" fill="none" stroke="#d5cbb6" stroke-width="1.1"/>
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet loosen()}
  {@const breast=ease(p,.08,.36)-.44*ease(p,.42,.56)}
  {@const thigh=ease(p,.51,.79)-.39*ease(p,.84,.97)}
  {@render rawBoard()}
  <g transform="translate(150 112) scale(1.34 1.05)">
    {@render bird(id,{breast,thigh})}
    <!-- Show the lift of the skin itself, with no hand or substitute cutting tool. -->
    {#each [0,1] as i (i)}
      {@const f=part(p,i?.52:.08,i?.84:.40)}
      {#if f>0 && f<1}<g transform="translate({i?20:17} {i?22:0}) rotate({i?21:-8})" opacity={Math.sin(Math.PI*f)} stroke="#987959" stroke-width="1.7" fill="none"><path d="M-10 {-8-6*f} q8 -4 15 -3 m-13 -2 q5 -2 9 -2"/></g>{/if}
    {/each}
  </g>
{/snippet}

{#snippet mixButter()}
  {@const stir=ease(p,.63,.94)}
  {@const angle=4.5*Math.PI*stir}
  <MeltButter step={3} progress={1}/>
  {#each parsley as leaf (leaf.i)}
    {@const scoop=leaf.i%2}
    {@const f=part(p,.015+scoop*.133,.167+scoop*.133)}
    {@const pour=ease(f,.29+.012*(leaf.i%8),.70+.013*(leaf.i%8))}
    {@const x=mix(132+17*scoop+7*leaf.x,145+14*scoop+12*leaf.x,pour)}
    {#if f>0}
      <g transform="translate({mix(x,160+43*leaf.x+3*Math.sin(angle)*leaf.y,stir)} {mix(mix(75+3*leaf.y,111+4*leaf.y,pour*pour),112+7*leaf.y,stir)}) rotate({leaf.angle+75*stir}) scale(.39)">{@render garnish(1)}</g>
    {/if}
  {/each}
  {#each [0,1] as j (j)}
    {@const f=part(p,.015+j*.133,.167+j*.133)}
    {#if f>0 && f<1}<g transform="translate({132+17*j} 78) rotate({54*ease(f,.22,.59)}) scale(.72)" opacity={ease(f,0,.12)-ease(f,.76,1)}>{@render spoon()}</g>{/if}
    {@const shake=part(p,.31+j*.14,.47+j*.14)}
    {#if shake>0 && shake<1}<g opacity={ease(shake,0,.12)-ease(shake,.83,1)}>{@render shaker(145+j*30,j===1,shake)}</g>{/if}
    {#each grains as g (g.i)}
      {@const fall=part(shake,.08+.025*g.i,.37+.025*g.i)}
      {#if fall>0}<ellipse cx={mix(145+30*j+g.x*9,160+42*g.x,stir)} cy={mix(mix(63,112+5*g.y,fall*fall),112+7*g.y,stir)} rx={j?1.35:1.55} ry="1" fill={j?'#504638':'#fff3d4'} stroke={j?'none':'#cfbd94'} stroke-width=".45"/>{/if}
    {/each}
  {/each}
  {#if p>.58 && p<.99}
    {@const contact=ease(p,.59,.65)-ease(p,.93,.99)}
    <g opacity={Math.min(1,contact*4)}><WoodenSpoon x={160+39*Math.sin(angle)} y={112+6*Math.cos(angle)-31*(1-contact)} angle={26+16*Math.sin(angle)}/></g>
  {/if}
{/snippet}

{#snippet rub()}
  {@const place=ease(p,.015,.27)}
  {@const under=ease(p,.36,.52)}
  {@const sweep=ease(p,.67,.91)}
  {@const bx=mix(150,155,place)}
  {@const by=mix(112,111,place)-26*Math.sin(Math.PI*place)}
  {@const breast=.56+.44*ease(p,.31,.40)-ease(p,.50,.63)}
  {@const thigh=.61+.39*ease(p,.44,.49)-ease(p,.54,.64)}
  <g transform="translate({-327*place} 0)">{@render rawBoard()}</g>
  <g transform="translate({324*(1-place)} 0)">{@render pan(0)}</g>
  <g transform="translate({bx} {by}) scale({mix(1.34,.99,place)} {mix(1.05,.80,place)})">{@render bird(id,{breast:Math.max(0,breast),thigh:Math.max(0,thigh),inside:under,coat:sweep})}</g>
  {#if p>.24 && p<.99}
    {@const show=ease(p,.24,.31)-ease(p,.93,.99)}
    <g transform="translate(66 60) scale(.43)" opacity={show}>{@render bowl()}<ellipse rx="55" ry="12" fill="#e6b951" stroke="#c39941"/>{#each parsley as leaf (leaf.i)}<path d="M-2 0 l3 -1" transform="translate({leaf.x*50} {9*leaf.y}) rotate({leaf.angle})" stroke="#69814b" stroke-width="3.2"/>{/each}</g>
    {@const into=ease(p,.31,.39)}
    {@const leg=ease(p,.43,.50)}
    {@const brush=ease(p,.53,.67)}
    {@const underX=mix(170,179,leg)}
    {@const underY=mix(116,132,leg)}
    {@const x=mix(mix(66,underX,into),113+86*sweep,brush)}
    {@const y=mix(mix(58,underY,into)-16*Math.sin(Math.PI*into),107+8*Math.sin(3*Math.PI*sweep),brush)-17*Math.sin(Math.PI*brush)}
    {@const tucked=ease(p,.355,.395)-ease(p,.426,.46)+ease(p,.471,.498)-ease(p,.524,.558)}
    <clipPath id="{id}-under-skin"><rect x="-21" y="-72" width="44" height={84-16*tucked}/></clipPath>
    <g transform="translate({x+36*ease(p,.91,.99)} {y-32*ease(p,.91,.99)}) rotate({-28+46*sweep}) scale(.67)" opacity={show}>
      <g clip-path="url(#{id}-under-skin)">{@render brushHead()}<path d="m-10 2 3 1 4 -1 3 2 6 -1" stroke="#d5ae4d" stroke-width="3" fill="none"/></g>
    </g>
  {/if}
{/snippet}

{#if step===3}{@render trim()}
{:else if step===4}{@render dry()}
{:else if step===5}{@render loosen()}
{:else if step===7}{@render mixButter()}
{:else if step===8}{@render rub()}
{:else if step===9}
  {@const tension=ease(p,.37,.77)}
  {@const knot=ease(p,.03,.95)}
  {@render pan(0)}
  <g transform="translate(155 111) scale(.99 .8)">{@render bird(id,{coat:1,tie:tension,knot})}</g>
  {#if p<.90}
    {@const loops=ease(p,.08,.40)}
    {@const ends=ease(p,.41,.83)}
    <g transform="translate(210 111)" fill="none" opacity={1-ease(p,.71,.90)}>
      {#each [-1,1] as s (s)}
        {@const y=s*(23-16*tension)}
        {@const d=`M${-8*(1-loops)} ${y} Q${11+9*loops} ${y+s*6} ${26+13*(1-ends)} ${s*(28-17*ends)} T${54-37*ends} ${s*(34-28*ends)}`}
        <path {d} stroke="#aa8c68" stroke-width="3.1"/><path {d} stroke="#fff1cd" stroke-width="1.6"/>
      {/each}
    </g>
  {/if}
{/if}

<style>
  .raw-board :global([fill='#dfb889']) { fill: #dfa198 }
  .raw-board :global([fill='#a6774e']) { fill: #a16360 }
</style>
