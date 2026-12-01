<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Cut from './VenezuelanSancochoCut.svelte';
  import { board,ease,mix,part } from './ZucchiniKitchen.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { tap } from './KoshariFood.svelte';
  import { leek } from './FishInGreekStyleFood.svelte';
  import { onion,onionFace,bell,leaves,root,chunk,skin } from './VenezuelanSancochoFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const stations=[[89,94],[218,92],[90,141],[219,142]];
</script>

{#if step===1}
  {@render board()}
  <g transform="translate(103 118)"><Cut t={part(p,.01,.46)} edges={[-28,0,28]} height={27} gap={13} whole={onion}>
    {#snippet face(i:number)}{@render onionFace(i?1:-1)}{/snippet}
  </Cut></g>
  <g transform="translate(217 120) rotate(-8)"><Cut t={part(p,.48,.96)} edges={[-31,0,31]} height={24} gap={10}>
    {#snippet whole()}{@render bell()}{/snippet}
    {#snippet face(i:number)}<path d="M0 -15 Q{(i?1:-1)*3} -5 0 17" fill="none" stroke="#f8ad77" stroke-width="2.3"/>{/snippet}
  </Cut></g>
{:else if step===2}
  {@const down=ease(p,.02,.22)-ease(p,.25,.36)}
  {@const split=ease(p,.22,.46)}
  {@const sink=ease(p,.29,.43)}
  {@const wash=ease(p,.40,.48)-ease(p,.88,.97)}
  {@const fan=ease(p,.41,.54)-.57*ease(p,.64,.75)}
  {@const swap=ease(p,.64,.76)}
  {@const darkX=125+68*split-90*swap+73*ease(p,.88,.99)}
  {#if sink<1}<g opacity={1-sink}>{@render board()}</g>{/if}
  {#if sink>0}<g opacity={sink}>{@render basin()}{@render tap(124,48,54,wash)}</g>{/if}
  <g transform="translate({93+18*split-40*swap+7*Math.sin(part(p,.49,.63)*Math.PI*2)} {119-5*split}) rotate(-5)">
    <clipPath id="{id}-pale"><rect x="-52" y="-55" width="84" height="112"/></clipPath>
    <g clip-path="url(#{id}-pale)">{@render leek(fan*.91)}</g>
  </g>
  <g transform="translate({darkX} {116-13*split+17*swap}) rotate({-5-7*split+8*Math.sin(part(p,.75,.88)*Math.PI*2)})">
    {@render leaves()}
    {#each [8,17,26,34] as x,i (x)}
      {@const fall=part(p,.754+i*.022,.82+i*.022)}
      {#if fall<1}<circle cx={x+8*fall} cy={-x*.27+40*fall*fall} r="1.5" fill="#795f42" stroke="none" opacity={1-fall}/>{/if}
    {/each}
  </g>
  {#if p<.41}<g opacity={1-ease(p,.29,.41)}><ChefKnife transform="translate(125 {90+34*down}) rotate(-105) scale(.67) translate(48 22)"/></g>{/if}
  {#each [0,1,2,3,4,5,6,7] as i (i)}
    {@const f=part(p,.46+.014*i,.55+.014*i)}
    {#if f<1}<circle cx={mix(117+i%4*3.5,160+i%4*6,f)} cy={mix(112+i%3*3,169,f*f)} r={1.45-.48*f} fill="#79664c" stroke="none" opacity={1-ease(f,.77,1)}/>{/if}
  {/each}
  {#if wash>0}<g fill="none" stroke="#8ac0c9" stroke-width="2" opacity={wash}><path d="M117 119q-6 10 -3 19m18 -17q6 8 3 18m-10 -25q0 17 4 25" stroke-dasharray="5 5" stroke-dashoffset={-p*140}/></g>{/if}
{:else if step===5}
  {@const rinse=ease(p,.75,.82)-ease(p,.94,1)}
  {@const sink=ease(p,.67,.79)}
  <g transform="translate({145*sink} {20*sink}) scale({1-.46*sink} {1-.23*sink})">{@render board()}</g>
  {#if sink>0}<g opacity={sink}><g transform="translate(2 26) scale(.53 .84)">{@render basin()}</g>{@render tap(84,75,47,rinse)}</g>{/if}
  {#each stations as pos,k (pos)}
    {@const t=part(p,.01+k*.163,.165+k*.163)}
    {@const sweeps=3*part(t,.035,.94)}
    {@const stroke=Math.min(2,Math.floor(sweeps))}
    {@const f=sweeps-stroke}
    {@const reach=ease(f,.02,.72)}
    {@const span=2*21/3}
    {@const x=k===0?mix(pos[0],84,sink)+5*Math.sin(part(p,.80,.95)*Math.PI*2):145*sink+pos[0]*(1-.46*sink)}
    {@const y=k===0?mix(pos[1],138,sink)-9*Math.sin(Math.PI*sink):20*sink+pos[1]*(1-.23*sink)}
    <g transform="translate({x} {y}) scale({k===0?1:1-.46*sink} {k===0?1:1-.23*sink})">
      {@render root(k,true)}
      {#each [0,1,2] as row (row)}
        {@const stripped=row<stroke?1:row===stroke?reach:0}
        {#if stripped<1}
          <clipPath id="{id}-skin{k}-{row}"><rect x={-41+83*stripped} y={-21+row*span} width={83*(1-stripped)} height={span+.1}/></clipPath>
          <g clip-path="url(#{id}-skin{k}-{row})">{@render root(k,false)}</g>
        {/if}
        {#if stripped>0}<path d="M{-34+row*18} {23+row%2*4} q8 -5 12 0 t9 0" pathLength="1" stroke-dasharray="{stripped} 2" stroke={skin[k]} stroke-width="2.8" fill="none" opacity={1-sink}/>{/if}
      {/each}
      {#if t>0 && t<1}<g transform="translate({mix(-40,41,reach-ease(f,.76,.98))} {-16+rowY(stroke)-7*Math.sin(Math.PI*part(f,.7,1))}) rotate(64) scale(.8)" opacity={ease(t,0,.033)-ease(t,.94,1)}>{@render peeler()}</g>{/if}
    </g>
  {/each}
  {#if rinse>0}<path d="M75 143q-5 9 -3 20m12 -18 3 17m3 -19 5 10" fill="none" stroke="#7fb8c8" stroke-width="2.4" opacity={rinse} stroke-dasharray="4 5" stroke-dashoffset={-p*180}/>{/if}
{:else if step===6}
  <g transform="translate(84 119) scale(.47 .72) translate(-160 -122)">{@render board()}</g>
  <g transform="translate(231 122) scale(.54 1.08) translate(-160 -122)">{@render board()}</g>
  {#each [[84,119],[230,94],[230,125],[230,155]] as pos,k (pos)}
    {@const t=part(p,.01+k*.241,.24+k*.241)}
    <g transform="translate({pos[0]} {pos[1]}) scale({k===0?.85:.91})">
      <Cut {t} edges={[-41,-20,0,20,42]} height={20} gap={4.5} size={.52} score>
        {#snippet whole()}{@render root(k,true)}{/snippet}
        {#snippet result(i:number)}
          <g transform="translate(-2 -6) scale(.63)">{@render chunk(k,i)}</g><g transform="translate(2 7) scale(.68)">{@render chunk(k,i+1)}</g>
        {/snippet}
      </Cut>
    </g>
  {/each}
{/if}
<script module lang="ts">
  const rowY=(row:number)=>14*row;
</script>
