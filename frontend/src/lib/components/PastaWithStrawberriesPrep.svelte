<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { berry, cap, flesh, piece, centers, onSaucer } from './PastaWithStrawberriesFood.svelte';
  let { step, progress:p, id }:{ step:number; progress:number; id:string }=$props();
  const basket=[[-27,-10,62,.70],[-4,-13,84,.75],[25,-10,107,.72],[-39,-3,58,.65],[-16,-3,112,.78],[8,-3,71,.80],[35,-1,88,.71],[-28,3,118,.70],[-4,3,82,.70],[21,4,109,.72]];
  const trims=[[85,116],[158,132],[234,117]];
  const berries=[[83,104],[128,142]];
  const size=1.13;
  const trimStops=trims.map(([x,y])=>[x-12*size,y]);
  const bladeStops=berries.flatMap(([x,y])=>[7,-3].map(offset=>[x+size*offset,y]));
</script>

{#snippet rinse()}
  {@const wet=ease(p,.10,.20)-ease(p,.71,.82)}
  {@const slide=ease(p,.12,.43)-ease(p,.46,.74)}
  {@const cx=138+47*slide}
  {@const cy=114-5*slide}
  {@render basin()}
  {#each [-32,-17,-5,9,24] as dx,i (dx)}
    {@const f=(p*5+i*.21)%1}
    <path d="M0 -3q-3.5 4 -1 5.2q3.5 1 1 -5.2Z" transform="translate({cx+dx} {cy+42+17*f*f-Math.abs(dx)*.18})" fill="#9acdd4" stroke="#65a5b4" stroke-width=".8" opacity={ease(p,.17,.27)-ease(p,.77,.94)} />
  {/each}
  <g transform="translate({cx} {cy})">
    {@render colander()}
    <clipPath id="{id}-basket"><path d="M-59 -48h118v46Q57 9 2 11Q-54 9 -59 0Z" /></clipPath>
    <g clip-path="url(#{id}-basket)">
      {#each basket as s,i (s)}
        <g transform="translate({s[0]} {s[1]-3+wet*Math.sin(p*28+i)}) rotate({s[2]+2*wet*Math.sin(i+p*14)}) scale({s[3]})">
          {@render berry(id)}
          <path d="M-7 -6q-3 5 -.3 5.2q3.4 -.3 .3 -5.2Z M6 2q-1.6 3.2 .3 3.2q1.7 -.4 -.3 -3.2Z" fill="#e3f2e7" stroke="#a5d0ca" stroke-width=".65" opacity={ease(p,.17+i*.017,.38+i*.018)} />
        </g>
      {/each}
    </g>
  </g>
  {@render shower(160,33,48*ease(p,.08,.18),wet)}
  <g transform="translate(156 {94+wet*Math.sin(p*37)*2})" opacity={wet} stroke="#83bcc9" fill="none"><path d="m-4 -1 -6 -5 m15 4 6 -5 m-5 10 5 -2" /></g>
{/snippet}

{#snippet cuttingKnife(stops:number[][], time:number, opacity:number, scale=.64)}
  {@const n=Math.min(stops.length-1,Math.floor(time))}
  {@const f=time-n}
  {@const next=stops[Math.min(n+1,stops.length-1)]}
  {@const across=ease(f,.77,1)}
  {@const down=ease(f,.095,.48)-ease(f,.55,.77)}
  <!-- Anchor the tip to the cut plane. At .48 it has passed the bottom of the fruit. -->
  <g opacity={opacity}><ChefKnife transform="translate({mix(stops[n][0],next[0],across)} {mix(stops[n][1],next[1],across)-29+46*down}) rotate(-78) scale({scale}) translate(48 22)" /></g>
{/snippet}

{#snippet trim()}
  {@const time=3*part(p,.03,.91)}
  {@render board()}
  {#each trims as b,i (b)}
    {@const f=time-i}
    {@const separate=ease(f,.48,.75)}
    <g transform="translate({b[0]} {b[1]}) scale(1.13)">
      {#if f<.48}{@render berry(id)}
      {:else}
        {@render flesh(id,false,separate)}
        <g transform="translate({-11*separate} {-24*separate}) rotate({-21*separate} -16 0)">{@render cap(id)}</g>
      {/if}
    </g>
  {/each}
  {@render cuttingKnife(trimStops,time,1-ease(p,.86,.98))}
{/snippet}

{#snippet reserve()}
  {@const time=4*part(p,.015,.69)}
  {@const tip=ease(p,.69,.79)*14}
  {@const a=tip*Math.PI/180}
  {@const clear=ease(p,.91,.995)}
  <g transform="translate({-85*clear} {-16*clear}) rotate({tip} 193 129) translate(106 125) scale(.65 .85) translate(-160 -125)" opacity={1-clear}>{@render board()}</g>
  <g transform="translate(246 140) scale(.92 1.07)">{@render plate()}</g>
  {#each berries as b,i (b)}
    {@const first=time-2*i}
    {@const second=first-1}
    {#if second<.48}
      <g transform="translate({b[0]} {b[1]}) scale({size})">{@render flesh(id,first>=.48)}</g>
    {/if}
    {#each centers as mid,k (mid)}
      {@const f=k===2 ? first : second}
      {#if f>=.48}
        {@const split=ease(f,.48,.72)}
        {@const rawX=b[0]+size*mid+(k===2?18:k===0?-14:2)*split}
        {@const rawY=b[1]+(k===2?3:k===0?-2:0)*split}
        {@const sx=193+(rawX-193)*Math.cos(a)-(rawY-129)*Math.sin(a)}
        {@const sy=129+(rawX-193)*Math.sin(a)+(rawY-129)*Math.cos(a)}
        {@const delay=(2-k)*.021+i*.018}
        {@const move=ease(p,.754+delay,.883+delay)}
        {@const lip=ease(move,0,.60)}
        {@const drop=ease(move,.60,1)}
        {@const spot=onSaucer[3*i+k]}
        <g transform="translate({mix(mix(sx,193,lip),246+spot[0],drop)} {mix(mix(sy,129,lip),140+spot[1],drop*drop)}) rotate({tip*(1-move)+(k-1)*12*move}) scale({mix(size,.70,move)})">{@render piece(id,k,split)}</g>
      {/if}
    {/each}
  {/each}
  {@render cuttingKnife(bladeStops,time,1-ease(p,.65,.71),.53)}
{/snippet}


{#if step===1}{@render rinse()}{:else if step===2}{@render trim()}{:else if step===3}{@render reserve()}{/if}
