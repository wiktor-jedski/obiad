<svelte:options namespace="svg" />

<script lang="ts">
  import MangoChowFruit from './MangoChowFruit.svelte';
  import MangoChowAromatics from './MangoChowAromatics.svelte';
  import { pile, bite, dish, garnish } from './MangoChowFood.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { lime, limeHalf } from './ThaiSteamedFishFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { board, bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  let {step,progress:p}: {step:number;progress:number} = $props();
  const id = $props.id();
  const portion = [1,2,6,7,3,4,9,10];
  const plated = [[-23,-6],[-5,-10],[-15,5],[2,3],[14,-7],[30,-4],[20,5],[3,-17]];
  // Two spoonfuls trade places; the rest of the chow stays in the bowl.
  const turned = [3,1,2,0,4,9,14,7,8,5,10,11,12,13,6];
</script>

{#snippet smallBoard()}
  <g transform="translate(-12 5) scale(.71 .90)">{@render board()}</g>
{/snippet}

<g stroke="#42382b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step<=2}
    <MangoChowFruit {step} progress={p}/>
  {:else if step<=4}
    <MangoChowAromatics {step} progress={p}/>
  {:else if step===5}
    {@const rub = part(p,.12,.76)*4}
    {@const push = (1-Math.cos(2*Math.PI*rub))/2}
    {@const enter = ease(p,.015,.12)}
    {@const back = ease(p,.78,.96)}
    {@render smallBoard()}
    <g transform="translate(230 141) scale(.98)">{@render dish(4)}</g>
    <g transform="translate({103+56*back} {15-40*back}) rotate({10*back} 118 92) scale(.72)" opacity={1-back}><BoxGrater/></g>
    {#each [0,2,4,6,8,10,12,14] as host,n (host)}
      {@const fall = part(rub,Math.floor(n/2)+.18+(n%2)*.21,Math.floor(n/2)+.70+(n%2)*.21)}
      {#if fall>0}<g transform="translate({mix(218+3*(n%3),230+.98*(pile[host][0]-3),fall)} {mix(116,141+.98*(pile[host][1]-2),fall*fall)}) rotate({mix(110,17*host,fall)})">{@render garnish(3,host)}</g>{/if}
    {/each}
    <!-- Move along the angled perforated face; streaks remain after each pass. -->
    <g transform="translate({mix(mix(91,220-11*push,enter),91,back)} {mix(mix(117,53+39*push,enter)-17*Math.sin(Math.PI*enter),117,back)-14*Math.sin(Math.PI*back)}) rotate({-14+16*push}) scale(.89)">
      {@render lime(Math.min(1,(Math.floor(rub)+ease(rub%1,0,.5))/4))}
    </g>
  {:else if step===6}
    {@const split = ease(p,.156,.27)}
    {@const reveal = ease(p,.186,.29)}
    {@const wet = .52*ease(p,.444,.552)+.48*ease(p,.764,.866)}
    {@render smallBoard()}
    <g transform="translate(230 141) scale(.98)">
      {@render bowl()}
      {#if wet>0}<ellipse cy="1" rx={54*wet} ry={9*wet} fill="#c6b569" stroke="none" />{/if}
      {#each pile as pos,i (pos)}
        <g transform="translate({pos[0]} {pos[1]})">
          {@render bite(i,5)}
          {#if i%3!==1}<path d="M-6 -5 l4 -1" stroke="#fff4ae" stroke-width="1.5" opacity={wet}/>{/if}
        </g>
      {/each}
    </g>
    {#each [-1,1] as side,h (side)}
      {@const start = h===0?.285:.625}
      {@const t = part(p,start,start+.345)}
      {@const lift = ease(t,.025,.40)-ease(t,.785,1)}
      {@const pulses = part(t,.40,.77)*2}
      {@const squash = (1-Math.cos(2*Math.PI*pulses))/2}
      {@const x = mix(91+side*25*split,222+14*h,lift)}
      {@const y = mix(117+side*10*split,79,lift)-12*Math.sin(Math.PI*lift)}
      <defs><clipPath id="{id}-lime-{h}"><rect x="-28" y={side<0?-28:0} width="57" height="28" /></clipPath></defs>
      {#if reveal<1}<g transform="translate({x} {y}) rotate(-14) scale(.89)" opacity={1-reveal}><g clip-path="url(#{id}-lime-{h})">{@render lime(1)}</g></g>{/if}
      {#if t>.4 && t<.9}
        {#each [0,1,2,3,4,5] as n (n)}
          {@const begin = .419+Math.floor(n/3)*.182+(n%3)*.022}
          {@const drop = part(t,begin,begin+.145)}
          {#if drop>0 && drop<1}
            <path d="M{x+(n%3-1)*3*drop} {mix(87,135,drop*drop)} q-2 5 -1 8" stroke="#e6ed96" stroke-width="3" fill="none" />
          {/if}
        {/each}
      {/if}
      {#if reveal>0}<g transform="translate({x} {y}) rotate({side*14+155*lift}) scale({.89*(1-.28*squash)} {.89*(1+.07*squash)})" opacity={reveal}>{@render limeHalf(true)}</g>{/if}
    {/each}
    {#if p<.285}
      {@const press = ease(p,.04,.156)-ease(p,.177,.276)}
      <g opacity={1-ease(p,.215,.285)}><ChefKnife transform={`translate(${94+11*press} ${116-42*(1-press)}) rotate(-14) scale(.82)`}/></g>
    {/if}
  {:else if step===7}
    {@const center = ease(p,0,.14)}
    {@const x = mix(230,160,center)}
    {@const scale = mix(.98,1.10,center)}
    {@const toss = part(p,.48,.92)*2}
    {@const pass = Math.min(1,Math.floor(toss))}
    {@const sweep = ease(toss-pass,.12,.80)}
    {@const lift = Math.sin(Math.PI*sweep)}
    <g transform="translate({x} 141) scale({scale})">
      {@render bowl()}
      <ellipse cy="1" rx="54" ry="9" fill="#c6b569" stroke="none" />
      {#if p>.40 && p<.99}
        {@const inBowl = ease(p,.4,.48)-ease(p,.92,.99)}
        <g opacity={inBowl}><WoodenSpoon x={mix(-36,27,pass?1-sweep:sweep)} y={-1-19*lift-38*(1-inBowl)} angle={31+(pass?-21:21)*lift}/></g>
      {/if}
      {#each pile as pos,i (pos)}
        {@const turn = turned[i]===i ? 0 : ease(toss-(pos[0]<0?0:1),.12,.80)}
        {@const arc = Math.sin(Math.PI*turn)}
        <g transform="translate({mix(pos[0],pile[turned[i]][0],turn)} {mix(pos[1],pile[turned[i]][1],turn)-19*arc}) rotate({(i%2?25:-19)*arc})">
          {@render bite(i,6)}
          {#if i%2}<circle cx="3" cy="-4" r=".95" fill="#53433a" stroke="none" opacity={ease(p,.30,.445)} />{/if}
        </g>
      {/each}
    </g>
    {#each [false,true] as pepper (pepper)}
      {@const t = part(p,pepper?.244:.09,pepper?.51:.353)}
      {@const cx = pepper?184:137}
      {@const show = ease(t,0,.14)-ease(t,.78,1)}
      {#if show>0}<g opacity={show} transform="translate(0 {-12*(1-show)})">{@render shaker(cx,pepper,t)}</g>{/if}
      {#each [0,1,2,3,4,5,6,7] as n (n)}
        {@const fall = part(t,.15+n*.07,.39+n*.07)}
        {#if fall>0 && fall<1}<circle cx={cx+(n%3-1)*2+fall*(n%2?8:-6)} cy={mix(64,130,fall*fall)} r={pepper?1.65:1.75} fill={pepper?'#554133':'#fff4d9'} stroke="none" />{/if}
      {/each}
    {/each}
  {:else if step===8}
    {@const ready = ease(p,.01,.17)}
    {@const present = ease(p,.845,.99)}
    {@const bx = mix(160,77,ready)-22*present}
    {@const by = mix(141,125,ready)-23*present}
    {@const bs = mix(1.10,.88,ready)-.17*present}
    {@const px = 239-34*present}
    {@const py = 152+3*present}
    {@const ps = .84+.36*present}
    <g transform="translate({bx} {by}) scale({bs})">{@render bowl()}<ellipse cy="1" rx="54" ry="9" fill="#c6b569" stroke="none" /></g>
    <g opacity={ready} transform="translate({px+47*(1-ready)} {py}) scale({ps})">{@render plate()}</g>
    {#each [0,1] as scoop (scoop)}
      {@const t = part(p,.168+.33*scoop,.168+.33*scoop+.33)}
      {@const enter = ease(t,0,.20)}
      {@const carry = ease(t,.30,.67)}
      {@const leave = ease(t,.85,1)}
      <g opacity={enter*(1-leave)} transform="translate({mix(bx+bs*(scoop?25:-15),px+ps*(scoop?10:-12),carry)+26*leave} {mix(by-6,py-26,carry)-32*Math.sin(Math.PI*carry)-36*(1-enter)-22*leave}) rotate({47*ease(t,.65,.82)-8}) scale(1.08)">{@render spoon()}</g>
    {/each}
    {#each pile as pos,i (pos)}
      {@const source = turned.indexOf(i)}
      {@const n = portion.indexOf(i)}
      {@const scoop = n>=4?1:0}
      {@const t = n>=0?part(p,.168+.33*scoop,.168+.33*scoop+.33):0}
      {@const load = ease(t,.18,.30)}
      {@const carry = ease(t,.30,.67)}
      {@const drop = ease(t,.685+(n%4)*.018,.86+(n%4)*.018)}
      {@const cluster = n%4}
      {@const sx = bx+bs*mix(pos[0],(scoop?25:-15)+(cluster%2?5:-5),load)}
      {@const sy = by+bs*mix(pos[1],-9-Math.floor(cluster/2)*4,load)}
      {@const tx = px+ps*((scoop?10:-12)+(cluster%2?5:-5))}
      {@const ty = py-29-Math.floor(cluster/2)*4}
      <g transform="translate({mix(mix(sx,tx,carry),px+ps*(plated[n]?.[0]??0),drop)} {mix(mix(sy,ty,carry)-32*Math.sin(Math.PI*carry),py+ps*(plated[n]?.[1]??0),drop)}) scale({mix(bs,ps,drop)}) rotate({16*Math.sin(Math.PI*drop)})">
        {@render bite(source,7)}
      </g>
    {/each}
  {/if}
</g>
