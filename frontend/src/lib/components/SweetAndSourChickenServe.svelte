<svelte:options namespace="svg" />
<script lang="ts">
  import { wok } from './KitchenWok.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { riceBed } from './CabbageRollFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { meat, chicken, peppers, pepper, fruit, pineapple, surface, redSauce } from './SweetAndSourChickenFood.svelte';
  let {progress:p}:{progress:number}=$props();
  type Food='meat'|'pepper'|'fruit';
  const groups={meat,pepper:peppers,fruit};
  const foods:Food[]=['pepper','fruit','meat'];
  // A ladleful takes only the pieces beneath it, leaving the remainder in the wok.
  const loads:{kind:Food;i:number;batch:number;x:number;y:number}[]=[
    {kind:'pepper',i:0,batch:0,x:163,y:130},{kind:'fruit',i:0,batch:0,x:182,y:132},
    {kind:'meat',i:0,batch:0,x:164,y:141},{kind:'meat',i:5,batch:0,x:186,y:144},
    {kind:'pepper',i:2,batch:1,x:193,y:127},{kind:'pepper',i:6,batch:1,x:209,y:137},
    {kind:'fruit',i:1,batch:1,x:200,y:149},{kind:'meat',i:2,batch:1,x:197,y:137},
    {kind:'pepper',i:4,batch:2,x:228,y:132},{kind:'pepper',i:9,batch:2,x:212,y:151},
    {kind:'fruit',i:5,batch:2,x:230,y:146},{kind:'meat',i:3,batch:2,x:215,y:129},{kind:'meat',i:8,batch:2,x:218,y:143}
  ];
  const left=[-49,-5,44],dropX=[177,200,218],dropY=[139,144,141];
  const portions=loads.map((b,j)=>({...b,source:groups[b.kind][b.i],ox:(j%3-1)*7,oy:(j%2-1)*4}));
  const unserved=foods.flatMap(kind=>groups[kind].filter(s=>!loads.some(b=>b.kind===kind&&b.i===s.i)).map(s=>({kind,...s,key:kind+s.i}))).sort((a,b)=>a.y-b.y);
  const time=$derived(3*part(p,.035,.905));
  const batch=$derived(Math.min(2,Math.floor(time)));
  const f=$derived(time-batch);
  const arrive=$derived(ease(f,.17,.56));
  const reset=$derived(ease(f,.78,1));
  const focus=$derived(ease(p,.88,1));
  const wx=$derived(84-174*focus);
  const wy=62,ws=.61;
  const sx=(b:number)=>wx+ws*left[b];
  const ladleX=$derived(mix(mix(sx(batch),dropX[batch]-10,arrive),sx(Math.min(2,batch+1)),reset));
  const ladleY=$derived(mix(mix(wy-18*(1-ease(f,0,.13)),dropY[batch]-23,arrive)-30*Math.sin(arrive*Math.PI),wy-18,reset)-23*Math.sin(reset*Math.PI));
  const tilt=$derived(44*(ease(f,.55,.69)-ease(f,.77,.89)));
</script>

{#snippet bite(kind:Food,i:number)}
  {#if kind==='meat'}{@render chicken(i,0,1,1,1)}{:else if kind==='pepper'}{@render pepper(i,1)}{:else}{@render pineapple(i)}{/if}
{/snippet}

<g transform="translate(164 {141-18*focus}) scale({1+.065*focus}) translate(-164 -141)">
  <g transform="translate({wx} {wy}) scale({ws})">
    {@render wok(.35)}{@render surface(1-.10*ease(p,.14,.88),.35,p)}
    {#each unserved as s (s.key)}<g transform="translate({s.x} {s.y}) rotate({s.angle}) scale(.83)">{@render bite(s.kind,s.i)}</g>{/each}
  </g>
  <g transform="translate(163 144) scale(1.95 1.64)">{@render plate()}</g>
  <g transform="translate(117 141)">
    <path d="M-48 2 Q-50 -5 -41 -10 Q-34 -21 -25 -20 Q-17 -27 -7 -23 Q3 -29 14 -23 Q27 -24 34 -16 Q45 -13 46 -5 Q54 4 41 10 Q22 17 -4 15 Q-34 16 -45 8Z" fill="#f2e6c6" stroke="#b6a681" stroke-width="1.5"/>
    <g transform="translate(0 -5) scale(.83 1.18)">{@render riceBed(1)}</g>
  </g>
  {#each dropX as x,b (x)}
    {@const wet=ease(time,b+.65,b+.81)}
    {#if wet>0}<g transform="translate({x} {dropY[b]}) scale({wet})"><path d="M-31 -1 Q-30 -8 -17 -9 Q-3 -16 9 -10 Q26 -10 32 -2 Q37 4 25 8 Q15 15 -1 12 Q-20 14 -27 8 Q-35 5 -31 -1Z" fill={redSauce} stroke="none"/><path d="M13 8 q8 -.5 13 -4" fill="none" stroke="#e39760" stroke-width="1.5"/></g>{/if}
  {/each}
  {#if focus<1}
    {@const full=ease(f,.12,.19)-ease(f,.61,.77)}
    <g transform="translate({ladleX} {ladleY}) rotate({tilt}) scale(1.13) translate(11 1)" opacity={1-focus}><KitchenLadle {full} liquid={redSauce}/></g>
    {@const head=part(f,.59,.65)}
    {@const tail=part(f,.71,.77)}
    {#if head>tail}
      {@const lx=ladleX+14*Math.cos(tilt*Math.PI/180)}
      {@const ly=ladleY+14*Math.sin(tilt*Math.PI/180)}
      <path d="M{mix(lx,dropX[batch],tail)} {mix(ly,dropY[batch],tail)} L{mix(lx,dropX[batch],head)} {mix(ly,dropY[batch],head)}" stroke={redSauce} fill="none" stroke-width="5"/>
    {/if}
  {/if}
  {#each portions as b (b)}
    {@const t=part(time,b.batch,b.batch+1)}
    {@const scoop=ease(t,.08,.17)}
    {@const across=ease(t,.17,.56)}
    {@const fall=part(t,.63+.012*(b.i%4),.75+.012*(b.i%4))}
    {@const lx=mix(mix(wx+ws*b.source.x,sx(b.batch)+b.ox,scoop),dropX[b.batch]-10+b.ox,across)}
    {@const ly=mix(mix(wy+ws*b.source.y,wy+b.oy,scoop),dropY[b.batch]-23+b.oy,across)-30*Math.sin(across*Math.PI)}
    <g transform="translate({mix(lx,b.x,fall)} {mix(ly,b.y,fall*fall)}) rotate({b.source.angle+22*fall}) scale({.51+.19*across+.30*fall})">{@render bite(b.kind,b.i)}</g>
  {/each}
  <g opacity={.55+.25*focus}>{@render steam(120,116,p)}</g>
  {#if time>.65}<g opacity={.62*ease(time,.65,1.8)}>{@render steam(195,120,p)}</g>{/if}
</g>
