<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { pod } from './RunnerBeanMashSnijbonenStamppotFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const pods=[[-4,-13,4],[4,-9,-6],[-5,-4,7],[1,1,-6],[-2,5,4]];
  const rows=[-12,16];
  const cuts=18, bias=40, slope=Math.tan(bias*Math.PI/180);
  const edges=Array.from({length:cuts+2},(_,i)=>-56+i*112/(cuts+1));
</script>

{#snippet rinse()}
  {@const lift=ease(p,.70,.84)}
  {@const sway=19*Math.sin(2*Math.PI*part(p,.12,.70))}
  {@const jet=ease(p,.025,.13)-ease(p,.66,.76)}
  {@const x=158+sway+14*lift}
  {@const y=124-8*lift}
  {@render basin()}
  <g transform="translate({x} {y}) scale(1.20 .95)">{@render colander()}
    {#each pods as pos,i (pos)}<g transform="translate({pos[0]} {pos[1]}) rotate({pos[2]}) scale(.79 .67)">
      {@render pod()}
      <g fill="none" stroke="#d5e7b5" stroke-width="1.7" opacity={.88*ease(p,.12+i*.045,.34+i*.045)}><path d="M-30 3 q4 1 7 0 m40 -5 5 -.8"/></g>
    </g>{/each}
  </g>
  {@render shower(154,44,55,jet)}
  {#each [-33,-18,1,18,33] as dx,i (dx)}
    {@const f=(p*5+i*.203)%1}
    <path d="M0 -3q-3.6 4.8 -.8 6q3.5 .5 .8 -6Z" transform="translate({x+dx} {y+37+f*(14+8*lift)})" fill="#9acdd9" stroke="#709dad" stroke-width=".7" opacity={(ease(p,.14,.25)-ease(p,.82,.98))*Math.sin(Math.PI*f)}/>
  {/each}
{/snippet}

{#snippet trim()}
  {@const left=ease(p,.139,.23)}
  {@const right=ease(p,.396,.47)}
  {@const pull=ease(p,.51,.86)}
  {@const lay=ease(p,.86,.97)}
  {@const grip=ease(p,.435,.514)-ease(p,.924,.99)}
  {@const endX=-56-4*left+43*pull-23*lay}
  {@const endY=1-3*left-31*pull+17*lay}
  {@const attachX=-56+111*pull}
  {@const attachY=3-8*pull+3*Math.sin(pull*2*Math.PI)}
  {@render board()}
  <g transform="translate(157 122) scale(1.45)">
    <defs><g id="{id}-pod">{@render pod()}</g></defs>
    <clipPath id="{id}-middle"><rect x="-56" y="-17" width="111" height="38"/></clipPath>
    <clipPath id="{id}-left"><rect x="-72" y="-17" width="16" height="38"/></clipPath>
    <clipPath id="{id}-right"><rect x="55" y="-17" width="15" height="38"/></clipPath>
    <use href="#{id}-pod" clip-path="url(#{id}-middle)"/>
    <g transform="translate({8*right} {5*right}) rotate({25*right} 55 -4)"><use href="#{id}-pod" clip-path="url(#{id}-right)"/></g>
    {#if left>0}<path d="M{attachX-6*lay} {attachY-11*lay} Q{attachX-7-18*pull} {attachY-(30-15*lay)*pull} {endX} {endY}" fill="none" stroke="#cad687" stroke-width="2.3"/>{/if}
    <g transform="translate({endX+56} {endY-1}) rotate({-36*pull} -56 1)"><use href="#{id}-pod" clip-path="url(#{id}-left)"/></g>
    {#if p<.48}
      {@const second=ease(p,.205,.306)}
      {@const first=part(p,.065,.139)-ease(p,.15,.22)}
      {@const last=part(p,.322,.396)-ease(p,.406,.47)}
      <g opacity={1-ease(p,.425,.48)}><ChefKnife transform="translate({mix(-56,55,second)} {-21+31*first+23*last}) rotate(-98) scale(.43) translate(48 22)"/></g>
    {/if}
    {#if grip>0}<g transform="translate({endX-3} {endY-20*(1-grip)}) rotate(-24) scale(.58)" opacity={Math.min(1,4*grip)}>{@render tongs(.6*(1-grip))}</g>{/if}
  </g>
{/snippet}

{#snippet slice()}
  {@const clock=cuts*part(p,.025,.935)}
  {@const k=Math.min(cuts-1,Math.floor(clock))}
  {@const f=clock-k}
  {@const tipY=-39+80*(part(f,.055,.68)-ease(f,.70,.88))}
  {@const edge=mix(edges[k+1],edges[Math.min(k+2,cuts)],ease(f,.88,1))}
  {@render board()}
  <!-- Work in sheared cut coordinates. Each blade stroke crosses both rows on the same bias. -->
  <g transform="translate(170 117) scale(1.11 1.18) skewX({-bias})">
    <defs><g id="{id}-body" transform="skewX({bias})">{@render pod()}</g></defs>
    {#each rows as row,r (row)}
      {@const bottom=(cx:number)=>row+10-8*(cx+56)/112+2*Math.cos(cx/22)}
      <g transform="translate(0 {row})">
        {#each edges.slice(1) as hi,i (hi)}
          {@const contact=.055+.625*(bottom(edges[Math.min(i+1,cuts)])+39)/80}
          {@const loose=ease(clock,Math.min(i,cuts-1)+contact,Math.min(i,cuts-1)+contact+.22)}
          {@const dx=i===cuts?5:-(cuts-i)*1.84}
          <clipPath id="{id}-cut{r}-{i}"><rect x={edges[i]} y="-18" width={hi-edges[i]} height="39"/></clipPath>
          <g transform="translate({dx*loose} {((i%3)-1)*1.7*loose})">
            <use href="#{id}-body" clip-path="url(#{id}-cut{r}-{i})"/>
            {#if loose>0 && i!==cuts}<path d="M{hi-.5} -14 V17" clip-path="url(#{id}-face{r}-{i})" stroke="#c2d893" stroke-width="1.5" opacity={loose}/>
              <clipPath id="{id}-face{r}-{i}"><path d="M-56 -1 Q-40 -5 -25 -2 Q-6 0 15 -7 Q35 -12 56 -7 L56 -2 Q43 6 24 5 Q8 5 -10 11 Q-37 16 -56 8Z" transform="skewX({bias})"/></clipPath>
            {/if}
          </g>
        {/each}
      </g>
    {/each}
  </g>
  {#if p<.99}<g opacity={1-ease(p,.935,.99)}><ChefKnife transform="translate({170+1.11*(edge-slope*tipY)} {117+1.18*tipY}) rotate(-52) scale(.54) translate(48 22)"/></g>{/if}
{/snippet}

{#if step===1}{@render rinse()}{:else if step===2}{@render trim()}{:else if step===3}{@render slice()}{/if}
