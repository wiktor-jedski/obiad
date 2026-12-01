<svelte:options namespace="svg" />
<script lang="ts">
  import Cooker from './BlackBeansHotpotCooker.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { broth, cooked } from './BlackBeansHotpotFood.svelte';
  import { bean } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { snowflake } from './CurryRiceWithChickenFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const bowls=[[184,95,.69],[239,145,.88]];
  const boxes=[[83,152,.91],[227,150,.91]];
  const storage=$derived(step===10);
  const targets=$derived(storage?boxes:bowls);
  const sourceY=$derived(storage?65:74);
  const time=$derived(part(p,.02,storage?.56:.91)*2);
  const n=$derived(Math.min(1,Math.floor(time)));
  const f=$derived(time-n);
  const dip=$derived(ease(f,.015,.17)-ease(f,.21,.3));
  const across=$derived(ease(f,.23,.56)*(1-(n===0?ease(f,.85,1):0)));
  const full=$derived(ease(f,.13,.21)-ease(f,.59,.79));
  const scoops=$derived((storage?2:0)+n+ease(f,.13,.21));
  const tilt=$derived(54*(ease(f,.55,.69)-ease(f,.81,.94)));
  const x=$derived(mix(85,targets[n][0]-9,across));
  const y=$derived(mix(sourceY-18*(1-dip),targets[n][1]-27,across)-14*Math.sin(across*Math.PI));
  const head=$derived(part(f,.605,.66));
  const tail=$derived(part(f,.77,.835));
  const leave=$derived(ease(p,storage?.55:.90,storage?.62:.98));
  const cool=$derived(storage?1-ease(p,.53,.69):1);
</script>

{#snippet portion(amount:number,sx:number,sy:number)}
  {#if amount>0}<g transform="translate(0 {3.8*(1-amount)}) scale({sx*Math.sqrt(amount)} {sy*Math.sqrt(amount)})">{@render cooked()}</g>{/if}
{/snippet}
{#snippet shallowBox(amount:number,seal:number)}
  <path d="M-54 -1 L-50 13 Q-49 17 -43 17 H43 Q48 17 50 13 L54 -1Z" fill="#acc9c4" stroke="#5d8385" />
  <path d="M-43 -14 Q-41 -16 -37 -16 H36 Q42 -16 44 -12 L54 -2 Q56 4 50 5 H-48 Q-56 4 -54 -1Z" fill="#d3e2d5" stroke="#779698" />
  <path d="M-45 0 L-37 -10 H37 l10 10Z" fill="#acc6be" stroke="#89a79e" stroke-width="1" />
  {#if amount>0}<g transform="scale({Math.sqrt(amount)})"><path d="M-47 0 l10 -10 h74 l10 10 q1 2 -4 2 h-85Z" fill={broth} stroke="none" /></g>{/if}
  <g transform="translate(0 -3)">{@render portion(amount,.61,.45)}</g>
  <path d="M-49 5 h98 l-2 7 q-1 2 -6 2 h-80 q-5 0 -7 -2Z" fill={broth} opacity={.45*amount} stroke="none" />
  <path d="M-41 10 h18 m5 0 h6" fill="none" stroke="#dae5de" stroke-width="1.6" />
  {#if seal>0}<g transform="translate(0 {-28*(1-seal)})" opacity={Math.min(1,seal*4)}>
    <path d="M-45 -15 q2 -3 8 -3 h74 q5 0 8 3 l11 12 q2 7 -6 8 h-99 q-8 -1 -6 -7Z" fill="#c7dfd8" fill-opacity=".6" stroke="#678d8b" />
    <path d="M-55 0 q0 6 6 6 h99 q5 -1 5 -6 M-32 4 h13 v5 h-13Z M20 4 h13 v5 H20Z" fill="#6c9992" stroke="#4e7775" stroke-width="1.6" />
  </g>{/if}
{/snippet}
{#snippet coldCabinet()}
  {@render fridge()}
  <!-- Open both compartments so either storage destination can be seen. -->
  <rect x="160" y="17" width="113" height="38" rx="4" fill="#b7d0d3" stroke="#8aa4a6" />
  <path d="M165 20 h102 l-5 5 -7 -1 -5 3 -5 -3 -9 2 -7 -2 -6 2 -8 -2 -7 2 -7 -1 -6 2 -6 -3 -6 1 -7 -2Z" fill="#e9f4f0" stroke="none" />
  <path d="M169 47 h97 l4 5 H163Z" fill="#dcebe8" stroke="#99b1b1" stroke-width="1" />
  <g transform="translate(254 34) scale(.7)">{@render snowflake()}</g>
  <path d="M276 15 l32 10 v38 l-32 -9Z" fill="#d7e4dc" stroke="#8ca6a5" /><path d="M282 24 l20 6 v22 l-20 -6Z" fill="#bfd3d1" stroke="#a0b7b3" />
{/snippet}

{#if storage && p>.52}
  <g transform="translate({323*(1-ease(p,.52,.73))} 0)">{@render coldCabinet()}</g>
{/if}
<g transform="translate({85-(storage?198*ease(p,.54,.73):0)} {sourceY}) scale({storage?.69:.79}) translate(-160 -96)">
  <Cooker display="20:00"><g transform="translate(160 {96+1.6*scoops}) scale({1-.034*scoops})">{@render cooked()}</g></Cooker>
  <g opacity=".55">{@render steam(150,84,p+.1)}</g>
</g>
{#each targets as target,i (target)}
  {@const amount=ease(time,i+.66,i+.846)}
  {@const store=storage?ease(p,.71+.055*i,.915+.055*i):0}
  {@const xx=mix(target[0],i===0?213:207,store)}
  {@const yy=mix(target[1],i===0?130:44,store)-16*Math.sin(store*Math.PI)}
  <g transform="translate({xx} {yy}) scale({mix(target[2],i===0?.52:.4,store)})">
    {#if storage}{@render shallowBox(amount,ease(p,.59,.72))}
    {:else}{@render bowl()}{@render portion(amount,.88,.81)}{/if}
    {#if amount>0 && cool>0}<g opacity={.69*amount*cool}>{@render steam(4,-11,p+i*.5)}</g>{/if}
  </g>
{/each}
{#if leave<1}
  <g opacity={1-leave} transform="translate({x+29*leave} {y-17*leave}) rotate({tilt}) scale(.8) translate(11 1)">
    <KitchenLadle {full} liquid={broth} />
    {#if full>0}<g transform="translate(-12 -2) scale({.59*full})">{@render bean(1)}</g><g transform="translate(-6 -.6) rotate(23) scale({.46*full})">{@render bean(2)}</g>{/if}
  </g>
{/if}
{#if head>tail}
  {@const xx=x+10.4*Math.cos(tilt*Math.PI/180)}
  {@const yy=y+10.4*Math.sin(tilt*Math.PI/180)}
  {@const dest=targets[n][1]-1}
  <path d="M{xx+tail*2} {mix(yy,dest,tail)} l{2*(head-tail)} {(dest-yy)*(head-tail)}" fill="none" stroke={broth} stroke-width="4.8" />
  {#each [0,1] as i (i)}
    {@const drop=part(f,.614+.084*i,.698+.084*i)}
    {#if drop>0 && drop<1}<g transform="translate({xx+2*drop} {mix(yy,dest,drop*drop)}) rotate({40*drop}) scale(.48)">{@render bean(i)}</g>{/if}
  {/each}
{/if}
