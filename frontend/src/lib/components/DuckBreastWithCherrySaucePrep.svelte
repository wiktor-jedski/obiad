<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { foil } from './CheeseBurekFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { onionHalf } from './MejadraOnion.svelte';
  import { breast, breasts, scores, spicePass, piece, edges, onionBit } from './DuckBreastWithCherrySauceFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const rows=[{x:158,y:99},{x:168,y:148}];
  const water=[[-31,1],[-12,-11],[13,3],[32,-4]];
  const onionEdges=[-1,8,18,28,38,48,58,67,76];
  const onionRows=[2,4,5,6,6,5,4,2];
  function tip(n:number, f:number) {
    const b=breasts[Math.floor(n/scores.length)], l=scores[n%scores.length];
    const cut=ease(f,.16,.68);
    return {x:b.x+mix(l[0],l[2],cut),y:b.y+mix(l[1],l[3],cut)};
  }
</script>

{#snippet cleanBoard()}
  <g class="clean-board">{@render board()}</g>
{/snippet}

{#snippet dry()}
  {@const t=part(p,.035,.94)*2}
  {@render board()}
  {#each breasts as b,i (b)}
    {@const f=part(t-i)}
    {@const dab=ease(f,.08,.23)-ease(f,.29,.43)+ease(f,.47,.59)-ease(f,.68,.86)}
    {@const damp=ease(f,.20,.27)*.5+ease(f,.57,.67)*.5}
    <g transform="translate({b.x} {b.y})">
      {@render breast()}
      {#each water as xy,j (xy)}
        <g transform="translate({xy[0]} {xy[1]})" opacity={1-ease(f,j<2?.2:.57,j<2?.27:.67)}>
          <path d="M0 -4 Q5 1 3 3 Q0 5 -2 2 Q-3 0 0 -4Z" fill="#d5e0d9" stroke="#9eadaa" stroke-width="1" />
        </g>
      {/each}
      {#if t>=i && t<i+1}
        <g transform="translate({mix(-13,15,ease(f,.32,.49))} {-42*(1-dab)-2}) scale(.72 {1-.23*dab})" opacity={ease(f,0,.07)-ease(f,.85,1)}>
          {@render towel(damp)}<path d="M-36 -9 l2 2 -1 3 m14 -5 2 2 -1 3 m14 -5 2 2 -1 3 m14 -5 2 2 -1 3 M-29 1 l2 2 -1 3 m14 -5 2 2 -1 3" fill="none" stroke="#c9c4af" stroke-width="1" />
        </g>
      {/if}
    </g>
  {/each}
{/snippet}

{#snippet scoreSkin()}
  {@const t=part(p,.035,.94)*scores.length*2}
  {@const n=Math.min(2*scores.length-1,Math.floor(t))}
  {@const f=t-n}
  {@const contact=ease(f,.02,.16)-ease(f,.69,.88)}
  {@const a=tip(n,f)}
  {@const b=tip(Math.min(2*scores.length-1,n+1),0)}
  {@const across=ease(f,.83,1)}
  {@render board()}
  {#each breasts as site,i (site)}<g transform="translate({site.x} {site.y})">{@render breast(true,n-i*scores.length+ease(f,.16,.68))}</g>{/each}
  <g opacity={1-ease(p,.94,.995)}><ChefKnife transform="translate({mix(a.x,b.x,across)} {mix(a.y,b.y,across)-17*(1-contact)}) rotate({-44+8*contact}) scale(.57) translate(48 22)" /></g>
{/snippet}

{#snippet seasonDuck()}
  {@render board()}
  {#each breasts as b,i (b)}
    {@const first=part(p,i*.18,.18+i*.18)}
    {@const turn=part(p,.36+.115*i,.475+.115*i)}
    {@const back=part(p,.595+.185*i,.78+.185*i)}
    {@const flip=ease(turn,.18,.81)}
    {@const skin=flip<.5}
    {@const lift=12*Math.sin(Math.PI*flip)}
    <g transform="translate({b.x} {b.y-lift}) scale(1 {.15+.85*Math.abs(Math.cos(Math.PI*flip))})">
      {@render breast(skin,10,0,0,ease(skin?first:back,.13,.81),ease(skin?first:back,.13,.81))}
    </g>
    {#if turn>0 && turn<1}
      {@const grip=ease(turn,0,.16)-ease(turn,.83,.99)}
      <g transform="translate({b.x+10} {b.y+3-lift-23*(1-grip)}) rotate(19) scale(.71)" opacity={Math.min(1,grip*3)}>{@render tongs(1-grip)}</g>
    {/if}
    {#each [first,back] as s,j (j)}
      {#if s>0 && s<1}
        {@render spicePass(s,b.x-32,b.x+9,b.y-7,b.y-5,false)}
        <g transform="translate(0 11)">{@render spicePass(s,b.x-9,b.x+32,b.y-9,b.y-12,true)}</g>
      {/if}
    {/each}
  {/each}
{/snippet}

{#snippet wrapRest()}
  {@render cleanBoard()}
  {#each breasts as b,i (b)}
    {@const t=part(p,.015+i*.21,.48+i*.21)}
    {@const fold=ease(t,.05,.52)}
    {@const close=ease(t,.48,.96)}
    <g transform="translate({b.x} {b.y})">
      <g transform="scale({.44-.05*close} {.55-.09*fold}) translate(-160 -112)">{@render foil()}</g>
      {@render breast(true,10,1,1,1,1)}
      {#if fold>0}<g opacity={Math.min(1,fold*8)}>
        <path d="M-52 -24 L-24 -30 11 -28 42 -20 55 -14 L{49+3*fold} {-14+31*fold} L{16+4*fold} {-22+32*fold} L-13 {-24+37*fold} L-44 {-23+34*fold}Z" fill="#c7d2d3" stroke="#8d9da2" stroke-width="1.3" />
        <path d="M-47 -22 l18 4 14 {-4+18*fold} 13 {-5-5*fold} 23 0 14 8" fill="none" stroke="#edf0e9" stroke-width="2.1" />
      </g>{/if}
      {#if close>0}<g opacity={Math.min(1,close*8)}>
        <path d="M-50 13 L-43 {17-29*close} -19 {23-27*close} 5 {20-30*close} 24 {15-24*close} 47 {8-18*close} 51 9 38 16 6 24 -24 27 -40 22Z" fill="#dfe5e3" stroke="#8b9b9f" stroke-width="1.3" />
        <path d="M-39 17 l11 -9 14 8 8 -8 19 -3 8 4 18 -13 M-22 23 l7 -7 m28 -11 11 8" stroke="#b0bebf" fill="none" stroke-width="1.35" opacity={close} />
      </g>{/if}
    </g>
  {/each}
  {#if p>.66}<g opacity={ease(p,.66,.72)}>{@render clock(157,50,'5 min',part(p,.72,.98))}</g>{/if}
{/snippet}

{#snippet sliceDuck()}
  {@const cuts=edges.length-2}
  {@const time=part(p,.035,.945)*2*cuts}
  {@const n=Math.min(2*cuts-1,Math.floor(time))}
  {@const f=time-n}
  {@const down=ease(f,.12,.58)-ease(f,.64,.85)}
  {@const active=Math.floor(n/cuts)}
  {@const next=Math.min(2*cuts-1,n+1)}
  {@const travel=ease(f,.85,1)}
  {@render cleanBoard()}
  {#each rows as b,h (b)}
    {@const t=time-h*cuts}
    {@const finished=Math.max(0,Math.min(cuts,Math.floor(t+.42)))}
    <g transform="translate({b.x} {b.y}) scale(1 .9)">
      {#if finished<cuts}
        <clipPath id="{id}-rest{h}"><rect x={edges[finished]} y="-30" width={55-edges[finished]} height="63" /></clipPath>
        <g clip-path="url(#{id}-rest{h})">{@render breast(true,10,1,1,1,1)}</g>
      {/if}
      {#each edges.slice(0,-1) as left,i (left)}
        {#if i<finished || finished===cuts}
          {@const last=i===cuts}
          {@const separate=ease(t-(last?cuts-1:i),.58,.91)}
          <g transform="translate({(last?9:-(cuts-i)*10)*separate} {1.5*separate})">{@render piece(`${id}-p${h}-${i}`,i,separate)}</g>
        {/if}
      {/each}
    </g>
  {/each}
  <g class="clean-knife" opacity={1-ease(p,.945,.995)}>
    <ChefKnife transform="translate({mix(rows[active].x+edges[n%cuts+1],rows[Math.floor(next/cuts)].x+edges[next%cuts+1],travel)} {mix(rows[active].y,rows[Math.floor(next/cuts)].y,travel)+21-31*(1-down)}) rotate(-105) scale(.63) translate(48 22)" />
  </g>
{/snippet}

{#snippet diceOnion()}
  {@const t=part(p,.29,.95)*7}
  {@const n=Math.min(6,Math.floor(t))}
  {@const f=t-n}
  {@const done=Math.min(7,Math.floor(t+.42))}
  {@render cleanBoard()}
  <g transform="translate(129 137)">
    {#if done<7}
      <clipPath id="{id}-onion"><rect x={onionEdges[done]} y="-52" width="80" height="60" /></clipPath>
      <g clip-path="url(#{id}-onion)">
        <g class="red-onion">{@render onionHalf()}</g>
        {#each [-10,-21,-31] as y,j (y)}
          {@const v=ease(part(p,0,.29)*3-j,.12,.75)}
          {@const x=71-j*4}
          <path d="M{x} {y} Q39 {y+5} {5+j*4} {y+1}" pathLength="1" stroke-dasharray="{v} 2" stroke="#985b86" stroke-width="1.25" fill="none" />
        {/each}
      </g>
    {/if}
    {#each onionEdges.slice(0,-1) as left,i (left)}
      {#if i<done || done===7}
        {@const s=ease(t-Math.min(i,6),.58,.94)}
        {#each Array(onionRows[i]) as _,j (j)}
          <g transform="translate({left+4+(i===7?4:-(7-i)*3.1)*s+(j%2)*2.8*s} {-3-j*7.5+(j%2===0?2:0)*s+6*s}) rotate({((j*11+i*7)%29-14)*s}) scale(.85)">{@render onionBit()}</g>
        {/each}
      {/if}
    {/each}
  </g>
  <g class="clean-knife">
  {#if p<.29}
    {@const work=part(p,0,.29)*3}
    {@const j=Math.min(2,Math.floor(work))}
    {@const v=ease(work-j,.12,.75)-ease(work-j,.78,1)}
    <ChefKnife transform="translate({129+mix(71-j*4,5+j*4,v)} {127-10.5*j}) rotate(-9) scale(.66) translate(48 22)" />
  {:else}
    {@const contact=ease(f,.09,.58)-ease(f,.64,.86)}
    <g opacity={1-ease(p,.95,1)}><ChefKnife transform="translate({129+mix(onionEdges[n+1],onionEdges[Math.min(7,n+2)],ease(f,.86,1))} {138-35*(1-contact)}) rotate(-105) scale(.65) translate(48 22)" /></g>
  {/if}
  </g>
{/snippet}

{#if step===2}{@render dry()}
{:else if step===3}{@render scoreSkin()}
{:else if step===4}{@render seasonDuck()}
{:else if step===9}{@render wrapRest()}
{:else if step===10}{@render sliceDuck()}
{:else if step===11}{@render diceOnion()}{/if}

<style>
  .clean-board :global(path[fill="#a6774e"]) { fill: #598780; }
  .clean-board :global(path[fill="#dfb889"]) { fill: #c4ddd4; }
  .clean-board :global(path[stroke="#be946b"]) { stroke: #9ebeb5; }
  .clean-board :global(ellipse) { fill: #78a198; }
  .clean-knife :global(path[fill="#87513a"]) { fill: #3e7973; }
  .red-onion :global(path:nth-child(1)) { fill: #a56387; stroke: #75415f; }
  .red-onion :global(path:nth-child(2)) { fill: #f0d7e3; stroke: #ab7396; }
  .red-onion :global(path:nth-child(3)) { stroke: #b2789c; }
</style>
