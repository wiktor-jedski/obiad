<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import CorePepper from './RiceWithMincedMeatAndBroccoliPrep.svelte';
  import { pepperInterior } from './RatatouilleFood.svelte';
  import { pepperFlesh } from './PaprikaCreamPorkStewFood.svelte';
  import { board, bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const walls=[-1,1], bands=[-36,-19,-9,1,11,21,36];
  const centers=[83,160,237], halves=[-1,1], cols=[-28,-8,8,28], rows=[-16,0,16];
  const fruit='M-26 0 C-28 -10 -17 -16 -4 -14 Q4 -12 13 -13 C26 -13 29 -2 23 7 C17 16 6 13 -4 15 Q-22 16 -26 0Z';
</script>

{#snippet pepper()}
  {@const move=ease(p,.34,.49)}
  {#if p>=.34}{@render board()}{/if}
  <clipPath id="{id}-discard"><ellipse cx="261" cy="114" rx="41" ry="17"/></clipPath>
  <g transform="translate({74*move} {-19*move})" opacity={1-move} display={move===1?'none':undefined}>
    <g clip-path={p>=.34?`url(#${id}-discard)`:undefined}>
      <CorePepper step={3} progress={part(p,0,.34)} />
    </g>
  </g>
  {#if p>=.34}
    {@const time=10*part(p,.49,.965)}
    <defs><g id="{id}-pepper" transform="scale(1.09 1.16)">{@render pepperFlesh()}</g></defs>
    {#each walls as side,h (side)}
      {@const cx=mix(145,99+122*h,move)}
      {@const cy=mix(117+side*24.99,124,move)}
      <g transform="translate({cx} {cy}) scale(.9765 {.756*(.08+.92*Math.abs(1-2*move))})">
        {#if move<.5}{@render pepperInterior(id,1,1)}{:else}
        {#each bands.slice(0,-1) as top,r (top)}
          {@const cut=h*5+Math.min(r,4)}
          {@const gap=ease(time,cut+.68,cut+.95)}
          <clipPath id="{id}-strip-{h}-{r}"><rect x="-58" y={top} width="120" height={bands[r+1]-top} /></clipPath>
          <g transform="translate({((r%3-1)*7)*gap} {(r-2.5)*4*gap}) rotate({((h+r)%3-1)*5*gap} 0 {(top+bands[r+1])/2})">
            <use href="#{id}-pepper" clip-path="url(#{id}-strip-{h}-{r})" />
            {#if r>0}<path d="M-23 {top+.8} Q0 {top+1.6} 23 {top+.7}" fill="none" stroke="#f3a277" stroke-width="1.3" opacity={ease(time,h*5+r-1+.68,h*5+r-1+.88)}/>{/if}
          </g>
        {/each}
        {/if}
      </g>
    {/each}
    {#if p>=.48 && p<.99}
      {@const k=Math.min(9,Math.floor(time))}
      {@const f=time-k}
      {@const h=Math.floor(k/5)}
      {@const dx=mix(h?-55:58,h?58:-55,ease(f,.08,.68))}
      <g opacity={ease(f,0,.08)-ease(f,.81,1)}><ChefKnife transform="translate({99+122*h+dx*.9765} {124+bands[k%5+1]*.756-20*ease(f,.70,.9)}) rotate({h?178:0}) scale(.59) translate(48 22)" /></g>
    {/if}
  {/if}
{/snippet}

{#snippet skin()}
  <path d={fruit} fill="#d9513d" stroke="#943b30" stroke-width="1.7"/>
  <path d="M-20 -5 q5 -8 16 -6 M14 -9 q4 0 6 3" fill="none" stroke="#fb9270" stroke-width="2.3"/>
{/snippet}
{#snippet flesh()}
  <path d={fruit} fill="#eb7653" stroke="#9b3c2d" stroke-width="1.6"/>
  <path d="M-20 -4 Q-14 -12 -3 -9 Q7 -7 16 -8 Q23 -6 21 0 Q17 10 5 8 Q-9 12 -17 7 Q-22 3 -20 -4Z" fill="#bd4733" stroke="#ee956c" stroke-width="1.8"/>
  <path d="M-18 2 q13 2 22 -2 t14 -1" stroke="#e98d62" fill="none" stroke-width="2"/>
{/snippet}
{#snippet seeds()}
  <path d="M-15 -1 Q-15 -8 -6 -6 L2 -4 Q14 -8 16 -2 Q18 4 9 5 Q3 9 -3 5 Q-11 7 -15 2Z" fill="#df8550" stroke="#c1603b" stroke-width="1"/>
  {#each [-10,-5,1,7,12] as x,i (x)}<ellipse cx={x} cy={i%2?2:-2} rx="2.2" ry="1.35" fill="#f7cb79" stroke="#ba8e4d" stroke-width=".55"/>{/each}
{/snippet}
{#snippet tomatoes()}
  {@const halving=3*part(p,.02,.22)}
  {@const scooping=6*part(p,.235,.59)}
  {@const lanes=2*part(p,.61,.725)}
  {@const cross=6*part(p,.735,.965)}
  {@render board()}
  <g transform="translate(258 64) scale(.46 .51)">{@render bowl()}</g>
  <defs>
    <g id="{id}-flesh">{@render flesh()}</g>
    <clipPath id="{id}-tomato-outline"><path d={fruit}/></clipPath>
  </defs>
  {#each centers as x,h (x)}
    {@const split=ease(halving,h+.55,h+.99)}
    {#each halves as side,r (side)}
      {@const cy=119+23*side*split}
      {@const k=h*2+r}
      {@const t=part(scooping,k,k+1)}
      {@const lift=ease(t,.28,.74)}
      {@const pulpX=mix(x,248+k%3*8,lift)}
      {@const pulpY=mix(cy,61+Math.floor(k/3)*4,lift)-24*Math.sin(lift*Math.PI)}
      <g transform="translate({x} {cy})">
        {#if split<1}
          <clipPath id="{id}-split-{k}"><rect x="-30" y={r?0:-17} width="60" height="17"/></clipPath>
          <g transform="scale(1 {1-split})" clip-path="url(#{id}-split-{k})">{@render skin()}</g>
        {/if}
        {#if split>0}<g transform="scale(1 {split})">
          {#each rows.slice(0,-1) as top,b (top)}{#each cols.slice(0,-1) as left,c (left)}
            {@const contact=r+.08+.55*(x+cols[c+1]-51)/217}
            {@const dy=(b?2.3:-2.3)*ease(lanes,contact,contact+.1)}
            {@const cut=h*2+Math.min(c,1)+.09+.52*(cy+rows[b+1]+dy-76)/92}
            {@const loose=ease(cross,cut,cut+.16)}
            {@const cx=(left+cols[c+1])/2}
            {@const cyBit=(top+rows[b+1])/2}
            <clipPath id="{id}-dice-{k}-{b}-{c}"><rect x={left} y={top} width={cols[c+1]-left} height={rows[b+1]-top}/></clipPath>
            <g transform="translate({((c-1)*6.5+(b?4:-4))*loose} {dy+((c+b+h)%3-1)*4*loose}) rotate({((b*3+c+h)%5-2)*18*loose} {cx} {cyBit})">
              <use href="#{id}-flesh" clip-path="url(#{id}-dice-{k}-{b}-{c})"/>
              {#if loose>0}<rect x={left+.6} y={top+.6} width={cols[c+1]-left-1.2} height={rows[b+1]-top-1.2} rx="1.1" fill="none" stroke="#ae4b35" stroke-width="1.2" opacity={loose} clip-path="url(#{id}-tomato-outline)"/>{/if}
            </g>
          {/each}{/each}
        </g>{/if}
      </g>
      {#if split>0}
        {#if t>0 && t<.97}
          {@const down=ease(t,.02,.25)}
          <g transform="translate({pulpX+(1-down)*9} {pulpY+2-21*(1-down)-17*ease(t,.78,.96)}) rotate({-11+8*lift}) scale(.69)" opacity={ease(t,0,.08)-ease(t,.81,.97)}>{@render spoon()}</g>
        {/if}
        <g transform="translate({pulpX} {pulpY}) scale({1-.48*lift} {split*(1-.38*lift)})">{@render seeds()}</g>
      {/if}
    {/each}
  {/each}
  {#if p<.23}
    {@const h=Math.min(2,Math.floor(halving))}
    {@const f=halving-h}
    <g opacity={1-ease(f,.58,.96)}><ChefKnife transform="translate({centers[h]+mix(30,-29,ease(f,.04,.55))} {119-18*(1-ease(f,0,.05))}) scale(.53) translate(48 22)"/></g>
  {:else if p>=.60 && p<.735}
    {@const r=Math.min(1,Math.floor(lanes))}
    {@const f=lanes-r}
    <g opacity={ease(f,0,.06)-ease(f,.72,1)}><ChefKnife transform="translate({51+217*part(f,.08,.63)} {96+r*46}) rotate(-130) scale(.55) translate(48 22)"/></g>
  {:else if p>=.735 && p<.99}
    {@const k=Math.min(5,Math.floor(cross))}
    {@const f=cross-k}
    {@const n=Math.min(5,k+1)}
    {@const blade=(j:number)=>centers[Math.floor(j/2)]+cols[1+j%2]}
    <g opacity={1-ease(p,.965,.99)}><ChefKnife transform="translate({mix(blade(k),blade(n),ease(f,.83,1))} {76+92*(part(f,.09,.61)-ease(f,.65,.87))}) rotate(-103) scale(.54) translate(48 22)"/></g>
  {/if}
{/snippet}
{#if step===5}{@render pepper()}{:else if step===6}{@render tomatoes()}{/if}
