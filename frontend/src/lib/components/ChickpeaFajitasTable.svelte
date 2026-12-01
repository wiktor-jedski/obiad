<svelte:options namespace="svg" />
<script lang="ts">
  import Griddle from './CurryKebabs.svelte';
  import PadThaiBite from './PadThaiBite.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate } from './PierogiFood.svelte';
  import { bowl, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { bread, chickpea, cream, guacamole, salsaBit } from './ChickpeaFajitasFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const four=[0,1,2,3];
  // Adjacent plates around the table, visited clockwise by the serving bowl.
  const plates=[[86,89],[234,89],[234,157],[86,157]];
  const portions=[[-20,-2],[-12,6],[-8,-7],[.5,2],[9,-4],[17,4],[25,-1],[-1,10]];
  const salsa=[[6,7],[20,-2],[-10,1],[-18,-9],[-6,-1],[18,6],[9,-7]];
  const herbs=[[-13,-5],[6,1],[19,-2],[-5,7]];
  const gaps=[0,.24,.50,.74,.925];
</script>

{#snippet griddle()}
  {@const t=4*part(p,.035,.965)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  <g transform="translate(13 17) scale(.93)"><Griddle step={5} progress={1}/></g>
  {#each [55,253] as x (x)}<g transform="translate({x} 61) scale(.71 .84)">{@render plate()}</g>{/each}
  <!-- Draw remaining stock bottom first (the piece currently lifted is n=k). -->
  {#each [3,2,1,0] as n (n)}
    {#if n>k}<g transform="translate(55 {53-(3-n)*2.8}) scale(.66 .65)">{@render bread(n,0)}</g>{/if}
  {/each}
  {#each four as n (n)}
    <!-- Each tortilla moves from the ungriddled stack to the pan, then to the hot stack. -->
    {@const phase=part(t-n)}
    {@const put=ease(phase,.07,.27)}
    {@const first=ease(phase,.39,.59)}
    {@const clear=ease(phase,.70,.87)}
    {@const second=ease(phase,.71,.85)}
    {@const h=Math.cos(first*Math.PI)*Math.cos(second*Math.PI)}
    {@const x=mix(mix(55,149,put),253,clear)}
    {@const y=mix(mix(53-(3-n)*2.8,124,put),53-n*2.8,clear)-23*(Math.sin(Math.PI*put)+Math.sin(Math.PI*first)+Math.sin(Math.PI*clear))}
    {@const size=mix(.66,1.22,put)-.56*clear}
    {@const height=(.65+.25*put-.25*clear)*h}
    {#if n===k && t<4 || phase>0}
      <g transform="translate({x} {y}) scale({size} {height})">{@render bread(n,first>.5?1:0)}</g>
    {/if}
    {#if n===k && t<4}
      {@const grab=ease(f,0,.07)-ease(f,.28,.34)+ease(f,.35,.39)-ease(f,.60,.65)+ease(f,.65,.70)-ease(f,.87,.90)}
      {@const back=ease(f,.90,1)}
      {@const jawX=x+31*size+2*(1-grab)}
      {@const jawY=y-22*height-6*(1-grab)}
      {@const toolX=n<3?mix(jawX,55+31*.66+2,back):jawX}
      {@const toolY=n<3?mix(jawY,53-(2-n)*2.8-22*.65-6,back)-4*Math.sin(Math.PI*back):jawY-8*back}
      <g transform="translate({toolX} {toolY}) rotate({31-14*put+14*clear}) scale(.59)" opacity={n===3?1-back:1}>{@render tongs(1-grab)}</g>
    {/if}
  {/each}
{/snippet}
{#snippet smear(amount:number)}
  {#if amount>0}
    <g transform="translate({-21*(1-amount)} 2) scale({.18+.82*amount} {.27+.73*amount})" opacity={ease(amount,0,.065)}>
      <path d="M-34 -2 Q-32 -9 -18 -11 Q-6 -15 5 -10 Q20 -12 29 -6 Q36 -1 30 5 Q23 10 10 9 Q-1 13 -15 9 Q-31 10 -34 4Z" fill="#e7a282" stroke="#c78268" stroke-width="1.25"/>
      <path d="M-26 -1 Q-14 -7 1 -6 M-4 5 Q10 7 22 2" fill="none" stroke="#f7c7a6" stroke-width="2.4"/>
    </g>
  {/if}
{/snippet}
{#snippet spread()}
  {@const t=4*part(p,.025,.965)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {#each plates as xy,i (xy)}
    <g transform="translate({xy[0]} {xy[1]+3}) scale(.99 1.37)">{@render plate()}</g>
    <g transform="translate({xy[0]} {xy[1]}) scale(.90 .82)">{@render bread(i,1)}{@render smear(ease(t-i,.38,.77))}</g>
  {/each}
  <g transform="translate(159 39) scale(.47 .51)">{@render bowl()}{@render cream(1)}</g>
  {#if t<4}
    {@const flight=ease(f,.075,.38)}
    {@const stroke=ease(f,.38,.77)}
    {@const back=ease(f,.78,1)}
    {@const x=mix(mix(159,plates[k][0]-16,flight)+35*stroke,159,back)}
    {@const y=mix(mix(37,plates[k][1]+2,flight)+3*Math.sin(stroke*Math.PI*2),37,back)-20*(Math.sin(Math.PI*flight)+Math.sin(Math.PI*back))}
    <g transform="translate({x} {y}) rotate({8-23*stroke}) scale(.68)">{@render spoon()}
      <ellipse cx="-2" cy="-2" rx={10*(1-stroke)} ry={4.6*(1-stroke)} transform="rotate(-15)" fill="#e9a485" stroke="#c78269" stroke-width="1"/>
    </g>
  {/if}
{/snippet}
{#snippet bite(kind:number,i:number)}
  {#if kind===0}<g transform="scale(1.13)">{@render chickpea(1,1,1)}</g>
  {:else if kind===1}<g transform="scale(.56 .62)">{@render guacamole()}</g>
  {:else if kind===2}<g transform="scale(.73)">{@render salsaBit(i)}</g>
  {:else}<g transform="scale(.58) rotate({i*38})"><PadThaiBite kind="coriander"/></g>{/if}
{/snippet}
{#snippet serve()}
  {@const kind=p<gaps[1]?0:p<gaps[2]?1:p<gaps[3]?2:3}
  {@const t=4*part(p,gaps[kind],gaps[kind+1])}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@const next=Math.min(3,k+1)}
  {@const move=ease(f,.69,1)}
  {@const bx=mix(plates[k][0],plates[next][0],move)-24}
  {@const by=mix(plates[k][1],plates[next][1],move)-37-7*Math.sin(Math.PI*move)}
  {@const lime=ease(p,.923,.99)}
  <g transform="translate({159-60*ease(p,.005,.14)} 38) scale(.47 .51)">{@render bowl()}{@render cream(1)}</g>
  {#if lime>0}
    <g transform="translate({mix(369,211,lime)} 40)">
      <g transform="scale(.67 .78)">{@render plate()}</g>
      {#each four as n (n)}<g transform="translate({(n-1.5)*15} {n%2?2:-4}) rotate({-42+n*22}) scale(.73)"><PadThaiBite kind="lime"/></g>{/each}
    </g>
  {/if}
  {#each plates as xy,n (xy)}
    <g transform="translate({xy[0]} {xy[1]+3}) scale(.99 1.37)">{@render plate()}</g>
    <g transform="translate({xy[0]} {xy[1]}) scale(.90 .82)">{@render bread(n,1)}{@render smear(1)}</g>
    {#each four as j (j)}
      {@const sites=j===0?portions:j===1?[[-12,-1],[11,1]]:j===2?salsa:herbs}
      {@const pours=4*part(p,gaps[j],gaps[j+1])-n}
      {#each sites as pos,i (pos)}
        {@const at=.1+i*.019}
        {@const land=part(pours,at,at+.32)}
        {#if land>0}
          <g transform="translate({mix(xy[0]-7,xy[0]+pos[0]*(n%2?-1:1),land)} {mix(xy[1]-30,xy[1]+pos[1],land*land)}) rotate({(i%3-1)*11*land})">{@render bite(j,i)}</g>
        {/if}
      {/each}
    {/each}
  {/each}
  {#if p<gaps[4]}
    {@const tilt=ease(f,.01,.17)-ease(f,.50,.73)}
    {@const fade=ease(t,0,.09)-ease(t,3.65,4)}
    <g transform="translate({bx} {by}) rotate({21*tilt}) scale(.36 .42)" opacity={fade}>
      {@render bowl()}
      {#each portions as pos,i (pos)}
        {#if i>=Math.floor(t*1.72)}<g transform="translate({(pos[0]-2)*2} {pos[1]*.83-4}) scale({kind===1?.99:1.75})">{@render bite(kind,i)}</g>{/if}
      {/each}
    </g>
    {#if kind===1 || kind===2}<g transform="translate({bx+12+4*tilt} {by-3+7*tilt}) rotate({-14-17*tilt}) scale(.45)" opacity={fade}>{@render spoon()}</g>{/if}
  {/if}
{/snippet}

{#if step===17}{@render griddle()}{:else if step===18}{@render spread()}{:else if step===19}{@render serve()}{/if}
