<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { chilli } from './TofuStirFryFood.svelte';
  import { cherry, cutFace } from './ChickenLiverWithChickpeasFood.svelte';
  import { pea, ids } from './ChilliPrawnLinguineFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const pods=[99,125,151];
  const tomatoes=Array.from({length:12},(_,i)=>({x:76+55*(i%4),y:94+29*Math.floor(i/4)}));
  const cols=[90,112,119,126,133,140,147,154,161,168,175,182,189,196,203,212];
  const rows=[85,118,147,153,176];
  const crossContact=[.23,.37,.49,.52];
  const xs=cols.slice(0,-1), ys=rows.slice(0,-1);
  const seeds=[[-32,-1],[-24,1],[-15,2],[-7,4],[3,5],[12,5],[21,4]];
</script>

{#snippet trimPods()}
  {@const t=2*part(p,.035,.94)}
  {@const n=Math.min(1,Math.floor(t))}
  {@const f=t-n}
  {@const advance=ease(f,.12,.58)}
  {@const retract=ease(f,.64,.82)}
  {@render board()}
  <defs>
    <g id="{id}-pod">{@render pea()}</g>
    <clipPath id="{id}-tipLeft"><rect x="-65" y="-17" width="25" height="34"/></clipPath>
    <clipPath id="{id}-body"><rect x="-40" y="-17" width="83" height="34"/></clipPath>
    <clipPath id="{id}-tipRight"><rect x="43" y="-17" width="20" height="34"/></clipPath>
  </defs>
  {#each pods as y,i (y)}
    {@const at=.24+i*.12}
    {@const left=ease(t,at,at+.18)}
    {@const right=ease(t-1,at,at+.18)}
    <g transform="translate(161 {y})">
      <g transform="translate({-21*left} {-3*left}) rotate({-17*left} -40 0)"><use href="#{id}-pod" clip-path="url(#{id}-tipLeft)"/></g>
      <use href="#{id}-pod" clip-path="url(#{id}-body)"/>
      <g transform="translate({18*right} {-2*right}) rotate({15*right} 43 -5)"><use href="#{id}-pod" clip-path="url(#{id}-tipRight)"/></g>
      <path d="M-40 -8v13" stroke="#bed389" stroke-width="2" opacity={left}/><path d="M43 -8.5v6.1" stroke="#bed389" stroke-width="2" opacity={right}/>
    </g>
  {/each}
  {#if p<.975}<g opacity={1-ease(p,.94,.975)}><ChefKnife transform="translate({n===0?mix(121,204,ease(f,.82,1)):204} {82+77*advance-77*retract}) rotate(-104) scale(.58) translate(48 22)"/></g>{/if}
{/snippet}

{#snippet chilliClips()}
  <clipPath id="{id}-upper"><path d="M-67 -40H56 V-7 Q26 7 4 3 Q-17 1 -42 -8 L-62 -14Z"/></clipPath>
  <clipPath id="{id}-lower"><path d="M-67 30H56 V-7 Q26 7 4 3 Q-17 1 -42 -8 L-62 -14Z"/></clipPath>
{/snippet}

{#snippet deseed()}
  {@const cut=ease(p,.09,.34)}
  {@const open=ease(p,.32,.44)}
  {@const scrape=ease(p,.53,.85)}
  {@const edge=mix(187,79,scrape)}
  {@render board()}
  <defs>{@render chilliClips()}</defs>
  {#each ids as side (side)}
    <g transform="translate(161 {120+side*10*open})" clip-path="url(#{id}-{side===-1?'upper':'lower'})">
      {@render chilli(false)}
      {#if open>0}<g opacity={open}>{@render chilli(true)}</g>{/if}
    </g>
  {/each}
  {#each seeds as seed,i (seed)}
    {@const start=161+seed[0]}
    {@const end=79+i%3*5}
    {@const x=Math.min(start,edge+i%3*5)}
    <ellipse cx={x} cy={mix(120+10*open+seed[1],110+i%4*3,(start-x)/(start-end))}
      rx="3.1" ry="2.2" fill="#ffedbd" stroke="#996d42" stroke-width="1" opacity={open}/>
  {/each}
  {#if p<.43}
    <g opacity={1-ease(p,.35,.43)}><ChefKnife transform="translate({112+94*cut} {84+26*ease(p,0,.09)+10*cut-26*ease(p,.34,.43)}) rotate(5) scale(-.69 .69) translate(48 22)"/></g>
  {:else if p<.98}
    {@const lift=1-ease(p,.43,.53)+ease(p,.86,.98)}
    <g opacity={1-lift}><ChefKnife transform="translate({edge} {135-24*scrape-37*lift}) rotate(-12) scale(.66) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet mince()}
  {@const lengthwise=2*part(p,.025,.27)}
  {@const across=(xs.length-1)*part(p,.32,.945)}
  {@const k=Math.min(xs.length-2,Math.floor(across))}
  {@const f=across-k}
  {@render board()}
  <defs>
    {@render chilliClips()}
    <g id="{id}-food">
      <g transform="translate(161 110)" clip-path="url(#{id}-upper)">{@render chilli(true)}</g>
      <g transform="translate(161 130)" clip-path="url(#{id}-lower)">{@render chilli(true)}</g>
      {#each [137,178] as x (x)}<g transform="translate({x} 149) rotate(72) scale(.72)">{@render garlic()}</g>{/each}
    </g>
  </defs>
  {#each ys as top,r (top)}
    {@const gap=(r>=2?3*ease(lengthwise,.50,.76):0)+(r===3?3*ease(lengthwise,1.50,1.76):0)}
    {#each xs as left,c (left)}
      {@const hit=Math.min(c,xs.length-2)+crossContact[r]}
      {@const freed=ease(across,hit,hit+.26)}
      {@const dx=(c===0?-39:(c-xs.length+2)*2.65+(r%2?2:-2))*freed}
      {@const dy=gap+freed*((r-1)*3+((5*c+3*r)%9-4)*1.6)}
      <clipPath id="{id}-mince{r}-{c}"><rect x={left} y={top} width={cols[c+1]-left} height={rows[r+1]-top}/></clipPath>
      <g transform="translate({dx} {dy}) rotate({((c*11+r*7)%45-22)*freed} {(left+cols[c+1])/2} {(top+rows[r+1])/2})"><use href="#{id}-food" clip-path="url(#{id}-mince{r}-{c})"/></g>
    {/each}
  {/each}
  {#if p<.30}
    {@const n=Math.min(1,Math.floor(lengthwise))}
    {@const time=lengthwise-n}
    {@const down=ease(time,.05,.50)-ease(time,.58,.82)}
    <g opacity={1-ease(p,.27,.30)}><ChefKnife transform="translate(124 {rows[n+2]-27*(1-down)+3*n}) rotate(-15) scale(1.13) translate(48 22)"/></g>
  {:else if p<.98}
    {@const down=ease(f,.08,.54)-ease(f,.59,.82)}
    {@const x=mix(cols[k+1],cols[Math.min(k+2,xs.length-1)],ease(f,.82,1))}
    <g opacity={ease(p,.30,.32)-ease(p,.945,.98)}><ChefKnife transform="translate({x} {98+65*down}) rotate(-104) scale(.70) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet halveTomatoes()}
  {@const t=tomatoes.length*part(p,.025,.95)}
  {@const k=Math.min(tomatoes.length-1,Math.floor(t))}
  {@const f=t-k}
  {@render board()}
  <defs>{#each ids as side (side)}<clipPath id="{id}-tomato{side}"><rect x={side===-1?-20:0} y="-18" width="20" height="36"/></clipPath>{/each}</defs>
  {#each tomatoes as v,i (v)}
    {@const open=ease(t-i,.5,.81)}
    <g transform="translate({v.x} {v.y}) scale(.79)">
      {#if open===0}{@render cherry()}{:else}
        {#each ids as side (side)}<g transform="translate({side*14*open} {side*1.6*open}) rotate({side*9*open})"><g clip-path="url(#{id}-tomato{side})">{@render cherry()}</g>{@render cutFace(open,side)}</g>{/each}
      {/if}
    </g>
  {/each}
  {#if p<.98}
    {@const next=tomatoes[Math.min(k+1,11)]}
    {@const move=ease(f,.80,1)}
    {@const cut=ease(f,.08,.50)-ease(f,.58,.80)}
    <g opacity={1-ease(p,.95,.98)}><ChefKnife transform="translate({mix(tomatoes[k].x,next.x,move)} {mix(tomatoes[k].y,next.y,move)-18+30*cut}) rotate(-104) scale(.57) translate(48 22)"/></g>
  {/if}
{/snippet}

{#if step===4}{@render trimPods()}
{:else if step===5}{@render deseed()}
{:else if step===6}{@render mince()}
{:else if step===7}{@render halveTomatoes()}{/if}
