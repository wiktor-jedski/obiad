<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Slices from './GratinPitaSlices.svelte';
  import { board, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { pepperFlesh, pepperRibbon } from './PaprikaCreamPorkStewFood.svelte';
  import { sprig } from './BeefPumpkinStewFood.svelte';
  import { piece } from './ChickenBasquaiseFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const rows=[-12,-6,0,6,12];
  const cuts=Array.from({length:11},(_,i)=>i);
  const stations=[[102,96,1.08],[224,95,1.04],[97,146,1.11],[223,147,.88]];
  const bands=[-57,-46,-35,-24,-13,-2,9,20,31,42,53,60];
</script>

{#snippet onion()}
  <path d="M-40 7 Q-39 -6 -31 -15 Q-23 -25 -7 -25 Q13 -26 28 -12 Q35 -5 40 7 Q2 18 -40 7Z" fill="#b2698e" stroke="#7c4065"/>
  <path d="M-36 6 Q-25 -22 -7 -22 Q16 -23 35 6 Q1 14 -36 6Z" fill="#e6bbc8" stroke="#965777" stroke-width="1.7"/>
  <path d="M-28 6 Q-14 -20 -1 -17 Q14 -17 27 6 M-17 7 Q-7 -10 1 -11 Q12 -10 17 7 M-6 7 Q0 -3 5 7" fill="none" stroke="#ab718b" stroke-width="2"/>
{/snippet}
{#snippet onionSlice()}
  <path d="M-3 -17 Q13 -10 12 2 Q11 13 -4 17 Q4 10 5 1 Q6 -8 -3 -17Z" fill="#e9bacc" stroke="#804664" stroke-width="1.5"/>
  <path d="M1 -12 Q14 1 1 13" fill="none" stroke="#ac6a8a" stroke-width="1.5"/>
{/snippet}
{#snippet pepper()}<g transform="scale(.82 .8)">{@render pepperFlesh()}</g>{/snippet}
{#snippet pepperSlice(i:number)}<g transform="rotate(84) scale(.83 .68)">{@render pepperRibbon(i)}</g>{/snippet}
{#snippet sausage()}
  <path d="M-36 -9 C-17 -12 1 -20 26 -18 Q39 -17 40 -9 Q42 -.5 34 4 C8 2 -7 13 -34 13 Q-40 11 -40 3 Q-41 -5 -36 -9Z" fill="#a74331" stroke="#77392d"/>
  <path d="M-26 -5 Q-11 -7 -1 -11 M7 -12 Q21 -16 29 -13" fill="none" stroke="#d77b56" stroke-width="3"/>
  <ellipse cx="-34" cy="2" rx="6" ry="10" fill="#ca674b" stroke="#7e3b2c" stroke-width="1.3"/><path d="m-36 -2 2 2 m-1 5 2 -1 m-1 -5 1 -2" stroke="#efca9b" stroke-width="1.5"/>
{/snippet}
{#snippet coin(i:number)}<g transform="rotate(83) scale(1.6 .8)">{@render piece('chorizo',i)}</g>{/snippet}
{#snippet clove()}
  <path d="M-40 1 Q-26 -2 -15 -12 Q0 -24 20 -16 Q34 -13 40 0 Q38 9 23 14 Q1 19 -15 12 Q-24 9 -34 8Z" fill="#f2dfaf" stroke="#b6996e"/>
  <path d="M-28 4 Q-8 3 6 -7 Q17 -13 26 -10" fill="none" stroke="#fff2d6" stroke-width="3"/>
{/snippet}
{#snippet garlicSlice(i:number)}<g transform="rotate(84) scale(1.9 1.42)">{@render piece('garlic',i)}</g>{/snippet}

{#snippet slicing()}
  <g transform="translate(-5 -48) scale(1.03 1.37)">{@render board()}</g>
  {#each stations as s,i (s)}
    {@const f=part(p,.01+i*.243,.24+i*.243)}
    <g transform="translate({s[0]} {s[1]}) scale({s[2]})">
      <Slices progress={f} whole={[onion,pepper,sausage,clove][i]} section={[onionSlice,pepperSlice,coin,garlicSlice][i]} count={i===3?4:5} knife={p>=.01+i*.243 && p<.24+i*.243}/>
    </g>
  {/each}
{/snippet}

{#snippet herbs()}
  {@const t=part(p,.03,.95)*10}
  {@const n=Math.min(9,Math.floor(t))}
  {@const f=t-n}
  {@const done=Math.min(10,Math.floor(t+.45))}
  {@render board()}
  <g transform="translate(166 117) scale(1.36)">
    <clipPath id="{id}-herbs"><rect x={done?bands[done]:-60} y="-24" width="124" height="50"/></clipPath>
    {#if done<10}<g clip-path="url(#{id}-herbs)">
      {#each rows as y,i (y)}<g transform="translate({i%2?1:-1} {y}) rotate({(i-2)*1.5}) scale(2.85 1.3)">{@render sprig(0)}</g>{/each}
    </g>{/if}
    {#each cuts as c (c)}
      {#if c<done || (done===10 && c===10)}
        {@const free=ease(t,Math.min(c,9)+.55,Math.min(c,9)+.88)}
        <g transform="translate({(c===10?4:-5)*free-(10-c)*1.7*ease(t,c+.7,10)} 0)">
          {#each rows as y,j (y)}
            {@const x=bands[c]+(bands[c+1]-bands[c])*.5}
            {#each [-1,1] as side (side)}<path d="M-2.1 0 q1 -2.6 4 -1.6 l-1.6 2.8Z" transform="translate({x+side*2.7} {y+side*1.65+(j-2)*.7*free}) rotate({c*28+j*36+side*15})" fill={j%2?'#617847':'#829254'} stroke="#4f6642" stroke-width=".6"/>{/each}
          {/each}
        </g>
      {/if}
    {/each}
    {#if p<.97}
      {@const x=mix(bands[n+1],bands[Math.min(10,n+2)],ease(f,.77,1))}
      <g opacity={1-ease(p,.93,.97)}><ChefKnife transform="translate({x+2.7} {-14+31*(ease(f,.04,.55)-ease(f,.64,.85))}) rotate(-89) scale(.63)"/></g>
    {/if}
  </g>
{/snippet}

{#snippet lemonFace()}
  <path d="M-42 -.7 Q-38 -8 -33 -9 Q-19 -18 3 -16 Q27 -17 37 -7 L42 -.8 Q40 4 35 6 Q18 18 -5 15 Q-25 16 -36 6Z" fill="#f3cc54" stroke="#ae8a30" stroke-width="1.4"/>
  <path d="M-37 0 Q-16 -23 24 -10 Q32 -8 36 0 Q18 17 -16 10 Q-29 9 -37 0Z" fill="#fae386" stroke="#fff1b7" stroke-width="2.3"/>
  <path d="M-35 0 Q-2 -3 34 0 M-25 -7 l9 6 -8 7 m12 -18 7 11 -7 11 m17 -24 1 13 1 12 m13 -22 -6 11 8 7" stroke="#fff4c2" stroke-width="1.5" fill="none"/>
{/snippet}
{#snippet rind()}
  <path d="M-42 -2 Q-38 -4 -36 -8 Q-31 -15 -18 -18 Q-3 -23 16 -18 Q30 -16 36 -7 L40 -4 Q47 -2 43 2 L37 5 Q26 20 2 20 Q-23 21 -34 10 L-38 6 Q-47 4 -42 -2Z" fill="#eac344" stroke="#a88b31" stroke-width="1.7"/>
  <path d="M-31 -7 Q-20 -17 -6 -16 M-1 -16 l6 .2" fill="none" stroke="#fff096" stroke-width="3.5"/><path d="m13 13 1 .1 m5 -2 1 .1 m-4 -3 1 .1" stroke="#b59d3a"/>
{/snippet}
{#snippet lemons()}
  {@render board()}
  {#each [97,223] as x,i (x)}
    {@const t=part(p,i*.48,i*.48+.48)*3}
    {@const half=ease(t,.62,.94)}
    <g transform="translate({x} 122)">
      {#each [-1,1] as s,j (s)}
        <clipPath id="{id}-outer{i}-{j}"><rect x="-48" y={s<0?-26:0} width="96" height="26"/></clipPath>
        <g transform="translate(0 {s*11*half})" opacity={1-half}><g clip-path="url(#{id}-outer{i}-{j})">{@render rind()}</g></g>
        {#if half>0}<g transform="translate(0 {s*(10+12*half)})" opacity={half}>
          {#each [-1,1] as v,k (v)}
            {@const away=ease(t,1+j+.62,1+j+.91)}
            <clipPath id="{id}-quarter{i}-{j}-{k}"><rect x="-46" y={v<0?-21:0} width="92" height="21"/></clipPath>
            <g transform="translate({v*5*away} {v*6*away}) rotate({(s*3+v*1.5)*away})">
              <g clip-path="url(#{id}-quarter{i}-{j}-{k})">{@render lemonFace()}</g>
              {#if away>0}<g transform="scale(1 {v*away})">
                <path d="M-41 0 Q-13 -2 0 -7 Q21 -4 41 0 Q0 3 -41 0Z" fill="#edc659" stroke="#cba144" stroke-width="1.2"/>
                <path d="M-28 0 L0 -5 L28 0" fill="none" stroke="#fff0a7" stroke-width="1.5"/>
              </g>{/if}
            </g>
          {/each}
        </g>{/if}
      {/each}
      {#if p>=i*.48 && t<3}
        {@const n=Math.floor(t)}
        {@const f=t-n}
        {@const y=n===0?0:n===1?-22:22}
        {@const cut=ease(f,.15,.65)}
        <g opacity={ease(f,-.03,.12)-ease(f,.75,.98)}><ChefKnife transform="translate({i?mix(-42,42,cut):mix(42,-42,cut)} {y-16*(1-ease(f,0,.15))-12*ease(f,.70,.9)}) rotate({i?161:-19}) scale(.55) translate(48 22)"/></g>
      {/if}
    </g>
  {/each}
{/snippet}
{#if step===2}{@render slicing()}{:else if step===3}{@render herbs()}{:else if step===4}{@render lemons()}{/if}
