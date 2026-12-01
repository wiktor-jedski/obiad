<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { definitions, flesh } from './GrilledEggplantWithCoconutMilkFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { pulp } from './BainganBhartaFood.svelte';
  import { arch, boardSites, half } from './BabaGhanoushFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const shells=Array.from({length:8},(_,i)=>({i,x:47+(i%2)*62,y:94+Math.floor(i/2)*17}));
  const land=[[-20,-2],[5,-3],[25,0],[-8,2],[-24,0],[12,-1],[-5,-4],[2,1]];
</script>

{#snippet split()}
  {@const t=4*part(p,.035,.94)}
  {@const n=Math.min(3,Math.floor(t))}
  {@const f=t-n}
  {@const forward=part(f,.10,.65)}
  {@const travel=ease(f,.77,1)}
  {@const next=boardSites[Math.min(3,n+1)]}
  {@const tipX=mix(boardSites[n][0]+.88*mix(-56,58,forward),next[0]-.88*56,travel)}
  {@const tipY=mix(boardSites[n][1]-2.56,next[1]-2.56,travel)-19*(1-ease(f,0,.10))-19*ease(f,.66,.79)}
  {@render board()}
  {#each boardSites as xy,i (xy)}
    {@const run=part(t-i)}
    {@const cut=part(run,.10,.65)}
    {@const edge=mix(-56,58,cut)}
    {@const open=ease(run,.65,.90)}
    <g transform="translate({xy[0]} {xy[1]}) scale(.88 .64)">
      <clipPath id="{id}-whole{i}"><rect x={edge} y="-30" width={61-edge} height="65"/></clipPath>
      <clipPath id="{id}-severed{i}"><rect x="-58" y="-48" width={edge+58} height="100"/></clipPath>
      {#if cut<1}<use href="#{id}-burnt" clip-path="url(#{id}-whole{i})"/>{/if}
      {#if cut>0}<g clip-path="url(#{id}-severed{i})">
        {#each [0,1] as h (h)}
          <g transform="translate(0 {(h?1:-1)*15*open})">{@render half(id,h,open)}</g>
        {/each}
        {#if open<1}<path d="M-54 -4H58" clip-path="url(#{id}-outline)" stroke="#e9d39f" stroke-width="2.3" opacity={1-open}/>{/if}
      </g>{/if}
    </g>
  {/each}
  <g opacity={1-ease(p,.94,.99)}><ChefKnife transform="translate({tipX} {tipY}) rotate(55) scale(-.54 .54) translate(48 22)"/></g>
{/snippet}

{#snippet scrape()}
  {@const t=8*part(p,.025,.79)}
  {@const n=Math.min(7,Math.floor(t))}
  {@const f=t-n}
  {@const drain=part(p,.34,.97)}
  {@const tilt=ease(f,.08,.42)}
  {@const carry=ease(f,.44,.69)}
  {@const back=n<7?ease(f,.79,1):0}
  {@const loc=shells[n]}
  {@const next=shells[Math.min(7,n+1)]}
  {@const x=mix(mix(loc.x+.48*mix(-48,54,tilt),224+land[n][0],carry),next.x-.48*48,back)}
  {@const y=mix(mix(loc.y,92+land[n][1]-8,carry),next.y-9,back)-26*arch(carry)-18*arch(back)}
  <g transform="translate(4 24) scale(.48 .81)">{@render board()}</g>
  <!-- The colander handles rest on the rim; the liquid can be seen through the glass. -->
  <g transform="translate(224 96) scale(.93 1.56)" opacity=".36">{@render bowl()}</g>
  {#if drain>0}
    <path d="M{224-37*drain} {174-14*drain} Q224 {180-14*drain} {224+37*drain} {174-14*drain} Q{224+23*drain} 177 224 176 Q{224-23*drain} 177 {224-37*drain} {174-14*drain}Z" fill="#c6a575" stroke="#ba9b69" stroke-width="1"/>
    <ellipse cx="224" cy={174-14*drain} rx={37*drain} ry={4.5*drain} fill="#d9be91" stroke="#c0a778" stroke-width="1"/>
  {/if}
  {#each [-13,1,13] as dx,j (dx)}
    {@const drop=(p*7+j*.32)%1}
    <ellipse cx={224+dx} cy={123+(51-14*drain)*drop*drop} rx="1.25" ry="2.3" fill="#bd9c66" stroke="none" opacity={arch(drop)*(ease(p,.12,.29)-ease(p,.89,.98))}/>
  {/each}
  <g transform="translate(224 92) scale(.82 .73)">{@render colander()}</g>
  {#each shells as s (s.i)}
    {@const run=part(t-s.i)}
    {@const wiped=ease(run,.08,.42)}
    {@const place=ease(run,.69,.78)}
    <g transform="translate({s.x} {s.y}) scale(.48 .39)">
      <path d={flesh} fill="#796047" stroke="#443a32" stroke-width="5.8"/>
      <clipPath id="{id}-pulp{s.i}"><rect x={mix(-52,59,wiped)} y="-26" width="115" height="52"/></clipPath>
      {#if wiped<1}<use href="#{id}-flesh" clip-path="url(#{id}-pulp{s.i})"/>{/if}
      <path d="M-46 -5q12 -5 26 -3m22 13q14 6 35 4" fill="none" stroke="#ad9169" stroke-width="1.7"/>
    </g>
    {#if place>0}<g transform="translate({224+land[s.i][0]} {92+land[s.i][1]-2-1.6*Math.floor(s.i/3)}) scale({.88*place})">{@render pulp(s.i)}</g>{/if}
  {/each}
  {#if p<.845}
    {@const food=tilt*(1-ease(f,.69,.78))}
    <g transform="translate({x} {y-10*(1-ease(f,0,.08))-4*tilt-19*ease(p,.79,.845)}) rotate({-10+16*tilt-19*carry}) scale(.73)" opacity={1-ease(p,.79,.845)}>
      {@render spoon()}
      {#if food>0}<g transform="translate(0 -2) scale({food} {.9*food})">{@render pulp(n)}</g>{/if}
    </g>
  {/if}
  <g opacity={ease(p,.57,.72)}>{@render clock(240,48,'5–10′',part(p,.74,.97))}</g>
{/snippet}

{@render definitions(id)}
{#if step===6}{@render split()}{:else if step===7}{@render scrape()}{/if}
