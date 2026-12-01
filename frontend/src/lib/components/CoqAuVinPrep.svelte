<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { mushroom } from './CoqAuVinFood.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { sprig, chopped } from './ChickenCouscousFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const rashers=[96,121,146], edges=[-66,-44,-22,0,22,44,66];
  const cloves=[99,123,147], columns=[-23,-13,-5,4,12,23], bands=[-32,-15,-3,8,21];
  const leafEdges=[-35,-22,-9,4,17,34];
  const big=[[97,103],[155,128],[87,151]], small=[[197,90],[148,152],[139,92]];
</script>

{#snippet blade(x:number,y:number,angle:number,k:number)}
  <ChefKnife transform="translate({x} {y}) rotate({angle}) scale({k}) translate(48 22)"/>
{/snippet}
{#snippet baconPrep()}
  {@const trim=3*part(p,.035,.43)}
  {@const chop=5*part(p,.47,.94)}
  <g style="filter: hue-rotate(-45deg)">{@render board()}</g>
  <g transform="translate(201 49) scale(.91 .89)">{@render plate()}</g>
  <defs>
    <g id="{id}-lean"><path d="M-61 -5 Q-42 -9 -24 -5 Q-9 -2 9 -5 Q28 -9 45 -6 L61 -6 Q67 -4 63 2 Q60 7 47 7 Q24 4 9 8 Q-9 12 -23 7 Q-43 3 -60 8 Q-67 7 -64 1Z" fill="#c97765" stroke="#8f5847" stroke-width="1.3"/><path d="M-58 2 Q-39 -2 -22 3 T10 3 Q28 -1 46 2 L58 1" stroke="#edb29b" stroke-width="2.3" fill="none"/></g>
    <path id="{id}-fat" d="M-61 -5Q-42 -9 -24 -5Q-9 -2 9 -5Q28 -9 45 -6L61 -6L61 -9Q43 -14 24 -12Q6 -8 -9 -10Q-31 -16 -49 -12L-60 -11Z" fill="#f2dec5" stroke="#ab816a" stroke-width="1.1"/>
  </defs>
  {#each rashers as y,r (y)}
    {@const cut=part(trim-r,.08,.72)}
    {@const off=ease(trim-r,.73,.96)}
    {@const edge=mix(-64,65,cut)}
    {@const hit=.12+.62*((y+4)-77)/79}
    {@const cuts=Math.max(0,Math.min(5,Math.floor(chop-hit)+1))}
    <g transform="translate(157 {y})">
      <clipPath id="{id}-attached{r}"><rect x={edge} y="-18" width={67-edge} height="21"/></clipPath>
      <clipPath id="{id}-trimmed{r}"><rect x="-66" y="-18" width={66+edge} height="21"/></clipPath>
      {#if cut<1}<use href="#{id}-fat" clip-path="url(#{id}-attached{r})"/>{/if}
      {#if cut>0}<g transform="translate({44*off} {(53+7*r-y)*off}) rotate({4.2*cut*(1-off)} {edge} -6)"><use href="#{id}-fat" clip-path="url(#{id}-trimmed{r})"/></g>{/if}
      {#each edges.slice(1) as right,c (right)}
        {#if c<=cuts}
          {@const open=ease(chop,Math.min(c,4)+hit,Math.min(c,4)+hit+.14)}
          <clipPath id="{id}-rasher{r}-{c}"><rect x={edges[c]} y="-11" width={(c===cuts?66:right)-edges[c]} height="25"/></clipPath>
          <g transform="translate({(c-4)*5.5*open} {(c%2?1:-1)*1.6*open})"><use href="#{id}-lean" clip-path="url(#{id}-rasher{r}-{c})"/></g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if p<.45}
    {@const r=Math.min(2,Math.floor(trim))}
    {@const f=trim-r}
    {@const sweep=part(f,.08,.72)}
    {@const back=ease(f,.76,1)}
    <g opacity={1-ease(p,.43,.45)}>{@render blade(mix(93+129*sweep,93,back),mix(rashers[r]-5-2*Math.sin(sweep*3*Math.PI),rashers[Math.min(r+1,2)]-5,back)-20*Math.sin(Math.PI*back)-18*(1-ease(f,0,.08)), -168,.54)}</g>
  {:else if p<.985}
    {@const k=Math.min(4,Math.floor(chop))}
    {@const f=chop-k}
    <g opacity={ease(p,.45,.47)-ease(p,.94,.985)}>{@render blade(157+mix(edges[k+1],edges[Math.min(k+2,5)],ease(f,.81,1)),77+79*(part(f,.12,.74)-ease(f,.76,.95)),-91,.52)}</g>
  {/if}
{/snippet}

{#snippet aromatics()}
  {@const h=3*part(p,.02,.22)}
  {@const v=4*part(p,.225,.48)}
  {@const herb=4*part(p,.50,.78)}
  {@const reserve=ease(p,.80,.94)}
  {@render board()}<g transform="translate(241 64) scale(.54 .66)">{@render plate()}</g>
  <defs><g id="{id}-clove">{@render whole('garlic')}</g><g id="{id}-herb">{#each [-14,3,19] as a (a)}<g transform="rotate({a}) scale(.89)">{@render sprig()}</g>{/each}</g></defs>
  {#each cloves as y,r (y)}
    {@const across=.05+.74*(r+1)/3}
    {@const rows=Math.max(0,Math.min(3,Math.floor(h-across)+1))}
    <g transform="translate(105 {y}) scale(.79 .67)">
      {#each bands.slice(1) as bottom,b (bottom)}
        {#if b<=rows}
          {@const endY=b===rows?21:bottom}
          {@const stroke=Math.min(b,2)+across}
          {@const dy=(b-1.6)*2.8*ease(h,stroke,stroke+.07)}
          {@const hit=.09+.64*((y+.67*(endY+dy))-73)/93}
          {@const cuts=Math.max(0,Math.min(4,Math.floor(v-hit)+1))}
          {#each columns.slice(1) as right,c (right)}
            {#if c<=cuts}
              {@const endX=c===cuts?23:right}
              {@const loose=ease(v,Math.min(c,3)+hit,Math.min(c,3)+hit+.11)}
              <clipPath id="{id}-cell{r}{b}{c}"><rect x={columns[c]} y={bands[b]} width={endX-columns[c]} height={endY-bands[b]}/></clipPath>
              <g transform="translate({(c-3)*3.2*loose} {dy+((b+2*c+r)%3-1)*1.6*loose}) rotate({((b+2*c+r)%5-2)*5*loose} {(columns[c]+endX)/2} {(bands[b]+endY)/2})">
                <use href="#{id}-clove" clip-path="url(#{id}-cell{r}{b}{c})"/>
              </g>
            {/if}
          {/each}
        {/if}
      {/each}
    </g>
  {/each}
  {#if p>=.79 && p<.975}<g transform="translate({216+25*reserve} {134-69*reserve-20*Math.sin(Math.PI*reserve)})" opacity={ease(p,.79,.81)-ease(p,.94,.975)}><ChefKnife transform="rotate(-8) scale(.69) translate(22 3)"/></g>{/if}
  <g transform="translate({216+25*reserve} {133-69*reserve-20*Math.sin(Math.PI*reserve)}) scale({1-.23*reserve})">
    {#each leafEdges.slice(1) as x,c (x)}
      {@const sep=ease(herb,Math.min(c,3)+.57,Math.min(c,3)+.84)}
      <clipPath id="{id}-leaves{c}"><rect x={leafEdges[c]} y="-37" width={x-leafEdges[c]} height="73"/></clipPath>
      {#if sep<1}<use href="#{id}-herb" opacity={1-sep} clip-path="url(#{id}-leaves{c})"/>{/if}
      {#if sep>0}{#each [-8,0,9] as y,j (y)}<g opacity={sep} transform="translate({(leafEdges[c]+x)/2+(c-2)*1.6*sep+(j%2)*2} {y+(c%2)*1.2}) rotate({c*28+j*19}) scale(.8)">{@render chopped()}</g>{/each}{/if}
    {/each}
  </g>
  {#if p<.224}
    {@const k=Math.min(2,Math.floor(h))}
    {@const f=h-k}
    {@const t=part(f,.05,.79)*3}
    {@const r=Math.min(2,Math.floor(t))}
    {@const back=ease(f,.81,1)}
    {@render blade(mix(84+41*(t-r),84,back),mix(cloves[r]+.67*bands[k+1],cloves[0]+.67*bands[Math.min(k+2,3)],back),-168,.42)}
  {:else if p<.49}
    {@const k=Math.min(3,Math.floor(v))}
    {@const f=v-k}
    {@render blade(105+.79*mix(columns[k+1],columns[Math.min(k+2,4)],ease(f,.8,1)),73+93*(part(f,.09,.73)-ease(f,.76,.94)),-90,.46)}
  {:else if p<.80}
    {@const k=Math.min(3,Math.floor(herb))}
    {@const f=herb-k}
    {@render blade(216+mix(leafEdges[k+1],leafEdges[Math.min(k+2,4)],ease(f,.8,1)),101+49*(ease(f,.04,.57)-ease(f,.62,.86)),-91,.53)}
  {/if}
{/snippet}

{#snippet mushrooms()}
  {@const sorted=part(p,.02,.35)*3}
  {@const time=3*part(p,.38,.93)}
  {@render board()}<g transform="translate(249 122) scale(.56 1.27)">{@render plate()}</g>
  {#each small as s,i (s)}
    {@const move=ease(sorted-i,.08,.86)}
    {@const x=mix(s[0],231+i*16,move)}
    {@const y=mix(s[1],120+i%2*9,move)-18*Math.sin(Math.PI*move)}
    <g transform="translate({x} {y}) scale(.94)">{@render mushroom(false,0)}</g>
    {#if move>0 && move<1}<g transform="translate({x} {y-2}) scale(.63)">{@render tongs(.2)}</g>{/if}
  {/each}
  {#each big as s,i (s)}
    {@const f=time-i}
    {@const open=ease(f,.57,.86)}
    <g transform="translate({s[0]} {s[1]}) scale(1.65)">
      {#if open===0}{@render mushroom(false,0)}{:else}
      {#each [-1,1] as side (side)}
        <clipPath id="{id}-cap{i}-{side}"><rect x={side===-1?-15:0} y="-17" width="15" height="29"/></clipPath>
        <g transform="translate({side*9.5*open} {side*1.1*open})">
          {#if open<1}<g clip-path="url(#{id}-cap{i}-{side})" opacity={1-open}>{@render mushroom(false,0)}</g>{/if}
          {#if open>0}<g transform="translate({side*4} 0) scale({side*.73} .96) rotate(9)" opacity={open}>{@render mushroom(true,0)}</g>{/if}
        </g>
      {/each}
      {/if}
    </g>
  {/each}
  {#if p>.35 && p<.985}
    {@const k=Math.min(2,Math.floor(time))}
    {@const f=time-k}
    {@const back=ease(f,.78,1)}
    <g opacity={ease(p,.35,.38)-ease(p,.93,.985)}>{@render blade(mix(big[k][0],big[Math.min(k+1,2)][0],back),mix(big[k][1],big[Math.min(k+1,2)][1],back)-23+35*(ease(f,.08,.57)-ease(f,.60,.82)),-94,.58)}</g>
  {/if}
{/snippet}
{#if step===1}{@render baconPrep()}{:else if step===8}{@render aromatics()}{:else if step===16}{@render mushrooms()}{/if}
