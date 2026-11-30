<svelte:options namespace="svg" />

<script lang="ts">
  import { bream, fishX, rows, fishScale, workBoard } from './BakedGiltheadBreamFood.svelte';
  import { shower, towel } from './RatatouilleFood.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { bowl } from './KitchenWok.svelte';
  import { part, ease, mix } from './ZucchiniKitchen.svelte';

  let {step, progress:p, id}:{step:number; progress:number; id:string} = $props();
  const dishX=48, dishY=58;
</script>

{#snippet rinse()}
  {@const t=part(p,.035,.94)*2}
  {@const i=Math.min(1,Math.floor(t))}
  {@const f=t-i}
  {@const out=ease(f,.08,.42)}
  {@const into=ease(f,.43,.58)}
  {@const back=ease(f,.58,.89)}
  {@const next=ease(f,.91,1)}
  {@const targetX=fishX+fishScale*mix(-55+101*out,17-49*back,into)}
  {@const x=mix(targetX,i===0?fishX-55*fishScale:81,next)+3}
  {@const targetY=rows[i]+fishScale*mix(-6,18,into)}
  {@const height=mix(rows[i]-53,i===0?rows[1]-53:42,next)}
  {@const water=ease(f,0,.065)-ease(f,.90,.96)}
  <g transform="translate(0 44) scale(1 3.04) translate(0 -136)">{@render basin()}</g>
  {#each rows as y,j (y)}
    {@const phase=t-j}
    <g transform="translate({fishX} {y}) scale({fishScale})">
      {@render bream(id,{wet:ease(phase,.08,.42),wetInside:ease(phase,.58,.89),open:ease(phase,.42,.55)-ease(phase,.91,1)})}
    </g>
  {/each}
  <path d="M24 64 Q25 -4 73 18 T{x-31} {height-7}" stroke="#627d82" stroke-width="6" fill="none"/>
  <path d="M24 64 Q25 -4 73 18 T{x-31} {height-7}" stroke="#b4c6c5" stroke-width="3" fill="none"/>
  {@render shower(x,height,targetY-height-12,water*.86)}
{/snippet}

{#snippet paper(wet:number)}
  {@render towel(wet)}
  <g stroke="#d5cbb6" stroke-width="1.1" fill="none">
    <path d="M-34 -11 l3 2 -1 3 m12 -5 3 2 -1 3 m12 -5 3 2 -1 3 m12 -5 3 2 -1 3 m12 -5 3 2 -1 3 M-29 1 l3 2 -1 3 m12 -5 3 2 -1 3 m12 -5 3 2 -1 3"/>
  </g>
{/snippet}

{#snippet patDry()}
  {@const time=part(p,.035,.965)*2}
  {@render workBoard()}
  {#each rows as y,i (y)}
    {@const f=time-i}
    {@const pat1=ease(f,.02,.15)-ease(f,.2,.3)}
    {@const pat2=ease(f,.30,.40)-ease(f,.45,.53)}
    {@const fold=ease(f,.50,.66)}
    {@const tuck=ease(f,.63,.77)-ease(f,.82,.94)}
    {@const depart=ease(f,.85,1)}
    {@const x=mix(-34+58*ease(f,.22,.33),-10,fold)}
    {@const ty=mix(-37+31*(pat1+pat2),37-16*tuck,fold)-20*depart}
    {#snippet clothAtFish()}
      <g transform="translate({x+78*depart} {ty}) rotate({-7+31*fold}) scale({.73-.08*fold} {.75-.3*(pat1+pat2)-.35*fold})" opacity={ease(f,-.03,.04)-depart}>
        {@render paper(ease(f,.14,.23))}
      </g>
    {/snippet}
    <g transform="translate({fishX} {y}) scale({fishScale})">
      {#snippet interior()}{#if f>0 && f<1 && fold>=1}{@render clothAtFish()}{/if}{/snippet}
      {@render bream(id,{wet:1,dried:.53*ease(f,.15,.22)+.47*ease(f,.40,.46),wetInside:1-ease(f,.76,.83),open:ease(f,.58,.70)-ease(f,.86,.96)},interior)}
      {#if f>=0 && f<1 && fold<1}{@render clothAtFish()}{/if}
    </g>
  {/each}
{/snippet}

{#snippet season()}
  {@const time=2*part(p,.34,.96)}
  {@const i=Math.min(1,Math.floor(time))}
  {@const f=time-i}
  {@const dip=ease(f,0,.07)}
  {@const travel=ease(f,.08,.26)}
  {@const stroke=ease(f,.26,.56)}
  {@const turn=ease(f,.56,.67)}
  {@const inside=ease(f,.67,.85)}
  {@const away=ease(f,.86,1)}
  {@const tx=fishX+fishScale*mix(-56+109*stroke,17-56*inside,turn)}
  {@const ty=rows[i]+fishScale*mix(-3,19,turn)}
  {@const bx=mix(mix(dishX,tx,travel),dishX,away)}
  {@const by=mix(mix(dishY-16+16*dip,ty,travel)-19*Math.sin(travel*Math.PI),dishY-16,away)-14*Math.sin(away*Math.PI)}
  {@render workBoard()}
  {#each rows as y,j (y)}
    {@const phase=time-j}
    <g transform="translate({fishX} {y}) scale({fishScale})">
      {@render bream(id,{oil:ease(phase,.26,.56),oilInside:ease(phase,.67,.85),open:ease(phase,.55,.65)-ease(phase,.88,.98)})}
    </g>
  {/each}
  <g transform="translate({dishX} {dishY}) scale(.83)">
    {@render bowl('#dbb949',ease(p,.02,.085)*(1-.32*time))}
    {#each [0,1] as kind (kind)}
      {@const drop=part(p,.115+kind*.10,.194+kind*.10)}
      {#each [-13,-7,0,6,13] as x,j (x)}{#if drop>0}
        <circle cx={x} cy={mix(-26,1+(j%3)-1,ease(drop,j*.09,.53+j*.09))} r="1.5" fill={kind?'#61513e':'#f9f0cf'} stroke="none"/>
      {/if}{/each}
    {/each}
  </g>
  {#if p<.115}<g transform="translate({dishX} {dishY}) scale(.64) translate(-159 -120)">{@render oilBottle(3*p)}</g>{/if}
  {#each [0,1] as kind (kind)}
    {@const shake=part(p,.101+kind*.10,.204+kind*.10)}
    {#if shake>0 && shake<1}<g transform="translate({dishX} {dishY-25}) scale(.76) translate(0 -64)" opacity={ease(shake,0,.11)-ease(shake,.83,1)}>{@render shaker(0,!!kind,shake)}</g>{/if}
  {/each}
  {#if p>.31 && p<.99}<g transform="translate({bx} {by}) rotate({13+18*travel+9*Math.sin(stroke*6)}) scale(.65) translate(0 -5)" opacity={ease(p,.31,.34)-ease(p,.955,.99)}>
    {@render brushHead()}<path d="M-10 3 q5 4 9 2 l9 .3" stroke="#c5a255" stroke-width="2.8" fill="none"/>
  </g>{/if}
{/snippet}

{#if step===2}{@render rinse()}{:else if step===3}{@render patDry()}{:else if step===4}{@render season()}{/if}
