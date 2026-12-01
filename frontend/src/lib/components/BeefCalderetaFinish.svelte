<svelte:options namespace="svg" />
<script lang="ts">
  import type { Snippet } from 'svelte';
  import Cooker from './BlackBeansHotpotCooker.svelte';
  import { steam, thermometer, cover } from './ChickenCouscousTools.svelte';
  import { board, bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { ladle } from './CreamyCornSoupRecipeFood.svelte';
  import { cube } from './BeefStewFood.svelte';
  import { stew, broth, meats, veggies, slice, gravy, type Veg } from './BeefCalderetaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  type Bite={k:Veg|'beef';x:number;y:number;a:number;sx:number;sy:number;trip:number;dx:number;dy:number};
  const bites:Bite[]=[
    ...meats.map(([x,y,k],i)=>({k:'beef' as const,x,y:y+1.8,a:i%3*5-5,sx:k,sy:k*.66,trip:[1,-1,2,-1,-1,0,-1][i],dx:[-24,0,24,0,0,2,0][i],dy:[2,0,0,0,0,5,0][i]})),
    ...veggies.map((v,i)=>({...v,sx:.73,sy:.66,trip:[2,1,0,-1,0,1,-1,2][i],dx:[41,-37,10,0,-5,-47,0,28][i],dy:[-3,-5,-6,0,-5,2,0,8][i]}))
  ];
  const loads=[{x:91,y:86,dx:221,dy:129},{x:52,y:81,dx:188,dy:129},{x:108,y:81,dx:248,dy:129}];
  const carry=$derived(3*part(p,.50,.96));
  function path(j:number,age:number){
    const from=loads[j],next=loads[Math.min(2,j+1)],dip=ease(age,0,.15),load=ease(age,.15,.29),go=ease(age,.29,.58),tip=ease(age,.57,.72),back=ease(age,.79,1);
    const afterX=j===2?260:next.x, afterY=j===2?72:next.y-12;
    return {x:mix(mix(from.x,from.dx,go),afterX,back),y:mix(mix(from.y-12*(1-dip),98,go)-19*Math.sin(Math.PI*go),afterY,back)-7*Math.sin(Math.PI*back),load,go,tip:tip*(1-back),full:load*(1-ease(age,.59,.79))};
  }
  const saltStart=.015, pepperStart=.255, seasonTime=.245;
  const grains=Array.from({length:13},(_,i)=>({at:.23+.023*i,x:(i*17%43)-21,y:(i*7%13)-6}));
</script>

<defs>
  <linearGradient id="{id}-steel"><stop stop-color="#809390"/><stop offset=".17" stop-color="#dce4d9"/><stop offset=".45" stop-color="#a9b9b4"/><stop offset=".78" stop-color="#eef1e6"/><stop offset="1" stop-color="#879c98"/></linearGradient>
  <clipPath id="{id}-opening"><ellipse cx="160" cy="96" rx="73" ry="17"/></clipPath>
  <clipPath id="{id}-above-cooker"><path d="M-200 -160H580V97H239 Q226 113 161 115 Q101 115 81 99H-200Z"/></clipPath>
</defs>

{#snippet liner(contents:Snippet)}
  <!-- The removable insert has a rolled rim, but no control panel or heating base. -->
  <path d="M83 96L88 144Q90 157 115 162Q160 172 206 162Q231 157 232 144L237 96Z" fill="url(#{id}-steel)" stroke="#657b7a"/>
  <path d="M97 118l2 23q1 7 11 10 m99 3q10 -4 12 -11" fill="none" stroke="#ecf0e2" stroke-width="2.5"/>
  <ellipse cx="160" cy="96" rx="78" ry="19" fill="url(#{id}-steel)" stroke="#657b7a"/>
  <ellipse cx="160" cy="96" rx="73" ry="17" fill="#687b73" stroke="#8e9b90" stroke-width="1.2"/>
  <g clip-path="url(#{id}-opening)">{@render contents()}</g>
{/snippet}
{#snippet rested()}{@render stew(1,1,0,p,true)}{/snippet}
{#snippet bite(b:Bite)}
  {#if b.k==='beef'}{@render cube(1,.72)}{:else}{@render slice(b.k,1)}{/if}
{/snippet}

{#if step===15}
  {@const lift=ease(p,.015,.24)}
  {@const scoop=ease(p,.23,.37)}
  {@const raise=ease(p,.37,.52)}
  {@const meat=meats[5]}
  {@const x=160+meat[0]}
  {@const y=96+meat[1]+1.8-23*raise}
  <Cooker display="SIMMER">{@render stew(1,1,.28,p,true,0,scoop>0?5:-1)}</Cooker>
  <g transform="translate(160 {95+38*lift}) scale(.84 .66) translate(-146 -120)">{@render cover(lift,.87*(1-lift))}</g>
  {#if scoop>0}
    <g transform="translate({x-36*(1-scoop)} {y+5}) rotate(-83) scale(.85)" opacity={scoop}>{@render spoon()}</g>
    <g transform="translate({x} {y}) rotate(5) scale({meat[2]} {meat[2]*(.66+.23*raise)})">{@render cube(1,.72*(1-raise))}</g>
  {/if}
  {#if p>.52}
    <g transform="translate({x} {y}) scale(.92) translate(-171 -134)" opacity={ease(p,.52,.57)}>{@render thermometer(.77+.07*ease(p,.53,.73)+.16*ease(p,.78,.92),'63°C')}</g>
  {/if}
{:else if step===16}
  {@const off=ease(p,.04,.12)}
  {@const up=ease(p,.12,.33)}
  {@const across=ease(p,.33,.51)}
  {@const down=ease(p,.51,.64)}
  {@const rest=part(p,.66,.97)}
  {@const grip=ease(p,.04,.12)-ease(p,.64,.71)}
  <g transform="translate(86 122) scale(.72) translate(-160 -96)">
    <g transform="translate(364 169) scale(.66 .48) translate(-160 -122)">{@render board()}</g>
    <Cooker display={off>.5?'OFF':'SIMMER'}/>
    <g clip-path={across===0?`url(#${id}-above-cooker)`:undefined}>
      <g transform="translate({204*across} {-82*up+88*down})">{@render liner(rested)}<g opacity={.55-.35*rest}>{@render steam(141,84,p)}</g></g>
    </g>
    {#if grip>0}
      {#each [-1,1] as side (side)}
        <g transform="translate({160+204*across+side*(76+10*(1-grip))} {96-82*up+88*down}) scale({side} 1)" opacity={grip}>
          <path d="M-5 -3q-2 -7 4 -8q6 -1 8 4l8 -3q6 -1 7 6l1 11q-10 4 -20 -1L0 0Z" fill="#b55f4d" stroke="#743e32" stroke-width="1.7"/>
          <path d="m6 -5 2 7m3 -8 2 8m3 -9 2 8" stroke="#e9a47e" fill="none" stroke-width="1.5"/>
        </g>
      {/each}
    {/if}
  </g>
  {#if p>.64}<g opacity={ease(p,.64,.69)}>{@render clock(234,47,'3 min',rest)}</g>{/if}
{:else if step===17}
    <g transform="translate(84 83) scale(.77) translate(-160 -96)">
      {#snippet source()}
        {@render broth(1-.12*part(carry,0,3),1)}
        {#each bites as b (b)}
          {#if b.trip<0 || carry<=b.trip+.15}<g transform="translate({160+b.x} {96+b.y}) rotate({b.a}) scale({b.sx} {b.sy})">{@render bite(b)}</g>{/if}
        {/each}
        {#each [false,true] as pepper (pepper)}
          {@const start=pepper?pepperStart:saltStart}
          {@const t=part(p,start,start+seasonTime)}
          {#each grains as grain (grain.at)}
            {#if t>=grain.at+.19}<circle cx={160+((pepper?13:-13)+grain.x)/.77} cy={96+grain.y/.77} r={pepper?1.55:1.35} fill={pepper?'#42332a':'#ffe6c4'} stroke="none"/>{/if}
          {/each}
        {/each}
      {/snippet}
      {@render liner(source)}
    </g>
    <g transform="translate(221 130) scale(1.04 1.12)">{@render bowl()}</g>
    {#each loads as l,j (l)}
      {@const amount=ease(carry,j+.67,j+.84)}
      {#if amount>0}
        {@const first=j===0}
        <ellipse cx={mix(l.dx,221,amount)} cy="130" rx={first?46*amount:mix(4,46+8*j,amount)} ry={(first?9:9+1.6*j)*amount} fill={gravy} stroke="none"/>
      {/if}
    {/each}
    {#each [false,true] as pepper (pepper)}
      {@const start=pepper?pepperStart:saltStart}
      {@const t=part(p,start,start+seasonTime)}
      {@const reach=ease(t,0,.21)-ease(t,.76,1)}
      {@const x=mix(pepper?102:62,pepper?97:71,reach)}
      {@const y=mix(156,55,reach)}
      <g transform="translate({x} {y}) rotate({194*(1-reach)}) translate(0 -58)">{@render shaker(0,pepper,part(t,.22,.71))}</g>
      {#each grains as grain (grain.at)}
        {@const fall=part(t,grain.at,grain.at+.19)}
        {#if fall>0 && fall<1}<ellipse cx={mix(x+5*Math.sin(part(grain.at,.22,.71)*7*Math.PI),x+grain.x,fall)} cy={mix(63,83+grain.y,fall*fall)} rx="1.55" ry="1.2" fill={pepper?'#493529':'#fff0ce'} stroke="none"/>{/if}
      {/each}
    {/each}
    {#if p>.485 && p<.99}
      {@const j=Math.min(2,Math.floor(carry))}
      {@const f=carry-j}
      {@const loc=path(j,f)}
      {@const head=part(f,.59,.67)}
      {@const tail=part(f,.76,.84)}
      <g opacity={ease(p,.485,.51)-ease(p,.95,.99)}>{@render ladle(loc.x,loc.y,38*loc.tip,loc.full,1.05,gravy)}</g>
      {#if head>tail}<path d="M{loc.x+11} {mix(loc.y+6,130,tail)}L{loc.x+10} {mix(loc.y+6,130,head)}" stroke={gravy} fill="none" stroke-width={5*(1-.5*tail)}/>{/if}
    {/if}
    {#each bites as b (b)}
      {#if b.trip>=0 && carry>b.trip+.15}
        {@const f=carry-b.trip}
        {@const loc=path(b.trip,Math.min(f,.75))}
        {@const release=part(f,.61,.81)}
        {@const home=loads[b.trip]}
        {@const u=84+.77*b.x-home.x}
        {@const v=83+.77*b.y-home.y}
        {@const x=mix(loc.x+u*(1-.49*loc.load),221+b.dx,release)}
        {@const y=mix(loc.y-2*loc.load+v*(1-.58*loc.load),129+b.dy,release*release)}
        <g transform="translate({x} {y}) rotate({b.a+9*Math.sin(release*Math.PI)}) scale({mix(.77,1.16,release)*b.sx} {mix(.77,1.08,release)*b.sy})">{@render bite(b)}</g>
      {/if}
    {/each}
    {#if carry>2.82}<g opacity={ease(carry,2.82,3)*.65}>{@render steam(225,118,p)}</g>{/if}
{/if}
