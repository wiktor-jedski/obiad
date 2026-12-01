<svelte:options namespace="svg" />

<script module lang="ts">
  import { disc } from './FalafelPitaFood.svelte';
  export { radishSlice, cucumberSlice };
</script>

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { leaf, wetMark, basket } from './TarbesSaladFood.svelte';
  import { shower, towel } from './RatatouilleFood.svelte';
  import { bulb } from './RadishPieFood.svelte';
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const loose = [[-41,-1,-38],[-19,-10,-20],[10,-12,7],[37,-3,32],[-13,3,-54],[15,5,39]];
  const strips = Array.from({length: 13}, (_, i) => -47 + i * 7.8);
  const lanes = [
    { x: 91, rows: [95,114,133,152], radius: 14.5, cuts: 4, start: 0 },
    { x: 151, rows: [103,124,145], radius: 14.5, cuts: 4, start: 4 },
    { x: 231, rows: [122], radius: 44, cuts: 10, start: 8 }
  ];
  const cutX = (lane: typeof lanes[number], i:number) => lane.x - lane.radius + 2 * lane.radius * (i+1)/(lane.cuts+1);
</script>

{#snippet radishSlice()}
  <ellipse rx="12.4" ry="12.8" fill="#d54d65" stroke="#9f4058" stroke-width="1.25" />
  <ellipse cx=".5" cy="-.6" rx="10.8" ry="11.2" fill="#fff5dd" stroke="#ea9ca3" stroke-width=".8" />
  <path d="M-7 -4 q2 -4 5 -4 m6 14 2 -2" fill="none" stroke="#eed8c1" stroke-width="1.05" />
{/snippet}

{#snippet cucumberSlice()}
  <ellipse rx="14.6" ry="15.4" fill="#51844d" stroke="#3e6d44" stroke-width="1.15" />
  {@render disc(false)}
{/snippet}

{#snippet wash()}
  {@const water = ease(p,.035,.11)-ease(p,.40,.48)}
  {@const sway = 30*Math.sin(part(p,.07,.45)*2*Math.PI)*water}
  {@const cloth = ease(p,.49,.64)-ease(p,.84,.97)}
  {@const blotted = ease(p,.64,.82)}
  {@const pat = Math.sin(part(p,.63,.83)*Math.PI*2)**2}
  {@const wet = ease(p,.09,.26)*(1-blotted)}
  <ellipse cx="160" cy="168" rx="115" ry="23" fill="#bdccca" stroke="#79928e" />
  <ellipse cx="160" cy="167" rx="105" ry="17" fill="#88a3a6" stroke="#708c90" />
  <path d="M92 153 V40 Q92 22 107 22 H126 V31 H110 Q101 31 101 40 V154Z" fill="#a8b9b8" stroke="#637e7e" />
  <ellipse cx="97" cy="153" rx="10" ry="3.4" fill="#a0b7b2" stroke="#6e8b88" />
  <g transform="translate({160+sway} 125)">
    {@render basket()}
    {#each loose as item, i (item)}
      <g transform="translate({item[0]} {item[1]+1.6*water*Math.sin(p*35+i)}) rotate({item[2]}) scale(.63 .54)">
        {@render leaf()}
        <g opacity={wet}>{@render wetMark(-8,1)}{@render wetMark(11,-12)}</g>
      </g>
    {/each}
    {#each [-37,-16,11,34] as dx, i (dx)}
      {@const fall = (p*6+i*.38)%1}
      <ellipse cx={dx} cy={165-125+fall*16} rx="1.7" ry="3.1" fill="#b5e3e3" stroke="none" opacity={water*Math.sin(fall*Math.PI)} />
    {/each}
  </g>
  {@render shower(164,33,72,water)}
  {#if p>.48 && p<.98}
    <g transform="translate({160+114*(1-cloth)} {117-60*(1-cloth)+4*pat}) rotate({-17*(1-cloth)}) scale(1.16 .92)" opacity={ease(p,.48,.56)-ease(p,.90,.98)}>
      {@render towel(blotted)}
    </g>
  {/if}
{/snippet}

{#snippet leafStack()}
  <g transform="translate(-4 2) rotate(-8)">{@render leaf()}</g>
  <g transform="translate(4 -1) rotate(7)">{@render leaf()}</g>
  <g transform="scale(.96)">{@render leaf()}</g>
{/snippet}

{#snippet cutLeaves()}
  {@const count = strips.length-2}
  {@const time = part(p,.045,.94)*count}
  {@const n = Math.min(count-1,Math.floor(time))}
  {@const f = time-n}
  {@const done = Math.min(count,Math.floor(time+.45))}
  {@const down = ease(f,.06,.55)-ease(f,.59,.88)}
  {@const spread = n+ease(f,.55,.92)}
  {@render board()}
  <defs>
    <g id="{id}-stack">{@render leafStack()}</g>
    <clipPath id="{id}-stack-remains"><rect x={strips[done]} y="-50" width="100" height="90" /></clipPath>
    {#each strips.slice(1) as end,j (end)}<clipPath id="{id}-strip{j}"><rect x={strips[j]} y="-50" width={end-strips[j]} height="90" /></clipPath>{/each}
  </defs>
  <g transform="translate(182 124) scale(1.39 .87)">
    {#if done<count}<use href="#{id}-stack" clip-path="url(#{id}-stack-remains)" />{/if}
    {#each strips.slice(1) as end,j (end)}
      {#if j<done || done===count}
        {@const k = Math.min(count-1,j)}
        {@const separate = ease(time,k+.55,k+.92)}
        <g transform="translate({(j===count?separate:-Math.max(0,spread-j))*4.1} {(j%2?3:-2)*separate}) rotate({(j%3-1)*1.6*separate} {(end+strips[j])/2} 0)">
          <use href="#{id}-stack" clip-path="url(#{id}-strip{j})" />
        </g>
      {/if}
    {/each}
  </g>
  {#if p<1}
    {@const edge = mix(strips[n+1],strips[Math.min(count,n+2)],ease(f,.86,1))}
    <g opacity={1-ease(p,.94,1)}><ChefKnife transform="translate({182+1.39*edge} {93+53*down}) rotate(-106) scale(.66) translate(48 22)" /></g>
  {/if}
{/snippet}

{#snippet wholeCucumber()}
  <path d="M-43 0 Q-44 -9 -34 -10 Q-11 -15 12 -13 Q26 -12 36 -11 Q48 -9 43 2 Q40 12 28 12 Q0 13 -28 12 Q-42 12 -43 0Z" fill="#54824d" stroke="#3d6942" stroke-width="1.55" />
  <path d="M-35 -4 Q-4 -11 31 -6 M-31 6 Q-9 9 10 5" fill="none" stroke="#88aa60" stroke-width="2.3" />
  <path d="M-29 1 l2 -1 m13 -4 2 -1 m15 6 2 -2 m15 -3 1 -1 m12 6 1 -1" stroke="#b2bd76" stroke-width="1.75" />
{/snippet}

{#snippet sliceVegetables()}
  {@const time = part(p,.03,.965)*18}
  {@render board()}
  {#each lanes as lane,g (lane.x)}
    {@const timeHere = Math.max(0, Math.min(lane.cuts,time-lane.start))}
    {@const n = Math.min(lane.cuts-1,Math.floor(timeHere))}
    {@const f = timeHere-n}
    {@const y0 = lane.rows[0]-15}
    {@const y1 = lane.rows[lane.rows.length-1]+12}
    {#each lane.rows as y,r (y)}
      {@const hit = .08+.52*(y-y0)/(y1-y0)}
      {@const done = Math.min(lane.cuts,Math.floor(timeHere+1-hit))}
      {@const spread = n+ease(f,hit,hit+.22)}
      {@const edge = done?cutX(lane,done-1):lane.x-lane.radius-3}
      {#if done<lane.cuts}
        <clipPath id="{id}-remain-{g}-{r}"><rect x={edge} y={y-18} width={2*lane.radius+6} height="38" /></clipPath>
        <g clip-path="url(#{id}-remain-{g}-{r})"><g transform="translate({lane.x} {y})">
          {#if g===2}{@render wholeCucumber()}{:else}<g transform="scale(.79 .51)">{@render bulb()}</g>{/if}
        </g></g>
      {/if}
      {#each Array(lane.cuts+1) as _,j (j)}
        {#if j<done || done===lane.cuts}
          {@const dx = 2*lane.radius/(lane.cuts+1)}
          {@const mid = lane.x-lane.radius+dx*(j+.5)}
          {@const k = Math.min(j,lane.cuts-1)}
          {@const separate = ease(timeHere,k+hit,k+hit+.22)}
          {@const body = g===2 ? .82+.18*Math.sin(Math.PI*(j+.5)/(lane.cuts+1)) : Math.sqrt(1-((j+.5)/(lane.cuts+1)*2-1)**2)}
          <g transform="translate({mid+(j===lane.cuts?separate:-Math.max(0,spread-j))*(g===2?1.9:2.1)} {y+separate*(j%2?1.3:-.7)}) rotate({(j%3-1)*5*separate}) scale({body*(g===2?.18:.16)+(g===2?.13:.11)*separate} {body*(g===2?.87:.65)})">
            {#if g===2}{@render cucumberSlice()}{:else}{@render radishSlice()}{/if}
          </g>
        {/if}
      {/each}
    {/each}
    {#if time>=lane.start && (time<lane.start+lane.cuts || g===2) && p<1}
      {@const yy = f<=.6?mix(y0,y1,part(f,.08,.60)):mix(y1,y0,ease(f,.63,.86))}
      {@const next = g<2 && n===lane.cuts-1?cutX(lanes[g+1],0):cutX(lane,Math.min(n+1,lane.cuts-1))}
      <g opacity={1-ease(p,.965,1)}><ChefKnife transform="translate({mix(cutX(lane,n),next,ease(f,.85,1))} {yy}) rotate(-106) scale(.58) translate(48 22)" /></g>
    {/if}
  {/each}
{/snippet}

{#if step===1}{@render wash()}{:else if step===2}{@render cutLeaves()}{:else if step===3}{@render sliceVegetables()}{/if}
