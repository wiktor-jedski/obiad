<svelte:options namespace="svg" />
<script module lang="ts">
  import { broth, crown, smoothSurface } from './BroccoliCreamSoupFood.svelte';
  import { onionBit } from './CarbonadaCriollaFood.svelte';
  import { veg } from './SnertDutchSplitPeaSoupFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { ease, mix } from './ZucchiniKitchen.svelte';
  export { broth, ingredient, vegetables, stockSurface, pureeSurface, stilton, cheeseBed };
  export const creamy='#b2c47d';
  export const positions=sites(39).map(s=>{
    const kind=s.i%3===0 || s.i===1?'onion':s.i%6===1?'crown':s.i%6===2?'stalk':s.i%6===4?(s.i%12===4?'potato':'leek'):(s.i%12===5?'celery':'potato');
    const group=kind==='onion'?0:kind==='stalk'?2:kind==='crown'?3:1;
    return {...s,kind,group};
  });
  const groups=[0,1,2,3].map(g=>positions.filter(s=>s.group===g));
  const foods=groups.flatMap((group,g)=>{
    const plate=sites(group.length);
    return group.map((s,i)=>({...s,order:i/(group.length-1),plate:plate[i],g}));
  }).sort((a,b)=>a.y-b.y);
  export const cheese=sites(15);
  export const cheesesLeft=(i:number)=>i===1 || i===5 || i===11 || i===13;
</script>

{#snippet ingredient(kind:string,soft:number,floretCook:number)}
  {#if kind==='onion'}<g transform="scale({.76-.12*soft} {.68-.14*soft})">{@render onionBit(soft)}</g>
  {:else if kind==='crown'}<g transform="scale(.60 .57)">{@render crown(floretCook)}</g>
  {:else if kind==='stalk'}
    <g transform="scale(1 {1-.08*soft})">
      <path d="M-6 -5q5 1 11 -1q5 5 1 12l-12 -1Z" fill="#91b467" stroke="#57794a" stroke-width="1.1"/>
      <path d="m-2 -2 6 -.7m-6 6 6 -.4" fill="none" stroke="#b8cd86" stroke-width="1.3"/>
      <ellipse cx="-5.5" rx="2.6" ry="5.1" fill="#d5e0ab" stroke="#8ca96b" stroke-width="1.1"/>
    </g>
  {:else}<g transform="scale({kind==='potato'?.63:.60} {.60-.10*soft})">{@render veg(kind==='celery'?0:kind==='leek'?4:2)}</g>{/if}
{/snippet}

<!-- Each feed is a tipped plate; its final landing sites persist in the next scene. -->
{#snippet vegetables(feeds:readonly number[],wilt:number,soft:number,floretCook:number,turn=0,simmer=0,time=0,remaining=1,forkLift=0)}
  {#each foods as s (s.i)}
    {@const phase=feeds[s.g]}
    {#if phase>=0 && s.i+.28<remaining*positions.length}
      {@const x=160+50*(s.x*Math.cos(turn)-s.y*Math.sin(turn))+simmer*Math.sin(time*16+s.i)}
      {@const y=113+9*(s.y*Math.cos(turn)+s.x*Math.sin(turn))+simmer*.8*Math.cos(time*16+s.i)-(s.i===11?forkLift:0)}
      {@const lipX=s.g===2?156:148}
      {@const at=phase===1?`translate(${x} ${y})`:feedPose(phase,lipX,75,45,s.plate.x,s.plate.y,s.order,x,y)}
      <g transform="{at} rotate({s.angle*.65+turn*18})"><g transform="scale(1 {1-.12*soft})">
        {@render ingredient(s.kind,s.g===0?wilt:soft,floretCook)}
      </g></g>
    {/if}
  {/each}
{/snippet}

{#snippet stockSurface(level:number)}
  {#if level>0}
    {@const r=Math.sqrt(level)}
    <ellipse cx="160" cy={112+3*(1-r)} rx={60*r} ry={14.9*r} fill={broth} stroke="none"/>
    <path d="M111 111q6 -4 15 -4m49 15q12 -.8 18 -4" fill="none" stroke="#eedc9b" stroke-width="1.7" opacity={ease(level,.65,.96)}/>
  {/if}
{/snippet}

<!-- All puree surfaces are drawn about their vessel's opening, not its base. -->
{#snippet pureeSurface(id:string,level:number,melted=0)}
  <clipPath id="{id}-level"><ellipse rx="60" ry="14.9"/></clipPath>
  {#if level>0}<g clip-path="url(#{id}-level)"><g transform="translate(0 {29.8*(1-level)})">
    {@render smoothSurface(0)}
    {#if melted>0}<ellipse rx="60" ry="14.9" fill={creamy} opacity={.88*melted} stroke="none"/>
      <path d="M-48 -1q9 -5 22 -6m43 16q17 -.5 27 -6" stroke="#e1e9b9" opacity={melted} stroke-width="1.8" fill="none"/>
    {/if}
  </g></g>{/if}
{/snippet}

{#snippet stilton(i:number)}
  <g transform="rotate({i%3*54})"><path d="M-6 0l1 -4 3 .3 2 -2 4 2 .3 3 2 2 -2 3 -3 -.8 -2 1.7 -3 -1.6Z" fill="#f2e4b7" stroke="#b0a58a" stroke-width="1.05"/>
    <path d="m-4 -1 2.4 .3 1.3 2.2 1.7 -.5 .8 1.7 M.4 -4 l.8 1.8 1.6 -.1 1.1 1.4" stroke="#718d87" stroke-width="1.35" fill="none"/>
  </g>
{/snippet}

{#snippet cheeseBed(feed:number,melt:number,turn=0)}
  {#each cheese as s (s.i)}
    {@const size=mix(.82,cheesesLeft(s.i)?.52:0,melt)}
    {#if size>0}
      {@const x=160+48*(s.x*Math.cos(turn)-s.y*Math.sin(turn))}
      {@const y=112+9.1*(s.y*Math.cos(turn)+s.x*Math.sin(turn))}
      <g transform="{feedPose(feed,151,75,43,s.x,s.y,s.i/14,x,y)} rotate({s.angle+turn*14}) scale({size})">{@render stilton(s.i)}</g>
    {/if}
  {/each}
{/snippet}
