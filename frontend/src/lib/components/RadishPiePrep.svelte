<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import ShopskaSalad from './ShopskaSalad.svelte';
  import { board, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { onionQuarter } from './FalafelPitaFood.svelte';
  import { bulb, tops, cube, onionBit } from './RadishPieFood.svelte';

  let { step, progress: t }: { step: number; progress: number } = $props();
  const id = $props.id();
  const washed = [[-32,-4,-27],[-6,-9,-11],[23,-7,27],[-15,5,-27],[12,4,13],[39,3,32]];
  const trimRoots = [[152,92],[195,119],[159,148]];
  const xs = [-43,-22,-8,8,22,43];
  const ys = [-40,-7,7,48];
  const rows = [0,1,2], columns = [0,1,2,3,4];
</script>

{#snippet dice(onion: boolean, t: number, tag: string, knife: boolean)}
  {@const h = part(t,.015,.39)*2}
  {@const v = part(t,.4,.94)*4}
  {@const cross = t>=.395}
  {@const time = cross ? v : h}
  {@const last = cross?3:1}
  {@const k = Math.min(last,Math.floor(time))}
  {@const f = time-k}
  {@const down = ease(f,.02,.5)-ease(f,.59,.82)}
  {@const rowCuts = Math.min(2,Math.floor(h+.5))}
  {@const colCuts = Math.min(4,Math.floor(v+.5))}
  <defs>
    <g id="{tag}-food">{#if onion}{@render onionQuarter()}{:else}<g transform="scale(1.95 1.53)">{@render bulb(1,.7)}</g>{/if}</g>
  </defs>
  {#each rows as row (row)}
    {@const strip = row===0?-ease(h,.5,.89):row===2?ease(h,1.5,1.89):0}
    {#if row<=rowCuts && colCuts<4}
      <clipPath id="{tag}-strip-{row}"><rect x={xs[colCuts]} y={ys[row]} width={xs[5]-xs[colCuts]} height={ys[row===rowCuts?3:row+1]-ys[row]} /></clipPath>
      <g transform="translate(0 {3*strip})"><g clip-path="url(#{tag}-strip-{row})"><use href="#{tag}-food" /></g></g>
    {/if}
    {#each columns as col (col)}
      {#if (col<colCuts || colCuts===4) && !(onion && row===0 && (col===0||col===4))}
        {@const cut = Math.min(col,3)}
        {@const separate = ease(v,cut+.5,cut+.91)}
        {@const cx = [-29,-15,0,15,29][col]}
        {@const cy = [-13,0,13][row]}
        <g transform="translate({cx+(col-2)*4*separate} {cy+3*strip+(row-1)*4*separate}) rotate({(row-col)*4*separate}) scale({onion?1.37:1.26})">
          {#if onion}{@render onionBit()}{:else}{@render cube(row+col)}{/if}
        </g>
      {/if}
    {/each}
  {/each}
  {#if knife && t<.99}
    {@const stations = cross?xs:ys}
    {@const at = mix(stations[k+1],stations[Math.min(k+1,last)+1],ease(f,.82,1))}
    {@const lift = 27*(1-down)+9*ease(t,.94,.99)}
    <g opacity={1-ease(t,.94,.99)}>
      {#if cross}<ChefKnife transform="translate({at+3} {-lift}) rotate(-89) scale(.73)" />
      {:else}<ChefKnife transform="translate(10 {at-lift+5}) scale(1.07)" />{/if}
    </g>
  {/if}
{/snippet}

{#if step===2}
  {@const flow = ease(t,.035,.15)-ease(t,.7,.81)}
  {@const rinse = Math.sin(t*11)*flow}
  {@const drain = ease(t,.69,.94)}
  <ellipse cx="156" cy="177" rx="99" ry="9" fill="#93b5bc" stroke="#58767e" />
  <ellipse cx="156" cy="177" rx="17" ry="3.4" fill="#75969b" stroke="none" />
  <g transform="translate({152+17*rinse} {125-8*drain}) rotate({-5*drain})">
    <g transform="scale(1.07 .91)">{@render sieve()}</g>
    {#each washed as [x,y,a],i (x)}
      <g transform="translate({x} {y-5}) rotate({a+2*rinse}) scale(.83)">
        {@render tops()}{@render bulb()}
        <g opacity={1-ease(t,.09+i*.07,.3+i*.07)} stroke="#8d6951" stroke-width="2.3"><path d="M-7 1 l2 1 M3 6 l1 -.5" /></g>
      </g>
    {/each}
  </g>
  {@render shower(148,35,59+5*rinse,flow)}
  {#each [-34,-19,0,18,33] as x,i (x)}
    {@const fall = (3.4*t+i*.21)%1}
    <path d="M{153+x+11*rinse} {152-7*drain+fall*19} q-3 6 .5 6 q3 -1 -.5 -6Z" fill="#9cdbe4" stroke="none" opacity={(ease(t,.09,.21)-ease(t,.81,.97))*Math.sin(Math.PI*fall)} />
  {/each}
{:else if step===3}
  {@const clock = part(t,.02,.94)*3}
  {@const n = Math.min(2,Math.floor(clock))}
  {@const cycle = clock-n}
  {@const down = ease(cycle,.02,.4)-ease(cycle,.48,.75)}
  {@render board()}
  <g transform="translate(47 123)"><path d="M-25 -5 H24 L20 31 Q0 39 -19 31Z" fill="#8a9b8c" stroke="#576b5c" /><ellipse cy="-5" rx="25" ry="8" fill="#546e59" /></g>
  {#each trimRoots as [x,y],i (x+y)}
    {@const cut = clock>=i+.40}
    {@const toss = ease(clock,i+.43,i+.95)}
    <g transform="translate({x} {y}) rotate(-90) scale(.86)">
      {#if cut}
        <clipPath id="{id}-trim-{i}"><rect x="-22" y="-12.5" width="44" height="42" /></clipPath>
        <g clip-path="url(#{id}-trim-{i})">{@render bulb()}</g>
        <path d="M-8 -12.4 Q-1 -14 7 -12.4" fill="none" stroke="#f9c8b7" stroke-width="2" />
      {:else}{@render bulb()}{/if}
    </g>
    {#if toss<1}
      <g transform="translate({mix(x,56,toss)} {mix(y,132,toss)-37*Math.sin(Math.PI*toss)}) rotate({-90+145*toss}) scale(.86)" opacity={1-ease(toss,.79,1)}>
        {@render tops()}
        {#if cut}<clipPath id="{id}-cap-{i}"><rect x="-22" y="-26" width="44" height="13.5" /></clipPath><g clip-path="url(#{id}-cap-{i})">{@render bulb()}</g>{/if}
      </g>
    {/if}
  {/each}
  {#if t<.96}
    {@const travel = ease(cycle,.76,1)}
    {@const next = trimRoots[Math.min(2,n+1)]}
    <g opacity={1-ease(t,.88,.96)}><ChefKnife transform="translate({mix(trimRoots[n][0],next[0],travel)-11} {mix(trimRoots[n][1],next[1],travel)-36*(1-down)}) rotate(-85) scale(.73)" /></g>
  {/if}
{:else if step===7}
  {@render board()}
  <g transform="translate(116 112) scale(1.02)">{@render dice(false,part(t,0,.49),id+'-first',t<.49)}</g>
  <g transform="translate(210 129) scale(.96)">{@render dice(false,part(t,.49,1),id+'-second',t>=.49)}</g>
{:else if step===10}
  <!-- Two independent boards keep parsley out of the onion going into the butter. -->
  {@const move = ease(t,.42,.55)}
  {@const overview = ease(t,.87,1)}
  {@const zoom = mix(.84,.53,overview)}
  {@const camera = mix(145+260*move,276,overview)}
  <g transform="translate(160 119) scale({zoom}) translate({-camera} -119)">
    <g opacity={Math.max(1-move,overview)}>
      {@render board()}
      <g transform="translate(144 123) scale(1.42)">{@render dice(true,part(t,0,.44),id+'-onion',t<.44)}</g>
    </g>
    <g transform="translate(265 0)" opacity={move}><ShopskaSalad step={7} progress={part(t,.51,.89)} /></g>
  </g>
{/if}
