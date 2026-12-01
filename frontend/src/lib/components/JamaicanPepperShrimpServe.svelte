<svelte:options namespace="svg" />
<script lang="ts">
  import { part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { stockPan, aromatic, thyme, shrimp, shells, herbs, bits, onPlate, brothColor } from './JamaicanPepperShrimpFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const scoops=[[0,3],[2,5],[1,4,6]];
  const cam=$derived(step===10?ease(p,0,.135):1);
  const finish=$derived(step===11?ease(p,.79,.98):0);
  const px=$derived(mix(146,85,cam)-240*finish), py=$derived(mix(120,94,cam));
  const ps=$derived(mix(1,.70,cam));
  const dx=$derived(mix(426,223,cam)-65*finish), dy=$derived(mix(150,145,cam)-22*finish);
  const ds=$derived(1.30+.68*finish);
  function panX(x:number){return px+(x-146)*ps;}
  function panY(y:number){return py+(y-120)*ps;}
  function spoonPose(g:number,t:number){
    const group=scoops[g];
    const x=group.reduce((sum,i)=>sum+shells[i][0],0)/group.length;
    const y=group.reduce((sum,i)=>sum+shells[i][1],0)/group.length;
    const scoopX=panX(x), scoopY=panY(y)+3;
    const setX=dx+(x-146)*.77*ds, setY=dy+(y-120)*.79*ds;
    const approach=ease(t,0,.20), sweep=ease(t,.20,.35), lift=ease(t,.35,.55);
    const travel=ease(t,.47,.77), down=ease(t,.69,.83), out=ease(t,.88,1);
    return {x:mix(scoopX-14+14*sweep,setX,travel)+21*(1-approach)+17*out,
      y:mix(scoopY,setY,travel)-32*(1-approach)-36*lift+36*down-25*out,
      a:mix(-8,-33,ease(t,.47,.77)),x0:x,y0:y};
  }
</script>

{#snippet pan()}
  <g transform="translate({px} {py}) scale({ps}) translate(-146 -120)">
    {@render stockPan(.88-.06*(step===11?ease(p,.16,.29):0),1,p,.55,.42)}
    {#each bits as b (b.i)}<g transform="translate({146+81*b.x} {120+23*b.y}) rotate({b.angle})">{@render aromatic(b.i,1)}</g>{/each}
    {#each herbs as h (h)}<g transform="translate({h[0]} {h[1]}) rotate({h[2]}) scale(.85)">{@render thyme(1)}</g>{/each}
    <g opacity=".45">{@render steam(141,93,p)}</g>
  </g>
{/snippet}

{#snippet plateShrimp(i:number,gloss:number)}
  {@const at=onPlate(i)}
  <g transform="translate({at.x} {at.y}) rotate({at.a}) scale(.52)">
    {@render shrimp(1,1)}
    {#if gloss>0}<g opacity={gloss} fill="none"><path d="M-34 -6 q5 -2 9 .2 m5 -2 q9 -6 15 -4 M3 -8 q8 1 11 7" stroke="#b34b21" stroke-width="3.5"/><path d="M-32 -6 l4 -.5 m12 -2 5 -2 m16 4 3 2" stroke="#ffd790" stroke-width="1.7" /></g>{/if}
  </g>
{/snippet}

{#snippet liftOntoPlate()}
  {@const cycle=part(p,.135,.985)*3}
  {@const g=Math.min(2,Math.floor(cycle))}
  {@const t=cycle-g}
  {@const tool=spoonPose(g,t)}
  {@render pan()}
  <g transform="translate({dx} {dy}) scale({ds})">{@render plate()}</g>
  {#each scoops as group,k (group)}
    {#if k>g}{#each group as i (i)}
      <g transform="translate({panX(shells[i][0])} {panY(shells[i][1])}) rotate({shells[i][2]}) scale({ps*.65})">{@render shrimp(1,1)}</g>
    {/each}{:else if k<g}<g transform="translate({dx} {dy}) scale({ds})">{#each group as i (i)}{@render plateShrimp(i,0)}{/each}</g>{/if}
  {/each}
  {#if t>.36 && t<.58}{#each [-6,0,6] as d,j (d)}
    {@const fall=part(t,.368+.018*j,.49+.018*j)}
    {#if fall>0 && fall<1}<path d="M{tool.x+d} {mix(tool.y+5,panY(tool.y0),fall*fall)} l-.4 3" fill="none" stroke="#eba967" stroke-width="1.8" />{/if}
  {/each}{/if}
  {#if p>=.135 && t<1}<g transform="translate({tool.x} {tool.y}) rotate({tool.a}) scale(.9)" opacity={ease(t,0,.10)-ease(t,.91,1)}>{@render slotted()}</g>{/if}
  {#each scoops[g] as i,j (i)}
    {@const s=shells[i]}
    {@const at=onPlate(i)}
    {@const take=ease(t,.20+j*.025,.33+j*.01)}
    {@const release=ease(t,.78+.014*j,.88+.014*j)}
    {@const carryX=tool.x+(s[0]-tool.x0)*.32}
    {@const carryY=tool.y-3+(s[1]-tool.y0)*.33}
    <g transform="translate({mix(mix(panX(s[0]),carryX,take),dx+at.x*ds,release)} {mix(mix(panY(s[1]),carryY,take),dy+at.y*ds,release)}) rotate({s[2]+(tool.a+8)*take*(1-release)}) scale({mix(ps*.65,ds*.52,release)})">{@render shrimp(1,1)}</g>
  {/each}
{/snippet}

{#snippet drizzle()}
  {@const dip=ease(p,.025,.17)}
  {@const lift=ease(p,.20,.34)}
  {@const carry=ease(p,.27,.46)}
  {@const sweep=ease(p,.47,.72)}
  {@const tilt=ease(p,.42,.52)-ease(p,.72,.81)}
  {@const leave=ease(p,.78,.87)}
  {@const fill=ease(p,.16,.235)*(1-ease(p,.48,.73))}
  {@const flow=part(p,.474,.53)}
  {@const tail=part(p,.695,.751)}
  {@const pool=ease(p,.526,.758)}
  {@const across=dx+ds*mix(-25,26,sweep)}
  {@const lx=mix(px+3,across,carry)+22*leave}
  {@const ly=mix(py+2-39*(1-dip)-37*lift,dy-49,carry)-46*leave}
  {@const angle=44*tilt*Math.PI/180}
  {@const lipX=lx+13*Math.cos(angle)}
  {@const lipY=ly+13*Math.sin(angle)}
  {@const endX=lipX-4}
  {@const endY=dy-3}
  <!-- The ladle's right lip sweeps across the shells. Liquid pools only inside the well. -->
  {@render pan()}
  <g transform="translate({dx} {dy}) scale({ds})">
    {@render plate()}
    {#if pool>0}
      <defs><clipPath id="{id}-well"><ellipse rx="55" ry="15" /></clipPath></defs>
      {@const right=-18+49*pool}
      <g clip-path="url(#{id}-well)" transform="scale(1 .64)">
        <path d="M-19 -3 Q-24 {-4-8*pool} 1 {-3-10*pool} Q{right+5} {-7-7*pool} {right+9*pool} -1 Q{right+12*pool} {2+11*pool} 8 {1+12*pool} Q-22 {1+15*pool} {-19-19*pool} {1+4*pool} Q{-24-17*pool} -3 -19 -3Z" fill={brothColor(1)} opacity={ease(pool,0,.18)*.93} stroke="none" />
        <path d="M-28 6 q7 3 16 2 M15 -9 q4 -1 9 0" stroke="#f8bb75" fill="none" stroke-width="1.2" opacity={pool} />
      </g>
    {/if}
    {#each shells as s,i (s)}{@render plateShrimp(i,ease(p,.51+.0021*(s[0]-91),.595+.0021*(s[0]-91)))}{/each}
  </g>
  {#if flow>tail}<path d="M{lipX} {lipY} Q{lipX+1} {lipY+10} {endX} {endY}" fill="none" stroke={brothColor(1)} stroke-width="3.4" pathLength="1" stroke-dasharray="{flow-tail} 2" stroke-dashoffset={-tail} />{/if}
  {#if leave<1}<g transform="translate({lx} {ly}) rotate({44*tilt}) translate(11 1)" opacity={1-leave}><KitchenLadle full={fill} liquid={brothColor(1)} /></g>{/if}
  <g opacity={.45+.32*finish}>{@render steam(dx+2,dy-23*ds,p)}</g>
{/snippet}

{#if step===10}{@render liftOntoPlate()}{:else if step===11}{@render drizzle()}{/if}
