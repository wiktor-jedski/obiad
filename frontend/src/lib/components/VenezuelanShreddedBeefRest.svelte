<svelte:options namespace="svg" />
<script lang="ts">
  import Cooker from './BlackBeansHotpotCooker.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { ease, mix, part, bowl, sieve } from './ZucchiniKitchen.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { quantity } from './MolassesBakedBeansFood.svelte';
  import { definitions,cut,wedge,stock,stockJug,onPlate,pieces,inPot,broth,onions,strand } from './VenezuelanShreddedBeefFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bands=[-25,-8,0,9,24];
  function liftPose(i:number,t:number){
    const s=ease(t,.17,.75),a=inPot[i],b=onPlate[i];
    return {x:mix(82+(a[0]-160)*.72,226+.69*b[0],s),y:mix(88+(a[1]-96)*.72,129+.54*b[1],s)-36*Math.sin(Math.PI*s),r:mix(a[2],b[2],s),sx:mix(.54,.80,s),sy:mix(.32,.54,s)};
  }
  function linerTransform(t:number){
    const lift=ease(t,.01,.17), move=ease(t,.14,.27), tilt=ease(t,.23,.44)-ease(t,.51,.61),away=ease(t,.51,.66),angle=42*tilt;
    return {x:mix(78+42,198,move)-71*away,y:109-44*lift-12*away,angle,away};
  }
</script>

{#snippet resting()}
  {@const t=4*part(p,.035,.76)}
  <g transform="translate(82 88) scale(.72) translate(-160 -96)"><Cooker display="END">{@render broth(1)}{#each onions as pos (pos)}<g transform="translate({pos[0]} {pos[1]}) rotate({pos[2]}) scale(.40 .29)">{@render wedge()}</g>{/each}</Cooker></g>
  <g transform="translate(226 130) scale(.88 1.03)">{@render plate()}</g>
  {#each pieces as i (i)}
    {@const pose=liftPose(i,t-i)}
    <g transform="translate({pose.x} {pose.y}) rotate({pose.r}) scale({pose.sx} {pose.sy})">{@render cut(id,i,true)}</g>
  {/each}
  {#if p<.785}
    {@const i=Math.min(3,Math.floor(t))}
    {@const f=t-i}
    {@const pose=liftPose(i,f)}
    {@const next=liftPose(Math.min(3,i+1),0)}
    {@const back=ease(f,.81,1)}
    <g transform="translate({mix(pose.x,next.x,back)} {mix(pose.y,next.y-15,back)-15*(1-ease(f,0,.15))-16*Math.sin(Math.PI*back)}) rotate(-11) scale(.69)" opacity={1-ease(p,.75,.785)}>{@render tongs(1-ease(f,.05,.17)+ease(f,.75,.81))}</g>
  {/if}
  {#if p>.76}<g opacity={ease(p,.76,.80)}>{@render clock(231,66,'3 min',part(p,.80,.97))}</g>{/if}
  <g opacity={.45*(1-.65*ease(p,.77,1))}>{@render steam(mix(68,200,ease(t,.17,.75)),mix(78,111,ease(t,.17,.75)),p)}</g>
{/snippet}
{#snippet draining()}
  {@const lin=linerTransform(p)}
  {@const flow=part(p,.29,.45)}
  {@const head=part(p,.27,.325)}
  {@const tail=part(p,.43,.48)}
  {@const first=ease(p,.32,.49)}
  {@const discard=ease(p,.50,.61)}
  {@const tip=ease(p,.60,.69)}
  {@const jugIn=ease(p,.64,.73)}
  {@const measure=ease(p,.76,.89)}
  {@const tipBowl=ease(p,.68,.77)-ease(p,.90,.98)}
  {@const bowlAngle=-37*tipBowl}
  {@const bowlRad=bowlAngle*Math.PI/180}
  {@const bx=211-22*tipBowl}
  {@const by=123-45*tipBowl}
  {@const lipX=bx-43*Math.cos(bowlRad)}
  {@const lipY=by-43*Math.sin(bowlRad)}
  <g transform="translate(78 109) scale(.56) translate(-160 -96)"><Cooker display="OFF"/></g>
  <g transform="translate(82 154) scale(.48 .48)">{@render bowl()}</g>
  <g transform="translate({bx} {by}) rotate({bowlAngle}) scale(.63 .68)">{@render bowl()}
    {#if first>0}<ellipse rx={63*Math.sqrt(first)*(1-.18*measure)} ry={11.5*Math.sqrt(first)*(1-.18*measure)} fill={stock} stroke="#845432" stroke-width="1"/>{/if}
  </g>
  {#if jugIn>0}<g transform="translate({134+25*(1-jugIn)} 154) scale(.60)" opacity={jugIn}>{@render stockJug(id+'-saved',measure)}</g>{/if}
  {#if measure>0}<g opacity={measure}>{@render quantity(134,187,'2 cups')}</g>{/if}
  {#if p>.76 && p<.90}<path d="M{lipX} {lipY}Q131 {lipY+6} 128 145" fill="none" stroke={stock} stroke-width="4.3" pathLength="1" stroke-dasharray="{part(p,.76,.782)-part(p,.88,.90)} 2" stroke-dashoffset={-part(p,.88,.90)}/>{/if}
  {#if p>.325 && p<.50}<path d="M202 89v32" pathLength="1" fill="none" stroke={stock} stroke-width="3.2" stroke-dasharray="{part(p,.325,.35)-part(p,.48,.50)} 2" stroke-dashoffset={-part(p,.48,.50)}/>{/if}
  {@const sieveX=mix(202,102,discard)}
  {@const sieveY=mix(89,115,discard)-21*Math.sin(Math.PI*discard)}
  <g transform="translate({sieveX} {sieveY-22*ease(p,.695,.77)}) rotate({-46*tip}) scale(.50)" opacity={1-ease(p,.695,.77)}>{@render sieve()}</g>
  <!-- The steel cooker insert lifts out; its right rim remains at the stream origin. -->
  {#if lin.away<1}<g transform="translate({lin.x} {lin.y}) rotate({lin.angle}) scale(.56) translate(-75 0)" opacity={1-lin.away}>
    <path d="M-76 0l6 49q3 20 69 21q65 0 70 -19l7 -51Z" fill="#b6c8c3" stroke="#637975"/><path d="M-64 14l5 31q2 10 14 13" fill="none" stroke="#e9f1e8" stroke-width="3"/>
    <ellipse rx="76" ry="17" fill="#dae3d8" stroke="#728781"/><ellipse rx="70" ry="13.5" fill="#7e9086" stroke="#667c76"/>
    {#if flow<1}<ellipse cx={flow*39} rx={68*(1-flow)} ry={12*(1-flow)} fill={stock} stroke="#90623a"/>{/if}
  </g>{/if}
  {#if head>tail}<path d="M{lin.x} {lin.y} Q202 {lin.y+7} 202 88" stroke={stock} stroke-width="4.6" fill="none" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
  {#each onions as pos,i (pos)}
    {@const s=ease(p,.29+.022*i,.36+.022*i)}
    {@const d=part(p,.60+.009*i,.685+.009*i)}
    {@const local=(pos[0]-160-75)*.56*(1-s)}
    {@const r=lin.angle*Math.PI/180}
    {@const dx=(i-1.6)*8}
    <g transform="translate({mix(mix(lin.x+local*Math.cos(r),sieveX+dx,s),82+dx*.74,d)} {mix(mix(lin.y+local*Math.sin(r),sieveY+i%2*4-2,s),153+i%2*4,d*d)}) rotate({pos[2]+38*s-65*d}) scale(.38 .31)">{@render wedge()}</g>
  {/each}
{/snippet}
{#snippet shredding()}
  {@const t=4*part(p,.045,.95)}
  <g transform="translate(158 128) scale(1.46 2.22)">{@render plate()}</g>
  {#each onPlate as pos,i (pos)}
    {@const f=t-i}
    {@const pull=ease(f,.22,.78)}
    {@const show=ease(pull,.15,.77)}
    <g transform="translate({158+1.35*pos[0]} {128+.95*pos[1]}) rotate({pos[2]}) scale(1.18 .88)">
      {#each pieces as j (j)}
        {@const a=bands[j]}
        {@const b=bands[j+1]}
        {@const shift=(j-1.5)*2.8*pull}
        <clipPath id="{id}-band{i}-{j}"><polygon points="-31,{a} -12,{a+1} 0,{a-1} 15,{a+1} 30,{a} 30,{b} 15,{b+1} 0,{b-1} -12,{b+1} -31,{b}"/></clipPath>
        <g transform="translate({(j-1.5)*4.5*pull} {shift}) rotate({(j-1.5)*4*pull})">
          {#if show<1}<g clip-path="url(#{id}-band{i}-{j})" opacity={1-show}>{@render cut(id,i,true)}</g>{/if}
          {#if show>0}<g opacity={show} transform="translate(0 {(a+b)*.27})">
            {#each [-1,0,1] as h (h)}<g transform="translate({h*6} {h*2.7}) rotate({h*9-6+(i+j)%3*4}) scale({.90+(i%2)*.08} .96)">{@render strand(j*3+h+1)}</g>{/each}
          </g>{/if}
        </g>
      {/each}
    </g>
  {/each}
  {@const i=Math.min(3,Math.floor(t))}
  {@const f=t-i}
  {@const s=ease(f,.22,.78)}
  {@const back=ease(f,.80,1)}
  {@const a=onPlate[i]}
  {@const b=onPlate[Math.min(3,i+1)]}
  {#each [-1,1] as side (side)}
    {@const cx=158+mix(a[0],b[0],back)*1.35}
    {@const cy=128+mix(a[1],b[1],back)*.95}
    <g transform="translate({cx+side*(9+14*s*(1-back))} {cy+side*(4+10*s*(1-back))-17*(1-ease(f,.03,.20))-20*Math.sin(Math.PI*back)}) rotate({side===1?8:-70}) scale(.77)" opacity={1-ease(p,.95,.99)}>{@render fork()}</g>
  {/each}
{/snippet}

{@render definitions(id)}
{#if step===11}{@render resting()}{:else if step===12}{@render draining()}{:else if step===13}{@render shredding()}{/if}
