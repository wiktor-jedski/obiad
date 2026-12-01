<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { dish } from './ChickenEnchiladaCasseroleDish.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { ramekin } from './FennelDauphinoiseFood.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { chile } from './AjiFood.svelte';
  import { item, sites, type Layer } from './KapsalonFood.svelte';
  import { mixedX, mixedY } from './KapsalonSalad.svelte';

  let {id,step,progress:p}:{id:string;step:number;progress:number}=$props();
  const layers:Layer[]=['fries','meat','cheese','salad'];
  const layer=$derived(layers[step===10?3:step-4]);
  const framing=$derived(step===10?ease(p,.005,.195):1);
  const work=$derived(3*part(p,step===10?.205:.045,.936));
  const exit=$derived(ease(p,.902,.99));
  const sy=$derived(mix(116,56,framing)-59*exit);
  const scale=$derived(mix(1.38,.86,framing));
  const cx=$derived(mix(157,160,framing));
  const by=$derived(mix(276,128,framing));
  const salad=$derived(layer==='salad');
  const pinching=$derived(layer==='cheese' || layer==='meat');
  const reachX=(g:number)=>cx+(g-1)*(salad?34*scale:42);
  const reachY=()=>sy-(salad?5:3);
  const layerY=()=>by-(salad?10:layer==='cheese'?5:layer==='meat'?3:0);
  const g=$derived(Math.min(2,Math.floor(work)));
  const f=$derived(work-g);
  const foodX=(k:number,t:number)=>mix(reachX(k),160+(k-1)*60,ease(t,.20,.53));
  const foodY=(t:number)=>mix(reachY(),layerY(),ease(t,.20,.53))-24*Math.sin(Math.PI*ease(t,.20,.53));
</script>

{#snippet bed(filled:number,melt:number,first=0,last=2,profile=0)}
  {#each layers.slice(0,filled) as l,n (l)}
    {#each sites(l) as s (s.i)}
      {#if s.g>=first && s.g<=last}
        <g transform="translate({s.x} {s.y+(10-n*6)*profile}) rotate({s.a})">{@render item(id,l,s.i,melt)}</g>
      {/if}
    {/each}
  {/each}
{/snippet}

{#snippet utensil()}
  {@const retreat=ease(f,.79,1)}
  {@const reach=ease(f,.01,.095)}
  {@const spread=ease(f,.52,.78)}
  {@const u=pinching && layer==='cheese'?0:16*spread}
  {@const x=mix(foodX(g,f)+u,reachX(g===2?2:g+1),retreat)}
  {@const y=mix(foodY(f)+5*(1-spread)+8*spread,Math.max(42,reachY()-11),retreat)-20*Math.sin(Math.PI*retreat)-16*(1-reach)}
  {#if work<3}<g transform="translate({x} {y}) rotate({pinching?25:29}) scale({pinching?.87:1.04})" opacity={g===2?1-retreat:1}>
    {#if pinching}{@render tongs(1-ease(f,.06,.18)+ease(f,.51,.73))}{:else}{@render slotted()}{/if}
  </g>{/if}
{/snippet}

{#snippet loadLayer()}
  {@const finished=step===10?3:step-4}
  <g transform="translate(160 {by})">{@render dish()}{@render bed(finished,salad?1:0)}</g>
  {#if exit<1}
    {#if salad}<g transform="translate({cx} {sy}) scale({scale} {mix(1.22,.65,framing)})">{@render bowl()}</g>
    {:else}<g transform="translate({cx} {sy}) scale(.94 .86)">{@render plate()}</g>{/if}
  {/if}
  {#if !pinching}{@render utensil()}{/if}
  {#each sites(layer) as s (s.i)}
    {@const t=part(work-s.g)}
    {@const gather=ease(t,.09,.19)}
    {@const move=ease(t,.20,.53)}
    {@const spread=ease(t,.51,.78)}
    {@const dx=salad?scale*mixedX(s)-(s.g-1)*34*scale:s.dx*.39}
    {@const dy=salad?scale*mixedY(s)+5:s.dy*.43}
    {@const x=foodX(s.g,t)+mix(mix(dx,s.dx*.34,gather),s.dx,spread)}
    {@const y=foodY(t)+mix(mix(dy,s.dy*.34,gather),s.dy,spread)}
    {@const sourceSize=salad?mix(1.13,.77,framing):.70}
    <g transform="translate({x} {y}) rotate({s.a+(layer==='cheese'?-11:15)*Math.sin(Math.PI*move)}) scale({mix(sourceSize,1,move)})">{@render item(id,layer,s.i)}</g>
  {/each}
  {#if pinching}{@render utensil()}{/if}
  {#if step===5}<g transform="translate(0 0)" opacity={.70*(1-exit)}>{@render steam(cx,sy-7,p)}</g>{/if}
{/snippet}

{#snippet bake()}
  {@const rack=ease(p,.035,.25)-ease(p,.78,.96)}
  {@const door=1-ease(p,.25,.39)+ease(p,.64,.78)}
  {@const melt=ease(p,.365,.735)}
  <KitchenOven heat={1} {door} setting="BAKE">
    <g transform="translate(160 {mix(144,103,rack)}) scale({mix(.94,.69,rack)} {mix(.79,.40,rack)})">{@render dish()}{@render bed(3,melt)}</g>
  </KitchenOven>
  {#if p>.79}<g opacity={ease(p,.79,.92)*.76}>{@render steam(170,mix(99,129,1-rack),p)}</g>{/if}
{/snippet}

{#snippet sauce(hot:boolean)}
  {@render ramekin(0,0,0)}
  <ellipse rx="44" ry="15.8" cy=".45" fill={hot?'#ba402c':'#f6edd6'} stroke={hot?'#96372b':'#c6b59b'} stroke-width="1.7"/>
  <path d="M-30 -2 Q-15 -13 11 -9 Q33 -7 32 .4 Q29 9 2 9 Q-15 9 -14 3 Q-12 -1 4 -2" fill="none" stroke={hot?'#e57c49':'#fffbec'} stroke-width="3.4"/>
  {#if hot}<g transform="translate(0 26) scale(.43 .49)" style="filter:hue-rotate(-23deg)">{@render chile()}</g>
  {:else}<g transform="translate(0 24) rotate(23) scale(.54 .49)">{@render whole('garlic')}</g>{/if}
{/snippet}

{#snippet serve()}
  {@const frame=ease(p,.015,.235)}
  {@const focus=ease(p,.765,.96)}
  {@const lift=ease(p,.32,.475)}
  {@const carry=ease(p,.455,.66)}
  {@const settle=ease(p,.635,.744)}
  {@const reach=ease(p,.20,.323)}
  {@const leave=ease(p,.745,.84)}
  {@const tx=mix(160,63,frame)-158*focus}
  {@const ty=mix(128,87,frame)}
  {@const ts=mix(1,.51,frame)}
  {@const px=mix(452,216,frame)-56*focus}
  {@const py=mix(141,136,focus)}
  {@const w=mix(1.12,1.52,focus)}
  {@const h=mix(1.08,1.62,focus)}
  {@const x=mix(tx+60*ts,px-22*w,carry)}
  {@const y=mix(ty-25*lift,py-28,carry)-26*Math.sin(Math.PI*carry)+25*settle}
  {@const size=mix(ts,.96+.38*focus,carry)}
  <g transform="translate({tx} {ty}) scale({ts})">{@render dish()}{@render bed(4,1,0,1)}</g>
  <g transform="translate({px} {py}) scale({w} {h})">{@render plate()}</g>
  <g transform="translate({px+33*w} {py-13*h}) scale({.37*w} {.39*h})">{@render sauce(false)}</g>
  <g transform="translate({px+53*w} {py+1*h}) scale({.37*w} {.39*h})">{@render sauce(true)}</g>
  {#if reach>0 && leave<1}<g transform="translate({x+(23+48*(1-reach)+74*leave)*size} {y+(12+5*lift)*size-13*(1-reach)-28*leave}) scale({size*1.27})" opacity={reach*(1-leave)}>{@render spatula()}</g>{/if}
  <g transform="translate({x} {y}) scale({size}) translate(-60 0)">{@render bed(4,1,2,2,carry)}</g>
{/snippet}

{#if step===7}{@render bake()}{:else if step===11}{@render serve()}{:else}{@render loadLayer()}{/if}
