<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { cuts, film } from './BrownStewChickenFood.svelte';
  import { seasoning } from './ChickenHandiFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { chicken } from './ChickenMandiFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const cloves=[83,133,183,233], xs=[-18,-10,-3,4,11,18], ys=[-29,-18,-10,-3,4,13];
</script>

{#snippet marinate()}
  {@const salt=part(p,.01,.17)}
  {@const spice=part(p,.18,.35)}
  {@const oil=part(p,.35,.47)}
  {@const turn=part(p,.47,.69)}
  {@const wave=Math.sin(turn*Math.PI*4)}
  {@const wrap=ease(p,.68,.77)}
  {@const cabinet=ease(p,.69,.79)}
  {@const stow=ease(p,.77,.91)}
  {@const shut=ease(p,.92,.99)}
  {@const x=mix(155-67*cabinet,216,stow)}
  {@const y=mix(117,121,stow)-18*Math.sin(stow*Math.PI)}
  {@const k=mix(1.34-.32*cabinet,.31,stow)}
  {#if cabinet>0}<g opacity={cabinet} transform="translate({94*(1-cabinet)} 0)">
    <clipPath id="{id}-cabinet"><rect x="150" y="7" width="127" height="181"/></clipPath>
    <g clip-path="url(#{id}-cabinet)">{@render fridge()}</g>
  </g>{/if}
  <g transform="translate({x} {y}) scale({k}) rotate({2.3*wave})">
    {@render bowl()}
    {#each cuts as c,i (c)}
      {@const local=ease(turn,i*.075,.52+i*.075)}
      {@const flip=Math.sin(Math.PI*local)}
      {@const yellow=.14*ease(spice,.45,1)+.86*local}
      <g transform="translate({c.x+4*wave} {c.y-11*flip}) rotate({c.a+16*flip}) scale(.83 {.72*(1-.65*flip)})">{@render chicken(id,i,yellow,0)}</g>
    {/each}
    {#if turn<.99}<g transform="translate(-160 -120)" opacity={1-ease(turn,.07,.63)}>
      {@render seasoning('salt',salt,134,119,0)}
      {#if p>=.18}{@render seasoning('turmeric',spice,176,118,0)}{/if}
    </g>{/if}
    {#if p>=.35 && oil<1}<g transform="translate(-160 -120)">{@render oilBottle(.31*oil)}</g>{/if}
    {#if turn>0 && turn<1}
      {@const reach=ease(turn,0,.14)-ease(turn,.86,1)}
      <g opacity={reach} transform="translate({38*wave} {4-23*(1-reach)-6*Math.sin(Math.PI*turn)}) rotate({9+8*wave}) scale(.75)">{@render tongs(.14+.55*Math.abs(wave))}</g>
    {/if}
    {#if wrap>0}<g transform="translate(0 {-25*(1-wrap)})" opacity={wrap}>{@render film()}</g>{/if}
  </g>
  {#if cabinet>0}
    {@const edge=mix(310,158,shut)}
    {@const depth=12*(1-shut)}
    <g opacity={cabinet} transform="translate({94*(1-cabinet)} 0)">
      <path d="M276 60 L{edge} {60+depth} V{173+depth} L276 173Z" fill="#cbdad1" stroke="#788f8d"/>
      {#if edge>276}{#each [105,139] as h (h)}<path d="M277 {h} l{edge-278} {depth} v7 l{278-edge} {-depth}Z" fill="#e5eee0" stroke="#96afa3"/>{/each}
      {:else}<path d="M{edge+.08*(276-edge)} {77+depth} l{(276-edge)*.26} {-depth*.26}" stroke="#748c89" stroke-width="4"/>{/if}
    </g>
  {/if}
{/snippet}

{#snippet mince()}
  {@const along=4*part(p,.025,.40)}
  {@const cross=16*part(p,.43,.965)}
  {@render board()}
  <defs>
    <g id="{id}-garlic">{@render garlic()}</g>
    {#each ys.slice(0,-1) as top,r (top)}{#each xs.slice(0,-1) as left,c (left)}
      <clipPath id="{id}-cell-{r}-{c}"><rect x={left} y={top} width={xs[c+1]-left} height={ys[r+1]-top}/></clipPath>
    {/each}{/each}
  </defs>
  {#each cloves as x,j (x)}{#each ys.slice(0,-1) as top,r (top)}{#each xs.slice(0,-1) as left,c (left)}
    {@const rowHit=Math.min(3,r)+.10+.56*(x+xs[c+1]-46)/224}
    {@const dy=-(4-r)*2.1*ease(along,rowHit,rowHit+.09)}
    {@const colHit=4*j+Math.min(3,c)+.09+.55*(ys[r+1]+dy+42)/63}
    {@const cut=ease(cross,colHit,colHit+.14)}
    {@const dx=-4-(4-c)*2.5-(j+2*r+7*c)%11}
    {@const dyCut=(11*r+7*c+3*j)%29-14}
    {@const twist=(r*47+c*29+j*17)%121-60}
    <g transform="translate({x+dx*cut} {132+dy+dyCut*cut}) rotate({twist*cut} {(left+xs[c+1])/2} {(top+ys[r+1])/2})">
      {#if cut>0}<g transform="translate({.6*cut} {1.6*cut})" style:filter="brightness(.72)"><use href="#{id}-garlic" clip-path="url(#{id}-cell-{r}-{c})"/></g>{/if}
      <use href="#{id}-garlic" clip-path="url(#{id}-cell-{r}-{c})"/>
    </g>
  {/each}{/each}{/each}
  {#if p<.42}
    {@const n=Math.min(3,Math.floor(along))}
    {@const f=along-n}
    {@const reset=ease(f,.69,1)}
    <g opacity={1-ease(p,.40,.42)}><ChefKnife transform="translate({46+224*(part(f,.10,.66)-reset)} {132+mix(ys[n+1],ys[Math.min(4,n+2)],reset)-16*Math.sin(Math.PI*reset)}) rotate(-122) scale(.52) translate(48 22)"/></g>
  {:else if p<.99}
    {@const n=Math.min(15,Math.floor(cross))}
    {@const f=cross-n}
    {@const next=Math.min(15,n+1)}
    {@const reset=ease(f,.77,1)}
    <g opacity={ease(p,.42,.43)-ease(p,.965,.99)}><ChefKnife transform="translate({mix(cloves[Math.floor(n/4)]+xs[n%4+1],cloves[Math.floor(next/4)]+xs[next%4+1],reset)} {90+63*(part(f,.09,.64)-ease(f,.67,.95))}) rotate(-98) scale(.51) translate(48 22)"/></g>
  {/if}
{/snippet}
{#if step===2}{@render marinate()}{:else if step===5}{@render mince()}{/if}
