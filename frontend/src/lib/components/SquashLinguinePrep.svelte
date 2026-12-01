<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { half, contour } from './PorotosGranadosChileanBeanStewFood.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const edges=[-68,-39,-12,15,42,72];
  const cols=[0,1,2,3,4],rows=[-1,1],cuts=edges.slice(1,-1);
  const cloves=[78,160,242];
  const skins=['M-6 -30 Q-5 -23 -17 -16 Q-32 -2 -17 13 Q-9 19 -5 14 Q-15 0 -7 -12Z','M-6 -30 Q9 -28 18 -13 Q26 2 17 10 Q7 18 -4 15 Q-16 0 -6 -15Z'];
  // Only those pieces on the freed side of a completed cut move apart.
  function offset(c:number,row:number,time:number){
    let x=0;
    for(let i=c;i<cuts.length;i++) x-=7*ease(time,i+(row<0?.43:.67),i+(row<0?.61:.84));
    return x;
  }
</script>

{@render board()}
{#if step===2}
  {@const draw=ease(p,.055,.245)}
  {@const open=ease(p,.245,.31)}
  {@const time=cuts.length*part(p,.32,.94)}
  {@const k=Math.min(cuts.length-1,Math.floor(time))}
  {@const f=time-k}
  <defs>
    <g id="{id}-squash">{@render half()}</g>
    <clipPath id="{id}-flesh"><path d={contour}/></clipPath>
    {#each cols as c (c)}{#each rows as row (row)}
      <clipPath id="{id}-cell-{c}-{row}"><rect x={edges[c]} y={row<0?-37:0} width={edges[c+1]-edges[c]} height="37"/></clipPath>
    {/each}{/each}
  </defs>
  <g transform="translate(170 120) scale(1.25 1)">
    {#each rows as row (row)}{#each cols as c (c)}
      {#if open>0}
        <g transform="translate({offset(c,row,time)} {row*6*open+4*open})" clip-path="url(#{id}-cell-{c}-{row})">
          <path d={contour} fill="#cf8135" stroke="none"/>
        </g>
      {/if}
      <g transform="translate({offset(c,row,time)} {row*6*open})" clip-path="url(#{id}-cell-{c}-{row})">
        <use href="#{id}-squash" />
        <g clip-path="url(#{id}-flesh)">
          <path d="M72 0 H{mix(72,-68,draw)}" stroke="#c47931" stroke-width="2.3" fill="none"/>
          {#each cuts as cut,i (cut)}
            {@const pass=ease(time,i+.08,i+.67)}
            {#if pass>0}<path d="M{cut} -37 V{mix(-37,39,pass)}" stroke="#b96e2a" stroke-width="2.4" fill="none"/>{/if}
          {/each}
        </g>
      </g>
    {/each}{/each}
  </g>
  {#if p<.32}
    {@const retreat=ease(p,.25,.32)}
    <g opacity={1-retreat}><ChefKnife transform="translate({mix(256,85,draw)} {120-37*(1-ease(p,0,.055))-38*retreat}) rotate(-52) scale(.67) translate(48 22)"/></g>
  {:else}
    {@const exit=ease(p,.935,1)}
    {@const face=mix(cuts[k],cuts[Math.min(k+1,3)],ease(f,.83,1))}
    {@const reach=ease(f,.04,.68)-ease(f,.72,.83)}
    <g opacity={ease(p,.32,.335)-exit}><ChefKnife transform="translate({170+1.25*face} {74+89*reach}) rotate(-104) scale(.52) translate(48 22)"/></g>
  {/if}
{:else if step===3}
  {@const t=3*part(p,.035,.94)}
  {#each cloves as x,i (x)}
    {@const local=part(t-i)}
    <g transform="translate({x} 125)">
      {@render whole('garlic')}
      {#each skins as skin,s (skin)}
        {@const free=ease(local,s*.38+.12,s*.30+.57)}
        {@const sign=s?1:-1}
        <g transform="translate({sign*27*free} {12*free-23*Math.sin(free*Math.PI)}) rotate({sign*71*free}) scale(1 {1-.56*free})">
          <path d={skin} fill={s?'#d9b8a4':'#caa893'} stroke="#927564" stroke-width="1.3"/>
          <path d={s?'M-1 -24 Q14 -10 12 4':'M-10 -15 Q-22 -1 -14 10'} fill="none" stroke="#f1dbc6" stroke-width="1.6"/>
        </g>
      {/each}
    </g>
  {/each}
  {@const i=Math.min(2,Math.floor(t))}
  {@const f=t-i}
  {@const side=f>.46?1:-1}
  {@const slip=ease(f,side<0?.07:.50,side<0?.37:.81)}
  {@const across=ease(f,.84,1)}
  {@const dx=mix(side*(4+24*slip),i<2?78:20,across)}
  <g opacity={1-ease(p,.92,.99)}><ChefKnife transform="translate({cloves[i]+dx} {115-13*Math.sin(slip*Math.PI)-25*Math.sin(across*Math.PI)-18*(1-ease(p,.01,.05))}) rotate(-48) scale(.50) translate(48 22)"/></g>
{/if}
