<svelte:options namespace="svg" />
<script lang="ts">
  import { board, ease, mix } from './ZucchiniKitchen.svelte';
  import { tin, mound, paddle, block } from './SushiFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const slices=[-55,-19,17,53];
  const heaps=[[-50,-3],[-25,3],[0,-4],[26,1],[52,-2]];
</script>

{#snippet lining(seat:number, back:number, front:number)}
  {@const y=-48*(1-seat)}
  {@const far=mix(-53,9,back)}
  {@const near=mix(51,-19,front)}
  <g transform="translate(0 {y})" stroke-width="1.25">
    <path d="M-89 {far+2} L-62 {far-3} L-19 {far} L27 {far-2} L78 {far+1} L72 -16 L{-76+2*seat} -16Z" fill="#d5ece8" fill-opacity=".37" stroke="#b6cfd0"/>
    <path d="M-74 {far+6} l13 2 17 -2 m69 -1 31 1" stroke="#ecf7f1" fill="none"/>
    <path d="M-81 -17 L70 -17 L82 16 L-80 17Z" fill="#d3e6e1" fill-opacity=".38" stroke="#b9d1cf"/>
    <path d="M-78 -15 l8 {17*seat} 10 {4*seat} m126 -20 -6 {20*seat} m-126 11 7 -10" fill="none" stroke="#eff9ed"/>
    <path d="M-80 16 L82 15 L91 {near-2} L66 {near+2} L34 {near-1} L5 {near+3} L-31 {near} L-65 {near+3} L-88 {near-1}Z" fill="#cfe4e4" fill-opacity=".37" stroke="#aec7c9"/>
    <path d="M-79 {near-4} l8 -3 13 3 m72 -1 16 -2 m26 1 11 -3" fill="none" stroke="#f2f8f2"/>
  </g>
{/snippet}
{#snippet salmon(t:number)}
  {#each slices as x,i (x)}
    {@const f=ease(t,i*.16,.41+i*.16)}
    <g transform="translate({mix(-54+i*27,x,f)} {mix(-72-i%2*4,0,f)-11*Math.sin(f*Math.PI)}) rotate({(-10+i*7)*(1-f)})">
      <path d="M-19 -13 Q-9 -15 0 -13 Q11 -14 18 -13 L24 11 Q15 14 4 12 Q-9 14 -20 12 Q-22 4 -19 -2Z" fill={i%2?'#ed9377':'#f3a286'} stroke="#ba7059" stroke-width="1.25"/>
      <path d="M-13 -12 Q-17 -5 -8 3 L-5 12 M-2 -12 Q-6 -4 3 2 L7 12 M10 -12 Q6 -4 15 3 L20 11" fill="none" stroke="#ffe0bd" stroke-width="2.2"/>
    </g>
  {/each}
{/snippet}
{#snippet layer(thickness:number)}
  <path d="M-76 -12 L68 -13 L77 10 L76 {14+thickness} Q63 {17+thickness} 52 {15+thickness} L-73 {15+thickness} L-78 10Z" fill="url(#{id}-rice)" stroke="#c2b89e" stroke-width="1.4"/>
  <path d="M-76 9 Q-57 14 -33 10 Q-6 13 16 11 Q40 12 75 9" stroke="#cdbfa3" fill="none" stroke-width="1.4"/>
{/snippet}
{#snippet topFilm(back:number,front:number)}
  {#if back>0}<path d="M-80 -19 L74 -19 L{80+4*back} {-19+34*back} L48 {-20+34*back} L15 {-18+34*back} L-26 {-20+34*back} L-79 {-18+34*back}Z" fill="#d2e7e7" fill-opacity=".46" stroke="#a8c3c4" stroke-width="1.35"/>{/if}
  {#if front>0}<path d="M-79 16 L82 16 L{79-7*front} {16-34*front} L38 {18-34*front} L4 {16-34*front} L-36 {17-34*front} L-76 {15-34*front}Z" fill="#d0e4e6" fill-opacity=".43" stroke="#a8c3c4" stroke-width="1.35"/><path d="M-68 {13-23*front} l24 -2 14 2 m47 -4 27 -3 14 1" fill="none" stroke="#f3faf6" stroke-width="1.6" opacity={front}/>{/if}
{/snippet}

{#if step===18}
  {@const drop=ease(p,.08,.56)}
  {@const fit=ease(p,.45,.92)}
  <g transform="translate(160 110)">{@render tin()}
    <g transform="translate(0 {-2*(1-drop)}) scale({1+.09*(1-drop)} {1-.23*(1-drop)})">{@render lining(drop,0,0)}</g>
    {#if fit>0}<path d="M-77 -15 l8 {19*fit} 14 4 m104 -2 12 -4 7 -17" fill="none" stroke="#e9f4ed" stroke-width="2" opacity={fit}/>{/if}
  </g>
{:else if step===19}
  <g transform="translate(160 110)">{@render tin()}{@render lining(1,0,0)}{@render salmon(p)}</g>
{:else if step===20}
  {@const deposit=ease(p,.035,.56)}
  {@const press=ease(p,.53,.9)}
  <g transform="translate(160 110)">{@render tin()}{@render lining(1,0,0)}{@render salmon(1)}
    {#each heaps as pos,i (pos)}
      {@const f=ease(deposit,.1*i,.59+.1*i)}
      <g transform="translate({mix(-46+i*22,pos[0],f)} {mix(-54-i%2*9,pos[1],f*f)}) scale(1 {1-.36*press})" opacity={1-ease(press,.4,.86)}>{@render mound(0,0,20,13)}</g>
    {/each}
    {#if press>0}<g opacity={ease(press,.01,.58)}>{@render layer(1)}</g>{/if}
    {#if p>.45 && p<.99}<g transform="translate({mix(-59,61,press)} {-29*(1-ease(p,.45,.56))-3+2*Math.sin(press*18)-23*ease(p,.89,.98)}) rotate({34-6*Math.cos(press*18)}) scale(.84)" opacity={ease(p,.45,.5)-ease(p,.91,.99)}>{@render paddle()}</g>{/if}
  </g>
{:else if step===21}
  {@const back=ease(p,.025,.31)}
  {@const front=ease(p,.27,.54)}
  {@const second=ease(p,.52,.73)-ease(p,.85,.98)}
  <g transform="translate(160 110)">{@render tin()}{@render lining(1,back,front)}{@render salmon(1)}{@render layer(1-second)}{@render topFilm(back,front)}
    {#if p>.49 && p<.99}<g transform="translate({12*(1-second)} {-76+37*second}) scale(.9 .92)" opacity={ease(p,.49,.59)-ease(p,.90,.99)}>{@render tin()}</g>{/if}
  </g>
{:else if step===22}
  {@const tip=ease(p,.04,.48)}
  {@const lift=ease(p,.53,.91)}
  {@render board()}
  <g transform="translate({160-17*tip} {mix(110,121,tip)-21*Math.sin(tip*Math.PI)})">
    {#if tip>.48}<g transform="scale(1 {Math.max(.025,-Math.cos(tip*Math.PI))})">{@render block(id)}<path d="M-82 -9 L-70 -25 L76 -25 L82 -10 L82 18 H-82Z" fill="#d1e5e4" fill-opacity=".25" stroke="#bdd3d4" stroke-width="1.6"/><path d="M-71 -12 l9 -7 33 -1 m41 31 42 -2" fill="none" stroke="#f4f9ef" stroke-width="1.7"/></g>{/if}
    <g transform="translate({46*lift} {-102*lift}) rotate({-9*lift}) scale(1 {Math.cos(tip*Math.PI)})" opacity={1-ease(lift,.80,1)}>
      {@render tin()}
      {#if tip<.5}{@render layer(1)}{@render topFilm(1,1)}{:else}<path d="M-86 -19 L72 -20 L85 19 H-85Z" fill="#9cafb0" stroke="#6e8586"/><path d="M-72 -12 L63 -13 L72 11 L-71 12Z" fill="none" stroke="#c9d6d1" stroke-width="1.5"/>{/if}
    </g>
  </g>
{/if}
