<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import PadThaiBite from './PadThaiBite.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { prawnInk } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { part, ease, mix, bowl, spoon } from './ZucchiniKitchen.svelte';
  import { pot, broth, brothSurface, garnish, jet, noodles, pods, ring, shellfish } from './LaksaKingPrawnNoodlesFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const toppings=sites(10), portions=[0,1];
  const stage=$derived(ease(p,0,.135));
  const present=$derived(ease(p,.75,.90));
  const px=$derived(mix(160,85,stage));
  const py=$derived(mix(110,104,stage));
  const ps=$derived(mix(1,.70,stage));
  const leg=(i:number)=>part(p,.13+i*.31,.44+i*.31);
  const ladled=(i:number)=>ease(leg(i),.19,.36);
  const stockLeft=$derived(1-.46*(ladled(0)+ladled(1)));
  function place(i:number){return {x:(i?238:208)-(i?16:111)*present,y:(i?146:93)+(i?-19:13)*present,s:(i?.84:.74)+.18*present};}
</script>

{#snippet portion(i:number)}
  {#each pods as s (s.i)}
    {#if Number(s.x>0)===i}
      <g transform="translate({160+61*s.x} {111+13*s.y}) rotate({s.angle*.4}) scale(.74 .71)" opacity=".59">{@render ring(s.i,1)}</g>
    {/if}
  {/each}
  {@render noodles(1,1,i)}{@render shellfish(id,1,i)}{@render garnish(1,i)}
{/snippet}
{#snippet moreCoriander(i:number,x:number,y:number,size:number)}
  {@const t=part(p,.75+i*.095,.88+i*.095)}
  {@const tilt=ease(t,.06,.36)}
  {@const away=ease(t,.72,1)}
  {#if t>0}
    {#if t<1}<g transform="translate({x+23+16*away} {y-40-3*away}) rotate({15-33*tilt}) scale(.71)" opacity={ease(t,0,.08)-away}>{@render spoon()}</g>{/if}
    {#each toppings as h (h.i)}
      {@const fall=part(t,.16+h.i*.03,.47+h.i*.03)}
      <g transform="translate({x+mix(21+h.x*7,h.x*40*size,fall)} {y+mix(-41+h.y*2,h.y*8*size,fall*fall)}) rotate({h.angle+fall*65}) scale(.64)" opacity={ease(t,0,.08)}>{@render chopped()}</g>
    {/each}
  {/if}
{/snippet}

{@render prawnInk(id,1)}
<g transform="translate({px} {py}) scale({ps}) translate(-160 -110)" opacity={1-present}>
  {@render burner(160,182,.42*(1-stage))}{@render pot('#897665')}
  <g transform="translate(160 {110+6*(1-stockLeft)}) scale({Math.sqrt(stockLeft)}) translate(-160 -110)">{@render brothSurface(1)}</g>
  <g opacity={.6*stockLeft}>{@render steam(135,89,p)}{@render steam(188,88,p+.4)}</g>
</g>
{#each portions as i (i)}
  {@const b=place(i)}
  {@const fill=ease(leg(i),.67,.85)}
  <g transform="translate({b.x} {b.y}) scale({b.s})" opacity={ease(stage,.5,1)}>
    {@render bowl()}
    {#if fill>0}
      <ellipse cy={5*(1-fill)} rx={63*Math.sqrt(fill)} ry={13.7*Math.sqrt(fill)} fill={broth} stroke="none"/>
      <path d="M-49 -1 q5 -4 13 -4 m59 15 q12 -.2 19 -3" fill="none" stroke="#f9cd85" stroke-width="1.7" opacity={fill}/>
    {/if}
  </g>
{/each}
{#each portions as i (i)}
  {@const b=place(i)}
  {@const t=leg(i)}
  {@const side=i===0?-1:1}
  {@const cx=160+side*32}
  {@const sx=px+side*32*ps}
  {@const reach=ease(t,0,.17)}
  {@const scoop=ladled(i)}
  {@const carry=ease(t,.36,.63)}
  {@const tilt=ease(t,.59,.78)}
  {@const out=ease(t,.85,.98)}
  {@const lx=mix(sx,b.x-6,carry)}
  {@const ly=mix(py,b.y-26,carry)-11*Math.sin(Math.PI*carry)-26*(1-reach)}
  {@const drop=part(t,.64,.80)}
  {@const landed=ease(t,.70,.86)}
  {@const foodX=mix(lx,b.x,drop)}
  {@const foodY=mix(ly-2*scoop,b.y,drop*drop)}
  {@const size=mix(mix(ps,.32,scoop),b.s*1.23,landed)}
  {#if t>0 && t<1}
    <g transform="translate({lx-18*out} {ly}) rotate({36*tilt}) scale(.96) translate(11 1)" opacity={ease(t,0,.08)-out}><KitchenLadle full={scoop*(1-tilt)} liquid={broth}/></g>
    {@render jet(t,.59,.78,lx+9,ly+5,b.x+4,b.y,broth,4.7)}
  {/if}
  <g transform="translate({foodX} {scoop===0?py:mix(py,foodY,scoop)}) scale({size} {size*(1-.18*landed)}) translate({-cx} -110)">{@render portion(i)}</g>
  {@render moreCoriander(i,b.x,b.y,b.s)}
  {#if t>.81}<g opacity={.64*ease(t,.81,.95)}>{@render steam(b.x,b.y-19,p+i*.23)}</g>{/if}
{/each}
{#if p>.82}
  {@const inPlace=ease(p,.82,.98)}
  <g transform="translate({146+14*(1-inPlace)} {169+8*(1-inPlace)}) scale(.65 .77)" opacity={inPlace}>
    {@render plate()}
    {#each [[-37,-3,-18],[-13,3,7],[12,-3,-11],[37,1,16]] as a (a)}
      <g transform="translate({a[0]} {a[1]}) rotate({a[2]}) scale(.84)"><PadThaiBite kind="lime"/></g>
    {/each}
  </g>
{/if}
