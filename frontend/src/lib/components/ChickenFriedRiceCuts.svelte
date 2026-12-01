<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { ring } from './PotatoSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const thigh='M-39 -6 Q-40 -17 -31 -20 Q-22 -24 -15 -19 Q-7 -16 2 -20 Q14 -24 22 -17 Q36 -19 40 -7 Q44 4 35 13 Q26 20 17 17 Q10 15 2 19 Q-9 23 -19 15 Q-26 12 -31 14 Q-41 10 -39 -6Z';
  const ginger='M-26 1 Q-26 -6 -18 -8 L-13 -10 Q-14 -18 -7 -20 Q-2 -23 2 -17 L4 -9 Q8 -9 12 -13 Q13 -20 20 -19 Q28 -19 26 -11 L20 -3 Q27 0 25 6 Q23 13 14 12 L7 10 Q0 16 -9 14 Q-14 12 -16 8 L-22 8 Q-28 7 -26 1Z';
  const meatXs=[100,218], spiceXs=[84,155,227];
  const meatCols=[-43,-28,-14,0,14,28,44], meatRows=[-25,-8,6,24];
  const minceCols=[-30,-20,-12,-4,4,12,20,30], minceRows=[-32,-19,-11,-3,5,12,20];
  const stalkRows=[101,116,131], ends=[-1,10,21,32,43,54,65,76,87,98,109,120,132,147];
</script>

{#snippet knife(x:number,y:number,angle:number,size:number)}
  <ChefKnife transform="translate({x} {y}) rotate({angle}) scale({size}) translate(48 22)"/>
{/snippet}
{#snippet food(meat:boolean,h:number)}
  {#if meat}
    <path d={thigh} fill="#de9288" stroke="#a2655c" stroke-width="1.7"/>
    <path d="M-34 -8 Q-27 -17 -18 -14 Q-8 -5 -1 -11 Q9 -19 20 -12 Q28 -7 33 -9 M-30 4 Q-20 -.5 -15 5 Q-7 13 3 6 Q13 -.5 29 5" fill="none" stroke="#f1b9a9" stroke-width="3.1"/>
    <path d="M-25 12 q8 -1 11 4 q7 5 15 1 M24 -14 q3 4 8 4" fill="none" stroke="#f7ceb4" stroke-width="2.5"/>
  {:else if h===2}
    <path d={ginger} fill="#d5ab71" stroke="#957446" stroke-width="1.6"/>
    <path d="M-17 -6 q5 4 3 10 M-10 -11 q5 1 7 -2 M4 -7 q8 2 10 8 M17 -10 l5 2" fill="none" stroke="#b08a55" stroke-width="1.6"/>
    <ellipse cx="-23" cy="1" rx="4.3" ry="6.4" fill="#f2d18a" stroke="#af8c55" stroke-width="1.2"/>
  {:else}{@render whole('garlic')}{/if}
{/snippet}

<!-- The cells tile each original shape exactly. Lane and cross-cut gaps only open
     after the blade passes the corresponding edge of that cell. -->
{#snippet grid(meat:boolean,xs:number[],cols:number[],rows:number[])}
  {@const nc=cols.length-2}
  {@const nr=rows.length-2}
  {@const lines=part(p,.035,.43)*nr}
  {@const cross=part(p,.465,.96)*nc*xs.length}
  {@const x0=xs[0]+cols[0]-3}
  {@const x1=xs[xs.length-1]+cols[nc+1]+3}
  {@const gap=meat?5.4:3.3}
  {#each xs as x,h (x)}
    <defs>
      <g id="{id}-food-{h}">{@render food(meat,h)}</g>
      <mask id="{id}-outline-{h}" style="mask-type: alpha" maskUnits="userSpaceOnUse" x="-45" y="-36" width="90" height="72"><use href="#{id}-food-{h}"/></mask>
    </defs>
    {#each rows.slice(0,-1) as y,r (y)}{#each cols.slice(0,-1) as left,c (left)}
      {@const right=cols[c+1]}
      {@const bottom=rows[r+1]}
      {@const contact=.10+.57*(x+cols[nc+1]-x0)/(x1-x0)}
      {@const lift=(r-nr)*gap*ease(lines,Math.min(r,nr-1)+contact,Math.min(r,nr-1)+contact+.13)}
      {@const cut=h*nc+Math.min(c,nc-1)}
      {@const touch=.10+.54*(126+bottom+lift-82)/75}
      {@const parting=ease(cross,cut+touch,cut+touch+.14)}
      {@const dx=((c-nc/2)+.75*Math.sin((r+1)*1.8+h))*gap*parting}
      {@const dy=lift+(gap*Math.sin(c*2.6+h)+(r-nr/2)*2)*parting}
      {@const turn=((c*31+r*53+h*23)%99-49)*(meat?.5:1.05)*parting}
      <clipPath id="{id}-cell-{h}-{r}-{c}"><rect x={left} {y} width={right-left} height={bottom-y}/></clipPath>
      <g transform="translate({x+dx} {126+dy}) rotate({turn} {(left+right)/2} {(y+bottom)/2})">
        {#if parting>0}<g transform="translate(0 {(meat?3.5:1.65)*parting})" mask="url(#{id}-outline-{h})"><rect x={left} {y} width={right-left} height={bottom-y} fill={meat?'#b77367':h===2?'#b38748':'#bfa67a'} stroke="none"/></g>{/if}
        <g clip-path="url(#{id}-cell-{h}-{r}-{c})">
          <use href="#{id}-food-{h}"/>
          {#if parting>0}<g opacity={parting} mask="url(#{id}-outline-{h})">
            <rect x={left} {y} width={right-left} height={bottom-y} fill={meat?'#eda699':h===2?'#efd08c':'#f9edca'} fill-opacity={meat?.54:.9} stroke="none"/>
            <path d="M{left+1} {bottom-1} L{left+1} {y+1} L{right-1} {y+1}" fill="none" stroke={meat?'#f9c9b8':h===2?'#fae4ab':'#fff8dd'} stroke-width={meat?1.8:1}/>
          </g>{/if}
        </g>
      </g>
    {/each}{/each}
  {/each}
  {#if p<.45}
    {@const k=Math.min(nr-1,Math.floor(lines))}
    {@const t=lines-k}
    {@const reset=ease(t,.73,1)}
    <g opacity={1-ease(p,.43,.45)}>{@render knife(mix(x0,x1,part(t,.10,.67)-reset),126+mix(rows[k+1],rows[Math.min(k+2,nr)],reset)-16*(1-ease(t,0,.1))-22*Math.sin(reset*Math.PI),-144,.44)}</g>
  {:else if p<.99}
    {@const k=Math.min(nc*xs.length-1,Math.floor(cross))}
    {@const f=cross-k}
    {@const x=(n:number)=>xs[Math.floor(n/nc)]+cols[1+n%nc]}
    <g opacity={ease(p,.45,.465)-ease(p,.96,.99)}>{@render knife(mix(x(k),x(Math.min(k+1,nc*xs.length-1)),ease(f,.8,1)),82+75*(part(f,.10,.64)-ease(f,.69,.93)),-101,.59)}</g>
  {/if}
{/snippet}

{#snippet scallions()}
  {@const last=ends.length-2}
  {@const time=part(p,.035,.94)*last}
  {@const k=Math.min(last-1,Math.floor(time))}
  {@const f=time-k}
  <defs>
    <linearGradient id="{id}-stalk"><stop stop-color="#f2e8c6"/><stop offset=".32" stop-color="#dce4ad"/><stop offset=".50" stop-color="#a3c27b"/><stop offset=".60" stop-color="#639657"/><stop offset="1" stop-color="#437247"/></linearGradient>
    <g id="{id}-onion"><path d="M1 -2 Q4 -7 17 -4 Q35 -2 57 -4 Q89 -6 143 -5 Q121 0 91 0 Q64 2 28 3 Q7 8 2 4Z" fill="url(#{id}-stalk)" stroke="#74895b" stroke-width="1.15"/><path d="M78 -1 Q104 -2 143 3 Q118 6 80 2Z" fill="#5b8c50" stroke="#55794a" stroke-width="1"/></g>
  </defs>
  {#each stalkRows as y,r (y)}
    {@const hit=.10+.53*(y+4-83)/64}
    {@const cut=Math.min(last+1,Math.floor(time+1-hit)+(time>=last-1+hit?1:0))}
    {#if cut<last+1}<clipPath id="{id}-left-{r}"><rect x={ends[cut]} y="-9" width="155" height="18"/></clipPath>
      <g transform="translate(84 {y})"><use href="#{id}-onion" clip-path="url(#{id}-left-{r})"/></g>
    {/if}
    {#each ends.slice(1) as end,j (end)}
      {#if j<cut}
        {@const released=ease(time,Math.min(j,last-1)+hit,Math.min(j,last-1)+hit+.20)}
        {@const pale=j<7}
        {@const dx=mix((ends[j]+end)/2,pale?(-21+12*j):(81+11*(j-7)),released)}
        <g transform="translate({84+dx} {y+(pale?4:-3)*released}) rotate({(-18+(r+j)%4*9)*released}) scale(1.03 1.21)">{@render ring(pale?0:1)}</g>
      {/if}
    {/each}
  {/each}
  {#if p<.99}<g opacity={1-ease(p,.94,.99)}>{@render knife(84+mix(ends[k+1],ends[Math.min(last,k+2)],ease(f,.84,1)),83+64*(part(f,.1,.63)-ease(f,.68,.88)),-101,.63)}</g>{/if}
{/snippet}

<g style:filter={step===2?'hue-rotate(-48deg) saturate(.72)':undefined}>{@render board()}</g>
{#if step===2}{@render grid(true,meatXs,meatCols,meatRows)}
{:else if step===5}{@render grid(false,spiceXs,minceCols,minceRows)}
{:else if step===6}{@render scallions()}{/if}
