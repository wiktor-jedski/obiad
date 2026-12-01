<svelte:options namespace="svg" />
<script lang="ts">
  import { brushHead } from './StuffedPeppers.svelte';
  import { filmSheet, filmWrap } from './BeefWellingtonFood.svelte';
  import { bowl, spoon, mix, ease } from './ZucchiniKitchen.svelte';
  import { mat, nori, riceSheet, stripe, stick, tuna, roll, mound, waterBowl } from './SushiFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const sticks=[[87,111,-2,72],[154,109,2,77],[96,116,1,69],[157,117,-2,76]];
  const flakes=[93,109,125,141,157,174,190,206,222];
</script>

{#snippet filling(t:number)}
  {#each sticks as s,i (s)}
    {@const f=ease(t,i*.085,.36+i*.085)}
    <g transform="translate({mix(98+i*25,s[0],f)} {mix(43-i%2*8,s[1],f)-10*Math.sin(f*Math.PI)}) rotate({mix(-15+i*8,s[2],f)})">{@render stick(s[3])}</g>
  {/each}
  {#each flakes as x,i (x)}
    {@const f=ease(t,.46+i*.026,.75+i*.026)}
    <g transform="translate({mix(248+(i%3-1)*9,x,f)} {mix(49+Math.floor(i/3)*3,119+i%2,f)-12*Math.sin(f*Math.PI)}) rotate({i*33%30-15})">{@render tuna(i)}</g>
  {/each}
{/snippet}
{#snippet flat(near:number)}
  <clipPath id="{id}-unrolled"><rect x="70" y="67" width="180" height={Math.max(0,near-67)}/></clipPath>
  <g clip-path="url(#{id}-unrolled)">{@render nori(id)}{@render riceSheet(id)}{@render stripe()}{@render filling(1)}</g>
{/snippet}
{#snippet maki(y:number,r:number)}
  {#if r>.001}<g transform="translate(161 {y}) scale(1 {r})">{@render roll(id)}</g>{/if}
{/snippet}

{#if step===9}
  {@const turn=ease(p,.08,.51)}
  {@const lower=ease(p,.20,.91)}
  {@render mat()}
  <ellipse cx={155+5*lower} cy="113" rx={76+5*lower} ry={23+14*lower} fill="#796b4e" stroke="none" opacity=".26"/>
  <g transform="translate({mix(145,160,lower)} {mix(55,109,lower)}) rotate({-7*(1-lower)}) scale(1 {(.48+.52*lower)*Math.max(.018,Math.abs(Math.cos(Math.PI*turn)))}) translate(-160 -109)">{@render nori(id,turn<.5)}</g>
{:else if step===10}
  {@const dip=ease(p,.015,.15)}
  {@const wet=ease(p,.13,.32)}
  {@const place=ease(p,.21,.45)}
  {@const pats=4*ease(p,.43,.93)}
  {@const beat=Math.min(3,Math.floor(pats))}
  {@const press=ease(pats-beat,.04,.68)}
  {@const laid=(beat+press)/4}
  {@render mat()}{@render nori(id)}
  {@render waterBowl(41,77,.43)}
  {#if dip>0 && dip<1}<ellipse cx="41" cy="77" rx={3+19*dip} ry={1+4*dip} fill="none" stroke="#f0faf3" stroke-width="1.8" opacity={1-dip}/>{/if}
  {#if wet>0 && wet<1}<g transform="translate({41+10*wet} {75-15*Math.sin(wet*Math.PI)})" fill="#b5dce1" stroke="#83a6a8" stroke-width=".8" opacity={Math.sin(wet*Math.PI)}><path d="M-5 -3 q-6 8 0 8 q6 0 0 -8Z M3 1 q-4 6 0 6 q4 0 0 -6Z"/></g>{/if}
  {#if place<1}<g transform="translate(157 39) scale(.43 .31)" opacity={1-ease(place,.3,1)}>{@render bowl()}</g>{/if}
  <clipPath id="{id}-spread"><rect x={160-81*laid} y={114-33*laid} width={162*laid} height={66*laid} rx={4*(1-laid)}/></clipPath>
  <g clip-path="url(#{id}-spread)">{@render riceSheet(id)}</g>
  {#if laid<1}<g opacity={1-ease(laid,.52,1)}>{@render mound(mix(157,160,place),mix(37,115,place)-7*Math.sin(place*Math.PI),26+47*laid,12+5*place-12*laid-2*Math.sin(press*Math.PI))}</g>{/if}
{:else if step===11}
  {@const lift=ease(p,.05,.28)}
  {@const drag=ease(p,.28,.86)}
  {@const x=lift<1?mix(43,88,lift):mix(88,232,drag)}
  {@const y=lift<1?mix(82,115,lift)-26*Math.sin(lift*Math.PI):115}
  {@render mat()}{@render nori(id)}{@render riceSheet(id)}
  <g transform="translate(42 83) scale(.43)">{@render bowl()}<ellipse rx="57" ry="10" fill="#ebd4a9" stroke="#c6ac80"/></g>
  <clipPath id="{id}-line"><rect x="83" y="100" width={155*drag} height="32"/></clipPath>
  <g clip-path="url(#{id}-line)">{@render stripe()}</g>
  <g transform="translate({x+13*ease(p,.87,.99)} {y-24*ease(p,.85,.99)}) scale(.77)" opacity={1-ease(p,.89,.99)}>{@render spoon()}<ellipse rx={13*(1-drag)} ry={4.5*(1-drag)} fill="#efdcb4" stroke="#c8ae83" stroke-width="1"/></g>
{:else if step===12}
  {@render mat()}{@render nori(id)}{@render riceSheet(id)}{@render stripe()}
  {#if p<.99}<g transform="translate({248+63*ease(p,.86,.99)} 48)" opacity={1-ease(p,.86,.99)}><path d="M-24 0 V12 Q0 25 24 12 V0Z" fill="#9eb4af" stroke="#718b89"/><ellipse rx="24" ry="8" fill="#d5b5a4" stroke="#cad3c6"/><path d="M-24 8 Q0 19 24 8" fill="none" stroke="#d5dbca"/><path d="M-23 -2 Q-27 -20 -10 -23 Q2 -25 7 -17 Q-5 -13 -14 -2Z" fill="#c4d2cc" stroke="#6e8b88" stroke-width="1.4"/></g>{/if}
  {@render filling(p)}
{:else if step===13}
  {@const tuck=ease(p,.035,.80)}
  {@const peel=ease(p,.70,.97)}
  {@const y=mix(149,100,tuck)}
  {@const depth=18*tuck}
  {@const edge=mix(166,y-8,tuck)}
  {@const flap=(1-peel)*tuck}
  {@render mat()}{@render flat(y)}{@render maki(y,tuck)}
  <!-- The near slats travel around the growing roll. They spring flat behind it when released. -->
  {#if flap>0}
    {@const high=edge-11*flap}
    <path d="M55 166 L55 {high+10} Q55 {high-5} 68 {high-9} H251 Q265 {high-8} 265 {high+4} L265 166Z" fill="#bf995e" stroke="#957647" transform="translate(0 {peel*(166-high)}) scale(1 {1-.86*peel}) translate(0 {high*.86*peel})" opacity={1-peel}/>
    {#each [0,1,2,3,4,5,6,7,8] as i (i)}
      {@const gy=mix(high-7,165,i/8)}
      <path d="M56 {gy} Q158 {gy-2*Math.sin(i/8*Math.PI)} 264 {gy}" stroke="#e2c38c" stroke-width={2.2+i*.12} fill="none" opacity={1-peel}/>
    {/each}
    {#each [68,113,207,250] as x (x)}<path d="M{x} {high-6} Q{x+3} {y+depth} {x} 165" fill="none" stroke="#f2e3bf" stroke-width="1.6" opacity={1-peel}/>{/each}
  {/if}
{:else if step===14}
  {@const dip=ease(p,.02,.10)-ease(p,.14,.22)}
  {@const lift=ease(p,.14,.29)}
  {@const paint=ease(p,.29,.66)}
  {@const seal=ease(p,.71,.96)}
  {@render mat()}{@render waterBowl(40,81,.40)}
  <clipPath id="{id}-seam"><rect x="71" y="67" width="176" height={32*(1-seal)}/></clipPath>
  <g clip-path="url(#{id}-seam)">{@render nori(id)}<path d="M84 76 Q132 73 177 77 T236 76" pathLength="1" stroke-dasharray="{paint} 2" stroke="#9db6ad" stroke-width="4.7" fill="none"/></g>
  {@render maki(100-24*seal,1)}
  {#if p<.77}<g transform="translate({mix(40,84,lift)+152*paint} {mix(68,73,lift)+11*dip-16*Math.sin(lift*Math.PI)-32*ease(p,.65,.77)}) rotate({13+18*paint}) scale(.75)" opacity={1-ease(p,.67,.77)}>{@render brushHead()}</g>{/if}
{:else if step===15}
  {@const slide=ease(p,.055,.47)}
  {@const close=ease(p,.49,.88)}
  {@const twist=ease(p,.79,.98)}
  <g transform="translate(0 {-146*slide})">{@render mat()}</g>
  <g transform="translate(161 {mix(215,120,slide)}) scale(1 {1-.86*close})" opacity={1-ease(close,.68,1)}>{@render filmSheet()}</g>
  {@render maki(mix(76,120,slide),1)}
  {#if close>0}<g transform="translate(159 120) scale(1.09 .78)" opacity={close}>{@render filmWrap(twist)}</g>{/if}
{/if}
