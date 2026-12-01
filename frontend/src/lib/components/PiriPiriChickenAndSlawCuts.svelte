<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { chilli } from './SpaghettiAllaPuttanescaFood.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { peeledGinger } from './KidneyBeanCurryFood.svelte';
  import { leaf } from './CabbageRollFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const foods=[
    {x:99,y:103,k:0},{x:99,y:124,k:0},{x:99,y:146,k:0},
    {x:172,y:110,k:1},{x:172,y:142,k:1},{x:249,y:126,k:2}
  ];
  const edges=[[-34,-15,0,14,30],[-21,-5,5,24],[-25,-8,8,26]];
  const strokes=foods.flatMap((f,i)=>[
    ...(f.k===0?[]:[{x:f.x,y:f.y,i,cross:1}]),
    ...edges[f.k].slice(1,-1).map(dx=>({x:f.x+dx,y:f.y,i,cross:0}))
  ]);
  const starts=foods.map((_,i)=>strokes.findIndex(s=>s.i===i));
  const leaves=[[98,102],[217,102],[98,144],[217,144]];
  const stripEdges=Array.from({length:9},(_,i)=>-17+i*4.25);
</script>

{#snippet blade(x:number,y:number,angle:number,opacity:number)}
  <g {opacity}><ChefKnife transform="translate({x} {y}) rotate({angle}) scale(.62) translate(48 22)"/></g>
{/snippet}

{@render board()}
{#if step===1}
  {@const time=strokes.length*part(p,.035,.94)}
  {#each foods as f,i (f)}
    {@const bounds=edges[f.k]}
    {@const n=bounds.length-2}
    {@const firstCross=f.k===0?0:1}
    {@const cross=firstCross?ease(time-starts[i],.51,.85):0}
    {@const local=Math.max(0,Math.min(n,time-starts[i]-firstCross))}
    {@const made=Math.min(n,Math.floor(local+.49))}
    <defs>
      <g id="{id}-food{i}">
        {#if f.k===0}<g transform="scale(1.24 1.24)">{@render chilli()}</g>
        {:else if f.k===1}<g transform="rotate(50) scale(.85)">{@render garlic()}</g>
        {:else}<g transform="scale(.65)">{@render peeledGinger()}</g>{/if}
      </g>
    </defs>
    <g transform="translate({f.x} {f.y})">
      {#each bounds.slice(0,-1) as left,j (left)}
        {#if j<=made}
          {@const right=j===made?bounds.at(-1)!:bounds[j+1]}
          {@const shift=-5.5*Math.min(n-j,Math.max(0,local-j-.51)/.4,Math.max(0,local-j-.51)+.57)}
          {@const freed=ease(local,Math.min(j,n-1)+.51,Math.min(j,n-1)+.85)}
          {#each (cross>0?[-1,1]:[0]) as row (row)}
            <clipPath id="{id}-piece{i}-{j}-{row}"><rect x={left} y={row===1?0:-32} width={right-left} height={row===0?64:32}/></clipPath>
            <g transform="translate({shift+(j===n?3*freed:0)} {row*2.7*cross+freed*(j%2?1.7:-1.7)})">
              <use href="#{id}-food{i}" clip-path="url(#{id}-piece{i}-{j}-{row})"/>
              {#if j>0 && f.k===0}<ellipse cx={left+.8} cy={j===1?-2:0} rx="1.7" ry={j===n?2.3:3.1} fill="#ec9368" stroke="#883f31" stroke-width=".8"/>{/if}
            </g>
          {/each}
        {/if}
      {/each}
    </g>
  {/each}
  {@const index=Math.min(strokes.length-1,Math.floor(time))}
  {@const f=time-index}
  {@const target=strokes[index]}
  {@const next=strokes[Math.min(strokes.length-1,index+1)]}
  {@const travel=ease(f,.79,1)}
  {@const cross=mix(target.cross,next.cross,travel)}
  {@const down=ease(f,.03,.50)-ease(f,.62,.86)}
  {@const depth=foods[target.i].k===0?8:17}
  {@render blade(mix(target.x,next.x,travel)-25*cross,mix(target.y,next.y,travel)-14+(14+depth*(1-cross))*down,mix(-105,-15,cross),1-ease(p,.926,.977))}
{:else if step===10}
  {@const stack=ease(p,.04,.22)}
  {@const cuts=stripEdges.length-2}
  {@const time=cuts*part(p,.25,.95)}
  {@const made=Math.min(cuts,Math.floor(time+.48))}
  <defs><g id="{id}-leaf" transform="scale(.65 .30)">{@render leaf(0)}</g></defs>
  {#each leaves as pos,row (pos)}
    {@const x=mix(pos[0],172+2*row,stack)}
    {@const y=mix(pos[1],131,stack)}
    {#each stripEdges.slice(0,-1) as top,j (top)}
      {#if j<=made}
        {@const released=ease(time,Math.min(j,cuts-1)+.52,Math.min(j,cuts-1)+.94)}
        {@const bottom=j===made?stripEdges.at(-1)!:stripEdges[j+1]}
        {@const mid=(top+bottom)/2}
        <clipPath id="{id}-leaf{row}-{j}"><rect x="-55" y={top} width="110" height={bottom-top}/></clipPath>
        <g transform="translate({mix(x,113+6*j+8*Math.cos(j+row*1.6),released)} {mix(y+mid,107+(11*j+17*row)%30,released)}) rotate({released*((17*j+29*row)%50-25)}) translate(0 {-mid})">
          <use href="#{id}-leaf" clip-path="url(#{id}-leaf{row}-{j})"/>
        </g>
      {/if}
    {/each}
  {/each}
  {@const index=Math.min(cuts-1,Math.floor(time))}
  {@const f=time-index}
  {@const draw=ease(f,.14,.52)-ease(f,.72,1)}
  {@const lower=ease(f,.02,.14)-ease(f,.58,.72)}
  {@render blade(mix(188,119,draw),131+stripEdges[index+1]-18*(1-lower)+4.25*ease(f,.72,1),-15,ease(p,.17,.25)-ease(p,.94,.98))}
{/if}
