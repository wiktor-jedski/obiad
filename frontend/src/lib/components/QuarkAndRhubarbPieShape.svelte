<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { roller } from './PierogiDough.svelte';
  import { flour } from './PierogiFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { filling as quark } from './CheeseBurekFood.svelte';
  import { mound } from './CarrotPancakesFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { rolls, rhubarb, chunk, rectangle, toppings, fruit, spice, face, logSkin, roll } from './QuarkAndRhubarbPieFood.svelte';

  let {step, progress: p}: {step:number; progress:number} = $props();
  const id = $props.id();
  const corners = [[-1,-1],[1,-1],[1,1],[-1,1]];
  const stalkWidth = 150/7, logWidth = 28;
  const rowX = (i:number) => 44+38*i;
</script>

{#snippet knife(x:number,y:number,scale:number)}
  <g transform="translate({x} {y}) rotate(-105) scale({scale})"><ChefKnife transform="translate(48 22)"/></g>
{/snippet}

{#snippet leaf()}
  <path d="M1 -3 C-8 -8 -9 -20 -21 -23 L-22 -18 Q-32 -25 -36 -18 L-43 -17 -41 -11 Q-53 -9 -49 -2 L-43 0 Q-47 8 -34 9 L-31 13 Q-19 14 -14 6 Q-9 3 0 4Z" fill="#718d57" stroke="#456448" stroke-width="1.5"/>
  <path d="M0 0 Q-19 -5 -38 -12 M-16 -5 l-4 -9 m-2 8 -9 5" fill="none" stroke="#b1b387" stroke-width="1.5"/>
{/snippet}

{#snippet cutStalks()}
  {@const t = part(p,.045,.71)*7}
  {@const k = Math.min(6,Math.floor(t))}
  {@const f = t-k}
  {@const tipY = 91+53*(part(f,.10,.55)-ease(f,.58,.8))}
  {@render board()}
  <g transform="translate(49 145) scale(1.05)">{@render measuringCup(0)}</g>
  {#each [111,129] as sy,row (sy)}
    {@const contact = .10+.45*(sy+3-91)/53}
    {@const count = Math.min(7,Math.max(0,Math.floor(t-contact)+1))}
    {@const trim = ease(t,contact,contact+.52)}
    {#if trim<1}<g transform="translate({105-55*trim} {sy-71*trim}) rotate({-46*trim+(row?0:8)}) scale(1 {row?-.86:.95})" opacity={1-ease(trim,.78,1)}>{@render leaf()}</g>{/if}
    {#if count<7}
      {@const left = Math.max(0,count-1)*stalkWidth}
      <clipPath id="{id}-stem-{row}"><rect x={left} y="-7" width={153-left} height="14"/></clipPath>
      <g transform="translate(105 {sy})"><g clip-path="url(#{id}-stem-{row})">{@render rhubarb(row)}</g>
        {#if count>0}<ellipse cx={left} rx="1.75" ry="4.25" fill="#e8b99a" stroke="#b57374" stroke-width=".8"/>{/if}
      </g>
    {/if}
    {#each rolls as i (i)}
      {#if count>i+1 || count===7}
        {@const boundary = Math.min(i+1,6)}
        {@const travel = ease(t,boundary+contact,boundary+contact+.33)}
        {@const shift = i===6?2*travel:-4.6*(travel+Math.max(0,Math.min(6-boundary,t-boundary-1-contact)))}
        {@const collect = ease(p,.72+.012*i+.009*row,.875+.012*i+.009*row)}
        {@const cx = 105+(i+.5)*stalkWidth+shift}
        {@const n = 2*i+row}
        {@const carry = ease(collect,0,.68)}
        {@const drop = ease(collect,.68,1)}
        {@const x = mix(cx,37+10.2*(n%3)+1.4*(Math.floor(n/3)%2),carry)}
        {@const y = mix(mix(sy,105,carry)-17*Math.sin(Math.PI*carry),161-8.6*Math.floor(n/3),drop)}
        <clipPath id="{id}-bit-{row}-{i}"><rect x={i*stalkWidth} y="-7" width={stalkWidth+(i===6?1:0)} height="14"/></clipPath>
        <g transform="translate({x} {y}) rotate({(row?3:-4)*travel+((n*17)%47-23)*collect}) scale({1-.49*collect}) translate({-(i+.5)*stalkWidth} 0)">
          <g clip-path="url(#{id}-bit-{row}-{i})">{@render rhubarb(row)}</g>
          <ellipse cx={i*stalkWidth+.3} rx="2.1" ry="4.3" fill="#e7b6a0" stroke="#b27172" stroke-width=".9"/>
        </g>
      {/if}
    {/each}
  {/each}
  {#if p>.72}<g transform="translate(49 145) scale(1.05)" opacity=".34">{@render measuringCup(0)}</g>{/if}
  {#if p<.75}<g opacity={1-ease(p,.69,.75)}>{@render knife(105+stalkWidth*(k+(k<6?ease(f,.78,1):0)),tipY,.62)}</g>{/if}
{/snippet}

{#snippet packet(folds:number[], fill:number)}
  <g transform="translate(160 115) scale(1 .60)">
    <path d="M0 -63 Q3 -63 6 -59 L62 -3 Q65 0 61 4 L3 62 Q0 65 -4 61 L-62 3 Q-65 0 -62 -3Z" fill="#f0d7a4" stroke="none"/>
    <!-- Shut the four flaps over the quark. Only the free corner changes position. -->
    {#if fill>0}<g transform="translate(0 1) scale({1.48*fill} {2.08*fill})">{@render quark()}</g>{/if}
    {#each corners as pair,i (pair)}
      {@const f = folds[i]}
      {@const a = pair[0]}
      {@const b = pair[1]}
      <path d="M0 {63*b} Q{a*30*(1-f)} {b*(62-29*f)-9*Math.sin(Math.PI*f)} {a*63*(1-f)} {b*63*(1-f)-19*Math.sin(Math.PI*f)} Q{a*(62-29*f)} {b*30*(1-f)-8*Math.sin(Math.PI*f)} {a*63} 0" fill={f>.5?'#f4dfbb':'#f0d7a4'} stroke="#b7986d" stroke-width="1.7"/>
      {#if f>0}<path d="M0 {63*b} L{a*63} 0" stroke="#b7986d" stroke-width="1.7" opacity={f}/>{/if}
    {/each}
  </g>
{/snippet}

{#snippet rollPin(t:number, wide:number)}
  {@const enter = ease(t,0,.13)}
  {@const leave = ease(t,.84,.99)}
  {@const sweep = part(t,.12,.87)}
  <g transform="translate({160+38*leave} {116-(12+12*sweep)*Math.cos(4*Math.PI*sweep)-34*(1-enter)-50*leave}) rotate(-3) scale({wide})" opacity={1-leave}>{@render roller()}</g>
{/snippet}

{#snippet scatter()}
  {@const tip = ease(p,.02,.15)-ease(p,.46,.54)}
  {@const gone = ease(p,.49,.59)}
  {@render rectangle()}
  {#if gone<1}<g transform="translate({112-65*gone} {65-38*gone}) rotate({45*tip}) scale(.74) scale(-1 1) translate(26 24)" opacity={1-gone}>
    {@render measuringCup(0)}
    {#each fruit as f,i (f)}
      {@const leave = ease(p,.09+i*.013,.13+i*.013)}
      {#if leave<1}<g transform="translate({mix(-13+6.6*(i%5),-25,leave)} {mix(16-7*Math.floor(i/5),-23,leave)}) scale(.55)">{@render chunk(i)}</g>{/if}
    {/each}
  </g>{/if}
  {#each fruit as f,i (f)}
    {@const fall = part(p,.13+i*.013,.25+i*.013)}
    {#if fall>0}<g transform="translate({mix(112,f.x,fall)} {mix(65,f.y,fall*fall)-10*Math.sin(Math.PI*fall)}) rotate({f.a*fall})">{@render chunk(i)}</g>{/if}
  {/each}
  {#each [false,true] as cinnamon (cinnamon)}
    {@const t = part(p,cinnamon?.71:.48,cinnamon?.98:.75)}
    {@const out = ease(t,.76,1)}
    {#if t>0 && out<1}<g transform="translate({73+171*part(t,.08,.71)+35*out} {63+2*Math.sin(t*23)-36*out}) rotate({-27+6*Math.cos(t*28)}) scale(.55)" opacity={ease(t,0,.07)-out}>
      {@render spoon()}<g transform="translate(0 -4) scale(.25 .36)">{@render mound(1-ease(t,.1,.76),cinnamon?'#aa724d':'#fff7dd')}</g>
    </g>{/if}
    {#each spice as s,i (s)}
      {#if Boolean(i%2)===cinnamon}
        {@const at=.08+.63*(s.x-73)/171}
        {@const drop=part(t,at,at+.2)}
        {#if drop>0}<ellipse cx={s.x} cy={mix(64,s.y,drop*drop)} rx={cinnamon?.95:1.45} ry=".88" fill={cinnamon?'#a16a48':'#fff7dd'} stroke="none"/>{/if}
      {/if}
    {/each}
  {/each}
{/snippet}

{#snippet rollingLog()}
  {@const turn = ease(p,.045,.80)}
  {@const move = ease(p,.8,.97)}
  {@const y = mix(151,76,turn)+34*move}
  {#if turn<1}
    <clipPath id="{id}-flat"><rect x="55" y="72" width="211" height={Math.max(0,y-71)}/></clipPath>
    <g clip-path="url(#{id}-flat)">{@render rectangle()}{@render toppings()}</g>
  {/if}
  {#if turn>0}<g transform="translate(160 {y}) scale(1 {Math.sqrt(turn)})">{@render logSkin()}<g transform="translate(96 0) scale(.37 1.14)">{@render face(0,0)}</g></g>{/if}
  {#if p<.26}
    {@const pry = ease(p,0,.12)}
    {@const off = ease(p,.14,.26)}
    <g transform="translate({193+19*off} {151-15*turn+12*(1-pry)-13*pry+32*off}) rotate({-24*pry}) scale(.57)" opacity={1-off}>{@render spatula()}</g>
  {/if}
{/snippet}

{#snippet cutLog()}
  {@const t = part(p,.03,.73)*6}
  {@const k = Math.min(5,Math.floor(t))}
  {@const f = t-k}
  {@const contact = .46}
  {@const n = Math.min(6,Math.max(0,Math.floor(t-contact)+1))}
  {@const turn = ease(p,.74,.96)}
  {@const y = 110}
  {#if n<6}
    <clipPath id="{id}-uncut"><rect x={-100+n*logWidth+(n?2:0)} y="-21" width={209-n*logWidth} height="44"/></clipPath>
    <g transform="translate(160 {y})"><g clip-path="url(#{id}-uncut)">{@render logSkin()}<g transform="translate(96 0) scale(.37 1.14)">{@render face(0,0)}</g></g></g>
  {/if}
  {#each rolls as i (i)}
    {#if i<n || n===6}
      {@const j = Math.min(i,5)}
      {@const right = -98+(i+1)*logWidth}
      {@const separation = ease(t,j+contact,j+.78)}
      {@const shift = i===6?3*separation:-5*(separation+Math.max(0,Math.min(5-j,t-j-1-contact)))}
      {@const cx = mix(160+right-logWidth/2+shift,rowX(i),turn)}
      <g transform="translate({cx} {y+13*turn})">
        {#if turn<1}
          <clipPath id="{id}-round-{i}"><rect x={i===0?-101:right-logWidth} y="-21" width={logWidth+(i===0?3:0)} height="44"/></clipPath>
          <g transform="scale({1-turn} 1) translate({-(right-logWidth/2)} 0)" clip-path="url(#{id}-round-{i})">{@render logSkin()}</g>
        {/if}
        <g transform="translate({(logWidth/2-(i===6?2:5.8*separation))*(1-turn)} 0) scale({mix(i===6?.37:.32*separation,.80,turn)} {mix(1.14,.80,turn)})">
          {#if turn===0}{@render face(0,0)}{:else}{@render roll(0)}{/if}
        </g>
      </g>
    {/if}
  {/each}
  {#if p<.77}<g opacity={1-ease(p,.70,.77)}>{@render knife(160-98+logWidth*(k+1+(k<5?ease(f,.76,1):0)),87+39*(part(f,.08,.48)-ease(f,.53,.77)),.61)}</g>{/if}
{/snippet}

{#if step===12}{@render cutStalks()}
{:else}
  {@render board()}{@render flour()}
  {#if step===13}
    {@const flatten = ease(p,.13,.82)}
    {@const w = mix(55,63,flatten)}
    {@const h = mix(24,38,flatten)}
    <rect x={160-w} y={115-h} width={2*w} height={2*h} rx={mix(53,3,flatten)} ry={mix(24,2,flatten)} fill="#f0d7a4" stroke="#b19067"/>
    <path d="M125 106 q10 -10 26 -11" fill="none" stroke="#fff0c9" stroke-width="2.3" opacity={1-flatten}/>
    {@render rollPin(p,.91)}
  {:else if step===14}
    {@const deliver = ease(p,.08,.28)}
    {@const out = ease(p,.28,.39)}
    {@render packet(corners.map((_,i)=>ease(p,.33+i*.15,.52+i*.15)),deliver===1?1:0)}
    {#if out<1}<g transform="translate({mix(91,160,deliver)+60*out} {mix(65,110,deliver)-38*out}) rotate({-18*deliver+23*out})" opacity={1-out}>
      <g transform="scale(1.17)">{@render spoon()}</g>
      {#if deliver<1}<g transform="translate(0 -6) scale(1.48 1.2)">{@render quark()}</g>{/if}
    </g>{/if}
  {:else if step===15}
    {@const spread = ease(p,.14,.83)}
    {@const align = ease(p,.015,.15)}
    <g transform="translate(160 115) scale(1 .60) rotate({45*(1-align)}) scale({mix(.45,1,spread)} {mix(1.17,1/.60,spread)})">
      <g transform="translate(-160 -115)">{@render rectangle()}</g>
      {#if spread<1}<path d="M-94 -36 L94 36 M94 -36 L-94 36" fill="none" stroke="#b7986d" stroke-width="2" opacity={1-spread}/>{/if}
    </g>
    {@render rollPin(part(p,.04,1),1.02)}
  {:else if step===16}{@render scatter()}
  {:else if step===17}{@render rollingLog()}
  {:else if step===18}{@render cutLog()}
  {:else if step===19}
    {@const spread = ease(p,0,.19)}
    {#each rolls as i (i)}
      {@const u = part(p,.19+.102*i,.347+.102*i)}
      {@const tuck = ease(u,.18,.84)}
      {@const lift = Math.sin(Math.PI*tuck)}
      {@const x = mix(rowX(i),58+31.5*i,spread)}
      {@const y = mix(123,i%2?145:103,spread)}
      <g transform="translate({x} {y-11*lift}) rotate({-13*lift}) scale({.8+.32*spread})">
        {#if u>0 && u<1}
          <g transform="translate({38-22*tuck+18*ease(u,.83,1)} {4+4*tuck}) rotate(12) scale(.43)" opacity={ease(u,0,.18)-ease(u,.83,1)}>{@render spatula()}</g>
        {/if}
        {@render roll(tuck)}
      </g>
    {/each}
  {/if}
{/if}
