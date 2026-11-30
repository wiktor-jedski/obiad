<svelte:options namespace="svg" />

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { clock, pan } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { aromatic } from './StuffedPepperWithSpinachSkillet.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { spoon } from './StuffedPepperFood.svelte';
  import { steam } from './PierogiFood.svelte';

  let {step, progress:p}: {step:number;progress:number} = $props();
  const id=$props.id();
  const pieces=sites(29), flakes=sites(21), bubbles=sites(10);
  const red='#bb503b';
  const level=$derived(step===15?0:step===16?ease(p,.225,.795):1);
  const simmer=$derived(step===19?1:step===18?ease(p,.04,.90):0);
  const smooth=$derived(step===19?ease(p,.30,.81):0);
</script>

{#snippet herb(i:number)}
  <path d={i%2 ? 'M-2.8 1.1 Q-2.2 -1.6 2 -1.4 Q1.8 .8 -1.5 1.8Z' : 'M-2.1 -1.4l4 .8-.4 1.4-3.8 -.9Z'} fill={i%3 ? '#828454' : '#69744c'} stroke="#646340" stroke-width=".45" />
{/snippet}

{#snippet surface(cx:number,cy:number,amount:number,reduce:number)}
  {#if amount>0}
    <g transform="translate({cx} {cy+2*reduce}) scale({Math.sqrt(amount)*(1-.035*reduce)} {Math.sqrt(amount)*(1-.085*reduce)})">
      <ellipse rx="81" ry="18.7" fill={`hsl(${10-2*reduce} 55% ${48-4*reduce}%)`} stroke="#a14632" stroke-width="1.15" />
      <path d="M-65 -3q13 -6 22 -6m62 19q17 -1 29 -6m-43 -16q10 -1 16 1" stroke="#e58661" stroke-width="1.45" fill="none" />
    </g>
  {/if}
{/snippet}

{#snippet herbsFromSpoon(t:number)}
  {@const leave=ease(t,.78,1)}
  {#if leave<1}
    <g transform="translate({154+21*leave} {68-35*leave}) rotate({-14+58*ease(t,.1,.38)}) scale(.79)" opacity={1-leave}>
      {@render spoon()}
      {#each flakes as s (s.i)}
        {#if t < .17+s.i*.022}<g transform="translate({9*s.x} {4*s.y-1}) rotate({s.angle}) scale(.83)">{@render herb(s.i)}</g>{/if}
      {/each}
    </g>
  {/if}
  {#each flakes as s (s.i)}
    {@const at=.17+s.i*.022}
    {@const fall=part(t,at,at+.24)}
    {#if fall>0}<g transform="translate({mix(158+s.x*4,160+s.x*56,fall)} {mix(70,113+s.y*14,fall*fall)}) rotate({s.angle+90*fall})">{@render herb(s.i)}</g>{/if}
  {/each}
{/snippet}

{#snippet saucepanSteps()}
  {@const stirring=step===15?part(p,.16,.99):0}
  {@const a=step===19 ? smooth*4.8 : .70*Math.sin(stirring*6*Math.PI)}
  {@render burner(160,182,step===19?0:.76-.37*simmer)}
  {@render pan(160,113,'#73695c')}
  {#if step===15}<g transform={tipPose(Math.min(1,p*1.5),125,58,37,71)}>{@render bowl()}</g>{/if}
  {@render surface(160,113,level,simmer)}
  {#each pieces as s (s.i)}
    {@const x=160+72*(1-.79*smooth)*(s.x*Math.cos(a)-s.y*Math.sin(a))}
    {@const y=113+15*(1-.79*smooth)*(s.x*Math.sin(a)+s.y*Math.cos(a))}
    <g transform={step===15 ? feedPose(Math.min(1,p*1.5),125,58,37,s.x,s.y,s.i/28,x,y) : `translate(${x} ${y+simmer})`}>
      <g transform="rotate({s.angle+32*a}) scale({(.94-.24*level-.12*simmer)*(1-.7*smooth)})" opacity={(1-.41*level-.16*simmer)*(1-smooth)}>{@render aromatic(s.i,.30*(step===15?ease(p,.43,.98):1))}</g>
    </g>
  {/each}
  {#if step===15}
    <g opacity={ease(stirring,0,.06)-ease(stirring,.94,1)}><WoodenSpoon x={160+48*Math.cos(stirring*6*Math.PI)} y={113+12*Math.sin(stirring*6*Math.PI)-14*(1-ease(stirring,0,.06))} angle={26+18*Math.sin(stirring*6*Math.PI)} /></g>
  {:else if step===16}
    {@const tilt=ease(p,.04,.22)-ease(p,.78,.92)}
    {@const head=ease(p,.18,.245)}
    {@const tail=ease(p,.755,.82)}
    {@const leave=ease(p,.86,.99)}
    {@const x=215-51*ease(p,.01,.18)+51*leave}
    {@const y=38+19*ease(p,.01,.18)-19*leave}
    {#if head>tail}<path d="M{x} {mix(y,113,tail)}V{mix(y,113,head)}" fill="none" stroke={red} stroke-width={5+2*Math.sin(Math.PI*level)} />{/if}
    <g transform="translate({x} {y}) rotate({-68*tilt})" opacity={1-leave}>
      <path d="M0 0l11 1 4-6h21l6 8-2 38-34 2Z" fill="#eadac2" stroke="#766453" />
      <path d="M0 0l11 1 4-6h21l-5 8-22 2Z" fill="#f3e7d4" stroke="#766453" stroke-width="1.1" />
      <path d="M7 9l25-1-1 26-21 1Z" fill="#b94837" stroke="none" />
      <path d="M13 18q-1-5 5-4 5-4 7 1 4 7-4 9-7 2-8-6Z" fill="#e88a60" stroke="#7d3c2d" stroke-width="1.1" />
      <path d="m16 13 3 2 4-3m-4 3 1-5" fill="none" stroke="#56704b" stroke-width="1.3" />
      <text x="20" y="32" fill="#fff4dd" stroke="none" text-anchor="middle" font-family="system-ui,sans-serif" font-size="7" font-weight="700">400 g</text>
    </g>
  {:else if step===17}
    {@render seasoning(part(p,0,.30),'salt',133,113,27)}
    {#if p>=.28}{@render seasoning(part(p,.28,.59),'pepper',178,113,35)}{/if}
    {#if p>=.57}{@render herbsFromSpoon(part(p,.57,.99))}{/if}
  {:else if step===18}
    {#each flakes as s (s.i)}<g transform="translate({160+56*s.x+1.5*Math.sin(13*p+s.i)} {114+s.y*14+1.4*simmer}) rotate({s.angle+90+12*simmer})">{@render herb(s.i)}</g>{/each}
    {#each bubbles as s (s.i)}
      {@const f=(p*3+s.i*.132)%1}
      <ellipse cx={160+64*s.x} cy={113+14*s.y} rx={1+3.4*f} ry={.8+1.45*f} fill="none" stroke="#fac08e" stroke-width="1.2" opacity={(1-f)*(.24+.67*simmer)} />
    {/each}
    <g transform="translate(153 95)">{@render steam(p,.40+.43*simmer)}</g>
    {@render clock(246,55,'5 min',p)}
  {:else if step===19}
    {#if smooth<1}
      {#each flakes as s (s.i)}
        <g transform="translate({160+56*(1-smooth)*(s.x*Math.cos(a)-s.y*Math.sin(a))} {115+14*(1-smooth)*(s.x*Math.sin(a)+s.y*Math.cos(a))}) rotate({s.angle+90+38*a})" opacity={1-smooth}>{@render herb(s.i)}</g>
      {/each}
    {/if}
    {@render stickBlender()}
  {/if}
{/snippet}

{#snippet stickBlender()}
  {@const dip=ease(p,.045,.27)}
  {@const lift=ease(p,.84,.97)}
  {@const turn=part(p,.28,.82)}
  {@const x=mix(211,160,dip)+17*Math.sin(4*Math.PI*turn)+43*lift}
  {@const y=mix(82,125,dip)-38*lift}
  <clipPath id="{id}-waterline"><rect width="320" height="115" /></clipPath>
  <g clip-path="url(#{id}-waterline)" opacity={1-lift}>
    <g transform="translate({x} {y}) rotate({27-12*dip+13*lift}) scale(.84)">
      <path d="M-3 -47H3V-10Q11 -9 13 3L8 4 5 1 1 4-4 1-8 3-13 1Q-11 -9-3 -10Z" fill="#b8cbca" stroke="#566a69" stroke-width="1.7" />
      <path d="M-1 -44V-12m-7 9q1-3 5-4" fill="none" stroke="#eff2dd" stroke-width="1.7" />
      <path d="M-6 -44Q-8 -52-7 -59Q-11 -70-10 -86Q-9 -95 1 -95Q12 -94 12 -84L10 -61Q5 -53 6 -44Z" fill="#e6dfc9" stroke="#536363" />
      <path d="M-8 -61Q1 -58 10 -61L7 -52Q1 -49-7 -52Z" fill="#779494" stroke="#536363" stroke-width="1.2" />
      <rect x="-4" y="-85" width="9" height="16" rx="4" fill="#597573" stroke="#455958" />
    </g>
  </g>
  {#if turn>0 && turn<1}
    <path d="M{x-20} 114C{x-24} 108 {x+12} 106 {x+17} 111Q{x+18} 115 {x+7} 115M{x-29} 118Q{x-9} 125 {x+20} 117" fill="none" stroke="#eca77b" stroke-width="2" opacity={Math.sin(Math.PI*turn)} />
  {/if}
{/snippet}

{@render saucepanSteps()}
