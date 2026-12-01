<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon,sieve,bowl,board,ease,part,mix } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { dough } from './PierogiDough.svelte';
  import { cupPour } from './OssobucoFood.svelte';
  import { powderSpoon } from './FlamicheFood.svelte';
  import { crystals } from './IrishStewFood.svelte';
  import { quantity } from './MolassesBakedBeansFood.svelte';
  import { tipPose,feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { dumpling } from './BeefDumplingStewFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const dust=sites(44),shreds=sites(28),spots=[[151,109],[185,108],[221,109],[258,111],[144,143],[184,142],[225,143],[265,143]];
</script>

{#snippet mound(amount:number)}
  {#if amount>0}<g transform="scale({Math.sqrt(amount)} {amount**.65})">
    <path d="M-61 1Q-55 -4 -43 -6Q-36 -14 -24 -11Q-19 -19 -8 -18Q2 -25 10 -20Q20 -18 25 -15Q33 -18 40 -10Q51 -7 60 0Q49 8 29 8Q1 13 -25 9Q-49 10 -61 1Z" fill="#f7edda" stroke="#c5b196" stroke-width="1.3"/>
    <path d="m-38 -.6 8 -3m8 -6 6 -2m11 -4 6 1m5 17 7 -4m15 -1 4 2" fill="none" stroke="#ded0b8" stroke-width="1.7"/>
  </g>{/if}
{/snippet}
{#snippet basin()}
  <g transform="translate(160 135) scale(1.20 .95)">{@render bowl()}</g>
{/snippet}
{#snippet sift()}
  {@const sifted=ease(p,.35,.91)}
  {@const swing=Math.sin(part(p,.33,.92)*Math.PI*13)*(ease(p,.31,.38)-ease(p,.87,.94))}
  {@const lift=ease(p,.91,.985)}
  {@const sx=157+8*swing+52*lift}
  {@render basin()}
  <g transform="translate(160 133) scale(1.08 .87)">{@render mound(sifted)}</g>
  {#if sifted>0 && sifted<1}
    {#each dust as d (d.i)}
      {@const f=(part(p,.35,.91)*3+d.i*.23)%1}
      <ellipse cx={sx+d.x*(31+13*f)} cy={98-5*Math.abs(d.x)+32*f*f} rx="1.35" ry="1.15" opacity={Math.min(1,sifted*10,(1-sifted)*12)*(.45+.55*Math.sin(f*Math.PI))} fill="#f8efdc" stroke="none"/>
    {/each}
  {/if}
  {#if lift<1}<g transform="translate({sx} {70-30*lift}) rotate({swing*4}) scale(.76)" opacity={1-lift}>
    {@render sieve()}<g transform="scale(.88 .78)">{@render mound(1-sifted)}</g>
  </g>{/if}
  {#if p<.17}<g opacity={1-ease(p,.145,.17)}>{@render powderSpoon(part(p,.01,.17),158,61,'#fff6df',true)}{@render quantity(65,49,'1 tsp')}</g>
  {:else if p<.33}<g transform="translate(169 61) scale(.61) translate(-169 -61)">{@render crystals(part(p,.17,.33),169,47,61,17)}</g>{/if}
{/snippet}
{#snippet suet(i:number)}
  <path d="M-5 -1.6l3 -1.3 2 1 4 -.6 .8 2.4 -4 1.1 -3 -1 -2.2 1Z" fill={i%3?'#fff5d8':'#e6d8b8'} stroke="#bca77f" stroke-width=".8"/>
{/snippet}
{#snippet mixing()}
  {@const feed=part(p,.01,.31)}
  {@const stir=part(p,.26,.95)}
  {@const blend=ease(p,.38,.90)}
  {@const wave=Math.sin(stir*5*Math.PI)}
  {@render basin()}
  <g transform="translate(160 133) scale(1.08 .87)">{@render mound(1-blend)}</g>
  {#if feed<1}<g transform={tipPose(Math.min(feed,.81),151,73,33,67)} opacity={1-ease(feed,.81,1)}>{@render plate()}</g>{/if}
  {#each shreds as d (d.i)}
    <g transform={feedPose(feed,151,73,33,d.x,d.y,d.i/(shreds.length-1),160+d.x*(47-26*blend)+7*wave,127+8*d.y-2*blend)} opacity={1-blend}>
      <g transform="rotate({d.angle})">{@render suet(d.i)}</g>
    </g>
  {/each}
  {#if blend>0}<g transform="translate({160+6*wave} {128+2*wave}) scale({blend**.37} {.70*blend**.48})">{@render dough(1-.65*blend,.37*Math.abs(wave),Math.abs(wave)*.36)}</g>{/if}
  {#if p>.31 && p<.53}{@render cupPour(part(p,.31,.53),203,75,183,126,'#a5cfcd',.40,.63)}
  {:else if p>.56 && p<.71}{@render cupPour(part(p,.56,.71),197,75,178,126,'#a5cfcd',.22,.63)}{/if}
  {#if stir>0 && stir<1}
    {@const reach=ease(stir,0,.1)-ease(stir,.85,1)}
    <g opacity={reach}><WoodenSpoon x={158+wave*(34-13*blend)} y={125+7*Math.cos(stir*5*Math.PI)-25*(1-reach)} angle={15-17*wave}/></g>
  {/if}
{/snippet}
{#snippet portions()}
  {@const total=8*part(p,.16,.965)}
  {@const n=Math.min(7,Math.floor(total))}
  {@const f=total-n}
  {@const reach=ease(f,.02,.15)}
  {@const carry=ease(f,.18,.53)}
  {@const release=ease(f,.53,.63)}
  {@const roll=ease(f,.64,.93)}
  {@const back=ease(f,.65,.99)}
  {@const x=mix(69,spots[n][0]-15,carry)}
  {@const y=mix(102,spots[n][1]-8,carry)-31*Math.sin(carry*Math.PI)}
  {@const remain=Math.max(0,1-(n+ease(f,.12,.19))/8)}
  <g transform="translate(87 25) scale(.74 .87)">{@render board()}</g>
  <g transform="translate(67 104) scale(.73 .85)">{@render bowl()}</g>
  {#if remain>0}<g transform="translate(68 103) scale({.70*remain**.45} {.57*remain**.45})">{@render dough(.35)}</g>{/if}
  {#each dust as d (d.i)}<ellipse cx={197+76*d.x} cy={131+28*d.y} rx="2.6" ry="1.25" fill="#f6ecda" stroke="none" opacity={ease(p,.025+.0018*d.i,.07+.0018*d.i)}/>{/each}
  {#if p<.16}{@render powderSpoon(part(p,.01,.16),192,128,'#f8efdb')}{/if}
  {#each spots as s,i (s)}
    {#if i<n}<g transform="translate({s[0]} {s[1]})">{@render dumpling(i)}</g>{/if}
  {/each}
  {#if p>=.16 && total<8}<g transform="translate({mix(x,69,back)} {mix(y+4-16*(1-reach)-18*release,86,back)}) rotate({-21*release}) scale(.82)" opacity={ease(p,.16,.17)}>{@render spoon()}</g>{/if}
  {#if f>=.13}
    <g transform="translate({x+15*roll} {y+8*release-1.6*Math.sin(roll*Math.PI)}) rotate({-10*Math.sin(2*Math.PI*roll)}) scale({ease(f,.13,.20)} {.88+.12*roll})">
      {@render dumpling(n,roll)}
      <g transform="rotate({148*roll})" opacity={1-ease(roll,.78,1)}>
        <path d="m-5 -3 2 1m5 2 1 -1" stroke="#b09a73" stroke-width="1.3"/>
        <path d="m-4 4 2 .8m.6 -2.2 1 .5m4.5 .4 .7 -.4" stroke="#fff4dd" stroke-width="1.5" opacity={ease(roll,0,.24)}/>
      </g>
    </g>
  {/if}
{/snippet}

{#if step===15}{@render sift()}{:else if step===16}{@render mixing()}{:else if step===17}{@render portions()}{/if}
