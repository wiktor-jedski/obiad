<svelte:options namespace="svg" />
<script lang="ts">
  import Leftovers from './BreadOmeletteLeftovers.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { casserole } from './BeefBourguignonFood.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { herbs } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { riceMound } from './LambBiryaniFood.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { cookedPortion, wholeSpices, spice, pool, lamb, meat } from './LambRoganJoshFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const coriander=sites(28), spoons=[[1,2],[3,4]], placed=[[-31,-5],[-13,-7],[-24,4],[-7,2]];
  const groups=[-1,0,0,1,1,-1];
</script>

{#snippet garnishedLamb(i:number)}
  {@render lamb(i,1,.65,1)}
  <g transform="translate(1 -4) rotate({i*28}) scale(.63)">{@render herbs(i)}</g>
{/snippet}
{#snippet serve()}
  {@const scatter=part(p,.005,.30)}
  {@const arrange=ease(p,.29,.45)}
  {@const present=ease(p,.85,.985)}
  {@const potX=mix(160,77,arrange)-194*present}
  {@const potY=mix(93,92,arrange)}
  {@const size=mix(1,.54,arrange)}
  {@const px=mix(446,230,arrange)-70*present}
  {@const py=mix(129,122,present)}
  {@const ps=mix(1.21,1.93,present)}
  {@const time=2*part(p,.45,.85)}
  {@const k=Math.min(1,Math.floor(time))}
  {@const f=time-k}
  {@const dip=ease(f,.035,.20)}
  {@const lift=ease(f,.23,.32)}
  {@const travel=ease(f,.32,.63)}
  {@const tip=ease(f,.63,.74)-ease(f,.83,.88)}
  {@const back=ease(f,.865,1)}
  {@const site=spoons[k]}
  {@const mx=(meat[site[0]][0]+meat[site[1]][0])/2}
  {@const my=(meat[site[0]][1]+meat[site[1]][1])/2}
  {@const pourX=px-(k?16:21)*ps}
  {@const nextX=k?275:potX+size*(meat[3][0]+meat[4][0])/2}
  {@const lx=mix(mix(potX+size*mx,pourX,travel),nextX,back)}
  {@const ly=mix(mix(potY+size*my-25*(1-dip)-10*lift,py-29,travel)-28*Math.sin(Math.PI*travel),k?78:potY+size*(meat[3][1]+meat[4][1])/2-25,back)-(k?6:14)*Math.sin(Math.PI*back)}
  {@const poured=ease(time,.72,.83)+ease(time,1.72,1.83)}
  {#if present<1}
    <g transform="translate({potX} {potY}) scale({size})">
      <g transform="translate(-160 -93)">{@render casserole(-1,'#795d42')}</g>
      <g transform="scale({1-.034*poured} {1-.073*poured})">{@render pool(1,1,1)}</g>
      {#each wholeSpices as s (s.i)}<g transform="translate({s.x} {s.y}) rotate({s.i%3*13}) scale(.69)" opacity=".8">{@render spice(s.kind)}</g>{/each}
      {#each meat as m,i (m)}
        {#if groups[i]===-1 || time<=groups[i]+.20}<g transform="translate({m[0]} {m[1]-1})">{@render lamb(i,1,.65,1)}</g>{/if}
      {/each}
      <g transform="translate(-160 -93)">
        {#if scatter<1}<g transform={tipPose(Math.min(scatter,.8),161,62,39,71)} opacity={1-ease(scatter,.8,1)}>{@render bowl()}</g>{/if}
        {#each coriander as s (s.i)}
          {#if s.i%3===0 || time<.20+(s.i%2)}<g transform={feedPose(scatter,161,62,39,s.x,s.y,s.i/27,160+75*s.x,93+16*s.y)}><g transform="rotate({s.angle}) scale(.86)">{@render herbs(s.i)}</g></g>{/if}
        {/each}
      </g>
      <g transform="translate(-21 -12)">{@render steam(p,.53)}</g>
    </g>
  {/if}
  <g transform="translate({px} {py}) scale({ps})">
    <g transform="scale(1 1.17)">{@render plate()}</g>
    <g transform="translate(22 -2) rotate(4)">{@render riceMound(25,11,1)}</g>
    {#if poured>0}
      <g transform="translate({-21+2*poured} -1) scale({.22*Math.min(1,poured)+.09*Math.max(0,poured-1)} {.44*Math.min(1,poured)+.14*Math.max(0,poured-1)})">{@render pool(1,1,1)}</g>
      {#each placed as pos,j (pos)}
        {#if time>Math.floor(j/2)+.835+(j%2)*.018}<g transform="translate({pos[0]} {pos[1]}) scale(.59)">{@render garnishedLamb(spoons[Math.floor(j/2)][j%2])}</g>{/if}
      {/each}
      <g transform="translate(-20 -9) scale(.73)">{@render steam(p,.57*Math.min(1,poured))}</g>
    {/if}
  </g>
  {#if p>=.45 && time<2}
    {@const flow=ease(f,.675,.72)-ease(f,.80,.837)}
    {#if flow>0}<path d="M{lx+7} {ly+1}Q{lx+12} {ly+11} {mix(lx+7,pourX,ease(f,.675,.72))} {mix(ly+2,py-1,ease(f,.675,.72))}" fill="none" stroke="#ad512c" stroke-width={5.5*flow}/>{/if}
    <g transform="translate({lx} {ly}) rotate({32*tip}) scale(.94) translate(11 1)" opacity={ease(time,0,.045)-ease(time,1.94,2)}><KitchenLadle full={ease(f,.18,.27)-ease(f,.70,.82)} liquid="#ab512d"/></g>
    {#each site as index,j (index)}
      {@const drop=part(f,.701+j*.018,.835+j*.018)}
      {@const load=ease(f,.20,.31)}
      {@const x=mix(mix(potX+size*meat[index][0],lx+(j?5:-5),load),px+ps*placed[2*k+j][0],drop)}
      {@const y=mix(mix(potY+size*(meat[index][1]-1),ly-2-j*.86,load),py+ps*placed[2*k+j][1],drop*drop)}
      {#if f>.20 && drop<1}<g transform="translate({x} {y}) rotate({16*tip*(1-drop)}) scale({mix(mix(size,.49,load),.59*ps,drop)})">{@render garnishedLamb(index)}</g>{/if}
    {/each}
  {/if}
{/snippet}

{#snippet chill()}
  <!-- Keep the two-hour limit; a conditional hot-weather time isn't part of this caption. -->
  <clipPath id="{id}-fridge"><path d="M0 0H320V200H0V101H138V81H0Z"/></clipPath>
  <g clip-path="url(#{id}-fridge)"><Leftovers step={6} progress={part(p,.30,.97)}>
    {#snippet leftovers()}<g transform="scale(.47 .65)">{@render cookedPortion()}{#each coriander.slice(0,13) as s (s.i)}<g transform="translate({73*s.x} {14*s.y})">{@render herbs(s.i)}</g>{/each}</g>{/snippet}
  </Leftovers></g>
  <g transform="translate(75 147)">{@render steam(p,1-ease(p,0,.33))}</g>
{/snippet}
{#snippet reheat()}
  {@const heat=ease(p,.035,.35)}
  {@const stir=part(p,.19,.82)}
  {@const angle=4*Math.PI*ease(stir,.10,.9)}
  {@const hot=ease(p,.42,.90)}
  {@const dip=ease(stir,0,.1)-ease(stir,.9,1)}
  {@render casserole(.78*heat,'#795d42')}
  <g transform="translate(160 93) scale(.85 .88)">
    {@render pool(1,1,1)}
    {#each wholeSpices as s (s.i)}<g transform="translate({s.x*Math.cos(angle)-4.5*s.y*Math.sin(angle)} {s.y*Math.cos(angle)+s.x/4.5*Math.sin(angle)}) rotate({s.i*13+20*Math.sin(angle)}) scale(.7)">{@render spice(s.kind)}</g>{/each}
    {#each meat as m,i (m)}<g transform="translate({m[0]*Math.cos(angle)-m[1]*4.5*Math.sin(angle)} {m[1]*Math.cos(angle)+m[0]/4.5*Math.sin(angle)})">{@render garnishedLamb(i)}</g>{/each}
  </g>
  {@render bubbles(p,160,93,65,13,.63*hot)}
  {#if dip>0}<g opacity={dip}><WoodenSpoon x={160+2*(1-dip)+42*Math.sin(angle)} y={93+8*Math.cos(angle)-34*(1-dip)} angle={22+16*Math.sin(angle)}/></g>{/if}
  {#each [-46,0,46] as x,i (x)}<g transform="translate({160+x} {85+i%2*4}) scale(.93 {1+hot*.67})">{@render steam(p+i*.22,hot)}</g>{/each}
{/snippet}
{#if step===16}{@render serve()}{:else if step===17}{@render chill()}{:else if step===18}{@render reheat()}{/if}