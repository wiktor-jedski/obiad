<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { patio, coal } from './ChickenMandiCharcoal.svelte';
  import { enamelFoil } from './BeefBourguignonFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { blades, vapour } from './BainganBhartaFood.svelte';
  import { definitions } from './GrilledEggplantWithCoconutMilkFood.svelte';
  import { arch, boardSites, eggplant, punctures } from './BabaGhanoushFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const grateSites=[[-38,-15],[35,-15],[-38,14],[35,14]];
  const landing=[[-34,-7],[30,-7],[-34,5],[30,5]];
  const bars=Array.from({length:15},(_,i)=>(i-7)*13);
  const coals=Array.from({length:37},(_,i)=>({x:(i%9-4)*21+8*(Math.floor(i/9)%2),y:(Math.floor(i/9)-1.5)*16,a:(i*39)%115}));
  const puncture=(k:number)=>{const a=boardSites[Math.floor(k/3)],b=punctures[k%3];return [a[0]+.88*b[0],a[1]+.86*b[1]]};
</script>

<!-- The open kettle and metal bars follow the outdoor barbecue used for grilled corn. -->
{#snippet barbecue(heat:number,oil=0,loaded=false)}
  <path d="M-49 22l-8 51 6 1 14 -52 M45 21l11 53 6 -1 -6 -54" fill="#a0aeac"/>
  <path d="M-88 -1Q-84 47 -25 55Q0 62 32 52Q83 42 88 -1Z" fill="#486169"/>
  <path d="M-75 18Q-64 35 -47 39" stroke="#a4bab8" stroke-width="2.5" fill="none"/>
  <ellipse rx="89" ry="39" fill="#343738"/>
  <clipPath id="{id}-rack"><ellipse rx="85" ry="35.5"/></clipPath>
  <g clip-path="url(#{id}-rack)">
    <ellipse rx="83" ry="35" fill="#c56536" opacity={heat*.72} stroke="none"/>
    {#each coals as c (c)}<g transform="translate({c.x} {c.y}) rotate({c.a})">{@render coal(heat)}</g>{/each}
    {#each bars as x (x)}
      <path d="M{x-14} -39l31 79" fill="none" stroke="#41484a" stroke-width="4.7"/>
      <path d="M{x-15} -39l31 79" fill="none" stroke="#a1abaa" stroke-width="1.55"/>
      {#each [-13,12] as y,j (y)}
        {@const reach=j?(80-x)/160:(x+80)/160}
        <path d="M{x+y*.39-1} {y-5}l4 10" fill="none" stroke="#f1d78c" stroke-width="2.1" opacity={ease(oil,j+reach-.06,j+reach+.04)}/>
      {/each}
    {/each}
    {#if loaded}<ellipse rx="86" ry="36" fill="#343738" stroke="none" opacity=".42"/>{/if}
  </g>
  <ellipse rx="88" ry="38" stroke="#899b9a" stroke-width="2.4" fill="none"/>
  <g transform="translate(0 39)">
    <ellipse rx="15" ry="10" fill="#b7c4c0" stroke="#4e6263"/>
    <g transform="rotate({-56+112*heat})"><path d="M-9 -1q1 -6 6 -6l1 6Zm12 -1q4 -3 7 0l-6 4Z" fill="#596d6d" stroke="none"/><path d="M0 0v-8" stroke="#f3ebd8" stroke-width="3"/></g>
    <circle r="1.8" fill="#556765" stroke="none"/>
  </g>
{/snippet}

{#snippet preheat()}
  {@const hot=ease(p,.08,.74)}
  {@render patio()}
  <g transform="translate(154 99) scale(1.19)">{@render barbecue(hot)}</g>
  {@render vapour(144,70,p,.78*hot)}
  <g transform="translate(266 143)" stroke="#617478" stroke-width="1.5">
    <circle r="22" fill="#ececda"/><path d="M-15 6A16 16 0 0 1 15 6" fill="none" stroke="#87958e" stroke-width="3"/>
    <path d="M3 -15q9 1 12 11" stroke="#d78550" stroke-width="3.4" fill="none"/>
    <path d="M-12 0l-2 -1m5 -8 -2 -2m10 -1v-3m9 6 2 -2m4 10 2 -.6" stroke="#6e7770"/>
    <path d="M0 0l-12 4" transform="rotate({148*hot})" fill="none" stroke="#a34832" stroke-width="2.9"/><circle r="2.2" fill="#556461"/>
  </g>
{/snippet}

{#snippet oilGrate()}
  {@const dip=ease(p,.02,.13)-ease(p,.14,.24)}
  {@const travel=ease(p,.15,.29)}
  {@const first=ease(p,.29,.55)}
  {@const across=ease(p,.55,.63)}
  {@const second=ease(p,.63,.88)}
  {@const leave=ease(p,.88,.98)}
  {@const x=mix(39,81+171*(first-second),travel)}
  {@const y=mix(70+16*dip,86+26*across,travel)-19*arch(travel)-29*leave}
  {@render patio()}
  <g transform="translate(167 100) scale(1.09)">{@render barbecue(1,first+second)}</g>
  <g transform="translate(39 86) scale(.43 .46)">{@render bowl()}<ellipse rx="64" ry="13" fill="#cfb049" stroke="#9b863e"/><path d="M-42 -2q10 -4 17 -3" fill="none" stroke="#ffeb99" stroke-width="3"/></g>
  <g transform="translate({x+14*leave} {y}) rotate({19-22*second}) scale(.81) translate(0 -5)" opacity={1-leave}>{@render brushHead()}<path d="M-10 4l4 1 4 -.6 4 1 6 -.7" stroke="#d4b852" fill="none" stroke-width="2" opacity={ease(p,.09,.15)}/></g>
{/snippet}

{#snippet prick()}
  {@const t=12*part(p,.035,.94)}
  {@const k=Math.min(11,Math.floor(t))}
  {@const f=t-k}
  {@const hit=ease(f,.04,.39)-ease(f,.49,.79)}
  {@const move=ease(f,.72,1)}
  {@const a=puncture(k)}
  {@const b=puncture(Math.min(11,k+1))}
  {@render board()}
  {#each boardSites as xy,i (xy)}
    <g transform="translate({xy[0]} {xy[1]}) scale(.88 .86)">{@render eggplant(id,0,Math.floor(t)-3*i+ease(f,.39,.49))}</g>
  {/each}
  <g opacity={1-ease(p,.94,.99)}><ChefKnife transform={blades(mix(a[0],b[0],move),mix(a[1],b[1],move)-24*(1-hit),-53,.60)}/></g>
{/snippet}

{#snippet roast()}
  {@const lower=ease(p,.025,.17)}
  {@const t=8*part(p,.29,.91)}
  {@const k=Math.min(7,Math.floor(t))}
  {@const f=t-k}
  {@render patio()}
  <g transform="translate(154 103) scale(1.1)">{@render barbecue(1,2,true)}</g>
  {#each grateSites as loc,i (loc)}
    {@const load=i===3?lower:1}
    {@const turn=ease(t,i+.16,i+.69)+ease(t,i+4.16,i+4.69)}
    {@const lift=Math.abs(Math.sin(Math.PI*turn))}
    {@const cook=ease(p,.26+i*.023,.78+i*.035)}
    {@const x=154+loc[0]*1.1+36*(1-load)}
    {@const y=103+loc[1]*1.1-61*(1-load)-8*lift}
    <g transform="translate({x} {y}) rotate({-4-10*lift}) scale(.73 {.73-.22*cook-.13*lift}) skewX({10*lift})">{@render eggplant(id,cook,3,turn*Math.PI)}</g>
    {#if i===3 && p<.26}<g transform="translate({x+8} {y-1-18*ease(p,.19,.26)}) scale(.70)" opacity={1-ease(p,.21,.26)}>{@render tongs(ease(p,.17,.22))}</g>{/if}
  {/each}
  {#if p>=.27 && p<.96}
    {@const loc=grateSites[k%4]}
    {@const next=grateSites[(k+1)%4]}
    {@const transit=ease(f,.78,1)}
    {@const clamp=ease(f,0,.17)-ease(f,.69,.88)}
    <g transform="translate({154+1.1*mix(loc[0],next[0],transit)+9} {103+1.1*mix(loc[1],next[1],transit)-8*arch(ease(f,.16,.69))-21*(1-clamp)}) scale(.72)" opacity={ease(p,.27,.29)-ease(p,.91,.96)}>{@render tongs(1-clamp)}</g>
  {/if}
  {@render vapour(156,75,p,.54*ease(p,.32,.56),true)}
  <g transform="translate(47 39) scale(1.13) translate(-47 -39)">{@render clock(47,39,'25–30′',part(p,.27,.92))}</g>
{/snippet}

{#snippet rest()}
  {@const load=4*part(p,.025,.59)}
  {@const zoom=ease(p,.59,.72)}
  {@const bx=mix(228,157,zoom)}
  {@const by=mix(127,121,zoom)}
  {@const size=mix(.92,1.30,zoom)}
  {@const lid=ease(p,.68,.83)}
  {@const cool=part(p,.83,.98)}
  <g transform="translate({81-172*zoom} 108) scale(.76)">{@render barbecue(1,2,true)}</g>
  <g transform="translate({bx} {by}) scale({size})">{@render bowl()}</g>
  {#each grateSites as loc,i (loc)}
    {@const f=part(load-i)}
    {@const move=ease(f,.16,.78)}
    {@const x=mix(81+.76*loc[0]-172*zoom,bx+size*landing[i][0],move)}
    {@const y=mix(108+.76*loc[1],by+size*landing[i][1],move)-32*arch(move)}
    <g transform="translate({x} {y}) scale({mix(.49,.54*size,move)} {mix(.33,.40*size,move)})">{@render eggplant(id,1)}</g>
    {#if f>0 && f<1}<g transform="translate({x+5} {y-13*(1-ease(f,0,.16))-17*ease(f,.79,1)}) scale(.60)" opacity={ease(f,0,.1)-ease(f,.90,1)}>{@render tongs(1-ease(f,0,.16)+ease(f,.77,.94))}</g>{/if}
  {/each}
  {@render vapour(bx,by-14,p,.51*ease(load,.7,.85)*(1-lid))}
  {#if lid>0}
    <g transform="translate({bx+16*(1-lid)} {by-67*(1-lid)-3}) scale({size} {size})" opacity={Math.min(1,lid*5)}>
      <clipPath id="{id}-foil"><path d="M-73 1Q-72 -19 -10 -21Q54 -24 72 -6L73 4Q64 18 2 20Q-56 20 -73 7Z"/></clipPath>
      <g clip-path="url(#{id}-foil)" transform="scale({1+.04*(1-lid)} 1)"><rect x="-75" y="-24" width="150" height="46" fill="#c3cecd" stroke="none"/><g transform="scale(.72 .83)">{@render enamelFoil()}</g></g>
      <path d="M-73 1Q-72 -19 -10 -21Q54 -24 72 -6L73 4Q64 18 2 20Q-56 20 -73 7Z" fill="none" stroke="#809092" stroke-width="1.7"/>
    </g>
    <g opacity={lid}>{@render clock(232,57,'15 min',cool)}</g>
  {/if}
{/snippet}

{@render definitions(id)}
{#if step===1}{@render preheat()}{:else if step===2}{@render oilGrate()}{:else if step===3}{@render prick()}{:else if step===4}{@render roast()}{:else if step===5}{@render rest()}{/if}
