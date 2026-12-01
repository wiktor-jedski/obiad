<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { timer } from './PadThai.svelte';
  import { oilSpoon } from './GaridesSaganakiFood.svelte';
  import { oil } from './ChineseTomatoEggStirFryFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { arc, fan } from './TortangTalongFood.svelte';
  let {step, progress:p, id}: {step:number; progress:number; id:string} = $props();
  const batch = [[108,106],[184,106],[102,132],[180,132]];
  const layout = $derived(ease(p,.69,.76));
  const hero = $derived(ease(p,.951,1));
  const panX = $derived(146-72*layout-192*hero);
  const panY = $derived(120+7*layout);
  const ps = $derived(1-.38*layout);
  const dishX = $derived(mix(424,239,layout)-79*hero);
  const dishY = $derived(125-6*hero);
  const ds = $derived(.86+.56*hero);
  const load = $derived(part(p,.012,.22)*4);
  const flips = $derived(part(p,.36,.57)*4);
  const serve = $derived(part(p,.755,.951)*4);
  function pose(i:number){
    const enter=ease(load-i,.04,.68), turn=ease(flips-i,.24,.68), move=ease(serve-i,.19,.77);
    const x=panX+(batch[i][0]-146)*ps, y=panY+(batch[i][1]-120)*ps;
    return {x:mix(mix(372,x,enter),dishX+(i%2 ? 36 : -35)*ds,move),
      y:mix(mix(78,y,enter)-16*arc(enter)-20*arc(turn),dishY+(i<2 ? -13 : 13)*ds,move)-29*arc(move),
      sx:mix(.61*ps,.52*ds,move),sy:mix(.36*ps,.35*ds,move),turn,enter,move};
  }
</script>

{#snippet pan(heat:number,amount:number)}
  {@render burner(146,177,heat)}<Skillet/>
  <g transform="translate(146 120) scale(1.7 1.42) translate(-158 -120)">{@render oil(amount)}</g>
{/snippet}

{#if step===7}
  {@const t=4*part(p,.25,.95)}
  {@const n=Math.min(3,Math.floor(t))}
  {@const f=t-n}
  {@render pan(.72*ease(p,.04,.22),(n+ease(f,.29,.71))/4)}
  {#if p>=.22 && p<.95}<g opacity={ease(p,.22,.25)*ease(f,0,.07)}>{@render oilSpoon(f,148,72,120,'#ccac4b')}</g>{/if}
{:else if step===8}
  <g transform="translate({panX} {panY}) scale({ps}) translate(-146 -120)">
    {@render pan(.72,1)}
    {#each batch as pos,i (pos)}
      {@const strength=ease(load-i,.65,.87)*(1-ease(serve-i,.16,.28))*(1-.45*arc(ease(flips-i,.24,.68)))}
      {#each [-27,-15,6,25] as dx,j (dx)}
        {@const q=(p*11+i*.32+j*.23)%1}
        <ellipse cx={pos[0]+dx} cy={pos[1]+(j%2 ? -9 : 8)-2*q} rx={1+1.6*q} ry={.65+q} fill="none" stroke="#eed8a6" stroke-width="1" opacity={strength*(1-q)}/>
      {/each}
    {/each}
  </g>
  {#if p>.2 && p<.39}
    <g opacity={ease(p,.20,.24)*(1-ease(p,.36,.39))}>{@render timer('3–4 min',part(p,.22,.36))}</g>
  {:else if p>.57 && p<.755}
    <g opacity={ease(p,.57,.59)*(1-ease(p,.69,.75))}>{@render timer('3–4 min',part(p,.57,.69))}</g>
  {/if}
  {#if layout>0}<g transform="translate({dishX} {dishY}) scale({ds} {1.8*ds})">{@render plate()}</g>{/if}
  {#if p<.224 || (p>=.36 && p<.57) || (p>=.755 && p<.951)}
    {@const placing=p<.224}
    {@const plating=p>=.755}
    {@const time=placing ? load : plating ? serve : flips}
    {@const n=Math.min(3,Math.floor(time))}
    {@const f=time-n}
    {@const pos=pose(n)}
    {@const slide=placing ? 1 : ease(f,.025,plating ? .19 : .23)}
    {@const retract=ease(f,plating ? .77 : .69,.97)}
    <g transform="translate({pos.x+10*ps+29*(1-slide)+39*retract} {pos.y+1-17*(1-slide)-18*retract}) rotate({-12-17*arc(pos.turn)}) scale({.86*mix(ps,ds,pos.move)})" opacity={ease(f,0,.08)*(1-ease(f,.83,.98))}>{@render spatula()}</g>
  {/if}
  {#each batch as _,i (i)}
    {@const pos=pose(i)}
    {@const visibleTop=pos.turn>=.5}
    {@const color=visibleTop ? .82+.18*ease(p,.58,.71) : .20*ease(load-i,.68,1)+.14*ease(p,.22,.35)}
    {#if pos.enter>0}
      <g transform="translate({pos.x} {pos.y}) rotate({-11*arc(pos.turn)-5*arc(pos.move)}) scale({pos.sx} {pos.sy*Math.cos(Math.PI*pos.turn)})">
        {@render fan(id,1,1,color,visibleTop)}
      </g>
    {/if}
  {/each}
{/if}
