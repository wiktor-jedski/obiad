<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import DrainChickpeas from './CurryWithZucchiniChickpeasAndMushroomsPrep.svelte';
  import { board, bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { towel, shower } from './RatatouilleFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { liver, tissue, cherry, cutFace } from './ChickenLiverWithChickpeasFood.svelte';

  let {step, progress: p}: {step: number; progress: number} = $props();
  const id = $props.id();
  const livers = [[88,127],[159,135],[232,123]];
  const tomatoes = [[84,103],[158,103],[232,103],[84,143],[158,143],[232,143]];
  const basket = [[-29,-11],[-3,-14],[26,-10],[-35,0],[-8,2],[23,4]];
  const sides = [-1,1];
</script>

{#snippet rawBoard()}
  <g style="filter: hue-rotate(-48deg) saturate(.72)">{@render board()}</g>
{/snippet}

{#snippet trim()}
  {@const t = part(p,.035,.94)*3}
  {@const k = Math.min(2,Math.floor(t))}
  {@const f = t-k}
  {@render rawBoard()}
  {#each livers as [x,y],i (x)}
    {@const phase = t-i}
    {@const slide = ease(phase,.17,.65)}
    {@const edge = mix(-30,25,slide)}
    {@const separate = ease(phase,.65,.92)}
    <g transform="translate({x} {y}) scale(.83)">
      {@render liver(0,1)}
      {#if slide<1}
        <clipPath id="{id}-attached{i}"><rect x={edge} y="-23" width="58" height="30" /></clipPath>
        <g clip-path="url(#{id}-attached{i})">{@render tissue()}</g>
      {/if}
      {#if slide>0}
        <clipPath id="{id}-lifted{i}"><rect x="-31" y="-23" width={edge+31} height="30" /></clipPath>
        <g transform="translate({-5*separate} {-30*separate}) rotate({22*slide-20*separate} {edge} -8)">
          <g clip-path="url(#{id}-lifted{i})">{@render tissue()}</g>
        </g>
      {/if}
    </g>
  {/each}
  {#if p<.975}
    {@const slice = ease(f,.17,.65)}
    {@const move = ease(f,.79,1)}
    {@const next = livers[Math.min(k+1,2)]}
    {@const tipX = mix(livers[k][0]+.83*mix(-30,25,slice),next[0]-.83*30,move)}
    {@const lift = 1-ease(f,.045,.17)+ease(f,.67,.79)}
    {@const tipY = mix(livers[k][1],next[1],move)-6.64-33*lift}
    <g opacity={1-ease(p,.94,.975)}><ChefKnife transform="translate({tipX} {tipY}) rotate({-27+8*slice}) scale(.50) translate(48 22)" /></g>
  {/if}
{/snippet}

{#snippet blot()}
  {@const t = part(p,.03,.93)*3}
  {@const k = Math.min(2,Math.floor(t))}
  {@const f = t-k}
  {@const down = ease(f,.07,.29)-ease(f,.43,.58)+ease(f,.6,.70)-ease(f,.76,.87)}
  {@const travel = ease(f,.85,1)}
  {@const next = livers[Math.min(2,k+1)]}
  {@render rawBoard()}
  {#each livers as [x,y],i (x)}
    <g transform="translate({x} {y}) scale(.83)">{@render liver(0,1-ease(t-i,.25,.42))}</g>
  {/each}
  <g transform="translate({mix(livers[k][0],next[0],travel)+3*ease(f,.45,.6)} {mix(livers[k][1],next[1],travel)-41+37*down-17*ease(p,.93,1)}) rotate(-4) scale(.66 {.74-.12*down})">
    {@render towel(ease(t,.27,.39))}
    <path d="M-30 -12 l3 2 -1 3 m12 -5 3 2 -1 3 m12 -5 3 2 -1 3 m12 -5 3 2 -1 3 M-23 2 l3 2 -1 3 m12 -5 3 2 -1 3 m12 -5 3 2 -1 3" fill="none" stroke="#d4cbb9" stroke-width="1.1"/>
    <path d="M-21 -6 q8 -4 13 0 q5 -2 9 2 q-3 6 -13 5 q-9 3 -12 -3Z M9 3 q5 -4 11 -2 q4 3 -1 5 q-8 2 -10 -3Z" fill="#c68c8e" opacity={.65*ease(t,.29,.45)} stroke="none" />
  </g>
{/snippet}

{#snippet discardBrine()}
  {@const lift = ease(p,.64,.76)}
  {@const tip = ease(p,.74,.85)-ease(p,.94,1)}
  {@const empty = ease(p,.805,.945)}
  {@const flow = ease(p,.80,.85)-ease(p,.91,.957)}
  {@const lipX = 220-45*lift}
  {@const lipY = 143-24*lift}
  <g opacity={ease(p,.52,.65)}>{@render basin()}</g>
  {#if p<.64}
    <DrainChickpeas step={3} progress={part(p,0,.64)} />
  {:else}
    <!-- Park the full sieve clear of the bowl before tipping the brine away. -->
    <clipPath id="{id}-strainer"><rect width="320" height="123" /></clipPath>
    <g transform="translate({49*lift} {-41*lift})"><g clip-path="url(#{id}-strainer)"><DrainChickpeas step={3} progress={1} /></g></g>
    {#if flow>0}<path d="M{lipX} {lipY} Q{lipX+4} {lipY+14} 184 168" stroke="#bca174" stroke-width={5.5*flow} fill="none" />{/if}
    <g transform="translate({lipX} {lipY}) rotate({42*tip}) scale(.98 .83) translate(-70.4 0)">
      {@render bowl()}
      {#if empty<1}<ellipse cx={63*tip} cy={2-tip} rx={57*(1-tip*.88)*(1-empty)} ry={10*(1-.84*tip)*(1-empty)} fill="#bb9a65" stroke="none" />{/if}
    </g>
  {/if}
{/snippet}

{#snippet rinse()}
  {@const running = ease(p,.06,.15)-ease(p,.79,.87)}
  {@const wash = part(p,.11,.80)}
  {@const cx = 163+34*Math.sin(wash*2*Math.PI)}
  {@const cy = 115-8*ease(p,.82,.97)}
  {@render basin()}
  {#each [-26,-15,-4,9,23] as x,i (x)}
    {@const d = (p*6+i*.37)%1}
    <path d="M{cx+x} {cy+34+d*12} q-1 3 0 5" fill="none" stroke="#86bac3" stroke-width="2" opacity={(ease(p,.13,.22)-ease(p,.88,.97))*(1-d)} />
  {/each}
  <g transform="translate({cx} {cy})">{@render colander()}
    {#each basket as [x,y],i (x)}
      {@const wet = ease(p,.12+i*.07,.3+i*.07)}
      <g transform="translate({x} {y+1.5*running*Math.sin(wash*12+i)}) rotate({4*i+8*running*Math.sin(wash*8+i)}) scale(.85)">
        {@render cherry()}
        <path d="M-8 -2 q1 -3 2 -1 q1 3 -1 3 q-2 0 -1 -2Z m12 6 q1 -3 2 -1 q1 2 -1 2 q-2 1 -1 -1Z" fill="#d4ebe6" stroke="none" opacity={wet*.88}/>
      </g>
    {/each}
  </g>
  {@render shower(164,41,57,running)}
  <g stroke="#a5d7dd" fill="none" opacity={running}><path d="M153 104 l-4 -4 m19 3 4 -6 m-10 4 2 -3" /></g>
{/snippet}

{#snippet halve()}
  {@const t = part(p,.035,.94)*6}
  {@const k = Math.min(5,Math.floor(t))}
  {@const f = t-k}
  {@render board()}
  {#each tomatoes as [x,y],i (x+320*y)}
    {@const split = ease(t-i,.52,.78)}
    <g transform="translate({x} {y})">
      {#if t-i<.52}
        {@render cherry()}
      {:else}
        {#each sides as side (side)}
          <clipPath id="{id}-half{i}-{side}"><rect x={side<0?-18:0} y="-17" width="18" height="34" /></clipPath>
          <g transform="translate({side*14*split} {side*1.6*split}) rotate({side*11*split})">
            <g clip-path="url(#{id}-half{i}-{side})">{@render cherry()}</g>
            {@render cutFace(split,side)}
          </g>
        {/each}
      {/if}
    </g>
  {/each}
  {#if p<.98}
    {@const down = ease(f,.10,.52)-ease(f,.57,.79)}
    {@const slide = ease(f,.79,1)}
    {@const next = tomatoes[Math.min(k+1,5)]}
    {@const x = mix(tomatoes[k][0],next[0],slide)}
    {@const y = mix(tomatoes[k][1],next[1],slide)-27+41*down}
    <g opacity={1-ease(p,.94,.98)}><ChefKnife transform="translate({x} {y}) rotate({-45-51*down}) scale(.62) translate(48 22)" /></g>
  {/if}
{/snippet}

{#if step===1}{@render trim()}
{:else if step===2}{@render blot()}
{:else if step===4}{@render discardBrine()}
{:else if step===5}{@render rinse()}
{:else if step===6}{@render halve()}{/if}
