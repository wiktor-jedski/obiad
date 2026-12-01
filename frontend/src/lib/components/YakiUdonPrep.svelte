<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { peeledOnion } from './OnionPrep.svelte';
  import { half } from './JamaicanSteamedCabbageFood.svelte';
  import Scallions from './PotatoSaladPrep.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const onionEdges=[-44,-23,-5,13,44];
  const cabbageEdges=[-36,-21,-7,11,24,38];
  const focus=$derived(ease(p,.005,.075)-ease(p,.925,.99));
  const toCabbage=$derived(ease(p,.29,.355));
  const toScallions=$derived(ease(p,.59,.65));
  const cameraX=$derived(mix(309,160+298*toCabbage-149*toScallions,focus));
  const cameraY=$derived(mix(223,122+202*toScallions,focus));
</script>

{#snippet slices(cabbage:boolean,t:number)}
  {@const edges=cabbage?cabbageEdges:onionEdges}
  {@const n=edges.length-2}
  {@const work=n*part(t,.045,.93)}
  {@const k=Math.min(n-1,Math.floor(work))}
  {@const f=work-k}
  {@const hit=Math.min(n,Math.floor(work+.42))}
  {@const key=id+(cabbage?'cabbage':'onion')}
  <defs>
    <clipPath id="{key}-quarter"><rect x="0" y="-50" width="75" height="100"/></clipPath>
    <g id={key}>
      {#if cabbage}
        <g transform="translate(-35 0)"><g clip-path="url(#{key}-quarter)">{@render half()}</g>
          <path d="M0 -46 Q6 -40 9 -34 Q5 -8 12 13 Q13 29 3 42 L0 42Z" fill="#f2efcb" stroke="#b6c096" stroke-width="1.2"/>
        </g>
      {:else}<g transform="rotate(-90) translate(-148 -115)">{@render peeledOnion()}</g>{/if}
    </g>
    <clipPath id="{key}-left"><rect x={edges[hit]} y="-52" width="96" height="105"/></clipPath>
  </defs>
  {#if hit<n}<use href="#{key}" clip-path="url(#{key}-left)"/>{/if}
  {#each edges.slice(1) as right,i (right)}
    {#if i<hit || hit===n}
      {@const release=ease(work,Math.min(i,n-1)+.58,Math.min(i,n-1)+.90)}
      {@const dx=(i===n?8:-(n-i)*(cabbage?8.5:12))*release}
      {@const dy=(i%2===0?2:-2)*release}
      <clipPath id="{key}-{i}"><rect x={edges[i]} y="-52" width={right-edges[i]} height="105"/></clipPath>
      <g transform="translate({dx} {dy})">
        <use href="#{key}" clip-path="url(#{key}-{i})"/>
        {#if !cabbage}
          {@const cut=i===n?edges[i]:right}
          {@const ry=i===0?25:i===1?35:34}
          <g transform="translate({cut} 0) scale({release} 1)">
            <ellipse rx="4.7" {ry} fill="#fff1cd" stroke="#bdaf89" stroke-width="1.2"/>
            <ellipse rx="2.9" ry={ry*.76} fill="none" stroke="#d5c494" stroke-width="1"/>
          </g>
        {/if}
      </g>
    {/if}
  {/each}
  {#if t>0 && t<.99}
    {@const cut=edges[k+1]}
    {@const h=cabbage?46:37}
    {@const down=ease(f,.04,.58)-ease(f,.63,.88)}
    <g opacity={ease(t,0,.045)-ease(t,.93,.99)}><ChefKnife transform="translate({mix(cut,edges[Math.min(k+2,n)],ease(f,.86,1))} {-h-3+(2*h+4)*down}) rotate(-105.4) scale(.61) translate(48 22)"/></g>
  {/if}
{/snippet}

<!-- The final wide shot keeps the four sliced spring onions on their own board. -->
<g transform="translate(160 {mix(100,139,focus)}) scale({mix(.52,1,focus)}) translate({-cameraX} {-cameraY})">
  <g>{@render board()}<g transform="translate(171 122) scale(1.09)">{@render slices(false,part(p,.075,.29))}</g></g>
  <g transform="translate(298 0)">{@render board()}<g transform="translate(170 120) scale(1.01)">{@render slices(true,part(p,.355,.59))}</g></g>
  <g transform="translate(149 202)"><Scallions step={4} progress={part(p,.65,.925)}/></g>
</g>
