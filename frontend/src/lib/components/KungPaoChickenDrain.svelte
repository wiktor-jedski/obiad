<svelte:options namespace="svg" />
<script lang="ts">
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { meat, chickenBit, glass, marinade } from './KungPaoChickenFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const time=$derived(3*part(p,.035,.61));
  const sink=$derived(ease(p,.595,.72));
  const emptied=$derived(ease(p,.77,.919));
  const degrees=$derived((40*ease(p,.70,.77)+52*emptied)*(1-ease(p,.925,.99)));
  const bx=$derived(92+25*sink);
  const by=$derived(126-46*sink);
  const angle=$derived(degrees*Math.PI/180);
  const groups=[[0,1,6,7],[2,3,8,9],[4,5,10,11]];
  function liftPos(k:number,f:number){
    const group=groups[k];
    const x=92+meat[group[0]][0]*.82+7;
    const y=137;
    const carry=ease(f,.21,.65);
    const ret=ease(f,.77,1);
    const nx=k<2?92+meat[groups[k+1][0]][0]*.82+7:280;
    return {x:mix(mix(x,224+(k-1)*21,carry),nx,ret),y:mix(mix(y,132,carry)-42*Math.sin(Math.PI*carry),k<2?y:52,ret)-24*Math.sin(Math.PI*ret)};
  }
</script>

{#snippet spoon(k:number,f:number)}
  {@const at=liftPos(k,f)}
  <g transform="translate({at.x} {at.y+4}) rotate({-17*ease(f,.63,.74)*(1-ease(f,.76,.98))}) scale(.89)" opacity={1-ease(p,.60,.65)}>{@render slotted()}</g>
{/snippet}

<g transform="translate({-16-40*(1-sink)} {67+45*(1-sink)}) scale(.67)" opacity={sink}>{@render basin()}</g>
<g transform="translate({224+25*sink} {134+9*sink}) scale(.73 .84)">{@render plate()}</g>
<g transform="translate({bx} {by}) rotate({degrees}) scale(.86)">
  {@render glass(degrees===0 && emptied===0?1:0)}
  {#if degrees>0 && emptied<1}
    {@const surface=mix(25,69*Math.sin(angle),ease(p,.70,.77))}
    <defs><clipPath id="{id}-inside"><path d="M-69 0 Q0 -34 69 0 Q62 36 28 48 Q0 55 -28 48 Q-63 35 -69 0Z"/></clipPath></defs>
    <g clip-path="url(#{id}-inside)">
      <g transform="rotate({-degrees})" stroke="none">
        <rect x="-76" y={surface} width="152" height="65" fill={marinade} fill-opacity=".77"/>
        <ellipse cy={surface} rx="76" ry={Math.max(0,10*Math.cos(angle))} fill="#b67c56"/>
      </g>
    </g>
  {/if}
</g>
{#if p<.65}
  {@const batch=Math.min(2,Math.floor(time))}
  {@render spoon(batch,time-batch)}
{/if}
{#each groups as group,batch (group)}{#each group as i,j (i)}
  {@const t=Math.max(0,Math.min(1,time-batch))}
  {@const gather=ease(t,.06,.24)}
  {@const carry=ease(t,.21,.65)}
  {@const drop=ease(t,.64,.77)}
  {@const at=liftPos(batch,Math.min(.65,Math.max(.21,t)))}
  {@const destX=224+meat[i][0]*.69+25*sink}
  {@const destY=131+meat[i][1]*.70+9*sink}
  {@const x=mix(mix(92+meat[i][0]*.82,at.x+(j%2?7:-7),gather),destX,drop)}
  {@const y=mix(mix(138+meat[i][1]*.80,at.y+(j<2?-5:2),gather),destY,drop)}
  <g transform="translate({x} {y}) rotate({i*31%53-24}) scale(.74)">{@render chickenBit(i,0,.39)}</g>
  {#if carry>.09 && carry<.79 && j===0}<path d="M{at.x-1} {at.y+9}v{2+8*Math.sin(carry*Math.PI)}" stroke={marinade} stroke-width="2" opacity={Math.sin(carry*Math.PI)}/>{/if}
{/each}{/each}
{#if p>.76 && p<.94}
  {@const x=bx+69*.86*Math.cos(angle)}
  {@const y=by+69*.86*Math.sin(angle)}
  {@const head=part(p,.77,.799)}
  {@const tail=part(p,.913,.94)}
  <path d="M{x} {y} Q{x+3} {y+10} {x+3} 178" fill="none" stroke={marinade} stroke-width="4.6" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>
{/if}
