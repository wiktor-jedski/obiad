<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import ChilliSlices from './LaksaKingPrawnNoodlesPrep.svelte';
  import { board, part, mix, ease, spoon } from './ZucchiniKitchen.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { root } from './NuttyChickenCurryFood.svelte';
  import { stalk } from './BeefRendangFood.svelte';
  import { chilli } from './TofuStirFryFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const aromatics = [
    { x: 103, y: 126, kind: 'ginger', cols: [-33,-22,-12,-2,8,18,33], rows: [-22,-10,-1,7,18] },
    { x: 183, y: 119, kind: 'garlic', cols: [-17,-8,0,8,17], rows: [-27,-14,-5,2,12] },
    { x: 238, y: 134, kind: 'garlic', cols: [-17,-8,0,8,17], rows: [-27,-14,-5,2,12] },
  ];
  const grassRows = [99,124,149];
  const coreX = 162;
  const bands = Array.from({length:18}, (_,i) => -77+i*9.15);
  const cuts = bands.length-2;
  const gridTime = (item:typeof aromatics[number]) => item.cols.length+item.rows.length-4;
  const start = [0,gridTime(aromatics[0]),gridTime(aromatics[0])+gridTime(aromatics[1])];
  const duration = start[2]+gridTime(aromatics[2]);
</script>

{#snippet blade(x:number,y:number,angle:number,k:number)}
  <ChefKnife transform="translate({x} {y}) rotate({angle}) scale({k}) translate(48 22)"/>
{/snippet}
{#snippet core()}<g transform="scale(.84 .72)">{@render stalk()}</g>{/snippet}

{#if step===1}
  {@const t=duration*part(p,.02,.79)}
  {@const scoop=ease(p,.80,.935)}
  {@const lift=ease(p,.935,.99)}
  {@const spoonX=47+89*scoop-28*lift}
  {@const spoonY=130-31*lift}
  {@const showSpoon=ease(p,.785,.82)}
  {@render board()}
  {#if showSpoon>0}
    <g transform="translate({spoonX} {spoonY}) scale(1.43)" opacity={showSpoon}>
      {@render spoon()}
      <text x="-16" y="-19" opacity={lift} font-size="9" font-weight="bold" text-anchor="middle" fill="#f6e9d0" stroke="none">1 tbsp</text>
    </g>
  {/if}
  {#each aromatics as item,j (item.x)}
    {@const time=t-start[j]}
    {@const vertical=item.cols.length-2}
    <g transform="translate({item.x} {item.y})">
      <defs>
        <g id="{id}-bulb{j}">{#if item.kind==='ginger'}{@render root()}{:else}{@render garlic()}{/if}</g>
        <mask id="{id}-flesh{j}" style="mask-type: alpha"><use href="#{id}-bulb{j}"/></mask>
      </defs>
      {#each item.cols.slice(1) as right,c (right)}
        {@const left=item.cols[c]}
        {@const apart=ease(time,Math.min(c,vertical-1)+.52,Math.min(c,vertical-1)+.83)}
        {@const dx=(c===vertical?3:-(vertical-c)*2.8)*apart}
        {#each item.rows.slice(1) as bottom,r (bottom)}
          {@const top=item.rows[r]}
          {@const freed=ease(time,vertical+Math.min(r,2)+.55,vertical+Math.min(r,2)+.86)}
          <clipPath id="{id}-chip{j}-{c}-{r}"><rect x={left} y={top} width={right-left} height={bottom-top}/></clipPath>
          {@const sx=dx+(j?(c*5+r*3)%9-4:(r%2-.5)*1.5)*freed}
          {@const sy=((r===3?3:-(3-r)*3)+(j?(c*3+r*5)%7-3:0))*freed}
          {@const cx=(left+right)/2}
          {@const cy=(top+bottom)/2}
          {@const onSpoon=j===0?ease(scoop,(item.x+cx+sx-57)/89,(item.x+cx+sx-45)/89):0}
          <g transform="translate({mix(sx,spoonX-item.x-cx*.71,onSpoon)} {mix(sy,spoonY-item.y-cy*.74-2,onSpoon)}) rotate({j?((c*23+r*17)%74-37)*freed:0} {cx} {cy})" clip-path="url(#{id}-chip{j}-{c}-{r})">
            <use href="#{id}-bulb{j}"/>
            <g mask="url(#{id}-flesh{j})" stroke={j?'#ad9468':'#ae844b'} stroke-width="1" fill="none">
              <path d="M{right-.5} {top}V{bottom}" opacity={apart}/><path d="M{left} {bottom-.5}H{right}" opacity={freed}/>
            </g>
          </g>
        {/each}
      {/each}
    </g>
    {#if time>=0 && time<gridTime(item)}
      {@const n=Math.floor(time)}
      {@const f=time-n}
      {@const across=n>=vertical}
      {@const hit=ease(f,.04,across?.55:.52)-ease(f,.63,.88)}
      {@const next=ease(f,.83,1)}
      {#if across}
        {@const y=item.y+mix(item.rows[n-vertical+1],item.rows[Math.min(n-vertical+2,3)],next)}
        {@render blade(item.x-(j?23:47),y-23+23*hit,-16,j?.77:1.04)}
      {:else}
        {@const x=item.x+mix(item.cols[n+1],item.cols[Math.min(n+2,vertical)],next)}
        {@render blade(x,item.y-32+46*hit,-104,.62)}
      {/if}
    {/if}
  {/each}
{:else if step===2}
  {@const run=3*part(p,.025,.97)}
  {@render board()}
  {#each grassRows as row,i (row)}
    {@const f=part(run-i)}
    {@const grip=ease(f,0,.13)-ease(f,.80,.97)}
    {@const pull=ease(f,.13,.54)}
    {@const place=ease(f,.54,.81)}
    {@const dx=-19*place}
    {@const dy=(39+i*17-row)*place}
    {@const endX=88-23*pull+23*place}
    {@const endY=-8-28*pull+28*place}
    <g transform="translate({coreX} {row})">{@render core()}
      <g transform="translate({dx} {dy})">
        <path d="M-76 -1 Q-78 -9 -61 -10 Q-26 -8 {endX-29} {endY-3} L{endX} {endY-2} Q{endX-24} {endY+9} -17 {-1-12*pull+12*place} Q-55 11 -73 6Z" fill="#a8b96d" stroke="#708247" stroke-width="1.7"/>
        <path d="M-71 1 Q-39 -3 {endX-7} {endY-.4} M-58 5 Q-40 1 -28 0" fill="none" stroke="#d7d99a" stroke-width="1.6"/>
      </g>
      {#if f>0 && f<1}<g transform="translate({dx+endX+6*(1-grip)} {dy+endY-22*(1-grip)}) rotate(-14) scale(.57)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>{/if}
    </g>
  {/each}
{:else if step===3}
  {@const t=cuts*part(p,.025,.79)}
  {@const n=Math.min(cuts-1,Math.floor(t))}
  {@const f=t-n}
  {@const cross=3*part(p,.80,.97)}
  {@render board()}
  <defs><g id="{id}-core">{@render core()}</g></defs>
  {#each grassRows as row,j (row)}
    {@const hit=.05+.56*(row+6-78)/82}
    {@const count=Math.min(cuts,Math.floor(t+1-hit))}
    <g transform="translate({coreX} {row})">
      {#if count<cuts}
        <clipPath id="{id}-rest{j}"><rect x={bands[count]} y="-12" width={bands.at(-1)!-bands[count]} height="24"/></clipPath>
        <use href="#{id}-core" clip-path="url(#{id}-rest{j})"/>
      {/if}
      {#each bands.slice(1) as right,i (right)}
        {#if i<count || count===cuts}
          {@const free=ease(t,Math.min(i,cuts-1)+hit,Math.min(i,cuts-1)+hit+.23)}
          {@const x=(bands[i]+right)/2+(i===cuts?2:-(cuts-i)*1.65)*free}
          {@const contact=j+.12+.58*(coreX+x-53)/196}
          {@const minced=ease(cross,contact,contact+.18)}
          <g transform="translate({x} {(i%2-.5)*1.4*free})">
            {#each [-1,1] as side (side)}
              <clipPath id="{id}-bit{j}-{i}-{side}"><rect x="-4.575" y={side<0?-10:0} width="9.15" height="10"/></clipPath>
              <g transform="translate({side*((i+j)%3-1)*1.7*minced} {side*(2.3+(i*3+j)%4)*minced}) rotate({side*((19*i+7*j)%47-23)*minced})" clip-path="url(#{id}-bit{j}-{i}-{side})">
                <g transform="translate({-(bands[i]+right)/2} 0)" opacity={1-free}><use href="#{id}-core"/></g>
                <g opacity={free}>
                  <ellipse rx={3.85-i*.055} ry={5.5-i*.16} fill="#efe2a0" stroke="#667647" stroke-width="1.4"/>
                  <ellipse rx="1.7" ry={3.1-i*.09} fill="none" stroke="#9eaa67" stroke-width="1.1"/>
                  <path d="M{-3.6+i*.055} {side*.6}h{7.2-i*.11}" fill="none" stroke="#6c764a" stroke-width="1.15" opacity={minced}/>
                </g>
              </g>
            {/each}
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if p<=.80}
    {@const down=part(f,.05,.61)-ease(f,.65,.84)}
    <g opacity={1-ease(p,.79,.80)}>{@render blade(coreX+mix(bands[n+1],bands[Math.min(cuts,n+2)],ease(f,.84,1)),78+82*down,-105,.55)}</g>
  {:else if p<.99}
    {@const r=Math.min(2,Math.floor(cross))}
    {@const beat=cross-r}
    {@const press=ease(beat,0,.12)-ease(beat,.73,.96)}
    <!-- Sweep the shared edge along the cut discs, splitting them into fine half-rings. -->
    {@const x=mix(53,249,part(beat,.12,.70))}
    {@const y=grassRows[r]-15*(1-press)}
    <g opacity={ease(p,.80,.81)-ease(p,.97,.99)}>{@render blade(x,y,-128,.58)}</g>
  {/if}
{:else if step===4}
  {@const aside=ease(p,.41,.53)}
  {@const forward=ease(p,.50,.61)}
  <g transform="translate({mix(135,81,aside)} {mix(132,61,aside)}) scale({mix(.86,.47,aside)}) translate(-160 -122)">
    <ChilliSlices step={1} progress={part(p,.01,.405)}/>
  </g>
  <g transform="translate({mix(236,170,forward)} {mix(64,135,forward)}) scale({mix(.47,.86,forward)}) translate(-160 -122)">
    {#if p<.61}{@render board()}<g transform="translate(181 122) scale(1.40 1.57)">{@render chilli(false)}</g>
    {:else}<ChilliSlices step={1} progress={part(p,.61,.985)}/>{/if}
  </g>
{/if}
