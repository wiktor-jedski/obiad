<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';

  let { step, progress:p }: { step:number; progress:number } = $props();
  const id=$props.id();
  const cloves=[122,223];
  const rows=[-31,-20,-12,-4,4,11,18];
  const cols=[-25,-15,-7,0,7,14,24];
  const strips=rows.slice(0,-1), stripsX=cols.slice(0,-1);
  const notches=['M-6 -30 Q-5 -23 -17 -16 Q-32 -2 -17 13 Q-9 19 -5 14 Q-15 0 -7 -12Z','M-6 -30 Q9 -28 18 -13 Q26 2 17 10 Q7 18 -4 15 Q-16 0 -6 -15Z'];
  const laneCount=strips.length-1, crossCount=stripsX.length-1;
  const mince=sites(strips.length*stripsX.length);
  const slit=$derived(laneCount*part(p,.045,.36));
  const cross=$derived(cloves.length*crossCount*part(p,.385,.955));
  function bladeX(k:number){ return cloves[Math.floor(k/crossCount)]+cols[1+k%crossCount]; }
</script>

{#if step===5}
  <g transform="translate(145 56) scale(.56 .74)">{@render board()}</g>
  <g transform="translate(-2 -15) scale(.64 .74)"><OnionPrep action="peel" progress={part(p,.015,.52)} /></g>
  {#each [212,264] as x,i (x)}
    {@const f=part(p,.49+.22*i,.74+.22*i)}
    <g transform="translate({x} 153) scale(.78)">
      {@render whole('garlic')}
      {#each notches as path,side (path)}
        {@const free=ease(f,.07+.22*side,.59+.27*side)}
        <g transform="translate({(side?19:-16)*free} {-30*free-8*Math.sin(free*Math.PI)}) rotate({(side?39:-41)*free}) scale(1 {1-.44*free})">
          <path d={path} fill={side?'#d8bba6':'#be9583'} stroke="#9e7a68" stroke-width="1.4" />
          <path d={side?'M-1 -24 Q14 -10 12 4':'M-10 -15 Q-22 -1 -14 10'} fill="none" stroke="#eed8be" stroke-width="1.6" />
        </g>
      {/each}
      {#if f>0 && f<1}<g opacity={ease(f,0,.06)-ease(f,.85,1)}><ChefKnife transform="translate({-12+29*ease(f,0,.66)} {-4-31*ease(f,.18,.85)}) scale({i?-1:1} 1) rotate(-39) scale(.55) translate(48 22)" /></g>{/if}
    </g>
  {/each}
{:else if step===6}
  <OnionPrep action="dice" progress={p} />
{:else if step===7}
  {@render board()}
  <defs>
    <g id="{id}-clove" stroke="#af946d">{@render whole('garlic')}</g>
    {#each strips as y,r (y)}{#each stripsX as x,c (x)}
      <clipPath id="{id}-cell-{r}-{c}"><rect {x} {y} width={cols[c+1]-x} height={rows[r+1]-y} /></clipPath>
    {/each}{/each}
  </defs>
  {#each cloves as x,h (x)}
    {#each strips as y,r (y)}
      {@const slitAt=.04+.65*(x+22-78)/(261-78)}
      {@const opened=ease(slit,Math.min(r,laneCount-1)+slitAt,Math.min(r,laneCount-1)+slitAt+.12)}
      {@const dy=(r===laneCount?2:-(laneCount-r)*2)*opened}
      {#each stripsX as left,c (left)}
        {@const cut=h*crossCount+Math.min(c,crossCount-1)}
        {@const free=ease(cross,cut+.51,cut+.85)}
        {@const bit=mince[(r*stripsX.length+c)*7%mince.length]}
        {@const cx=(left+cols[c+1])/2}
        {@const cy=(y+rows[r+1])/2}
        <g transform="translate({x+(-29+32*bit.x-cx)*free} {130+mix(dy,11+14*bit.y-cy,free)}) rotate({(bit.angle+(h?13:-13))*free} {cx} {cy})">
          <use href="#{id}-clove" clip-path="url(#{id}-cell-{r}-{c})" />
        </g>
      {/each}
    {/each}
  {/each}
  {#if p<.375}
    {@const k=Math.min(laneCount-1,Math.floor(slit))}
    {@const f=slit-k}
    {@const slide=part(f,.04,.69)-ease(f,.73,1)}
    {@const rise=Math.sin(Math.PI*part(f,.69,1))}
    <g opacity={1-ease(p,.36,.375)}>
      <ChefKnife transform="translate({mix(78,261,slide)} {130+mix(rows[k+1],rows[Math.min(k+2,laneCount)],ease(f,.73,1))-23*rise}) scale(-.54 .54) translate(48 22)" />
    </g>
  {:else if p<.99}
    {@const k=Math.min(2*crossCount-1,Math.floor(cross))}
    {@const f=cross-k}
    {@const press=ease(f,.06,.51)-ease(f,.58,.82)}
    <g opacity={ease(p,.375,.385)-ease(p,.955,.99)}>
      <ChefKnife transform="translate({mix(bladeX(k),bladeX(Math.min(k+1,2*crossCount-1)),ease(f,.82,1))} {87+64*press}) rotate(-92) scale(.58) translate(48 22)" />
    </g>
  {/if}
{/if}
