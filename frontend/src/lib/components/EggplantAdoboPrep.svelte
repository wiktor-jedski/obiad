<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { whole, towel } from './RatatouilleFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { chip, wedge, season, saucer, arc } from './EggplantAdoboFood.svelte';
  import { eggSites } from './SichuanEggplantFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const edges=[-28,-17,-7,3,13,23,33,49];
  const slices=edges.slice(1);
  const prepared=[0,1,2,3,4,5,6];
  const patches=[0,1,2];
</script>

{#snippet seasonAndRest(rest:boolean)}
  {@const toss=rest?0:part(p,.51,.95)*2}
  {@const rock=Math.sin(toss*2*Math.PI)}
  {@const launch=arc(part(toss-Math.min(1,Math.floor(toss)),.13,.91))}
  {@const wet=rest?ease(p,.12,.91):0}
  <g transform="translate({155+8*rock} {122-5*launch}) rotate({-8*rock}) scale(1.13)">
    {@render bowl()}
    <ellipse rx={57*wet} ry={10*wet} cy="3" fill="#b2a778" stroke="none"/>
    {#each eggSites as pos,i (pos)}
      {@const coated=rest?1:ease(p,.23+.013*(i%6),.61+.012*(i%4))}
      <g transform="translate({pos[0]*.89+5*rock*Math.sin(i)} {pos[1]*.83-2-launch*(16+(i%5)*3)}) rotate({pos[2]*.74+rock*(i%2?25:-19)}) scale(.89)">
        {@render wedge(i,0,0,coated)}
        {#if wet>0}<g opacity={wet} stroke="#a58d64" stroke-width=".45" fill="#fff9d8"><ellipse cx={i%2?4:-5} cy="-2.7" rx="2.6" ry="1.2"/><ellipse cx={i%2?-1:4} cy="-4" rx="1.35" ry=".8"/></g>{/if}
      </g>
    {/each}
  </g>
  {#if rest}
    {@render clock(247,67,p<.52?'20 min':'2 h',p)}
  {:else}
    {@render season('sugar',part(p,.01,.205),143,117)}
    {@render season('pepper',part(p,.18,.365),166,120)}
    {@render season('salt',part(p,.345,.534),153,121)}
  {/if}
{/snippet}

{#snippet garlic()}
  {@const peel=ease(p,.08,.28)}
  {@const cuts=6*part(p,.32,.94)}
  {@const pass=Math.min(5,Math.floor(cuts))}
  {@const f=cuts-pass}
  {@const done=Math.min(6,Math.floor(cuts+.38))}
  {@render board()}
  <!-- Seven sliced cloves are staged behind the eighth, which is worked at full size. -->
  {@render saucer(145,65,1.42)}
  {#each prepared as i (i)}
    <g transform="translate({87+i*19} {64-3*Math.sin(i)}) rotate({(i%3-1)*12})">
      {#each prepared as j (j)}<g transform="translate({(j-3)*1.6} {j*.87-3}) rotate({-56+j*5}) scale(.72)">{@render chip(j)}</g>{/each}
    </g>
  {/each}
  <defs><g id="{id}-clove" transform="scale(1.59 .91) rotate(90)">{@render whole('garlic')}</g></defs>
  <g transform="translate(164 130)">
    {#if done<6}
      <clipPath id="{id}-whole"><rect x={edges[done]} y="-24" width={50-edges[done]} height="50"/></clipPath>
      <use href="#{id}-clove" clip-path="url(#{id}-whole)"/>
    {/if}
    {#each slices as edge,i (edge)}
      {#if i<done || done===6}
        {@const turn=ease(cuts,Math.min(i,5)+.62,Math.min(i,5)+.94)}
        {@const mid=(edges[i]+edge)/2}
        {@const x=mix(mid,-83+i*20,turn)}
        {@const size=[.71,.96,1.04,1,.91,.72,.52][i]}
        <clipPath id="{id}-cut{i}"><rect x={edges[i]} y="-24" width={edge-edges[i]} height="50"/></clipPath>
        <g transform="translate({x-mid} {turn*(i%2?3:6)})">
          <use href="#{id}-clove" clip-path="url(#{id}-cut{i})" opacity={1-turn}/>
          <g transform="translate({mid} 0) rotate({-73+10*turn}) scale({2.5*size} {1.8*size})" opacity={turn}>{@render chip(i)}</g>
        </g>
      {/if}
    {/each}
    <!-- The knife slips under the two papery jackets; the inner clove stays on the board. -->
    {#each [0,1] as side (side)}
      <g transform="translate({68*peel} {(side?-19:13)*peel-9*arc(peel)}) rotate({(side?-15:13)*peel})">
        <path d={side?'M-23 4 Q-27 -12 -9 -18 Q6 -24 22 -12 Q35 -5 47 -5 Q27 2 14 2 Q-6 10 -23 4Z':'M-24 0 Q-10 3 6 -4 Q29 -10 46 -5 Q26 -1 16 11 Q-3 27 -21 14Z'} fill={side?'#cfaf9b':'#dec1ac'} stroke="#a47e6d" stroke-width="1.25"/>
        <path d={side?'M-16 -6 Q2 -18 26 -6':'M-18 10 Q0 16 22 0'} fill="none" stroke="#eedacc" stroke-width="1.75"/>
      </g>
    {/each}
    {#if p<.31}<g opacity={1-ease(p,.26,.31)}><ChefKnife transform="translate({mix(19,41,peel)} {-5-30*peel-20*(1-ease(p,0,.08))}) rotate(-28) scale(.66) translate(48 22)"/></g>
    {:else if p<.98}
      {@const down=ease(f,.04,.62)-ease(f,.67,.91)}
      <g opacity={ease(p,.31,.33)-ease(p,.94,.98)}><ChefKnife transform="translate({mix(edges[pass+1],edges[Math.min(6,pass+2)],ease(f,.85,1))} {-28+51*down}) rotate(-102) scale(.70) translate(48 22)"/></g>
    {/if}
  </g>
{/snippet}

{#snippet blot()}
  {@const t=3*part(p,.035,.92)}
  {@const n=Math.min(2,Math.floor(t))}
  {@const f=t-n}
  {@const touch=ease(f,.04,.34)-ease(f,.57,.79)}
  {@render board()}
  {#each patches as k (k)}
    {@const dry=ease(t,k+.34,k+.54)}
    {#each [0,1,2,3] as j (j)}
      <g transform="translate({84+73*k+(j%2)*26} {105+19*Math.floor(j/2)+(j%2)*6}) rotate({(j%2?12:-16)+k*3}) scale(.89)">
        {@render wedge(j+k,0,0,1)}
        <g opacity={1-dry} stroke="#9c9b7a" fill="#f7f7d8" stroke-width=".65"><ellipse cx="-4" cy="-3" rx="3.4" ry="1.6"/><ellipse cx="6" cy="-1.6" rx="1.7" ry="1.2"/></g>
      </g>
    {/each}
  {/each}
  <g transform="translate({96+73*(n+Number(n<2)*ease(f,.79,1))+27*ease(p,.92,1)} {62+52*touch-27*ease(p,.92,1)}) rotate({-6+3*n}) scale(.74 {1.04-.18*touch})">
    {@render towel(ease(t,.32,.58)*.44+ease(t,1.32,1.58)*.28+ease(t,2.32,2.58)*.28)}
  </g>
{/snippet}

{#if step===2 || step===3}{@render seasonAndRest(step===3)}{:else if step===4}{@render garlic()}{:else if step===10}{@render blot()}{/if}
