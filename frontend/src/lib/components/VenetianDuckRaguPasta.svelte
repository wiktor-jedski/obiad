<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { burner, measuringCup, ripples } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { powderSpoon } from './FlamicheFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { bowl, ease, part, mix, sieve } from './ZucchiniKitchen.svelte';
  import { tubes, tube } from './VenetianDuckRaguFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const water='#bad2c8',starchy='#d1d6b7';
</script>

{#snippet pot(level:number,cloud:number)}
  <g transform="scale(1.37 1.24) translate(-160 -112)"><SoupVessel fill="#88786a"/></g>
  {#if level>0}<g transform="translate(0 {2.5*(1-level)}) scale({Math.sqrt(level)})"><ellipse rx="82.6" ry="18.5" fill={cloud>.5?starchy:water} stroke="none"/></g>{/if}
{/snippet}
{#snippet packet(hasDirections:boolean)}
  <path d="M-85 -19l8 -3 73 4 5 5 -4 5 4 10 -6 6 -74 -1 -6 -5 3 -5 -4 -4Z" fill="#8b4738" stroke="#613d30" stroke-width="1.7"/>
  <path d="M-78 -17l60 2 3 19 -62 -1Z" fill="#eee2bd" stroke="#b39872" stroke-width="1.2"/>
  {#if hasDirections}<g stroke="#73634e" fill="none" stroke-width="1.8"><path d="M-73 -4h16l-2 7h-12Zm2 -3q-2 -3 0 -5m5 5q-2 -3 0 -5"/><circle cx="-46" cy="-4" r="6"/><path d="M-46 -8v4l3 2m7 -7 12 .5m-12 5 13 .6m-12 4 9 .5"/></g>
  {:else}<g transform="translate(-60 -6) rotate(-8) scale(.66)">{@render tube(0)}</g><g transform="translate(-40 -3) rotate(16) scale(.66)">{@render tube(0)}</g><path d="M-9 -15l-1 18 7 3" fill="none" stroke="#cd8c56" stroke-width="2"/>{/if}
  <path d="M-1 -13 Q2 -7 1 1L-3 7l-4 -9Z" fill="#6d4730" stroke="#6e4a34" stroke-width="1"/>
{/snippet}
{#if step===17}
  {@const salt=part(p,.01,.21)}
  {@const feed=part(p,.20,.64)}
  {@const tilt=ease(feed,.05,.22)-ease(feed,.81,1)}
  {@const cook=ease(p,.58,.96)}
  {@const turn=ease(p,.65,.79)}
  {@render burner(160,177,.85)}<g transform="translate(160 110)">{@render pot(1,cook)}</g>
  {#if salt<1}{@render powderSpoon(salt,173,110,'#fffae7')}{/if}
  {#each tubes as s,j (s.i)}
    {@const drop=ease(feed,.20+j*.025,.40+j*.025)}
    {#if drop>0}<g transform="translate({mix(145,160+67*s.x,drop)} {mix(62,109+13*s.y+1.6*Math.sin(p*22+s.i),drop*drop)}) rotate({mix(55+s.angle,s.angle*.76,drop)}) scale(.79)">{@render tube(cook)}</g>{/if}
  {/each}
  <g transform="translate(160 110) scale(1.35 1.25)">{@render ripples(p,.88)}</g>{@render steam(200,88,p)}
  {#if p>.17}<g transform="translate({145-14*turn} {62-6*turn}) rotate({35*tilt-3}) scale(1 {Math.max(.05,Math.abs(1-2*turn))})" opacity={ease(p,.17,.22)}>{@render packet(turn>.5)}</g>{/if}
{:else if step===18}
  {@const dip=ease(p,.035,.15)-ease(p,.227,.345)}
  {@const fill=ease(p,.15,.227)}
  {@const aside=ease(p,.267,.40)}
  {@const carry=ease(p,.40,.55)}
  {@const tip=ease(p,.53,.64)-ease(p,.88,.99)}
  {@const drain=ease(p,.628,.88)}
  {@const cx=mix(160,123,carry)-42*ease(p,.91,1)}
  {@const cy=mix(110,55,carry)-24*ease(p,.91,1)}
  {@const sc=mix(1,.61,carry)}
  {@const ang=40*tip*Math.PI/180}
  {@const lipX=cx+84*sc*Math.cos(ang)}
  {@const lipY=cy+84*sc*Math.sin(ang)}
  {#if carry<1}<g opacity={1-carry}>{@render burner(160,177,.83*(1-carry))}</g>{/if}
  {#if carry>0}<g opacity={carry}>
    <g transform="translate(195 158) scale(.83 .70)">{@render bowl()}<ellipse rx={57*Math.sqrt(drain)} ry={11*Math.sqrt(drain)} fill={starchy} stroke="none"/></g>
    {#each [-16,-5,7,17] as x,i (x)}{@render stream(195+x,135-Math.abs(x)*.13,195+x,157,starchy,2.4,ease(p,.64+i*.01,.70+i*.01)-ease(p,.89+i*.009,.945+i*.007))}{/each}
    <g transform="translate(195 111) scale(.82 .76)">{@render sieve()}</g>
  </g>{/if}
  <g transform="translate({cx} {cy}) rotate({40*tip}) scale({sc})" opacity={1-ease(p,.94,1)}>{@render pot(1-drain,1)}</g>
  {@render stream(lipX,lipY,173,111,starchy,5.6,ease(p,.627,.67)-ease(p,.856,.903))}
  {#each tubes as s,j (s.i)}
    {@const slide=ease(p,.555+j*.006,.626+j*.009)}
    {@const fall=ease(p,.626+j*.009,.724+j*.009)}
    {@const settle=ease(p,.724+j*.009,.813+j*.009)}
    {@const lx=mix(67*s.x,83,slide)}
    {@const ly=mix(13*s.y,0,slide)}
    {@const x=cx+sc*(lx*Math.cos(ang)-ly*Math.sin(ang))}
    {@const y=cy+sc*(lx*Math.sin(ang)+ly*Math.cos(ang))}
    <g transform="translate({mix(x,mix(173+7*s.x,195+s.x*38,settle),fall)} {mix(y,110+s.y*6,fall*fall)}) rotate({s.angle*.76+40*tip*(1-fall)}) scale({.79*mix(sc,.77,fall)})">{@render tube()}</g>
  {/each}
  {#if carry<1}<g transform="translate({cx} {cy}) scale({sc})" opacity={1-carry}>{@render ripples(p,.79)}</g>{/if}
  <clipPath id="{id}-rim"><path d="M0 0H320V200H251V110C251 143 69 143 69 110V200H0Z"/></clipPath>
  <g clip-path={dip>0?`url(#${id}-rim)`:undefined}>
    <g transform="translate({mix(220-55*dip,56,aside)} {mix(58+72*dip,149,aside)-19*Math.sin(Math.PI*aside)}) rotate({-30*dip}) scale(.94)">{@render measuringCup(fill,starchy)}</g>
  </g>
{/if}
