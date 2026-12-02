<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, spoon, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const centers=[104,218], halves=[0,1], rows=[102,143], sign=[-1,1];
  const axis=(x:number)=>2.6-.0026*(x+3)**2;
  const shape='M-39 -1 Q-42 -9 -32 -11 Q-19 -12 0 -7 Q22 -1 42 -6 Q29 4 14 7 Q-7 12 -23 8 Q-35 5 -39 -1Z';
  const core='M-37 -4Q-35 -10 -27 -8Q-15 -4 -1 -2Q19 2 34 -3Q20 5 7 6Q-15 8 -31 1Z';
  const edges=[-44,-29,-20,-11,-2,7,16,25,34,44];
  const offsets=[-25,-2,2,25];
  const band=(d:number,back:boolean)=>Array.from({length:19},(_,j)=>{const x=back?45-j*5:-45+j*5;return `${x} ${axis(x)+d}`}).join('L');
  const strips=offsets.slice(1).map((off,r)=>`M${band(offsets[r],false)}L${band(off,true)}Z`);
  const pieces=sites((edges.length-1)*strips.length).sort((a,b)=>a.x-b.x);
</script>

{#snippet pod(open=false)}
  <path d={shape} fill={open?'#89b464':'#528c48'} stroke="#3b6b3b" stroke-width="1.7"/>
  {#if open}<path d={core} fill="#bed191" stroke="#98b36c" stroke-width="1.1"/>
  {:else}<path d="M-34 -6Q-21 -10 -5 -4M1 -3q13 5 22 2" stroke="#a4be78" stroke-width="2.3" fill="none"/>{/if}
{/snippet}
{#snippet stalk()}<path d="M-35 -8q-8 0 -13 -10l-4 1q2 12 16 15l4 4 2 -7Z" fill="#6c8444" stroke="#506337" stroke-width="1.35"/>{/snippet}
{#snippet pith()}<path d="M-33 -5Q-16 -2 0 2Q16 5 27 1Q12 8 -1 5Q-18 2 -33 -2Z" fill="#f2e7af" stroke="#c8ba81" stroke-width=".9"/>
  {#each [-27,-20,-12,-6,3,11,19] as x,i (x)}<ellipse cx={x} cy={axis(x)+(i%2?2:-2)-1} rx="2.2" ry="1.45" fill="#ffecb3" stroke="#bda875" stroke-width=".6"/>{/each}
{/snippet}
{#if step===12}
  {@const slit=2*part(p,.02,.28)}
  {@const cut=2*part(p,.28,.40)}
  {@const scrape=4*part(p,.40,.73)}
  {@const shift=ease(p,.72,.83)}
  {@const rinse=ease(p,.81,.855)-ease(p,.94,.98)}
  {#if shift<1}<g opacity={1-shift}>{@render board()}</g>{/if}
  {#if shift>0}<g opacity={shift}>{@render basin()}<g transform="translate(161 129) scale(1.12 .89)">{@render sieve()}</g></g>{/if}
  {#each centers as cx,j (cx)}
    {@const open=ease(slit-j,.66,.98)}
    <g transform="translate({cx} 122)">
      {#each halves as h (h)}
        {@const i=j*2+h}
        {@const cy=(rows[h]-122)*open}
        {@const remove=ease(scrape-i,.13,.69)}
        {@const trimContact=.09+.51*(rows[h]-72)/83}
        {@const trimmed=ease(cut-j,trimContact,trimContact+.19)}
        {@const x=mix(0,(161-cx)*.49,shift)}
        {@const y=mix(cy,1+7*sign[h]+3*j,shift)}
        <g transform="translate({x} {y}) scale({1-.34*shift} {1-.23*shift})">
          {#if open<1}<clipPath id="{id}-wall{j}-{h}"><path d="M-57 -13L-40 -6Q-6 7 13 3Q32 0 46 -7V{sign[h]*30}H-57Z"/></clipPath>
            <g clip-path="url(#{id}-wall{j}-{h})" opacity={1-open}>{@render pod()}{@render stalk()}</g>
          {/if}
          {#if open>0}<g opacity={open}>{@render pod(true)}</g>{/if}
        </g>
        {#if open>0 && shift<1}
          <g transform="translate({-12*trimmed} {cy-10*trimmed}) rotate({-14*trimmed} -36 -5)" opacity={open*(1-shift)}>{@render stalk()}</g>
          <g transform="translate({-35*remove} {cy+sign[h]*11*remove}) rotate({sign[h]*12*remove})" opacity={open*(1-shift)}>{@render pith()}</g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if p<.285}
    {@const k=Math.min(1,Math.floor(slit))}
    {@const f=slit-k}
    {@const run=part(f,.09,.66)}
    {@const x=-40+84*run}
    <g opacity={ease(f,.005,.085)-ease(f,.71,.96)}><ChefKnife transform="translate({centers[k]+x} {122+axis(x)-16*(1-ease(f,0,.09))}) rotate(174) scale(.46) translate(48 22)"/></g>
  {:else if p<.405}
    {@const k=Math.min(1,Math.floor(cut))}
    {@const f=cut-k}
    <g opacity={ease(f,0,.05)-ease(f,.76,.98)}><ChefKnife transform="translate({centers[k]-35} {72+83*part(f,.09,.60)}) rotate(-103) scale(.46) translate(48 22)"/></g>
  {:else if p<.735}
    {@const k=Math.min(3,Math.floor(scrape))}
    {@const f=scrape-k}
    {@const s=ease(f,.13,.69)}
    <g transform="translate({centers[Math.floor(k/2)]+22-92*s} {rows[k%2]+sign[k%2]*10*s-17*(1-ease(f,0,.13))}) rotate(14) scale(.55)" opacity={ease(f,0,.1)-ease(f,.72,1)}>{@render spoon()}</g>
  {/if}
  {#if shift>0}<g opacity={shift}>{@render shower(164-34*Math.cos(2*Math.PI*part(p,.82,.955)),41,78,rinse)}
    {#each [-32,-13,4,22,32] as x,i (x)}{@const d=(p*7+i*.24)%1}<ellipse cx={160+x} cy={160+14*d} rx="1.5" ry="3.1" fill="#a8d4db" stroke="none" opacity={rinse*Math.sin(Math.PI*d)}/>{/each}</g>{/if}
{:else if step===13}
  {@const slit=8*part(p,.015,.42)}
  {@const cross=16*part(p,.44,.965)}
  {@render board()}
  <defs><g id="{id}-pep">{@render pod(true)}</g>
    {#each strips as path,r (path)}<clipPath id="{id}-strip{r}"><path d={path}/></clipPath>{/each}
    {#each edges.slice(1) as right,c (right)}<clipPath id="{id}-dice{c}"><rect x={edges[c]} y="-23" width={right-edges[c]} height="47"/></clipPath>{/each}
  </defs>
  {#each centers as x,j (x)}{#each rows as y,h (y)}
    {@const base=2*(2*j+h)}
    <g transform="translate({x} {y})">
      {#each strips as path,r (path)}
        {@const gap=r===0?-3.4*ease(slit,base+.70,base+.99):r===2?3.4*ease(slit,base+1.70,base+1.99):0}
        {#each edges.slice(1) as right,c (right)}
          {@const contact=j*8+Math.min(c,7)+.09+.59*(y+gap+axis(right)+offsets[r+1]*.4-81)/85}
          {@const free=ease(cross,contact,contact+.22)}
          {@const dx=(edges[c]+right)/2}
          {@const dy=axis(dx)+(r-1)*5}
          {@const piece=pieces[c*strips.length+r]}
          <g transform="translate({mix(dx,49*piece.x,free)} {mix(dy+gap,19*piece.y,free)}) rotate({piece.angle*1.8*free}) translate({-dx} {-dy})" clip-path="url(#{id}-dice{c})"><use href="#{id}-pep" clip-path="url(#{id}-strip{r})"/></g>
        {/each}
      {/each}
    </g>
  {/each}{/each}
  {#if p<.43}
    {@const k=Math.min(7,Math.floor(slit))}
    {@const f=slit-k}
    {@const dx=mix(-42,45,part(f,.09,.70))}
    <g opacity={ease(f,0,.09)-ease(f,.71,.96)}><ChefKnife transform="translate({centers[Math.floor(k/4)]+dx} {rows[Math.floor(k/2)%2]+axis(dx)+offsets[k%2+1]}) rotate(172) scale(.45) translate(48 22)"/></g>
  {:else if p<.98}
    {@const k=Math.min(15,Math.floor(cross))}
    {@const f=cross-k}
    {@const down=part(f,.09,.68)-ease(f,.70,.90)}
    <g opacity={ease(f,0,.08)-ease(f,.9,1)}><ChefKnife transform="translate({centers[Math.floor(k/8)]+edges[1+k%8]} {81+85*down}) rotate(-103) scale(.57) translate(48 22)"/></g>
  {/if}
{/if}
