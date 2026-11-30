<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import PierogiDough, { dough } from './PierogiDough.svelte';
  import PierogiShaping from './PierogiShaping.svelte';
  import { board, bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { cloth, flour, rounds, pierog, steam } from './PierogiFood.svelte';
  import { filling } from './PierogiWithSauerkrautAndMushroomsPan.svelte';
  import { yolk } from './CarbonaraEggs.svelte';
  import { kettle } from './BeefStewFood.svelte';
  import { stream } from './CarbonaraFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  let { step, progress:p }: { step:number; progress:number }=$props();
  const id=$props.id();
  const crumbs=sites(35);
  const round='M-31 0 A31 21 0 0 1 31 0 C30 17 18 27 0 27 C-17 27 -30 17 -31 0Z';
  const portions=[[-55,-23],[-23,16],[-16,23],[23,55]];
</script>

{#snippet flourWell(yellow:number,wet:number)}
  <g transform="translate(160 126)">
    <path d="M-59 2 Q-56 -3 -46 -6 Q-42 -12 -30 -13 Q-22 -18 -14 -16 Q-6 -13 3 -14 Q11 -13 16 -17 Q29 -17 34 -10 Q47 -9 51 -3 Q59 -1 60 4 Q57 12 19 12 Q-20 16 -48 9Z" fill={`hsl(43 75% ${94-yellow*8-wet*5}%)`} stroke="#b6a384" stroke-width="1.5" />
    <path d="M-32 -6 q8 -5 16 -4 M11 -10 q10 -4 17 1 M-48 1 l9 -3" fill="none" stroke="#d5c6a9" stroke-width="1.5" />
    {#each crumbs as s (s.i)}
      <path d="M-3.5 .4 q.7 -3 3.8 -3.4 l3.6 1.8 .3 2 -4.5 .9Z" transform="translate({51*s.x} {9*s.y-1}) rotate({s.angle}) scale({.7+.3*wet})" fill={s.i%3?'#d9b677':'#f1d292'} stroke="none" opacity={yellow*(1-.38*wet)} />
    {/each}
    {#if wet>0}<g transform="translate(-4 0) scale({.98*wet} {.53*wet})">{@render dough(1)}</g>{/if}
  </g>
{/snippet}
{#snippet yolkMix()}
  {@const drop=ease(p,.12,.33)}
  {@const stir=part(p,.36,.95)}
  {@const a=stir*12.566}
  {@const blended=ease(stir,.02,.94)}
  <g transform="translate(160 129)">{@render bowl()}</g>
  {@render flourWell(blended,0)}
  {#if p<.44}<g transform="translate({126-40*ease(p,.31,.44)} {74-31*ease(p,.31,.44)}) rotate({-24*ease(p,.04,.14)}) scale(.89)" opacity={1-ease(p,.32,.44)}>{@render spoon()}</g>{/if}
  {#if blended<1}
    <g transform="translate({mix(126,159,drop)} {mix(71,119,drop*drop)}) scale({1+blended*.72} {1-blended*.45})" opacity={1-blended}>{@render yolk(0,0,1.3)}</g>
  {/if}
  {#if stir>0 && stir<1}
    <path d="M127 124 Q137 134 159 132 T184 120" fill="none" stroke="#dcab58" stroke-width="3" opacity={Math.sin(blended*Math.PI)} />
    <g opacity={Math.min(1,stir*10,(1-stir)*10)}><WoodenSpoon x={158+28*Math.sin(a)} y={122-5*Math.cos(a)} angle={22+10*Math.sin(a)} /></g>
  {/if}
{/snippet}
{#snippet hotWater()}
  {@const cool=1-ease(p,.025,.23)}
  {@const tip=ease(p,.21,.38)-ease(p,.78,.9)}
  {@const leave=ease(p,.84,.99)}
  {@const wet=ease(p,.38,.84)}
  {@const turn=part(p,.28,.97)*12.566}
  <g transform="translate(160 129)">{@render bowl()}</g>
  {@render flourWell(1,wet)}
  <g transform="translate({195+110*leave} {65-30*leave}) scale(.68) rotate({-43*tip}) translate(66 42)" opacity={1-leave}>
    {@render kettle(.74-.39*wet,.9*cool,p,id+'-kettle',tip)}
  </g>
  {@render stream('M195 65 Q184 75 178 122',.34,.83,p,'#8fbcc7',4.4)}
  <g transform="translate(174 111)">{@render steam(p,wet*.3)}</g>
  {#if p>.2 && p<.995}<g opacity={ease(p,.2,.29)-ease(p,.94,.995)}><WoodenSpoon x={149+22*Math.sin(turn)} y={122-6*Math.cos(turn)} angle={-26+9*Math.sin(turn)} /></g>{/if}
{/snippet}
{#snippet half(side:number,apart:number)}
  <g clip-path="url(#{id}-half{side})">{@render dough(0)}</g>
  {#if apart>0}
    <g transform="scale({-side*apart} 1)">
      <path d="M0 -31 Q13 -26 13 -4 Q13 11 0 18 Q-3 10 -2 -5 Q-3 -19 0 -31Z" fill="#fbe9bf" stroke="#c6a87c" stroke-width="1.3" />
      <g fill="#c6a16c" stroke="none"><ellipse cx="4" cy="-20" rx="1.3" ry="1.6" /><ellipse cx="8" cy="-8" rx="1.6" ry="2.3" /><ellipse cx="3" cy="1" rx="1.4" ry="1.6" /><circle cx="7" cy="8" r="1.6" /></g>
    </g>
  {/if}
{/snippet}
{#snippet kneadAndCheck()}
  {#if p<.62}<PierogiDough step={10} progress={part(p,0,.62)} />
  {:else}
    {@const cut=ease(p,.66,.80)-ease(p,.81,.94)}
    {@const apart=ease(p,.8,.98)}
    {@render board()}
    {#each [-1,1] as side (side)}
      <g transform="translate({160+side*15*apart} 127)">{@render half(side,apart)}</g>
    {/each}
    <g opacity={ease(p,.62,.66)-ease(p,.9,.98)}><ChefKnife transform="translate(160 {83+63*cut}) rotate({-42-49*cut}) scale(.74) translate(48 22)" /></g>
  {/if}
{/snippet}
{#snippet portionDough()}
  {@const t=2*part(p,.035,.43)}
  {@const n=Math.min(1,Math.floor(t))}
  {@const f=t-n}
  {@const down=ease(f,.04,.5)-ease(f,.59,.84)}
  {@const cover=ease(p,.80,.98)}
  {@render board()}
  <g transform="translate(256 57) scale(.48)">{@render bowl()}</g>
  {#each portions as [left,right],i (left)}
    {@const side=i<2?-1:1}
    {@const middle=(left+right)/2}
    {@const move=i===0?0:ease(p,.44+(i-1)*.09,.63+(i-1)*.09)}
    {@const split=ease(t,i<2?.5:1.5,i<2?.92:1.92)}
    {@const x=160+15*side+middle+(i%2?3:-3)*split}
    <clipPath id="{id}-quarter{i}"><rect x={left} y="-35" width={right-left} height="58" /></clipPath>
    <g transform="translate({mix(x,246+6*i,move)} {mix(127,66,move)-29*Math.sin(Math.PI*move)}) scale({1-.45*move}) translate({-middle} 0)">
      <g clip-path="url(#{id}-quarter{i})">{@render half(side,1)}</g>
      {#if split>0}<path d="M{side*23} -26 v41" stroke="#b89971" stroke-width="1.5" opacity={split} />{/if}
    </g>
  {/each}
  <clipPath id="{id}-bowl-front"><path d="M221 57 Q256 76 291 57 V86 H221Z" /></clipPath>
  <g clip-path="url(#{id}-bowl-front)"><g transform="translate(256 57) scale(.48)">{@render bowl()}</g></g>
  {#if p<.48}<g opacity={1-ease(p,.43,.48)}><ChefKnife transform="translate({mix(122,198,n+ease(f,.84,1)*(1-n))} {82+63*down}) rotate({-42-49*down}) scale(.74) translate(48 22)" /></g>{/if}
  <g transform="translate(256 {mix(30,57,cover)}) scale(.60 .66)" opacity={cover}>{@render cloth()}</g>
{/snippet}
{#snippet fillRounds()}
  {@const t=part(p,.01,.97)*3}
  {@const n=Math.min(2,Math.floor(t))}
  {@const f=t-n}
  {@const over=ease(f,.17,.55)-ease(f,.76,.99)}
  {@const drop=ease(f,.56,.67)}
  {@const y=mix(62,107,over)-Math.sin(over*Math.PI)*20+10*(ease(f,.51,.63)-ease(f,.68,.77))}
  {@render board()}{@render flour()}
  {#each rounds as x,i (x)}<g transform="translate({x} 122)"><path d={round} fill="#f1dab0" />{#if i<n || (i===n && f>=.67)}<g transform="translate(0 -3)">{@render filling()}</g>{/if}</g>{/each}
  <g transform="translate(64 65) scale(.52)">{@render bowl()}
    {#each [-31,-11,11,30] as x,i (x)}<g transform="translate({x} {i%2*4-2}) scale({1.27-.13*(n+Number(f>.15))})">{@render filling()}</g>{/each}
  </g>
  <g opacity={1-ease(p,.95,1)} transform="translate({mix(64,rounds[n],over)} {y}) rotate({-32*(ease(f,.53,.66)-ease(f,.69,.8))}) scale(.8)">{@render spoon()}</g>
  {#if f>.145 && f<.67}<g transform="translate({mix(64,rounds[n],over)} {mix(y-3,119,drop)}) scale({.95+.05*drop})">{@render filling()}</g>{/if}
{/snippet}
{#snippet foldAndSeal()}
  {#if p<.55}
    {@render board()}{@render flour()}
    {#each rounds as x,i (x)}
      {@const fold=ease(part(p,0,.55)*3-i,.06,.91)}
      {@const y=mix(27,-25,fold)}
      <g transform="translate({x} 122)">
        {@render pierog(fold,0,0)}
        <mask id="{id}-fold{i}" maskUnits="userSpaceOnUse" x="-20" y="-19" width="40" height="34"><rect x="-20" y="-19" width="40" height="34" fill="white" stroke="none" />
          {#if y<0}<path d="M-31 0 C-30 {y*.63} -17 {y} 0 {y} C18 {y} 30 {y*.63} 31 0 Q17 {7*fold} 0 {5*fold} Q-17 {8*fold} -31 0Z" fill="black" stroke="black" />{/if}
        </mask>
        {#if fold<.99}<g mask="url(#{id}-fold{i})"><g transform="translate(0 -3)">{@render filling()}</g></g>{/if}
      </g>
    {/each}
  {:else}
    {@render board()}{@render flour()}
    {#each rounds as x,i (x)}
      {@const seal=ease(part(p,.55,.98)*3-i,.05,.95)}
      <g transform="translate({x} 122)">{@render pierog(1,seal,0)}</g>
    {/each}
  {/if}
{/snippet}

{#if step===17 || step===18}
  <defs>{#each [-1,1] as side (side)}<clipPath id="{id}-half{side}"><rect x={side===1?0:-54} y="-35" width="54" height="58" /></clipPath>{/each}</defs>
{/if}
{#if step===15}{@render yolkMix()}
{:else if step===16}{@render hotWater()}
{:else if step===17}{@render kneadAndCheck()}
{:else if step===18}{@render portionDough()}
{:else if step===21}{@render fillRounds()}
{:else if step===22}{@render foldAndSeal()}
{:else if step===23}
  {@const cover=ease(p,.54,.97)}
  <PierogiShaping step={17} progress={Math.min(.53,p)} />
  <g transform="translate({mix(192,157,cover)} {mix(37,118,cover)}) rotate({8*(1-cover)}) scale(1.43 1.65)" opacity={ease(p,.54,.66)}>{@render cloth()}</g>
{/if}
