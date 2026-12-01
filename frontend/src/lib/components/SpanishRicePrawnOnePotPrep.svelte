<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Slices from './GratinPitaSlices.svelte';
  import { board, bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { meat as prawn } from './PrawnFennelBisqueFood.svelte';
  import { snowflake } from './CurryRiceWithChickenFood.svelte';
  import { pepperInterior, whole } from './RatatouilleFood.svelte';
  import { core, spoon } from './StuffedPepperFood.svelte';
  import { peeledOnion } from './OnionPrep.svelte';
  import { meat as sausage } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { coin } from './ChorizoSoftBoiledEggSaladFood.svelte';
  import { sites } from './MejadraKitchen.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const shrimp = sites(11);
  const peppers = [{x:98, color:1}, {x:223, color:0}];
  const sides = [-1,1];
  const edges = [-45,-27,-13,1,16,30,46];
</script>

{#snippet thaw()}
  {@const into = ease(p,.08,.37)}
  {@const out = ease(p,.76,.95)}
  {@const onShelf = into-out}
  {@const shut = ease(p,.38,.47)-ease(p,.64,.75)}
  {@const thawed = ease(p,.47,.66)}
  <defs>
    <g id="{id}-fridge">{@render fridge()}</g>
    <clipPath id="{id}-fixed"><path d="M0 0H320V58H276V200H0Z" /></clipPath>
    <clipPath id="{id}-door"><path d="M276 60L311 71V185L276 173Z" /></clipPath>
  </defs>
  <use href="#{id}-fridge" clip-path="url(#{id}-fixed)" />
  <g transform="translate({mix(83,217,onShelf)} {mix(117,118,onShelf)-10*Math.sin(Math.PI*onShelf)}) scale({mix(1,.54,onShelf)})">
    <g transform="scale(1 .72)">{@render bowl()}</g>
    {#if thawed>0}<ellipse rx={57*thawed} ry={10*thawed} fill="#819f99" stroke="none" />{/if}
    {#each shrimp as s (s.i)}
      <g transform="translate({56*s.x*(.89+.11*thawed)} {12*s.y-3}) rotate({s.angle*.26+(s.i%3===0?166:0)}) scale(.59 .51)">
        {@render prawn(0)}
        <g opacity={1-thawed}><path d="M-23 -7 Q-13 -17 0 -12 L7 -8 L-1 -5 L-12 -3Z" fill="#d5ebe8" stroke="#b1cecb" stroke-width="1"/><g transform="translate(-9 -7) scale(.67)">{@render snowflake()}</g></g>
      </g>
    {/each}
    <ellipse rx="71" ry="15" cy="-4" fill="#cfe8e4" fill-opacity=".16" stroke="#809f9b" stroke-width="2" />
    <path d="M-58 -10 Q-39 -18 -19 -17 M-12 -17 l13 -.5" fill="none" stroke="#edf6ed" stroke-width="2" />
  </g>
  <!-- Hinge the refrigerator's own door about its original right jamb. -->
  <g transform="translate(276 60) matrix({1-4.41*shut} {-.35*shut} 0 1 0 0) translate(-276 -60)">
    {#if 1-4.41*shut>=0}
      <use href="#{id}-fridge" clip-path="url(#{id}-door)" />
    {:else}
      <path d="M276 60 L310 72 V184 L276 172Z" fill="#d5ded2" vector-effect="non-scaling-stroke" />
      <path d="M306 89 v22" fill="none" stroke="#667b73" stroke-width="3.6" vector-effect="non-scaling-stroke" />
    {/if}
  </g>
{/snippet}

{#snippet prepBoard()}<g transform="translate(0 -57) scale(1 1.37)">{@render board()}</g>{/snippet}

{#snippet halve()}
  {@render prepBoard()}
  <g transform="translate(163 66) scale(.46 .53)">{@render plate()}</g>
  {#each peppers as v, i (v.x)}
    {@const t = part(p,i*.48,i*.48+.48)}
    {@const score = ease(t,.06,.33)}
    {@const edge = i===0 ? mix(53,-48,score) : mix(-48,53,score)}
    {@const open = ease(t,.33,.50)}
    <g transform="translate({v.x} 129)">
      <clipPath id="{id}-rest{i}"><rect x={i===0?-48:edge} y="-35" width={101*(1-score)} height="70" /></clipPath>
      {#if score<1}<g clip-path="url(#{id}-rest{i})">{@render whole('pepper',v.color)}</g>{/if}
      {#each sides as side,h (side)}
        {@const lift = ease(t,.52+h*.215,.70+h*.215)}
        {@const cx = mix(-18,145+i*17+h*8-v.x,lift)}
        {@const cy = mix(side*19*open,64+h*4-129,lift)-21*Math.sin(Math.PI*lift)}
        <clipPath id="{id}-slit{i}{h}"><rect x={i===0?edge:-48} y={h?0:-35} width={101*score} height="35" /></clipPath>
        <g transform="translate(0 {side*(.65*score+19*open)})">
          {#if open<1}<g transform="scale(1 {1-open})" clip-path="url(#{id}-slit{i}{h})">{@render whole('pepper',v.color)}</g>{/if}
          {#if open>0}<g transform="scale(.80 {.56*open})">{@render pepperInterior(id,v.color,1)}</g>{/if}
        </g>
        {#if open>0}
          {#if t>.49+h*.215 && t<.725+h*.215}
            {@const grasp = ease(t,.49+h*.215,.52+h*.215)}
            {@const leave = ease(t,.70+h*.215,.725+h*.215)}
            <g transform="translate({cx+9*(1-grasp)+11*leave} {cy+2-16*(1-grasp)-15*leave}) scale(.46)" opacity={grasp-leave}>{@render spoon()}</g>
          {/if}
          <g transform="translate({cx} {cy}) scale({.73-.29*lift} {open*(.67-.27*lift)}) translate(20 0)">
            <clipPath id="{id}-pith{i}{h}"><rect x={h?-35:-62} y="-17" width="80" height="34" /></clipPath>
            <g clip-path="url(#{id}-pith{i}{h})">{@render core()}</g>
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  {#each peppers as v, i (v.x)}
    {@const t = part(p,i*.48,i*.48+.48)}
    {@const score = ease(t,.06,.33)}
    {@const x = v.x+(i===0?mix(53,-48,score):mix(-48,53,score))}
    {#if p>=i*.48 && t<.45}
      <g opacity={1-ease(t,.35,.45)}><ChefKnife transform="translate({x} {129-22*(1-ease(t,0,.06))-31*ease(t,.33,.50)}) rotate({i===0?-27:27}) scale({i===0?.61:-.61} .61) translate(48 22)" /></g>
    {/if}
  {/each}
{/snippet}

{#snippet onion()}<g transform="scale(1 .75) translate(-147 -116)">{@render peeledOnion()}</g>{/snippet}
{#snippet onionRing(i:number)}
  <g fill="#e1cfa0" stroke="#85704e" stroke-width="3.6"><ellipse rx="5.1" ry="16"/><ellipse rx="2.3" ry="10"/></g>
  <g fill="none" stroke={i%2?'#f7edc9':'#e9dfb6'} stroke-width="2.1"><ellipse rx="5.1" ry="16"/><ellipse rx="2.3" ry="10"/></g>
{/snippet}
{#snippet chorizo()}<g transform="scale(2.42 2.05)">{@render sausage('chorizo',0)}</g>{/snippet}
{#snippet round(i:number)}<g transform="scale(.75 1.8)">{@render coin(i)}</g>{/snippet}

{#snippet slicedPeppers(t:number,x:number,color:number)}
  {@const run = 5*t}
  {@const n = Math.min(4,Math.floor(run))}
  {@const f = run-n}
  {#each sides as side,h (side)}
    {@const cy = 129+side*19.65}
    {@const contact = .03+.66*(cy+11-92)/75}
    {@const count = Math.min(5,n+Number(f>=contact))}
    <g transform="translate({x} {cy})">
      <clipPath id="{id}-half{color}{h}"><rect x={edges[count]} y="-21" width={48-edges[count]} height="43" /></clipPath>
      {#if count<5}<g clip-path="url(#{id}-half{color}{h})"><g transform="scale(.80 .56)">{@render pepperInterior(id,color,1)}</g></g>{/if}
      {#each edges.slice(1) as right,j (right)}
        {#if j<count || count===5}
          {@const last = j===5}
          {@const release = ease(run,Math.min(j,4)+contact,Math.min(j,4)+contact+.16)}
          {@const dx = last?3*release:-2.7*(Math.max(0,count-j-1)+release)}
          {@const size = .64+.36*Math.sin(Math.PI*(j+.5)/6)}
          <g transform="translate({(right+edges[j])/2+dx} {2*release}) scale({(.49+.51*release)*size} {size})">
            <path d="M-3 -14 Q4 -12 6 -4 Q8 6 -2 14 L-5 12 Q2 5 1 -2 Q1 -9 -6 -11Z" fill={color?'#dc5c42':'#6e9950'} stroke={color?'#944633':'#46693b'} stroke-width="1.2"/>
            <path d="M-4 -11 Q7 -4 1 6" fill="none" stroke={color?'#ffab80':'#b4d078'} stroke-width="1.5"/>
          </g>
        {/if}
      {/each}
    </g>
  {/each}
{/snippet}

{#snippet pepperKnife(t:number,x:number)}
  {#if t>0 && t<1}
    {@const run = 5*t}
    {@const n = Math.min(4,Math.floor(run))}
    {@const f = run-n}
    {@const tipY = 92+75*(part(f,.03,.69)-ease(f,.72,.92))}
    {@const bx = mix(edges[n+1],edges[n+2],ease(f,.82,1))}
    <g opacity={ease(t,0,.014)-ease(t,.98,1)}><ChefKnife transform="translate({x+bx} {tipY}) rotate(-104) scale(.49) translate(48 22)" /></g>
  {/if}
{/snippet}

{#if step===1}{@render thaw()}
{:else if step===2}{@render halve()}
{:else if step===3}
  {@render prepBoard()}
  <g transform="translate(99 78) scale(.91)"><Slices progress={part(p,.01,.23)} whole={onion} section={onionRing} count={5} knife={p<.23} /></g>
  {#each peppers as v,i (v.x)}{@render slicedPeppers(part(p,.24+i*.235,.47+i*.235),v.x,v.color)}{/each}
  <g transform="translate(223 79) scale(1 .91)"><Slices progress={part(p,.72,.97)} whole={chorizo} section={round} count={6} knife={p>=.72 && p<.97} /></g>
  {#each peppers as v,i (v.x)}{@render pepperKnife(part(p,.24+i*.235,.47+i*.235),v.x)}{/each}
{/if}
