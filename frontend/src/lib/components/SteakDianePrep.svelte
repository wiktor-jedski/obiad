<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import HerbPrep from './CottageCheeseAndFetaStuffedPeppersHerbs.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { shallot } from './ChickenParmentierFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { cuts, torn } from './SteakDianeFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const sites=[96,213], xs=[-35,-24,-14,-4,6,16,26,35], ys=[-26,-11,-3,5,13,26];
  const caps=[101,212];
  const garlic='M-23 4Q-25 -5 -17 -8Q-12 -11 -7 -8Q2 -4 13 -7Q19 -9 23 -11Q23 -2 14 4Q6 10 -7 10Q-18 11 -23 4Z';
</script>
{#snippet cloves()}
  {#each [-12,11] as y,i (y)}<g transform="translate({i?3:-3} {y}) scale({i?1.08:1})"><path d={garlic} fill="#f2e3bf" stroke="#b49770" stroke-width="1.5"/><path d="M-19 0q1 -6 8 -6M-14 7Q5 9 18 -5" fill="none" stroke="#d6c199" stroke-width="1.4"/></g>{/each}
{/snippet}
{#if step===1}
  {@const lanes=4*part(p,.035,.36)}
  {@const tick=12*part(p,.39,.945)}
  {@const pass=Math.min(11,Math.floor(tick))}
  {@const f=tick-pass}
  {@render board()}
  <defs>
    <g id="{id}-cloves">{@render cloves()}</g>
    <g id="{id}-shallot" transform="scale(1.38 1.48)">{@render shallot()}</g>
  </defs>
  {#each sites as x,i (x)}
    <g transform="translate({x} 122)">
      {#each xs.slice(0,-1) as left,col (left)}
        {#each ys.slice(0,-1) as top,row (top)}
          {@const contact=.09+.57*(32+(top+ys[row+1])/2)/66}
          {@const loose=ease(tick-i*6-Math.min(col,5),contact,contact+.19)}
          {@const slit=ease(lanes-Math.min(row,3),.12+.55*(254-x-left)/207,.22+.55*(254-x-left)/207)}
          <clipPath id="{id}-cell{i}-{col}-{row}"><rect x={left} y={top} width={xs[col+1]-left} height={ys[row+1]-top}/></clipPath>
          <g transform="translate({((col-3)*3.3+(row%3-1)*2)*loose} {(row-2)*(1.1*slit+3.1*loose)+(col%3-1)*2.8*loose}) rotate({((col*3+row*2)%7-3)*8*loose} {(left+xs[col+1])/2} {(top+ys[row+1])/2})">
            <use href="#{id}-{i?'shallot':'cloves'}" clip-path="url(#{id}-cell{i}-{col}-{row})"/>
          </g>
        {/each}
      {/each}
    </g>
  {/each}
  {#if p<.38}
    {@const r=Math.min(3,Math.floor(lanes))}
    {@const q=lanes-r}
    {@const slide=part(q,.12,.67)-ease(q,.79,1)}
    <g opacity={1-ease(p,.357,.38)}><ChefKnife transform="translate({254-207*slide} {122+ys[r+1]-26*(1-ease(q,.01,.12)+ease(q,.7,.81))}) rotate(-49) scale(.66) translate(48 22)"/></g>
  {:else if p<.987}
    {@const next=Math.min(11,pass+1)}
    {@const here=sites[Math.floor(pass/6)]+xs[pass%6+1]}
    {@const there=sites[Math.floor(next/6)]+xs[next%6+1]}
    <g opacity={ease(p,.38,.395)-ease(p,.945,.987)}><ChefKnife transform="translate({mix(here,there,ease(f,.77,1))} {90+66*(part(f,.09,.66)-ease(f,.72,.92))}) rotate(-105) scale(.62) translate(48 22)"/></g>
  {/if}
{:else if step===2}
  {@const tick=6*part(p,.06,.94)}
  {@const active=Math.min(5,Math.floor(tick))}
  {@const cap=Math.floor(active/3)}
  {@const k=active%3}
  {@const f=tick-active}
  {@const pull=ease(f,.35,.72)}
  {@const reach=ease(f,.02,.23)-ease(f,.77,.99)}
  {@render board()}
  {#each caps as cx,j (cx)}
    <g transform="translate({cx} 130) scale(1.32)">
      {#if tick<=j*3+.35}<use href="#{id}-mushroom"/>
      {:else}{#each cuts as c,i (c)}
        {@const free=ease(tick-j*3-Math.min(i,2),.35,.72)}
        <g transform="translate({c.dx*free} {c.dy*free})">
          {@render torn(id,i,0)}
          {#if free>0}<path d={['M-3 -18l2 6 -4 5 2 4','M12 -18l1 5 -4 4','M11 -4l-6 2 5 7','M-10 1l7 -4 8 1'][i]} fill="none" stroke="#edcfad" stroke-width="2.3" stroke-linecap="butt" opacity={free}/>{/if}
        </g>
      {/each}{/if}
    </g>
  {/each}
  {#if p<.98}
    <g opacity={ease(p,.015,.065)-ease(p,.94,.98)}>
      <g transform="translate({mix(caps[cap]+2,caps[Math.min(1,Math.floor((active+1)/3))]+2,ease(f,.78,1))} {135-23*(1-reach)}) rotate(-47) scale(.67)">{@render fork()}</g>
      <g transform="translate({caps[cap]+1.32*(cuts[k].x+cuts[k].dx*pull)} {130+1.32*(cuts[k].y+cuts[k].dy*pull)-32*(1-reach)}) rotate(10) scale(.71)" opacity={Math.min(1,reach*3)}>{@render tongs(1-ease(f,.17,.35)+ease(f,.73,.85))}</g>
    </g>
  {/if}
{:else if step===3}
  {@const reserve=ease(p,.86,.98)}
  <g transform="translate({160+34*reserve} {126-21*reserve}) scale({1-.18*reserve}) translate(-160 -126)"><HerbPrep progress={part(p,0,.84)}/></g>
{/if}
