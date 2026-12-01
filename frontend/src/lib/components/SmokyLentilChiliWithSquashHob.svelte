<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { cover, oilBottle } from './ChickenCouscousTools.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { pourWater, sites } from './MejadraKitchen.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { bowl, sieve, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { ingredients, morsel, type Kind } from './SmokyLentilChiliWithSquashFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const cumin=['#aa7744','#c29c61'];
  const spices=['#b6442b','#913425','#694535','#f4e9cf','#a96840','#71804a','#683e29'];
  const flecks=sites(15), bubbles=sites(14);
  const times:Partial<Record<Kind,[number,number]>>={onion:[.19,.60],leek:[.19,.60],garlic:[0,.36],carrot:[0,.25],tomato:[.22,.49],lentil:[0,.39],squash:[.38,.67]};
  const lips:Record<Kind,number>={onion:146,leek:146,garlic:133,carrot:143,tomato:161,lentil:142,squash:172};
  const range=$derived(step===10?[.52,.88]:step===11?[.65,.91]:step===12?[.68,.98]:step===14?[.46,.65]:step===17?[.63,.88]:[1,2]);
  const stir=$derived(part(p,range[0],range[1]));
  const stirAngle=$derived(2*Math.PI*2*ease(stir,.08,.91));
  const turn=$derived(stir>0 && stir<1?.60*Math.sin(stirAngle):0);
  const tomato=$derived(step>13?1:step===13?ease(feeding('tomato'),.22,.80):0);
  const cups=$derived(3*part(p,.49,.995));
  const servedCups=$derived(Math.min(2,Math.floor(cups)));
  const cup=$derived(cups-servedCups);
  const stock=$derived(step>13?1:step===13?(servedCups+ease(cup,.20,.73))/3:0);
  const thick=$derived(step>14?1:step===14?ease(p,.12,.95):0);
  const oil=$derived(step>10?1:ease(p,.025,.14));
  const soft=$derived(step>10?1:ease(p,.52,.94));
  const browned=$derived(step>12?1:step===12?ease(p,.26,.88):0);
  const extra=$derived(step===14?part(p,.40,.52):0);
  const surfaceY=$derived(113+2*thick+4*tomato-6*stock);
  const activity=$derived(step===14?.49:step===17?.32:step===10?.23*soft:step===13?.21:.27);
  function feeding(kind:Kind){ const [a,b]=times[kind]!; return part(p,a,b); }
</script>

{#snippet dish(kind:Kind,t:number)}
  {@const strainer=kind==='lentil'}
  <g transform={tipPose(t,lips[kind],53,41,strainer?60:71)} opacity={1-ease(t,.81,1)}>{#if strainer}{@render sieve()}{:else}{@render bowl()}{/if}</g>
{/snippet}
{#snippet seasoning(colors:string[],timing:number,mixed=false)}
  {#each colors as color,j (color)}
    {@const f=timing*colors.length-j}
    {@const x=119+(j%4)*26}
    {@const y=104+5*Math.floor(j/4)}
    {@const at=.17+.49*j/Math.max(1,colors.length-1)}
    {@const dx=mix(x-8,x,ease(f,.04,.26))}
    {@const run=ease(f,.21,.76)}
    {#if f>0 && f<1}
      <g transform="translate({dx} {55-17*(1-ease(f,0,.2))+4*run}) rotate({28-37*ease(f,.14,.56)}) scale(.79)" opacity={ease(f,0,.14)-ease(f,.79,1)}>
        {@render spoon()}
        <ellipse rx={10*(1-run)} ry={4.0*(1-run)} transform="rotate(-20)" fill={color} stroke={color}/>
      </g>
    {/if}
    {#if j===6 && colors===spices}
      {#if f>0 && f<1}{@render stream(x,57,x+5,y,color,2.1,ease(f,.24,.31)-ease(f,.62,.75))}{/if}
      {#if f>.27 && !mixed}<ellipse cx={x+5} cy={y} rx={8*ease(f,.27,.68)} ry={1.9*ease(f,.27,.68)} fill={color} opacity={1-ease(stir,.03,.69)} stroke="none"/>{/if}
    {:else}
      {#each flecks as g (g.i)}
        {@const fall=part(f,.20+g.i*.026,.42+g.i*.026)}
        {@const disperse=mixed?1:ease(stir,0,.91)}
        {#if f>.20+g.i*.026}
          <ellipse cx={mix(x+5*g.x,mix(x+9*g.x,160+79*Math.cos(j+g.i)*Math.sqrt((g.i+.5)/15),disperse),fall)} cy={mix(58+2*g.y,mix(y+g.y*3,113+13*Math.sin(g.i*2.4+at),disperse),fall*fall)} rx={1.7-.60*disperse} ry={1.1-.34*disperse} fill={color} stroke="none"/>
        {/if}
      {/each}
    {/if}
  {/each}
{/snippet}

{@render burner(160,181,.35)}
<g transform="translate(160 113) scale(1.47 1.16) translate(-160 -112)"><SoupVessel fill="#82705b"/></g>
{#if oil>0}
  <g transform="translate(159 114) scale({Math.sqrt(oil)})">
    <path d="M-65 0q1 -6 22 -6q13 1 28 -3q13 -4 30 0q12 4 25 3q22 -2 24 4q2 5 -19 6q-18 1 -31 5q-17 4 -32 0q-10 -3 -28 -2q-22 1 -19 -7Z" fill={`hsl(${44-21*browned} 65% ${55-18*browned}%)`} fill-opacity=".72" stroke="#a58845" stroke-width="1"/>
    <path d="M-49 -3q9 -2 18 -1m41 11q6 -1 13 -4m16 -4q9 -2 14 -1" fill="none" stroke="#ebcc80" stroke-width="1.7"/>
  </g>
{/if}
{#if tomato>0}<g transform="translate({mix(lips.tomato,160,tomato)} {surfaceY}) scale({Math.sqrt(tomato)*(.85+.15*stock)} {Math.sqrt(tomato)*(.66+.34*stock)})">
  <ellipse rx={85+3*stock-1.6*thick} ry={16.0+2.6*stock-1.6*thick} fill={`hsl(${12+2*stock} ${60-8*thick}% ${42+7*stock-11*thick}%)`} stroke="#9b4931" stroke-width="1.35"/>
  <path d="M-76 -6q9 -5 22 -5m79 24q10 -.6 20 -4m12 -16 8 3" fill="none" stroke="#e48b5e" stroke-width={1.8-.6*thick}/>
</g>{/if}
{#if step===10 && p>=.19 && p<.60}{@render dish('onion',feeding('onion'))}
{:else if step===11 && p<.36}{@render dish('garlic',feeding('garlic'))}
{:else if step===13 && p<.25}{@render dish('carrot',feeding('carrot'))}
{:else if step===17}
  {#if p<.39}{@render dish('lentil',feeding('lentil'))}{/if}
  {#if p>=.38 && p<.67}{@render dish('squash',feeding('squash'))}{/if}
{/if}
{#if step===13 && p>=.22 && p<.49}
  {@const t=feeding('tomato')}
  {@const tilt=ease(t,.02,.22)-ease(t,.78,1)}
  <g transform="translate({161+67*ease(t,.79,1)} {54-36*ease(t,.80,1)}) rotate({126*tilt}) scale(.85) translate(-19 0)" opacity={ease(t,-.05,.10)-ease(t,.83,1)}>{@render openedCan('tomato',1-ease(t,.20,.78))}</g>
  {@render stream(161,54,164,113,'#bb4b31',6,ease(t,.18,.28)-ease(t,.70,.81))}
{/if}
{#each ingredients as s (s.key)}
  {#if s.stage<=step}
    {@const inserting=s.stage===step}
    {@const t=inserting?feeding(s.kind):1}
    {@const x=160+80*(s.x*Math.cos(turn)-s.y*Math.sin(turn))}
    {@const y=surfaceY+13.8*(s.y*Math.cos(turn)+s.x*Math.sin(turn))}
    {@const release=.20+.38*s.order}
    {@const fall=part(t,release,release+.19)}
    {#if (!inserting || p>=times[s.kind]![0]) && (s.kind!=='tomato' || fall>0)}
      <g transform="{t===1?`translate(${x} ${y})`:s.kind==='tomato'?`translate(${mix(161,x,fall)} ${mix(54,y,fall*fall)})`:feedPose(t,lips[s.kind],53,41,s.x,s.y,s.order,x,y)} rotate({s.angle*.72+turn*27}) scale({1-(s.stage<13?.23:0)*thick})" opacity={1-(s.stage<13?.62:s.stage===13 && s.i%3!==0?.40:0)*thick}>
        {@render morsel(s.kind,s.i,soft)}
      </g>
    {/if}
  {/if}
{/each}
{#if step===10 && p<.26}<g transform="translate(0 -7)">{@render oilBottle(.30*part(p,0,.26))}</g>{/if}
{#if step>=11 && (step<13 || tomato<1)}<g opacity={1-tomato}>
  {@render seasoning(cumin,step===11?part(p,.31,.71):1,step>11)}
  {#if step>=12}{@render seasoning(spices,step===12?part(p,.01,.77):1,step>12)}{/if}
</g>{/if}
{#each bubbles as b (b.i)}
  {@const f=(p*4+.26*b.i)%1}
  <ellipse cx={160+80*b.x} cy={surfaceY+15*b.y-f} rx={.9+3.1*f} ry={.5+1.6*f} fill="none" stroke={tomato?'#efb180':'#f3d9a1'} stroke-width="1.3" opacity={(1-f)*activity}/>
{/each}
{#if step===13 && cups>0 && cups<3}<g opacity={ease(cup,0,.10)}>{@render pourWater(cup,183,surfaceY)}</g>{/if}
{#if step===14 && extra>0 && extra<1}<g transform="translate(45 32) scale(.71)" opacity={ease(extra,0,.10)}>{@render pourWater(extra,173,114,.40)}</g>{/if}
{#if stir>0 && stir<1}
  {@const reach=ease(stir,0,.12)-ease(stir,.89,1)}
  <g opacity={Math.min(1,reach*2)}><WoodenSpoon x={160+53*Math.sin(stirAngle)} y={surfaceY+9*Math.cos(stirAngle)-35*(1-reach)} angle={22+16*Math.sin(stirAngle)}/></g>
{/if}
{#if step===14}
  {@const lift=1-ease(p,.02,.16)+ease(p,.28,.40)-ease(p,.64,.76)+ease(p,.87,.98)}
  <g transform="translate(160 113) scale(1.02 .70) translate(-146 -120)">{@render cover(lift,.45*thick)}</g>
  <g transform="translate({lift>.5?162:239} {lift>.5?92:101})">{@render steam(p,.63)}</g>
{:else if step===17 || step===11 || step===10}<g transform="translate(210 96)">{@render steam(p,soft*(step===17?.64:.3))}</g>{/if}
{#if step===14 || (step===10 && p>.68) || (step===17 && p>.73)}
  {@const time=step===14?part(p,.09,.97):step===10?part(p,.68,.97):part(p,.73,.98)}
  <g opacity={ease(time,0,.09)}>{@render clock(59,49,step===14?'20 min':step===17?'10 min':'5 min',time)}</g>
{/if}
