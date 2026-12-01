<svelte:options namespace="svg" />
<script lang="ts">
  import { board, bowl, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { paste } from './ChickenCouscousFood.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { vinegarFlask } from './SweetAndSourChickenFood.svelte';
  import { flesh, skin, stone, guacamole, cream, salad, salsaBit } from './ChickpeaFajitasFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const halves=[-1,1];
</script>

{#snippet pickle()}
  {@const tilt=ease(p,.02,.15)}
  {@const away=ease(p,.31,.40)}
  {@const vinegar=part(p,.40,.65)*2}
  {@const stir=ease(p,.65,.89)}
  {@const angle=stir*2*Math.PI}
  {@const pink=ease(p,.85,.98)}
  {@const wet=(ease(vinegar,.51,.83)+ease(vinegar,1.51,1.83))/2}
  <g transform="translate(164 125) scale(1.13 1.06)">{@render bowl()}
    <ellipse cx={-23*(1-wet)} cy={-1.8*(1-wet)} rx={57*wet} ry={11*wet} fill="#b76e71" fill-opacity={.51+.16*pink} stroke="none"/>
  </g>
  <g transform="translate({94-50*away} {63-35*away}) rotate({18*tilt}) scale(.57 .53) translate(-159 -120)" opacity={1-away}>{@render board()}</g>
  {#each salad as s (s.i)}
    {@const at=.06+s.i*.0078}
    {@const slide=ease(p,at,at+.054)}
    {@const fall=part(p,at+.054,at+.121)}
    {@const startX=94+(s.i%3===0?21:-14)+s.x*25}
    {@const endX=164+56*(s.x*Math.cos(angle)-s.y*Math.sin(angle))}
    {@const endY=124+10*(s.x*Math.sin(angle)+s.y*Math.cos(angle))}
    <g transform="translate({mix(mix(startX,143,slide),endX,fall)} {mix(mix(64+s.y*10+.27*(startX-94)*tilt,84,slide),endY,fall*fall)}) rotate({s.angle*.72+86*stir}) scale({.72+.1*fall})">
      {@render salsaBit(s.i)}
    </g>
  {/each}
  {#if p>=.37 && p<.676}
    {@const k=Math.min(1,Math.floor(vinegar))}
    {@const f=vinegar-k}
    {@const tip=ease(f,.17,.42)-ease(f,.63,.94)}
    {@const head=part(f,.33,.51)}
    {@const tail=part(f,.59,.78)}
    <g transform="translate(90 70) scale(.74)" opacity={ease(p,.37,.40)-ease(p,.645,.676)}>{@render vinegarFlask()}</g>
    <g transform="translate({142+12*k} {78+4*tip}) rotate({-37*tip}) scale(.84)" opacity={ease(p,.37,.40)-ease(p,.645,.676)}>{@render spoon()}
      <ellipse cx="-1" cy="-1" rx={10*(1-ease(f,.33,.62))} ry="3.2" fill="#985357" stroke="none" transform="rotate(-20)"/>
    </g>
    {#if head>tail}<path d="M{134+k*12+4*tail} {85+38*tail}l{4*(head-tail)} {38*(head-tail)}" fill="none" stroke="#97545a" stroke-width="2.8"/>{/if}
  {/if}
  {#if p>.643 && p<.938}
    {@const contact=ease(p,.643,.672)-ease(p,.89,.938)}
    <g transform="translate({164+41*Math.cos(angle)} {123+8*Math.sin(angle)-30*(1-contact)}) rotate({9*Math.sin(angle)}) scale(.83)" opacity={contact}>{@render spoon()}</g>
  {/if}
{/snippet}

{#snippet scoop()}
  {@const zoom=ease(p,.84,.99)}
  {@const bx=mix(229,161,zoom)}
  {@const by=mix(124,126,zoom)}
  {@const bs=mix(.96,1.12,zoom)}
  {@const pit=ease(p,.14,.30)}
  <g transform="translate({78-156*zoom} 158) scale(.90 .82)">{@render plate()}</g>
  <g transform="translate({bx} {by}) scale({bs} {bs})">{@render bowl()}</g>
  {#each halves as side,i (side)}
    {@const take=ease(p,.38+i*.265,.53+i*.265)}
    {@const discard=ease(p,.53+i*.265,.59+i*.265)}
    {@const x=62+i*64}
    <g transform="translate({mix(x,56+i*35,discard)-156*zoom} {mix(103,155,discard)}) rotate({side*(18+22*discard)}) scale({1-.31*discard} {1-.50*discard})">{@render skin()}</g>
    <g transform="translate({mix(x,bx+side*22*bs,take)} {mix(103,by-4,take)-37*Math.sin(Math.PI*take)}) rotate({side*(18+44*take)}) scale({mix(1,.76*bs,take)} {mix(1,.48*bs,take)})">{@render flesh()}</g>
  {/each}
  <g transform="translate({mix(59,115,pit)-156*zoom} {mix(106,153,pit)-33*Math.sin(Math.PI*pit)}) rotate({-18+58*pit}) scale({1-.46*pit})">{@render stone()}</g>
  {#if p<.343}
    {@const dip=ease(p,.025,.14)}
    <g transform="translate({mix(72-13*dip,115,pit)} {mix(64+51*dip,151,pit)-33*Math.sin(Math.PI*pit)}) scale(.68)" opacity={1-ease(p,.30,.343)}>{@render spoon()}</g>
  {:else if p<.84}
    {@const i=p<.603?0:1}
    {@const side=halves[i]}
    {@const at=.38+i*.265}
    {@const insert=ease(p,at-.039,at)}
    {@const lift=ease(p,at,at+.15)}
    {@const leave=ease(p,at+.15,at+.20)}
    <g transform="translate({mix(62+i*64-11*(1-insert),bx+side*22*bs,lift)+17*leave} {mix(100+13*insert,by-1,lift)-37*Math.sin(Math.PI*lift)-18*leave}) rotate({-8+18*lift}) scale(.83)" opacity={insert-leave}>{@render spoon()}</g>
  {/if}
{/snippet}

{#snippet avocadoBowl(mashes:number,turn:number)}
  <g transform="translate(161 126) scale(1.12)">{@render bowl()}
    {#each halves as side,i (side)}
      {@const crush=(ease(mashes,i*2+.39,i*2+.72)+ease(mashes,i*2+1.39,i*2+1.72))/2}
      <g transform="translate({side*22+5*Math.sin(turn)*side} {-3+3*Math.sin(turn)*side})">
        {#if crush<1}<g transform="rotate({side*62}) scale({.76+.18*crush} {.48-.21*crush})" opacity={1-crush}>{@render flesh()}</g>{/if}
        {#if crush>0}<g transform="scale({.55+.53*crush} {.43+.31*crush}) rotate({4*Math.sin(turn)*side})" opacity={crush}>{@render guacamole()}</g>{/if}
      </g>
    {/each}
  </g>
{/snippet}
{#snippet mash()}
  {@const t=4*part(p,.065,.91)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@const x=123+k*23}
  {@const press=ease(f,.05,.40)-ease(f,.69,.94)}
  {@render avocadoBowl(t,0)}
  {#if p<.986}<g transform="translate({x+9*ease(f,.4,.7)+14*ease(f,.78,1)} {88+36*press-20*ease(p,.91,.986)}) rotate({11-13*press})" opacity={1-ease(p,.91,.986)}>{@render fork()}</g>{/if}
{/snippet}
{#snippet season()}
  {@const squeeze=2*part(p,.015,.43)}
  {@const i=Math.min(1,Math.floor(squeeze))}
  {@const f=squeeze-i}
  {@const press=ease(f,.05,.36)-ease(f,.65,.95)}
  {@const stir=ease(p,.67,.95)}
  {@const angle=stir*2*Math.PI}
  {@render avocadoBowl(4,angle)}
  {#each halves as side,j (side)}
    {@const juice=ease(squeeze,j+.55,j+.8)}
    <ellipse cx={151+23*side} cy="124" rx={13*juice} ry={3.1*juice} fill="#d5dc87" opacity={.88*(1-stir)} stroke="none"/>
  {/each}
  {#each salad as s (s.i)}
    {@const start=.474+s.i*.006}
    {@const fall=part(p,start,start+.086)}
    {#if fall>0}<circle cx={mix(159+s.x*9,162+s.x*46,fall)+4*stir*Math.sin(s.angle)} cy={mix(62,123+s.y*7,fall*fall)} r={s.i%3?.83:1.04} fill={s.i%3?'#fff5cd':'#625338'} stroke="none"/>{/if}
  {/each}
  {#if p<.465}
    {#each halves as side,j (side)}
      {@const active=i===j?press:0}
      <g transform="translate({149+23*side} {63+6*active}) rotate({160+side*12}) scale({.8-.22*active} {.79+.05*active})" opacity={1-ease(p,.43,.465)}>{@render limeHalf()}</g>
    {/each}
    {#each [0,.10,.21] as d (d)}
      {@const drop=part(f,.22+d,.55+d)}
      {#if drop>0 && drop<1}<path d="M{149+23*halves[i]+d*19} {72+49*drop*drop}q-1 5 1 5q2-1-1-5Z" fill="#b6c86f" stroke="#8ea557" stroke-width=".8"/>{/if}
    {/each}
  {:else if p<.686}
    <g opacity={ease(p,.445,.478)-ease(p,.646,.686)}>{@render shaker(159,false,part(p,.45,.67))}</g>
  {/if}
  {#if p>.65}
    {@const down=ease(p,.65,.69)-ease(p,.94,.995)}
    <g transform="translate({163+37*Math.sin(angle)} {124-7*Math.cos(angle)-32*(1-down)}) rotate({8*Math.sin(angle)}) scale(.86)" opacity={down}>{@render spoon()}</g>
  {/if}
{/snippet}
{#snippet harissaCream()}
  {@const dose=2*part(p,.02,.43)}
  {@const stir=ease(p,.43,.83)}
  {@const a=stir*2*Math.PI*1.6}
  {@const setAside=ease(p,.84,.985)}
  {@const bx=157+60*setAside}
  <g transform="translate({bx} {126-10*setAside}) scale({1.14-.27*setAside})">
    {@render bowl()}{@render cream(stir)}
    {#each [0,1] as i (i)}
      {@const drop=part(dose,i+.27,i+.51)}
      {#if drop>0 && stir<1}<g transform="translate({(i?12:-14)+14*stir*Math.sin(a+i)} {mix(-30,-1,drop*drop)-1.9*i}) rotate({i*28+90*stir}) scale({.92+1.1*stir} {.85-.67*stir})" opacity={1-stir}>{@render paste()}</g>{/if}
    {/each}
    {#if stir>0 && stir<1}<path d="M-30 -3Q-7 -12 23 -4Q45 5 10 8Q-15 9 -18 4Q-21 -1 -1 -1" fill="none" stroke="#bc573f" stroke-width="3.1" pathLength="1" stroke-dasharray="{stir} 1" opacity={1-stir}/>{/if}
  </g>
  {#if p<.43}
    {@const k=Math.min(1,Math.floor(dose))}
    {@const f=dose-k}
    {@const tip=ease(f,.03,.31)-ease(f,.61,.92)}
    <g transform="translate({bx+(k?12:-14)*1.14} {73+18*tip}) rotate({-28*tip}) scale(.93)" opacity={1-ease(f,.70,1)}>{@render spoon()}
      {#if f<.27}<g transform="translate(-2 -3)">{@render paste()}</g>{/if}
    </g>
  {:else if p<.885}
    {@const down=ease(p,.43,.48)-ease(p,.828,.885)}
    <g transform="translate({157+39*Math.sin(a)} {125-7*Math.cos(a)-35*(1-down)}) rotate({14*Math.sin(a)}) scale(.90)" opacity={down}>{@render spoon()}</g>
  {/if}
{/snippet}

{#if step===9}{@render pickle()}{:else if step===10}{@render scoop()}{:else if step===11}{@render mash()}{:else if step===12}{@render season()}{:else if step===13}{@render harissaCream()}{/if}
