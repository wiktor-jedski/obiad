<svelte:options namespace="svg" />
<script module lang="ts">
  import { tray } from './FalafelPitaFood.svelte';
  import { sheet } from './VeganLasagnaFood.svelte';
  import { grated } from './FrenchOnionSoupFood.svelte';
  import { ball, red, ivory } from './LasagneFood.svelte';
  import { part } from './ZucchiniKitchen.svelte';
  export { noodle, tornCheese };
  export const footprint='M-85 -23Q-81 -25 -74 -24L77 -24Q84 -25 87 -20L98 16Q101 22 92 23H-93Q-101 23 -98 17Z';
  export const layerY=(i:number)=>4-4.1*i;
  export const noodleX=(i:number)=>i%2===0?-45:43;
  export const noodleY=(i:number)=>layerY(Math.floor(i/2))-1.4-(i%2)*.7;
  export const topY=noodleY(7)-.7;
  // Ragged boundaries are shared by adjoining pieces so the six fragments reconstruct a whole ball.
  const columns=[[-36,-10,11,36],[-36,-13,15,36],[-36,-8,9,36]];
  const cheeseSpots=[[-62,-12],[4,-12],[65,-10],[-78,9],[-18,9],[51,9]];
  export const pieces=cheeseSpots.map(([x,y],i)=>{
    const r=Math.floor(i/3),c=i%3, l=columns[r][c], ll=columns[r+1][c], h=columns[r][c+1],hh=columns[r+1][c+1],a=-27+27*r,b=a+27;
    // Each polygon follows both vertical seams top-to-bottom, reversing the left one.
    const zig=(u:number,v:number)=>[[u+1.6,a+7],[v-2.1,a+14],[v+1.2,a+19]];
    const cross=(left:number,right:number,y0:number)=>[[left,y0],[(2*left+right)/3,y0+2.6],[(left+2*right)/3,y0-2.1],[right,y0]];
    const poly=[...cross(l,h,a),...zig(h,hh),...cross(ll,hh,b).reverse(),...zig(l,ll).reverse()].map(pt=>pt.join(',')).join(' ');
    return {i,x,y,sx:(l+h+ll+hh)/4,sy:(a+b)/2,poly};
  });
  export const parmesan=Array.from({length:64},(_,i)=>({i,x:-85+(i%16)*11.25+((i>>4)%2)*2.1,y:-17+(i>>4)*10.4+((i*3)%5),a:i*31%130-65}));
  const texture=Array.from({length:47},(_,i)=>({i,x:-85+(i%16)*11.2+Math.floor(i/16)*1.3,y:-14+Math.floor(i/16)*13+(i*7%5),a:i*33%70-35}));
</script>
<script lang="ts">
  let {ragu=4,pasta=8,cream=1,cheese=6,parm=1,bake=0,bubbling=0,time=0}:{ragu?:number;pasta?:number;cream?:number;cheese?:number;parm?:number;bake?:number;bubbling?:number;time?:number}=$props();
  const id=$props.id();
</script>

{#snippet noodle()}<g transform="scale(1.34 2.85)">{@render sheet(1)}</g>{/snippet}
{#snippet tornCheese(uid:string,i:number)}
  {@const q=pieces[i]}
  <clipPath id="{uid}-cheese{i}"><polygon points={q.poly}/></clipPath>
  <clipPath id="{uid}-round{i}">{@render ball()}</clipPath>
  <g transform="translate({-q.sx} {-q.sy})">
    <g clip-path="url(#{uid}-cheese{i})">{@render ball()}</g>
    <g clip-path="url(#{uid}-round{i})"><polygon points={q.poly} fill="none" stroke="#ad9877" stroke-width="2.1" stroke-opacity="var(--tear-edge,1)"/></g>
  </g>
{/snippet}

<!-- The enlarged front wall makes the rise of each successive layer visible. -->
<path d="M-119 29 L-114 42Q-113 48 -104 48H105Q114 48 116 40L120 29Z" fill="#71878c" stroke="#46585b"/>
<g transform="translate(-158 -111)">{@render tray()}</g>
{#each [0,1,2,3] as j (j)}
  {@const amount=part(ragu-j)}
  {@const y=layerY(j)}
  {#if amount>0}
    <g transform="translate(0 {y})">
      <clipPath id="{id}-pool{j}"><ellipse cx={-66+62*amount} rx={143*amount} ry={45*Math.sqrt(amount)}/></clipPath>
      <g clip-path={amount<1?`url(#${id}-pool${j})`:undefined}>
        <path d="M-97 15Q-99 22 -91 22H91Q99 22 98 15L99 20Q100 27 91 27H-91Q-100 27 -98 20Z" fill="#984730" stroke="#80402b" stroke-width="1"/>
        <path d={footprint} fill={red} stroke="#91402b" stroke-width="1.4"/>
        {#if pasta<2*j+2}
          {#each texture as v (v.i)}<g transform="translate({v.x} {v.y}) rotate({v.a})" stroke-width=".8">
            {#if v.i%5===1}<path d="m-3 -1 5 -2 2 3 -5 1Z" fill="#d88442" stroke="#b96438"/>
            {:else}<path d="M-4.7 .6q-.6 -2.6 2 -2.6q2 -2 4.1 -.6q2.6 -.4 3.2 1.5q1 2.3 -2.7 2q-3 2 -6.6 -.3Z" fill={v.i%4?'#965231':'#d9653e'} stroke="#89432c"/>{/if}
          </g>{/each}
        {/if}
        {#each [-79,-55,-28,-2,22,47,75] as x (x)}<path d="M{x} 24l3 -1 3 .6" stroke="#d47a49" stroke-width="1.6" fill="none"/>{/each}
      </g>
    </g>
  {/if}
  {#each [2*j,2*j+1] as i (i)}
    {#if pasta>=i+1}
      <g transform="translate(0 {noodleY(i)})"><clipPath id="{id}-pasta{i}"><path d={footprint}/></clipPath>
        <g clip-path="url(#{id}-pasta{i})"><g transform="translate({noodleX(i)} 0)">{@render noodle()}</g></g>
      </g>
    {/if}
  {/each}
{/each}
{#if cream>0}
  <g transform="translate(0 {topY})">
    <clipPath id="{id}-cream"><ellipse cx={-54+54*cream} rx={143*cream} ry={49*Math.sqrt(cream)}/></clipPath>
    <g clip-path={cream<1?`url(#${id}-cream)`:undefined}>
      <path d={footprint} fill={`hsl(${44-6*bake} 76% ${92-18*bake}%)`} stroke={bake>.5?'#bd8b52':'#d5c6a6'} stroke-width="1.3"/>
      <path d="M-76 -12q12 -4 26 -2t28 -2 M12 -8q21 4 41 0m-110 24q12 -6 22 -4t25 -2m26 5q20 3 39 -5" stroke={ivory} stroke-opacity={.95-.52*bake} stroke-width="2.6" fill="none"/>
    </g>
    {#each pieces as q (q.i)}
      {#if cheese>=q.i+1}<g transform="translate({q.x} {q.y}) rotate({q.i*27-39}) scale(.89 .68)">
        {#if bake<1}<g opacity={1-bake}>{@render tornCheese(id,q.i)}</g>{/if}
        {#if bake>0}<g opacity={bake} transform="scale({.8+.28*bake})"><path d="M-14 -2q-2 -7 6 -8q5 -5 11 -1q8 -1 10 5q6 4 -1 8q-8 7 -16 3q-10 2 -10 -7Z" fill="#fbe3a9" stroke="#d5ac6c" stroke-width="1.5"/><path d="M-7 -4q4 -4 8 -2m-2 8q4 1 7 -2" fill="none" stroke="#cd9051" stroke-width="2.5"/></g>{/if}
      </g>{/if}
    {/each}
    {#each parmesan as s (s.i)}
      {#if parm>=1 || parm>=.10+.85*((s.i%16)/16)+.025*Math.floor(s.i/16)}
        <g transform="translate({s.x} {s.y}) rotate({s.a}) scale(.89 .83)">
          {#if bake<1}<g opacity={1-bake}>{@render grated(s.i)}</g>{/if}
          {#if bake>0}<path opacity={bake} d="M-4 .2q1 -2 3 -1.7q4 -1.2 6 1.1q-2.5 2.1 -6 1.7Z" fill={s.i%3?'#dca35b':'#bd8146'} stroke="none"/>{/if}
        </g>
      {/if}
    {/each}
    {#if bubbling>0}
      {#each [-76,-39,8,51,86] as x,i (x)}
        {@const f=(time*6+i*.34)%1}
        <path d="M{x-3} {i%2?-21:20}q{1+3*f} {-4-5*f} {5+4*f} 0" fill="#d78348" stroke="#f8d69c" stroke-width="1.4" opacity={bubbling*(1-.64*f)}/>
      {/each}
    {/if}
  </g>
{/if}
