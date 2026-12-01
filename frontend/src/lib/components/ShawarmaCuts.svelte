<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { lettuce, ribbon, tomato } from './FalafelPitaFood.svelte';
  import { tomatoRound } from './OmeletWithHamAndVegetablesFood.svelte';
  import { chicken, strip, cuts } from './ShawarmaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  type Food='lettuce'|'tomato'|'chicken';
  const sections=[0,1,2,3,4,5,6,7];
</script>

{#snippet whole(kind:Food)}
  {#if kind==='lettuce'}{@render lettuce()}{:else if kind==='tomato'}<g transform="scale(1 .79)">{@render tomato()}</g>
  {:else}<g transform="scale(1.76 1.76)">{@render chicken(1,1,1,1)}</g>{/if}
{/snippet}
{#snippet face(kind:Food,n:number)}
  {#if kind==='lettuce'}
    <g transform="translate(-2 -2) scale(.84 1.12) rotate(95)">{@render ribbon(n)}</g>
    <g transform="translate(2 2) scale(.81 1.06) rotate(106)">{@render ribbon(n+1)}</g>
  {:else if kind==='tomato'}<g transform="rotate(13) scale(.72 1.74)">{@render tomatoRound()}</g>
  {:else}<g transform="scale(1.30 1.13)">{@render strip(n)}</g>{/if}
{/snippet}

{#snippet slice(kind:Food, instance:number, t:number, n:number, active:boolean)}
  {@const clock=(n-1)*part(t,.025,.94)}
  {@const k=Math.min(n-2,Math.floor(clock))}
  {@const f=clock-k}
  {@const done=Math.min(n-1,Math.floor(clock+.45))}
  {@const width=90/n}
  {@const edge=-45+done*width}
  {@const clearance=2.65*(k+ease(f,.55,.89))}
  <defs>
    <g id="{id}-food-{instance}">{@render whole(kind)}</g>
    <clipPath id="{id}-remain-{instance}"><rect x={edge} y="-50" width={46-edge} height="100"/></clipPath>
  </defs>
  {#if done<n-1}<g clip-path="url(#{id}-remain-{instance})"><use href="#{id}-food-{instance}"/></g>{/if}
  {#each sections as i (i)}
    {#if i<n && (i<done || done===n-1)}
      {@const released=ease(clock,Math.min(i,n-2)+.55,Math.min(i,n-2)+.89)}
      {@const left=-45+width*i}
      {@const dx=i===n-1?4*released:-Math.max(0,clearance-i*2.65)}
      {@const s=.58+.42*Math.sin((i+.5)*Math.PI/n)}
      <g transform="translate({dx} {2.2*released})">
        {#if released<1}
          <clipPath id="{id}-free-{instance}-{i}"><rect x={left} y="-50" width={width} height="100"/></clipPath>
          <g clip-path="url(#{id}-free-{instance}-{i})" opacity={1-released}><use href="#{id}-food-{instance}"/></g>
        {/if}
        <g transform="translate({left+width/2} 0) scale({.59+.41*released} {s})" opacity={released}>{@render face(kind,i)}</g>
      </g>
    {/if}
  {/each}
  {#if active && t<1}
    {@const next=mix(k,Math.min(n-2,k+1),ease(f,.78,1))}
    {@const x=-45+(next+1)*width}
    {@const down=ease(f,.04,.55)-ease(f,.62,.86)}
    <g opacity={1-ease(t,.94,1)}><ChefKnife transform="translate({x-4} {-27+58*down}) rotate(-102) scale(.71) translate(48 22)"/></g>
  {/if}
{/snippet}

{@render board()}
{#if step===11}
  <g transform="translate(111 121) scale(1.03 .91)">{@render slice('lettuce',0,part(p,0,.49),7,p<.49)}</g>
  <g transform="translate(224 122) scale(1.04 .96)">{@render slice('tomato',1,part(p,.49,1),6,p>=.49)}</g>
{:else if step===12}
  {#each cuts as i (i)}
    {@const f=4*part(p,.018,.98)-i}
    <g transform="translate({107+i%2*116} {102+Math.floor(i/2)*40}) scale(.94 .82)">{@render slice('chicken',i,part(f),4,f>=0 && f<1)}</g>
  {/each}
{/if}
