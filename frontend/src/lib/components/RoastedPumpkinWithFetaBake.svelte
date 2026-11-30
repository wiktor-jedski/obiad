<svelte:options namespace="svg" />

<script module lang="ts">
  // Shared jagged edges divide the *same* browned block. Pulling it apart reveals
  // the pale interior without replacing it with a different pile of cheese.
  const mesh=Array.from({length:4},(_,r)=>Array.from({length:5},(_,c)=>[
    -39+c*19.5+(c>0&&c<4?(r*5+c*3)%7-3:0),
    -20+r*13+(r>0&&r<3?(c*3+r*5)%5-2:0)
  ]));
  const shards=Array.from({length:12},(_,i)=>{
    const r=Math.floor(i/4), c=i%4;
    const a=mesh[r][c],b=mesh[r][c+1],d=mesh[r+1][c],e=mesh[r+1][c+1];
    // Each shared seam has one small tooth; neighbours trace it in reverse.
    const h=(l:number[],r:number[])=>[(l[0]+r[0])/2,(l[1]+r[1])/2+1.6];
    const v=(u:number[],d:number[])=>[(u[0]+d[0])/2-1.6,(u[1]+d[1])/2];
    return {i,r,c,x:(a[0]+e[0])/2,y:(a[1]+e[1])/2,path:`M${[a,h(a,b),b,v(b,e),e,h(d,e),d,v(a,d)].map(pt=>pt.join(' ')).join(' L')}Z`};
  });
</script>

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon, board, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { tin } from './RadishPieFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { feta, seasoning, vegetable, sites, crumbs, tones } from './RoastedPumpkinWithFetaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cx=160,cy=124;
  const groups=[0,1];
  const herbs=$derived(step>14?1:step===14?part(p,.12,.87):0);
  const cheeseOil=$derived(step>15?1:step===15?part(p,.18,.65):0);
  const gold=$derived(step>16?1:step===16?ease(p,.35,.74):0);
  const rip=$derived(step>17?1:step===17?p:0);
  const fold=$derived(step>18?1:step===18?p:0);
  const toss=$derived(step>12?1:step===12?part(p,.35,.96):0);
  const sprinkling=$derived(step>11?4:step===11?part(p,.025,.97)*4:0);
  const ovenDoor=$derived(1-ease(p,.16,.29)+ease(p,.72,.84));
  const ovenOut=$derived(1-ease(p,.025,.155)+ease(p,.84,.965));
  function liftTime(s:typeof sites[number]) {return .07+s.kind*.24+.10*((s.i*13)%31)/30;}
  const boardDepth=$derived(.40+.24*ease(p,.015,.19));
  function tossTime(i:number,x:number){return part(toss, x<0 ? .015+(i%3)*.035 : .38+(i%3)*.04, x<0 ? .53+(i%3)*.035 : .9+(i%3)*.04);}
  function foldedTime(x:number){return x<0?ease(fold,.16,.42):ease(fold,.67,.93);}
  function servingGroup(s:typeof sites[number]) {
    if(s.i===3 || s.i===9 || s.i===10)return 0;
    if(s.i===15 || s.i===22 || s.i===29)return 1;
    return -1;
  }
  const scoops=[{x:33,y:-14,dx:195,dy:151},{x:-10,y:11,dx:231,dy:155}];
  const sourceX=105,sourceY=90,sourceScale=.8;
  function scoopPose(g:number){
    const s=scoops[g],t=part(p,.005+g*.47,.52+g*.46),fly=ease(t,.23,.74);
    return {t,fly,lift:Math.sin(fly*Math.PI),x:mix(sourceX+s.x*sourceScale,s.dx,fly),y:mix(sourceY+s.y*sourceScale,s.dy,fly)-41*Math.sin(fly*Math.PI)};
  }
</script>

{#snippet veg(s:typeof sites[number],dressed:number)}
  {@render vegetable(s.kind,gold)}
  {#each [0,1,2,3] as spice (spice)}
    {@const lane=(s.x+88)/178}
    {#if sprinkling-spice>.17+.62*lane}
      <g transform="translate({((s.i+spice*3)%7)-3} {-3+((s.i*3+spice)%4)}) scale(.79)">{@render seasoning(spice)}</g>
    {/if}
  {/each}
  {#if dressed>0}<path d="M-5 -3 q2 -2 5 -2" fill="none" stroke="#ffe2a0" stroke-width="1.7" opacity={dressed*.94} />{/if}
{/snippet}

{#snippet vegetables()}
  {#each sites as s (s.i)}
    {@const g=step===19?servingGroup(s):-1}
    {#if g<0 || scoopPose(g).t<.23}
      {@const start=step===10?liftTime(s):0}
      {@const slide=step===10?ease(p,start,start+.14):1}
      {@const fall=step===10?part(p,start+.14,start+.32):1}
      {@const tumble=tossTime(s.i,s.x)}
      {@const hop=Math.sin(tumble*Math.PI)}
      {@const soft=foldedTime(s.x)}
      {@const x=mix(s.x*.86,s.x,fall)+((s.i%3)-1)*5*tumble+(s.x<0?13:-13)*hop+((s.i%4)-1.5)*3*soft}
      {@const y=mix(73-cy+mix(-46+s.y*1.35,-4,slide)*boardDepth,s.y,fall*fall)-27*hop-9*Math.sin(soft*Math.PI)}
      {@const dressed=step>12?1:step===12?ease(p,.045+.17*(s.x+90)/180,.14+.17*(s.x+90)/180):0}
      <g transform="translate({x} {y}) rotate({s.a+38*tumble+52*hop+16*soft}) scale({mix(.78,1,fall)})">{@render veg(s,dressed)}</g>
    {/if}
  {/each}
{/snippet}

{#snippet shard(i:number)}
  {@const q=shards[i]}
  <g transform="translate({-q.x} {-q.y})">
    {#if rip>0}<g transform="translate(0 1.8)" opacity={ease(rip,.12,.34)}><path d={q.path} fill="#eee2bf" stroke="none" clip-path="url(#{id}-block-outline)" /></g>{/if}
    <use href="#{id}-block" clip-path="url(#{id}-fragment{i})" />
  </g>
{/snippet}

{#snippet cheese()}
  {#if step>=13 && step<17}
    {@const lower=step===13?ease(p,.09,.63):1}
    <g transform="translate({-36*(1-lower)} {-15-65*(1-lower)}) rotate({-9*(1-lower)})">
      {#if step===13}<g transform="translate({13+58*ease(p,.65,.95)} {11-36*ease(p,.65,.95)}) scale(.8)" opacity={1-ease(p,.77,.98)}>{@render spatula()}</g>{/if}
      <use href="#{id}-block" />
    </g>
  {:else if step>=17}
    {#each shards as q (q.i)}
      {@const g=q.i===2?0:q.i===9?1:-1}
      {#if step!==19 || g<0 || scoopPose(g).t<.23}
        {@const partX=(q.c<2?-6:6)*ease(rip,.16,.35)+(q.c%2?3:-3)*ease(rip,.42,.66)}
        {@const partY=(q.r-1)*5*ease(rip,.7,.92)}
        {@const turn=foldedTime(q.x)}
        <g transform="translate({mix(q.x+partX,crumbs[q.i][0],turn)} {mix(-15+q.y+partY,crumbs[q.i][1]-3,turn)-21*Math.sin(turn*Math.PI)}) rotate({partX*.6+turn*((q.i*29)%80-39)}) scale({1-.18*turn})">{@render shard(q.i)}</g>
      {/if}
    {/each}
  {/if}
{/snippet}

{#snippet dish()}
  {@render tin()}
  {@render vegetables()}
  {@render cheese()}
{/snippet}

{#snippet loading()}
  {@const leave=ease(p,.81,.99)}
  <g transform="translate(160 {73-22*leave}) scale(.79 {boardDepth}) translate(-160 -167)" opacity={1-leave}>{@render board()}</g>
{/snippet}

{#snippet spices(onFeta:boolean)}
  {@const clock=onFeta?part(p,.02,.97)*2:sprinkling}
  {@const phase=Math.min(onFeta?1:3,Math.floor(clock))}
  {@const t=clock-phase}
  {@const kind=onFeta?4+phase:phase}
  {@const sweep=part(t,.08,.75)}
  {@const x=onFeta?mix(137,181,sweep):mix(75,245,sweep)}
  {@const y=onFeta?53:61}
  <g opacity={1-ease(t,.83,.99)}>
    {#if kind<2}{@render shaker(x,kind===1,t)}
    {:else}
      <g transform="translate({x} {y-2}) rotate({-15+39*ease(t,.045,.27)}) scale(.76)">
        {@render spoon()}
        <path d="M-13 2 q4 -10 14 -9 q5 0 10 4 q-7 6 -23 5Z" fill={tones[kind]} stroke="none" opacity={1-ease(t,.1,.79)} />
      </g>
    {/if}
  </g>
  {#each Array(28) as _,i (i)}
    {@const at=.09+.65*i/27}
    {@const fall=part(t,at,at+.15)}
    {#if t>=at && fall<1}
      {@const dx=onFeta?mix(137,181,i/27):mix(75,245,i/27)}
      {@const hit=onFeta?100+(i%3)*2:104+(i*11)%34}
      <g transform="translate({dx+(i%3-1)*4*fall} {mix(y+3,hit,fall*fall)}) rotate({i*21})">{@render seasoning(kind)}</g>
    {/if}
  {/each}
{/snippet}

{#snippet oil(onFeta:boolean)}
  {@const t=onFeta?p:part(p,0,.36)}
  {@const across=part(t,.18,.64)}
  {@const x=mix(onFeta?135:79,onFeta?183:240,across)}
  {@const y=onFeta?101:114+6*Math.sin(across*2*Math.PI)}
  <g transform="translate({x-159} {y-120})">{@render oilBottle(.3*t)}</g>
{/snippet}

{#snippet turnVegetables()}
  {@const t=toss}
  {@const k=t<.51?0:1}
  {@const f=k?part(t,.51,.99):part(t,0,.51)}
  {@const down=ease(f,.06,.24)-ease(f,.63,.94)}
  {@const draw=ease(f,.18,.75)}
  {@const from=k?219:100}
  {@const x=from+(k?-43:43)*draw}
  {@const y=77+44*down-15*Math.sin(draw*Math.PI)}
  {#if p>=.35}
    <g opacity={ease(t,0,.06)-ease(t,.91,.99)}>
      <WoodenSpoon {x} {y} angle={(k?35:-35)+(k?-23:23)*draw} />
      <WoodenSpoon x={k?122:200} y={91+30*down} angle={k?-38:38} />
    </g>
  {/if}
{/snippet}

{#snippet foldCheese()}
  {@const left=ease(p,.16,.42)}
  {@const across=ease(p,.42,.56)}
  {@const right=ease(p,.67,.93)}
  {@const x=142-32*left+69*across+32*right}
  {@const y=75+40*ease(p,.02,.16)+8*left-20*Math.sin(Math.PI*left)-53*across+45*ease(p,.56,.67)+8*right-20*Math.sin(Math.PI*right)-46*ease(p,.93,1)}
  <g opacity={1-ease(p,.95,1)}>
    <WoodenSpoon {x} {y} angle={-17-25*left+60*across+25*right} />
  </g>
{/snippet}

{#snippet forks()}
  {@const t=3*part(p,.01,.95)}
  {@const k=Math.min(2,Math.floor(t))}
  {@const f=t-k}
  {@const down=ease(f,.025,.32)-ease(f,.72,.98)}
  {@const pull=ease(f,.31,.72)}
  {#each groups as side (side)}
    {@const sign=side?1:-1}
    <g transform="translate({160+sign*(k===0?6+11*pull:k===1?20+12*pull:18+4*pull)} {71+33*down+(k===2?sign*7*pull:0)}) rotate({sign*(23+12*pull)-24})" opacity={1-ease(p,.92,1)}>{@render fork()}</g>
  {/each}
{/snippet}

{#snippet serving()}
  <g transform="translate(215 158) scale(1.02 1.18)">{@render plate()}</g>
  <g transform="translate({sourceX} {sourceY}) scale({sourceScale})">{@render dish()}</g>
  {@render steam(98,66,p)}
  {#each groups as g (g)}
    {@const s=scoops[g]}
    {@const pose=scoopPose(g)}
    {#if pose.t>0 && pose.t<1}
      {@const approach=1-ease(pose.t,.02,.23)}
      {@const leave=ease(pose.t,.74,.98)}
      <g transform="translate({pose.x+18*approach+40*leave} {pose.y+3-26*approach-32*leave}) rotate({-14+30*leave}) scale(1.44 1.2)" opacity={1-leave}>{@render spoon()}</g>
    {/if}
    {#if pose.t>=.23}
      {@const size=mix(sourceScale,1,pose.fly)}
      {@const i=g===0?2:9}
      <g transform="translate({pose.x} {pose.y}) scale({size})">
        {#each sites as v (v.i)}
          {#if servingGroup(v)===g}
            {@const dx=v.x+((v.i%3)-1)*5+((v.i%4)-1.5)*3-s.x}
            <g transform="translate({dx*(1-.45*pose.lift)} {(v.y-s.y)*(1-.45*pose.lift)}) rotate({v.a+54})">{@render veg(v,1)}</g>
          {/if}
        {/each}
        <g transform="translate({crumbs[i][0]-s.x} {crumbs[i][1]-3-s.y}) rotate({(i*29)%80-39}) scale(.82)">{@render shard(i)}</g>
      </g>
    {/if}
  {/each}
  {#if p>.38}<g opacity={ease(p,.38,.48)}>{@render steam(211,132,p)}</g>{/if}
{/snippet}

<defs>
  <g id="{id}-block">{@render feta(gold,herbs,cheeseOil)}</g>
  <clipPath id="{id}-block-outline"><path d="M-37 -7 L-18 -18 36 -11 37 6 18 16 -36 9Z" /></clipPath>
  {#each shards as q (q.i)}<clipPath id="{id}-fragment{q.i}"><path d={q.path} /></clipPath>{/each}
</defs>
{#if step===16}
  <KitchenOven heat={1} door={ovenDoor} setting="180°C" timing="≈45 min">
    <g transform="translate(160 {mix(96,145,ovenOut)}) scale({mix(.61,.96,ovenOut)})">{@render dish()}</g>
  </KitchenOven>
  {#if p>.84}<g opacity={ease(p,.84,.97)}>{@render steam(157,111,p)}</g>{/if}
{:else if step===19}{@render serving()}
{:else}
  {#if step===10}{@render loading()}{/if}
  <g transform="translate({cx} {cy})">{@render dish()}</g>
  {#if step===11 || step===14}{@render spices(step===14)}{/if}
  {#if step===12 || step===15}{@render oil(step===15)}{/if}
  {#if step===12}{@render turnVegetables()}{:else if step===18}{@render foldCheese()}{/if}
  {#if step===17}{@render forks()}{/if}
{/if}
