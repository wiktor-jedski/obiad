<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { half as whiteCabbage } from './JamaicanSteamedCabbageFood.svelte';
  import { tofu, fritter, choy } from './MeeGorengMamakFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const onionEdges=[-39,-29,-19,-9,1,11,21,30,39];
  const tofuEdges=[-41,-30,-16,-2,12,26,41];
  const leafEdges=[-49,-29,-11,6,23,48], fritterEdges=[-44,-15,14,44];
  const leafRows=[-34,-4,12,34], fritterRows=[-33,0,33];
</script>

{#snippet bulb()}
  <path d="M-36 6Q-39 -8 -28 -17Q-20 -26 -7 -28L-2 -34 0 -29 5 -33 7 -27Q27 -25 34 -9Q43 10 29 22Q14 31 1 28Q-24 34 -36 6Z" fill="#a85272" stroke="#783d57"/>
  <path d="M-6 -25Q-33 -6 -20 16M.5 -26Q-11 -7 -6 22M8 -24Q21 -9 18 16" fill="none" stroke="#cd87a0" stroke-width="2.3"/><path d="M-6 28l4 4 3 -3 3 2 3 -4" fill="#d7b391" stroke="#8d6957" stroke-width="1.3"/>
{/snippet}
{#snippet blade(x:number,y:number,angle:number,size:number)}<ChefKnife transform="translate({x} {y}) rotate({angle}) scale({size}) translate(48 22)"/>{/snippet}

{#snippet slices(onion:boolean,t:number,key:string)}
  {@const edges=onion?onionEdges:tofuEdges}
  {@const cuts=edges.length-2}
  {@const ticks=cuts*part(t,.035,.94)}
  {@const n=Math.min(cuts-1,Math.floor(ticks))}
  {@const f=ticks-n}
  {@const done=Math.min(cuts,Math.floor(ticks+.39))}
  <defs><g id="{id}-{key}">{#if onion}{@render bulb()}{:else}{@render tofu()}{/if}</g></defs>
  {#if done<cuts}<clipPath id="{id}-{key}-remainder"><rect x={edges[done]} y="-40" width={edges.at(-1)!-edges[done]} height="80"/></clipPath><use href="#{id}-{key}" clip-path="url(#{id}-{key}-remainder)"/>{/if}
  {#each edges.slice(1) as right,c (right)}
    {#if c<done || done===cuts}
      {@const mid=(edges[c]+right)/2}
      {@const release=ease(ticks,Math.min(c,cuts-1)+.61,Math.min(c,cuts-1)+.92)}
      {@const dx=(c===cuts?4:-(cuts-c)*3.1)*release}
      {@const h=onion?Math.sqrt(Math.max(.12,1-(mid/39)**2)):1}
      <clipPath id="{id}-{key}-{c}"><rect x={edges[c]} y="-39" width={right-edges[c]} height="79"/></clipPath>
      <g transform="translate({dx} {release*((c%2)*2)})">
        {#if release<1}<g opacity={1-release}><use href="#{id}-{key}" clip-path="url(#{id}-{key}-{c})"/></g>{/if}
        <g transform="translate({mid} 0) scale({.5+.5*release} {h})" opacity={release}>
          {#if onion}<ellipse rx="5.6" ry="25" fill="#f2d5dc" stroke="#a65e7e" stroke-width="2.4"/><ellipse rx="3.6" ry="17" fill="none" stroke="#c689a2" stroke-width="1.4"/><ellipse rx="1.5" ry="9" fill="none" stroke="#cf9bac" stroke-width="1.1"/>
          {:else}<path d="M-6 -14L-2 -20 6 -17 6 16 1 22 -6 18Z" fill="#f4dca6" stroke="#b47c3d" stroke-width="1.6"/><path d="M1 22V-10l5 -7v33Z" fill="#d09a53" stroke="#ac7942" stroke-width="1"/><path d="m-3 -7 1 1m-.5 11 1 -1m-.6 7 1 -.7" stroke="#c29e68" stroke-width="1.6"/>{/if}
        </g>
      </g>
    {/if}
  {/each}
  {#if t>0 && t<1}
    {@const move=ease(f,.80,1)}
    {@const press=part(f,.08,.61)-ease(f,.66,.82)}
    <g opacity={ease(t,0,.03)-ease(t,.94,1)}>{@render blade(mix(edges[n+1],edges[Math.min(cuts,n+2)],move),-38+73*press,-101,.58)}</g>
  {/if}
{/snippet}

{#snippet coarse(kind:'cabbage'|'choy'|'fritter',t:number,key:string)}
  {@const xs=kind==='fritter'?fritterEdges:leafEdges}
  {@const ys=kind==='fritter'?fritterRows:leafRows}
  {@const along=(ys.length-2)*part(t,.03,.35)}
  {@const cross=(xs.length-2)*part(t,.38,.94)}
  <defs><g id="{id}-{key}-whole">{#if kind==='fritter'}{@render fritter()}{:else if kind==='choy'}{@render choy()}{:else}<g transform="scale(.60 .64)">{@render whiteCabbage()}</g>{/if}</g></defs>
  {#each ys.slice(1) as bottom,r (bottom)}
    {@const rowGap=(r>0?4*ease(along,.67,.78):0)+(r>1?4*ease(along,1.67,1.78):0)}
    {#each xs.slice(1) as right,c (right)}
      {@const left=xs[c]}
      {@const top=ys[r]}
      {@const contact=Math.min(c,xs.length-3)+.08+.60*(bottom+rowGap+38)/82}
      {@const loose=ease(cross,contact,contact+.20)}
      {@const dx=((c-(xs.length-2)/2)*5.5+(r%2?2:-2))*loose}
      {@const dy=rowGap+((r-(ys.length-2)/2)*5+(c%2?2:-1))*loose}
      {@const turn=((c+r)%2?7:-7)*loose}
      <clipPath id="{id}-{key}-{r}-{c}"><rect x={left} y={top} width={right-left} height={bottom-top}/></clipPath>
      <g transform="translate({dx} {dy}) rotate({turn} {(left+right)/2} {(top+bottom)/2})">
        {#if loose>0}<g transform="translate(0 {loose*(kind==='fritter'?4:2)})" style:filter="brightness(.75)"><use href="#{id}-{key}-whole" clip-path="url(#{id}-{key}-{r}-{c})"/></g>{/if}
        <use href="#{id}-{key}-whole" clip-path="url(#{id}-{key}-{r}-{c})"/>
      </g>
    {/each}
  {/each}
  {#if t>0 && t<.38}
    {@const n=Math.min(ys.length-3,Math.floor(along))}
    {@const f=along-n}
    {@const run=part(f,.08,.67)}
    <g opacity={ease(t,0,.03)-ease(t,.35,.38)}>{@render blade(mix(xs[0]-3,xs.at(-1)!+4,run-ease(f,.73,1)),ys[n+1]+n*4-15*Math.sin(Math.PI*ease(f,.73,1)),-116,.48)}</g>
  {:else if t>=.38 && t<1}
    {@const n=Math.min(xs.length-3,Math.floor(cross))}
    {@const f=cross-n}
    {@const run=part(f,.08,.68)-ease(f,.74,.92)}
    <g opacity={ease(t,.37,.40)-ease(t,.94,1)}>{@render blade(mix(xs[n+1],xs[Math.min(n+2,xs.length-2)],ease(f,.81,1)),-38+82*run,-102,.50)}</g>
  {/if}
{/snippet}

{@render board()}
{#if step===7}
  <g transform="translate(102 100) scale(.79 .75)">{@render slices(true,part(p,.01,.34),'first')}</g>
  <g transform="translate(108 144) scale(.79 .69)">{@render slices(true,part(p,.34,.65),'second')}</g>
  <g transform="translate(230 122) scale(1.02)">{@render slices(false,part(p,.65,.99),'tofu')}</g>
{:else if step===9}
  <g transform="translate(93 119) scale(1.02)">{@render coarse('cabbage',part(p,.01,.50),'white')}</g>
  <g transform="translate(228 121) scale(1.02)">{@render coarse('choy',part(p,.50,.99),'greens')}</g>
{:else if step===10}
  <g transform="translate(94 119) scale(1.13)">{@render coarse('fritter',part(p,.01,.5),'one')}</g>
  <g transform="translate(227 120) scale(1.06)">{@render coarse('fritter',part(p,.5,.99),'two')}</g>
{/if}
