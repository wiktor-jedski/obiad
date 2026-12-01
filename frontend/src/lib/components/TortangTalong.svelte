<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './TortangTalongPrep.svelte';
  import Fry from './TortangTalongFry.svelte';
  import { definitions } from './GrilledEggplantWithCoconutMilkFood.svelte';
  import { eggContents, shells } from './CrackedEgg.svelte';
  import { powderSpoon } from './FlamicheFood.svelte';
  import { beat } from './PancakeBatter.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { arc, eggDish, fan } from './TortangTalongFood.svelte';
  let {step, progress:p}: {step:number; progress:number} = $props();
  const id = $props.id();
  const yolks = [[-26,1],[29,-1]];
  const waiting = [80,105,130,155];
  function dipPose(i:number,t:number){
    const f=part(t-i), lower=ease(f,.07,.29), turn=ease(f,.36,.63), lift=ease(f,.68,.77), back=ease(f,.79,.92);
    const x=mix(75,215,lower)*(1-back)+75*back;
    const y=mix(waiting[i],121,lower)-27*arc(lower)-13*arc(turn)-26*lift+(waiting[i]-95)*back-14*arc(back);
    const depth=lower*(1-back);
    return {f,x,y,turn,sx:mix(.72,.93,depth),sy:mix(.40,.49,depth)};
  }
</script>

<g stroke="#493e33" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round">
  {@render definitions(id)}
  {#if step===1 || step===2 || step===5}
    <Prep {step} progress={p} {id}/>
  {:else if step===3 || step===4}
    {@const crack = step===3 ? 2*part(p,.03,.95) : 2}
    {@const whip = step===4 ? part(p,.29,.97) : 0}
    {@const beaten = ease(whip,.15,.82)}
    {@const level = (ease(crack,.62,.85)+ease(crack,1.62,1.85))/2}
    <g transform="translate(160 128)">
      {@render eggDish(level,beaten,whip)}
      {#each yolks as xy,i (xy)}
        {@const q = part(crack-i)}
        {@const drop = ease(q,.27,.68)}
        {@const spread = ease(q,.61,.84)}
        {#if q>.27 && beaten<1}
          {#if drop<1}<path d="M{xy[0]} {-65+40*drop}Q{xy[0]-3} {-63+49*drop} {xy[0]+1} {mix(-62,xy[1],drop*drop)}" fill="none" stroke="#e9deb1" stroke-width="2.5" opacity={arc(drop)}/>{/if}
          <g transform="translate({xy[0]+9*Math.sin(whip*20+i)*beaten} {mix(-62,xy[1],drop*drop)}) scale({.48+.92*spread+beaten*.55} {(.74+.29*arc(drop)-.16*spread)*(1-.83*beaten)})" opacity={1-beaten}>{@render eggContents()}</g>
        {/if}
        {#if crack>=i && q<.94}
          <g transform="translate({xy[0]} -68) scale(.93) translate(-179 -58)" opacity={i ? ease(q,0,.1) : 1}>{@render shells(q)}</g>
        {/if}
      {/each}
    </g>
    {#if step===4}
      {@render powderSpoon(part(p,0,.36),158,128,'#fff9e6')}
      <g fill="#f9f0d7" stroke="none" opacity={ease(p,.12,.24)*(1-ease(whip,.13,.38))}>
        {#each [-9,-4,2,7] as dx (dx)}<ellipse cx={155+dx} cy={129+Math.sin(dx)*2} rx="2" ry="1.1"/>{/each}
      </g>
      {@render beat(160,126,whip)}
    {/if}
  {:else if step===6}
    {@const t = 4*part(p,.03,.96)}
    {@const n = Math.min(3,Math.floor(t))}
    {@const active = dipPose(n,t)}
    {@const travel = ease(active.f,.94,1)}
    <g transform="translate(75 118) scale(.77 2.45)">{@render plate()}</g>
    <g id="{id}-bath" transform="translate(215 121) scale(.94 1.10)">{@render eggDish(1-.0625*(n+ease(active.f,.29,.71)),1)}</g>
    {#each waiting as _,i (i)}
      {@const pos = dipPose(i,t)}
      {@const face = Math.cos(Math.PI*pos.turn)}
      {@const glaze = face>=0 ? .28*ease(pos.f,.28,.35) : .90+.10*ease(pos.f,.57,.66)}
      <g transform="translate({pos.x} {pos.y}) scale({pos.sx} {pos.sy}) translate(0 -7) scale(1 {face}) translate(0 7)">
        {@render fan(id,1,glaze)}
      </g>
      {#if pos.f>.23 && pos.f<.77}
        {@const immersion = ease(pos.f,.23,.29)-ease(pos.f,.36,.46)+ease(pos.f,.54,.63)-ease(pos.f,.68,.77)}
        {@const waterline = 150-immersion*(face>=0 ? 29 : 35)}
        <clipPath id="{id}-waterline-{i}">
          <path d="M143 {waterline}q18 -2 39 0t42 0t48 0l11 1v30H143Z"/>
        </clipPath>
        <use href="#{id}-bath" clip-path="url(#{id}-waterline-{i})"/>
        <g opacity={immersion} fill="none" stroke="#fff0bb" stroke-width="1.6">
          <path d="M162 {waterline+1}q-7 4 2 6m88 -2q14 0 17 -4"/>
        </g>
      {/if}
      {#if pos.f>.70 && pos.f<.81}
        {@const d=part(pos.f,.70,.81)}
        <ellipse cx={pos.x+25} cy={mix(pos.y+8,124,d*d)} rx={2-1.1*d} ry={2.9-1.5*d} fill="#f2c65f" stroke="none" opacity={arc(d)}/>
      {/if}
    {/each}
    <g transform="translate({mix(active.x-50*active.sx,75-50*.72,travel)} {mix(active.y-7*active.sy,waiting[Math.min(n+1,3)]-7*.4,travel)-19*(1-ease(active.f,0,.065))-16*ease(active.f,.92,.95)*(1-travel)}) rotate({-14-12*arc(active.turn)}) scale(.67)" opacity={1-ease(p,.945,.99)}>{@render tongs(1-ease(active.f,0,.07)+ease(active.f,.92,.96))}</g>
  {:else if step===7 || step===8}
    <Fry {step} progress={p} {id}/>
  {/if}
</g>
