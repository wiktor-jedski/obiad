<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import PadThaiBite from './PadThaiBite.svelte';
  import { lime } from './ThaiSteamedFishFood.svelte';
  import { board, bowl, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { mayonnaise, crumb } from './GrilledCornWithGarlicMayoGratedCheeseFood.svelte';
  let {step, progress:p}: {step:number;progress:number} = $props();
  const id=$props.id();
  const garlic=sites(27);
  const cheese=sites(54);
  const leaves=[[-28,1,-32],[-22,-11,11],[-14,7,5],[-5,-2,67],[2,-10,27],[9,9,92],[16,0,144],[28,4,54],[24,-10,11]];
  const ys=[-26,-15,-9,-3,3,9,16,24];
  const xs=[-44,-32,-25,-17,-10,-3,4,11,18,26,34,44];
  const rows=ys.slice(0,-1), cols=xs.slice(0,-1);
</script>

{#snippet mixMayo()}
  {@const stir=ease(p,.35,.92)}
  {@const turn=stir*Math.PI*5}
  {@const sx=157+34*Math.cos(turn)}
  {@const sy=115+7*Math.sin(turn)}
  {@const tilt=ease(p,.055,.20)-ease(p,.31,.45)}
  {@const leave=ease(p,.31,.48)}
  <g transform="translate(158 118) scale(1.13 1.06)">{@render mayonnaise(1)}</g>
  <g transform="translate({94-68*leave} {71-30*leave}) rotate({27*tilt}) scale(.44)" opacity={1-leave}>
    {@render bowl()}
    {#each garlic as s (s.i)}
      {#if p<.105+.0043*s.i}<path transform="translate({s.x*46} {s.y*9-1})" d="m-3 -2 4 -1 2.4 3 -2 2 -4 -.2Z" fill="#ebd5a5" stroke="#b69b74" stroke-width="1"/>{/if}
    {/each}
  </g>
  {#each garlic as s (s.i)}
    {@const at=.105+s.i*.0043}
    {@const slide=ease(p,at,at+.05)}
    {@const fall=part(p,at+.05,at+.137)}
    {@const a=s.i*2.4+turn*.87}
    {@const r=Math.sqrt((s.i+.4)/garlic.length)}
    {#if p>=at}<g transform="translate({mix(mix(94+s.x*18,120,slide),mix(142+s.x*11,158+55*r*Math.cos(a),stir),fall)} {mix(mix(71+s.y*3,84,slide),mix(118+s.y*5,117+10*r*Math.sin(a),stir),fall*fall)}) rotate({s.angle+90*stir}) scale({.73-.24*stir})">
      <path d="m-3 -1.7 3.5 -1 2.6 1.6 -.8 2.7 -4 .6Z" fill="#e3cea2" stroke="#b59b75" stroke-width=".85"/>
    </g>{/if}
  {/each}
  {#if p>.27}
    {@const dip=ease(p,.27,.39)-ease(p,.91,1)}
    <g transform="translate({sx+21*(1-dip)} {sy-35*(1-dip)}) rotate({8*Math.sin(turn)}) scale(.84)" opacity={ease(p,.27,.35)-ease(p,.92,1)}>
      {@render spoon()}<path d="M-11 3 Q-7 0 0 -2 Q7 -4 10 -3" fill="none" stroke="#f9ebc8" stroke-width="3.4"/>
    </g>
  {/if}
{/snippet}

{#snippet grate()}
  {@const time=5*part(p,.12,.87)}
  {@const k=Math.min(4,Math.floor(time))}
  {@const f=time-k}
  {@const down=ease(f,.04,.65)}
  {@const stroke=down-ease(f,.7,1)}
  {@const reach=ease(p,.01,.12)}
  {@const away=ease(p,.87,.98)}
  {@const length=61-35*(k+down)/5}
  {@render board()}
  <g transform="translate({56*away} {-17*away})" opacity={1-away}><BoxGrater/></g>
  <g transform="translate({mix(109,176-15*stroke,reach)-59*away} {74-15*reach+53*stroke+29*away}) rotate({4+5*stroke})" stroke-width="1.5">
    <path d="M0 -3 L-5 -17 L{-length} -5 L{-length+10} 1Z" fill="#fbe3a0" stroke="#b59758"/>
    <path d="M0 -3 L{-length+10} 1 L{-length} -5 L{-length+1} 12 L{-length+9} 17 L-2 9Z" fill="#e9c574" stroke="#af8a4d"/>
    <path d="M{-length} -5 l9 6 v15 l-8 -4Z" fill="#bb8e48" stroke="#aa8249"/>
    <path d="M-8 0 l-4 3 -1 -2 m-3 6 l-3 -.5" fill="none" stroke="#f9e3aa" stroke-width="1.5"/>
  </g>
  <g transform="translate(167 150) scale(.64 .66)">{@render bowl()}</g>
  {#each cheese as s (s.i)}
    {@const index=Math.floor(s.i/11)}
    {@const at=index+.14+.045*(s.i%11)}
    {@const fall=part(time,at,at+.45)}
    {#if fall>0}<g transform="translate({mix(157+6*s.x,167+34*s.x,fall)} {mix(132+3*s.y,148+6.6*s.y-3*(1-s.x*s.x),fall*fall)}) rotate({s.angle+60*(1-fall)}) scale(.84)">{@render crumb('cheese',s.i)}</g>{/if}
  {/each}
{/snippet}

{#snippet chopHerbs()}
  {@const h=(rows.length-1)*part(p,.035,.40)}
  {@const v=(cols.length-1)*part(p,.425,.945)}
  {@render board()}
  <defs><g id="{id}-leaves">{#each leaves as l (l)}<g transform="translate({l[0]} {l[1]}) rotate({l[2]}) scale(1.54)"><PadThaiBite kind="coriander"/></g>{/each}</g></defs>
  <g transform="translate(158 123) scale(1.42)">
    {#each rows as y,r (y)}
      {@const split=ease(h,r+.50,r+.87)}
      {#each cols as x,c (x)}
        {@const cut=Math.min(c,cols.length-2)}
        {@const free=ease(v,cut+.50,cut+.89)}
        {@const cx=(x+xs[c+1])/2}
        {@const cy=(y+ys[r+1])/2}
        {@const dx=((r*7+c*11)%10-6)*free}
        {@const dy=-(rows.length-1-r)*.65*split+((r*11+c*7)%9-4)*free}
        {@const turn=((r*59+c*47)%141-70)*free}
        <clipPath id="{id}-leaf-{r}-{c}"><rect {x} {y} width={xs[c+1]-x} height={ys[r+1]-y}/></clipPath>
        <g transform="translate({dx} {dy}) rotate({turn} {cx} {cy})"><use href="#{id}-leaves" clip-path="url(#{id}-leaf-{r}-{c})"/></g>
      {/each}
    {/each}
    {#if p<.415}
      {@const n=Math.min(rows.length-2,Math.floor(h))}
      {@const f=h-n}
      {@const y=mix(ys[n+1],ys[Math.min(n+2,rows.length-1)],ease(f,.80,1))}
      {@const hit=ease(f,.02,.50)-ease(f,.56,.81)}
      <g opacity={1-ease(p,.39,.415)}><ChefKnife transform="translate(9 {y-3+11*hit}) rotate(-15) scale(1.18)"/></g>
    {:else if p<1}
      {@const n=Math.min(cols.length-2,Math.floor(v))}
      {@const f=v-n}
      {@const x=mix(xs[n+1],xs[Math.min(n+2,cols.length-1)],ease(f,.81,1))}
      {@const hit=ease(f,.02,.50)-ease(f,.56,.81)}
      <g opacity={ease(p,.415,.426)-ease(p,.946,1)}><ChefKnife transform="translate({x+5} {-28+20*hit}) rotate(-105) scale(.76)"/></g>
    {/if}
  </g>
{/snippet}

{#snippet limeWedges()}
  {@const opening=ease(p,.205,.405)}
  {@const bladeY=(n:number)=>n===0?0:(n===1?-3:3)*opening}
  {@render board()}
  <g transform="translate(153 122) scale(1.04)">
    <defs>
      <g id="{id}-lime" transform="scale(1.36 .83)">{@render lime()}</g>
      <g id="{id}-face"><ellipse rx="33.3" ry="17.8" fill="#76a343" stroke="#557641" stroke-width="1.5"/><ellipse rx="30.5" ry="15" fill="#e2e8a2" stroke="#b9cc77" stroke-width="1"/>
        <g fill="#bed570" stroke="none"><path d="M-2 -1 Q-15 -4 -25 -5 Q-20 -12 -10 -12Z M0 -2 L-7 -13 Q2 -16 11 -12Z M3 -1 L15 -12 Q24 -10 28 -4Z M3 1 L28 -2 Q30 5 22 9Z M1 2 L18 11 Q9 15 0 14Z M-1 2 L-4 14 Q-15 14 -22 8Z M-3 0 L-26 6 Q-31 1 -28 -3Z"/></g></g>
      {#each [-1,1] as side (side)}<clipPath id="{id}-side-{side}"><rect x="-38" y={side<0?-26:0} width="77" height="26"/></clipPath>{/each}
    </defs>
    {#each [-1,1] as side,i (side)}
      {@const open=ease(p,i===0?.545:.795,i===0?.68:.945)}
      <g transform="translate({side*47*opening} {side*3*opening})">
        {#if opening<1}<g transform="scale(1 {1-.98*opening})"><use href="#{id}-lime" clip-path="url(#{id}-side-{side})"/></g>{/if}
        {#if opening>0}{#each [-1,1] as quarter (quarter)}
          <g transform="translate({quarter*3*open} {quarter*11*open}) rotate({quarter*7*open}) scale(1 {opening})">
            {#if quarter>0}
              <path d="M-33 0 Q-31 16 -9 24 Q16 29 30 11 Q34 5 33 0Z" fill="#699742" stroke="#52783d" stroke-width="1.5"/>
              <path d="M-17 19 q8 4 17 4 m8 -1 4 -1" fill="none" stroke="#a9c969" stroke-width="1.6"/>
            {:else if open>0}
              <g transform="scale(1 {open})">
                <path d="M-33 0 Q-26 13 -4 15 Q20 16 33 0Z" fill="#dbe897" stroke="#729b4a" stroke-width="1.5"/>
                <path d="M-2 0 l-14 9 M0 0 l-2 12 M2 0 l13 10" fill="none" stroke="#b3ce6b" stroke-width="1.8"/>
              </g>
            {/if}
            <use href="#{id}-face" clip-path="url(#{id}-side-{quarter})"/>
          </g>
        {/each}{/if}
      </g>
    {/each}
    {#each [[0,.205,.325],[.40,.545,.66],[.67,.795,.925]] as cut,n (cut)}
      {#if p>=cut[0] && p<cut[2]}
        {@const down=ease(p,cut[0]+.018,cut[1])-ease(p,cut[1]+.017,cut[2])}
        <g opacity={1-ease(p,cut[1]+.037,cut[2])}><ChefKnife transform="translate({8+(n===0?0:n===1?-47:47)*opening} {bladeY(n)-23+30*down}) rotate(-15) scale(.99)"/></g>
      {/if}
    {/each}
  </g>
{/snippet}

{#if step===3}{@render mixMayo()}{:else if step===4}{@render grate()}{:else if step===5}{@render chopHerbs()}{:else if step===6}{@render limeWedges()}{/if}
