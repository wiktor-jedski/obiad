<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { whole } from './PotatoSaladFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { wetMark } from './TarbesSaladFood.svelte';
  import { egg } from './MushroomCroquetteFood.svelte';
  import { bacon } from './ChickenGratinFood.svelte';
  import { wedge, pod, tip, eggRound } from './LiegeoiseSaladFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const tubers=[81,160,239];
  const rows=[88,101,114,127,140,153];
  const rashers=[100,137];
  const baconEdges=[-33,-25,-17,-9,-1,7,15,23,33];
  const eggRows=[99,145];
  const eggEdges=[-31,-20,-10,0,10,20,31];
  const shellPanels=[
    '-23,-30 1,-30 3,-15 -3,-8 -8,-10 -15,-6 -23,-7',
    '1,-30 23,-30 23,-6 14,-9 8,-6 -3,-8 3,-15',
    '-23,-7 -15,-6 -8,-10 -3,-8 0,0 -4,7 -13,5 -23,11',
    '-3,-8 8,-6 14,-9 23,-6 23,10 12,7 6,10 -4,7 0,0',
    '-23,11 -13,5 -4,7 3,16 0,30 -23,30',
    '-4,7 6,10 12,7 23,10 23,30 0,30 3,16'
  ];
  const chips=[[-30,-14],[26,-20],[-37,0],[39,1],[-28,17],[34,19]];
</script>

{#snippet blade(x:number,y:number,scale=.65)}
  <ChefKnife transform="translate({x} {y}) rotate(-105) scale({scale}) translate(48 22)"/>
{/snippet}
{#snippet runoff(x:number,y:number,t:number,flow:number)}
  <g fill="#99cbd2" stroke="none" opacity={flow}>
    {#each [-27,-14,0,15,26] as dx,i (dx)}
      {@const fall=(t*5+i*.19)%1}
      <ellipse cx={x+dx} cy={y+19*fall} rx="1.7" ry="3.2" opacity={Math.sin(Math.PI*fall)}/>
    {/each}
  </g>
{/snippet}

{#if step===1}
  {@const t=3*part(p,.065,.89)}
  {@const k=Math.min(2,Math.floor(t))}
  {@const f=t-k}
  {@const target=k+ease(f,.72,1)*(k<2?1:0)}
  {@const cx=204-44*target}
  {@const water=ease(p,.02,.08)-ease(p,.90,.96)}
  {@const brush=ease(p,.025,.085)-ease(p,.875,.965)}
  {@render basin()}
  <g transform="translate({cx} 124) scale(1.13 .82)">{@render colander()}</g>
  {#each [-1,0,1] as slot,i (slot)}
    {@const clean=ease(t,i+.08,i+.72)}
    <g transform="translate({cx+44*slot} {117+(i%2)*2}) rotate({-10+i*8+9*Math.sin(clean*2*Math.PI)}) scale(1.04)">
      {@render whole()}
      <path d="M-13 -2 q2 -3 5 -2 l3 2 -2 2 -4 .6Z M-1 6 l3 -4 5 .4 1 3.2 -4 2Z M11 -4 l2 -2 3 2 -2 2Z" fill="#836147" stroke="none" opacity={1-clean}/>
      <g opacity={clean}>{@render wetMark(-8,-3)}{@render wetMark(9,3)}</g>
    </g>
  {/each}
  {@render shower(164,48,53,water)}
  {@render runoff(cx,155,p,water)}
  {#if brush>0}<g transform="translate({162+11*Math.sin(6*Math.PI*Math.min(f/.72,1))+30*(1-brush)} {104-31*(1-brush)+2*Math.cos(f*9)}) rotate({18+12*Math.sin(f*19)}) scale(.83)" opacity={brush}>{@render brushHead()}</g>{/if}
{:else if step===2}
  {@const t=6*part(p,.035,.92)}
  {@const k=Math.min(5,Math.floor(t))}
  {@const f=t-k}
  {@const down=ease(f,.065,.58)-ease(f,.63,.81)}
  {@const x=mix(tubers[Math.floor(k/2)],tubers[Math.floor(Math.min(5,k+1)/2)],ease(f,.81,1))}
  {@render board()}
  {#each tubers as cx,i (cx)}
    {@const phase=t-2*i}
    {@const half=ease(phase,.42,.64)}
    {@const turn=ease(phase,.80,1)}
    {@const tipY=79+87*ease(phase-1,.065,.58)}
    <g transform="translate({cx} 123) rotate({90*turn}) scale(1.18)">
      {#if half===0}{@render whole()}{:else}
        {#each [-1,1] as side (side)}
          {@const cross=side<0?ease(tipY,102,115):ease(tipY,144,161)}
          {#each [-1,1] as end (end)}
            <g transform="translate({side*10*half} {end*10*cross}) scale({-side} {-end})">{@render wedge(half,cross)}</g>
          {/each}
        {/each}
      {/if}
    </g>
  {/each}
  {#if p<.98}<g opacity={1-ease(p,.92,.98)}>{@render blade(x,79+87*down,.57)}</g>{/if}
{:else if step===6}
  {@const sweep=ease(p,.14,.72)}
  {@const tipY=mix(76,166,sweep)}
  {@render board()}
  <defs>
    <g id="{id}-pod">{@render pod()}{@render tip()}</g>
    <clipPath id="{id}-stem"><rect x="-60" y="-22" width="22" height="40"/></clipPath>
    <clipPath id="{id}-body"><rect x="-38" y="-22" width="96" height="40"/></clipPath>
  </defs>
  {#each rows as row,i (row)}
    {@const release=ease(tipY,row+2,row+12)}
    <g transform="translate(169 {row}) scale(1.48 .86)">
      <g transform="translate({-21*release} {3*release}) rotate({(i%2?7:-7)*release} -42 0)"><use href="#{id}-pod" clip-path="url(#{id}-stem)"/></g>
      <use href="#{id}-pod" clip-path="url(#{id}-body)"/>
    </g>
  {/each}
  {#if p<.955}<g opacity={1-ease(p,.84,.955)}>{@render blade(112.75,tipY-78*ease(p,.74,.96),.55)}</g>{/if}
{:else if step===7}
  {@const reach=ease(p,.04,.22)-ease(p,.77,.94)}
  {@const sweep=ease(p,.22,.71)}
  {@const run=ease(p,.14,.23)-ease(p,.73,.81)}
  {@const cx=213-72*reach+39*sweep*reach}
  {@render basin()}
  <g transform="translate({cx} 116) rotate({3.7*Math.sin(sweep*4*Math.PI)})">
    {@render colander()}
    {#each rows as row,i (row)}<g transform="translate({(i%3-1)*12} {-7+2.6*i}) rotate({-9+i*3}) scale(.90 .59)">{@render pod()}
      <g opacity={ease(p,.20+i*.025,.55+i*.024)}>{@render wetMark(-11,0)}</g></g>{/each}
  </g>
  {@render shower(159,39,62,run)}
  {@render runoff(cx,152,p,run)}
{:else if step===10}
  {@const t=7*part(p,.04,.93)}
  {@const k=Math.min(6,Math.floor(t))}
  {@const f=t-k}
  {@const down=ease(f,.045,.58)-ease(f,.63,.85)}
  {@const bladeX=mix(baconEdges[k+1],baconEdges[Math.min(7,k+2)],ease(f,.82,1))}
  {@render board()}
  <defs><g id="{id}-rasher">{@render bacon(0)}</g>
    {#each baconEdges.slice(1) as end,j (end)}<clipPath id="{id}-b{j}"><rect x={baconEdges[j]} y="-12" width={end-baconEdges[j]} height="24"/></clipPath>{/each}
  </defs>
  {#each rashers as y,h (y)}
    {@const contact=h?.55:.31}
    <g transform="translate(160 {y}) scale(2.12 3.02)">
      {#each baconEdges.slice(1) as end,j (end)}
        {@const released=ease(t,Math.min(j,6)+contact,Math.min(j,6)+contact+.29)}
        {@const earlier=Math.max(0,Math.min(6-j,k-j-1))+((k>j)?ease(f,contact,contact+.29):0)}
        <g transform="translate({j===7?.95*released:-2.35*(released+earlier)} {(j%2?1:-1)*.94*released})"><use href="#{id}-rasher" clip-path="url(#{id}-b{j})"/></g>
      {/each}
    </g>
  {/each}
  {#if p<.99}<g opacity={1-ease(p,.93,.99)}>{@render blade(160+2.12*bladeX,84+74*down,.61)}</g>{/if}
{:else if step===17}
  {@render board()}
  {#each [91,223] as x,h (x)}
    {@const t=part(p,.025+.465*h,.50+.465*h)}
    {@const tap=ease(t,0,.09)-ease(t,.10,.17)}
    <g transform="translate({x} {115-7*tap}) rotate({(h?7:-7)+9*tap}) scale(1.17)">
      {@render egg(false)}
      {#each shellPanels as polygon,j (polygon)}
        {@const peel=ease(t,.17+.105*j,.42+.105*j)}
        {@const side=j%2?1:-1}
        <clipPath id="{id}-flake{h}-{j}"><polygon points={polygon}/></clipPath>
        <g transform="translate({chips[j][0]*peel} {chips[j][1]*peel-7*Math.sin(Math.PI*peel)}) rotate({side*(22+j*4)*peel})">
          <g clip-path="url(#{id}-flake{h}-{j})">{@render egg(true)}</g>
        </g>
      {/each}
      {#if t>.10 && t<.24}<path d="M-14 -7 l6 -3 5 2 3 8 -4 7 7 9" fill="none" stroke="#a87b58" stroke-width=".95" opacity={ease(t,.1,.14)-ease(t,.18,.24)}/>{/if}
    </g>
  {/each}
{:else if step===18}
  {@const t=10*part(p,.035,.94)}
  {@const k=Math.min(9,Math.floor(t))}
  {@const f=t-k}
  {@const next=Math.min(9,k+1)}
  {@const across=ease(f,.76,1)}
  {@const down=ease(f,.06,.52)-ease(f,.57,.79)}
  {@render board()}
  <defs>
    <g id="{id}-peeled" transform="rotate(90) scale(1.28)">{@render egg(false)}</g>
    {#each eggEdges.slice(1) as end,i (end)}<clipPath id="{id}-slice{i}"><rect x={eggEdges[i]} y="-23" width={end-eggEdges[i]} height="46"/></clipPath>{/each}
  </defs>
  {#each eggRows as y,h (y)}
    {#each eggEdges.slice(1) as end,i (end)}
      {@const release=ease(t,h*5+Math.min(i,4)+.52,h*5+Math.min(i,4)+.94)}
      {@const center=(eggEdges[i]+end)/2}
      {@const x=mix(203+center,63+38*i,release)}
      <g transform="translate({x} {y+(i%2?-1:1)*2*release})">
        {#if release<1}<g transform="translate({-center} 0)" opacity={1-release}><use href="#{id}-peeled" clip-path="url(#{id}-slice{i})"/></g>{/if}
        {#if release>0}<g transform="rotate({-6*(i%3-1)*release}) scale({.18+.82*release} 1)" opacity={release}>{@render eggRound(i)}</g>{/if}
      </g>
    {/each}
  {/each}
  {#if p<.99}<g opacity={1-ease(p,.94,.99)}>{@render blade(203+mix(eggEdges[k%5+1],eggEdges[next%5+1],across),mix(eggRows[Math.floor(k/5)],eggRows[Math.floor(next/5)],across)-28+50*down,.51)}</g>{/if}
{/if}
