<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import Dice from './ShakshukaDice.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { whole, pepperInterior, shower, towel } from './RatatouilleFood.svelte';
  import { core, spoon } from './StuffedPepperFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { floret } from './TofuStirFryFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  // The cut ends of the branchlets meet the top of the stalk.
  const branches = [
    { x: 128, y: 108, a: -54, size: .80, tx: 66, ty: 137 },
    { x: 136, y: 100, a: -25, size: 1.16, tx: 116, ty: 102 },
    { x: 151, y: 98, a: 12, size: 1.30, tx: 166, ty: 143 },
    { x: 166, y: 106, a: 49, size: 1.07, tx: 226, ty: 106 },
  ];
  const sides = [-1, 1];
  const trims = $derived(step === 2 ? part(p, .018, .50) * branches.length : 0);
  const splits = $derived(step === 2 ? part(p, .52, .96) * 3 : 0);
</script>

{#snippet broccoli()}
  {@const discard = step === 2 ? ease(p,.47,.61) : 0}
  {#if discard < 1}
    <g transform="translate({-22*discard} {-90*discard}) rotate({-17*discard} 146 129)" opacity={1-discard}>
      <path d="M125 142 Q138 131 137 117 L126 109 131 105 141 112 139 103 145 99 150 113 155 102 161 105 158 117 168 112 172 117 Q156 125 146 144 L138 150Z" fill="#9fbc73" stroke="#63854f" stroke-width="1.7" />
      <path d="M133 143 Q144 133 146 118 M141 143 L151 128" stroke="#d5e0a4" stroke-width="2.3" fill="none" />
    </g>
  {/if}
  {#each branches as b, i (b.x)}
    {@const release = ease(trims,i+.50,i+.91)}
    {@const split = i > 0 ? ease(splits,i-1+.52,i-1+.92) : 0}
    <g transform="translate({mix(b.x,b.tx,release)} {mix(b.y,b.ty,release)-6*Math.sin(Math.PI*release)}) rotate({b.a*(1-release)}) scale({b.size})">
      {#if i === 0 || split === 0}
        {@render floret()}
      {:else}
        {#each sides as side (side)}
          <clipPath id="{id}-branch-{i}-{side}"><rect x={side===-1?-24:0} y="-26" width="24" height="42" /></clipPath>
          <g transform="translate({side*5*split} {side*2*split}) rotate({side*9*split} 0 7)"><g clip-path="url(#{id}-branch-{i}-{side})">{@render floret()}</g></g>
        {/each}
      {/if}
    </g>
  {/each}
{/snippet}

{#snippet sink()}
  <path d="M47 86 Q49 79 60 79 H253 Q264 79 266 89 L286 152 Q289 166 275 168 H45 Q31 166 35 153Z" fill="#91a8aa" />
  <path d="M56 88 H254 L273 153 H45Z" fill="#c1d5d1" stroke="#7c999a" />
  <ellipse cx="219" cy="144" rx="13" ry="5" fill="#8ba4a3" stroke="#6e8789" /><path d="m209 143 19 1 m-17 2 14 .7" stroke="#5d7376" stroke-width="1.2" />
{/snippet}

{#if step === 1}
  {@const wet = ease(p,.08,.60)}
  {@const turn = Math.sin(ease(p,.12,.76)*Math.PI*2)}
  {@render sink()}
  <g transform="translate({160+8*turn} 111) rotate({13*turn}) scale(1.13) translate(-149 -111)">
    {@render broccoli()}
    <g opacity={wet} fill="#b4e2e4" stroke="#578994" stroke-width=".9"><path d="M126 99 q-6 7 -2 8 q6 1 2 -8Z M147 86 q-5 7 -1 8 q5 -1 1 -8Z M166 103 q-4 5 0 6 q3 -1 0 -6Z M144 128 q-4 5 -1 6 q5 0 1 -6Z" /></g>
  </g>
  {@render shower(138+39*ease(p,.12,.67),34,43,ease(p,.03,.13)-ease(p,.72,.86))}
  {#each [0,1,2,3] as i (i)}
    {@const drop = (p*3+i*.24)%1}
    <ellipse cx={145+i*9+3*Math.sin(drop*4+i)} cy={127+24*drop} rx="1.5" ry="2.2" fill="#9acdd4" stroke="none" opacity={(ease(p,.16,.3)-ease(p,.75,.93))*(1-drop)} />
  {/each}
{:else if step === 2}
  {@render board()}{@render broccoli()}
  {#if p <= .515}
    {@const index = Math.min(3,Math.floor(trims))}
    {@const b = branches[index]}
    {@const f = trims-index}
    {@const down = ease(f,.05,.50)-ease(f,.55,.88)}
    {@const next = branches[Math.min(index+1,3)]}
    {@const move = ease(f,.78,1)}
    {@const endX = (v:typeof b) => v.x-13*v.size*Math.sin(v.a*Math.PI/180)}
    {@const endY = (v:typeof b) => v.y+13*v.size*Math.cos(v.a*Math.PI/180)}
    <ChefKnife transform={`translate(${mix(endX(b),endX(next),move)} ${mix(endY(b),endY(next),move)-28*(1-down)}) rotate(-15) scale(.61)`} />
  {:else if p < .975}
    {@const index = Math.min(2,Math.floor(splits))}
    {@const b = branches[index+1]}
    {@const next = branches[Math.min(3,index+2)]}
    {@const f = splits-index}
    {@const down = ease(f,.04,.52)-ease(f,.6,.87)}
    {@const move = ease(f,.8,1)}
    <ChefKnife transform={`translate(${mix(b.tx,next.tx,move)+6} ${mix(b.ty,next.ty,move)-29*(1-down)}) rotate(-90) scale(.83)`} />
  {/if}
{:else if step === 3}
  {@const score = ease(p,.075,.33)}
  {@const blade = 54-102*score}
  {@const open = ease(p,.33,.51)}
  {@render board()}
  <g transform="translate(261 114) scale(.48 .65)">{@render plate()}</g>
  <g transform="translate(145 117) scale(1.05)">
    <clipPath id="{id}-rest"><rect x="-48" y="-36" width={102*(1-score)} height="74" /></clipPath>
    {#if score<1}<g clip-path="url(#{id}-rest)">{@render whole('pepper',1)}</g>{/if}
    {#each sides as side,h (side)}
      {@const take = ease(p,.53+h*.20,.72+h*.20)}
      <clipPath id="{id}-slit-{h}"><rect x={blade} y={h?0:-38} width={102*score} height="38" /></clipPath>
      <g transform="translate(0 {side*(.8*score+23*open)})">
        {#if open<1}<g transform="scale(1 {1-open})" clip-path="url(#{id}-slit-{h})">{@render whole('pepper',1)}</g>{/if}
        {#if open>0}
          <g transform="scale(.93 {.72*open})">{@render pepperInterior(id,1,1)}</g>
          <g transform="translate({(119+h*7)*take} {(-6-side*23+h*5)*take-23*Math.sin(Math.PI*take)}) scale({.83-.31*take} {open*(.73-.21*take)})">
            <clipPath id="{id}-pith-{h}"><rect x={h?-36:-62} y="-19" width="80" height="40" /></clipPath>
            <g clip-path="url(#{id}-pith-{h})">{@render core()}</g>
          </g>
          {#if take>0 && take<1}<g transform="translate({(119+h*7)*take-17} {(-6-side*23+h*5)*take-23*Math.sin(Math.PI*take)+5}) scale(.7)">{@render spoon()}</g>{/if}
        {/if}
      </g>
    {/each}
    {#if p<.48}<ChefKnife transform={`translate(${blade} ${-20*(1-ease(p,0,.075))-36*open}) scale(.70) translate(48 22)`} />{/if}
  </g>
{:else if step === 4}
  {@const nozzle = 105+111*ease(p,.20,.32)}
  {@render sink()}
  <path d="M51 108 H258 M49 118 H261 M46 129 H265 M43 140 H268" stroke="#91a8aa" fill="none" stroke-width="3" />
  {#each [105,216] as x,i (x)}
    {@const pat = part(p,.51+i*.21,.72+i*.21)}
    {@const down = ease(pat,.08,.42)-ease(pat,.60,.94)}
    {@const wet = ease(p,.07+i*.23,.17+i*.23)*(1-ease(pat,.42,.59))}
    <g transform="translate({x} 122) scale(.93 .78)">
      {@render pepperInterior(`${id}-wash-${i}`,1,1)}
      <g fill="#c1e6eb" stroke="#658e9a" stroke-width="1" opacity={wet}>
        <ellipse cx="-23" cy="-7" rx="3.3" ry="2.2" /><ellipse cx="3" cy="7" rx="3.6" ry="2.3" /><ellipse cx="26" cy="-1" rx="3" ry="2.1" />
      </g>
    </g>
    {#if pat>0 && pat<1}<g transform="translate({x} {122-29*(1-down)}) rotate(-6) scale(.88 .91)" opacity={ease(pat,0,.12)-ease(pat,.88,1)}>{@render towel(ease(pat,.42,.59))}</g>{/if}
  {/each}
  <path d="M39 22 Q60 11 {nozzle-38} 24" fill="none" stroke="#91a5a4" stroke-width="6" />
  {@render shower(nozzle,31,76,ease(p,.02,.08)-ease(p,.40,.48))}
{:else if step === 5}
  <g transform="translate(2 5) scale(.93)"><OnionPrep action="peel" progress={p} /></g>
{:else if step === 6}
  {@const push = ease(p,.49,.61)}
  {@const onion = ease(p,.61,.66)}
  {@render board()}
  {#if onion>0}<g opacity={onion}><OnionPrep action="dice" progress={part(p,.66,.99)} /></g>{/if}
  {#each sides as side,i (side)}
    {@const t = part(p,i*.24,.24+i*.24)}
    <g transform="translate({150+80*push} {122+side*22}) scale(.89 .68)">
      <Dice kind="pepper" red progress={t} knife={p>=i*.24 && p<.24+i*.24} />
    </g>
  {/each}
  {#if p>.48 && p<.63}
    <g opacity={ease(p,.48,.49)-ease(p,.61,.63)}><ChefKnife transform={`translate(${113+80*push} 123) rotate(-89) scale(.82)`} /></g>
  {/if}
{/if}
