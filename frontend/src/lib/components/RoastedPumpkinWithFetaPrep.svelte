<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, bowl, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { pumpkin, half, pulp, cube } from './RoastedPumpkinWithFetaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const centers=[94,226];
  const columns=[-50,-14,14,50];
  const rows=[-38,-10,12,39];
  const sides=[0,1];
  const strips=[0,1,2];
  const grime=[[-24,-16,3],[-13,-22,2],[8,0,2.4],[19,19,3],[27,-7,2],[-29,13,2.5],[3,23,2]];
  const bodyClip='M-60 -34 H60 V-1 H37 L27 7 L31 17 H60 V32 H-60Z';
  const blemishClip='M60 -1 H37 L27 7 L31 17 H60Z';
</script>

{#snippet washing()}
  {@const roll=ease(p,.12,.43)-ease(p,.61,.85)}
  {@const run=ease(p,.03,.13)-ease(p,.77,.91)}
  <g transform="translate(160 140) scale(1.48 .85)">{@render bowl()}</g>
  <g transform="translate({155+15*roll} {111-3*roll}) rotate({-14+38*roll})">
    {@render pumpkin()}
    {#each grime as dirt,i (dirt)}<path d="M-1 -1 q3 -1 3 2 l-4 1Z" transform="translate({dirt[0]} {dirt[1]}) scale({dirt[2]/1.8})" stroke="none" fill="#795b33" opacity={1-ease(p,.12+i*.07,.3+i*.073)} />{/each}
  </g>
  {@render shower(148,24,49,run)}
  <g stroke="#ace1ed" fill="none" stroke-width="2.2" opacity={run}>
    {#each [0,1,2,3,4,5,6] as i (i)}
      {@const t=(p*3+i/7)%1}
      <path d="M{146+(i%2?1:-1)*(8+34*t)} {72+58*t} q{(i%2?1:-1)*2} 4 0 7" opacity={Math.sin(Math.PI*t)} />
    {/each}
  </g>
{/snippet}

{#snippet trim()}
  {@const t=part(p,.035,.94)*3}
  {@const k=Math.min(2,Math.floor(t))}
  {@const f=t-k}
  {@const cut=t>=.53}
  {@const bottom=t>=1.53}
  {@const patch=t>=2.55}
  {@const lift=ease(f,.07,.53)-ease(f,.59,.86)}
  {@render board()}
  <defs>
    <clipPath id="{id}-trim"><path d={patch?bodyClip:`M-60 ${cut?-34:-68} H60 V${bottom?32:48} H-60Z`} /></clipPath>
    <clipPath id="{id}-stem"><rect x="-60" y="-68" width="120" height="34" /></clipPath>
    <clipPath id="{id}-end"><rect x="-60" y="32" width="120" height="14" /></clipPath>
    <clipPath id="{id}-mark"><path d={blemishClip} /></clipPath>
    <g id="{id}-fruit">{@render pumpkin()}</g>
  </defs>
  <g transform="translate(158 114) rotate(-90)">
    <use href="#{id}-fruit" clip-path="url(#{id}-trim)" />
    {#if cut}
      {@const free=ease(t,.53,.9)}
      <g transform="translate({-16*free} {-30*free}) rotate({-17*free} 0 -33)"><use href="#{id}-fruit" clip-path="url(#{id}-stem)" /></g>
      <path d="M-23 -34 Q0 -42 23 -34 Q2 -30 -23 -34Z" fill="#ffb343" stroke="#bd622b" stroke-width="1.1" opacity={free} />
    {/if}
    {#if bottom}
      {@const free=ease(t,1.53,1.91)}
      <g transform="translate({-15*free} {28*free}) rotate({16*free} 0 32)"><use href="#{id}-fruit" clip-path="url(#{id}-end)" /></g>
      <path d="M-28 32 Q0 26 29 32 Q0 36 -28 32Z" fill="#ffc157" stroke="#bd622b" stroke-width="1.1" opacity={free} />
    {/if}
    {#if patch}
      {@const free=ease(t,2.55,2.95)}
      <g transform="translate({-25*free} {71*free}) rotate({58*free} 34 8)"><use href="#{id}-fruit" clip-path="url(#{id}-mark)" /></g>
      <path d="M37 -1 L27 7 31 17 Q36 10 37 -1Z" fill="#ffd16a" stroke="#c8732b" stroke-width="1.1" />
    {/if}
  </g>
  {#if k<2}
    <ChefKnife transform="translate({mix(k?190:124,k?156:190,ease(f,.84,1))} {80+63*lift}) rotate(-103) scale(.57) translate(48 22)" />
  {:else}
    {@const sweep=ease(f,.11,.57)}
    <ChefKnife transform="translate({151+25*sweep+21*ease(f,.66,.97)} {68+18*lift-22*ease(f,.68,.97)}) rotate({-18+17*sweep}) scale(-.66 .66) translate(48 22)" />
  {/if}
{/snippet}

{#snippet halving()}
  {@const turn=ease(p,.035,.22)}
  {@const down=ease(p,.22,.52)}
  {@const open=ease(p,.52,.9)}
  {@render board()}
  <defs><clipPath id="{id}-clean"><path d={bodyClip} /></clipPath></defs>
  {#each sides as s (s)}
    {@const sign=s?1:-1}
    <clipPath id="{id}-side{s}"><rect x={s?0:-54} y="-62" width="54" height="109" /></clipPath>
    <g transform="translate({158+sign*65*open} 114) rotate({-90+90*turn})">
      {#if open<1}<g transform="scale({1-.72*open} 1)" opacity={1-ease(open,.65,1)} clip-path="url(#{id}-side{s})"><g clip-path="url(#{id}-clean)">{@render pumpkin()}</g></g>{/if}
      {#if open>0}<g transform="scale({open*.94} .94)">{@render half()}{@render pulp()}</g>{/if}
    </g>
  {/each}
  <g opacity={ease(p,.12,.22)-ease(p,.55,.72)}><ChefKnife transform="translate(158 {70+78*down-60*ease(p,.55,.72)}) rotate(-104) scale(.51) translate(48 22)" /></g>
{/snippet}

{#snippet scooping()}
  {@const t=2*part(p,.025,.97)}
  {@render board()}
  {#each centers as x,i (x)}
    {@const f=part(t-i)}
    {@const approach=ease(f,.02,.28)}
    {@const travel=ease(f,.33,.79)}
    {@const lift=Math.sin(travel*Math.PI)}
    {@const seedX=mix(x,147+23*i,travel)}
    {@const seedY=mix(114,155+3*i,travel)-45*lift}
    <g transform="translate({x} 114) scale(.94)">{@render half()}{#if f<.3}{@render pulp()}{/if}</g>
    {#if t>=i && t<i+1}
      <g transform="translate({seedX+18*(1-approach)+42*ease(f,.8,.99)} {seedY-50*(1-approach)-28*ease(f,.8,.99)}) rotate({-8+18*travel+35*ease(f,.75,.9)}) scale(1.07)" opacity={1-ease(f,.85,1)}>{@render spoon()}</g>
    {/if}
    {#if f>=.3}<g transform="translate({seedX} {seedY-3*lift}) rotate({(i?28:-20)*travel}) scale({.94-.36*travel})">{@render pulp()}</g>{/if}
  {/each}
{/snippet}

{#snippet dicing()}
  {@const long=4*part(p,.02,.56)}
  {@const cross=2*part(p,.56,.98)}
  {@render board()}
  <defs><g id="{id}-clean-half">{@render half()}</g></defs>
  {#each centers as x,h (x)}
    {#each strips as c (c)}
      {@const left=ease(long,h*2+.55,h*2+.9)}
      {@const right=ease(long,h*2+1.55,h*2+1.9)}
      {@const offset=c===0?-8*left:c===1?2*left-2*right:8*right}
      {#each strips as r (r)}
        {@const center=x+offset+(columns[c]+columns[c+1])*.47}
        {@const at=r===0?.12+.61*(273-center)/226:1.12+.61*(center-47)/226}
        {@const short=ease(cross,at,at+.13)}
        {@const yshift=r===0?-8*short:r===2?9*short:0}
        <clipPath id="{id}-cell{h}{c}{r}"><rect x={columns[c]} y={rows[r]} width={columns[c+1]-columns[c]} height={rows[r+1]-rows[r]} /></clipPath>
        <g transform="translate({x+offset} {114+yshift}) scale(.94)">
          {#if short<1}<use href="#{id}-clean-half" clip-path="url(#{id}-cell{h}{c}{r})" opacity={1-short} />{/if}
          {#if short>0}<g transform="translate({(c-1)*29} {(r-1)*23}) rotate({(h*7+c*5-r*8)*short}) scale(1.36)" opacity={short}>{@render cube()}</g>{/if}
        </g>
      {/each}
    {/each}
  {/each}
  {#if p<=.56}
    {@const k=Math.min(3,Math.floor(long))}
    {@const f=long-k}
    {@const x=centers[Math.floor(k/2)]+(k%2?13:-13)}
    {@const next=Math.min(3,k+1)}
    {@const nx=centers[Math.floor(next/2)]+(next%2?13:-13)}
    <ChefKnife transform="translate({mix(x,nx,ease(f,.82,1))} {78+72*(ease(f,.04,.55)-ease(f,.6,.82))}) rotate(-103) scale(.56) translate(48 22)" />
  {:else}
    {@const k=Math.min(1,Math.floor(cross))}
    {@const f=cross-k}
    {@const sweep=part(f,.12,.73)}
    {@const approach=ease(f,0,.12)}
    {@const lift=ease(f,.76,.98)}
    {@const x=k?mix(47,273,sweep):mix(239,273,approach)-226*sweep}
    {@const y=k?mix(79,126,approach)-35*lift:mix(78,105,approach)-26*lift}
    {@const angle=k?-118:mix(-103,-60,approach)-58*lift}
    <ChefKnife transform="translate({x} {y}) rotate({angle}) scale(.56) translate(48 22)" />
  {/if}
{/snippet}

{#if step===2}{@render washing()}
{:else if step===3}{@render trim()}
{:else if step===4}{@render halving()}
{:else if step===5}{@render scooping()}
{:else if step===6}{@render dicing()}{/if}
