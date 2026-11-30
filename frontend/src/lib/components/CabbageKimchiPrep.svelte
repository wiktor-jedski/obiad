<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionSlices from './KhmerBanhXeoCuts.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';

  let { step, progress: t }: { step: number; progress: number } = $props();
  const id = $props.id();
  const quarters = [0, 1, 2, 3];
  const lanes = [0, 1, 2, 3, 4, 5, 6];
  const cloves = [80, 119, 158, 210];
  const chips = [0, 1, 2, 3, 4];
  const stalkCuts = [0, 27, 55, 83, 111, 139, 167, 193];

  function strokeState(time: number, cuts: number) {
    const n = Math.min(cuts - 1, Math.floor(time));
    const f = time - n;
    return { n, f, down: ease(f, .05, .51) - ease(f, .61, .86), travel: ease(f, .8, 1) };
  }
</script>

{#snippet head()}
  <path d="M0 -7 Q14 -12 32 -21 Q66 -42 93 -33 Q101 -38 108 -31 Q118 -33 120 -25 Q131 -26 130 -17 Q141 -15 135 -6 Q143 0 135 6 Q138 15 128 19 Q130 27 118 26 Q112 36 102 31 Q88 40 77 32 Q54 37 31 22 Q13 12 0 8Z" fill="#9cbc66" stroke="#58783e" />
  {#each [-1,1] as side (side)}
    <g transform="scale(1 {side})">
      <path d="M2 4 Q34 11 57 21 Q75 31 94 27 L105 30 Q87 35 73 30 Q55 34 31 20 Q12 11 2 8Z" fill="#ccda91" stroke="#97b567" stroke-width="1" />
      <path d="M8 3 Q46 10 70 16 T106 16 Q81 19 65 16 Q38 13 8 7Z" fill="#f0edc0" stroke="none" />
      <path d="M17 7 Q50 21 68 23 T105 25 M39 10 Q68 16 81 9 L94 5 M80 18 q12 -2 17 -8 l10 -3 M90 25 q8 -1 16 -7 l9 0 M107 16 q12 -8 19 -6 M113 22 q8 0 11 -3" fill="none" stroke="#d7e5a1" stroke-width="1.7" />
    </g>
  {/each}
  <path d="M1 -6 Q32 -8 63 -2 Q88 1 116 -3 Q90 5 64 4 Q29 4 1 7Z" fill="#f7ecc2" stroke="#b6c488" stroke-width="1.1" />
  <path d="M-2 -7 Q2 -10 6 -7 L6 7 Q3 10 -2 7Z" fill="#e6dfad" stroke="#979e71" />
{/snippet}

{#snippet aromatic(ginger: boolean)}
  {#if ginger}
    <path d="M-19 -3 q4 -9 12 -10 l3 -7 q8 -4 12 1 l-1 6 q12 -2 15 6 l-4 9 q-10 4 -14 2 q-18 5 -23 -1Z" fill="#d5b17b" stroke="#95744e" />
    <path d="M-17 -3 q4 -4 9 -3 l3 5 q-5 5 -12 1Z" fill="#f0d496" stroke="#a68854" stroke-width="1" />
    <path d="M-3 -13 l3 3 m10 -1 4 3 m-13 6 3 2" fill="none" stroke="#ac8c61" stroke-width="1.3" />
  {:else}
    <path d="M-15 1 Q-16 -9 -7 -12 Q2 -14 10 -22 Q16 -13 14 -4 Q12 7 -1 8 Q-12 9 -15 1Z" fill="#f5ebc8" stroke="#ae9c78" />
    <path d="M-8 3 Q2 1 8 -13" fill="none" stroke="#d5c293" stroke-width="1.5" />
  {/if}
{/snippet}

{#snippet root(radish: boolean)}
  {#if radish}
    <path d="M-39 -11 Q-27 -16 -3 -12 Q20 -11 39 -5 L42 5 Q28 12 -1 13 Q-27 14 -40 8Z" fill="#e9edd6" stroke="#97a080" />
    <path d="M-39 -11 Q-30 -15 -19 -13 L-17 11 Q-28 14 -40 8Z" fill="#a2ba7e" stroke="none" />
    <path d="M-29 -6 l4 1 m-3 6 4 -.6 m29 4 4 -.8 m13 -7 4 -.6" stroke="#aeb897" stroke-width="1.4" />
  {:else}
    <path d="M-42 -12 Q-20 -14 16 -8 L42 -4 L43 5 Q11 9 -16 12 L-41 12Z" fill="#ee9245" stroke="#b96932" />
    <path d="M-36 -9 l5 4 m8 -5 5 4 m12 0 6 2 M-25 5 l6 2 m27 -4 5 1" fill="none" stroke="#cf7437" stroke-width="1.4" />
  {/if}
{/snippet}

{#snippet scallions()}
  {#each quarters as i (i)}
    <g transform="translate({i % 2 * 2} {i * 8})">
      <path d="M2 0 Q1 -4 7 -4 Q20 -4 32 -3 Q55 -2 83 -4 L139 -6 Q170 -6 190 {-11 + i} Q196 {-11 + i} 190 {-7 + i} Q171 -2 141 -1 L81 2 Q51 4 24 3 Q8 6 3 3Z" fill={'url(#' + id + '-green)'} stroke="#5d8357" stroke-width="1.15" />
      <path d="M76 -3 Q114 -9 151 -11 L183 -15 Q176 -11 151 -8 L104 0Z" fill="#72a459" stroke="#4c7949" stroke-width="1" />
      <path d="M9 -1 q15 -2 30 -1" fill="none" stroke="#fff4d6" stroke-width="1.4" />
    </g>
  {/each}
{/snippet}

<g stroke="#433b2d" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 9}
    <OnionSlices onion={true} progress={t} />
  {:else}
    {@render board()}
    {#if step === 1}
      {@const time = part(t, .025, .955) * 3}
      {@const n = Math.min(2, Math.floor(time))}
      {@const f = time - n}
      {@const middle = ease(time, .68, .99)}
      {@const upper = ease(time, 1.68, 1.98)}
      {@const lower = ease(time, 2.68, 2.98)}
      <defs><g id={id + '-head'}>{@render head()}</g></defs>
      {#each quarters as i (i)}
        {@const y = i < 2 ? -10 * middle + (i ? 7 : -7) * upper : 10 * middle + (i === 2 ? -7 : 7) * lower}
          {@const exposed = i === 0 ? upper : i === 3 ? lower : middle}
        <clipPath id={id + '-q' + i}><path d={['M-4 -46 H145 V-17 L-4 -4Z','M-4 -4 L145 -17 V0 H-4Z','M-4 0 H145 V17 L-4 4Z','M-4 4 L145 17 V46 H-4Z'][i]} /></clipPath>
        <g transform="translate(77 {119+y})">
          <g clip-path={'url(#' + id + '-q' + i + ')'}><use href={'#' + id + '-head'} /></g>
          <g transform="translate(0 {i === 0 ? -4 : i === 3 ? 4 : 0}) rotate({i === 0 ? -5 : i === 3 ? 5 : 0}) scale(1 {(i < 2 ? 1 : -1) * exposed})">
            <path d="M-1 0 H134 Q110 4 84 4 Q40 5 0 2Z" fill="#ece8b2" stroke="#9eaf70" stroke-width=".8" />
            <path d="M7 1 Q58 4 105 2" fill="none" stroke="#fff1cd" stroke-width="1.1" />
          </g>
        </g>
      {/each}
      {@const x = mix(139, -2, ease(f,.04,.68)) + 141 * ease(f,.77,1)}
      {@const offset = (4 + 13 * x / 139 + 10 * middle)}
      {@const ky = n === 0 ? -offset * ease(f,.82,1) : n === 1 ? mix(-offset,offset,ease(f,.82,1)) : offset}
      <ChefKnife transform="translate({77+x} {119+ky - 15*(1-ease(f,0,.1)) - 21*ease(t,.93,1)}) rotate({n === 1 ? -5 : n === 2 ? 5 : 0}) scale(.72) translate(48 22)" />
    {:else if step === 7}
      {@const time = part(t,.025,.75)*16}
      {@const motion = strokeState(time,16)}
      {@const rock = part(t,.75,.98)}
      {#each cloves as x, h (x)}
        {@const ginger = h === 3}
        {@const width = ginger ? 45 : 34}
        {@const left = ginger ? -20 : -16}
        {@const done = Math.min(4,Math.max(0,Math.floor(time+.49)-h*4))}
        <g transform="translate({x} 131)">
          {#if done < 4}
            <clipPath id={id+'-ar'+h}><rect x={left+done*width/4} y="-29" width="53" height="42" /></clipPath>
            <g clip-path={'url(#'+id+'-ar'+h+')'}>{@render aromatic(ginger)}</g>
          {/if}
          {#each [0,1,2,3] as cut (cut)}
            {#if cut < done}
              {@const release = ease(time,h*4+cut+.51,h*4+cut+.89)}
              {#each chips as bit (bit)}
                <path transform="translate({left+(cut+.35)*width/4 + ((bit*11)%8-6)*release - 2*rock} {-7+bit*2.7 + (((bit+cut)*7)%9)*release}) rotate({bit*44}) scale({.86-.17*rock})" d="M-2.6 -.8 l2 -2 3.2 1.4 -.8 3 -3.2 .3Z" fill={ginger ? '#e5c181' : '#f6e8be'} stroke={ginger ? '#a78c57' : '#bca77e'} stroke-width=".8" />
              {/each}
            {/if}
          {/each}
        </g>
      {/each}
      {@const h = Math.floor(motion.n/4)}
      {@const c = motion.n%4}
      {@const next = Math.min(15,motion.n+1)}
      {@const hn = Math.floor(next/4)}
      {@const bx = mix(cloves[h] + (h === 3 ? -20+(c+1)*45/4 : -16+(c+1)*34/4),cloves[hn]+(hn===3 ? -20+(next%4+1)*45/4 : -16+(next%4+1)*34/4),motion.travel)}
      <ChefKnife transform={rock === 0 ? `translate(${bx} ${132-30*(1-motion.down)}) rotate(-82) scale(.71) translate(48 22)` : `translate(${mix(bx,77,rock)} ${127-16*(1-ease(rock,0,.14))}) rotate(${mix(-82,-8,ease(rock,0,.18))+9*Math.sin(rock*8*Math.PI)}) scale(.71) translate(48 22)`} />
    {:else if step === 10}
      {@const time = part(t,.025,.96)*12}
      {@const motion = strokeState(time,12)}
      {#each [0,1] as h (h)}
        {@const radish = h===1}
        {@const x = h ? 208 : 98}
        {@const y = h ? 124 : 117}
        {@const done = Math.max(0,Math.min(6,Math.floor(time+.49)-6*h))}
        <g transform="translate({x} {y})">
          {#if done < 6}
            <clipPath id={id+'-root'+h}><rect x="-45" y={done ? -14+done*4 : -18} width="91" height="36" /></clipPath>
            <g clip-path={'url(#'+id+'-root'+h+')'}>{@render root(radish)}</g>
          {/if}
          {#each lanes as i (i)}
            {#if i < done || done === 6}
              {@const d = ease(time,h*6+Math.min(i,5)+.51,h*6+Math.min(i,5)+.9)}
              <clipPath id={id+'-stick'+h+i}><rect x="-45" y={i ? -14+i*4 : -18} width="91" height={i===0 ? 8 : i===6 ? 8 : 4} /></clipPath>
              <g transform="translate({((i%3)*3-4)*d} {(-23+i*4)*d}) rotate({(i-3)*1.6*d})"><g clip-path={'url(#'+id+'-stick'+h+i+')'}>{@render root(radish)}</g></g>
            {/if}
          {/each}
        </g>
      {/each}
      {@const n = motion.n}
      {@const next = Math.min(11,n+1)}
      {@const x = mix(n<6?57:167,next<6?57:167,motion.travel)}
      {@const y = mix((n<6?117:124)-10+n%6*4,(next<6?117:124)-10+next%6*4,motion.travel)}
      <ChefKnife transform="translate({x} {y-23*(1-motion.down)}) scale(1.05) translate(48 4)" />
    {:else if step === 11}
      {@const time = part(t,.02,.95)*6}
      {@const motion = strokeState(time,6)}
      {@const done = Math.min(6,Math.floor(time+.49))}
      <defs>
        <linearGradient id={id+'-green'}><stop offset="0" stop-color="#f5efcd" /><stop offset=".24" stop-color="#dce4bc" /><stop offset=".48" stop-color="#75a760" /><stop offset="1" stop-color="#477e4c" /></linearGradient>
        <g id={id+'-stalks'}>{@render scallions()}</g>
      </defs>
      <g transform="translate(62 111)">
        {#if done < 6}
          <clipPath id={id+'-stalkrest'}><rect x={stalkCuts[done]-.1} y="-20" width="198" height="57" /></clipPath>
          <g clip-path={'url(#'+id+'-stalkrest)'}><use href={'#'+id+'-stalks'} /></g>
        {/if}
        {#each lanes as i (i)}
          {#if i < done || done===6}
            {@const d = ease(time,Math.min(5,i)+.51,Math.min(5,i)+.9)}
            <clipPath id={id+'-stalk'+i}><rect x={stalkCuts[i]} y="-20" width={stalkCuts[i+1]-stalkCuts[i]+.1} height="57" /></clipPath>
            <g transform="translate({(-24+i*5)*d} {(i%2 ? 7 : -5)*d}) rotate({(i%2?7:-6)*d} {stalkCuts[i]} 12)">
              <g clip-path={'url(#'+id+'-stalk'+i+')'}><use href={'#'+id+'-stalks'} /></g>
              {#if i>0}{#each quarters as k (k)}<ellipse cx={stalkCuts[i]} cy={8*k-(i>4?1:0)} rx="1.2" ry="2.3" fill={i>2?'#476f40':'#c6cfa4'} stroke="#89a778" stroke-width=".9" />{/each}{/if}
            </g>
          {/if}
        {/each}
      </g>
      <ChefKnife transform="translate({62+mix(stalkCuts[motion.n+1],stalkCuts[Math.min(6,motion.n+2)],motion.travel)} {139-37*(1-motion.down)}) rotate(-89) scale(.84) translate(48 22)" />
    {/if}
  {/if}
</g>
