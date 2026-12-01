<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import OnionWedges from './RoastedPumpkinWithFetaAromatics.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { potato } from './PierogiFood.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { shower, towel } from './RatatouilleFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { wetMark } from './TarbesSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const potatoes=[{x:88,s:.91},{x:217,s:1.23}];
  const strips=[-17,-6,5,16];
  const sides=[-1,1];
</script>

{#if step===9}
  {@const t=8*part(p,.012,.43)}
  {@const into=ease(p,.452,.54)}
  {@const across=ease(p,.55,.68)}
  {@const move=ease(p,.69,.79)}
  {@const inSink=into-move}
  {@const pat=ease(p,.8,.86)-ease(p,.87,.90)+ease(p,.90,.94)-ease(p,.958,1)}
  <g opacity={1-into}>{@render board()}</g>
  {#if inSink>0}<g opacity={inSink}>{@render basin()}<g transform="translate(154 127) scale(1.09 .98)">{@render colander()}</g></g>{/if}
  {#if move>0}<g transform="translate(156 128) scale(1.99 1.72)" opacity={move}>{@render towel(0)}</g>{/if}
  {#each potatoes as sp,h (sp)}
    {@const x=mix(sp.x,129+48*h,inSink)}
    {@const size=mix(sp.s,.61+.12*h,inSink)}
      {@const wet=ease(p,.55+h*.059,.605+h*.058)*(1-ease(p,.84+h*.06,.865+h*.075))}
    <g transform="translate({x} {117-19*Math.sin(Math.PI*into)-22*Math.sin(Math.PI*move)}) scale({size})">
      {@render potato()}
      <mask id="{id}-skin{h}"><rect x="-38" y="-26" width="77" height="54" fill="white" stroke="none"/>
        {#each strips as y,j (y)}<rect x="-37" y={y-6} width={75*ease(t-4*h-j,.05,.66)} height="12.1" fill="black" stroke="none"/>{/each}
      </mask>
      {#if t<4*h+3.68}<g mask="url(#{id}-skin{h})">{@render potato(true)}</g>{/if}
      {#each strips as y,j (y)}
        {@const f=t-4*h-j}
        {@const stroke=ease(f,.05,.66)}
        {@const drop=ease(f,.66,.97)}
        {#if stroke>0 && into<1}<g transform="translate({mix(-33+68*stroke,19+3*j,drop)} {mix(y,28+3*j,drop)}) rotate({-21+drop*(30+10*j)})" opacity={1-into}><path d="M0 0 q-6 7 -12 2 t-12 1 q-3 5 -9 3" fill="none" pathLength="1" stroke-dasharray="{stroke} 2" stroke="#a9784c" stroke-width="3.4"/></g>{/if}
        {#if f>0 && f<1}<g transform="translate({-35+69*stroke} {y-2-9*ease(f,.72,1)}) rotate(51) scale(.93)">{@render peeler()}</g>{/if}
      {/each}
      {#if wet>0}<g opacity={wet}>{@render wetMark(-14,-4)}{@render wetMark(4,8)}{@render wetMark(13,-8)}</g>{/if}
    </g>
  {/each}
  {#if inSink>0}<g opacity={inSink}>{@render shower(127+53*across,52,48,ease(p,.535,.555)-ease(p,.679,.7))}</g>{/if}
  {#if move>0 && p<.995}<g transform="translate({mix(88,217,ease(p,.866,.91))} {75+42*pat}) rotate({-6+8*pat}) scale(.89 {1.15-.21*pat})" opacity={ease(p,.78,.81)-ease(p,.957,.995)}>{@render towel(ease(p,.84,.945))}</g>{/if}
{:else if step===10}
  {@const t=4*part(p,.025,.94)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@render board()}
  <defs>
    <g id="{id}-potato">{@render potato()}</g>
    <clipPath id="{id}-outline"><path d="M-34 2 C-35 -13 -24 -22 -12 -20 C-4 -19 -2 -23 10 -22 C25 -22 36 -11 35 4 C34 17 21 22 9 21 C-5 20 -15 25 -26 17 Q-34 13 -34 2Z"/></clipPath>
  </defs>
  {#each potatoes as sp,h (sp)}
    {@const split=ease(t,h+.53,h+.91)}
    <g transform="translate({sp.x} 118) scale({sp.s})">
      {#each sides as sign,i (sign)}
        {@const quarter=h===1?ease(t,i+2.60,i+2.94):0}
        {#each sides as row,r (row)}
          <clipPath id="{id}-quad{h}-{i}-{r}"><rect x={i?0:-38} y={r?0:-27} width="38" height="27"/></clipPath>
          <g transform="translate({sign*10*split} {row*6*quarter}) rotate({sign*5*split+row*sign*7*quarter})" clip-path="url(#{id}-quad{h}-{i}-{r})">
            <use href="#{id}-potato"/>
            <g clip-path="url(#{id}-outline)">
              {#if split>0}<path d="M0 -23 Q{sign*10*split} -3 0 23Z" fill="#fff0c6" stroke="#bea268" stroke-width="1"/>{/if}
              {#if quarter>0}<path d="M0 0 Q{sign*17} {row*8*quarter} {sign*37} 0Z" fill="#fff2cd" stroke="#bea268" stroke-width="1"/>{/if}
            </g>
          </g>
        {/each}
      {/each}
    </g>
  {/each}
  {#if p<.99}
    <g opacity={1-ease(p,.94,.99)}>
      {#if k<2}
        {@const down=ease(f,.07,.53)-ease(f,.59,.85)}
        <ChefKnife transform="translate({potatoes[k].x} {mix(78,120+23*potatoes[k].s,down)}) rotate(-104) scale(.62) translate(48 22)"/>
      {:else}
        {@const right=k===3}
        {@const sweep=ease(f,.12,.60)}
        {@const tipX=right?274-45*sweep:204-45*sweep}
        <ChefKnife transform="translate({tipX} {118-24*(1-ease(f,.01,.12))-28*ease(f,.72,.92)}) rotate(-3) scale(.57) translate(48 22)"/>
      {/if}
    </g>
  {/if}
{:else if step===11}
  {@const change=ease(p,.31,.38)}
  <defs>
    <filter id="{id}-layers" color-interpolation-filters="sRGB">
      <feColorMatrix values="1.05 0 0 0 0  0 1.60 0 0 -.58  0 1.35 0 0 -.34  0 0 0 1 0"/>
    </filter>
  </defs>
  <g class="red-onion" style:--layer-filter={'url(#'+id+'-layers)'}>
    {#if change<1}<g opacity={1-change}><OnionPrep action="peel" progress={part(p,.01,.31)}/></g>{/if}
    {#if change>0}<g opacity={change}><OnionWedges step={8} progress={part(p,.38,.99)}/></g>{/if}
  </g>
{/if}

<style>
  /* Keep the established peeling and wedge cuts; only this cultivar's skin and flesh change. */
  .red-onion :global([fill='#ae7143']), .red-onion :global([fill='#ae7348']) { fill:#84465e }
  .red-onion :global([fill='#ce9257']) { fill:#a65972 }
  .red-onion :global([stroke='#e6b878']) { stroke:#ce95a5 }
  .red-onion :global([fill='#f0e6ba']) { fill:#ce98b0 }
  .red-onion :global([stroke='#c1b282']) { stroke:#a56c89 }
  .red-onion :global([fill='#f3e7bf']), .red-onion :global([fill='#e2d3ab']) { fill:#f3dbe5;stroke:#9b6781 }
  .red-onion :global([stroke='#caba91']) { stroke:#ba86a2 }
  /* The shared wedges stamp the yellow onion with <use>; colour the stamps themselves. */
  .red-onion :global(use[href$='-face']), .red-onion :global(use[href$='-bulb']) { filter:var(--layer-filter) }
</style>
