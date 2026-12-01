<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease, onionDie } from './ZucchiniKitchen.svelte';
  import { half } from './SesameCucumberSaladFood.svelte';
  import { peeledOnion } from './OnionPrep.svelte';
  import { lime,limeHalf } from './ThaiSteamedFishFood.svelte';
  import { cucumber,moon } from './BeefBanhMiBowlsWithSrirachaMayoCarrotPickledCucumberFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cucCuts=Array.from({length:11},(_,i)=>-41+i*8.2);
  const halves=[-1,1];
  const limeCuts=[[.04,.23],[.41,.57],[.69,.85]];
  const xs=[-39,-30,-20,-10,0,10,20,30,39];
  const ys=[-40,-22,-9,4,16,36];
</script>
{#snippet blade(x:number,y:number,angle=-101,size=.60)}<ChefKnife transform="translate({x} {y}) rotate({angle}) scale({size}) translate(48 22)"/>{/snippet}
{@render board()}
{#if step===8}
  {@const split=ease(p,.23,.39)}
  <defs>
    <g id="{id}-fruit" transform="scale(1.36 .83)">{@render lime(1)}</g>
    <g id="{id}-face" transform="scale(1.50 1.19)">{@render limeHalf(true)}</g>
    {#each halves as side (side)}<clipPath id="{id}-lime{side}"><rect x="-40" y={side<0?-32:0} width="80" height="32"/></clipPath>{/each}
  </defs>
  {#each halves as side,h (side)}
    {@const apart=ease(p,limeCuts[h+1][1],limeCuts[h+1][1]+.12)}
    <g transform="translate({160+side*49*split} {119+side*3*split})">
      {#if split<1}<g transform="scale(1 {1-split})"><use href="#{id}-fruit" clip-path="url(#{id}-lime{side})"/></g>{/if}
      {#if split>0}<g transform="scale(1 {split})">
        {#each halves as quarter (quarter)}
          <g transform="translate({quarter*4*apart} {quarter*12*apart}) rotate({quarter*8*apart})">
            <use href="#{id}-face" clip-path="url(#{id}-lime{quarter})"/>
            {#if quarter<0 && apart>0}<path d="M-31 0A31 16 0 0 1 31 0A31 21 0 0 0 -31 0Z" fill="#aab85e" stroke="#57723c" stroke-width="1.2" opacity={apart}/>{/if}
          </g>
        {/each}
      </g>{/if}
    </g>
  {/each}
  {#each limeCuts as interval,n (interval)}
    {#if p>=interval[0]-.04 && p<interval[1]+.07}
      {@const cut=part(p,interval[0],interval[1])}
      {@const lift=1-ease(p,interval[0]-.04,interval[0])+ease(p,interval[1],interval[1]+.07)}
      <g opacity={1-ease(p,interval[1],interval[1]+.07)}>{@render blade(160+(n===0?0:n===1?-49:49)-33+66*cut,119+(n===0?0:n===1?-3:3)-19*lift,178,.50)}</g>
    {/if}
  {/each}
{:else if step===9}
  {@const trim=2*part(p,.015,.22)}
  {@const tk=Math.min(1,Math.floor(trim))}
  {@const beat=trim-tk}
  {@const sweep=ease(p,.246,.365)}
  {@const spread=ease(p,.366,.46)}
  {@const cuts=9*part(p,.47,.95)}
  {@const k=Math.min(8,Math.floor(cuts))}
  {@const f=cuts-k}
  <defs>
    <g id="{id}-cuc">{@render cucumber()}</g>
    <g id="{id}-split">{@render half()}</g>
    {#each halves as side (side)}<clipPath id="{id}-tip{side}"><rect x={side===-1?-53:41} y="-17" width="12" height="34"/></clipPath>
      <clipPath id="{id}-side{side}"><rect x="-41" y={side===-1?-17:0} width="82" height="17"/></clipPath>{/each}
  </defs>
  <g transform="translate(164 123) scale(1.73 1.18)">
    {#each halves as side,i (side)}
      {@const off=ease(trim,i+.54,i+.83)}
      <g transform="translate({side*(5*off+13*spread)} {off*(i?-6:6)}) rotate({side*18*off} {side*41} 0)" opacity={1-spread}><use href="#{id}-cuc" clip-path="url(#{id}-tip{side})"/></g>
    {/each}
    {#each halves as side,i (side)}
      {@const hit=i?.65:.30}
      {@const done=Math.min(9,Math.floor(cuts+1-hit))}
      {@const edge=cucCuts[done]}
      <g transform="translate(0 {side*19*spread})">
        {#if spread<1}<use href="#{id}-cuc" clip-path="url(#{id}-side{side})" opacity={1-spread}/>{/if}
        {#if spread>0 && done<9}
          <clipPath id="{id}-rest{i}"><rect x={edge} y="-15" width={42-edge} height="30"/></clipPath>
          <use href="#{id}-split" clip-path="url(#{id}-rest{i})" opacity={spread}/>
        {/if}
        {#each cucCuts.slice(1) as right,j (right)}
          {#if j<done || done===9}
            {@const at=Math.min(j,8)+hit}
            {@const turn=ease(cuts,at,at+.18)}
            {@const slide=j===9?2.5*turn:-2.5*Math.max(0,k+ease(f,hit,hit+.18)-j)}
            {@const mid=(right+cucCuts[j])/2}
            <clipPath id="{id}-bit{i}-{j}"><rect x={cucCuts[j]} y="-14" width={right-cucCuts[j]} height="28"/></clipPath>
            <g transform="translate({slide} 0)">
              {#if turn<1}<use href="#{id}-split" clip-path="url(#{id}-bit{i}-{j})" opacity={1-turn}/>{/if}
              <g transform="translate({mid} {(j%2?1:-1)*turn}) rotate({-69*turn}) scale(.75 .44)" opacity={turn}>{@render moon()}</g>
            </g>
          {/if}
        {/each}
      </g>
    {/each}
    {#if sweep>0 && spread<1}<path d="M41 0H{41-82*sweep}" fill="none" stroke="#c6d6a5" stroke-width="1.3" opacity={1-spread}/>{/if}
  </g>
  {#if p<.232}
    {@const cutX=mix(tk===0?-41:41,41,ease(beat,.82,1))}
    {@render blade(164+1.73*cutX,90+52*(ease(beat,.04,.54)-ease(beat,.62,.82)))}
  {:else if p<.445}<g opacity={1-ease(p,.37,.445)}>{@render blade(164+1.73*(41-82*sweep),123-19*(1-ease(p,.232,.246))-21*ease(p,.37,.44),-14,.77)}</g>
  {:else if p>.46 && p<.99}
    {@const x=mix(cucCuts[k+1],cucCuts[Math.min(9,k+2)],ease(f,.81,1))}
    {@const y=f<.70?mix(84,162,part(f,.08,.70)):mix(162,84,ease(f,.70,.84))}
    <g opacity={ease(p,.46,.47)-ease(p,.95,.99)}>{@render blade(164+1.73*x,y)}</g>
  {/if}
{:else if step===10}
  {@const split=ease(p,.13,.245)}
  {@const strip=2*part(p,.23,.47)}
  {@const slits=4*part(p,.48,.635)}
  {@const cuts=6*part(p,.65,.955)}
  {@const k=Math.min(5,Math.floor(cuts))}
  {@const f=cuts-k}
  <defs>
    <g id="{id}-onion" transform="translate(-148 -115)">{@render peeledOnion()}</g>
    <g id="{id}-skin"><use href="#{id}-onion" style="filter:sepia(.9) saturate(2.4) brightness(.70)"/><path d="M-23 -13 Q-33 2 -26 15 M11 -20 Q24 -3 20 17" fill="none" stroke="#d7a26e" stroke-width="2.4"/></g>
  </defs>
  {#each halves as side,h (side)}
    {@const peel=ease(strip,h+.12,h+.82)}
    <clipPath id="{id}-hemi{h}"><rect x={h===0?-45:0} y="-44" width="45" height="88"/></clipPath>
    <g transform="translate({159+side*23*split} 124)">
      {#each xs.slice(1) as right,c (right)}
        {#if h===0?c<4:c>=4}
          {@const mid=(right+xs[c])/2}
          {#each ys.slice(1) as lower,r (lower)}
            {@const at=h*3+Math.min(c%4,2)+.08+.61*(lower+42)/81}
            {@const free=ease(cuts,at,at+.14)}
            {@const slitAt=Math.min(r,3)+.04+.60*(230-(159+side*23+mid))/142}
            {@const gap=(r-2)*1.6*ease(slits,slitAt,slitAt+.15)}
            {@const middle=(lower+ys[r])/2}
            <clipPath id="{id}-die{h}-{c}-{r}"><rect x={xs[c]} y={ys[r]} width={right-xs[c]} height={lower-ys[r]} /></clipPath>
            <g transform="translate({(c-3.5)*3*free} {gap+(r-2)*2.1*free})">
              {#if free<1}<use href="#{id}-onion" clip-path="url(#{id}-die{h}-{c}-{r})" opacity={1-free}/>{/if}
              {#if free>0 && (mid/39)**2+((middle-1)/36)**2<1.02}<g transform="translate({mid} {middle}) rotate({((c+r)%3-1)*11}) scale(1.18)" opacity={free}>{@render onionDie()}</g>{/if}
            </g>
          {/each}
        {/if}
      {/each}
      {#if peel<1}<g transform="translate({side*32*peel} {-24*peel}) rotate({side*26*peel}) scale(1 {1-.56*peel})" opacity={1-ease(peel,.76,1)}><use href="#{id}-skin" clip-path="url(#{id}-hemi{h})"/></g>{/if}
    </g>
  {/each}
  {#if p<.226}<g opacity={1-ease(p,.155,.226)}>{@render blade(159,84+73*(ease(p,.02,.13)-ease(p,.15,.23)))}</g>
  {:else if p<.475}
    {@const h=Math.min(1,Math.floor(strip))}
    {@const peel=ease(strip,h+.12,h+.82)}
    <g opacity={ease(p,.226,.24)-ease(p,.455,.475)}>{@render blade(159+halves[h]*(30+35*peel),123-27*peel,-33,.53)}</g>
  {:else if p<.642}
    {@const row=Math.min(3,Math.floor(slits))}
    {@const b=slits-row}
    <g opacity={1-ease(p,.634,.642)}>{@render blade(mix(230,88,ease(b,.04,.64)-ease(b,.78,1)),124+ys[row+1]-15*Math.sin(Math.PI*part(b,.68,1)),-12,.67)}</g>
  {:else if p<.99}
    {@const coord=(n:number)=>159+(n<3?-23:23)+xs[n+(n<3?1:2)]}
    {@const y=f<=.69?mix(82,163,part(f,.08,.69)):mix(163,82,ease(f,.69,.86))}
    <g opacity={ease(p,.642,.65)-ease(p,.956,.99)}>{@render blade(mix(coord(k),coord(Math.min(k+1,5)),ease(f,.86,1)),y)}</g>
  {/if}
{/if}
