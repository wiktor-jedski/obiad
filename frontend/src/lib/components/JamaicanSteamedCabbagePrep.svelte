<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { half, coreWedge, cabbageNotch, pepperHalf, pepperPlug, pepperNotch, gloves } from './JamaicanSteamedCabbageFood.svelte';
  import { leaf } from './CabbageRollFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { shower, whole } from './RatatouilleFood.svelte';
  import { colander, basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { onion as scallion } from './MangoChowFood.svelte';
  import { peeledOnion } from './OnionPrep.svelte';
  import { sprig } from './BeefPumpkinStewFood.svelte';
  let {step,progress:p}: {step:number;progress:number}=$props();
  const id=$props.id();
  const bands=Array.from({length:15},(_,i)=>i);
  const edge=(i:number)=>-71+i*9.5;
</script>

{#snippet knife(x:number,y:number,angle:number,scale:number)}
  <ChefKnife transform="translate({x} {y}) rotate({angle}) scale({scale}) translate(48 22)" />
{/snippet}
{#snippet drops()}
  <path d="M0 -3 q4.7 5.3 1.4 6.4 q-4.9 .8 -1.4 -6.4Z" fill="#b9e2e1" stroke="#76a5ae" stroke-width=".7" />
{/snippet}

{#if step===1}
  {@const t=2*part(p,.035,.94)}
  {@render board()}
  <g transform="translate(161 114) scale(.96)">{@render half()}</g>
  {#each [-1,1] as side,i (side)}
    {@const f=part(t,i,i+1)}
    {@const pull=ease(f,.23,.81)}
    {@const x=161+side*mix(45,99,pull)}
    {@const y=117+15*pull-21*Math.sin(pull*Math.PI)}
    <g transform="translate({x} {y}) rotate({side*(29+41*pull)}) scale({.33+.10*pull} {.60-.07*pull})">
      {@render leaf(0)}
      <path d="M-54 -23 l13 -5 9 4 -5 9 -10 -2 -5 5 -8 -4Z M26 22 q10 -8 19 -3 l-5 9 -12 1Z" fill="#926c40" stroke="#735b3d" stroke-width="1.7" />
    </g>
    {#if t>=i && t<i+1}
      {@const grasp=ease(f,.02,.23)-ease(f,.81,.97)}
      <g transform="translate({x+side*5} {y+5-39*(1-grasp)}) rotate({side*14}) scale(.71)" opacity={Math.min(1,grasp*3)}>{@render tongs(1-grasp)}</g>
    {/if}
  {/each}
{:else if step===2}
  {@const wash=ease(p,.02,.12)-ease(p,.53,.61)}
  {@const sweep=ease(p,.09,.52)}
  {@const wave=part(p,.60,.92)}
  {@const shake=11*Math.sin(6*Math.PI*wave)*Math.sin(Math.PI*wave)}
  {@const x=160+shake}
  {@const y=112-7*Math.sin(Math.PI*wave)}
  {@const tap=108+108*sweep}
  {@render basin()}
  {#each [-38,-24,-10,5,21,34] as dx,i (dx)}
    {@const age=(p*7+i*.23)%1}
    {@const wet=ease(p,.16,.28)-ease(p,.88-i*.008,.99-i*.008)}
    <g transform="translate({x+dx+shake*age} {y+28+age*32}) scale(.76)" opacity={wet*(1-age)}>{@render drops()}</g>
  {/each}
  <g transform="translate({x} {y}) rotate({.41*shake})">
    <g transform="scale(1.37 .94)">{@render colander()}</g>
    <g transform="translate(-43 -11) rotate(-13) scale(.52)">{@render half()}</g>
    {#each [-1,1] as k (k)}<g transform="translate(-13 {-21+3*k}) rotate({-14+4*k}) scale(.5)">{@render carrot()}</g>{/each}
    {#each [0,1,2,3] as k (k)}<g transform="translate({34+k*1.1} {-5.6+k*2.7}) rotate({-21+k*3}) scale(.62 .38)">{@render scallion()}</g>{/each}
    <g transform="translate(-9 -2) rotate(10) scale(.41 .51)">{@render whole('tomato')}</g>
    <g transform="translate(20 -13) scale(.32) translate(-148 -115)">{@render peeledOnion()}</g>
    <g transform="translate(52 1) scale(.42)">{@render pepperHalf()}{@render pepperPlug()}</g>
    {#each [0,1,2,3] as k (k)}<g transform="translate({-40+k*6} {4+k%2*3}) rotate({k*13}) scale(.15)">{@render whole('garlic')}</g>{/each}
    <g transform="translate(5 4) rotate(-9) scale(.61)">{@render sprig(0)}</g>
    {#each [-56,-37,-20,-8,15,32,49,61] as dx,i (dx)}<g transform="translate({dx} {-8+(i%3)*3}) scale(.63)" opacity={ease(p,.04+i*.054,.14+i*.054)*(1-ease(p,.61+i*.019,.7+i*.023))}>{@render drops()}</g>{/each}
  </g>
  <path d="M31 143 V49 Q31 28 51 30 Q{tap-61} 31 {tap-39} 36" fill="none" stroke="#869da0" stroke-width="7" />
  {@render shower(tap,43,47,wash)}
{:else if step===3}
  {@const out=ease(p,.238,.346)}
  {@const slit1=ease(p,.035,.124)}
  {@const slit2=ease(p,.144,.238)}
  {@const time=14*part(p,.355,.956)}
  {@const n=Math.min(13,Math.floor(time))}
  {@const f=time-n}
  {@const cut=Math.min(14,Math.floor(time+.45))}
  {@render board()}
  <defs>
    <g id="{id}-head">{@render half()}</g>
    <clipPath id="{id}-notch"><path d={cabbageNotch}/></clipPath>
    <clipPath id="{id}-core"><path d={coreWedge}/></clipPath>
    <g id="{id}-trimmed"><use href="#{id}-head" clip-path="url(#{id}-notch)"/></g>
    <clipPath id="{id}-rest"><rect x={edge(cut)} y="-55" width="148" height="112"/></clipPath>
  </defs>
  <g transform="translate(158 114)">
    {#if cut<14}<use href="#{id}-trimmed" clip-path="url(#{id}-rest)" />{/if}
    <g transform="translate({95*out} {10*out-20*Math.sin(Math.PI*out)}) rotate({20*out} 0 29)"><use href="#{id}-head" clip-path="url(#{id}-core)"/></g>
    {#if p<.35}<path d="M-17 40 L{mix(-17,0,slit1)} {mix(40,-5,slit1)} M0 -5 L{17*slit2} {-5+45*slit2}" fill="none" stroke="#909763" stroke-width="1.45" opacity={1-out} />{/if}
    {#each bands as i (i)}
      {#if i<cut || cut===14}
        {@const released=ease(time,Math.min(i,13)+.55,Math.min(i,13)+.91)}
        {@const center=edge(i)+4.75}
        {@const displacement=(i===14?4:-5-2*Math.min(14-i,Math.max(1,time-i)))*released}
        <clipPath id="{id}-col{i}"><rect x={edge(i)} y="-56" width="9.5" height="114"/></clipPath>
        <g transform="translate({displacement} {(i%3-1)*3*released}) rotate({(-7-2*(i%4))*released} {center} 0)">
          <use href="#{id}-trimmed" clip-path="url(#{id}-col{i})"/>
        </g>
      {/if}
    {/each}
    {#if p<.30}
      {@const second=p>.136}
      <g opacity={1-ease(p,.238,.30)}>{@render knife(second?17*slit2:mix(-17,0,slit1),second?mix(-5,40,slit2):mix(40,-5,slit1)-22*(1-ease(p,0,.033)),second?-116:-73,.67)}</g>
    {:else if p>.342 && p<.987}
      {@const down=ease(f,.03,.55)-ease(f,.59,.84)}
      <g opacity={ease(p,.342,.355)-ease(p,.956,.987)}>{@render knife(edge(n+1)+9.5*ease(f,.84,1)*Number(n<13),-47+95*down,-125,.55)}</g>
    {/if}
  </g>
{:else if step===5}
  {@const side1=ease(p,.13,.36)}
  {@const side2=ease(p,.39,.61)}
  {@const lift=ease(p,.64,.87)}
  {@const cx=165}
  {@const cy=119}
  {@const s=1.94}
  {@render board()}
  <g transform="translate(64 113) rotate(-11) scale(.98)">{@render gloves()}</g>
  <g transform="translate({cx} {cy}) scale({s})">
    <clipPath id="{id}-wall"><path d={pepperNotch}/></clipPath>
    <clipPath id="{id}-plug"><path d="M-9 -19 L-6 -7 L0 4 L7 -7 L10 -19Z"/></clipPath>
    <g clip-path="url(#{id}-wall)">{@render pepperHalf()}</g>
    <g transform="translate({43*lift} {-12*lift-8*Math.sin(lift*Math.PI)}) rotate({25*lift})"><g clip-path="url(#{id}-plug)">{@render pepperHalf()}</g>{@render pepperPlug()}</g>
    <path d="M-8 -12 L{mix(-8,0,side1)} {mix(-12,4,side1)} M0 4 L{8*side2} {mix(4,-12,side2)}" fill="none" stroke="#9f622f" stroke-width=".88" opacity={ease(p,.12,.19)-ease(p,.61,.72)} />
  </g>
  {#if p<.91}
    {@const x=p<.375 ? mix(-8,0,side1) : 8*side2}
    {@const y=p<.375 ? mix(-12,4,side1) : mix(4,-12,side2)}
    <g opacity={ease(p,.02,.11)-ease(p,.86,.91)}>{@render knife(cx+s*x+43*s*lift,cy+s*y-27*(1-ease(p,.035,.12))-s*(12*lift+8*Math.sin(lift*Math.PI)),p<.375?-121:-58,.54)}</g>
  {/if}
{/if}
