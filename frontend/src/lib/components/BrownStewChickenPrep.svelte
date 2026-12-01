<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { tomatoFace } from './WarmRoastAsparagusSaladFood.svelte';
  import { onionHalf } from './MejadraOnion.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { pepperFlesh } from './PaprikaCreamPorkStewFood.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { portion } from './BrownStewChickenFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const stations=[
    {x:65,y:82,w:23,h:16,cols:3,rows:2},{x:133,y:82,w:27,h:12,cols:5,rows:1},
    {x:201,y:84,w:18,h:25,cols:3,rows:3},{x:71,y:141,w:17,h:21,cols:3,rows:3},
    {x:155,y:140,w:28,h:15,cols:4,rows:2},{x:282,y:144,w:25,h:10,cols:6,rows:3}
  ];
  const cells=[0,1,2,3,4,5];
  const joints=[[-21,-14],[21,-14],[-16,22],[16,22],[0,0]];
  function blade(s:typeof stations[number],i:number,n:number,sweep:number) {
    const across=n<s.rows-1;
    if(across) return {
      x:(i===5?-1:1)*mix(s.w+5,-s.w-3,sweep),
      y:-s.h+2*s.h*(n+1)/s.rows,
      angle:i===5?174:-12
    };
    return {
      x:-s.w+2*s.w*(n-s.rows+2)/s.cols,
      y:(i<3?-1:1)*mix(-s.h-6,s.h+3,sweep),
      angle:i<3?86:i===5?261:-99
    };
  }
</script>

{#snippet produce(i:number)}
  {#if i===0}<g transform="scale(1.38 .94)">{@render tomatoFace()}</g>
  {:else if i===1}
    {#each [-6,0,6] as y,j (y)}<g transform="translate(0 {y}) rotate({j-1})" stroke-width=".9">
      <path d="M-25 -1.5 Q-17 -3 -12 -1.9 L23 -2.6 L25 .2 L-12 1.8 Q-20 4 -25 2.2Z" fill="#8bac65" stroke="#587647"/>
      <path d="M-25 -1.5 Q-18 -3 -10 -1.8 L-3 -1.8 -4 1.5 -13 1.9 Q-20 4 -25 2.2Z" fill="#e3e1b4" stroke="none"/>
      <path d="M-3 -.5 L21 -1.2" fill="none" stroke="#c5d58b"/>
    </g>{/each}
  {:else if i===2}
    {#each [-1,1] as side (side)}<g transform="translate({4*side} {9+12*side}) scale(.34 .43) translate(-37 0)">{@render onionHalf()}</g>{/each}
  {:else if i===3}
    {#each [-1,1] as side (side)}<g transform="translate({3*side} {3+9*side}) rotate(20) scale(.61)">{@render garlic()}</g>{/each}
  {:else if i===4}<g transform="scale(.54 .64)">{@render pepperFlesh()}</g>
  {:else}<g transform="translate(-24 0) scale(.34 .58)">{@render carrot()}</g>{/if}
{/snippet}

{#snippet chopping()}
  <g transform="translate(-4 -73) scale(.86 1.52)">{@render board()}</g>
  <g transform="translate(239 58) scale(.265 .72)">{@render board()}</g>
  <defs>{#each stations as s,i (s)}<g id="{id}-veg{i}">{@render produce(i)}</g>{/each}</defs>
  {#each stations as s,i (s)}
    {@const local=part(p,.015+i*.16,.169+i*.16)}
    {@const nr=s.rows-1}
    {@const count=nr+s.cols-1}
    {@const t=local*count}
    <g transform="translate({s.x} {s.y})">
      {#each cells.slice(0,s.rows) as row (row)}
        {@const startY=-s.h+2*s.h*row/s.rows}
        {@const rowOpen=row===0 || t>=row-1+.64}
        {#if rowOpen}
          {@const lastRow=row===nr || t<row+.64?s.rows:row+1}
          {@const endY=-s.h+2*s.h*lastRow/s.rows}
          {@const dy=row<nr?-(nr-row)*2.8*ease(t,row+.64,row+.96):1.6*ease(t,nr-1+.64,nr)}
          {#each cells.slice(0,s.cols) as col (col)}
            {@const startX=-s.w+2*s.w*col/s.cols}
            {#if col===0 || t>=nr+col-1+.64}
              {@const lastCol=col===s.cols-1 || t<nr+col+.64?s.cols:col+1}
              {@const endX=-s.w+2*s.w*lastCol/s.cols}
              {@const freed=ease(t,nr+Math.min(col,s.cols-2)+.64,nr+Math.min(col,s.cols-2)+.97)}
              {@const dx=col<s.cols-1?-(s.cols-1-col)*(i===5?1.5:2.3)*freed:2*freed}
              {@const clip=`${id}-veg${i}-${row}-${col}`}
              <clipPath id={clip}><rect x={startX} y={startY} width={endX-startX} height={endY-startY}/></clipPath>
              <g transform="translate({dx} {(s.rows===1?0:dy)+2.5*((col*2+row)%3-1)*freed}) rotate({((col*13+row*7)%29-14)*freed} {(startX+endX)/2} {(startY+endY)/2})">
                {#if freed>0}<g clip-path="url(#{clip})" transform="translate(0 {.85*freed})" style:filter="brightness(.73)"><use href="#{id}-veg{i}"/></g>{/if}
                <g clip-path="url(#{clip})"><use href="#{id}-veg{i}"/></g>
                {#if i===1 && col>0 && freed>0}{#each [-6,0,6] as band (band)}<ellipse cx={startX+.75} cy={band} rx=".85" ry="1.7" fill="#d5dfa4" stroke="#789058" stroke-width=".65" opacity={freed}/>{/each}{/if}
              </g>
            {/if}
          {/each}
        {/if}
      {/each}
      {#if local>0 && local<1}
        {@const n=Math.min(count-1,Math.floor(t))}
        {@const f=t-n}
        {@const strike=blade(s,i,n,ease(f,.16,.64))}
        {@const next=blade(s,i,Math.min(count-1,n+1),0)}
        {@const reset=ease(f,.70,1)}
        <g opacity={ease(t,0,.13)-ease(t,count-.22,count)}>
          <ChefKnife transform="translate({mix(strike.x,next.x,reset)} {mix(strike.y,next.y,reset)-8*Math.sin(reset*Math.PI)}) rotate({mix(strike.angle,next.angle,reset)}) scale(.45) translate(48 22)"/>
        </g>
      {/if}
    </g>
  {/each}
{/snippet}

{#snippet jointing()}
  {@const t=5*part(p,.04,.94)}
  <g transform="translate(-5 -55) scale(1.03 1.44)">{@render board()}</g>
  <g transform="translate(160 105) scale(1.07)">
    <defs><clipPath id="{id}-half"><rect x="0" y="-50" width="43" height="106"/></clipPath></defs>
    {#each [0,1,2,3] as i (i)}
      {@const side=i%2?1:-1}
      {@const leg=i>=2}
      {@const detach=ease(t,i+.65,i+.99)}
      <g transform="translate({side*(leg?25+49*detach:28+54*detach)} {leg?23+8*detach:-14-5*detach}) scale({side} 1) rotate({leg?39-64*detach:-39+49*detach}) scale({leg?1.1:1})">
        {@render portion(id,i)}
      </g>
    {/each}
    {#each [-1,1] as side,j (side)}
      {@const split=ease(t,4.65,4.99)}
      <g transform="scale({side} 1) translate({21*split} 0)"><g clip-path="url(#{id}-half)"><g transform="translate(12 -.5) rotate(90) scale(1.52 1.28)">{@render portion(id,4+j)}</g></g></g>
    {/each}
    {#if t<5}
      {@const n=Math.floor(t)}
      {@const f=t-n}
      {@const approach=ease(f,.10,.65)}
      {@const target=joints[n]}
      <g opacity={ease(f,-.09,.12)-ease(f,.76,.98)}><ChefKnife transform="translate({target[0]} {target[1]+(n===4?mix(-42,37,approach):mix(-21,11,approach))-13*ease(f,.72,.96)}) rotate({-98+(n===4?0:(n%2?1:-1)*10)}) scale({n===4?.40:.46}) translate(48 22)"/></g>
    {/if}
  </g>
{/snippet}
{#if step===1}{@render chopping()}{:else}{@render jointing()}{/if}
