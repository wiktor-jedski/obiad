<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import ChilliPrep from './ChiliConCarnePrep.svelte';
  import OnionPrep from './RadishPiePrep.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { half } from './SesameCucumberSaladFood.svelte';
  import { onion as springOnion } from './MangoChowFood.svelte';
  import { chili } from './LambBiryaniFood.svelte';
  import { mantle } from './PortugueseFishStewCaldeiradaDePeixeFood.svelte';
  import { cucumberDie, garnish, pieces, strip } from './SaltPepperSquidFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cols=Array.from({length:11},(_,i)=>i), rows=[0,1,2], ys=[-11,-3.3,3.8,11];
  const garnishPieces=Array.from({length:12},(_,i)=>i);
  const cx=(i:number)=>-42+84*i/11;
  const sheetEdge=(i:number)=>-52+i*110/6;
</script>

{#snippet sauceChop()}
  {@const wide=1-ease(p,0,.07)+ease(p,.91,.995)}
  {@const station=ease(p,.50,.58)}
  {@const camera=mix(160+292*station,306,wide)}
  <g transform="translate(160 {mix(124,113,wide)}) scale({mix(1,.53,wide)}) translate({-camera} -122)">
    <ChilliPrep step={5} progress={part(p,.07,.50)}/>
    <g transform="translate(292 0)" class="sauce-onion" style:--knife-opacity={ease(p,.52,.57)-ease(p,.88,.92)}><OnionPrep step={10} progress={.42*part(p,.58,.91)}/></g>
  </g>
{/snippet}
{#snippet cucumber()}
  {@const along=2*part(p,.04,.32)}
  {@const cross=10*part(p,.35,.93)}
  <defs><g id="{id}-cucumber">{@render half()}</g></defs>
  <g transform="translate(163 121) scale(1.63 1.64)">
    {#each rows as row (row)}
      {@const seam=(row===0?-3*ease(along,.78,.99):row===2?3*ease(along,1.78,1.99):0)}
      {@const hit=.12+.48*(ys[row+1]+seam+18)/36}
      {#each cols as col (col)}
        {@const at=Math.min(col,9)+hit}
        {@const apart=ease(cross,at,at+.19)}
        {@const left=cx(col)}
        {@const right=cx(col+1)}
        <clipPath id="{id}-veg-{row}-{col}"><rect x={left} y={ys[row]} width={right-left+.008} height={ys[row+1]-ys[row]+.008}/></clipPath>
        <g transform="translate({(col===10?2.5:(col-9)*2.1)*apart} {seam+(row-1)*1.6*apart})">
          {#if apart<1}<g clip-path="url(#{id}-veg-{row}-{col})" opacity={1-apart}><use href="#{id}-cucumber"/></g>{/if}
          {#if apart>0 && !(row===0 && (col===0||col===10))}<g opacity={apart} transform="translate({(left+right)/2} {(ys[row]+ys[row+1])/2}) rotate({(row%2?7:-7)*apart}) scale(.92 .81)">{@render cucumberDie(row+col)}</g>{/if}
        </g>
      {/each}
    {/each}
    {#if p<.34}
      {@const k=Math.min(1,Math.floor(along))}
      {@const f=along-k}
      {@const draw=part(f,.10,.78)}
      {@const back=ease(f,.80,1)}
      {@const y=ys[k+1]}
      {#if draw>0}<path d="M{mix(41,-41,draw)} {y}H39" fill="none" opacity={1-back} stroke="#9ab473" stroke-width=".7"/>{/if}
      <g opacity={1-ease(p,.32,.34)}><ChefKnife transform="translate({43-87*(draw-back)} {y-16*(1-ease(f,0,.10))-16*Math.sin(Math.PI*back)}) rotate(-20) scale(.43) translate(48 22)"/></g>
    {:else if p<.985}
      {@const k=Math.min(9,Math.floor(cross))}
      {@const f=cross-k}
      {@const down=part(f,.12,.60)-ease(f,.63,.88)}
      <g opacity={ease(p,.34,.35)-ease(p,.94,.985)}><ChefKnife transform="translate({mix(cx(k+1),cx(Math.min(k+2,10)),ease(f,.83,1))} {-18+36*down}) rotate(-103) scale(.43) translate(48 22)"/></g>
    {/if}
  </g>
{/snippet}
{#snippet garnishCut()}
  {@const work=11*part(p,.04,.94)}
  {@const n=Math.min(10,Math.floor(work))}
  {@const f=work-n}
  <defs>
    <g id="{id}-spring">{@render springOnion()}</g>
    <g id="{id}-green" transform="translate(-2 0) scale(1.76 1.16)">{@render chili(0)}</g>
  </defs>
  <g transform="translate(166 121) scale(1.35 1.2)">
    {#each [-13,17] as y,row (y)}
      {@const hit=row?.54:.33}
      {@const done=Math.min(11,Math.floor(work+1-hit))}
      <g transform="translate(0 {y})">
        {#if done<11}
          <clipPath id="{id}-remaining-{row}"><rect x={-55+done*9.3} y="-17" width={112-done*9.3} height="38"/></clipPath>
          <g clip-path="url(#{id}-remaining-{row})"><use href="#{id}-{row?'green':'spring'}"/></g>
        {/if}
        {#each garnishPieces as i (i)}
          {#if i<done || done===11}
            {@const move=ease(work,Math.min(10,i)+hit,Math.min(10,i)+hit+.23)}
            {@const dx=(i===11?3:(i-10)*2.5)*move}
            {@const x=-50+i*9.3+dx}
            {#if move<1}
              <clipPath id="{id}-slice-{row}-{i}"><rect x={-55+i*9.3} y="-18" width="9.3" height="38"/></clipPath>
              <g transform="translate({dx} 0)" opacity={1-move}><g clip-path="url(#{id}-slice-{row}-{i})"><use href="#{id}-{row?'green':'spring'}"/></g></g>
            {/if}
            <g transform="translate({x} {(row?4:1)*Math.sin(i*.32)+(i%2?1:-1)*2*move}) rotate({(-18+(i%3)*13)*move}) scale({row?(i===11?.39:.70):.77})" opacity={move}>{@render garnish(i,!row)}</g>
          {/if}
        {/each}
      </g>
    {/each}
    {#if p<.985}
      {@const depth=part(f,.12,.60)-ease(f,.67,.91)}
      <g opacity={1-ease(p,.94,.985)}><ChefKnife transform="translate({-55+9.3*(n+1+ease(f,.82,1)*(n<10?1:0))} {-34+65*depth}) rotate(-103) scale(.55) translate(48 22)"/></g>
    {/if}
  </g>
{/snippet}
{#snippet squidCut()}
  {@const draw=ease(p,.035,.165)}
  {@const open=ease(p,.165,.29)}
  {@const cuts=5*part(p,.32,.935)}
  {@const n=Math.min(4,Math.floor(cuts))}
  {@const f=cuts-n}
  {@const h=17+12*open}
  <g transform="translate(163 123) scale(1.26 1.03)">
    <defs><g id="{id}-flesh">
      {#if open<1}<g opacity={1-open}>{@render mantle(0)}</g>{/if}
      {#if open>0}<g opacity={open}>
        <path d="M-48 {-h+4} Q-25 {-h-3} 2 {-h+.7} Q30 {-h+.2} 51 {-h+8} Q57 {-h+14} 56 -2 Q59 8 52 {h-6} Q33 {h+2} 1 {h-.6} Q-31 {h+1} -49 {h-1} Q-51 8 -49 -2Z" fill="#f2e7e2" stroke="#ac9294" stroke-width="1.5"/>
        <path d="M-43 {-h+8} Q-15 {-h+1} 12 {-h+5} M-30 {h-6}Q2 {h-3} 28 {h-8}" fill="none" stroke="#d7bfc1" stroke-width="1.9"/>
      </g>{/if}
    </g></defs>
    {#each pieces as i (i)}
      {@const c=Math.min(i,4)}
      {@const rel=ease(cuts,c+.60,c+.84)}
      {@const x=sheetEdge(i)}
      {@const mid=(sheetEdge(i+1)+x)/2}
      {@const slide=(i===5?5:(i-4.5)*6.5)*rel}
      <clipPath id="{id}-squid-{i}"><rect {x} y="-36" width={sheetEdge(i+1)-x+.008} height="74"/></clipPath>
      <g transform="translate({slide} {(i%2?3:-3)*rel})">
        {#if rel<1}<g opacity={1-rel} clip-path="url(#{id}-squid-{i})"><use href="#{id}-flesh"/></g>{/if}
        {#if rel>0}<g opacity={rel} transform="translate({mid} 0) rotate({-90+((i%3)-1)*5*rel}) scale({i===5?.87:1.04} 1.12)">{@render strip(i)}</g>{/if}
      </g>
    {/each}
    {#if p<.3}
      <path d="M-46 0H{mix(-46,53,draw)}" opacity={1-open} stroke="#b69b9c" stroke-width="1.5"/>
      <g opacity={1-open}><ChefKnife transform="translate({mix(-46,53,draw)} {-15*(1-ease(p,0,.035))}) scale(-.51 .51) translate(48 22)"/></g>
    {:else if p<.983}
      {@const depth=part(f,.08,.60)-ease(f,.64,.92)}
      <g opacity={ease(p,.30,.32)-ease(p,.94,.983)}><ChefKnife transform="translate({mix(sheetEdge(n+1),sheetEdge(Math.min(5,n+2)),ease(f,.81,1))} {-36+68*depth}) rotate(-103) scale(.61) translate(48 22)"/></g>
    {/if}
  </g>
{/snippet}

{#if step===1}{@render sauceChop()}{:else}
  {@render board()}
  {#if step===2}{@render cucumber()}{:else if step===4}{@render garnishCut()}{:else if step===8}{@render squidCut()}{/if}
{/if}
<style>.sauce-onion :global(g[stroke='#342d27']) { opacity: var(--knife-opacity); }</style>
