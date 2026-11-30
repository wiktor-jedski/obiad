<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { bowl as prepBowl } from './KitchenWok.svelte';
  import { plate } from './PierogiFood.svelte';
  import { bowl, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { crown, smoothSurface, puree } from './BroccoliCreamSoupFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const bowls = [{x:240,y:95,size:.72},{x:207,y:143,size:.97}];
  const chives = Array.from({length: 14},(_,i) => {
    const r = Math.sqrt((i+.6)/14), a = i*2.40;
    return { x: 52*r*Math.cos(a), y: 10*r*Math.sin(a), a: i*37%145-72 };
  });
  const trips = $derived(part(p,.01,.98)*2);
  const k = $derived(Math.min(1,Math.floor(trips)));
  const t = $derived(trips-k);
  const pour = $derived(ease(t,.66,.85));
</script>

<clipPath id="{id}-rim"><ellipse rx="60" ry="14.9" /></clipPath>

{#snippet soupAtLevel(amount:number)}
  {#if amount>0}
    <g clip-path="url(#{id}-rim)">
      <g transform="translate(0 {29.8*(1-amount)})">{@render smoothSurface(1)}</g>
    </g>
  {/if}
{/snippet}

{#snippet brothPot()}
  {@const scooped = k+ease(t,.14,.23)}
  <g transform="translate(80 107) scale(.79) translate(-160 -112)">
    <SoupVessel fill="#837557" />
    <g transform="translate(160 112)">{@render soupAtLevel(1-.34*scooped)}</g>
  </g>
{/snippet}

{#snippet ladle()}
  {@const target = bowls[k]}
  {@const dip = ease(t,.015,.15)}
  {@const lift = ease(t,.21,.38)}
  {@const carry = ease(t,.34,.64)}
  {@const back = ease(t,.85,1)}
  {@const x = mix(mix(mix(98,80,dip),target.x-9,carry),98,back)}
  {@const y = mix(mix(mix(71,107+4*k,dip)-42*lift,target.y-29,carry),71,back)}
  {@const tilt = 48*(ease(t,.63,.77)-ease(t,.81,.94))}
  {@const flow = ease(t,.65,.71)-ease(t,.81,.85)}
  {@const wet = ease(t,.14,.21)*(1-pour)}
  {@const lipX = x+14*Math.cos(tilt*Math.PI/180)}
  {@const lipY = y+14*Math.sin(tilt*Math.PI/180)}
  {@const landingY = target.y+13*target.size*(1-pour)}
  {#if flow>0}
    <path d="M{lipX} {lipY} Q{lipX+4} {lipY+6} {target.x+2} {landingY}" fill="none" stroke={puree} stroke-width={5.5*flow} />
    <ellipse cx={target.x+2} cy={landingY} rx={6*flow} ry={1.8*flow} fill="none" stroke="#d6e294" stroke-width="1.3" />
  {/if}
  <g transform="translate({x} {y}) rotate({tilt}) scale(1.05) translate(11 1)" opacity={k===1?1-back:1}>
    <KitchenLadle full={wet} liquid={puree} />
  </g>
{/snippet}

{#snippet floretGarnish(i:number)}
  {@const b = bowls[i]}
  {@const q = part(p,.013+i*.26,.275+i*.26)}
  {@const from = 71+23*i}
  {@const scoop = ease(q,.02,.22)}
  {@const lift = ease(q,.24,.39)}
  {@const carry = ease(q,.32,.72)}
  {@const set = ease(q,.71,.85)}
  {@const away = ease(q,.84,.99)}
  {@const x = mix(from,b.x-6,carry)}
  {@const y = mix(121,b.y-8,carry)-30*lift*(1-carry)-13*carry*(1-set)}
  {#if q>0 && q<1}
    <g transform="translate({x+18*(1-scoop)+13*away} {y+5-24*(1-scoop)-18*away}) rotate({-14*away}) scale(.79)" opacity={scoop*(1-away)}>{@render spoon()}</g>
  {/if}
  <g transform="translate({x+4*away} {y+4*away}) rotate({-16+31*i+11*away}) scale({(.63+i*.03)*mix(1,b.size,carry)})">{@render crown()}</g>
{/snippet}

{#snippet herbs()}
  {@const q = part(p,.53,.98)}
  {@const lift = ease(q,0,.16)}
  {@const cross = ease(q,.40,.63)}
  {@const tip = ease(q,.09,.21)-ease(q,.34,.44)+ease(q,.56,.67)-ease(q,.83,.94)}
  {@const gone = ease(q,.87,1)}
  {@const cx = mix(mix(84,252,lift),218,cross)+22*gone}
  {@const cy = mix(mix(68,62,lift),102,cross)-14*gone}
  {@const a = -51*tip*Math.PI/180}
  {#if gone<1}<g transform="translate({cx} {cy}) rotate({-51*tip}) scale(.60)" opacity={1-gone}>
    {@render prepBowl()}
    {#each chives as h,i (h.x)}
      {#if q<.17+(i%7)*.017+(i>=7?.47:0)}<path d="M-3 -1 l6 2" transform="translate({h.x*.40} {h.y*.41}) rotate({h.a})" stroke="#477642" stroke-width="2.5" />{/if}
    {/each}
  </g>{/if}
  {#each bowls as b,j (b.x)}
    {#each chives as h,i (h.x)}
      {@const start = .17+j*.47+i*.007}
      {@const drop = ease(q,start,start+.11)}
      {#if drop>0}
        {@const x = mix(cx-17*Math.cos(a),b.x+h.x*b.size,drop)}
        {@const y = mix(cy-17*Math.sin(a),b.y+h.y*b.size,drop*drop)}
        <g transform="translate({x} {y}) rotate({h.a+65*(1-drop)}) scale({b.size})">
          <path d="M-3 -.6 l6 .2 -.3 2 -6 -.4Z" fill={i%3?'#547e3e':'#80a04e'} stroke="#446b37" stroke-width=".65" />
        </g>
      {/if}
    {/each}
  {/each}
{/snippet}

{#if step===14}{@render brothPot()}{:else}<g transform="translate(83 126) scale(.55 .63)">{@render plate()}</g>{/if}
{#each bowls as b,i (b.x)}
  <g transform="translate({b.x} {b.y}) scale({b.size})">
    {@render bowl()}
    <g transform="scale(1.065 .90)">{@render soupAtLevel(step===15||i<k?1:i===k?pour:0)}</g>
  </g>
{/each}
{#if step===14}
  {@render ladle()}
{:else}
  {#each bowls as b,i (b.x)}{@render floretGarnish(i)}{/each}
  {@render herbs()}
{/if}
