<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import Skillet from './Skillet.svelte';
  import { spoon,bowl,part,ease,mix } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { bay,stream } from './OssobucoFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { casserole,sauce,stew,morsel,crushed } from './BeefBourguignonFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const bowls=[87,220];
  const sourceX=74,sourceY=74,panX=223,panY=74;
  const groups=[0,5,9,14,18];
  const mashSites=[[-27,-8],[0,-9],[25,-7],[-25,8],[4,9],[29,7]];
  const arrangement=[[-32,-3],[-13,-6],[5,-7],[25,-5],[36,1],[-32,4],[-14,5],[8,5],[29,6]];
  const plateY=138;
  const clock=$derived(4*part(p,.015,.61));
  const k=$derived(Math.min(3,Math.floor(clock)));
  const f=$derived(clock-k);
  const dish=$derived(Math.floor(k/2));
  const fill=$derived(ease(f,.11,.24));
  const carry=$derived(ease(f,.25,.68));
  const pour=$derived(ease(f,.69,.86));
  const back=$derived(ease(f,.87,1));
  const sx=$derived(mix(sourceX,bowls[dish],carry));
  const sy=$derived(mix(sourceY,plateY-17,carry)-32*Math.sin(carry*Math.PI));
  const mclock=$derived(2*part(p,.615,.88));
  const m=$derived(Math.min(1,Math.floor(mclock)));
  const mf=$derived(mclock-m);
  const scoop=$derived(ease(mf,.08,.23));
  const transfer=$derived(ease(mf,.24,.68));
  const top=$derived(ease(mf,.69,.85));
  const returnSpoon=$derived(ease(mf,.86,1));
  const mx=$derived(mix(panX,bowls[m],transfer));
  const my=$derived(mix(panY,plateY-22,transfer)-30*Math.sin(transfer*Math.PI));
  const garnish=$derived(ease(p,.905,.967));
</script>

<g transform="translate({sourceX} {sourceY}) scale(.47) translate(-160 -93)">{@render casserole(-1,'#674533')}<g transform="translate(160 93)">{@render sauce(.93-.70*(k+fill)/4,.94)}</g></g>
<g transform="translate({panX} {panY}) scale(.45) translate(-146 -120)"><Skillet/></g>
<g transform="translate(283 95) scale(.38 .43)">{@render plate()}</g>
{#each bowls as bx,j (bx)}
  {@const volume=(ease(clock,j*2+.69,j*2+.86)+ease(clock,j*2+1.69,j*2+1.86))/2}
  <g transform="translate({bx} {plateY}) scale(.88 .92)">{@render bowl()}
    {#if volume>0}<g transform="scale({Math.sqrt(volume)})"><ellipse rx="63" ry="13.4" fill="#713f30" stroke="#9b6450" stroke-width="1"/><path d="M-48 -3q10 -4 21 -4m39 15q13 .2 21 -3" fill="none" stroke="#b97e58" stroke-width="1.6"/></g>{/if}
  </g>
{/each}
{#if p<.622}
  {@render stream(sx+7,sy+4,bowls[dish],plateY,'#87503b',5.7,ease(f,.675,.72)-ease(f,.83,.872))}
  <g transform="translate({mix(sx,sourceX,back)} {mix(sy,sourceY-13,back)-14*(1-fill)}) rotate({-24*pour}) scale(.94) translate(11 1)" opacity={1-ease(p,.60,.622)}><KitchenLadle full={fill*(1-pour)} liquid="#87503b"/></g>
{/if}
{#each stew as s,i (s)}
  {@const j=i<groups[1]?0:i<groups[2]?1:i<groups[3]?2:3}
  {@const n=i-(j>=2?9:0)}
  {@const pos=arrangement[n]}
  {@const local=i-groups[j]}
  {@const load=j===k?fill:0}
  {@const set=j<k?1:j===k?pour:0}
  {@const size=mix(.47,.79,set)}
  {@const x=mix(mix(sourceX+.47*s.x,sx+(local%3-1)*7,load),bowls[Math.floor(j/2)]+pos[0],set)}
  {@const y=mix(mix(sourceY+.47*s.y,sy-2-Math.floor(local/3)*3,load),plateY+pos[1],set)}
  {#if s.k==='bouquet'}
    <g transform="translate({sourceX+.47*s.x} {sourceY+.47*s.y}) rotate({s.a}) scale(.47)">{@render morsel(s.k,i,1)}</g>
  {:else}
    <g transform="translate({x} {y}) rotate({s.a}) scale({size})">{@render morsel(s.k,i,1,.62-.43*load*(1-set))}</g>
  {/if}
{/each}
{#if p>.604 && p<.897}
  <g transform="translate({mix(mx,panX,returnSpoon)} {mix(my,panY-15,returnSpoon)-15*(1-scoop)}) rotate({-28*top}) scale(.90)" opacity={ease(p,.604,.624)-ease(p,.873,.897)}>{@render spoon()}</g>
{/if}
{#each mashSites as s,i (s)}
  {@const j=Math.floor(i/3)}
  {@const n=i%3}
  {@const take=j===m?scoop:0}
  {@const set=j<m?1:j===m?top:0}
  {@const x=mix(mix(panX+s[0],mx+3.4*(n-1),take),bowls[j]+(n-1)*9,set)}
  {@const y=mix(mix(panY+s[1]*.70,my-4-(n%2)*2,take),plateY-4-(n%2)*4,set)}
  <g transform="translate({x} {y}) rotate({(n-1)*9}) scale({.59+.14*set} {.46+.26*set})">{@render crushed(.5)}</g>
{/each}
<g transform="translate({mix(283,87,garnish)} {mix(95,126,garnish)-29*Math.sin(garnish*Math.PI)}) rotate({-13-8*garnish}) scale(.84)">{@render bay()}</g>
{#if p>.87 && p<.995}<g transform="translate({mix(283,87,garnish)} {mix(95,126,garnish)-29*Math.sin(garnish*Math.PI)-14*(1-ease(p,.875,.905))-26*ease(p,.968,.995)}) rotate(-28) scale(.57)" opacity={ease(p,.87,.895)-ease(p,.973,.995)}>{@render tongs(1-ease(p,.89,.906)+ease(p,.967,.985))}</g>{/if}
