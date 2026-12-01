<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { tomato } from './RatatouilleFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const fruit=[[91,101,12],[205,101,-14],[94,144,-11],[209,144,16]];
</script>

{#if step===8}
  {@render board()}
  {#each fruit as pos,i (pos)}
    {@const phase=part(p*4-i)*3}
    <g transform="translate({pos[0]} {pos[1]}) scale(.86)">
      {@render tomato(1)}
      {#each [-30,-10,10] as left,j (left)}
        {@const f=part(phase-j)}
        {@const stroke=ease(f,.10,.72)}
        {@const edge=mix(-25,25,stroke)}
        {@const shed=ease(f,.73,.97)}
        {#if stroke<1}
          <clipPath id="{id}-skin-{i}-{j}"><rect x={left} y={edge} width={j===2?24:20} height={26-edge} /></clipPath>
          <g clip-path="url(#{id}-skin-{i}-{j})">{@render tomato(0)}</g>
        {/if}
        {#if stroke>0}
          <g transform="translate({mix(left+10,38+5*j,shed)} {mix(edge,2+8*j,shed)-10*Math.sin(Math.PI*shed)}) scale(1 {stroke})">
            <path d="M-5 0Q-10 -5 -4 -9Q2 -13 -3 -17Q6 -16 3 -10Q-4 -5 3 -2Z" fill="#c75640" stroke="#984b38" stroke-width="1.2" />
          </g>
        {/if}
      {/each}
      {#if p*4>=i && p*4<i+1}
        {@const j=Math.min(2,Math.floor(phase))}
        {@const f=phase-j}
        {@const edge=mix(-25,25,ease(f,.10,.72))}
        <g transform="translate({-20+20*j} {edge-12*(1-ease(f,0,.10))-12*ease(f,.72,1)}) scale(1.17) translate(-2 -3)" opacity={1-ease(f,.75,.98)}>{@render peeler()}</g>
      {/if}
    </g>
  {/each}
{:else}
  {@render board()}
  <defs><g id="{id}-tomato">{@render tomato(1)}</g></defs>
  {#each fruit as pos,i (pos)}
    {@const tick=part(p*4-i,.035,.94)*3}
    {@const n=Math.min(2,Math.floor(tick))}
    {@const f=tick-n}
    {@const halves=ease(tick,.64,.84)}
    {@const cutY=i%2?-1:2}
    <g transform="translate({pos[0]} {pos[1]}) scale(.86) rotate({pos[2]})">
      {#each [0,1] as row (row)}
        {@const across=ease(tick,1+row+.64,1+row+.86)}
        {@const cutX=row===0?-8+i:8-i}
        {@const offset=(row?4:-4)*halves}
        {#each [0,1] as col (col)}
          <clipPath id="{id}-q-{i}-{row}-{col}"><rect x={col?cutX:-43} y={row?cutY:-40} width={col?43-cutX:43+cutX} height={row?40-cutY:40+cutY} /></clipPath>
          {@const direction=col?1:-1}
          {@const drift=(direction*(9+(i+row)%3)+(row?3:-3))*across}
          <g transform="translate({drift} {offset}) rotate({direction*(19+8*((i+row)%3))*across} {col?15:-15} {row?10:-10})">
            <g clip-path="url(#{id}-q-{i}-{row}-{col})">
              <use href="#{id}-tomato" transform="rotate({-pos[2]})" />
              {#if halves>0}
                <path d="M-23 {cutY+(row?1.3:-1.3)} Q-14 {cutY+(row?4:-4)} -3 {cutY+(row?2:-2)} T24 {cutY+(row?1:-1)}" fill="none" stroke="#d76f4f" opacity={halves} stroke-width="2.6" />
                <path d="M-16 {cutY+(row?2.1:-2.1)}l2 -.2m23 -.3 2 .3" stroke="#ffe2a4" opacity={halves} stroke-width="1.7" />
              {/if}
              {#if across>0}<path d="M{cutX+(col?1.1:-1.1)} {row?3:-17}q{col?2:-2} 7 0 14" fill="none" stroke="#e98b66" stroke-width="2.5" opacity={across} />{/if}
            </g>
          </g>
        {/each}
      {/each}
      {#if p*4>=i && p*4<i+1}
        {@const travel=ease(f,.10,.64)}
        {@const retreat=ease(f,.69,.97)}
        {@const up=1-ease(f,.012,.09)+retreat}
        {@const y=n===0?cutY: n===1?mix(-34,cutY-1,travel)-4:mix(cutY-1,30,travel)+4}
        {@const x=n===0?mix(35,-32,travel):n===1?-8+i:8-i}
        <g opacity={ease(f,.005,.075)-ease(f,.81,.975)}><ChefKnife transform="translate({x+6*up} {y-10*up}) rotate({n===0?-6:-102}) scale(.58) translate(48 22)" /></g>
      {/if}
    </g>
  {/each}
{/if}
