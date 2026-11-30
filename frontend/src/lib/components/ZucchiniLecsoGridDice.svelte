<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { chunk, pepperInterior, tomato } from './RatatouilleFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';

  let { kind, progress, knife }: { kind:'pepper'|'tomato'; progress:number; knife:boolean }=$props();
  const id=$props.id();
  const xs=[-45,-20,0,20,45], ys=[-34,-8,8,34];
  const rows=[0,1,2], cols=[0,1,2,3];
  const horizontal=$derived(part(progress,.025,.40)*2);
  const vertical=$derived(part(progress,.44,.95)*3);
  const strips=$derived(Math.min(2,Math.floor(horizontal+.45)));
  const cuts=$derived(Math.min(3,Math.floor(vertical+.45)));
</script>

<defs><g id="{id}-whole">
  {#if kind==='pepper'}<g transform="scale(.78)">{@render pepperInterior(id,1,1)}</g>
  {:else}<g transform="scale(1.38 1.16)">{@render tomato(1)}</g>{/if}
</g></defs>

{#each rows as row (row)}
  {#if row<=strips}
    {@const stripCut=Math.min(row,1)}
    <g transform="translate(0 {(row-1)*3*ease(horizontal,stripCut+.55,stripCut+.9)})">
      {#if cuts<3}
        <!-- The unsliced remainder is one shape, without seams at future cuts. -->
        <clipPath id="{id}-rest-{row}"><rect x={xs[cuts]} y={ys[row]} width={45-xs[cuts]} height={(row===strips?34:ys[row+1])-ys[row]} /></clipPath>
        <g clip-path="url(#{id}-rest-{row})"><use href="#{id}-whole" /></g>
      {/if}
      {#each cols as col (col)}
        {#if col<cuts || cuts===3}
          {@const lastCut=Math.min(col,2)}
          {@const away=ease(vertical,lastCut+.55,lastCut+.94)}
          <g transform="translate({(xs[col]+xs[col+1])/2+(col-1.5)*5*away} {(ys[row]+ys[row+1])/2+(row-1)*4*away}) rotate({(row-col)*7*away})">
            {@render chunk(kind,1)}
          </g>
        {/if}
      {/each}
    </g>
  {/if}
{/each}

{#if knife && progress<.99}
  {@const cross=progress>=.42}
  {@const tick=cross?vertical:horizontal}
  {@const last=cross?2:1}
  {@const n=Math.min(last,Math.floor(tick))}
  {@const phase=tick-n}
  {@const down=ease(phase,.03,.55)-ease(phase,.59,.80)}
  {@const lines=cross?xs:ys}
  {@const edge=mix(lines[n+1],lines[Math.min(last,n+1)+1],ease(phase,.80,1))}
  <g opacity={cross?ease(progress,.42,.44)-ease(progress,.95,.99):1-ease(progress,.39,.42)}>
    <ChefKnife transform={cross?`translate(${edge+8} ${-24+23*down}) rotate(-104) scale(.88)`:`translate(9 ${edge-22+31*down}) rotate(-15) scale(1.16)`} />
  </g>
{/if}
