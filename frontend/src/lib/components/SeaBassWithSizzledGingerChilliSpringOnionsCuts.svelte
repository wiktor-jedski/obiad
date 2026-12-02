<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { peeledGinger } from './KidneyBeanCurryFood.svelte';
  import { chilli } from './TofuStirFryFood.svelte';
  import Scallions from './VietnameseStyleCaramelPorkPrep.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const rootEdges=[-37,-24,-10,6,21,39];
  const rootBottom=[12.5,12,16,13];
  const rootCols=rootEdges.slice(0,-1), sticks=[-14,-8.4,-2.8,2.8,8.4,14];
  const lanes=sticks.slice(0,-1), centers=[66,112,158,204,250];
  const sliceOutline='M-12 -14Q-9 -21 -.5 -20Q9 -22 12 -11Q15 1 11 14Q8 21 -1 19Q-10 22 -12 12Q-15 .5 -12 -14Z';
  const peppers=[97,127,157], splits=[-32,-3,0,3,32], bands=splits.slice(0,-1);
  function seam(d:number){return `M-42 ${-5+d} C-10 ${-1+d} 16 ${12+d} 48 ${-6+d}`}
  function crossAt(k:number){return centers[Math.floor(k/4)]+sticks[k%4+1]}
  function point(t:number){const u=1-t;return [-42*u**3-30*u*u*t+48*u*t*t+48*t**3,-5*u**3-3*u*u*t+36*u*t*t-6*t**3]}
  function track(k:number,f:number){const [x,y]=point(f);return [164+x*1.52,peppers[Math.floor(k/3)]+1.03*(y+splits[k%3+1])]}
</script>

{#snippet blade(x:number,y:number,a:number,s:number,opacity=1)}<g {opacity}><ChefKnife transform="translate({x} {y}) rotate({a}) scale({s}) translate(48 22)"/></g>{/snippet}

{#snippet julienne()}
  {@const slice=4*part(p,.035,.43)}
  {@const cut=20*part(p,.46,.95)}
  {@render board()}
  <defs>
    <g id="{id}-root">{@render peeledGinger()}</g>
    <clipPath id="{id}-face"><path d={sliceOutline}/></clipPath>
    <g id="{id}-slice"><path d={sliceOutline} fill="#f2d189" stroke="#b08b54" stroke-width="1.3"/><path d="M-9 -13q2 -4 5 -4m10 3q3 4 3 8M-9 5l1 7" fill="none" stroke="#fae4a6" stroke-width="1.2"/></g>
  </defs>
  {#each rootCols as left,c (left)}
    {@const cutAt=Math.min(c,3)+.62}
    {@const tip=ease(slice,cutAt,cutAt+.33)}
    {@const mid=(left+rootEdges[c+1])/2}
    {@const startX=148+1.32*mid}
    {@const x=mix(startX,centers[c],tip)}
    {@const y=mix(119,127,tip)-19*Math.sin(Math.PI*tip)}
    {#if tip<1}
      <clipPath id="{id}-root-{c}"><rect x={left} y="-30" width={rootEdges[c+1]-left} height="50"/></clipPath>
      <g transform="translate({x} {y}) scale(1.32) translate({-mid} 0)" opacity={1-tip}><use href="#{id}-root" clip-path="url(#{id}-root-{c})"/></g>
    {/if}
    {#if tip>0}<g transform="translate({x} {y}) scale({.48+.52*tip} {1+.16*Math.sin(Math.PI*tip)})" opacity={tip}>
      {#each lanes as l,j (l)}
        {@const k=c*4}
        {@const at=k+Math.min(j,3)+.62}
        {@const free=ease(cut,at,at+.28)}
        {@const angle=(c%2?1:-1)*(12+(j*5+c*3)%14)*free}
        <clipPath id="{id}-stick-{c}-{j}"><rect x={l} y="-24" width={sticks[j+1]-l} height="49"/></clipPath>
        <g transform="translate({(j-2)*3.3*free} {((j%2?6:-6)+(c%2?3:-2))*free}) rotate({angle} {(l+sticks[j+1])/2} 0)">
          <g clip-path="url(#{id}-stick-{c}-{j})">
            <use href="#{id}-slice"/>
            <g clip-path="url(#{id}-face)" stroke="#aa8245" stroke-width="1.35">
              {#if j>0 && cut>k+j-1+.62}<path d="M{l+.45} -22v45"/>{/if}
              {#if j<4 && cut>k+j+.62}<path d="M{sticks[j+1]-.45} -22v45"/>{/if}
            </g>
          </g>
        </g>
      {/each}
    </g>{/if}
  {/each}
  {#if p<.45}
    {@const k=Math.min(3,Math.floor(slice))}
    {@const f=slice-k}
    {@const x=148+1.32*mix(rootEdges[k+1],rootEdges[Math.min(4,k+2)],ease(f,.77,1))}
    {@render blade(x,78+(119+1.32*rootBottom[k]-78)*(part(f,.08,.62)-ease(f,.64,.89)),-104,.54,1-ease(p,.43,.45))}
  {:else if p<.99}
    {@const k=Math.min(19,Math.floor(cut))}
    {@const f=cut-k}
    {@const next=Math.min(19,k+1)}
    {@const x=mix(crossAt(k),crossAt(next),ease(f,.77,1))}
    {@render blade(x,92+55*(part(f,.08,.62)-ease(f,.64,.89)),-105,.53,ease(p,.45,.46)-ease(p,.95,.99))}
  {/if}
{/snippet}

{#snippet redShreds(t:number)}
  {@const trim=part(t,.02,.22)}
  {@const run=9*part(t,.25,.94)}
  {@render board()}
  <defs><g id="{id}-pod">{@render chilli(false)}</g>
    <clipPath id="{id}-cap"><rect x="-66" y="-28" width="24" height="50"/></clipPath>
    {#each bands as top,j (top)}<clipPath id="{id}-ribbon-{j}"><path d="{seam(top)}L48 {-6+splits[j+1]}C16 {12+splits[j+1]} -10 {-1+splits[j+1]} -42 {-5+splits[j+1]}Z"/></clipPath>{/each}
  </defs>
  {#each peppers as y,r (y)}
    {@const removed=ease(trim,(y+1-72)/105,(y+1-72)/105+.14)}
    <g transform="translate(164 {y}) scale(1.52 1.03)">
      {#if t<.34}<g transform="translate({-11*removed} 0)" opacity={1-ease(t,.23,.34)}><use href="#{id}-pod" clip-path="url(#{id}-cap)"/></g>{/if}
      {#each bands as top,j (top)}
        {@const at=3*r+Math.min(j,2)+.71}
        {@const free=ease(run,at,at+.19)}
        <g transform="translate({(j-1.5)*2*free} {(j-1.5)*4*free})"><use href="#{id}-pod" clip-path="url(#{id}-ribbon-{j})"/></g>
      {/each}
    </g>
  {/each}
  {#if t<.248}{@render blade(164-42*1.52,72+105*trim,-103,.54,1-ease(t,.22,.248))}
  {:else if t<.99}
    {@const k=Math.min(8,Math.floor(run))}
    {@const f=run-k}
    {@const a=track(k,part(f,.09,.71))}
    {@const b=track(Math.min(8,k+1),0)}
    {@const reset=ease(f,.76,1)}
    {@render blade(mix(a[0],b[0],reset),mix(a[1],b[1],reset)-13*Math.sin(Math.PI*reset)-12*(1-ease(f,0,.09)),-151,.48,ease(t,.248,.26)-ease(t,.94,.99))}
  {/if}
{/snippet}

{#if step===9}{@render julienne()}
{:else if step===11}
  {@const track=ease(p,.44,.55)}
  {@const settle=ease(p,.91,.98)}
  {#if track<1}<g transform="translate({-325*track} 0)">{@render redShreds(part(p,0,.44))}</g>
  {:else if settle>0}<g transform="translate(160 {mix(-44,45,settle)}) scale(.77) translate(-160 -125)">{@render redShreds(1)}</g>{/if}
  {#if track>0}<g transform="translate({160+325*(1-track)} {125+17*settle}) scale({1-.23*settle}) translate(-160 -125)"><Scallions step={3} progress={part(p,.55,.91)}/></g>{/if}
{/if}
