<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import ChickenBreast from './ChickenBreast.svelte';
  import { board, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { olive } from './AjiFood.svelte';
  import { shallot, shallotFace, oliveFace, piece } from './ChickenParmentierFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bulbs=[[67,101],[126,101],[185,101],[244,101],[94,145],[154,145],[214,145]];
  const sides=[-1,1];
  const roots=[88,101,116,132,147], edges=[78,100,122,144,166,188,210,232,252];
  const gx=[-17,-11,-5,1,7,12,17], gy=[-27,-21,-15,-9,-3,3,11];
  const cloveCells=[[4],[3,4],[2,3,4,5],[1,2,3,4,5],[0,1,2,3,4],[1,2,3]];
  const pulls=[[203,140],[187,132],[172,125],[157,120],[141,119],[125,121],[106,125]];
  const tears=[217,196,180,165,149,133,116,91];
  const side=(x:number)=>`${x+3} 85 ${x-2} 105 ${x+2} 116 ${x-3} 130 ${x+3} 141 ${x} 157`;
  const oliveX=[70,119,168,217], oliveY=[88,110,132,154];
  const stones=[[0,1],[2,2]];
  const next=(n:number,last:number)=>Math.min(n+1,last);
  const landing=(i:number)=>[201+(i*19)%40,99+(i*19)%48];
</script>

{#snippet blade(x:number,y:number,angle:number,size:number)}
  <ChefKnife transform="translate({x} {y}) rotate({angle}) scale({size}) translate(48 22)" />
{/snippet}
{#snippet halveShallots()}
  {@const peel=7*part(p,.02,.43)}
  {@const time=2*part(p,.46,.94)}
  {@const row=Math.min(1,Math.floor(time))}
  {@const f=time-row}
  {@render board()}
  {#each sides as sign (sign)}<clipPath id="{id}-bulb{sign}"><rect x="-28" y={sign<0?-15:0} width="56" height="15" /></clipPath>{/each}
  {#each bulbs as at,i (at)}
    {@const strip=ease(peel-i,.08,.77)}
    {@const hit=(at[0]+22-42)/231*.68+.10}
    {@const gap=ease(time-(i>=4?1:0),hit,hit+.10)}
    <g transform="translate({at[0]} {at[1]})">
      {#each sides as sign (sign)}
        <g transform="translate(0 {sign*8*gap})"><g clip-path="url(#{id}-bulb{sign})">{@render shallot()}</g>
          {#if gap>0}<g transform="scale(1 {.55*gap})">{@render shallotFace()}</g>{/if}
        </g>
      {/each}
      {#if strip<1}<g transform="translate({-5*strip} {14*strip}) rotate({18*strip}) scale(1 {1-.78*strip})" opacity={1-ease(strip,.75,1)}>{@render shallot(true)}</g>{/if}
      {#if strip>0}<path d="M-12 0q5 -3 9 -.4t11 -.3l-5 3q-10 3 -15 -2Z" transform="translate({-3*strip} {16*strip}) rotate({12*strip})" fill="#b6704d" stroke="#9b6849" stroke-width=".7" opacity={strip} />{/if}
    </g>
  {/each}
  {#if p<.45}
    {@const k=Math.min(6,Math.floor(peel))}
    {@const r=peel-k}
    {@const lift=ease(r,.77,1)}
    <g opacity={1-ease(p,.423,.45)}>{@render blade(mix(bulbs[k][0]-16+13*ease(r,.08,.77),bulbs[next(k,6)][0]-16,lift),mix(bulbs[k][1]-6+19*ease(r,.08,.77),bulbs[next(k,6)][1]-6,lift)-16*Math.sin(lift*Math.PI),-56,.46)}</g>
  {:else if p<.99}
    {@const reset=ease(f,.79,1)}
    <g opacity={ease(p,.45,.46)-ease(p,.94,.99)}>{@render blade(mix(42+231*part(f,.10,.78),42,reset),mix(row?145:101,145,reset)-22*Math.sin(reset*Math.PI),-127,.45)}</g>
  {/if}
{/snippet}

{#snippet choppedRoots()}
  {@const time=7*part(p,.03,.94)}
  {@const n=Math.min(6,Math.floor(time))}
  {@const f=time-n}
  {@render board()}
  <defs>
    <g id="{id}-carrot" transform="translate(80 0) scale(1.19 .48)">{@render carrot()}</g>
    <g id="{id}-celery" stroke-width="1.2"><path d="M81 -4Q103 -2 122 -3Q188 -5 241 -7Q251 -6 250 -1L248 4Q240 7 231 3Q168 2 119 6Q92 8 81 5Q77 1 81 -4Z" fill="#b6cd88" stroke="#758b5b" /><path d="M84 0Q124 4 165 -1L242 -4M86 3Q121 6 157 2L244 0" fill="none" stroke="#e1e9b0" stroke-width="1.5" /></g>
  </defs>
  {#each roots as y,r (y)}
    {@const isCarrot=r>=2}
    {@const contact=.08+.59*(y+5-73)/85}
    <g transform="translate(0 {y})">
      {#each edges.slice(1) as end,k (end)}
        {@const split=ease(time,Math.min(6,k)+contact,Math.min(6,k)+contact+.13)}
        <clipPath id="{id}-root{r}-{k}"><rect x={edges[k]} y="-12" width={end-edges[k]} height="23" /></clipPath>
        <g transform="translate({(k-5)*4.2*split} {((k+r)%2?1.1:-1)*split})">
          <g clip-path="url(#{id}-root{r}-{k})"><use href="#{id}-{isCarrot?'carrot':'celery'}" /></g>
          {#if k<7 && split>0}
            {#if isCarrot}<ellipse cx={end-.8} rx="1.9" ry={1.6+k*.78} fill="#ffbb70" stroke="#b7783f" stroke-width=".85" opacity={split}/>
            {:else}<path d="M{end-1} -3.2q2 2 3 0l-.4 5q-1 2 -2.6 .1Z" fill="#e2e8ad" stroke="#8c9f69" stroke-width=".85" opacity={split}/>{/if}
          {/if}
        </g>
      {/each}
    </g>
  {/each}
  {#if p<.99}<g opacity={1-ease(p,.94,.99)}>{@render blade(mix(edges[n+1],edges[next(n,6)+1],ease(f,.80,1)),73+85*(part(f,.08,.67)-ease(f,.69,.89)),-95,.48)}</g>{/if}
{/snippet}

{#snippet minceGarlic()}
  {@const horizontal=5*part(p,.04,.43)}
  {@const vertical=5*part(p,.47,.94)}
  {@render board()}
  <g transform="translate(157 131) scale(1.82)">
    <defs><g id="{id}-clove">{@render garlic()}</g></defs>
    {#each gy.slice(1) as bottom,r (bottom)}
      {#each gx.slice(1) as right,c (right)}
        {@const slide=ease(horizontal,Math.min(r,4)+.09+.54*(right+21)/42,Math.min(r,4)+.80)}
        {@const dy=(r-3)*1.5*slide}
        {@const hit=.08+.56*(bottom+dy+36)/57}
        {@const loose=ease(vertical,Math.min(c,4)+hit,Math.min(c,4)+hit+.14)}
        <clipPath id="{id}-mince{r}-{c}"><rect x={gx[c]} y={gy[r]} width={right-gx[c]} height={bottom-gy[r]} /></clipPath>
        {#if loose<1}<g transform="translate(0 {dy})" opacity={1-loose}><use href="#{id}-clove" clip-path="url(#{id}-mince{r}-{c})" /></g>{/if}
        {#if loose>0 && cloveCells[r].includes(c)}
          {@const x=(right+gx[c])/2}
          {@const y=(bottom+gy[r])/2+dy}
          <g transform="translate({x-(3+(5-c)*2+(r%3)*1.8)*loose} {y+(3*Math.sin(r*5+c)-.29*y)*loose}) rotate({(c*19-r*31)*loose}) scale(1.28)" opacity={loose}>{@render piece('garlic')}</g>
        {/if}
      {/each}
    {/each}
    {#if p<.46}
      {@const n=Math.min(4,Math.floor(horizontal))}
      {@const f=horizontal-n}
      <g opacity={1-ease(p,.43,.46)}>{@render blade(-21+42*(part(f,.09,.63)-ease(f,.73,1)),gy[n+1]-7*Math.sin(Math.PI*part(f,.68,1)),-163,.36)}</g>
    {:else if p<.99}
      {@const n=Math.min(4,Math.floor(vertical))}
      {@const f=vertical-n}
      <g opacity={ease(p,.46,.47)-ease(p,.94,.99)}>{@render blade(mix(gx[n+1],gx[next(n,4)+1],ease(f,.78,1)),-36+57*(part(f,.08,.64)-ease(f,.69,.9)),-96,.25)}</g>
    {/if}
  </g>
{/snippet}

{#snippet shredChicken()}
  {@const time=pulls.length*part(p,.08,.91)}
  {@const n=Math.min(pulls.length-1,Math.floor(time))}
  {@const f=time-n}
  {@const pull=ease(f,.18,.69)}
  {@const back=ease(f,.71,1)}
  {@const out=ease(p,.91,.98)}
  {@const from=pulls[n]}
  {@const to=landing(n)}
  {@const again=pulls[Math.min(n+1,pulls.length-1)]}
  {@render board()}
  <defs><g id="{id}-roast"><ChickenBreast cooked /></g></defs>
  <g transform="translate(-13 4)">
    <clipPath id="{id}-remaining"><polygon points="80 85 {side(tears[n+(pull>0?1:0)])} 80 157" /></clipPath>
    <use href="#{id}-roast" clip-path="url(#{id}-remaining)" />
    {#each pulls as at,i (at)}
      {@const tug=ease(time-i,.18,.69)}
      {#if tug>0}
        {@const expose=ease(tug,0,.32)}
        {@const end=landing(i)}
        <g transform="translate({(end[0]-at[0])*tug} {(end[1]-at[1])*tug-5*Math.sin(Math.PI*tug)})">
          {#if expose<1}
            <clipPath id="{id}-torn{i}"><polygon points="{side(tears[i])} {tears[i+1]} 157 {tears[i+1]+3} 141 {tears[i+1]-3} 130 {tears[i+1]+2} 116 {tears[i+1]-2} 105 {tears[i+1]+3} 85" /></clipPath>
            <use href="#{id}-roast" clip-path="url(#{id}-torn{i})" opacity={1-expose} />
          {/if}
          <g transform="translate({at[0]} {at[1]})" opacity={expose}>
            {#each (i===0 || i===pulls.length-1?[-1,1]:[-1,0,1]) as k (k)}
              <g transform="translate({k*(4+2*tug)} {k*(3+2*tug)}) rotate({((i*37+k*29)%87-33)*tug}) scale({.88+(i%3)*.10})">{@render piece('chicken')}</g>
            {/each}
          </g>
        </g>
      {/if}
    {/each}
    <g transform="translate({mix(mix(from[0],to[0],pull),again[0],back)+16*out} {mix(mix(from[1],to[1],pull)-5*Math.sin(Math.PI*pull),again[1],back)-22*Math.sin(Math.PI*back)-18*(1-ease(p,0,.08)+out)}) rotate(13) scale(.83)" opacity={1-out}>{@render fork()}</g>
    <g transform="translate({102-18*out} {126-17*(1-ease(p,0,.08)+out)}) rotate(-66) scale(.86)" opacity={1-out}>{@render fork()}</g>
  </g>
{/snippet}

{#snippet halveOlives()}
  {@const time=4*part(p,.03,.67)}
  {@const k=Math.min(3,Math.floor(time))}
  {@const f=time-k}
  {@const remove=2*part(p,.69,.94)}
  {@render board()}
  {#each sides as sign (sign)}<clipPath id="{id}-olive{sign}"><rect x={sign<0?-11:0} y="-13" width="11" height="26" /></clipPath>{/each}
  {#each oliveX as x,col (x)}{#each oliveY as y (y)}
    {@const hit=.08+.60*(y+8-72)/94}
    {@const split=ease(time-col,hit,hit+.13)}
    <g transform="translate({x} {y}) scale(.94)">
      {#each sides as sign (sign)}
        <g transform="translate({sign*11*split} 0)"><g clip-path="url(#{id}-olive{sign})">{@render olive()}</g>
          {#if split>0}<g transform="scale({.82*split} .99)">{@render oliveFace()}</g>{/if}
        </g>
      {/each}
    </g>
  {/each}{/each}
  {#if p<.695}<g opacity={1-ease(p,.67,.695)}>{@render blade(mix(oliveX[k],oliveX[next(k,3)],ease(f,.80,1)),72+94*(part(f,.08,.68)-ease(f,.70,.91)),-95,.48)}</g>{/if}
  <!-- Two halves have a stone. Lift each from its cavity to a separate spot on the board. -->
  {#each stones as at,i (at)}
    {@const y=oliveY[at[1]]}
    {@const hit=.08+.60*(y+8-72)/94}
    {@const split=ease(time-at[0],hit,hit+.13)}
    {@const travel=ease(remove-i,.23,.74)}
    {@const x=mix(oliveX[at[0]]+10.3,263,travel)}
    {@const sy=mix(y,106+15*i,travel)-25*Math.sin(Math.PI*travel)}
    {#if remove>i && remove<i+1}
      {@const reach=ease(remove-i,0,.2)-ease(remove-i,.78,.99)}
      <g transform="translate({x+2} {sy+2-15*(1-reach)}) scale(.46)" opacity={reach}>{@render spoon()}</g>
    {/if}
    <g transform="translate({x} {sy}) rotate({20*travel})" opacity={split}><path d="M0 -6q6 5 1 12q-6 -4 -1 -12Z" fill="#b08b61" stroke="#7c6147" stroke-width=".85"/><path d="M0 -3v6" stroke="#dcc39a" stroke-width="1"/></g>
  {/each}
{/snippet}

{#if step===6}{@render halveShallots()}{:else if step===7}{@render choppedRoots()}{:else if step===8}{@render minceGarlic()}{:else if step===14}{@render shredChicken()}{:else if step===15}{@render halveOlives()}{/if}
