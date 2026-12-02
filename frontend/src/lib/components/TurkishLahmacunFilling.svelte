<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { mill } from './IrishStewFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { beef, veg } from './TurkishLahmacunFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const colors=['#bb462c','#a97c4a','#87583b','#fff8e4','#493b32'];
  const groups=[[-30,-2],[-9,-9],[11,-8],[30,0],[4,4]];
  const season=sites(18), bits=sites(48);
  const pileX=[-37,-13,15,37], pileY=[-1,4,0,-1];
</script>

{#snippet spice(k:number,i:number)}
  {#if k===0}<path d="M-2.7 -.6l2 -1.6 2.8 1 -1.1 2.1 -3 .3Z" fill={i%4?colors[k]:'#ecae5f'} stroke="#9f622e" stroke-width=".45"/>
  {:else}<ellipse rx={k===1?1.05:1.55} ry={k===1?.75:1} fill={colors[k]} stroke={k===3?'#c3b9a2':'none'} stroke-width=".45"/>{/if}
{/snippet}
{#snippet seasonings(t:number,mixed:number)}
  {#each groups as xy,k (xy)}
    {#each season as d (d.i)}
      {@const f=part(t-k,.26+d.i*.019,.48+d.i*.019)}
      {#if f>0 && (k<4 || f===1)}
        {@const gx=164+mix(xy[0]+d.x*13,d.x*43,mixed)}
        {@const gy=127+mix(xy[1]+d.y*4,d.y*12,mixed)}
        <g transform="translate({mix(162+xy[0]+d.x*4,gx,f)} {mix(75,gy,f*f)}) rotate({d.angle})" opacity={1-.58*mixed}>{@render spice(k,d.i)}</g>
      {/if}
    {/each}
  {/each}
{/snippet}

<g transform="translate(164 130) scale(1.05)">{@render bowl()}</g>
{#if step===17}
  {@const t=5*part(p,.03,.95)}
  <g transform="translate(164 128)">{@render beef()}</g>
  {#each groups.slice(0,4) as xy,k (xy)}
    {@const f=part(t-k)}
    {@const reach=ease(f,.04,.24)}
    {@const away=ease(f,.75,1)}
    {@const tip=ease(f,.21,.38)-ease(f,.77,.94)}
    {#if away<1}
      <g transform="translate({mix(64+53*k,162+xy[0],reach)+40*away} {mix(52,74,reach)-19*away}) rotate({7-51*tip}) scale(.61)" opacity={1-away}>
        {@render spoon()}
        {#each season as d (d.i)}<g opacity={1-ease(f,.25+d.i*.019,.31+d.i*.019)} transform="translate({d.x*(k===1?6:11)} {d.y*(k===1?2:4)}) rotate({d.angle})">{@render spice(k,d.i)}</g>{/each}
      </g>
    {/if}
  {/each}
  {@render seasonings(t,0)}
  {@render mill(part(t-4),168,77,132,22)}
{:else if step===18}
  {@const dump=part(p,.03,.43)}
  {@const tilt=ease(dump,.05,.31)}
  {@const angle=33*tilt*Math.PI/180}
  {@const away=ease(dump,.77,1)}
  {@const stir=part(p,.59,.94)}
  {@const blend=ease(stir,.02,.92)}
  {@const turn=stir*Math.PI*5}
  <g transform="translate(164 128)">{@render beef(turn)}</g>
  {@render seasonings(5,blend)}
  {#if dump<1}<g transform="translate({133-68*away} {73-22*away}) rotate({33*tilt}) scale(.83 .8) translate(-60 0)" opacity={1-away}>{@render plate()}</g>{/if}
  {#each bits as d (d.i)}
    {@const k=d.i%4}
    {@const f=part(dump,.30+.006*d.i,.48+.006*d.i)}
    {@const slide=1-ease(dump,.07+.004*d.i,.30+.006*d.i)}
    {@const dx=(-50+.83*(pileX[k]+d.x*8))*slide}
    {@const dy=(pileY[k]+d.y*4)*slide}
    {@const tx=164+mix(pileX[k]*.91+10*d.x,49*d.x,blend)+2.5*d.y*Math.sin(turn)}
    {@const ty=126+mix(pileY[k]+4*d.y,11*d.y,blend)+1.4*d.x*Math.sin(turn)}
    <g transform="translate({mix(133+dx*Math.cos(angle)-dy*Math.sin(angle),tx,f)} {mix(73+dx*Math.sin(angle)+dy*Math.cos(angle),ty,f*f)}) rotate({d.angle+43*blend}) scale(.77 .79)">{@render veg(k,d.i)}</g>
  {/each}
  {#if p>=.39 && p<.65}<g transform="translate(3 5)" opacity={ease(p,.39,.42)}>{@render oilBottle(.30*part(p,.40,.65))}</g>{/if}
  <path d="M149 127q7 -4 15 -2t12 -2m-13 6 13 -1" stroke="#dcbe76" stroke-width="2.6" fill="none" opacity={ease(p,.45,.56)*(.92-.7*blend)}/>
  {#if stir>0 && stir<1}
    {@const touch=ease(stir,0,.09)-ease(stir,.86,1)}
    <g opacity={touch}><WoodenSpoon x={164+38*Math.cos(turn)} y={125+7*Math.sin(turn)-29*(1-touch)} angle={22+17*Math.cos(turn)}/></g>
  {/if}
{/if}
