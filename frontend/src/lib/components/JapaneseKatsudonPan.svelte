<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './KitchenWok.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { strips, strip, sites } from './MejadraKitchen.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { transfer, feeder } from './PotatoSaladFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { cutletDefs, onionBed, liquid, egg, mixingBowl, broth, beaten } from './JapaneseKatsudonFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bubbles=sites(22);
  const pour=$derived(part(p,.04,.89));
  const poured=$derived(ease(pour,.25,.69));
  const sauce=$derived(step===7?poured:Number(step>7));
  const reduced=$derived(step===8?ease(p,.12,.93):Number(step>8));
  const eggIn=$derived(step===9?poured:Number(step>9));
  const soft=$derived(step===10?ease(p,.13,.92):0);
  const oil=$derived(step===4?ease(p,.075,.22):1);
  const hot=$derived(step===4?ease(p,.012,.27):step===10?.45:.61);
</script>

{#snippet frying()}
  {@const load=part(p,.255,.58)}
  {@const turn=part(p,.57,.94)*4*Math.PI}
  {@const spin=.59*Math.sin(turn)}
  {@const brown=ease(p,.58,.91)}
  {#if p>=.226 && load<1}<g opacity={ease(p,.226,.255)}>{@render feeder(load)}</g>{/if}
  {#if p>=.226}
    <g opacity={ease(p,.226,.255)}>
      {#each strips as s (s.i)}
        {@const x=146+77*(s.x*Math.cos(spin)-s.y*Math.sin(spin))}
        {@const y=120+23*(s.x*Math.sin(spin)+s.y*Math.cos(spin))}
        <g transform={transfer(load,s.i,strips.length,x,y,s.angle/2+spin*20,.83)}><g transform="scale(1 .82)">{@render strip(s.i,brown)}</g></g>
      {/each}
    </g>
  {/if}
  {@render oilBottle(p)}
  {@const dip=ease(p,.536,.58)-ease(p,.935,.985)}
  {#if dip>0}<g opacity={dip}><WoodenSpoon x={146+47*Math.sin(turn)} y={120+9*Math.cos(turn)-30*(1-dip)} angle={26+18*Math.sin(turn)} /></g>{/if}
{/snippet}

{#snippet placeCutlet()}
  {@const slide=ease(p,.22,.71)}
  {@const away=ease(p,.75,.93)}
  {@const enter=ease(p,.025,.225)}
  {@const bx=109-216*ease(p,.33,.68)}
  {@const cx=mix(114,151,slide)}
  {@const cy=mix(58,118,slide)-20*Math.sin(Math.PI*slide)}
  <g transform="translate({bx} 59) scale(.64 .35) translate(-158 -120)">{@render board()}</g>
  {#if away<1}<g transform="translate({cx+34*(1-enter)+70*away} {cy+7-23*(1-enter)-28*away}) rotate(19) scale(1.05)" opacity={enter*(1-away)}>{@render spatula()}</g>{/if}
  <g transform="translate({cx} {cy}) scale(1.38 .99)"><use href="#{id}-cutlet" /></g>
{/snippet}

{#snippet rimPour(isEgg:boolean)}
  {@const tip=ease(pour,0,.19)-ease(pour,.80,.98)}
  {@const sweep=ease(pour,.47,.77)}
  {@const targetX=146-74*Math.cos(sweep*Math.PI)}
  {@const targetY=120-24*Math.sin(sweep*Math.PI)}
  {@const head=part(pour,.18,.25)}
  {@const tail=part(pour,.75,.82)}
  {@const retire=ease(p,.88,.99)}
  {@const lipY=targetY-48}
  {@const color=isEgg?beaten:broth}
  <g transform="translate({targetX+(isEgg?101:4)*retire} {lipY-24*retire}) rotate({-46*tip}) scale(.54) translate(71 0)">
    {@render mixingBowl(color,1-(isEgg?1:.75)*ease(pour,.18,.77),tip)}
    {#if head>0 && tail===0}<path d="M-59 0Q-66 2 -71 0" fill="none" stroke={color} stroke-width="6" />{/if}
  </g>
  {#if head>tail}
    <path d="M{targetX} {mix(lipY,targetY,tail)}V{mix(lipY,targetY,head)}" stroke={color} fill="none" stroke-width={isEgg?5.4:4.6} />
    {#if head===1 && tail<1}<path d="M{targetX-5} {targetY+1}q3 2 9 .3" fill="none" stroke={isEgg?'#ffeb9c':'#dab17d'} stroke-width="1.7" />{/if}
  {/if}
{/snippet}

{#snippet simmer(power:number)}
  {#each bubbles as s (s.i)}
    {@const theta=s.i*2.39996}
    {@const r=.76+.12*(s.i%3)}
    {@const cycle=(p*3.5+s.i*.317)%1}
    <ellipse cx={146+82*r*Math.cos(theta)} cy={120+24*r*Math.sin(theta)-cycle*1.6} rx={1+2.6*cycle} ry={.65+1.6*cycle} opacity={Math.sin(Math.PI*cycle)*power} stroke="#f8dca8" stroke-width="1.3" fill="none" />
  {/each}
  <g opacity={power*.84}>{@render steam(141,90,p)}</g>
{/snippet}

{@render cutletDefs(id)}
<g transform="translate(0 -10)">{@render burner(hot)}</g>
<Skillet />
{#if oil>0}<ellipse cx={mix(159,146,oil)} cy="120" rx={81*Math.sqrt(oil)} ry={22*Math.sqrt(oil)} fill="#a08c4b" stroke="#c6ae65" stroke-width="1.2" />{/if}
{#if step===4}
  {@render frying()}
{:else}
  <g transform="translate(146 120)">
    {@render liquid(sauce,reduced)}{@render egg(eggIn,soft,p)}
    <g opacity={1-.23*eggIn}>{@render onionBed()}</g>
  </g>
  {#if step===5}{@render placeCutlet()}
  {:else}
    {#if step===8 || step===10}{@render simmer(step===8?ease(p,.025,.18)*(.95-.23*reduced):.58-.36*soft)}{/if}
    {#if step===7 || step===9}{@render rimPour(step===9)}{/if}
    <g transform="translate(151 118) scale(1.38 .99)"><use href="#{id}-cutlet" /></g>
    {#if step===8 || step===10}<g class:long-time={step===10}>{@render clock(251,48,step===8?'2 min':'2–3 min',part(p,.06,.94))}</g>{/if}
  {/if}
{/if}

<style>
  .long-time :global(rect) { width: 68px; }
  .long-time :global(text) { transform: translateX(6px); }
</style>
