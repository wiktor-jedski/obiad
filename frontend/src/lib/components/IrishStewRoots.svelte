<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import ShallotPrep from './ChickenParmentierPrep.svelte';
  import { shallot } from './ChickenParmentierFood.svelte';
  import { turnip } from './FlemishHutsepotFood.svelte';
  import { root } from './BeefBourguignonFood.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { board, part, mix, ease, bowl } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const peeled=sites(17);
  const roots=[{x:85,y:118,s:.83},{x:171,y:114,s:.77},{x:246,y:121,s:.73}];
  const blocks=[{x:99,y:115,s:.84,xs:[-52,0,52],ys:[-42,-12,12,42],start:0},{x:164,y:122,s:.80,xs:[-2,49,94,142],ys:[-17,0,17],start:3.55}];
  const sectors=[0,1,2,3,4,5];
  const cuts=[0,Math.PI/3,2*Math.PI/3];
  function polar(r:number,a:number){return `${r*Math.cos(a)},${r*Math.sin(a)}`;}
</script>

{#snippet peelShallots()}
  <!-- Seventeen whole, peeled shallots are reserved beside the seven on the board. -->
  <g transform="translate(11 22) scale(.71 .84)"><ShallotPrep step={6} progress={.449*p}/></g>
  <g transform="translate(250 128) scale(.76 .85)">{@render bowl()}
    {#each peeled as b (b.i)}<g transform="translate({54*b.x} {11*b.y-4*(1-b.x*b.x)}) rotate({b.angle*.71}) scale(.46 .53)">{@render shallot()}</g>{/each}
  </g>
{/snippet}
{#snippet peelRoots()}
  {@const t=12*part(p,.035,.94)}
  {@render board()}
  {#each roots as r,i (r)}
    {@const w=i?46:52}
    <g transform="translate({r.x} {r.y}) scale({r.s})">
      {#if i===0}{@render root(false)}{:else}{@render turnip()}{/if}
      {#each [0,1,2,3] as j (j)}
        {@const f=t-i*4-j}
        {@const pull=part(f,.09,.73)}
        {@const y=-43+86*pull}
        {@const x=-w+(j+.5)*w/2}
        {@const drop=ease(f,.69,.97)}
        {#if pull<1}
          <clipPath id="{id}-skin{i}{j}"><rect x={x-w/4-.1} {y} width={w/2+.2} height={44-y}/></clipPath>
          <g clip-path="url(#{id}-skin{i}{j})">{#if i===0}{@render root(true)}{:else}{@render turnip(true)}{/if}</g>
        {/if}
        {#if pull>0}<g transform="translate({mix(x,15+8*j,drop)} {mix(y,41-2*j,drop)}) rotate({-14+j*8+23*drop}) scale(1 {pull})">
          <path d="M-4 -1q6 4 2 10q-6 7 0 11q6 3 10 -.5q-7 0 -7 -4q0 -2 2 -5q5 -7 0 -11Z" fill={i?'#ccb1a7':'#ba9b73'} stroke={i?'#9a8187':'#91744e'} stroke-width="1.1"/>
        </g>{/if}
        {#if f>=0 && f<=1}<g transform="translate({x} {y-2-12*(1-ease(f,0,.09))+4*drop}) scale(1.46)" opacity={1-ease(f,.76,1)}>{@render peeler()}</g>{/if}
      {/each}
    </g>
  {/each}
{/snippet}
{#snippet batons()}
  {@const t=7.1*part(p,.025,.97)}
  {@render board()}
  {#each blocks as b,i (b)}
    {@const xs=b.xs}
    {@const ys=b.ys}
    {@const wide=xs.length-2}
    {@const local=t-b.start}
    {@const lay=ease(local,2.85,3.55)}
    <g transform="translate({b.x} {b.y}) scale({b.s})">
      <defs><g id="{id}-root{i}">{#if i===0}{@render root(false)}{:else}{@render carrot()}{/if}</g></defs>
      {#each xs.slice(1) as end,c (end)}
        {@const gapX=(c>0?7*ease(local,.70,.97):0)+(c===2?7*ease(local,1.70,1.97):0)}
        {@const arrive=.1+.63*(end+gapX-xs[0]+3)/(xs[xs.length-1]-xs[0]+26)}
        {#each ys.slice(1) as bottom,r (bottom)}
          {@const sep1=ease(local,wide+arrive,wide+arrive+.16)}
          {@const sep2=i===0?ease(local,wide+1+arrive,wide+1+arrive+.16):0}
          {@const dy=(r>0?9*sep1:0)+(r===2?8*sep2:0)}
          {@const released=r===0?sep1:r===2?sep2:Math.max(sep1,sep2)}
          {@const cx=(xs[c]+end)/2}
          {@const cy=(ys[r]+bottom)/2}
          {@const x=i===0?73+55*c+(r===1?4:0):188+58*r+4*(c%2)}
          {@const y=i===0?93+26*r:95+25*c}
          {@const angle=i===0?(c?5:-9)+2*r:(r?6:-9)+2*c}
          <clipPath id="{id}-stick{i}{c}{r}"><rect x={xs[c]} y={ys[r]} width={end-xs[c]} height={bottom-ys[r]}/></clipPath>
          <g transform="translate({mix(cx+gapX,(x-b.x)/b.s,lay)} {mix(cy+dy,(y-b.y)/b.s,lay)}) rotate({angle*lay}) scale(1 {1-.30*lay}) translate({-cx} {-cy})">
            {#if released>0}
              {#each [8,4] as depth (depth)}<g transform="translate(0 {depth*released})" clip-path="url(#{id}-stick{i}{c}{r})" style="filter:brightness(.72)"><use href="#{id}-root{i}"/></g>{/each}
            {/if}
            <g clip-path="url(#{id}-stick{i}{c}{r})"><use href="#{id}-root{i}"/></g>
          </g>
        {/each}
      {/each}
      {#if local>=0 && local<3}
        {@const k=Math.min(2,Math.floor(local))}
        {@const f=local-k}
        {@const cross=k<wide}
        {@const dx=cross?xs[k+1]+(k?7:0):mix(xs[0]-3,xs[xs.length-1]+23,part(f,.1,.73))}
        {@const dy=cross?mix(i?-27:-48,i?23:43,part(f,.12,.70)):ys[k-wide+1]+(k-wide===1?9:0)}
        <g opacity={ease(f,0,.09)-ease(f,.77,1)}><ChefKnife transform="translate({dx} {dy-13*(1-ease(f,0,.10)+ease(f,.75,.98))}) rotate({cross?-103:-158}) scale(.54) translate(48 22)"/></g>
      {/if}
    </g>
  {/each}
{/snippet}
{#snippet wedges()}
  {@const t=7.2*part(p,.035,.97)}
  {@render board()}
  {#each [97,222] as x,i (x)}
    {@const f=t-i*3.6}
    {@const lay=ease(f,2.83,3.6)}
    <g transform="translate({x} 117) scale(.91 .86)">
      <defs><g id="{id}-turn{i}">{@render turnip()}</g></defs>
      {#each sectors as j (j)}
        {@const a=j*Math.PI/3}
        {@const mid=a+Math.PI/6}
        {@const gap=(k:number)=>5*ease(f,k+.72,k+.95)*Math.sign(Math.sin(mid-cuts[k]))}
        {@const dx=-gap(1)*Math.sin(cuts[1])-gap(2)*Math.sin(cuts[2])}
        {@const dy=gap(0)+gap(1)*Math.cos(cuts[1])+gap(2)*Math.cos(cuts[2])}
        {@const cx=22*Math.cos(mid)}
        {@const cy=22*Math.sin(mid)}
        {@const toX=(j%3-1)*41}
        {@const toY=j<3?-18:22}
        {@const angle=(12-(j>2?j-6:j)*60)*lay}
        <clipPath id="{id}-w{i}{j}"><path d="M0 0L{polar(110,a)}L{polar(110,a+Math.PI/3)}Z"/></clipPath>
        <g transform="translate({mix(cx+dx,toX,lay)} {mix(cy+dy,toY,lay)})">
          {#if f>.72}
            {#each [7,3.5] as depth (depth)}<g transform="translate(0 {depth*ease(f,.72,.96)}) rotate({angle}) translate({-cx} {-cy})" clip-path="url(#{id}-w{i}{j})" style="filter:brightness(.74)"><use href="#{id}-turn{i}"/></g>{/each}
          {/if}
          <g transform="rotate({angle}) translate({-cx} {-cy})">
            <g clip-path="url(#{id}-w{i}{j})"><use href="#{id}-turn{i}"/></g>
            {#if f>j%3+.72}<path d="M0 0L{polar(j%3===0?40:32,a)}" stroke="#c2b391" stroke-width={1.2*ease(f,j%3+.72,j%3+.95)} fill="none"/>{/if}
          </g>
        </g>
      {/each}
      {#if f>=0 && f<3}
        {@const k=Math.min(2,Math.floor(f))}
        {@const u=f-k}
        {@const d=mix(-53,54,part(u,.10,.72))}
        <g opacity={ease(u,0,.10)-ease(u,.79,1)}><ChefKnife transform="translate({d*Math.cos(cuts[k])} {d*Math.sin(cuts[k])-15*(1-ease(u,0,.1)+ease(u,.75,.98))}) rotate({-155+60*k}) scale(.60) translate(48 22)"/></g>
      {/if}
    </g>
  {/each}
{/snippet}
{#if step===6}{@render peelShallots()}{:else if step===7}{@render peelRoots()}{:else if step===8}{@render batons()}{:else if step===9}{@render wedges()}{/if}
