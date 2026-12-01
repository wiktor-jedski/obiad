<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { board, bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { whole } from './PotatoSaladFood.svelte';
  import { season } from './LiegeoiseSaladFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { potato, rounds } from './TunaNicoiseFood.svelte';
  let { step, progress:p }:{step:number;progress:number}=$props();
  const id=$props.id();
  const rows=[94,123,152];
  const edges=[-38,-22,-7.5,7.5,22,38];
</script>

{#snippet slice()}
  {@const t=4*part(p,.035,.94)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@render board()}
  <defs>
    <g id="{id}-tuber" transform="scale(1.63 .98)">{@render whole()}</g>
    {#each edges.slice(1) as end,i (end)}<clipPath id="{id}-seg{i}"><rect x={edges[i]} y="-17" width={end-edges[i]} height="34"/></clipPath>{/each}
  </defs>
  {#each rows as y,r (y)}
    {@const hit=.08+.59*(y+13-74)/94}
    {@const done=Math.min(4,Math.max(0,Math.floor(t-hit)+1))}
    {#if done<4}
      <g transform="translate(181 {y})">
        <clipPath id="{id}-rest{r}"><rect x={edges[done]} y="-17" width={38-edges[done]} height="34"/></clipPath>
        <use href="#{id}-tuber" clip-path="url(#{id}-rest{r})"/>
      </g>
    {/if}
    {#each edges.slice(1) as end,i (end)}
      {@const release=ease(t,Math.min(i,3)+hit,Math.min(i,3)+hit+.23)}
      {@const middle=(edges[i]+end)/2}
      {@const x=mix(181+middle,70+i*40,release)}
      {#if release>0}
        <g transform="translate({x} {y+(i%2?1:-1)*release})">
          {#if release<1}<g transform="translate({-middle} 0)" opacity={1-release}><use href="#{id}-tuber" clip-path="url(#{id}-seg{i})"/></g>{/if}
          <g opacity={release} transform="rotate({mix(86,-7+3*((i+r)%4),release)}) scale({rounds[r*5+i].size*(.40+.56*release)} {rounds[r*5+i].size})">{@render potato(r*5+i)}</g>
        </g>
      {/if}
    {/each}
  {/each}
  {#if p<1}
    {@const down=part(f,.08,.67)-ease(f,.70,.87)}
    <g opacity={1-ease(p,.94,1)}><ChefKnife transform="translate({181+mix(edges[k+1],edges[Math.min(k+2,4)],ease(f,.87,1))} {74+94*down}) rotate(-106) scale(.51) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet oilDose(t:number, x:number)}
  {@const tip=ease(t,.47,.77)}
  {@const leave=ease(t,.79,1)}
  <g transform="translate({x+45*leave} {79-32*leave}) rotate({-4+59*tip}) scale(.69)" opacity={1-leave}>
    {@render spoon()}<ellipse rx={10.8*ease(t,.10,.41)*(1-tip)} ry={4.5*(1-tip)} fill="#ddbd58" stroke="none"/>
  </g>
  {#if t<.49}<g transform="translate({x-159*.72} {-1.4}) scale(.72 .67)">{@render oilBottle(.30*part(t,0,.49))}</g>{/if}
  {#if tip>0 && tip<1}<path d="M{x-4} 81 Q{x-5} 88 {x-6} {mix(82,118,ease(t,.47,.59))}" fill="none" stroke="#e4c364" stroke-width={3*(1-ease(t,.70,.77))}/>{/if}
{/snippet}

{#snippet seasoning()}
  {@const oil=ease(p,.09,.16)*.5+ease(p,.26,.33)*.5}
  {@const specks=ease(p,.36,.60)}
  {@const toss=part(p,.61,.97)}
  {@const sway=Math.sin(toss*4*Math.PI)*Math.sin(toss*Math.PI)}
  <g transform="translate({160+6*sway} {121-6*Math.abs(sway)}) rotate({5*sway})">
    <g transform="scale(1.23 1.08)">{@render bowl()}</g>
    {#each rounds as r (r.i)}
      {@const hop=Math.sin(Math.PI*toss)*Math.max(0,Math.sin(toss*4*Math.PI+r.i*.32))}
      <g transform="translate({r.bx+7*hop*Math.sign(r.bx)} {r.by-22*hop}) rotate({r.a+23*hop}) scale({.78*r.size})">{@render potato(r.i,0,oil,specks)}</g>
    {/each}
  </g>
  {#if p<.17}{@render oilDose(part(p,0,.17),146)}{:else if p<.34}{@render oilDose(part(p,.17,.34),173)}{/if}
  {@render season(part(p,.34,.50),146,117)}{@render season(part(p,.46,.63),175,121,true)}
{/snippet}

{#snippet spread()}
  {@const setup=ease(p,0,.23)}
  {@const tilt=ease(p,.18,.42)}
  {@const away=ease(p,.57,.72)}
  {@const size=1-.33*setup}
  {@const ang=47*tilt*Math.PI/180}
  {@const cx=160-65*setup-197*away}
  {@const cy=121-62*setup-62*away}
  {@const spread=part(p,.59,.95)}
  <g transform="translate(0 {172*(1-setup)})">{@render tray()}</g>
  {#if away<1}<g transform="translate({cx} {cy}) rotate({47*tilt}) scale({1.23*size} {1.08*size})">{@render bowl()}</g>{/if}
  {#each rounds as r (r.i)}
    {@const at=.28+.0017*(50-r.bx)+r.i%3*.008}
    {@const slide=ease(p,at-.105,at)}
    {@const drop=part(p,at,at+.10)}
    {@const dx=mix(r.bx,85,slide)*size}
    {@const dy=r.by*(1-slide)*size}
    {@const open=ease(spread,(r.i%5)*.11,.48+(r.i%5)*.11)}
    {@const x=mix(157+r.bx*.46,r.x,open)}
    {@const y=mix(110+r.by*.63,r.y,open)}
    <g transform="translate({mix(cx+dx*Math.cos(ang)-dy*Math.sin(ang),x,drop)} {mix(cy+dx*Math.sin(ang)+dy*Math.cos(ang),y,drop*drop)}) rotate({r.a+47*tilt*(1-drop)+8*Math.sin(open*Math.PI)}) scale({r.size*mix(.78*size,.84,drop)})">{@render potato(r.i,0,1,1)}</g>
  {/each}
  {#if p>.58 && p<.995}
    {@const reach=ease(p,.58,.64)-ease(p,.93,.995)}
    <g opacity={reach}><WoodenSpoon x={155-73*ease(spread,0,.4)+73*ease(spread,.4,.58)+77*ease(spread,.58,1)} y={111+17*Math.sin(spread*4*Math.PI)-42*(1-reach)} angle={33+12*Math.sin(spread*4*Math.PI)}/></g>
  {/if}
{/snippet}

{#snippet roast()}
  {@const door=1-ease(p,.16,.25)+ease(p,.33,.40)-ease(p,.72,.78)+ease(p,.84,.91)}
  {@const inside=ease(p,.03,.16)-ease(p,.40,.46)+ease(p,.66,.72)-ease(p,.91,.98)}
  {@const turn=part(p,.46,.66)}
  {@const gold=.46*ease(p,.20,.40)+.54*ease(p,.74,.89)}
  {@const remaining=20-Math.round(10*ease(p,.17,.40)+10*ease(p,.74,.90))}
  <KitchenOven heat={1} {door} setting="200°C" timing={`${remaining} min`}>
    <g transform="translate(160 {mix(149,120,inside)}) scale({mix(1,.72,inside)} {mix(.79,.27,inside)}) translate(-160 -111)">
      {@render tray()}
      {#each rounds as r (r.i)}
        {@const contact=(r.x-77)/166}
        {@const near=Math.max(0,1-Math.abs((r.y-111)*.79-15*Math.sin(2*Math.PI*contact))/21)}
        {@const n=ease(turn,contact-.07,contact+.13)}
        {@const lift=near*Math.sin(n*Math.PI)}
        <g transform="translate({r.x+7*near*n} {r.y-8*lift}) rotate({r.a+32*near*n}) scale({.84*r.size} {.84*r.size*(1-.42*lift)})">{@render potato(r.i,gold,1,1)}</g>
      {/each}
    </g>
    {#if p>.438 && p<.685}
      {@const reach=ease(p,.438,.46)-ease(p,.66,.685)}
      <g opacity={reach}><WoodenSpoon x={77+166*turn} y={153+15*Math.sin(2*Math.PI*turn)-32*(1-reach)} angle={33+9*Math.sin(2*Math.PI*turn)}/></g>
    {/if}
  </KitchenOven>
  {#if p>.91}<g opacity={.66*ease(p,.91,.98)}>{@render steam(170,134,p)}</g>{/if}
{/snippet}

{#if step===2}{@render slice()}{:else if step===3}{@render seasoning()}{:else if step===4}{@render spread()}{:else if step===5}{@render roast()}{/if}
