<svelte:options namespace="svg" />
<script lang="ts">
  import { board, bowl, sieve, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { pourWater } from './MejadraKitchen.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { pot } from './MacaroniPieFood.svelte';
  import { lentils, rice, seed, pile, drips, sprinkle, liquid, tap } from './KoshariFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const debris=[[85,116,237,128],[153,131,254,134],[132,95,246,123]];
</script>

{#snippet scrap(i:number)}
  {#if i===2}
    <path d="M-9 4 Q-1 -2 9 -5 L8 -2 Q1 3 -8 6Z" fill="#bea46a" stroke="#79613f" stroke-width="1.2"/><path d="M1 -1l-2 -5 M5 -3l3 -4" stroke="#8c7852" fill="none"/>
  {:else}
    <path d={i===0?'M-8 2 l2 -7 7 -2 7 6 -4 5 -10 1Z':'M-7 0l4 -6 8 2 3 6 -7 3 -7 -2Z'} fill={i?'#899396':'#667477'} stroke="#475456" stroke-width="1.4"/><path d="m-4 -1 3 -3 4 1" stroke="#b8c5c6" fill="none" stroke-width="1.4"/>
  {/if}
{/snippet}
{#snippet sorting()}
  {@const time=3*part(p,.035,.92)}
  {@const n=Math.min(2,Math.floor(time))}
  {@const f=time-n}
  {@const here=debris[n]}
  {@const next=debris[Math.min(n+1,2)]}
  {@const carry=ease(f,.29,.69)}
  {@const reposition=ease(f,.76,1)}
  {@render board()}
  <g transform="translate(247 131) scale(.57 .63)">{@render plate()}</g>
  {@render pile(false,119,120,70,30,0,1.08)}
  {#each debris as d,i (d)}
    {@const move=ease(time-i,.29,.69)}
    <g transform="translate({mix(d[0],d[2],move)} {mix(d[1],d[3],move)-50*Math.sin(Math.PI*move)}) rotate({18*move})">{@render scrap(i)}</g>
  {/each}
  <g transform="translate({mix(mix(here[0],here[2],carry),next[0],reposition)} {mix(mix(here[1],here[3],carry)-50*Math.sin(Math.PI*carry),next[1]-30,reposition)-30*(1-ease(f,.025,.23))*(1-reposition)-19*Math.sin(Math.PI*reposition)}) scale(.72)" opacity={1-ease(p,.94,1)}>{@render tongs(1-ease(f,.15,.28)+ease(f,.69,.78))}</g>
{/snippet}
{#snippet rinse()}
  {@const turn=ease(p,.40,.57)}
  {@const tapX=mix(87,222,turn)}
  {@const first=ease(p,.025,.12)-ease(p,.31,.40)}
  {@const second=ease(p,.56,.64)-ease(p,.83,.94)}
  {@render basin()}
  {@render tap(tapX,50,50,first+second)}
  {#each [false,true] as isRice (isRice)}
    {@const x=isRice?220:85}
    {@const run=isRice?second:first}
    {@const jig=run*2.7*Math.sin(p*43)}
    <g transform="translate({x+jig} 112) scale(.78 .82)">{@render sieve()}{@render pile(isRice,0,0,47,7,0,.92)}</g>
    {@render drips(x,141,p,isRice?ease(p,.6,.7)-ease(p,.88,1):ease(p,.075,.16)-ease(p,.38,.53))}
  {/each}
{/snippet}
{#snippet soak()}
  {@const pour=part(p,.025,.63)}
  {@const water=ease(pour,.21,.76)}
  <g transform="translate(152 123) scale(1.16 1.03)">{@render bowl()}</g>
  {@render pile(true,152,125,62,11,ease(p,.53,.98)*.24)}
  {@render liquid(152,121,73,14,water)}
  <g opacity={1-ease(pour,.79,.91)}>{@render pourWater(pour,170,121)}</g>
  {#if p>.52}<g opacity={ease(p,.52,.65)}>{@render clock(254,63,'15 min',part(p,.6,.98))}</g>{/if}
{/snippet}
<!-- Two separate sieves keep the lentils out of the rice. Each grain follows its tipping vessel before falling. -->
{#snippet drain(isRice:boolean)}
  {@const t=isRice?part(p,.51,.98):part(p,.015,.47)}
  {@const x=isRice?223:86}
  {@const lipX=x+8}
  {@const rim=34}
  {@const water=1-ease(t,.20,.71)}
  {@const flow=ease(t,.17,.28)-ease(t,.64,.77)}
  <g transform="translate({x} 117) scale(.75 .78)">{@render sieve()}</g>
  {#if t<1}
    <g transform={tipPose(t,lipX,62,rim,isRice?71:65)} opacity={1-ease(t,.81,1)}>
      {#if isRice}{@render bowl()}{:else}{@render pot('#7f7961')}{/if}
    </g>
  {/if}
  {#if flow>0}<path d="M{lipX} 62 Q{x+17} 85 {x} 117" stroke="#9abdc2" fill="none" stroke-width={5.5*flow}/>{/if}
  {#each isRice?rice:lentils as s (s.i)}
    <g transform="{feedPose(t,lipX,62,rim,s.x,s.y,s.i/(isRice?58:43),x+34*s.x,117+4.9*s.y)} rotate({s.angle}) scale(.71)">{@render seed(isRice,s.i,isRice?.18:.76)}</g>
  {/each}
  {#if water>0}
    <g transform={tipPose(t,lipX,62,rim,isRice?71:65)}><ellipse cx={30*(1-water)} rx={58*water} ry={12*water} fill="#a2cacf" fill-opacity=".56" stroke="none"/></g>
  {/if}
  {@render drips(x,146,p,ease(t,.27,.39)-ease(t,.76,.98))}
{/snippet}

{#if step===1}{@render sorting()}
{:else if step===2}{@render rinse()}
{:else if step===3}{@render soak()}
{:else if step===6}
  {@render basin()}{@render drain(false)}{@render drain(true)}
  {#if p>.37}{@render sprinkle(part(p,.37,.67),84,116,'#fff9e6')}{/if}
{/if}
