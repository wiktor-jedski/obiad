<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { steam,thermometer } from './ChickenCouscousTools.svelte';
  import { lid } from './OssobucoFood.svelte';
  import { longGrain } from './CurryRiceWithChickenFood.svelte';
  import { arranged } from './ChickenBasquaiseFood.svelte';
  import { ease,part,mix,spoon } from './ZucchiniKitchen.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const sample=[[-7,1,-17],[-3,-1,20],[2,-3,14],[6,-4,-34],[2,1,-18],[-3,3,29]];
</script>

{#snippet casserole(baked:number,cover:number)}
  {@render arranged(id,baked)}
  {#if baked>.25 && cover<1}<g opacity={Math.min(.62,baked)*(1-cover)}>{@render steam(170,69,p)}</g>{/if}
  {#if cover>0}<g transform="translate({160+38*(1-cover)} {93-121*(1-cover)}) rotate({-14*(1-cover)})" opacity={Math.min(1,cover*5)}>{@render lid()}</g>{/if}
{/snippet}

{#snippet ovenStage(load:number,door:number,cover:number,baked:number,time:string)}
  {#snippet dish()}
    <g transform="translate(160 {mix(93,87,load)}) scale({mix(1,.46,load)}) translate(-160 -93)">{@render casserole(baked,cover)}</g>
  {/snippet}
  {#if load>0}<g opacity={ease(load,0,.81)}>
    <KitchenOven setting="180°C" timing={time} heat={1} {door}>
      {#if load===1}{@render dish()}{/if}
    </KitchenOven>
  </g>{/if}
  {#if load<1}{@render dish()}{/if}
{/snippet}

{#snippet taste(t:number,recheck=false)}
  {@const lower=ease(t,.06,.36)}
  {@const scoop=ease(t,.35,.55)}
  {@const lift=ease(t,.51,.89)}
  {@const x=192-25*lower+7*scoop+(recheck?-62:32)*lift}
  {@const y=65+47*lower-43*lift}
  {@const k=.76+.40*lift}
  {#if t>0}<g transform="translate({x} {y}) scale({recheck?-k:k} {k}) rotate({-4+15*scoop})" opacity={ease(t,0,.13)}>
    {@render spoon()}
    {#each sample as g,i (g)}
      {@const gathered=ease(t,.34+i*.019,.49+i*.019)}
      {#if gathered>0}<g transform="translate({g[0]-5*(1-gathered)} {g[1]+4*(1-gathered)}) rotate({g[2]}) scale(.67)" opacity={gathered}>{@render longGrain(i,1,.62)}</g>{/if}
    {/each}
  </g>{/if}
{/snippet}

{#snippet probe(t:number,readout:string)}
  {@const enter=ease(t,.08,.51)}
  {@const settled=ease(t,.50,.77)}
  <!-- The near thigh has no exposed joint here. The tip stops in its thick centre. -->
  {#if settled>0}<g transform="translate(143 103)" opacity={settled}>
    <path d="M0 0 q-2 2 -1 4 q1 1 4 2" stroke="#e9dcb6" stroke-width="1.7" fill="none"/>
    <ellipse cx="5" cy="6.4" rx={3.5*settled} ry={1.6*settled} fill="#f1e7c7" fill-opacity=".67" stroke="#c5af88" stroke-width=".65"/><path d="M3.3 6 l2 -.4" stroke="#fff6df" stroke-width=".8"/>
  </g>{/if}
  <g transform="translate(143 {102+22*(1-enter)}) scale({1+.28*enter}) translate(-171 -134)">{@render thermometer(.68+.164*enter+.10*settled,readout)}</g>
{/snippet}

{#if step===17}
  {@const cover=ease(p,.018,.29)}
  {@const load=ease(p,.29,.60)}
  {@const shut=ease(p,.60,.77)}
  {@render ovenStage(load,1-shut,cover,ease(p,.76,.98),'50 min')}
{:else if step===18}
  {@const open=ease(p,.01,.17)}
  {@const load=1-ease(p,.17,.37)}
  {@const cover=1-ease(p,.37,.53)}
  {@render ovenStage(load,open,cover,1,'50 min')}
  {@render taste(part(p,.49,.97))}
{:else if step===19}
  {@const zoom=ease(p,.015,.33)}
  <g transform="translate(160 104) scale({1+.07*zoom}) translate(-160 -104)">
    {@render casserole(1,0)}{@render probe(part(p,.16,.96),'74°C')}
  </g>
{:else if step===20}
  {@const cover=ease(p,.12,.27)-ease(p,.71,.83)}
  {@const load=ease(p,.27,.39)-ease(p,.60,.71)}
  {@const shut=ease(p,.39,.45)-ease(p,.54,.60)}
  {@render ovenStage(load,1-shut,cover,1,'+5 min')}
  {#if p<.16}<g transform="translate({23*ease(p,.035,.15)} {-52*ease(p,.035,.15)})" opacity={1-ease(p,.07,.15)}>{@render probe(1,'72°C')}</g>{/if}
  <!-- The repeat ends with both checks, not with the oven timer. -->
  {#if p>.78}{@render probe(part(p,.78,.91),'74°C')}{/if}
  {#if p>.89}{@render taste(part(p,.89,.995),true)}{/if}
{/if}
