<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { water } from './BeefStewFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { bubbles, cupPour, lid } from './OssobucoFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { beef, leaves, broth, chunk, bulb, leaf, seasoned, seasoning } from './SeswaaFood.svelte';

  let {step, progress: p}: {step: number; progress: number} = $props();
  // Small casserole and two plates in the batching view. The cooked plate never holds raw beef.
  const panX = (i: number) => 211+.69*(beef[i][0]-160);
  const panY = (i: number) => 107+.69*(beef[i][1]-93);
  const plateX = [-21,-7,8,21,0];
  const plateY = [-1,-5,-4,0,5];
  const boilSites = [[-73,2],[-39,-13],[-31,12],[0,-15],[12,7],[37,-6],[53,9],[72,-1]];
</script>

{#snippet meat(level: number, tender: number)}
  {#each beef as xy,i (xy)}
    <g transform="translate({xy[0]} {xy[1]+3*level})">{@render chunk(i,1,level,tender)}</g>
  {/each}
{/snippet}

{#snippet filled(level: number, tender: number, heat: number, withBay = true)}
  {@render broth(level,tender)}{@render meat(level,tender)}
  <g transform="translate(150 {90+4*level}) scale(.89)">{@render bulb(tender,level)}</g>
  {#if withBay}
    {#each leaves as xy,i (xy)}<g transform="translate({xy[0]} {xy[1]})">{@render leaf(i)}</g>{/each}
  {/if}
  <g opacity={.65-.25*tender}>{@render seasoned(1,true,180)}</g>
  {#if heat>.15}
    <g transform="translate(160 {97-4*level}) scale({Math.sqrt(level)})" opacity={ease(heat,.15,.8)}>
      {#each boilSites as xy,i (xy)}
        {@const rise = (p*6+i*.37)%1}
        <g transform="translate({xy[0]} {xy[1]}) scale({.65+.35*heat})" opacity={1-.43*rise}>
          <ellipse rx={3+3.4*rise} ry={1.9+2.1*rise} fill="#dcba88" stroke="#8c643f" stroke-width="1.25" />
          <path d="M-2.7 .1 Q-2 -2.4 .9 -1.9 M4 2.8 q2.4 -1.9 4.4 -.3" fill="none" stroke="#fff1cd" stroke-width="1.7" />
        </g>
      {/each}
    </g>
  {/if}
  <g transform="translate(159 82)">{@render steam(p,heat)}</g>
{/snippet}

{#snippet sear()}
  {@const first = ease(p,.015,.17)}
  {@const gather = ease(p,.17,.24)}
  {@const lift = ease(p,.24,.36)}
  {@const unload = ease(p,.36,.41)}
  {@const load = ease(p,.38,.50)}
  {@const second = ease(p,.59,.72)}
  {@const returnPlate = ease(p,.71,.83)}
  {@const sx = mix(205,61,lift)}
  {@const sy = mix(104,141,lift)-40*Math.sin(lift*Math.PI)}
  <g transform="translate(211 107) scale(.69) translate(-160 -93)">
    {@render burner(160,178,.9)}{@render broth(0,0)}
    {@render bubbles(p,160,94,76,15,.45*(first*(1-gather)+second))}
  </g>
  {#if p<.64}
    <g transform="translate({67+88*load-63*ease(p,.53,.64)} {61+12*load-31*ease(p,.53,.64)}) rotate({18*load}) scale(.66 .48)" opacity={1-ease(p,.53,.64)}>{@render plate()}</g>
  {/if}
  {#if p<.97}
    <g transform="translate({61+96*returnPlate} {143-60*returnPlate}) rotate({19*returnPlate}) scale(.66 .49)" opacity={1-ease(p,.91,.97)}>{@render plate()}</g>
  {/if}
  {#if p>.145 && p<.45}
    <g opacity={ease(p,.145,.20)-ease(p,.40,.45)} transform="translate({sx} {sy+4-20*(1-gather)-20*unload}) scale(1.09)">{@render slotted()}</g>
  {/if}
  {#each beef as xy,i (xy)}
    {@const j = i%5}
    {@const drop = ease(p,.48+.007*j,.56+.007*j)}
    {@const back = ease(p,.82+.009*j,.90+.009*j)}
    {@const px = plateX[j]}
    {@const py = plateY[j]}
    {@const firstX = mix(mix(panX(i),sx+px*.68,gather),61+96*returnPlate+px,unload)}
    {@const firstY = mix(mix(panY(i),sy+py*.68,gather),141-60*returnPlate+py+.30*px*returnPlate,unload)}
    {@const x = i<5 ? mix(firstX,panX(i),back) : mix(67+88*load+px,panX(i),drop)}
    {@const y = i<5 ? mix(firstY,panY(i),back*back) : mix(59+12*load+py+.30*px*load,panY(i),drop*drop)}
    <g transform="translate({x} {y}) scale(.69)">{@render chunk(i,i<5 ? first : second)}</g>
  {/each}
  <g transform="translate(210 96) scale(.78)">{@render steam(p,first*(1-gather)*.65+second*.5)}</g>
{/snippet}

{#snippet addSeasonings()}
  {@const onion = ease(p,.05,.22)}
  {@const clear = ease(p,.34,.43)}
  {@const salt = part(p,.33,.52)}
  {@const pepper = part(p,.48,.67)}
  {@const pour = part(p,.64,.98)}
  {@const level = part(pour,.24,.8)}
  {@render burner(160,178,.57)}{@render broth(level,0)}{@render meat(level,0)}
  {#if clear<1}<g transform="translate({106-48*clear} {47-33*clear}) rotate({15*onion}) scale(.76 .52)" opacity={1-clear}>{@render plate()}</g>{/if}
  <g transform="translate({mix(86,150,onion)} {mix(38,90+4*level,onion*onion)}) rotate({-17*(1-onion)}) scale(.89)">{@render bulb(0,level)}</g>
  {#each leaves as xy,i (xy)}
    {@const fall = ease(p,.14+i*.055,.23+i*.055)}
    <g transform="translate({mix(108+13*i,xy[0],fall)} {mix(43+i*3,xy[1],fall*fall)}) rotate({(i-1)*23*(1-fall)})">{@render leaf(i)}</g>
  {/each}
  <g opacity={1-level}>{@render seasoning(salt,false,135)}</g>
  <g opacity={1-.35*level}>{@render seasoning(pepper,true,180)}</g>
  {#if pour>0 && pour<1}<g opacity={ease(pour,0,.08)-ease(pour,.88,1)}>{@render cupPour(pour,201,57,195,91,water,1,.91)}</g>{/if}
{/snippet}

{#snippet braise()}
  {@const close = ease(p,.04,.32)}
  {@const insert = ease(p,.32,.61)}
  {@const shut = ease(p,.61,.8)}
  {@const cooked = part(p,.79,.99)}
  {@const minutes = Math.round(240*(1-cooked))}
  <KitchenOven heat={1} setting="160°C" timing={cooked===0 ? '4 h' : `${Math.floor(minutes/60)}:${String(minutes%60).padStart(2,'0')}`} door={1-shut}>
    <g transform="translate({mix(157,160,insert)} {mix(125,87,insert)}) scale({mix(.78,.45,insert)}) translate(-160 -93)">
      {@render filled(1,0,.78*(1-close))}
      <g transform="translate({160+53*(1-close)} {91-72*(1-close)}) rotate({-12*(1-close)})">{@render lid()}</g>
    </g>
  </KitchenOven>
{/snippet}

{#snippet reduce()}
  {@const place = ease(p,.03,.32)}
  {@const zoom = ease(p,.32,.48)}
  {@const open = ease(p,.44,.60)}
  {@const dry = ease(p,.57,.97)}
  {@const x = mix(79,222-62*zoom,place)}
  {@const y = mix(96,117-24*zoom,place)-13*Math.sin(place*Math.PI)}
  {@const size = mix(.36,.65+.35*zoom,place)}
  {#if zoom<1}<g transform="translate({79-132*zoom} 108) scale(.60) translate(-160 -102)" opacity={1-zoom}><KitchenOven heat={1} door={1} setting="160°C" /></g>{/if}
  <g transform="translate({222-62*zoom} {117-24*zoom}) scale({.65+.35*zoom}) translate(-160 -93)">{@render burner(160,178,place*.96)}</g>
  <g transform="translate({x} {y}) scale({size}) translate(-160 -93)">
    {@render filled(.97-.85*dry,1,open*(.94-.64*dry))}
    {#if open<1}<g transform="translate({160+38*open} {91-39*open}) rotate({-7*open})" opacity={1-ease(open,.68,1)}>{@render lid()}</g>{/if}
  </g>
{/snippet}

{#snippet discardLeaves()}
  {@const time = 3*part(p,.035,.94)}
  {@const k = Math.min(2,Math.floor(time))}
  {@const f = time-k}
  {@const carry = ease(f,.22,.71)}
  {@const next = ease(f,.77,1)}
  {@const destX = 247+k*7}
  {@const destY = 138+(k%2)*4}
  {@const sourceX = 111+.75*(leaves[k][0]-160)}
  {@const sourceY = 110+.75*(leaves[k][1]-93)}
  {@const x = mix(sourceX,destX,carry)}
  {@const y = mix(sourceY,destY,carry)-41*Math.sin(carry*Math.PI)}
  <g transform="translate(111 110) scale(.75) translate(-160 -93)">{@render burner(160,178,.12)}{@render filled(.12,1,.13,false)}</g>
  <g transform="translate(253 141) scale(.62 .59)">{@render bowl()}</g>
  {#each leaves as xy,i (xy)}
    <g transform="translate({i<k ? 247+i*7 : i===k ? x : 111+.75*(xy[0]-160)} {i<k ? 138+(i%2)*4 : i===k ? y : 110+.75*(xy[1]-93)}) rotate({i*11*(i<k ? 1 : i===k ? carry : 0)}) scale(.75)">{@render leaf(i)}</g>
  {/each}
  {@const nextX = k<2 ? 111+.75*(leaves[k+1][0]-160) : 273}
  {@const nextY = k<2 ? 110+.75*(leaves[k+1][1]-93) : 53}
  <g transform="translate({mix(x,nextX,next)} {mix(y,nextY,next)-16*(1-ease(f,.04,.21))-20*Math.sin(next*Math.PI)}) scale(.68)" opacity={1-ease(p,.93,1)}>{@render tongs(1-ease(f,.05,.22)+ease(f,.72,.82))}</g>
{/snippet}

{#if step===4}{@render sear()}
{:else if step===6}{@render addSeasonings()}
{:else if step===7}
  {@const hot = ease(p,.03,.9)}
  {@render burner(160,178,.57+.43*hot)}{@render filled(1,0,hot)}
{:else if step===8}{@render braise()}
{:else if step===9}{@render reduce()}
{:else if step===10}{@render discardLeaves()}
{/if}
