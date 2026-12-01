<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import {board,zucchini,ease,part,mix} from './ZucchiniKitchen.svelte';
  import {leek} from './MeatCroquettesFood.svelte';
  import {ring} from './FlamicheFood.svelte';
  import {chunk,tomato} from './RatatouilleFood.svelte';
  import {pod} from './RunnerBeanMashSnijbonenStamppotFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const stalkRows=[109,142], stalkEdges=Array.from({length:16},(_,i)=>99+i*9.5);
  const zx=Array.from({length:12},(_,i)=>-9+i*108/11), zy=[-16,-4,2,16];
  const beans=[91,101,111], podEdges=[77,98,120,143,166,188,211,235];
  const tomatoes=[83,161,239], tx=[-30,-10,10,32], ty=[-25,0,24];
  function bladeY(f:number,top:number,bottom:number){return mix(top,bottom,part(f,.04,.68)-ease(f,.72,.92));}
  function hitAt(y:number,top:number,bottom:number){return .04+.64*(y-top)/(bottom-top);}
</script>

{#snippet knife(x:number,y:number,angle:number,scale:number)}
  <ChefKnife transform="translate({x} {y}) rotate({angle}) scale({scale}) translate(48 22)"/>
{/snippet}
{#snippet leeks()}
  {@const t=14*part(p,.035,.94)}
  {@const k=Math.min(13,Math.floor(t))}
  {@const f=t-k}
  {#each stalkRows as y,r (y)}
    {@const hit=hitAt(y+9-k*.87,88,156)}
    {@const cut=k+Number(f>=hit)}
    {#if cut<14}
      <clipPath id="{id}-stem{r}"><rect x={stalkEdges[cut]} y={y-20} width={244-stalkEdges[cut]} height="40"/></clipPath>
      <g clip-path="url(#{id}-stem{r})"><g transform="translate(171 {y}) scale(2.12 1.4)">{@render leek()}</g></g>
      {#if cut>0}<ellipse cx={stalkEdges[cut]+1.6} cy={y+2-cut*.53} rx="2.7" ry={7.2-cut*.16} fill={cut<7?'#e7ebbd':'#b0c586'} stroke="#899d69" stroke-width="1.1"/>{/if}
    {/if}
    {#each stalkEdges.slice(1) as right,c (right)}
      {#if c<cut || cut===14}
        {@const contact=Math.min(c,13)+hitAt(y+9-Math.min(c,13)*.87,88,156)}
        {@const free=ease(t,contact,contact+.23)}
        <g transform="translate({(stalkEdges[c]+right)/2-3.3*Math.min(14-c,Math.max(0,t-contact))} {y+2-c*.53+((c%2)*2.4+r)*free}) rotate({-14+8*(c%3)}) scale({.59+.14*free} {1.38-.022*c})">{@render ring(Math.floor(c/2))}</g>
      {/if}
    {/each}
  {/each}
  <g opacity={1-ease(p,.94,.99)}>{@render knife(mix(stalkEdges[k+1],stalkEdges[Math.min(14,k+2)],ease(f,.92,1)),bladeY(f,88,156),-105,.62)}</g>
{/snippet}

{#snippet courgette()}
  {@const split=2*part(p,.035,.34)}
  {@const cross=10*part(p,.385,.95)}
  <g transform="translate(79 122) scale(1.77 1.6)">
    <defs><g id="{id}-z">{@render zucchini()}</g></defs>
    {#if split<.64}
      <use href="#{id}-z"/>
    {:else}
      {#each zy.slice(1) as bottom,r (bottom)}
        {#if r!==2 || split>=1.64}
          {@const spread=r===0?-5*ease(split,.64,.85):r===2?5*ease(split,1.64,1.85):0}
          {@const hit=hitAt(Math.min(bottom,11)+spread,-30,24)}
          {@const cut=Math.min(10,Math.max(0,Math.floor(cross-hit)+1))}
          {#if cut<10}
            {@const endY=r===1 && split<1.64?zy[3]:bottom}
            <clipPath id="{id}-strip{r}"><rect x={zx[cut]} y={zy[r]} width={zx[11]-zx[cut]} height={endY-zy[r]}/></clipPath>
            <g transform="translate(0 {spread})"><use href="#{id}-z" clip-path="url(#{id}-strip{r})"/></g>
          {/if}
          {#each zx.slice(1) as right,c (right)}
            {#if c<cut || cut===10}
              {@const release=ease(cross,Math.min(c,9)+hit,Math.min(c,9)+hit+.18)}
              <g transform="translate({(c-6)*1.8*release} {spread})">
                {#if release<1}
                  <clipPath id="{id}-z{r}-{c}"><rect x={zx[c]} y={zy[r]} width={right-zx[c]} height={bottom-zy[r]}/></clipPath>
                  <use href="#{id}-z" clip-path="url(#{id}-z{r}-{c})" opacity={1-release}/>
                {/if}
                <g transform="translate({(zx[c]+right)/2} {(r-1)*6.8}) rotate({(c%3-1)*5}) scale(.44 .43)" opacity={release}>{@render chunk('zucchini',c)}</g>
              </g>
            {/if}
          {/each}
        {/if}
      {/each}
    {/if}
  </g>
  {#if p<.37}
    {@const n=Math.min(1,Math.floor(split))}
    {@const f=split-n}
    {@const reset=ease(f,.69,1)}
    <g opacity={1-ease(p,.34,.37)}>{@render knife(79+1.77*mix(zx[0],zx[11],part(f,.06,.64)*(1-reset)),122+1.6*mix(zy[n+1],zy[Math.min(2,n+2)],reset)-16*Math.sin(reset*Math.PI)-20*(1-ease(p,.01,.035)),156,.47)}</g>
  {:else}
    {@const k=Math.min(9,Math.floor(cross))}
    {@const f=cross-k}
    <g opacity={ease(p,.37,.385)-ease(p,.95,.99)}>{@render knife(79+1.77*mix(zx[k+1],zx[Math.min(10,k+2)],ease(f,.92,1)),122+1.6*bladeY(f,-30,24),-105,.51)}</g>
  {/if}
{/snippet}

{#snippet beansAndTomatoes()}
  {@const cuts=6*part(p,.02,.405)}
  {@const across=part(p,.43,.54)}
  {@const chop=6*part(p,.57,.956)}
  {#each beans as y,r (y)}
    {@const hit=hitAt(y+4,72,119)}
    {@const cut=Math.min(6,Math.max(0,Math.floor(cuts-hit)+1))}
    {#if cut<6}
      <clipPath id="{id}-uncut-pod{r}"><rect x={podEdges[cut]} y={y-7} width={podEdges[7]-podEdges[cut]} height="16"/></clipPath>
      <g clip-path="url(#{id}-uncut-pod{r})"><g transform="translate(156 {y}) scale(1.16 .38)">{@render pod()}</g></g>
    {/if}
    {#each podEdges.slice(1) as right,c (right)}
      {#if c<cut || cut===6}
      {@const loose=ease(cuts,Math.min(c,5)+hit,Math.min(c,5)+hit+.21)}
      <clipPath id="{id}-bean{r}-{c}"><rect x={podEdges[c]} y={y-7} width={right-podEdges[c]} height="16"/></clipPath>
      <g transform="translate({(c-4)*4.3*loose} {((c+r)%2-.5)*1.5*loose})">
        <g clip-path="url(#{id}-bean{r}-{c})"><g transform="translate(156 {y}) scale(1.16 .38)">{@render pod()}</g></g>
        {#if c<6 && loose>0}<ellipse cx={right-.85} cy={y+1.2-.028*(right-143)} rx="1.45" ry="2.3" fill="#c6d894" stroke="#809f60" stroke-width=".8" opacity={loose}/>{/if}
      </g>
      {/if}
    {/each}
  {/each}
  {#each tomatoes as x,j (x)}
    {@const split=ease(across,(x+18-60)/202,(x+18-60)/202+.085)}
    <g transform="translate({x} 145) scale(.71 .68)">
      {#if split===0}
        {@render tomato(0)}
      {:else}
      {#each ty.slice(1) as bottom,r (bottom)}
        {@const dy=(r?3:-3)*split}
        {@const hit=hitAt(bottom+dy,-35,31)}
        {@const cut=Math.min(2,Math.max(0,Math.floor(chop-2*j-hit)+1))}
        {#if cut<2}
          <clipPath id="{id}-uncut-tom{j}-{r}"><rect x={tx[cut]} y={ty[r]} width={tx[3]-tx[cut]} height={bottom-ty[r]}/></clipPath>
          <g transform="translate(0 {dy})"><g clip-path="url(#{id}-uncut-tom{j}-{r})">{@render tomato(0)}</g></g>
        {/if}
        {#each tx.slice(1) as right,c (right)}
          {#if c<cut || cut===2}
          {@const away=ease(chop,2*j+Math.min(c,1)+hit,2*j+Math.min(c,1)+hit+.15)}
          <clipPath id="{id}-tom{j}-{r}-{c}"><rect x={tx[c]} y={ty[r]} width={right-tx[c]} height={bottom-ty[r]}/></clipPath>
          <g transform="translate({(c-1)*6*away} {dy})">
            {#if away<1}<g clip-path="url(#{id}-tom{j}-{r}-{c})" opacity={1-away}>{@render tomato(0)}</g>{/if}
            {#if away>0}<g transform="translate({(tx[c]+right)/2} {(r?1:-1)*10}) rotate({(j+c)%2?8:-6}) scale(1.05)" opacity={away}>{@render chunk('tomato',c)}</g>{/if}
          </g>
          {/if}
        {/each}
      {/each}
      {/if}
    </g>
  {/each}
  {#if p<.42}
    {@const k=Math.min(5,Math.floor(cuts))}
    {@const f=cuts-k}
    <g opacity={1-ease(p,.405,.42)}>{@render knife(mix(podEdges[k+1],podEdges[Math.min(6,k+2)],ease(f,.92,1)),bladeY(f,72,119),-105,.48)}</g>
  {:else if p<.56}<g opacity={ease(p,.42,.43)-ease(p,.54,.56)}>{@render knife(60+202*across,145,165,.43)}</g>
  {:else}
    {@const k=Math.min(5,Math.floor(chop))}
    {@const f=chop-k}
    {@const edge=(n:number)=>tomatoes[Math.floor(n/2)]+.71*tx[1+n%2]}
    <g opacity={ease(p,.56,.57)-ease(p,.956,1)}>{@render knife(mix(edge(k),edge(Math.min(5,k+1)),ease(f,.92,1)),145+.68*bladeY(f,-35,31),-105,.49)}</g>
  {/if}
{/snippet}

{@render board()}
{#if step===1}{@render leeks()}{:else if step===2}{@render courgette()}{:else if step===4}{@render beansAndTomatoes()}{/if}
