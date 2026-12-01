<svelte:options namespace="svg" />
<script lang="ts">
  import type { Snippet } from 'svelte';
  import ChefKnife from './ChefKnife.svelte';
  import { sprig } from './ChickenCouscousFood.svelte';
  import { board, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { ring } from './PotatoSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const garlicX=[86,159,232], herbX=[231];
  const gc=[-24,-15,-7,1,9,16,24], gr=[-31,-17,-9,-1,7,18];
  const hc=[-31,-22,-12,-2,8,18,29,35], hr=[-27,-15,-5,5,15,28];
  const stalkY=[100,113,126,139], ends=[-1,10,21,32,43,54,65,76,87,98,110];
</script>

{#snippet garlic()}{@render whole('garlic')}{/snippet}
{#snippet herbs()}
  <g transform="translate(0 -7) rotate(-12) scale(.91)">{@render sprig()}</g>
  <g transform="translate(2 10) rotate(13) scale(.88)">{@render sprig()}</g>
{/snippet}
{#snippet knife(x:number,y:number,angle:number,scale:number)}
  <ChefKnife transform="translate({x} {y}) rotate({angle}) scale({scale}) translate(48 22)" />
{/snippet}

<!-- First draw parallel cuts across the food; then cut the separated lanes crosswise. -->
{#snippet mince(food:Snippet, xs:number[], cols:number[], rows:number[], y:number, t:number)}
  {@const nx=cols.length-2}
  {@const ny=rows.length-2}
  {@const along=ny*part(t,.02,.42)}
  {@const across=xs.length*nx*part(t,.45,.96)}
  {@const x0=xs[0]+cols[0]-5}
  {@const x1=xs[xs.length-1]+cols[nx+1]+7}
  <defs>
    <g id="{id}-whole">{@render food()}</g>
    {#each rows.slice(0,-1) as top,r (top)}{#each cols.slice(0,-1) as left,c (left)}
      <clipPath id="{id}-bit-{r}-{c}"><rect x={left} y={top} width={cols[c+1]-left} height={rows[r+1]-top} /></clipPath>
    {/each}{/each}
  </defs>
  {#each xs as x,h (x)}
    {#each rows.slice(0,-1) as top,r (top)}{#each cols.slice(0,-1) as left,c (left)}
      {@const slit=Math.min(r,ny-1)+.09+.55*(x+cols[c+1]-x0)/(x1-x0)}
      {@const lane=(r-ny/2)*3*ease(along,slit,slit+.07)}
      {@const hit=h*nx+Math.min(c,nx-1)+.09+.52*(rows[r+1]+lane+41)/78}
      {@const loose=ease(across,hit,hit+.17)}
      {@const cx=(left+cols[c+1])/2}
      {@const cy=(top+rows[r+1])/2}
      {@const pileX=(c-nx/2)*10-11+((2*r+c)%5-2)*2}
      {@const pileY=((r+c*2+h)%(ny+1)-ny/2)*9+8+(c%2?2:-2)}
      <g transform="translate({x+mix(cx,pileX,loose)} {y+mix(cy+lane,pileY,loose)}) rotate({((13*r+19*c+5*h)%9-4)*12*loose}) translate({-cx} {-cy})">
        <use href="#{id}-whole" clip-path="url(#{id}-bit-{r}-{c})" />
      </g>
    {/each}{/each}
  {/each}
  {#if t>0 && t<.44}
    {@const k=Math.min(ny-1,Math.floor(along))}
    {@const f=along-k}
    {@const travel=part(f,.09,.64)-ease(f,.72,1)}
    <g opacity={ease(t,0,.02)-ease(t,.42,.44)}>{@render knife(mix(x0,x1,travel),y+mix(rows[k+1],rows[Math.min(k+2,ny)],ease(f,.72,1))-15*Math.sin(Math.PI*part(f,.68,1)),-130,.52)}</g>
  {:else if t>=.44 && t<.99}
    {@const k=Math.min(xs.length*nx-1,Math.floor(across))}
    {@const f=across-k}
    {@const next=Math.min(xs.length*nx-1,k+1)}
    {@const move=ease(f,.77,1)}
    {@const dx=mix(xs[Math.floor(k/nx)]+cols[1+k%nx],xs[Math.floor(next/nx)]+cols[1+next%nx],move)}
    {@const down=part(f,.09,.61)-ease(f,.65,.90)}
    <g opacity={ease(t,.44,.45)-ease(t,.96,.99)}>{@render knife(dx,y-41+78*down,-102,.57)}</g>
  {/if}
{/snippet}

{#snippet scallions(t:number)}
  {@const time=part(t,.03,.96)*9}
  {@const k=Math.min(8,Math.floor(time))}
  {@const f=time-k}
  <defs>
    <linearGradient id="{id}-leek"><stop stop-color="#f9f0cf"/><stop offset=".30" stop-color="#dfebbc"/><stop offset=".62" stop-color="#91b875"/><stop offset="1" stop-color="#50844c"/></linearGradient>
    <g id="{id}-stalk" stroke="#5d8050" stroke-width="1.15">
      <path d="M1 -2 Q3 -6 15 -4 Q35 -1 55 -4 Q79 -6 108 -5 Q100 -1 73 0 Q44 4 25 2 Q11 7 3 4Z" fill="url(#{id}-leek)"/>
      <path d="M54 -1 Q80 -1 106 3 Q89 5 64 2Z" fill="#74a45e"/><path d="M5 -.6 q4 -2 9 -1.6" stroke="#fff9e3" fill="none"/>
    </g>
  </defs>
  {#each stalkY as y,r (y)}
    {@const hit=.12+.48*(y-81)/69}
    {@const done=Math.min(9,Math.floor(time+1-hit))}
    <g transform="translate(56 {y})">
      {#if done<9}
        <clipPath id="{id}-remain-{r}"><rect x={ends[done]} y="-8" width="112" height="17"/></clipPath>
        <use href="#{id}-stalk" clip-path="url(#{id}-remain-{r})" />
      {/if}
      {#each ends.slice(1) as end,j (end)}
        {#if j<done || done===9}
          {@const release=ease(time,Math.min(j,8)+hit,Math.min(j,8)+hit+.23)}
          <g transform="translate({(ends[j]+end)/2+(j-4)*1.8*release} {(j%2?1:-1)*1.3*release}) rotate({(j%3-1)*11*release}) scale(1.1 1.28)">{@render ring(j<3?0:1+j%2)}</g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if t<.995}
    <g opacity={1-ease(t,.96,.995)}>{@render knife(56+mix(ends[k+1],ends[Math.min(9,k+2)],ease(f,.83,1)),81+69*(part(f,.12,.6)-ease(f,.64,.88)),-102,.57)}</g>
  {/if}
{/snippet}

{@render board()}
{#if step===1}
  {@render mince(garlic,garlicX,gc,gr,125,p)}
{:else if step===3}
  {@render scallions(part(p,0,.52))}
  {@render mince(herbs,herbX,hc,hr,122,part(p,.52,1))}
{/if}
