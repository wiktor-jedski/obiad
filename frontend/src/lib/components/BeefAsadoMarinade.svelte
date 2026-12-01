<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { bay, cupPour, stream } from './OssobucoFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { film } from './BrownStewChickenFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { lemonSqueeze } from './TarbesSaladFood.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { seasoning, joint, marinade } from './BeefAsadoFood.svelte';
  let {step, progress:p, id}:{step:number;progress:number;id:string}=$props();
  const liquids=[{from:.32,to:.46,color:'#51372e',level:6/16},{from:.58,to:.76,color:'#bd4d33',level:1}];
  const herbs=Array.from({length:24},(_,i)=>{const a=i*2.4,r=Math.sqrt((i+.6)/24);return {i,u:r*Math.cos(a),v:r*Math.sin(a)};});
</script>

{#if step===2}
  {@const stir=ease(p,.75,.93)}
  {@const angle=4*Math.PI*stir}
  {@const soy=ease(p,.353,.437)}
  {@const tomato=ease(p,.618,.724)}
  {@const juice=ease(p,.235,.293)}
  {@const quantity=.12*juice+.28*soy+.08*ease(p,.49,.56)+.52*tomato}
  {@const away=ease(p,.16,.22)}
  <g transform="translate(162 128) scale(1.34 1.05)">{@render bowl()}
    <ellipse rx={63*Math.sqrt(quantity)} ry={13.5*Math.sqrt(quantity)} fill={soy>.15?'#5c392e':'#f1db90'} stroke="none"/>
    <ellipse cx={10*(1-stir)} rx={63*Math.sqrt(tomato)*(.79+.21*stir)} ry={13.5*Math.sqrt(tomato)} fill={marinade} stroke="none"/>
    {#if tomato>0 && stir<1}<path d="M-25 -5q25 -9 48 -1t21 7q-14 3 -32 -.5" fill="none" stroke="#c55b39" stroke-width="3" opacity={tomato*(1-stir)}/>{/if}
  </g>
  {#if away<1}<g transform="translate({74-50*away} {57-35*away}) rotate({25*ease(p,.01,.09)}) scale(.57 .70)" opacity={1-away}>{@render plate()}</g>{/if}
  {#each herbs as h (h.i)}
    {@const at=.018+h.i*.0027}
    {@const slide=ease(p,at,at+.054)}
    {@const drop=part(p,at+.054,at+.135)}
    {@const u=h.i<4?[-.71,.66,-.48,.57][h.i]:h.u*.85}
    {@const v=h.i<4?[.18,-.34,-.6,.6][h.i]:h.v*.85}
    {@const x=mix(mix(74+25*h.u,105,slide),162+79*(u*Math.cos(angle)-v*Math.sin(angle)),drop)}
    {@const y=mix(mix(56+6*h.v,67,slide),128+13*(v*Math.cos(angle)+u*Math.sin(angle)),drop*drop)}
    <g transform="translate({x} {y}) rotate({h.i*37+angle*13})">{#if h.i<4}<g transform="scale(.7)">{@render bay()}</g>{:else}<path d="m-1.6 -.4 .9 -1.6 2.3 .8 .3 1.4 -1.7 .9Z" fill="#503d31" stroke="none"/>{/if}</g>
  {/each}
  {#if p>=.194 && p<.32}{@render lemonSqueeze(part(p,.194,.32),153,62,127,.77)}{/if}
  {#each liquids as l (l.from)}{#if p>=l.from && p<l.to}
    {@const t=part(p,l.from,l.to)}
    <g opacity={Math.min(1,11*t,12*(1-t))}>{@render cupPour(t,178,65,161,128,l.color,l.level,.82)}</g>
  {/if}{/each}
  {#if p>=.46 && p<.58}
    {@const t=part(p,.46,.58)}
    {@const emptied=ease(t,.32,.71)}
    <g opacity={Math.min(1,9*t,9*(1-t))}>
      {@render stream(169,85,162,128,'#e6daab',3.6,ease(t,.30,.40)-ease(t,.66,.76))}
      <g transform="translate(179 82) rotate({-27*ease(t,.18,.36)})">
        {@render spoon()}<ellipse rx={11*(1-emptied)} ry={4*(1-emptied)} transform="rotate(-21)" fill="#e6daab" stroke="none"/>
      </g>
    </g>
  {/if}
  {#if p>.72 && p<.99}
    {@const dip=ease(p,.72,.765)-ease(p,.93,.99)}
    <g opacity={Math.min(1,4*dip)}><WoodenSpoon x={162+55*Math.cos(angle)} y={126+8*Math.sin(angle)-45*(1-dip)} angle={24-7*Math.sin(angle)}/></g>
  {/if}
{:else if step===3}
  {@const down=ease(p,.045,.18)}
  {@const turn=ease(p,.20,.43)}
  {@const lift=Math.sin(Math.PI*turn)}
  {@const cover=ease(p,.47,.63)}
  {@const reveal=ease(p,.58,.73)}
  {@const store=ease(p,.64,.82)}
  {@const shut=ease(p,.83,.94)}
  {@const size=mix(1.12,.62,store)}
  {#if reveal>0}
    <defs>
      <g id="{id}-fridge">{@render fridge()}</g>
      <clipPath id="{id}-cabinet"><rect x="153" y="10" width="123" height="180"/></clipPath>
      <clipPath id="{id}-inner-door"><rect x="276" y="58" width="36" height="128"/></clipPath>
    </defs>
    <g transform="translate({52*(1-reveal)} 0)" opacity={reveal}>
      <use href="#{id}-fridge" clip-path="url(#{id}-cabinet)"/>
      {#if shut<.35}<g transform="translate(276 0) scale({1-shut/.35} 1) translate(-276 0)"><use href="#{id}-fridge" clip-path="url(#{id}-inner-door)"/></g>{/if}
    </g>
  {/if}
  <g transform="translate({mix(145,216,store)} {mix(128,105,store)-13*Math.sin(Math.PI*store)}) scale({size})">
    {@render bowl()}<ellipse rx="63" ry="13.5" fill={marinade} stroke="none"/>{@render seasoning(1,turn*.65)}
    <g transform="translate(0 {-47+45*down-17*lift}) rotate({-5*lift}) scale(.65 {.67*(.21+.79*Math.abs(Math.cos(Math.PI*turn)))})">{@render joint(id,ease(p,.135,.36),0,turn<.5)}</g>
    <path d="M-54 7q8 6 22 5m47 -.2q17 2 32 -4" stroke="#c16d42" fill="none" stroke-width="2" opacity={down}/>
    {#if p<.49}<g transform="translate({9+8*lift+31*ease(p,.43,.49)} {-54+45*down-17*lift-33*ease(p,.43,.49)}) scale(.83)" opacity={1-ease(p,.44,.49)}>{@render tongs(.13+.8*ease(p,.425,.47))}</g>{/if}
    {#if cover>0}<g transform="translate({-29*(1-cover)} {-48*(1-cover)})" opacity={Math.min(1,4*cover)}>{@render film()}</g>{/if}
  </g>
  {#if shut>.35}
    <g transform="translate(276 0) scale({(shut-.35)/.65} 1)">
      <path d="M-117 64q0-4 4-4H-4q4 0 4 4v107q0 4-4 4h-109q-4 0-4-4Z M-106 70v90h87V70Z" fill="#c6d6cc" fill-rule="evenodd"/>
      <rect x="-106" y="70" width="87" height="90" fill="#c4e0df" fill-opacity=".26" stroke="#79918e"/>
      <path d="m-99 94 13 -17m-11 24 6 -8" fill="none" stroke="#edf6f1"/>
      <path d="M-9 80v23" stroke="#728781" stroke-width="4" />
    </g>
  {/if}
  {#if shut>.90}<g opacity={ease(shut,.90,1)}>{@render clock(94,117,'30 min',part(p,.94,1))}</g>{/if}
{/if}
