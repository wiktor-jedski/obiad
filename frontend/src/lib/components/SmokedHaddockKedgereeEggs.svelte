<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { steam, bubbles } from './PierogiFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { egg } from './MushroomCroquetteFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const eggs=[[-.75,.10,-24],[0,-.24,6],[.73,.10,25]];
  const places=[78,158,238];
  const panels=['-18,-26 2,-26 0,-12 -5,-8 -11,-11 -18,-5','2,-26 19,-26 19,-5 12,-7 5,-4 -5,-8 0,-12','-18,-5 -11,-11 -5,-8 0,-1 -5,5 -12,4 -18,10','-5,-8 5,-4 12,-7 19,-5 19,11 12,7 6,10 -5,5 0,-1','-18,10 -12,4 -5,5 6,10 1,17 4,25 -18,25','6,10 12,7 19,11 19,25 4,25 1,17'];
  const xEdges=[-26,-8,8,26];
</script>

{#snippet water(heat:number)}
  <ellipse cx="160" cy="112" rx="60" ry="15" fill="#a4cdd0" opacity=".4" stroke="none"/>
  <path d="M109 114q9 5 19 5m45 5q12 -.3 25 -4" stroke="#e1f1e7" fill="none" stroke-width="1.55"/>
  {@render bubbles(p,heat)}
{/snippet}
{#snippet boil()}
  {@const hot=ease(p,.08,.56)}
  <g transform="translate(160 110) scale(1.25) translate(-160 -112)">
    {@render burner(160,168,.32+.61*ease(p,0,.24))}<SoupVessel fill="#9cc3c5"/>
    {#each eggs as e,i (e)}<g transform="translate({160+e[0]*61*.76} {112+e[1]*61*.22+hot*Math.sin(30*p+i)*.4}) scale(.59 .36) rotate({e[2]})">{@render egg(true)}</g>{/each}
    {@render water(hot)}<g transform="translate(155 95)">{@render steam(p,hot)}</g>
  </g>
  <g opacity={ease(p,.25,.49)}>{@render clock(263,52,'8 min',part(p,.40,.96))}</g>
{/snippet}
{#snippet drain()}
  {@const setup=ease(p,0,.20)}
  {@const pour=part(p,.20,.63)}
  {@const flow=ease(pour,.21,.33)-ease(pour,.63,.79)}
  {@const cold=ease(p,.63,.72)-ease(p,.89,.97)}
  {@const rx=214+24*(1-setup)}
  {@const s=mix(1.25,52/61,setup)}
  {@const px=mix(160,98,setup)}
  {@const py=mix(110,80,setup)}
  <g opacity={setup}>{@render basin()}</g>
  <g opacity={1-setup} transform="translate(160 110) scale(1.25) translate(-160 -112)">{@render burner(160,168,.91*(1-setup))}</g>
  <defs>
    <g id="{id}-colander">{@render colander()}</g>
    <clipPath id="{id}-front"><path d="M-60 0A60 13 0 0 0 60 0V50H-60Z"/></clipPath>
  </defs>
  <g opacity={setup} transform="translate({rx} 116) scale(.86)"><use href="#{id}-colander"/></g>
  {#if pour<1}<g opacity={1-ease(pour,.80,.91)} transform={pour>0?tipPose(pour,150,80,52,61)+' translate(-160 -112)':`translate(${px} ${py}) scale(${s}) translate(-160 -112)`}>
    <SoupVessel fill="#828f8f"/>
    <g transform="translate({160+59*ease(pour,.22,.77)} 112) scale({1-ease(pour,.22,.77)} {1-.78*ease(pour,.22,.77)})"><ellipse rx="60" ry="15" fill="#a4cdd0" stroke="none"/></g>
  </g>{/if}
  {@render stream(150,80,205,116,'#a4ced1',6.6,flow)}
  {#each eggs as e,i (e)}
    {@const free=ease(pour,.24+i*.18,.43+i*.18)}
    <g transform={setup===1?feedPose(pour,150,80,52,e[0],e[1],i/2,rx+e[0]*37,115+e[1]*6):`translate(${px+s*e[0]*61*.76} ${py+s*e[1]*61*.22})`}>
      <g transform="scale({.59*s+.20*free} {.36*s+.40*free}) rotate({e[2]+38*free})">{@render egg(true)}</g>
    </g>
  {/each}
  {#if pour<.2}<g transform="translate({px} {py}) scale({s}) translate(-160 -112)" opacity={1-pour*5}>{@render water(.92*(1-setup))}</g>{/if}
  <g opacity={setup} transform="translate({rx} 116) scale(.86)"><use href="#{id}-colander" clip-path="url(#{id}-front)"/></g>
  <g transform="translate({rx} 105)">{@render steam(p,.67*ease(pour,.25,.69)*(1-ease(p,.67,.91)))}</g>
  {#if p>.58}<g opacity={ease(p,.58,.67)-ease(p,.90,.99)}>{@render shower(rx+2+12*Math.sin(cold*p*9),45,53,cold)}</g>{/if}
  {#each [-21,-7,8,20] as dx,i (dx)}{@const d=(p*8+i*.27)%1}<path d="M0 -3q-3 3 -.6 4.8q2.8 .8 .6 -4.8Z" transform="translate({rx+dx} {149+20*d})" fill="#aed4d7" stroke="none" opacity={Math.max(flow,cold)*(1-d*.7)}/>{/each}
{/snippet}
{#snippet peel()}
  {@render board()}
  {#each places as x,i (x)}
    {@const f=3*part(p,.02,.97)-i}
    {@const tap=ease(f,.01,.095)-ease(f,.095,.15)}
    <g transform="translate({x} {119-9*tap}) rotate({6*tap})">
      {@render egg(false)}
      {#each panels as points,j (points)}
        {@const free=ease(f,.15+.10*j,.43+.10*j)}
        {@const side=j%2?1:-1}
        <clipPath id="{id}-shell-{i}-{j}"><polygon {points}/></clipPath>
        <g transform="translate({side*(18+(j%3)*1.3)*free} {(16+j%3*3)*free-5*Math.sin(Math.PI*free)}) rotate({side*26*free})"><g clip-path="url(#{id}-shell-{i}-{j})">{@render egg(true)}</g></g>
      {/each}
      {#if f>.145 && f<.35}<path d="M-14 -5l5 -5 5 2 4 7 -5 6 6 8" fill="none" stroke="#a07859" stroke-width="1.4"/>{/if}
    </g>
  {/each}
{/snippet}
{#snippet chop()}
  {@const t=3*part(p,.025,.97)}
  {@render board()}
  {#each places as x,i (x)}
    {@const f=t-i}
    {@const half=ease(f,.23,.39)}
    {@const first=ease(f,.55,.65)}
    {@const second=ease(f,.83,.94)}
    <g transform="translate({x} 122)">
      {#each [-1,1] as side (side)}
        <clipPath id="{id}-half-{i}-{side}"><rect x="-26" y={side<0?-19:0} width="52" height="19"/></clipPath>
        {#each [0,1,2] as c (c)}
          {@const split=c===0?first:c===1?(first+second)/2:second}
          <clipPath id="{id}-dice-{i}-{side}-{c}"><rect x={xEdges[c]} y="-25" width={xEdges[c+1]-xEdges[c]} height="50"/></clipPath>
          <g transform="translate({c===0?-8*first:c===1?0:8*second} {side*(13*half+(c===1?1:4)*split)}) rotate({side*(c-1)*11*split} {(xEdges[c]+xEdges[c+1])/2} 0)">
            <g clip-path="url(#{id}-dice-{i}-{side}-{c})">
              <g transform="scale(1 {1-.78*half})" clip-path="url(#{id}-half-{i}-{side})"><g transform="rotate(90)">{@render egg(false)}</g></g>
              {#if half>0}<g transform="scale(1 {half})">
                <ellipse cy={side*1.6} rx="23" ry="9.4" fill="#e2d9bf" stroke="#ada38e" stroke-width="1.1"/>
                <ellipse rx="23" ry="8.8" fill="#fff6de" stroke="#b3aa95" stroke-width="1"/>
                <ellipse cx="-1" rx="12.2" ry="6.3" fill="#ecb63f" stroke="#d49d36" stroke-width="1"/>
              </g>{/if}
            </g>
          </g>
        {/each}
      {/each}
      {#if f>=0 && f<1}
        {#if f<.39}
          {@const slice=ease(f,.05,.28)}
          {@const direction=i===2?-1:1}
          <ChefKnife transform="translate({direction*(25-51*slice)} {-15*(1-ease(f,0,.05))-15*ease(f,.28,.39)}) scale({direction} 1) rotate(-16) scale(.56) translate(48 22)"/>
        {:else}
          {@const n=f<.68?0:1}
          {@const cross=part(f,n?.68:.39,n?.96:.67)}
          {@const down=ease(cross,.05,.64)-ease(cross,.66,1)}
          <g opacity={1-ease(f,.97,1)}><ChefKnife transform="translate({n?8:-8} {-24+45*down}) rotate(-104) scale(.61) translate(48 22)"/></g>
        {/if}
      {/if}
    </g>
  {/each}
{/snippet}

{#if step===12}{@render boil()}{:else if step===14}{@render drain()}{:else if step===15}{@render peel()}{:else if step===16}{@render chop()}{/if}
