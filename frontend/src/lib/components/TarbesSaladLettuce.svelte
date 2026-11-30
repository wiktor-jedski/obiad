<svelte:options namespace="svg" />

<script lang="ts">
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { leaf, lettuceHead, leaves, wetMark, basket } from './TarbesSaladFood.svelte';
  let { step, progress: t }: {step: number; progress: number} = $props();
  const id = $props.id();
  const xs = [62,158,254];
  const tornEdges = [
    'M-48 -43 H-13 L-9 -29 L-15 -19 L-9 -12 L-12 -7 L-8 -3 L-15 4 L-10 11 L-15 28 H-48Z',
    'M-13 -43 H13 L11 -29 L16 -21 L10 -15 L15 -8 L9 -1 L13 5 L9 12 L14 28 H-15 L-10 11 L-15 4 L-8 -3 L-12 -7 L-9 -12 L-15 -19 L-9 -29Z',
    'M13 -43 H48 V28 H14 L9 12 L13 5 L9 -1 L15 -8 L10 -15 L16 -21 L11 -29Z',
  ];
  const grit = [[-.67,-.25],[-.34,.1],[.14,.42],[.46,-.1],[.71,.14],[-.11,-.37],[.18,.03],[.36,-.4],[-.47,.36],[.57,.23]];
</script>

{#snippet washing()}
  {@const time = part(t,.015,.96)*3}
  {@const pass = Math.min(2,Math.floor(time))}
  {@const f = time-pass}
  {@const dip = ease(f,.025,.27)-ease(f,.64,.85)}
  {@const moving = pass<2 ? ease(f,.71,1) : 0}
  {@const x = xs[pass] + 96*moving + 6*Math.sin(f*12)*dip}
  {@const y = 81 + 52*dip - 13*Math.sin(moving*Math.PI)}
  {#each xs as cx,i (cx)}
    {@const agitate = ease(time,i+.23,i+.51)}
    {@const settle = ease(time,i+.54,i+1.01)}
    <g transform="translate({cx} 133) scale(.645 .85)">
      {@render bowl()}
      <ellipse rx="63" ry="14" fill="#9ccbd0" stroke="#80a6a6" stroke-width="1.3" />
      <ellipse rx="62" ry="13" fill="#ab986f" stroke="none" opacity={agitate*(.48-i*.16)} />
      <path d="M-48 -1 q9 -4 17 -4 m49 10 q15 -1 22 -4" stroke="#e1eee0" fill="none" stroke-width="2" />
      {#each grit as g,j (g)}
        {#if j < 10-i*4}
          <ellipse cx={mix(g[0]*22,g[0]*73,agitate)} cy={mix(-4,g[1]*18+2,settle)} rx={2-.19*i} ry="1.45" fill="#6e6348" stroke="none" opacity={agitate} />
        {/if}
      {/each}
    </g>
  {/each}
  <g transform="translate({x} {y}) rotate({-14+9*dip*Math.sin(13*f)}) scale(.69)">
    {@render lettuceHead()}
    {#each grit as g,j (g)}
      <circle cx={g[0]*38} cy={g[1]*30} r="1.55" fill="#766644" stroke="none" opacity={1-ease(time,Math.floor(j/4)+.27,Math.floor(j/4)+.57)} />
    {/each}
  </g>
  {#if dip>.25}
    <path d="M{x-28} 135 Q{x} {140+dip*3} {x+26} 133" stroke="#cce5db" stroke-width="2.3" fill="none" opacity={dip} />
  {/if}
  <g transform="translate({x+8} {y-8}) rotate(-23) scale(.62)">{@render tongs(.04)}</g>
  {#if time>.65}
    {#each [-9,11] as d,j (d)}
      {@const fall = (f*3+.4*j)%1}
      {#if f>.7 || (pass===2 && f>=.8)}
        <ellipse cx={x+d} cy={y+16+fall*22} rx="1.6" ry="3" fill="#b1d8d7" stroke="none" opacity={(1-dip)*(1-fall)} />
      {/if}
    {/each}
  {/if}
{/snippet}

{#snippet segments(tear: number, turn: number, wet: number)}
  {#each [5,4,3,2,1,0] as r (r)}
    {@const f = part(tear*6-r)}
    {@const pull = ease(f,.08,.42)}
    {#each tornEdges as edge,c (edge)}
      {@const i = 3*r+c}
      {@const site = leaves[i]}
      {@const fall = ease(f,.3+.042*c,.87+.04*c)}
      {@const angle = turn+site.i*.08*Math.sin(turn*.5)}
      {@const xx = site.x*Math.cos(angle)-site.y*Math.sin(angle)}
      {@const yy = site.y*Math.cos(angle)+site.x*Math.sin(angle)}
      {@const center = (c-1)*25}
      {@const size = mix(.84,.59,fall)}
      {@const x = mix(145+(r-2.5)*2+(c-1)*8*pull+center*.84,160+xx*55,fall)}
      {@const y = mix(57+(2.5-r)*1.5+(c%2 ? 1 : -2)*pull,126+yy*13-6*(1-xx*xx),fall*fall)}
      <g transform="translate({x} {y}) rotate({(c-1)*8*pull*(1-fall)+fall*(site.angle+turn*180/Math.PI)}) scale({size} {size*(1-.38*fall)}) translate({-center} 0)">
        <g clip-path="url(#{id}-torn-{c})"><use href="#{id}-green" /></g>
        {#if i%3!==1 && wet>0}<g opacity={wet}>{@render wetMark(center,-4)}</g>{/if}
      </g>
    {/each}
  {/each}
{/snippet}

{#snippet strainer(turn = 0)}<g transform="translate(160 131)">{@render basket(turn)}</g>{/snippet}

{#snippet rinse()}
  {@const on = ease(t,.035,.15)-ease(t,.76,.88)}
  {@const shift = 29*Math.sin(part(t,.13,.8)*2*Math.PI)*on}
  <ellipse cx="160" cy="169" rx="120" ry="25" fill="#c6d3d0" stroke="#738e8f" />
  <ellipse cx="160" cy="169" rx="111" ry="19" fill="#829ea3" stroke="#667f83" />
  <path d="M78 152 V38 Q78 20 96 20 H123 V28 H96 Q86 28 86 38 V152Z" fill="#a8b9b8" stroke="#657a7a" />
  <ellipse cx="82" cy="153" rx="9" ry="3" fill="#9bafad" stroke="#667e7f" />
  <g transform="translate({shift} 0)">
  {#each [-37,-22,-9,4,20,37] as x,i (x)}
    {@const v = (t*3+.38*i)%1}
    <path d="M{160+x} {161+v*16} q-3 4 -.6 7 q4 1 .6 -7Z" fill="#a1d2d3" stroke="none" opacity={(ease(t,.17,.28)-ease(t,.84,.97))*Math.sin(v*Math.PI)} />
  {/each}
  {@render strainer()}
  {@render segments(1,0,ease(t,.06,.36))}
  </g>
  {@render shower(160,31,76,on)}
  {#if on>0}
    <path d="M149 119 q-5 -3 -5 -8 m17 6 4 -8 m-10 6 -1 -5" fill="none" stroke="#c2ecea" stroke-width="2.4" opacity={on*(.75+.25*Math.sin(t*56))} />
  {/if}
{/snippet}

{#snippet spinDry()}
  {@const cover = ease(t,.02,.22)-ease(t,.81,.97)}
  {@const spin = part(t,.22,.80)}
  {@const turn = ease(spin)*8*Math.PI}
  {@const pump = Math.pow(Math.sin(Math.PI*3*spin),2)}
  {@const wet = 1-ease(spin,.03,.93)}
  <path d="M74 127 Q75 164 93 178 Q159 198 227 178 Q245 163 246 127Z" fill="#d5e6df" fill-opacity=".68" stroke="#769796" />
  <ellipse cx="160" cy="178" rx={57*ease(spin,.07,.87)} ry={4.5*ease(spin,.07,.87)} fill="#85bdc8" stroke="none" />
  <g transform="translate(0 -5)">{@render strainer(turn)}{@render segments(1,turn,wet)}</g>
  {#each [-1,1] as side (side)}
    {#each [0,1,2,3,4] as n (n)}
      {@const f = (4*spin+.23*n)%1}
      <ellipse cx={160+side*(45+34*f)} cy={124+n*4-7*Math.sin(f*Math.PI)+9*f} rx="2.6" ry="1.4" fill="#9ad7e0" stroke="#6fa8b4" stroke-width=".8" opacity={Math.sin(spin*Math.PI)*wet*Math.sin(f*Math.PI)} />
    {/each}
  {/each}
  <path d="M75 132 Q81 166 94 177 Q160 195 226 177 Q239 165 245 132 M83 144 q4 16 11 22" fill="none" stroke="#a5c4c0" stroke-width="2.4" />
  <g transform="translate({160+64*(1-cover)} {116-64*(1-cover)}) rotate({-13*(1-cover)})">
    <path d="M-82 0 Q-76 -16 -34 -19 Q0 -29 34 -19 Q76 -16 82 0 Q77 20 0 20 Q-67 19 -82 0Z" fill="#ccded7" fill-opacity=".48" stroke="#6e9890" stroke-width="2.2" />
    <path d="M-82 0 Q0 32 82 0 v6 Q0 37 -81 6Z" fill="#739a8c" stroke="#537e70" />
    <ellipse rx="17" ry="7" cy="-10" fill="#92b1a3" stroke="#638777" />
    <path d="M-5 -11 v{-16+8*pump} h10 v{16-8*pump}Z" fill="#a9b5b0" stroke="#698279" />
    <g transform="translate(0 {-30+8*pump})"><path d="M-15 0 Q-14 -7 0 -7 Q14 -7 15 0 v4 Q0 10 -15 4Z" fill="#7eab87" stroke="#4a7259" /></g>
  </g>
{/snippet}

{#if step===4}{@render washing()}{:else}
  <defs>
    <g id="{id}-green">{@render leaf()}</g>
    {#each tornEdges as path,c (path)}<clipPath id="{id}-torn-{c}"><path d={path} /></clipPath>{/each}
  </defs>
  {#if step===5}{@render strainer()}{@render segments(part(t,.04,.94),0,1)}{:else if step===6}{@render rinse()}{:else if step===7}{@render spinDry()}{/if}
{/if}
