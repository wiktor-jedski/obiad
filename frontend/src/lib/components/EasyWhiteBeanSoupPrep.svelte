<svelte:options namespace="svg" />
<script lang="ts">
  import { board, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { pan, clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { bean, beans, onion } from './EasyWhiteBeanSoupFood.svelte';
  import { pourWater } from './MejadraKitchen.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { wholePepper, shell, cap, seeds } from './StuffedPeppersWithMincedMeatAndZucchiniFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cuts=[-2,24,49,71,93,115,142];
</script>

{#snippet soak()}
  {@const fill=ease(p,.09,.38)}
  {@const plump=ease(p,.43,.92)}
  {@render pan(155,102,'#88745d')}
  {#each beans as b (b.i)}<g transform="translate({155+70*b.x} {103+14*b.y}) rotate({b.angle}) scale(.90 .77)">{@render bean(b.i,plump)}</g>{/each}
  {#if fill>0}<ellipse cx={mix(171,155,fill)} cy="102" rx={81*fill} ry={19*fill} fill="#97c7cb" stroke="none" opacity=".61" />
    <path d="M98 101q8 -3 17 -4m19 17q11 2 21 1m32 -21 19 2m4 10 -10 3" fill="none" stroke="#d5e8dc" stroke-width="1.7" opacity={fill} />{/if}
  {@render pourWater(part(p,0,.49),175,102)}
  {#if plump>0}<g opacity={ease(plump,0,.22)}>{@render clock(71,55,'4h+',plump)}</g>{/if}
{/snippet}

{#snippet drain()}
  {@const tilt=ease(p,.03,.20)-ease(p,.48,.61)}
  {@const away=ease(p,.49,.65)}
  {@const px=145-180*away}
  {@const py=81-37*away}
  {@const a=.56*tilt}
  {@const flow=ease(p,.12,.19)-ease(p,.43,.52)}
  {@const rinse=ease(p,.55,.63)-ease(p,.85,.92)}
  <path d="M23 148Q25 177 54 184H266Q292 179 296 148L275 138H46Z" fill="#b7cdcb" stroke="#738d90" /><path d="M43 149Q49 168 67 173H260Q276 170 280 150Z" fill="#94adad" stroke="#8aa1a1" />
  <ellipse cx="199" cy="164" rx="13" ry="4.3" fill="#687f80" stroke="#d5dfd9" /><path d="M190 164h18m-13 -2 1 4m5 -4 1 4" fill="none" stroke="#a8bebb" stroke-width="1" />
  <g transform="translate(194 111) scale(.91)">{@render sieve()}</g>
  <g transform="translate({px} {py}) rotate({a*180/Math.PI}) scale(.62) translate(-84 0)">
    {@render pan(0,0,'#8a7966')}
    {#if p<.48}<ellipse cx={72*ease(p,.17,.48)} rx={80*(1-ease(p,.17,.48))} ry={18*(1-ease(p,.17,.48))} fill="#a5c1bb" stroke="none" />{/if}
  </g>
  {#if flow>0}<path d="M{px} {py}Q160 81 173 110" stroke="#a0c4c0" stroke-width={6*flow} fill="none" />{/if}
  {#each beans as b (b.i)}
    {@const at=.17+.19*b.i/beans.length}
    {@const roll=ease(p,at-.075,at)}
    {@const d=part(p,at,at+.13)}
    {@const dx=(-84+72*b.x)*.62*(1-roll)}
    {@const dy=14*b.y*.62*(1-roll)}
    <g transform="translate({mix(px+dx*Math.cos(a)-dy*Math.sin(a),194+43*b.x,d)} {mix(py+dx*Math.sin(a)+dy*Math.cos(a),111+7*b.y,d*d)}) rotate({b.angle}) scale({.55+.10*d})">{@render bean(b.i)}</g>
  {/each}
  {@render shower(195,41,57,rinse)}
  {#each [-13,-3,9,16] as dx (dx)}
    {@const f=(p*8+(dx+13)*.053)%1}
    <path d="M{194+dx} {144+17*f}l{dx*.09} 5" fill="none" stroke="#92bec4" stroke-width="2.3" opacity={(flow+rinse)*Math.sin(Math.PI*f)} />
  {/each}
{/snippet}

{#snippet carrotCuts()}
  {@const t=part(p,.44,.965)*7}
  {@const idx=Math.min(6,Math.floor(t))}
  {@const f=t-idx}
  {@const count=Math.min(5,Math.max(0,idx-2+Number(f>=.52)))}
  {@const down=ease(f,.04,.52)-ease(f,.59,.85)}
  {@const next=ease(f,.81,1)}
  {@render board()}
  {#each [0,1] as root (root)}
    {@const split=ease(t,root+.52,root+.85)}
    <g transform="translate(84 {107+root*35})">
      {#each [-1,1] as side (side)}
        <g transform="translate(0 {side*3.0*split})">
          {#each cuts.slice(0,-1) as left,col (left)}
            {#if col<=count}
              {@const right=col===count?142:cuts[col+1]}
              {@const shift=Math.max(0,idx-2-col)+(col<=idx-2 ? ease(f,.52,.86) : 0)}
              <clipPath id="{id}-car-{root}-{side}-{col}"><rect x={left} y={side<0?-17:0} width={right-left} height="17" /></clipPath>
              <g transform="translate({-5.8*shift} 0)"><g clip-path="url(#{id}-car-{root}-{side}-{col})">{@render carrot()}</g></g>
            {/if}
          {/each}
        </g>
      {/each}
      {#if t>root+.06 && t<root+.85}
        <path d="M1 1L{mix(1,138,ease(t,root+.06,root+.52))} 0" fill="none" stroke="#ad6534" stroke-width="1.5" opacity={1-split} />
      {/if}
    </g>
  {/each}
  {#if p>.42 && p<.995}
    {@const along=idx<2}
    {@const x=along?mix(84+140*ease(f,.06,.52),idx===0?84:84+cuts[1],next):84+mix(cuts[idx-1],cuts[Math.min(5,idx)],next)}
    {@const y=along?mix(107+35*idx,idx===0?142:157,next):157}
    {@const angle=along?mix(164,idx===0?164:255,next):255}
    {@const lift=idx===0?11:idx===1?mix(11,35,next):35}
    <g opacity={ease(p,.42,.44)-ease(p,.965,.995)}><ChefKnife transform={`translate(${x} ${y-lift*(1-down)}) rotate(${angle}) scale(${idx===0?.78:idx===1?mix(.78,.87,next):.87}) translate(48 22)`} /></g>
  {/if}
{/snippet}
{#snippet chop()}
  {@const move=ease(p,.33,.44)}
  <g transform="translate({mix(-14,-1,move)} {mix(-2,-9,move)}) scale({mix(.83,.46,move)})"><OnionPrep action="dice" progress={part(p,.01,.34)} /></g>
  <g transform="translate({mix(157,20,move)} {mix(110,29,move)}) scale({mix(.50,.94,move)})">{@render carrotCuts()}</g>
  <g transform="translate(256 51) scale(.38 .47)">{@render plate()}</g><g transform="translate(256 43) scale(.68)">{@render onion()}</g>
{/snippet}

{#snippet corePeppers()}
  {@render board()}
  <g transform="translate(240 145) scale(.54 .66)">{@render plate()}</g>
  {#each [0,1] as i (i)}
    {@const t=part(p,.025+i*.465,.49+i*.465)}
    {@const x=85+80*i}
    {@const y=101+i*5}
    {@const cut=ease(t,.08,.42)}
    {@const edge=32-64*cut}
    {@const lift=ease(t,.44,.82)}
    {@const capX=mix(x,218+37*i,lift)}
    {@const capY=mix(y,138+9*i,lift)-53*Math.sin(lift*Math.PI)}
    <g transform="translate({x} {y})">
      <clipPath id="{id}-uncut-{i}"><rect x="-34" y="-35" width={34+edge} height="81" /></clipPath>
      <clipPath id="{id}-freed-{i}"><rect x={edge} y="-35" width={34-edge} height="81" /></clipPath>
      {#if cut<1}<g clip-path="url(#{id}-uncut-{i})">{@render wholePepper(0)}</g>{/if}
      {#if cut>0}<g clip-path="url(#{id}-freed-{i})">{@render shell(0)}</g>{/if}
    </g>
    {#if cut>0}<g transform="translate({capX} {capY}) rotate({lift*(i?16:-19)}) scale({1-.24*lift})" clip-path="url(#{id}-freed-{i})">
      <path d="M-14 3Q0 -1 14 3L8 {8+11*lift}Q2 {14+11*lift} -6 {9+11*lift}Z" fill="#edc790" stroke="#b48b60" stroke-width="1.3" />
      <g transform="translate(0 {4+12*lift})">{@render seeds()}</g>{@render cap(0)}
    </g>{/if}
    {#if t>0 && t<.50}<g opacity={ease(t,0,.05)-ease(t,.41,.50)}><ChefKnife transform={`translate(${x+edge} ${y-11*(1-ease(t,0,.08))}) rotate(-14) scale(.57) translate(48 22)`} /></g>{/if}
    {#if t>=.43 && t<.95}<g transform="translate({capX} {capY-22+9*lift-22*(1-ease(t,.43,.47))-29*ease(t,.82,.95)}) scale(.51)" opacity={ease(t,.43,.47)-ease(t,.84,.95)}>{@render tongs(1-ease(t,.435,.47)+ease(t,.81,.88))}</g>{/if}
  {/each}
{/snippet}

{#if step===1}{@render soak()}{:else if step===2}{@render drain()}{:else if step===3}{@render chop()}{:else if step===4}{@render corePeppers()}{/if}
