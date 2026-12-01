<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { board, bowl, part, ease, mix } from './ZucchiniKitchen.svelte';
  import { mango, cheek, pile, die } from './MangoChowFood.svelte';
  let {step, progress:p}: {step:number;progress:number} = $props();
  const id = $props.id();
  const skinRows = [[-30,13,-41,50],[-17,13,-55,58],[-4,13,-58,58],[9,13,-55,56],[22,10,-28,43]];
  const edges = [[-29,-9,10,31],[-57,-34,-11,11,34,58]];
  const rind = ['#d7803c','#ad6740','#8c8d49','#90a34c','#b09d48'];
</script>

<defs>
  <linearGradient id="{id}-blush" gradientUnits="userSpaceOnUse" x1="-52" x2="53" y1="-12" y2="10">
    <stop stop-color="#c45145"/><stop offset=".31" stop-color="#df9046"/><stop offset=".64" stop-color="#b5b54f"/><stop offset="1" stop-color="#7fa456"/>
  </linearGradient>
  <clipPath id="{id}-cheek"><path d={cheek}/></clipPath>
</defs>

{#if step===1}
  {@const t = part(p,.07,.87)*5}
  {@const k = Math.min(4,Math.floor(t))}
  {@const f = t-k}
  {@render board()}
  <g transform="translate(144 115) scale(1.34)">
    {@render mango()}
    <g clip-path="url(#{id}-cheek)">
      {#each skinRows as [y,h,left,right],i (y)}
        {@const sweep = ease(t-i,.07,.74)}
        {@const edge = sweep===0 ? -58 : mix(left,right,sweep)}
        <rect x={edge} {y} width={sweep===1 ? 0 : 58-edge} height={h+.1} fill="url(#{id}-blush)" stroke="none" />
        {#each [0,1,2,3,4,5] as n (n)}
          {@const x = -50+19*n+(i%2)*5}
          {#if sweep<1 && x>=edge}<circle cx={x} cy={y+4+(n%3)} r=".95" fill="#f2cb76" stroke="none" />{/if}
        {/each}
      {/each}
    </g>
    <path d={cheek} fill="none" stroke="#96682d" stroke-width="1.7" />
    {#each skinRows as [y,h,left,right],i (y)}
      {@const sweep = ease(t-i,.07,.74)}
      {@const fall = ease(t-i,.74,1)}
      {#if sweep>0}
        {@const x = mix(mix(left,right,sweep),88+(i%3)*5,fall)}
        {@const yy = mix(y+h/2,9+i*3,fall)}
        <g transform="translate({x} {yy}) rotate({-4-2*i*fall}) scale({Math.min(1,sweep*3)} 1)">
          <path d="M0 0 Q-8 -10 -18 -3 T-37 0 Q-42 -3 -46 1 Q-40 7 -32 5 T-16 3 Q-7 -3 -1 5Z" fill={rind[i]} stroke="#986735" stroke-width="1.2" />
          <path d="M-36 2 q7 3 14 -1" fill="none" stroke="#f1c36d" stroke-width="1.7" />
        </g>
      {/if}
    {/each}
    {#if t<5}
      {@const lift = ease(f,.76,.98)}
      {@const [y,h,left,right] = skinRows[k]}
      {@const next = skinRows[Math.min(k+1,4)]}
      {@const sx = mix(mix(left,right,ease(f,.07,.74)),next[2],lift)}
      <g transform="translate({sx+3} {mix(y+h/2,next[0]+next[1]/2,lift)-10*Math.sin(Math.PI*lift)-18*(1-ease(p,0,.07))}) rotate(76) scale(1.13)" opacity={1-ease(t,4.76,5)}>{@render peeler()}</g>
    {/if}
  </g>
{:else}
  {@const cut = part(p,.05,.62)*6}
  {@const k = Math.min(5,Math.floor(cut))}
  {@const beat = cut-k}
  {@const tilt = ease(p,.63,.77)}
  {@const angle = tilt*.30}
  {@const dx = 41*tilt}
  {@const dy = -49*tilt}
  <g transform="translate(230 141) scale(.98)">{@render bowl()}</g>
  <g transform="translate({96+dx} {111+dy}) rotate({angle*180/Math.PI}) translate(-96 -111)" opacity={1-ease(p,.88,.99)}>
    <g transform="translate(-10 16) scale(.71 .84)">{@render board()}</g>
  </g>
  <!-- Split the cheek in two perpendicular directions. Each cell is a window onto
       the same fruit, not a smaller duplicate; only finished cuts acquire a gap. -->
  {#each pile as pos,i (pos)}
    {@const r = Math.floor(i/5)}
    {@const c = i%5}
    {@const x0 = edges[1][c]}
    {@const x1 = edges[1][c+1]}
    {@const y0 = edges[0][r]}
    {@const y1 = edges[0][r+1]}
    {@const cx = (x0+x1)/2}
    {@const cy = (y0+y1)/2}
    {@const ox = cx-3*((c<1?ease(cut,2.50,2.82):0)+(c<2?ease(cut,3.50,3.82):0)+(c<3?ease(cut,4.50,4.82):0)+(c<4?ease(cut,5.50,5.82):0))}
    {@const oy = cy-3*((r<1?ease(cut,.50,.82):0)+(r<2?ease(cut,1.50,1.82):0))}
    {@const toss = ease(p,.726+.012*(4-c)+.014*r,.866+.012*(4-c)+.014*r)}
    {@const tumble = ease(toss,.12,.87)}
    <defs><clipPath id="{id}-cell-{i}"><rect x={x0} y={y0} width={x1-x0} height={y1-y0}/></clipPath></defs>
    <g transform="translate({mix(96+dx+ox*Math.cos(angle)-oy*Math.sin(angle),230+.98*pos[0],toss)} {mix(111+dy+ox*Math.sin(angle)+oy*Math.cos(angle),141+.98*pos[1],toss)-13*Math.sin(Math.PI*toss)}) rotate({angle*180/Math.PI*(1-toss)+25*Math.sin(Math.PI*toss)})">
      {#if tumble<1}
        <g transform="translate({-cx} {-cy})" clip-path="url(#{id}-cell-{i})" opacity={1-tumble}>
          {@render mango()}
          <g clip-path="url(#{id}-cheek)" stroke="#e29428" stroke-width="2">
            {#if r<2 && cut>=r+.50}<path d="M{x0} {y1-1} H{x1}"/>{/if}
            {#if c<4 && cut>=2+c+.50}<path d="M{x1-1} {y0} V{y1}"/>{/if}
          </g>
        </g>
      {/if}
      {#if tumble>0}<g opacity={tumble} transform="scale(.98)">{@render die(i)}</g>{/if}
    </g>
  {/each}
  {#if p<.675}
    {@const contact = ease(beat,.12,.5)-ease(beat,.58,.91)}
    {@const out = ease(p,.62,.675)}
    {#if k<2}
      <ChefKnife transform={`translate(${96+mix(-20,25,ease(beat,.15,.50))} ${111+edges[0][k+1]-27*(1-contact)}) scale(1.12)`}/>
    {:else}
      <g opacity={1-out}><ChefKnife transform={`translate(${99+edges[1][k-1]} ${111-28*(1-contact)-25*out}) rotate(-90) scale(.90)`}/></g>
    {/if}
  {/if}
{/if}
