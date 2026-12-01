<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { leaf } from './StuffedPepperFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { medallion } from './ThaiPorkPeanutCurryFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const stalkRows=[101,118,135,150];
  const stemEdges=[70,80,87,94,101,108,115,122,129,136,143,150,157,164,174];
  const meatEdges=[88,106,124,142,160,178,196,214,233];
  const leaves=stalkRows.flatMap((y,r)=>[0,1].map(n=>({x:n?171:143,y:y+(n?-2:-8),angle:n?27:-24,r,n})));
</script>

{#snippet stems()}
  {#each stalkRows as y,r (y)}
    <path d="M{72+r*.7} {y+1} Q103 {y-2} 123 {y+1} T171 {y-2} M121 {y+.5} Q134 {y-8} 143 {y-8}" fill="none" stroke="#5d8049" stroke-width="3.4"/>
    <path d="M{72+r*.7} {y+.2} Q104 {y-3} 124 {y} T171 {y-2.7}" fill="none" stroke="#a9c680" stroke-width="1.35"/>
  {/each}
{/snippet}
{#snippet knife(x:number,y:number)}
  <ChefKnife transform="translate({x} {y}) rotate(-102) scale(.55) translate(48 22)"/>
{/snippet}
{#snippet picking()}
  {@const t=part(p,.035,.94)*leaves.length}
  {@render board()}{@render stems()}
  <g transform="translate(234 126) scale(.67 .65)">{@render bowl()}</g>
  {#each leaves as l,i (l)}
    {@const f=part(t-i)}
    {@const carry=ease(f,.17,.71)}
    {@const down=ease(f,.66,.85)}
    {@const x=mix(l.x,212+13*(i%4),carry)}
    {@const y=mix(l.y,97+(i%3),carry)-29*Math.sin(Math.PI*carry)+down*(27+3*(i%2))}
    <g transform="translate({x} {y}) rotate({l.angle+carry*(13*i-32)}) scale({1.14-.14*down})">{@render leaf()}</g>
    {#if t>=i && f<1}
      {@const close=ease(f,.035,.15)-ease(f,.83,.94)}
      <g transform="translate({x+2} {y-2-26*(1-ease(f,0,.14))-34*ease(f,.85,1)}) scale(.59)" opacity={1-ease(f,.91,1)}>{@render tongs(1-close)}</g>
    {/if}
  {/each}
{/snippet}
{#snippet stalkCuts()}
  {@const count=stemEdges.length-2}
  {@const t=count*part(p,.035,.945)}
  {@const k=Math.min(count-1,Math.floor(t))}
  {@const f=t-k}
  {@render board()}
  <defs><g id="{id}-stems">{@render stems()}</g></defs>
  {#each stalkRows as y,r (y)}
    {@const contact=.09+.54*(y+1-77)/77}
    {#each stemEdges.slice(0,-1) as left,j (left)}
      {@const cut=Math.min(j,count-1)+contact}
      {@const move=ease(t,cut,cut+.22)}
      {@const mx=(left+stemEdges[j+1])/2}
      <clipPath id="{id}-s{r}-{j}"><rect x={left} y={y-10} width={stemEdges[j+1]-left} height="15"/></clipPath>
      <g transform="translate({(j-9)*3*move} {((j+r)%3-1)*2*move}) rotate({((j*11+r*13)%31-15)*move} {mx} {y})"><use href="#{id}-stems" clip-path="url(#{id}-s{r}-{j})"/></g>
    {/each}
  {/each}
  <g opacity={1-ease(p,.945,.99)}>{@render knife(mix(stemEdges[k+1],stemEdges[Math.min(k+2,count)],ease(f,.84,1)),77+77*(part(f,.09,.63)-ease(f,.65,.84)))}</g>
{/snippet}
{#snippet porkCuts()}
  {@const count=meatEdges.length-2}
  {@const t=count*part(p,.035,.935)}
  {@const k=Math.min(count-1,Math.floor(t))}
  {@const f=t-k}
  <g style="filter: hue-rotate(-34deg) saturate(.72)">{@render board()}</g>
  <defs><g id="{id}-loin">
    <path d="M89 116 Q88 109 98 105 Q112 98 127 96 Q156 91 184 93 Q213 92 227 100 Q235 108 229 120 Q222 131 203 132 Q175 131 153 129 Q118 127 97 123 Q89 121 89 116Z" fill="#d78980" stroke="#a4635e"/>
    <path d="M95 114 Q124 98 150 100 Q170 97 190 98 M112 119 Q139 111 166 113 Q197 110 221 103 M161 124 Q188 120 213 121" fill="none" stroke="#efb6a8" stroke-width="2.5"/>
    <path d="M117 102 Q150 90 186 94 Q209 92 222 99 Q206 97 190 98 Q160 97 137 102Z" fill="#f0d7c6" stroke="none"/>
  </g></defs>
  {#each meatEdges.slice(0,-1) as left,j (left)}
    {@const right=meatEdges[j+1]}
    {@const x=(left+right)/2}
    {@const slide=ease(t,Math.min(j,count-1)+.57,Math.min(j,count-1)+.96)}
    {@const dest=46+j*32.4}
    <clipPath id="{id}-m{j}"><rect x={left} y="90" width={right-left} height="46"/></clipPath>
    {#if slide<1}<g transform="translate({(dest-x)*slide} {28*slide})" opacity={1-slide}><use href="#{id}-loin" clip-path="url(#{id}-m{j})"/></g>{/if}
    {#if slide>0}<g transform="translate({mix(x,dest,slide)} {mix(113,139+(j%2)*7,slide)}) rotate({mix(83,(j%3-1)*10,slide)}) scale({.75+.27*slide} {1+.06*slide})" opacity={slide}>{@render medallion(j)}</g>{/if}
  {/each}
  <g opacity={1-ease(p,.935,.99)}>{@render knife(mix(meatEdges[k+1],meatEdges[Math.min(count,k+2)],ease(f,.83,1)),80+52*(part(f,.10,.57)-ease(f,.62,.85)))}</g>
{/snippet}

{#if step===2}{@render picking()}{:else if step===3}{@render stalkCuts()}{:else if step===4}{@render porkCuts()}{/if}
