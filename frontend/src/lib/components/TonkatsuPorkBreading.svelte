<svelte:options namespace="svg" />

<script lang="ts">
  import Cutlet, { flake, flecks } from './TonkatsuPorkCutlet.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { tongs, shaker } from './KatsuCoating.svelte';
  let { step, progress: p }: { step: number; progress: number } = $props();
  const stations = [55,160,265];
  const cuts = [[102,102],[212,102],[101,147],[214,147]];
  const staged = [63,128,193,258];
</script>

{#snippet dish(kind: number)}
  {@render bowl()}
  {#if kind===0}
    <path d="M-61 1 Q-48 -4 -36 -5 L-18 -9 Q-5 -18 9 -15 L20 -13 32 -9 48 -6 61 0 Q49 12 3 13 Q-42 14 -61 1Z" fill="#f1e9d8" stroke="#c6bba3" stroke-width="1.3" />
    <path d="M-31 -5 q12 -.5 23 -6 m14 1 11 2 m-18 15 13 -1" stroke="#d5c9b4" fill="none" stroke-width="1.5" />
  {:else if kind===1}
    <ellipse rx="63" ry="13" fill="#edc35f" stroke="#c99e4a" stroke-width="1.2" />
    <path d="M-42 1 q8 5 20 5 M26 -6 q12 0 17 2" stroke="#ffe6a0" fill="none" stroke-width="1.7" />
    {#each flecks as f (f.i)}{#if f.i%5===0}<ellipse cx={53*f.x} cy={10*f.y} rx="1.5" ry=".8" fill="#ffecb3" stroke="none" />{/if}{/each}
  {:else}
    <path d="M-61 1 Q-56 -8 -34 -10 Q-22 -13 -14 -11 Q7 -19 22 -13 Q46 -13 61 -2 Q65 6 36 11 Q-19 18 -53 7Z" fill="#dcc298" stroke="#af9167" stroke-width="1.2" />
    {#each flecks as f (f.i)}<g transform="translate({57*f.x} {-1+11*f.y}) rotate({f.angle}) scale(1.25 .88)">{@render flake(f.i)}</g>{/each}
  {/if}
{/snippet}

{#if step===5}
  {@const set = ease(p,.04,.32)}
  <g transform="translate({mix(149,160,set)} {mix(116,137,set)}) scale({mix(1.13,.69,set)} {mix(1.13,.68,set)})">{@render dish(1)}</g>
  {#each [0,2] as kind (kind)}
    {@const arrive = kind===0 ? ease(p,.18,.58) : ease(p,.47,.91)}
    <g transform="translate({mix(kind===0?-52:373,stations[kind],arrive)} {137-12*Math.sin(arrive*Math.PI)}) scale(.69 .68)">{@render dish(kind)}</g>
  {/each}
{:else if step===6}
  {@render board()}
  {@const time = part(p,.025,.97)*4}
  {#each cuts as [x,y],i (x)}
    {@const t = part(time-i)}
    {@const flip = ease(t,.395,.61)}
    {@const cy = y-12*Math.sin(flip*Math.PI)}
    {@const pinch = ease(t,.36,.404)-ease(t,.607,.65)}
    {@const front = t<.51}
    {@const shake = front?part(t,.015,.39):part(t,.615,.985)}
    <g transform="translate({x} {cy}) scale(1.06 {.98*(1-.91*Math.sin(flip*Math.PI))})">
      <Cutlet seasoned={ease(shake,.38,.9)} />
    </g>
    {#if pinch>0}<g transform="translate({x+13} {cy-1-12*(1-pinch)}) scale(.62)" opacity={pinch}>{@render tongs(0)}</g>{/if}
    {#if time>i && time<i+1 && shake>0 && shake<1}
      <g transform="translate({x-1} {y-2}) scale(.71) translate(0 -128)" opacity={ease(shake,0,.1)*(1-ease(shake,.78,1))}>
        {@render shaker(-14,false,shake)}{@render shaker(17,true,shake)}
      </g>
      {#each flecks as f (f.i)}{#if f.i%3===0}
        {@const fall = part(shake,.10+f.i*.007,.36+f.i*.007)}
        {#if fall>0 && fall<1}<circle cx={x+mix(f.i%2 ? 11 : -11,f.x*28,fall)} cy={y+mix(-49,f.y*13,fall*fall)} r="1" fill={f.i%2?'#483b2d':'#fff9df'} stroke="#b6a48b" stroke-width=".4" />{/if}
      {/if}{/each}
    {/if}
  {/each}
{:else if step>=7 && step<=9}
  {@const kind = step-7}
  {@const cx = stations[kind]}
  {@const time = part(p,.025,.96)*4}
  <g transform="translate(160 66) scale(.98 .51) translate(-160 -122)">{@render board()}</g>
  {#each stations as sx,i (sx)}<g transform="translate({sx} 137) scale(.69 .68)">{@render dish(i)}</g>{/each}
  {#each staged as sx,i (sx)}
    {@const t = part(time-i)}
    {@const lower = ease(t,.085,.32)}
    {@const flip = ease(t,.39,.61)}
    {@const lift = ease(t,.69,.935)}
    {@const pinch = ease(t,.01,.085)-ease(t,.94,1)}
    {@const x = mix(mix(sx,cx,lower),sx,lift)}
    {@const y = 65+71*(lower-lift)-19*Math.sin(Math.PI*lower)-15*Math.sin(Math.PI*flip)-22*Math.sin(Math.PI*lift)}
    {@const contact = lower*(1-lift)}
    <g transform="translate({x} {y}) scale({.83+.11*contact} {(.68+.08*contact)*(1-.91*Math.sin(Math.PI*flip))})">
      <Cutlet seasoned={1} coating={kind+.12*ease(t,.30,.39)+.88*ease(t,.49,.59)} />
    </g>
    {#if pinch>0}<g transform="translate({x+12} {y-3-15*(1-pinch)}) scale(.64)" opacity={pinch}>{@render tongs(1-pinch)}</g>{/if}
    {#if lift>0 && lift<.8}
      {#each [-9,1,7] as dx,k (dx)}
        {@const fall = part(t,.708+.022*k,.793+.024*k)}
        {#if fall>0 && fall<1}<g transform="translate({mix(x,cx,fall)+dx} {mix(y+6,137+dx*.2,fall*fall)})" opacity={1-.55*fall}>
          {#if kind===2}{@render flake(k)}{:else}<ellipse rx={kind===1?1.35:1.55} ry={kind===1?2.8:.95} fill={kind===1?'#eabb4b':'#f4ecda'} stroke="none" />{/if}
        </g>{/if}
      {/each}
    {/if}
  {/each}
{/if}
