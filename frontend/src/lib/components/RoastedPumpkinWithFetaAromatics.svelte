<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep, { peeledOnion } from './OnionPrep.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { ease, mix, part, board } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const three=[0,1,2];
  const sides=[0,1];
  const halves=[96,224];
  const cloveX=[79,160,241];
  const skin=['M-6 -30 Q-5 -23 -17 -16 Q-32 -2 -17 13 Q-9 19 -5 14 Q-15 0 -7 -12Z','M-6 -30 Q9 -28 18 -13 Q26 2 17 10 Q7 18 -4 15 Q-16 0 -6 -15Z'];
  const wedgeMasks=['M-52 -44 H-24 L0 30 1 43 H-52Z','M-24 -44 H23 L0 30 1 43 0 30Z','M23 -44 H51 V43 H1 L0 30Z'];
  const cloveMasks=['M-30 -35 H-6 L.7 16 1 26 H-30Z','M-6 -35 H31 V26 H1 L.7 16Z'];
</script>

{#snippet peel()}
  <g transform="translate(-5 -3) scale(.74)"><OnionPrep action="peel" progress={part(p,0,.49)} /></g>
  <g transform="translate(75 60) scale(.77)">{@render board()}</g>
  {#each three as c (c)}
    {@const f=part(p,.44+c*.165,.64+c*.165)}
    <g transform="translate({126+c*58} 150) scale(.67)">
      {@render whole('garlic')}
      {#each sides as s (s)}
        {@const free=ease(f,s*.28+.09,s*.21+.69)}
        <g transform="translate({(s?17:-14)*free} {-26*free-8*Math.sin(free*Math.PI)}) rotate({(s?47:-48)*free}) scale(1 {1-.38*free})">
          <path d={skin[s]} fill={s?'#d5b9a2':'#bc9585'} stroke="#9b7866" stroke-width="1.3" />
          <path d={s?'M-1 -24 Q14 -10 12 4':'M-10 -15 Q-22 -1 -14 10'} fill="none" stroke="#eed8be" stroke-width="1.7" />
        </g>
      {/each}
      {#if f>0 && f<1}<ChefKnife transform="translate({-12+29*ease(f,0,.64)} {-5-29*ease(f,.19,.84)}) rotate(-39) scale(.53) translate(48 22)" />{/if}
    </g>
  {/each}
{/snippet}

{#snippet cutFace()}
  <path d="M0 -35 Q-3 -25 -15 -19 C-39 -8 -43 13 -30 25 Q-18 35 0 32 C23 35 40 22 38 6 Q36 -11 18 -20 Q6 -25 4 -35Z" fill="#f3e7bf" stroke="#ac976c" />
  <path d="M0 -27 C-4 -14 -29 -10 -28 9 Q-27 28 -2 29 M5 -25 C12 -11 31 -10 29 9 Q27 24 6 29 M0 -17 C-4 -6 -19 -5 -18 10 Q-16 20 -2 27 M4 -17 C10 -5 20 -4 19 9 Q17 20 3 27 M1 -7 Q-11 7 0 23 Q10 13 1 -7Z" stroke="#caba91" stroke-width="1.65" fill="none" />
{/snippet}

{#snippet wedges()}
  {@const open=ease(p,.23,.37)}
  {@const t=4*part(p,.38,.96)}
  {@render board()}
  <defs>
    <g id="{id}-bulb" transform="translate(-148 -115)">{@render peeledOnion()}</g>
    <g id="{id}-face">{@render cutFace()}</g>
    {#each wedgeMasks as mask,c (mask)}<clipPath id="{id}-w{c}"><path d={mask} /></clipPath>{/each}
  </defs>
  {#each halves as x,h (x)}
    <g transform="translate({mix(160,x,open)} 117)">
      {#if open<1}
        <clipPath id="{id}-bulk{h}"><rect x={h?0:-51} y="-49" width="51" height="94" /></clipPath>
        <use href="#{id}-bulb" clip-path="url(#{id}-bulk{h})" opacity={1-ease(open,.6,1)} />
      {/if}
      {#if open>0}
        {#each three as c (c)}
          {@const cut1=ease(t,h*2+.54,h*2+.88)}
          {@const cut2=ease(t,h*2+1.54,h*2+1.88)}
          {@const dx=c===0?-13*cut1:c===1?2*cut1-2*cut2:13*cut2}
          <g transform="scale({open} 1) translate({dx} {c===1?6*cut2:0}) rotate({dx*.65} 0 29)">
            <use href="#{id}-face" clip-path="url(#{id}-w{c})" />
            {#if c===0 && cut1>0}<path d="M-16 -20 L-1 29 Q-9 23 -16 -20Z" fill="#e2d3ab" stroke="#ae9a77" stroke-width="1" opacity={cut1} />{/if}
            {#if c===2 && cut2>0}<path d="M16 -20 L0 30 Q9 24 16 -20Z" fill="#e2d3ab" stroke="#ae9a77" stroke-width="1" opacity={cut2} />{/if}
          </g>
        {/each}
      {/if}
    </g>
  {/each}
  {#if p<=.38}
    {@const press=ease(p,.04,.23)-ease(p,.25,.36)}
    <g opacity={1-ease(p,.29,.38)}><ChefKnife transform="translate(160 {76+70*press}) rotate(-103) scale(.55) translate(48 22)" /></g>
  {:else}
    {@const k=Math.min(3,Math.floor(t))}
    {@const f=t-k}
    {@const press=ease(f,.04,.54)-ease(f,.61,.83)}
    {@const next=Math.min(3,k+1)}
    {@const sx=halves[Math.floor(k/2)]+(k%2?20:-20)}
    {@const nx=halves[Math.floor(next/2)]+(next%2?20:-20)}
    <ChefKnife transform="translate({mix(sx,nx,ease(f,.83,1))+(k%2?-20:20)*press} {79+68*press}) rotate({k%2?-88:-116}) scale(.57) translate(48 22)" />
  {/if}
{/snippet}

{#snippet garlic()}
  {@const t=3*part(p,.04,.94)}
  {@const k=Math.min(2,Math.floor(t))}
  {@const f=t-k}
  {@const push=ease(f,.04,.54)-ease(f,.62,.85)}
  {@render board()}
  <defs><g id="{id}-clove">{@render whole('garlic')}</g>
    {#each cloveMasks as mask,s (mask)}<clipPath id="{id}-l{s}"><path d={mask} /></clipPath>{/each}
  </defs>
  {#each cloveX as x,i (x)}
    {@const pull=ease(t,i+.54,i+.93)}
    {#each sides as s (s)}
      {@const sign=s?1:-1}
      <g transform="translate({x+sign*9*pull} {128+sign*3*pull}) rotate({sign*13*pull})">
        <use href="#{id}-clove" clip-path="url(#{id}-l{s})" />
        {#if pull>0}<path d="M-5 -28 Q{sign*10} -10 .7 15 Q-1 -5 -5 -28Z" fill="#fff7de" stroke="#cdb68e" stroke-width="1.1" opacity={pull} />{/if}
      </g>
    {/each}
  {/each}
  <ChefKnife transform="translate({cloveX[k]-7+7*push+(k<2?81*ease(f,.85,1):0)} {93+50*push}) rotate(-110) scale(.66) translate(48 22)" />
{/snippet}

{#if step===7}{@render peel()}{:else if step===8}{@render wedges()}{:else if step===9}{@render garlic()}{/if}
