<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Bell from './RiceWithMincedMeatAndBroccoliPrep.svelte';
  import Chilli from './ChiliConCarnePrep.svelte';
  import Garlic from './PaellaPrep.svelte';
  import Peel from './BakedChickenDrumsticksWithPotatoesVegetables.svelte';
  import { sprig } from './ChickenCouscousFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { potato } from './PierogiFood.svelte';
  import { piece } from './BelgianStoempFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const stems=[-9,-3,3,9], ends=[-46,-34,-22,-10,2,14,26,38,47];
  const xs=[-38,-12,12,38],ys=[-25,0,25];
</script>

{#snippet stalks(t:number)}
  {@const trim=ease(t,.06,.22)}
  {@const reserve=ease(t,.23,.40)}
  {@const cuts=7*part(t,.41,.96)}
  {@const n=Math.min(6,Math.floor(cuts))}
  {@const f=cuts-n}
  {@render board()}
  <g transform="translate(247 84) scale(.43 .70)">{@render plate()}</g>
  <g transform="translate(137 123)">
    {#each stems as sy,j (sy)}
      <g transform="translate(0 {sy})">
        <defs><path id="{id}-stem{j}" d="M-44 0 Q-10 {-1-j*.3} 45 -.8 L45 2 Q-4 {2+j*.2} -44 2.7Z" fill={j%2?'#91ac64':'#799858'} stroke="#5d804a" stroke-width="1"/></defs>
        {#each ends.slice(1) as end,k (end)}
          {@const contact=Math.min(6,k)+.12+.48*(sy+16)/32}
          {@const split=ease(cuts,contact,contact+.22)}
          <clipPath id="{id}-stem{j}p{k}"><rect x={ends[k]} y="-6" width={end-ends[k]} height="12"/></clipPath>
          <g transform="translate({(k-7)*2.5*split} {((j-1.5)*1.6+(k%2)*2)*split})"><use href="#{id}-stem{j}" clip-path="url(#{id}-stem{j}p{k})"/></g>
        {/each}
        <g transform="translate({mix(62,107+8*(j%2),reserve)} {mix(-2,-39-sy+3*j,reserve)-13*Math.sin(Math.PI*reserve)}) rotate({(j-1.5)*9+14*reserve}) scale(.67)">{@render sprig()}</g>
      </g>
    {/each}
    {#if t<.24}<ChefKnife transform="translate(44 {-26+42*trim-22*ease(t,.22,.24)}) rotate(-104) scale(.54) translate(48 22)"/>{/if}
    {#if t>=.41 && t<.99}<g opacity={ease(t,.41,.43)-ease(t,.96,.99)}><ChefKnife transform="translate({mix(ends[n+1],ends[Math.min(7,n+2)],ease(f,.8,1))} {-16+32*(part(f,.12,.60)-ease(f,.66,.82))}) rotate(-104) scale(.54) translate(48 22)"/></g>{/if}
  </g>
{/snippet}

{#snippet potatoes()}
  {@const t=6*part(p,.40,.96)}
  {@const n=Math.min(5,Math.floor(t))}
  {@const f=t-n}
  <!-- Keep the peeling scene mounted so its skin masks survive the loop rewind. -->
  <g display={p<.40 ? undefined : 'none'}><Peel step={9} progress={.445*part(p,0,.40)}/></g>
  {#if p>=.40}
    {@render board()}
    {#each [88,217] as x,h (x)}
      {@const s=h?1.23:.91}
      {@const local=t-3*h}
      <g transform="translate({x} 117) scale({s})">
        <g opacity={1-ease(p,.40,.47)}>{#each [0,1,2,3] as j (j)}<path d="M{19+3*j} {28+3*j}q-6 7 -12 2t-12 1q-3 5 -9 3" fill="none" stroke="#a9784c" stroke-width="3.4"/>{/each}</g>
        <defs><g id="{id}-root{h}">{@render potato()}</g></defs>
        {#each ys.slice(1) as bottom,row (bottom)}
          {#each xs.slice(1) as right,col (right)}
            {@const mid=(xs[col]+right)/2}
            {@const across=.09+.51*(38-mid)/76}
            {@const opened=ease(local,across,across+.15)}
            {@const hit=1+Math.min(col,1)+.09+.51*(row?.73:.28)}
            {@const out=ease(local,hit,hit+.26)}
            {@const dy=(row?1:-1)*3*opened}
            <clipPath id="{id}-cube{h}{row}{col}"><rect x={xs[col]} y={ys[row]} width={right-xs[col]} height={bottom-ys[row]}/></clipPath>
            <g transform="translate({(col-1)*6*out} {dy+(row?4:-4)*out})">
              {#if out<1}<g clip-path="url(#{id}-cube{h}{row}{col})" opacity={1-out}><use href="#{id}-root{h}"/></g>{/if}
              {#if out>0}<g transform="translate({mid} {(ys[row]+bottom)/2}) scale(.89)" opacity={out}>{@render piece(col)}</g>{/if}
            </g>
          {/each}
        {/each}
        {#if h===Math.floor(n/3) && p<.98}
          {@const pass=n%3}
          {@const draw=part(f,.09,.60)}
          <g opacity={ease(f,0,.08)-ease(f,.71,.99)}><ChefKnife transform="translate({pass?xs[pass]:38-76*draw} {pass?-28+56*draw:-12*(1-ease(f,0,.09))-14*ease(f,.68,.99)}) rotate({pass?-106:-7}) scale(.53) translate(48 22)"/></g>
        {/if}
      </g>
    {/each}
  {/if}
{/snippet}

{#if step===2 || step===5}
  {@const change=ease(p,.46,.54)}
  <g transform="translate({mix(105,56,change)} 123) scale({mix(.75,.40,change)}) translate(-160 -117)">
    {#if step===2}<Bell step={3} progress={part(p,.01,.46)}/>{:else}<Chilli step={5} progress={part(p,.01,.46)}/>{/if}
  </g>
  <g transform="translate({mix(262,214,change)} 123) scale({mix(.40,.75,change)}) translate(-160 -117)">
    {#if step===2}<Chilli step={4} progress={.662*part(p,.54,.97)}/>{:else}{@render stalks(part(p,.54,.97))}{/if}
  </g>
{:else if step===6}
  {@const reserve=ease(p,.04,.30)}
  <Garlic step={6} progress={part(p,.31,.98)}/>
  <g transform="translate(264 78) scale(.37 .59)">{@render plate()}</g>
  <g transform="translate({mix(231,264,reserve)} {mix(132,75,reserve)-18*Math.sin(Math.PI*reserve)}) rotate({-40+27*reserve}) scale(.68)">{@render whole('garlic')}</g>
{:else if step===9}{@render potatoes()}{/if}
