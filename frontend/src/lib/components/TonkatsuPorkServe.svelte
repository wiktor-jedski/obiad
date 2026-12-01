<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Cutlet from './TonkatsuPorkCutlet.svelte';
  import { board, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  let { step, progress:p }: { step:number; progress:number } = $props();
  const id=$props.id();
  const edges=[-36,-22,-11,0,11,22,36];
  const leftEdges=edges.slice(0,-1);
  const last=edges.length-2;
  const time=$derived(step===14?part(p,.035,.92)*last:last);
  const cut=$derived(Math.min(last-1,Math.floor(time)));
  const phase=$derived(time-cut);
  const done=$derived(Math.min(last,Math.floor(time+.48)));
  function separation(i:number,t:number){
    let distance=0;
    for(let n=i;n<last;n++) distance+=3.8*ease(t-n,.52,.79);
    return distance;
  }
  const yAt=(x:number)=>1+6.6*Math.sin((x+44)*.43);
  const ribbon=Array.from({length:78},(_,i)=>`${i-48},${yAt(i-48)}`).join(' ');
</script>

<defs>
  <g id="{id}-whole"><Cutlet coating={3} brown={1} /></g>
  <mask id="{id}-inside" maskUnits="userSpaceOnUse" x="-38" y="-24" width="76" height="52" style="mask-type:alpha"><use href="#{id}-whole" /></mask>
  <g id="{id}-portions">
    {#each leftEdges as left,i (left)}
      {#if i<=done}
        {@const detached=i<done}
        {@const right=detached?edges[i+1]:36}
        {@const gap=detached?separation(i,time):0}
        <clipPath id="{id}-band{i}"><rect x={left} y="-25" width={right-left} height="54" /></clipPath>
        <g transform="translate({-gap} 0)" ><g clip-path="url(#{id}-band{i})">
          <use href="#{id}-whole" />
          <g mask="url(#{id}-inside)" fill="none">
            {#if detached}
              <path d="M{right-1.6} -22 V26" stroke="#e9cdb6" stroke-width="3.4" />
              <path d="M{right-1.8} -13 v3.8 m.3 2.8 -.45 3.2 m.55 5.2 -.3 6" stroke="#fff0db" stroke-width=".91" />
              <path d="M{right-.35} -23 V29" stroke="#ac876c" stroke-width=".8" />
            {/if}
            {#if i>0}<path d="M{left+.45} -22 V27" stroke="#e6c6a9" stroke-width="1" />{/if}
          </g>
        </g></g>
      {/if}
    {/each}
  </g>
</defs>

{#if step===14}
  <g class="clean-board">{@render board()}</g>
  <g transform="translate(169 122) scale(1.95 1.53)"><use href="#{id}-portions" /></g>
  {@const slide=ease(phase,.82,1)}
  {@const x=169+1.95*mix(edges[cut+1],edges[Math.min(cut+2,last)],slide)}
  {@const down=ease(phase,.06,.52)-ease(phase,.61,.82)}
  <g class="clean-knife" opacity={1-ease(p,.925,.99)}>
    <ChefKnife transform="translate({x} {mix(88,158,down)}) rotate(-106) scale(.64) translate(48 22)" />
  </g>
{:else if step===15}
  {@const place=ease(p,.10,.41)}
  {@const clear=ease(p,.22,.435)}
  {@const sauce=part(p,.51,.91)}
  {@const approach=ease(p,.395,.485)}
  {@const away=ease(p,.94,.995)}
  {@const sx=mix(-48,29,sauce)}
  {@const sy=yAt(sx)}
  {@const cx=mix(169,175,place)}
  {@const cy=mix(122,131,place)-26*Math.sin(Math.PI*place)}
  {@const k=mix(1.95,1.98,place)}
  {@const h=mix(1.53,1.38,place)}
  {@const head=ease(p,.483,.51)}
  {@const tail=ease(p,.91,.94)}
  <g class="clean-board" transform="translate({-326*clear} 0)">{@render board()}</g>
  <g transform="translate({mix(487,160,clear)} 132) scale(1.52 1.76)">{@render plate()}</g>
  {#if p<.45}<g transform="translate({cx+20+90*(1-ease(p,.012,.095))+73*ease(p,.392,.45)} {cy+8-33*(1-ease(p,.012,.095))-12*ease(p,.392,.45)}) scale(1.26)" opacity={ease(p,.012,.088)*(1-ease(p,.395,.45))}>{@render spatula()}</g>{/if}
  <g transform="translate({cx} {cy}) scale({k} {h})">
    <use href="#{id}-portions" />
    {#if sauce>0}
      <mask id="{id}-sauced" maskUnits="userSpaceOnUse" x="-60" y="-25" width="100" height="54" style="mask-type:alpha"><use href="#{id}-portions" /></mask>
      <clipPath id="{id}-sweep"><rect x="-52" y="-16" width={sx+52} height="34" /></clipPath>
      <g mask="url(#{id}-sauced)" clip-path="url(#{id}-sweep)" fill="none">
        <polyline points={ribbon} stroke="#613321" stroke-width="3.95" /><polyline points={ribbon} transform="translate(0 -.65)" stroke="#9b5838" stroke-width="1.05" />
      </g>
    {/if}
  </g>
  {#if approach>0 && away<1}
    {@const tipX=cx+k*sx}
    {@const tipY=cy+h*sy-38}
    <g transform="translate({tipX-20*(1-approach)+49*away} {tipY-30*(1-approach)-38*away}) rotate({-14-26*approach+24*away}) scale(.83) translate(11 -3)" opacity={approach*(1-away)}>
      {@render spoon()}<ellipse rx={12*(1-.83*sauce)} ry={4.5*(1-.83*sauce)} transform="rotate(-20)" fill="#783f28" stroke="none" />
    </g>
    {#if head>tail}<path d="M{tipX} {tipY+38*tail} V{tipY+38*head}" fill="none" stroke="#79422b" stroke-width="3.35" />{/if}
  {/if}
{/if}

<style>
  .clean-board :global(path[fill="#a6774e"]) { fill: #598780; }
  .clean-board :global(path[fill="#dfb889"]) { fill: #c4ddd4; }
  .clean-board :global(path[stroke="#be946b"]) { stroke: #9ebeb5; }
  .clean-board :global(ellipse) { fill: #78a198; }
  .clean-knife :global(path[fill="#87513a"]) { fill: #3e7973; }
</style>
