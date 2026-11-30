<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { pot, bubbles, stream } from './OssobucoFood.svelte';
  import { bowl, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { grains, longGrain, powder } from './CurryRiceWithChickenFood.svelte';
  let {step, progress:p}: {step:number; progress:number} = $props();
  const season = ['#fff3cf','#f4bd3f','#bc8231'];
</script>

{#if step===1}
  {@const load=part(p,.015,.33)}
  {@const golden=ease(p,.405,.58)*.68+ease(p,.54,.67)*.32}
  {@const hot=ease(p,.30,.78)}
  {@render burner(160,177,.29+.57*hot)}
  {@render pot('#a9c5c0')}
  <ellipse cx="160" cy="93" rx="93" ry="22.6" fill="#d5a649" opacity={golden} stroke="none" />
  {#if load<1}{@render feeder(load)}{/if}
  {#each grains as s (s.i)}
    {@const float=hot*Math.sin(11*p+s.i)}
    <g transform={transfer(load,s.i,grains.length,160+85*s.x+1.6*float,93+19*s.y+float,s.angle+7*float,.95)} opacity={1-.31*load}>
      {@render longGrain(s.i,hot,golden)}
    </g>
  {/each}
  {#each season as color,i (color)}
    {@const t=(p-(.23+i*.097))/.205}
    {#if t>=0 && t<1.6}<g opacity={1-ease(t,1,1.58)}>{@render powder(t,117+i*42,93,color)}</g>{/if}
  {/each}
  {@render bubbles(p,160,93,85,18,hot)}
  <g opacity={hot*.87}>{@render steam(131,68,p)}{@render steam(184,67,p+.31)}</g>
{:else if step===2}
  {@const tip=ease(p,.045,.18)}
  {@const pour=part(p,.08,.42)}
  {@const out=ease(p,.4,.52)}
  {@const travel=ease(p,.55,.72)}
  {@const dump=part(p,.69,.94)}
  {@const angle=39*ease(dump,.02,.28)}
  {@const rad=angle*Math.PI/180}
  {@const gone=ease(p,.925,1)}
  {@const lipX=mix(147,201,travel)}
  {@const lipY=mix(103,64,travel)}
  {@const flow=ease(p,.13,.18)-ease(p,.36,.43)}
  {@const potX=226}
  {@const drip=ease(p,.16,.22)-ease(p,.48,.57)}
  <g transform="translate(106 153) scale(.8 .69)">{@render bowl()}
    {#if p>.16}<ellipse cy="-1" rx={60*ease(p,.16,.39)} ry={11*ease(p,.16,.39)} fill="#d8b15c" stroke="#b08f54" stroke-width="1" />{/if}
  </g>
  <g transform="translate({potX} 125) scale(.61) translate(-160 -93)">{@render pot('#79665a')}</g>
  {#if drip>0}
    <g opacity={drip} fill="#e6c878" stroke="none">
      {#each [-17,-7,4,14] as dx,i (dx)}
        {@const f=(p*8+i*.23)%1}
        <path d="M0 -3 q-2 4 -1 5 q3 2 3 -1Z" transform="translate({107+dx} {128+21*f})" />
      {/each}
    </g>
  {/if}
  <g transform="translate({lipX+28*gone} {lipY-37*gone}) rotate({angle}) scale(.70) translate(-60 0)" opacity={1-gone}>{@render sieve()}</g>
  {#if out<1}
    <g transform="translate({94-104*out} {53-18*out}) rotate({34*tip}) scale(.59) translate(-225 -112)">
      <SoupVessel fill="#816d5a" />
      <ellipse cx={160+43*tip*pour} cy="112" rx={60*(1-pour)} ry={15*(1-pour)} fill="#dcb451" stroke="none" />
    </g>
    {@render stream(94,53,107,103,'#dbb959',5.7,flow)}
  {/if}
  {#each grains as s (s.i)}
    {@const delay=(s.i%17)*.03}
    {@const slide=1-ease(pour,delay,delay+.24)}
    {@const fall=part(pour,delay+.24,delay+.50)}
    {@const a=34*tip*Math.PI/180}
    {@const dx=(-38+31*s.x)*slide}
    {@const dy=7*s.y*slide}
    {@const slide2=1-ease(dump,delay,delay+.25)}
    {@const fall2=part(dump,delay+.25,delay+.51)}
    {@const sx=(-42+34*s.x)*slide2}
    {@const sy=5.8*s.y*slide2}
    {@const inMeshX=lipX+sx*Math.cos(rad)-sy*Math.sin(rad)}
    {@const inMeshY=lipY+sx*Math.sin(rad)+sy*Math.cos(rad)}
    {@const x=mix(94+dx*Math.cos(a)-dy*Math.sin(a),mix(inMeshX,potX+51*s.x,fall2),fall)}
    {@const y=mix(53+dx*Math.sin(a)+dy*Math.cos(a),mix(inMeshY,124+11*s.y,fall2*fall2),fall*fall)}
    <g transform="translate({x} {y}) rotate({s.angle+34*tip*(1-fall)+angle*fall*(1-fall2)}) scale({.59+.12*fall+.03*fall2})">{@render longGrain(s.i,1,1)}</g>
  {/each}
{/if}
