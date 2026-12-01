<svelte:options namespace="svg" />

<script lang="ts">
  import { bowl, spoon, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { platter, dressing, leaf, greens, potatoHalf, topping, metalTray, spear, tomatoHalf, roll, spears, tomatoes, rolls } from './WarmRoastAsparagusSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const platedSpears=[[193,109,14],[206,118,10],[199,125,6],[207,132,2],[199,140,-5],[203,148,-10]];
  const platedTomatoes=[[-72,-17],[-12,-22],[61,-14],[-81,7],[-18,4],[52,12],[88,3],[15,26]];
  const platedRolls=[[-43,-19],[19,-24],[82,-12],[-91,-5],[-51,-3],[-13,-11],[41,-5],[-63,15],[-34,21],[14,12],[77,16],[47,25],[1,-1],[105,1]];
  function leafGroup(x:number){return Math.min(3,Math.max(0,Math.floor((x+1)*2)));}
  const prep=$derived(ease(p,.025,.21));
  const clock=$derived(part(p,.20,.935)*4);
  const out=$derived(ease(p,.91,.995));
  const bx=$derived(138-51*prep-190*out);
  const by=$derived(121-71*prep-50*out);
  const s=$derived(1-.43*prep);
  const packX=(k:number)=>((k+.5)/2-1);
  const srcX=(x:number)=>213+(x-160)*.55;
  const srcY=(y:number)=>46+(y-115)*.44;
  function spoonPieces(isTomato:boolean, sites:number[][], places:number[][]) {
    const destinations=places.toSorted((a,b)=>a[0]-b[0]);
    return sites.toSorted((a,b)=>a[0]-b[0]).map(([x,y],i)=>({
      isTomato, x:srcX(x), y:srcY(y), endX:160+destinations[i][0], endY:131+destinations[i][1]
    }));
  }
  const pieces=[...spoonPieces(true,tomatoes,platedTomatoes),...spoonPieces(false,rolls,platedRolls)].sort((a,b)=>a.x-b.x);
  const spoonfuls=Array.from({length:4},(_,i)=>{
    const items=pieces.slice(Math.round(i*pieces.length/4),Math.round((i+1)*pieces.length/4));
    const mean=(key:'x'|'y'|'endX'|'endY')=>items.reduce((sum,item)=>sum+item[key],0)/items.length;
    return {i,items,x:mean('x'),y:mean('y'),endX:mean('endX'),endY:mean('endY')};
  });
</script>

{#snippet jaws(x:number,y:number,f:number,size:number)}
  {@const reach=ease(f,.01,.16)-ease(f,.81,.98)}
  {#if reach>0}<g transform="translate({x} {y-24*(1-reach)}) scale({size})" opacity={Math.min(1,reach*3)}>{@render tongs(1-reach)}</g>{/if}
{/snippet}
{#snippet bed()}
  {#each greens as g (g.i)}<g transform="translate({160+g.x*110} {130+g.y*31}) rotate({g.angle+180}) scale(.72)">{@render leaf(1)}</g>{/each}
{/snippet}

{#if step===15}
  {@const plateX=340*(1-prep)}
  <g transform="translate({plateX} 0)">{@render platter()}</g>
  <g transform="translate({281+95*prep} {97-9*prep}) scale(.44 .56)">{@render bowl()}{@render dressing(1)}</g>
  <g transform="translate({bx} {by}) scale({s*1.24} {s*1.1})">{@render bowl()}<g opacity={1-ease(clock,0,1.3)}>{@render dressing(.5)}</g></g>
  {#each greens as g (g.i)}
    {@const k=leafGroup(g.x)}
    {@const f=part(clock-k)}
    {@const travel=ease(f,.16,.76)}
    {@const pinch=ease(f,.06,.24)-ease(f,.71,.96)}
    {@const xx=mix(g.x,packX(k),pinch*.84)}
    {@const yy=g.y*(1-.83*pinch)}
    <g transform="translate({mix(bx+xx*72*s,160+g.x*110+(packX(k)-g.x)*83*pinch,travel)} {mix(by+yy*15*s-2*s,130+yy*31,travel)-28*Math.sin(travel*Math.PI)}) rotate({g.angle+180+21*Math.sin(travel*Math.PI)}) scale({mix(.65*s,.72,travel)})">{@render leaf(1)}</g>
  {/each}
  {#each [0,1,2,3] as k (k)}
    {@const f=part(clock-k)}
    {@const travel=ease(f,.16,.76)}
    {@render jaws(mix(bx+packX(k)*72*s,160+packX(k)*110,travel),mix(by-2*s,130,travel)-28*Math.sin(travel*Math.PI),f,.72)}
  {/each}
{:else if step===19}
  {@const finish=ease(p,.92,.995)}
  {@const tilt=ease(p,.035,.15)-ease(p,.34,.45)}
  {@const bowlOut=ease(p,.36,.48)}
  {@const trayOut=ease(p,.945,.995)}
  {@const angle=27*tilt*Math.PI/180}
  <g transform="translate(160 {131-21*finish}) scale({1+.085*finish}) translate(-160 -131)">
    {@render platter()}{@render bed()}
    <g transform="translate({110-169*bowlOut} {56-16*bowlOut}) rotate({27*tilt}) scale(.72 .64) translate(-71 0)">{@render bowl()}</g>
    <g transform="translate({213+242*trayOut} {46-20*trayOut}) scale(.55 .44) translate(-160 -115)">{@render metalTray()}</g>
    {#each topping as h (h.i)}
      {@const at=.105+h.i*.0053}
      {@const slide=ease(p,at-.075,at)}
      {@const fly=part(p,at,at+.115)}
      {@const xx=(-51+h.x*38)*(1-slide)}
      {@const yy=(h.y*8-2)*(1-slide)}
      {@const sourceX=110-169*bowlOut+xx*Math.cos(angle)-yy*Math.sin(angle)}
      {@const sourceY=56-16*bowlOut+xx*Math.sin(angle)+yy*Math.cos(angle)}
      <g transform="translate({mix(sourceX,160+h.x*107,fly)} {mix(sourceY,131+h.y*35,fly*fly)}) rotate({h.a+tilt*27*(1-fly)}) scale({mix(.27,.44,fly)})">{@render potatoHalf(1)}</g>
    {/each}
    {#each spears as v,i (v)}
      {@const f=part(part(p,.25,.555)*3-Math.floor(i/2))}
      {@const fly=ease(f,.13,.84)}
      {@const dest=platedSpears[i]}
      {@const x=mix(srcX(v[0]),dest[0],fly)}
      {@const y=mix(srcY(v[1]),dest[1],fly)-18*Math.sin(fly*Math.PI)}
      {@const a=mix(v[2],dest[2],fly)}
      {@const size=mix(.345,.79,fly)}
      <g transform="translate({x} {y}) rotate({a}) scale({size})">{@render spear(1,1,1)}</g>
      {#if i%2===0}
        {@const next=spears[i+1]}
        {@const nextDest=platedSpears[i+1]}
        {@const gripX=x+mix(srcX(next[0])-srcX(v[0]),nextDest[0]-dest[0],fly)/2}
        {@const gripY=y+mix(srcY(next[1])-srcY(v[1]),nextDest[1]-dest[1],fly)/2}
        {@render jaws(gripX-size*50*Math.cos(a*Math.PI/180),gripY-size*50*Math.sin(a*Math.PI/180),f,.62)}
      {/if}
    {/each}
    {#each spoonfuls as portion (portion.i)}
      {@const f=part(part(p,.555,.945)*spoonfuls.length-portion.i)}
      {@const load=ease(f,.04,.24)}
      {@const carry=ease(f,.24,.68)}
      {@const unload=ease(f,.69,.92)}
      {@const x=mix(portion.x,portion.endX,carry)}
      {@const y=mix(portion.y,portion.endY,carry)-17*Math.sin(Math.PI*carry)}
      {#if f>0 && f<1}
        <g transform="translate({x+18*(1-load)+10*unload} {y+3+5*unload}) scale(-1.35 1.16) rotate({35+22*unload})" opacity={ease(f,0,.10)-ease(f,.88,1)}>{@render spoon()}</g>
      {/if}
      {#each portion.items as item,j (item)}
        {@const dx=(j%3-1)*10}
        {@const dy=(Math.floor(j/3)-.5)*7}
        {@const px=x+mix(mix(item.x-portion.x,dx,load),item.endX-portion.endX,unload)}
        {@const py=y+mix(mix(item.y-portion.y,dy,load),item.endY-portion.endY,unload)}
        <g transform="translate({px} {py}) rotate({(j%3-1)*9}) scale({item.isTomato?mix(.46,.69,carry):mix(.38,.60,carry)})">
          {#if item.isTomato}{@render tomatoHalf(1,1,1)}{:else}{@render roll(1,1)}{/if}
        </g>
      {/each}
    {/each}
    <g opacity={ease(p,.81,.97)*.55}>{@render steam(141,95,p)}{@render steam(204,93,p+.2)}</g>
  </g>
{/if}
