<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import BalloonWhisk from './BalloonWhisk.svelte';
  import RiceNoodlePrep from './RiceNoodlePrep.svelte';
  import { centers, edges, chickenStrip, definitions } from './GyrosWithPastaAndVegetablesFood.svelte';
  import { board, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { bowl } from './KitchenWok.svelte';
  import { gaiLan } from './PadSeeEwFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  // Premeasured portions: the first three ramekins each hold three times the last three.
  const measures=['#392625','#704126','#94c4ce','#85533a','#e0e0b7','#fff2d7'];
  const cuts=[22,47,73,105,132];
  const rows=[101,140];
  const sliceEnds=[176,192,204,212];
  const sliceStarts=[104,98,97,102];
  const sliceOffsets=[-44,-72,-40,-76,0];
  const sections=[0,1,2,3,4,5];
</script>

{#snippet sauce()}
  {@const loads=part(p,.025,.66)*6}
  {@const added=Math.floor(loads)+ease(loads%1,.49,.79)}
  {@const stir=part(p,.69,.955)}
  {@const active=ease(p,.64,.73)-ease(p,.925,.99)}
  {@const dissolve=ease(stir,.02,.88)}
  <g transform="translate(155 126) scale(2.15 1.94)">
    {@render bowl('#4e3025',(3*Math.min(3,added)+Math.max(0,added-3))/12)}
    {#each measures as color,i (i)}
      {@const wet=ease(loads-i,.49,.79)}
      {#if wet>0 && dissolve<1}
        <g transform="translate({(i-2.5)*5+3*Math.sin(stir*15+i)*dissolve} {(i%2?1:-1)*1.6}) scale({wet})" opacity={1-dissolve}>
          {#if i===5}<g stroke="none" fill={color}><circle r="1.5"/><circle cx="-2.6" cy="1" r="1.1"/><circle cx="2.3" cy="-.5" r="1.1"/></g>
          {:else}<path d="M-5 0 q2 -2.4 7 -1.6 q5 1 -1 2.4 q-4 1 -6 -.8Z" fill={color} stroke="none"/>{/if}
        </g>
      {/if}
    {/each}
    {#if active>0}<path d="M-18 1 q5 -4 17 -3 t18 2 q-5 3 -14 2" fill="none" stroke="#ad7951" transform="translate({3*Math.sin(stir*17)} 0)" stroke-width=".95" opacity={active*.76}/>{/if}
  </g>
  {#each measures as color,i (i)}
    {@const f=loads-i}
    {@const over=ease(f,.02,.34)}
    {@const withdraw=ease(f,.78,1)}
    {@const empty=ease(f,.34,.69)}
    {@const k=i<3?.76:.53}
    {@const x=mix(31+i*51+29*k,141+4*i,over)+25*withdraw}
    {@const y=mix(55,78,over)-54*withdraw}
    {#if f<1}<g opacity={1-withdraw} transform="translate({x} {y}) rotate({48*ease(f,.19,.40)}) scale({k}) translate(-29 0)">
      {@render bowl()}
      {#if empty<1}<g transform="translate({25*empty} 0) scale({1-empty} {1-.9*empty})">
        <ellipse rx="25" ry="5.3" fill={color} stroke="none"/>
        {#if i===1}<path d="M-15 0 q7 -5 16 -2 q7 2 -1 4 q-4 0 -7 -.8" stroke="#ab7952" fill="none" stroke-width="1.7"/>
        {:else if i===5}<path d="M-22 0 Q-16 -5 -11 -4 Q-4 -9 2 -6 Q10 -9 14 -5 Q19 -6 22 0 Q12 6 -8 4Z" fill={color} stroke="#cfbb91" stroke-width=".9"/><path d="m-14 0 1 -1 m4 -2 1 1 m6 3 1 -1 m6 -2 1 -.8" stroke="#bcab84" stroke-width="1.8"/>
        {:else}<path d="M-16 -1 q5 -2 12 -2" fill="none" stroke="#fff2cd" opacity=".55" stroke-width="1.6"/>{/if}
      </g>{/if}
    </g>{/if}
    {#if f>.32 && f<.82}
      {@const head=part(f,.32,.49)}
      {@const tail=part(f,.64,.82)}
      {#if i===5}
        {#each [0,1,2,3,4,5,6,7] as j (j)}
          {@const fall=part(f,.32+j*.039,.53+j*.039)}
          {#if fall>0 && fall<1}<circle cx={x+(j%3-1)*3*fall} cy={y+(125-y)*fall*fall} r="1.7" fill={color} stroke="#bca67e" stroke-width=".6"/>{/if}
        {/each}
      {:else}<path d="M{x} {y} Q{x+4} 96 {141+i*4} 125" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke={color} stroke-width={i===1?5:3.3}/>{/if}
    {/if}
  {/each}
  {#if active>0}<g opacity={active} transform="translate({157+23*Math.sin(stir*5*Math.PI)} {124-27*(1-active)+3*Math.cos(stir*5*Math.PI)}) rotate({16+15*Math.sin(stir*5*Math.PI)}) scale(.87)"><BalloonWhisk/></g>{/if}
{/snippet}

{#snippet packet()}
  <path d="M-28 -27 l5 2 4 -2 5 2 5 -2 5 2 5 -2 5 2 7 -2 5 52 -6 -2 -5 2 -6 -2 -5 2 -6 -2 -9 2Z" fill="#d5b57a" stroke="#947b53"/>
  <rect x="-20" y="-17" width="37" height="31" rx="2" fill="#fff1cb" stroke="#ae965e" stroke-width="1"/>
  <path d="M-15 -11 l25 -1 m-25 5 20 -1" stroke="#9b784b" stroke-width="1.4"/>
  <path d="M-14 3 h17 l-3 7 h-10Z M-15 2 h19 M-10 0 q-2 -3 0 -4 M-5 0 q-2 -3 0 -4" stroke="#788e80" fill="none" stroke-width="1.5"/>
  <path d="m5 5 7 -1 m-6 4 5 -.6" stroke="#a28a62" stroke-width="1.25"/>
{/snippet}

{#snippet noodles()}
  {@const reframe=ease(p,.45,.60)}
  {@const approach=part(p,0,.446)}
  <!-- Use the rice-noodle soak without the other recipe's fixed timer, then its complete drain. -->
  <defs>
    <clipPath id="{id}-soak"><rect x="100" y="85" width="209" height="113"/></clipPath>
    <clipPath id="{id}-kettle"><rect x="103" y="0" width="187" height="85"/></clipPath>
    <clipPath id="{id}-sieve"><rect x="115" y="96" width="203" height="104"/><rect x="200" y="72" width="115" height="24"/></clipPath>
  </defs>
  {#if p<.60}
    {#if reframe>0}<g opacity={reframe} clip-path="url(#{id}-sieve)"><RiceNoodlePrep action="drain" minutes={4} progress={0}/></g>{/if}
    <g transform="translate({mix(163,106,reframe)} {mix(120,57,reframe)}) scale({1-.18*reframe}) translate(-163 -120)">
      <g clip-path="url(#{id}-soak)"><RiceNoodlePrep action="soak" minutes={4} progress={approach}/></g>
    </g>
    <g opacity={1-ease(p,.4,.49)} clip-path="url(#{id}-kettle)"><RiceNoodlePrep action="soak" minutes={4} progress={approach}/></g>
    <g transform="translate(65 99) rotate(-8)" opacity={1-ease(p,.37,.48)}>{@render packet()}</g>
  {:else}<RiceNoodlePrep action="drain" minutes={4} progress={part(p,.60,.99)}/>{/if}
{/snippet}

{#snippet broccoli()}
  {@const t=cuts.length*part(p,.045,.93)}
  {@const k=Math.min(cuts.length-1,Math.floor(t))}
  {@const f=t-k}
  {@const down=ease(f,.04,.62)-ease(f,.70,.93)}
  {@render board()}
  <defs>
    {#each rows as row,i (row)}<g id="{id}-greens{i}">{@render gaiLan(i===0)}</g>{/each}
  </defs>
  <g transform="translate(99 0)">
    {#each rows as row,r (row)}
      {@const contact=r===0?.34:.60}
      {@const done=Math.min(cuts.length,Math.floor(t+1-contact))}
      <g transform="translate(0 {row})">
        {#if done<cuts.length}<clipPath id="{id}-tail{r}"><rect x={done?cuts[done-1]:-5} y="-25" width="174" height="50"/></clipPath><use href="#{id}-greens{r}" clip-path="url(#{id}-tail{r})"/>{/if}
        {#each sections as i (i)}
          {@const releaseAt=Math.min(i,cuts.length-1)+contact}
          {@const split=ease(t,releaseAt,releaseAt+.29)}
          {@const lo=i?cuts[i-1]:-5}
          {@const hi=i<cuts.length?cuts[i]:164}
          {#if t>=releaseAt}
            <clipPath id="{id}-piece{r}-{i}"><rect x={lo} y="-25" width={hi-lo} height="50"/></clipPath>
            <g transform="translate({(i<3?-42+i*7:i===3?-7:i===4?-2:6)*split} {(i<3?2:-2)*split})" clip-path="url(#{id}-piece{r}-{i})"><use href="#{id}-greens{r}"/></g>
          {/if}
        {/each}
      </g>
    {/each}
    {#if p<.995}
      {@const next=mix(cuts[k],cuts[Math.min(k+1,cuts.length-1)],ease(f,.80,1))}
      {@const exit=ease(p,.933,.995)}
      <g opacity={1-exit}><ChefKnife transform="translate({next} {88+69*down}) rotate(-103) scale(.60) translate(48 22)"/></g>
    {/if}
  </g>
{/snippet}

{#snippet chicken()}
  {@const t=4*part(p,.035,.92)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@const done=Math.min(4,Math.floor(t+.40))}
  {@render definitions(id)}
  <g class="poultry-board">{@render board()}</g>
  <g transform="translate(22 0)">
    {#if done<4}
      <clipPath id="{id}-uncut"><rect x="90" y={edges[done]} width="130" height={155-edges[done]}/></clipPath>
      <use href="#{id}-raw" clip-path="url(#{id}-uncut)"/>
    {/if}
    {#each centers as c,i (c)}
      {#if i<done || done===4}
        {@const free=ease(t,i+.60,i+.91)}
        <g transform="translate({c[0]+sliceOffsets[i]*free} {c[1]+(i*5-7)*free})">{@render chickenStrip(id,i)}</g>
      {/if}
    {/each}
    {#if p<.975}
      {@const next=Math.min(3,k+1)}
      {@const reset=ease(f,.75,1)}
      {@const x=mix(mix(sliceEnds[k],sliceStarts[k],ease(f,.10,.60)),sliceEnds[next],reset)}
      {@const y=mix(edges[k+1],edges[next+1],reset)-16*(1-ease(f,0,.10)+ease(f,.66,.82))}
      <g opacity={1-ease(p,.92,.975)}><ChefKnife transform="translate({x} {y}) scale(.55) translate(48 22)"/></g>
    {/if}
  </g>
{/snippet}

{#if step===1}{@render sauce()}
{:else if step===2}{@render noodles()}
{:else if step===3}{@render broccoli()}
{:else if step===4}{@render chicken()}{/if}

<style>
  .poultry-board :global([fill='#dfb889']) { fill: #cb9583 }
  .poultry-board :global([fill='#a6774e']) { fill: #995c57 }
</style>
