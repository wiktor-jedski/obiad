<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { wedge } from './ChineseTomatoEggStirFryFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const halves=[101,214];
  const bands=[[-29,-8],[-8,8],[8,29]];
  const seeds=[[-12,-13],[-14,-5],[-11,3],[10,-14],[13,-7],[11,1],[-10,13],[9,13]];
  const cutTime=$derived(part(p,.49,.963)*4);
  const stroke=$derived(Math.min(3,Math.floor(cutTime)));
  const f=$derived(cutTime-stroke);
  const opened=$derived(ease(p,.117,.219));
  function coreTime(side:number){return part(p,.227+.129*side,.35+.129*side);}
</script>

{#snippet plum()}
  <path d="M-7 -32 Q-15 -34 -21 -24 C-30 -13 -25 4 -19 18 Q-12 33 -2 35 Q3 39 9 32 C24 23 32 -4 23 -21 Q16 -35 5 -33 Q-1 -30 -7 -32Z" fill="#d9503f" stroke="#9b3c30" stroke-width="1.7"/>
  <path d="M-18 -18 q-6 10 -2 21 M10 23 q8 -8 10 -17" fill="none" stroke="#ef8062" stroke-width="2.7"/>
  <path d="M-7 -30 l4 -1 3 -2 3 2 5 1 -4 3 -8 .4Z" fill="#bc9a67" stroke="#9e754a" stroke-width=".9"/>
{/snippet}

{#snippet half()}
  <!-- The V-shaped opening in both contours stays open after the pale core lifts away. -->
  <path d="M-7 -32 L0 -18 L8 -32 Q19 -33 24 -19 Q30 1 17 24 Q10 35 1 36 Q-10 35 -17 23 Q-31 2 -24 -20 Q-18 -33 -7 -32Z" fill="#ca4732" stroke="#983d2c" stroke-width="1.5"/>
  <path d="M-7 -31.5 L0 -18 L8 -31 Q19 -30 22 -17 Q26 .5 15 21 Q8 32 .5 33 Q-9 31 -15 20 Q-25 2 -22 -16 Q-19 -29 -7 -31.5Z" fill="#f28562" stroke="#ce5b43" stroke-width="1.05"/>
  <path d="M-10 -25 C-18 -24 -21 -8 -15 7 Q-13 12 -9 14 Q-6 11 -9 4 Q-12 -4 -8 -15 Q-5 -23 -10 -25Z M11 -24 C19 -24 22 -7 15 7 Q13 12 9 14 Q5 11 8 4 Q12 -6 9 -15 Q6 -23 11 -24Z" fill="#c94e36" stroke="none"/>
  <path d="M-10 16 q0 8 7 11 M8 16 q-1 6 -4 8 M0 -13 q-3 15 1 28" fill="none" stroke="#f9b083" stroke-width="2.1"/>
  {#each seeds as [x,y],i (`${x}:${y}`)}<ellipse cx={x} cy={y} rx="1.25" ry="2.05" fill="#ffd489" stroke="none" transform="rotate({i%2?26:-18} {x} {y})"/>{/each}
{/snippet}

{#snippet core()}
  <path d="M-7 -32 Q.2 -34.5 8 -32 L0 -18Z" fill="#e6b38a" stroke="#bd8460" stroke-width=".9"/>
  <path d="M-4 -31 Q0 -33 4 -30 L0 -27Z" fill="#aa9562" stroke="none"/>
{/snippet}

{@render board()}
{#each halves as hx,s (hx)}
  {@const sign=s?1:-1}
  {@const x=mix(158,hx,opened)}
  {@const ct=coreTime(s)}
  {@const scrap=ease(ct,.68,.99)}
  <g transform="translate({x} 122)">
    {#if opened<1}
      <clipPath id="{id}-skin{s}"><rect x={s?0:-31} y="-39" width="31" height="80"/></clipPath>
      <g transform="translate({-sign*12*opened} 0)" opacity={1-opened}><g clip-path="url(#{id}-skin{s})">{@render plum()}</g></g>
    {/if}
    {#if opened>0}
      <g opacity={opened} transform="scale({.55+.45*opened} 1)">
        {#each bands as [left,right],j (left)}
          {@const cut=s*2+Math.min(j,1)}
          {@const free=ease(cutTime,cut+.61,cut+.97)}
          {@const roll=ease(free,.04,.90)}
          {@const dx=(j-1)*24*free}
          {@const dy=(j===1?4:-2)*free}
          {@const cx=(left+right)/2}
          <g transform="translate({dx} {dy})">
            {#if roll<1}
              <clipPath id="{id}-slice{s}-{j}"><rect x={left} y="-40" width={right-left} height="80"/></clipPath>
              <g clip-path="url(#{id}-slice{s}-{j})" opacity={1-roll}>{@render half()}</g>
            {/if}
            {#if roll>0}<g transform="translate({cx} 0) rotate({81+(j-1)*6}) scale(1.63 {1.04+.10*free})" opacity={roll}>{@render wedge()}</g>{/if}
          </g>
        {/each}
      </g>
      <g transform="translate({sign*32*scrap} {-8*scrap-5*Math.sin(Math.PI*scrap)}) rotate({sign*41*scrap} 0 -29)" opacity={opened}>{@render core()}</g>
    {/if}
  </g>
{/each}

{#if p<.224}
  {@const seam=ease(p,.025,.117)}
  {@const lift=ease(p,.126,.20)}
  {@const tipY=mix(85,157,seam)}
  {#if tipY>90 && opened<.98}<path d="M158 90 v{tipY-90}" stroke="#963a2d" stroke-width="1.5" opacity={1-opened}/>{/if}
  <g opacity={1-lift}><ChefKnife transform="translate(158 {tipY-43*lift}) rotate(-89) scale(.60) translate(48 22)"/></g>
{:else if p<.486}
  {@const s=Number(p>=.355)}
  {@const ct=coreTime(s)}
  {@const a=ease(ct,.06,.36)}
  {@const b=ease(ct,.36,.68)}
  {@const leave=ease(ct,.7,1)}
  {@const x=halves[s]-7+7*a+8*b}
  {@const y=90+14*a-14*b-17*(1-ease(ct,0,.06))-17*leave}
  <g opacity={ease(ct,0,.055)*(1-leave)}><ChefKnife transform="translate({x} {y}) rotate({-46-12*a+18*b}) scale(.54) translate(48 22)"/></g>
{:else if p<.997}
  {@const here=halves[stroke>>1]+(stroke%2?8:-8)}
  {@const next=Math.min(3,stroke+1)}
  {@const there=halves[next>>1]+(next%2?8:-8)}
  {@const travel=ease(f,.04,.61)}
  {@const up=ease(f,.62,.91)}
  <g opacity={ease(p,.486,.497)*(1-ease(p,.963,.997))}>
    <ChefKnife transform="translate({mix(here,there,ease(f,.91,1))} {mix(81,157,travel)-76*up}) rotate(-92) scale(.57) translate(48 22)"/>
  </g>
{/if}
