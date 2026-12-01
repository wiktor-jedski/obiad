<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import NoodleNest from './NoodleNest.svelte';
  import RiceNoodlePrep from './RiceNoodlePrep.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { pot } from './OssobucoFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { leaf } from './NuttyChickenCurryFood.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { ring, jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { pieces, broth, beef, sauce } from './LemongrassBeefStewWithNoodlesFood.svelte';
  let { step, progress:p }: { step:number; progress:number } = $props();
  const id=$props.id();
  const bowls=[80,240];
  const bowlY=138;
  const sourceY=62;
  const sourceK=.68;
  const picked=[[0,1,4,5,7],[2,3,6,9,8]];
  const endSites=[[-32,-4,-12],[-7,-6,9],[18,-4,-4],[-20,4,13],[12,4,-3]];
  const bits=[[-37,0,9],[-18,-7,-13],[28,-5,26],[4,6,14],[-16,4,-21],[35,2,7],[10,-5,-11]];
  const quarters=[[-26,0,-12],[-7,-6,9],[13,0,20],[0,6,-6]];
  const portions=$derived(step===16?2*part(p,.19,.91):2);
  const scoops=$derived(step===17?2*part(p,.07,.87):step===18?2:0);
  const gone=$derived(step===17?ease(p,.88,.995):Number(step===18));
  const rice=(j:number)=>part(portions-j);
  const ladle=(j:number)=>part(scoops-j);
  const served=(j:number)=>ease(ladle(j),.677,.82);
  const sourceX=(x:number)=>160+(x-160)*sourceK;
  const py=(y:number)=>sourceY+(y-93)*sourceK;
  const noodleX=(j:number)=>160+(j?9:-9);
</script>

{#snippet noodles(k:number,yScale:number=1)}
  <g transform="scale({k} {k*yScale})"><NoodleNest/></g>
{/snippet}
{#snippet dish(j:number)}
  {@const fill=served(j)}
  <g transform="translate({bowls[j]} {bowlY})">
    {@render bowl()}
    <clipPath id="{id}-basin{j}"><ellipse rx="65" ry="14.5"/></clipPath>
    {#if fill>0}
      <!-- The stew spreads out from the ladle stream under the noodle bed. -->
      <g clip-path="url(#{id}-basin{j})">
        <ellipse cx={-10*(1-fill)} rx={76*fill} ry={23*fill} fill={sauce} stroke="none"/>
        <path d="M-59 1q8 -4 15 -3m71 11q9 .4 16 -2" fill="none" stroke="#e1ab68" stroke-width={1.4*fill}/>
      </g>
    {/if}
  </g>
{/snippet}
{#snippet noodleBundle(j:number)}
  {@const t=rice(j)}
  {@const scene=step===16?ease(p,.005,.16):1}
  {@const grab=ease(t,.06,.22)-ease(t,.74,.85)}
  {@const travel=ease(t,.23,.70)}
  {@const arch=Math.sin(Math.PI*travel)}
  {@const sx=mix(190+(j?5:-5),noodleX(j),scene)}
  {@const sy=mix(117,sourceY,scene)+(j?1:-1)*2}
  {@const nx=mix(sx,bowls[j],travel)}
  {@const ny=mix(sy,bowlY-1,travel)-39*arch}
  <g transform="translate({nx} {ny}) rotate({(j?-1:1)*(18*arch+3*(1-travel))}) scale({1-.26*grab} {1+.40*arch})">
    {@render noodles(mix(.79,1.30,travel),.86)}
  </g>
  {#if step===16 && t>0 && t<1}
    {@const retreat=ease(t,.80,1)}
    <g transform="translate({nx+15*retreat} {ny-6-20*(1-grab)-11*retreat}) rotate({j?-10:11}) scale(.69)" opacity={ease(t,0,.06)-retreat}>{@render tongs(1-grab)}</g>
  {/if}
{/snippet}
{#snippet sieveSource()}
  {@const scene=ease(p,.005,.16)}
  {@const exit=ease(p,.91,1)}
  <clipPath id="{id}-sieve"><rect x="110" y="98" width="205" height="63"/><rect x="248" y="90" width="65" height="8"/></clipPath>
  <g transform="translate({mix(190,160,scene)-118*exit} {mix(120,sourceY+3,scene)-47*exit}) scale({1-.19*scene}) translate(-190 -120)" opacity={1-exit}>
    <g clip-path="url(#{id}-sieve)"><RiceNoodlePrep action="drain" minutes={4} progress={0}/></g>
  </g>
{/snippet}
{#snippet source()}
  {@const taken=(ease(scoops,.13,.26)+ease(scoops,1.13,1.26))/2}
  <g transform="translate({160-140*gone} {sourceY-49*gone}) scale({sourceK}) translate(-160 -93)" opacity={1-gone}>
    {@render pot('#816c53')}
    <g transform="translate({43*taken} 0)">{@render broth(1-taken,1)}</g>
  </g>
{/snippet}
{#snippet stewPortion(j:number)}
  {@const t=ladle(j)}
  {@const touch=ease(t,.015,.15)}
  {@const gather=ease(t,.14,.27)}
  {@const travel=ease(t,.27,.61)}
  {@const tip=ease(t,.59,.70)-ease(t,.82,.92)}
  {@const back=ease(t,.82,1)}
  {@const sx=sourceX(j?203:116)}
  {@const sy=sourceY+2}
  {@const tx=bowls[j]-13}
  {@const lx=mix(sx,tx,travel)+14*back}
  {@const ly=mix(sy,bowlY-39,travel)-14*Math.sin(Math.PI*travel)-8*(1-touch)-28*back}
  {@const angle=34*tip-25*(1-touch)}
  {@const lipX=lx+14.6*Math.cos(angle*Math.PI/180)}
  {@const lipY=ly+14.6*Math.sin(angle*Math.PI/180)}
  {#if step===17 && t>0 && t<1}
    {@render jet(t,.607,.795,lipX,lipY,bowls[j]-3,bowlY,sauce,6.2)}
    <g transform="translate({lx} {ly}) rotate({angle}) scale(1.12) translate(11 1)" opacity={ease(t,0,.05)-ease(t,.91,1)}>
      <KitchenLadle full={gather-ease(t,.62,.81)} liquid={sauce}/>
    </g>
  {/if}
  {#each picked[j] as i,k (i)}
    {@const b=pieces[i]}
    {@const left=ease(t,.635+k*.018,.76+k*.015)}
    {@const site=endSites[k]}
    {@const cx=mix(sourceX(b[0]),lx+(k<3?k-1:k-3.5)*7+5*tip,gather)}
    {@const cy=mix(py(b[1]+1.6),ly-4+(k<3?-2:1)+4*tip,gather)}
    {@const size=mix(mix(sourceK*b[3],.44,gather),.78,left)}
    <g transform="translate({mix(cx,bowls[j]+(j?-1:1)*site[0],left)} {mix(cy,bowlY+site[1]-1,left*left)}) rotate({mix(b[2]+angle*gather,site[2],left)}) scale({size} {size*.86})">{@render beef(1,mix(.45,0,gather))}</g>
  {/each}
{/snippet}
{#snippet garnish(j:number)}
  {@const t=part(p,.015+j*.14,.52+j*.14)}
  {@const lip=bowls[j]+18}
  {#if t<1}<g transform={tipPose(Math.min(.81,t),lip,70,37,67)} opacity={1-ease(t,.81,1)}>{@render plate()}</g>{/if}
  {#each bits as bit,i (bit)}
    {@const order=i/(bits.length-1)}
    {@const fall=ease(t,.24+.36*order,.43+.36*order)}
    <g transform="{feedPose(t,lip,70,37,bit[0]/47,bit[1]/8,order,bowls[j]+bit[0]*(j?-1:1),bowlY+bit[1]-3)} rotate({bit[2]+15*fall}) scale({.69+.17*fall})">
      {#if i%3===1}<g transform="scale(.98)">{@render leaf()}</g>{:else}{@render ring(i)}{/if}
    </g>
  {/each}
{/snippet}
{#snippet wedges()}
  {@const bring=ease(p,.52,.70)}
  {@const pinch=ease(p,.71,.76)-ease(p,.93,.99)}
  {@const up=ease(p,.75,.81)-ease(p,.89,.97)}
  {@const squeeze=ease(p,.805,.84)-ease(p,.865,.90)}
  {@const sx=160+206*(1-bring)}
  {@const sy=78-13*(1-bring)}
  <clipPath id="{id}-wedge"><rect x="-28" y="-.4" width="56" height="24"/></clipPath>
  <g transform="translate({sx} {sy}) scale(.68 .83)">{@render plate()}</g>
  {#each quarters as q,i (q)}
    {@const pickup=i===0?up:0}
    {@const x=mix(sx+q[0],bowls[0]+7,pickup)}
    {@const y=mix(sy+q[1],bowlY-47,pickup)-14*Math.sin(Math.PI*pickup)}
    <g transform="translate({x} {y}) rotate({q[2]+(i===0?47*pickup:0)}) scale(.80 {.81*(1-(i===0?.34*squeeze:0))})" clip-path="url(#{id}-wedge)">{@render limeHalf()}</g>
    {#if !i && pinch>0}<g transform="translate({x} {y+1-16*(1-pinch)}) rotate(-12) scale(.58)" opacity={Math.min(1,pinch*3)}>{@render tongs(1-pinch)}</g>{/if}
  {/each}
  {#each [0,1,2,3,4] as i (i)}
    {@const f=part(p,.818+i*.008,.851+i*.008)}
    {#if f>0 && f<1}<path d="M0 -3q-3 4 -.6 5q3 1 1.8 -2Z" transform="translate({bowls[0]+8+(i-2)*2.8*f} {mix(bowlY-40,bowlY-2,f*f)})" fill="#d5dc8c" stroke="#aeb872" stroke-width=".7"/>{/if}
  {/each}
{/snippet}

{#if step===16}{@render sieveSource()}{:else if step===17 && gone<1}{@render source()}{/if}
{#each bowls as bx,j (bx)}
  {@const place=step===16?ease(p,.025,.18):1}
  <g transform="translate({(j?1:-1)*60*(1-place)} {18*(1-place)})" opacity={place}>{@render dish(j)}</g>
  {@render noodleBundle(j)}
  {#if step>=17}
    {#if served(j)>0}
      <!-- Leave both ends of the noodles visible through the gravy. -->
      <clipPath id="{id}-gravy{j}"><ellipse cx={bx-3} cy={bowlY} rx={54*served(j)} ry={11.5*served(j)}/></clipPath>
      <g clip-path="url(#{id}-gravy{j})" opacity={.35*served(j)}><ellipse cx={bx} cy={bowlY} rx="56" ry="12" fill={sauce} stroke="none"/></g>
    {/if}
    {@render stewPortion(j)}
    <g opacity={.48*served(j)}>{@render steam(bx,bowlY-15,p+j*.4)}</g>
  {/if}
{/each}
{#if step===18}
  {@render garnish(0)}{@render garnish(1)}
  {#if p>.52}{@render wedges()}{/if}
{/if}
