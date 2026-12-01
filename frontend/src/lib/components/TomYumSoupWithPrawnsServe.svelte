<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { hotPad } from './LambTagineFood.svelte';
  import { jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { pot, soupBowl, surface } from './PrawnFennelBisqueFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { finished, food, herbs, late, prawns, vegetables } from './TomYumSoupWithPrawnsFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const lip={x:148,y:60,r:67,s:.63};
  const all=[...vegetables,...late,...prawns,...herbs];
  // The same bites that enter the ladle leave it over the serving bowl.
  const portions=[
    [[prawns[0],-16,-4],[late[0],-37,0],[vegetables[4],4,-5],[late[6],-40,-6],[herbs[0],-5,0],[herbs[1],-29,3],[vegetables[0],9,4]],
    [[prawns[2],28,3],[late[5],-5,5],[vegetables[6],40,-4],[late[11],-20,7],[herbs[3],22,-6],[herbs[4],7,7],[vegetables[9],45,0]],
  ] as const;
  const items=all.map(s=>{for(let n=0;n<portions.length;n++){const j=portions[n].findIndex(row=>row[0]===s);if(j>=0)return {s,n,j,x:portions[n][j][1],y:portions[n][j][2]};}return {s,n:-1,j:0,x:0,y:0};});
  const load=$derived(part(p,.01,.285));
  const set=$derived(ease(p,.29,.45));
  const hero=$derived(ease(p,.86,.99));
  const run=$derived(2*part(p,.425,.866));
  const n=$derived(Math.min(1,Math.floor(run)));
  const f=$derived(run-n);
  const dip=$derived(ease(f,.01,.15));
  const fill=$derived(ease(f,.14,.23));
  const lift=$derived(ease(f,.23,.39));
  const across=$derived(ease(f,.32,.61));
  const back=$derived(n===0?ease(f,.83,1):0);
  const empty=$derived(ease(f,.63,.81));
  const tilt=$derived(55*(ease(f,.57,.67)-ease(f,.82,.97)));
  const level=$derived(.85-.20*(n+fill));
  const px=$derived(160-80*set);
  const py=$derived(109-7*set);
  const size=$derived(1-.32*set);
  const bx=$derived(225-65*hero);
  const by=$derived(126-9*hero);
  const bk=$derived(.96+.37*hero);
  const lx=$derived(mix(mix(80,bx-9,across),80,back));
  const ly=$derived(mix(mix(70+(33+3*n)*dip-35*lift,by-26,across),70,back));
  const amount=$derived((n+empty)/2);
</script>

<g transform="translate({px} {py}) scale({size}) translate(-160 -109)" opacity={1-hero}>
  <g transform="translate(160 175)">{@render hotPad()}</g>{@render pot()}{@render surface(finished,level)}
</g>
<g transform="translate({bx} {by}) scale({bk})" opacity={ease(set,.58,1)}>{@render soupBowl(amount,finished)}</g>
{#if load<1}<g transform={tipped(load,lip)} opacity={1-ease(load,.86,1)}>{@render plate()}</g>{/if}
{#if run>0}
  {@const rad=tilt*Math.PI/180}
  {@render jet(f,.61,.764,lx+10*Math.cos(rad),ly+10*Math.sin(rad),bx+2,by+4,finished,5.6)}
  <g transform="translate({lx} {ly}) rotate({tilt}) scale(.94) translate(11 1)" opacity={ease(p,.42,.46)*(1-ease(p,.83,.88))}><KitchenLadle full={fill*(1-empty)} liquid={finished}/></g>
{/if}
{#each items as item (item.s)}
  {@const s=item.s}
  {@const ox=px+size*s.x}
  {@const oy=py+size*(19*(1-level)+level*s.y)}
  {@const garnish=s.kind==='herb' && load<1?transfer(load,lip,s.x*.81,s.y*.88,ox,oy,s.i):null}
  {@const collected=item.n>=0 && (item.n<n || (item.n===n && fill>0))}
  {#if !collected}
    <g transform="translate({garnish?.x??ox} {garnish?.y??oy}) rotate({s.a+(garnish?.turn??0)}) scale({size} {size*level})" opacity={1-hero}>{@render food(s.kind,s.i)}</g>
  {:else}
    {@const done=item.n<n}
    {@const pickup=done?1:fill}
    {@const land=done?1:ease(f,.645+.013*(item.j%3),.80+.012*(item.j%3))}
    {@const mx=lx+(item.j%3-1)*3}
    {@const my=ly-2+item.j%2}
    {@const dx=bx+item.x*bk}
    {@const dy=by+bk*(13*(1-amount)+item.y*(.65+.35*amount))}
    {@const k=mix(mix(size,item.j===0?.53:.30,pickup),bk,land)}
    <g transform="translate({mix(mix(ox,mx,pickup),dx,land)} {mix(mix(oy,my,pickup),dy,land*land)}) rotate({s.a+tilt*pickup*(1-land)}) scale({k} {k*.88})">{@render food(s.kind,s.i)}</g>
  {/if}
{/each}
{#if amount>0}<g opacity={Math.min(1,amount*1.6)*.8}>{@render steam(bx,by-20*bk,p)}</g>{/if}
