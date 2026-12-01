<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { pot, lid, cupPour } from './OssobucoFood.svelte';
  import { oil, fond } from './BeefBourguignonFood.svelte';
  import { bubbling, vapour } from './BeefPumpkinStewFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { quantity } from './MolassesBakedBeansFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { bowl, sieve, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { grainSites, kernel, food, morsel, twig, herbSites, crystals, mill, stewSurface } from './IrishStewFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const wine='#e5cb8e', stock='#cfab6e';
</script>

{#snippet base(heat:number)}
  {#if heat>=0}{@render burner(160,177,heat)}{/if}{@render pot('#88705a')}
  <g transform="translate(160 93)">{@render oil(.22)}{@render fond(1)}</g>
{/snippet}
{#snippet wineSurface(level:number)}
  {#if level>0}<g transform="translate(160 93) scale({Math.sqrt(level)})"><ellipse rx="91" ry="21" fill="#d5b17b" fill-opacity=".87" stroke="#b5905b" stroke-width="1"/><path d="M-71 -4q11 -5 22 -6m62 25q12 2 24 -1" stroke="#f3d9a0" fill="none" stroke-width="2"/></g>{/if}
{/snippet}
{#snippet herbs(wilt:number)}
  {#each herbSites as at,i (at)}<g transform="translate({160+at[0]} {93+at[1]}) rotate({at[2]}) scale(.73)">{@render twig(i,wilt)}</g>{/each}
{/snippet}
{#snippet specks(n:number)}
  {#each grainSites.slice(0,23) as b (b.i)}<ellipse cx={160+68*b.x} cy={93+14*b.y} rx="1.25" ry=".8" fill="#594836" stroke="none" opacity={n}/>{/each}
{/snippet}
{#snippet aromatics()}
  {@const pour=part(p,.01,.28)}
  {@const sugar=part(p,.28,.435)}
  {@const leaves=part(p,.435,.68)}
  {@const salt=part(p,.68,.825)}
  {@const pepper=part(p,.825,.98)}
  {@const tilt=ease(leaves,.04,.24)}
  {@const leave=ease(leaves,.78,1)}
  {@const angle=tilt*.45}
  {@const x=112-44*leave}
  {@const y=53-26*leave}
  {@render base(.55)}{@render wineSurface(.92*ease(pour,.22,.79))}
  {#if p<.28}
    <!-- Green white-wine bottle and grape label from the Chicken Basquaise wine scene. -->
    <g transform="translate(58 46) scale(.61)" opacity={1-ease(pour,.73,.98)}>
      <path d="M-5 0h10v22q0 6 6 10q7 5 7 11v47q0 6 -5 6h-26q-5 0 -5 -6v-47q0 -6 7 -11q6 -4 6 -10Z" fill="#71845c" stroke="#45563e" stroke-width="2.2"/>
      <path d="M-5 4h10M-13 40v10" stroke="#b8c89c" stroke-width="2.4"/><path d="M-17 53q17 3 34 0v29q-17 4 -34 0Z" fill="#ece7c7" stroke="#a99c77" stroke-width="1.3"/>
      <g fill="#a7a681" stroke="#73774e" stroke-width="1"><circle cx="-4" cy="64" r="3"/><circle cx="2" cy="64" r="3"/><circle cx="-2" cy="69" r="3"/><circle cx="3" cy="69" r="2.7"/><circle cy="73" r="2.8"/><path d="M-1 61q2 -6 8 -5q-1 5 -8 5Z" fill="#7c8b59"/></g><path d="M-6 0h12v4h-12Z" fill="#b2af84" stroke="#666e4f"/>
    </g>
    <g opacity={1-ease(pour,.88,1)}>{@render cupPour(pour,164,50,157,94,wine,.85,.77)}{@render quantity(247,51,'150 ml')}</g>
  {:else if p<.435}{@render crystals(sugar,148,52,93,24,true)}
  {/if}
  {#if p>=.435}
    {#if leave<1}<g transform="translate({x} {y}) rotate({angle*180/Math.PI}) scale(.78 .65)" opacity={1-leave}>{@render plate()}</g>{/if}
    {#each herbSites as h,i (h)}
      {@const at=.17+.045*i}
      {@const slip=ease(leaves,at-.12,at)}
      {@const f=part(leaves,at,at+.24)}
      {@const dx=mix((i%4-1.5)*15,40,slip)}
      {@const dy=(Math.floor(i/4)-.5)*7*(1-slip)}
      <g transform="translate({mix(x+dx*Math.cos(angle)-dy*Math.sin(angle),160+h[0],f)} {mix(y+dx*Math.sin(angle)+dy*Math.cos(angle),93+h[1],f*f)}) rotate({h[2]+26*tilt*(1-f)}) scale(.73)">{@render twig(i)}</g>
    {/each}
  {/if}
  {#if p>=.68 && p<.825}{@render crystals(salt,157,51,93,27)}{:else if p>=.825}{@render mill(pepper,165,57,93,58)}{@render specks(ease(pepper,.44,.89))}{/if}
{/snippet}
{#snippet boilingWine()}
  {@const high=ease(p,.025,.28)}
  {@const minute=part(p,.23,.96)}
  {@render base(.55+.45*high)}{@render wineSurface(.92-.19*minute)}{@render herbs(minute)}{@render specks(1)}
  <g transform="translate(160 93)">{@render bubbling(p,high)}{@render vapour(p,.81*high)}</g>
  <g opacity={high}>{@render clock(247,42,'3 min',minute)}</g>
{/snippet}
{#snippet solids(depth:number,rich:number)}
  {#each food as b (b.i)}
    <g transform="translate({160+79*b.x} {93+15*b.y+depth*2}) rotate({b.angle*.64}) scale({b.size*(1-.09*rich)})">
      <svg x="-26" y="-17" width="52" height={36-depth*22} overflow="hidden"><g transform="translate(26 17)">{@render morsel(b.kind,b.i,1)}</g></svg>
    </g>
  {/each}
{/snippet}
{#snippet wheat(depth:number)}
  {#each grainSites as b (b.i)}<g transform="translate({160+82*b.x} {93+17*b.y}) rotate({b.angle}) scale({.59-.10*depth})" opacity={1-depth*.39}>{@render kernel(b.i,1)}</g>{/each}
{/snippet}
{#snippet returnFood()}
  {@const move=part(p,.015,.41)}
  {@const tip=ease(move,.07,.29)}
  {@const leave=ease(move,.78,1)}
  {@const ax=113-68*leave}
  {@const ay=49-28*leave}
  {@const angle=.51*tip}
  {@const add=part(p,.40,.68)}
  {@const gw=ease(add,.03,.20)}
  {@const gout=ease(add,.79,1)}
  {@const gx=164-62*gout}
  {@const gy=57-27*gout}
  {@const ga=.49*gw}
  {@const pour=part(p,.68,.975)}
  {@const level=ease(pour,.21,.78)}
  {@render base(.69)}{@render wineSurface(.73)}
  {#if level>0}<g transform="translate(160 93)" opacity={Math.min(1,level*3)}>{@render stewSurface(level,.08)}</g>{/if}
  {@render herbs(.64)}{@render specks(1)}
  {#if leave<1}<g transform="translate({ax} {ay}) rotate({angle*180/Math.PI}) scale(.76 .69)" opacity={1-leave}>{@render bowl()}</g>{/if}
  {#each food as b (b.i)}
    {@const at=.28+(1-b.x)*.18}
    {@const slide=ease(move,at-.16,at)}
    {@const f=part(move,at,at+.19)}
    {@const dx=mix(47*b.x,51,slide)}
    {@const dy=9*b.y*(1-slide)}
    <g transform="translate({mix(ax+dx*Math.cos(angle)-dy*Math.sin(angle),160+79*b.x,f)} {mix(ay+dx*Math.sin(angle)+dy*Math.cos(angle),93+15*b.y+2*level,f*f)}) rotate({b.angle*.64+25*tip*(1-f)}) scale({b.size*mix(.74,1,f)})">
      <svg x="-26" y="-17" width="52" height={36-22*level} overflow="hidden"><g transform="translate(26 17)">{@render morsel(b.kind,b.i,1)}</g></svg>
    </g>
  {/each}
  {#if p>=.40}
    {#if gout<1}<g transform="translate({gx} {gy}) rotate({ga*180/Math.PI}) scale(.69) translate(-60 0)" opacity={1-gout}>{@render sieve()}</g>{/if}
    {#each grainSites as b (b.i)}
      {@const at=.23+.006*b.i}
      {@const slide=ease(add,at-.15,at)}
      {@const f=part(add,at,at+.16)}
      {@const dx=.69*(-60+48*b.x)*(1-slide)}
      {@const dy=.69*7*b.y*(1-slide)}
      <g transform="translate({mix(gx+dx*Math.cos(ga)-dy*Math.sin(ga),160+82*b.x,f)} {mix(gy+dx*Math.sin(ga)+dy*Math.cos(ga),93+17*b.y,f*f)}) rotate({b.angle}) scale({mix(.65,.59-.10*level,f)})" opacity={1-.39*level}>{@render kernel(b.i,1)}</g>
    {/each}
  {/if}
  {#if p>=.68 && p<.995}<g opacity={1-ease(p,.956,.995)}>{@render cupPour(pour,166,53,157,94,stock,1,.90)}{@render quantity(253,52,'450 ml')}</g>{/if}
{/snippet}
{#snippet stew(level:number,rich:number)}
  {@render base(-1)}<g transform="translate(160 93)">{@render stewSurface(level,rich)}</g>{@render herbs(.72+.28*rich)}{@render solids(level,rich)}{@render wheat(level)}
{/snippet}
{#snippet coverBoil()}
  {@const close=ease(p,.045,.45)}
  {@const hot=ease(p,.28,.56)}
  {@const elapsed=part(p,.48,.96)}
  {@render burner(160,177,.69+.26*hot)}{@render stew(1,.08)}
  <g transform="translate(160 93)">{@render bubbling(p,.25+.65*hot)}{@render vapour(p,.33*close)}</g>
  <g transform="translate({160+38*(1-close)} {50+43*close+.75*Math.sin(elapsed*8*Math.PI)*hot}) rotate({-12*(1-close)}) scale({.83+.17*close})">{@render lid()}</g>
  {#if hot>0}<g opacity={hot}>{@render clock(253,42,'5 min',elapsed)}<g transform="translate(228 79) scale(.33)">{@render vapour(p,.86)}</g></g>{/if}
{/snippet}
{#snippet closedPan(x:number,y:number,s:number)}
  <g transform="translate({x} {y}) scale({s}) translate(-160 -93)">{@render pot('#987756')}<g transform="translate(160 93)">{@render lid()}</g></g>
{/snippet}
{#snippet bake()}
  {@const load=ease(p,.08,.42)}
  {@const shut=ease(p,.44,.59)}
  {@const minutes=Math.round(90*(1-ease(p,.59,.96)))}
  <KitchenOven heat={1} setting="180°C" timing={p<.59?'1 h 30 min':`${Math.floor(minutes/60)}:${String(minutes%60).padStart(2,'0')} h`} door={1-shut}>
    {@render closedPan(mix(137,160,load),mix(142,93,load)-13*Math.sin(Math.PI*load),mix(.68,.39,load))}
  </KitchenOven>
{/snippet}
{#snippet finish()}
  {@const open=ease(p,.025,.17)}
  {@const out=ease(p,.18,.44)}
  {@const frame=ease(p,.32,.49)}
  {@const lift=ease(p,.46,.66)}
  {@const heat=ease(p,.58,.74)}
  {@const reduce=ease(p,.69,.97)}
  {#if frame<1}<g transform="translate({-96*frame} 0)" opacity={1-frame}>
    <KitchenOven heat={1} setting="180°C" timing="0:00 h" door={open}>{#if out===0}{@render closedPan(160,93,.39)}{/if}</KitchenOven>
  </g>{/if}
  {#if out>0}
    <g transform="translate({(1-frame)*82} 0)" opacity={frame}>{@render burner(160,177,.92*heat)}</g>
    <g transform="translate({160+25*Math.sin(out*Math.PI)} {93+24*Math.sin(out*Math.PI)}) scale({mix(.39,1,out)}) translate(-160 -93)">
      {@render stew(1-.55*reduce,.50+.47*reduce)}
      <g transform="translate(160 93)">{@render bubbling(p,.92*heat*(1-.35*reduce))}{@render vapour(p,.40*lift+.52*heat)}</g>
      {#if lift<1}<g transform="translate({160+38*lift} {93-43*lift}) rotate({-12*lift}) scale({1-.17*lift})" opacity={1-ease(lift,.58,1)}>{@render lid()}</g>{/if}
    </g>
  {/if}
{/snippet}
{#if step===18}{@render aromatics()}{:else if step===19}{@render boilingWine()}{:else if step===20}{@render returnFood()}{:else if step===21}{@render coverBoil()}{:else if step===22}{@render bake()}{:else if step===23}{@render finish()}{/if}
