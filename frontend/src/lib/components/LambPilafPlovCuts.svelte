<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { roast, cube } from './BeefStewFood.svelte';
  import { prune } from './BigosFood.svelte';
  import { raisin } from './LambPilafPlovFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const edges=[76,118,157,197,242];
  const blocks=[0,1,2,3,4,5,6,7];
  const quarters=[0,1,2,3];
  const plums=[87,158,228];
</script>

{#snippet fat()}
  <path d="M80 103Q84 89 99 86Q117 81 136 85Q160 79 181 84Q215 79 232 94Q209 87 181 90Q162 86 136 91Q112 86 98 92Q87 95 80 103Z" fill="#f2dabe" stroke="#af8c7c" stroke-width="1.3"/>
  <path d="M94 90q13 -7 33 -4m19 -1q14 -4 27 -1m18 1q14 -3 25 1" stroke="#fff0d4" fill="none" stroke-width="1.8"/>
{/snippet}

{#if step===3}
  {@const trim=ease(p,.025,.195)}
  {@const away=ease(p,.195,.255)}
  {@const lengthCut=ease(p,.28,.43)}
  {@const split=ease(p,.43,.475)}
  {@const cuts=3*part(p,.48,.965)}
  {@const pass=Math.min(2,Math.floor(cuts))}
  {@const f=cuts-pass}
  <path d="M56 77H263Q270 77 272 85L293 156Q297 170 283 170H38Q25 170 29 157L48 84Q50 77 56 77Z" fill="#af7064"/>
  <path d="M57 83H260Q264 83 266 89L286 154Q288 162 279 162H42Q35 162 37 155L55 87Z" fill="#cb9583" stroke="#985f55" stroke-width="1.5"/>
  <rect x="260" y="146" width="17" height="6" rx="3" fill="#784c44" stroke="none"/>
  <defs>
    <g id="{id}-muscle">{@render roast()}<path d="M94 105q19 -9 36 -4q12 4 22 -2m-42 27q9 2 17 -4t21 -7m27 -15q8 4 19 1t20 -2" fill="none" stroke="#e9b39a" stroke-width="2.5"/></g>
    <clipPath id="{id}-attached"><rect x={79+156*trim} y="72" width="162" height="38"/></clipPath>
    <clipPath id="{id}-trimmed"><rect x="79" y="72" width={156*trim} height="38"/></clipPath>
  </defs>
  {#each blocks as b (b)}
    {@const col=b%4}
    {@const row=Math.floor(b/4)}
    {@const cx=(edges[col]+edges[col+1])/2}
    {@const cy=row?132:99}
    {@const release=Math.min(col,2)+(row?.70:.47)}
    {@const free=ease(cuts,release,release+.19)}
    {@const dx=mix(cx,[73,128,187,245][col],free)}
    {@const dy=mix(cy+(row?4:-4)*split,row?144:99,free)}
    <clipPath id="{id}-lamb{b}"><rect x={edges[col]} y={row?115:80} width={edges[col+1]-edges[col]} height="35"/></clipPath>
    <g transform="translate({dx} {dy})">
      {#if free<1}<g transform="translate({-cx} {-cy})" opacity={1-free}><use href="#{id}-muscle" clip-path="url(#{id}-lamb{b})"/></g>{/if}
      {#if free>0}<g transform="rotate({(b%3-1)*7}) scale(1.14)" opacity={free}>{@render cube(0)}</g>{/if}
    </g>
  {/each}
  {#if p<.275}
    {#if trim<1}<g clip-path="url(#{id}-attached)">{@render fat()}</g>{/if}
    <g transform="translate({-30*away} {-5*trim-18*away})" opacity={1-away}><g clip-path="url(#{id}-trimmed)">{@render fat()}</g></g>
    <g opacity={1-away}><ChefKnife transform="translate({79+156*trim} {100-12*Math.sin(Math.PI*trim)-7*trim-22*(1-ease(p,0,.025))}) scale(-.53 .53) translate(48 22)"/></g>
  {:else if p<.48}
    <g opacity={ease(p,.275,.28)-ease(p,.44,.475)}><ChefKnife transform="translate({77+165*lengthCut} {115-16*(1-ease(p,.275,.28))-19*split}) scale(-.53 .53) translate(48 22)"/></g>
  {:else}
    {@const x=mix(edges[pass+1],edges[Math.min(pass+2,3)],ease(f,.81,1))}
    {@const y=77+77*(part(f,.09,.70)-ease(f,.74,.91))}
    <g opacity={ease(p,.48,.49)-ease(p,.965,.995)}><ChefKnife transform="translate({x} {y}) rotate(-102) scale(.53) translate(48 22)"/></g>
  {/if}
  {#if p>.88}<g opacity={ease(p,.88,.96)} stroke="#775239" fill="none" stroke-width="1.5">
    <path d="M56 130v-4h34v4"/>
    <text x="73" y="122" text-anchor="middle" fill="#60422e" stroke="none" font-size="12" font-family="sans-serif">½″</text>
  </g>{/if}
{:else if step===11}
  {@const t=6*part(p,.035,.965)}
  {@const k=Math.min(5,Math.floor(t))}
  {@const f=t-k}
  {@render board()}
  <g transform="translate(248 49) scale(.51)">{@render bowl()}
    {#each [[-37,0],[-21,-4],[-8,2],[8,-4],[24,3],[39,-1]] as r,i (r)}<g transform="translate({r[0]} {r[1]}) rotate({(i-2)*14})">{@render raisin()}</g>{/each}
  </g>
  <defs><g id="{id}-plum">{@render prune()}</g></defs>
  {#each plums as cx,i (cx)}
    {@const sy=119+i%2*4}
    {@const halves=ease(t,i*2+.70,i*2+.92)}
    {#each quarters as q (q)}
      {@const r=Math.floor(q/2)}
      {@const c=q%2}
      {@const across=ease(t,i*2+1+(r?.7:.45),i*2+1+(r?.9:.65))}
      {@const seam=[-5,3,-2][i]}
      {@const turn=(c?1:-1)*(r?-1:1)*(9+5*((q+i)%4))*across}
      <clipPath id="{id}-fruit{i}-{q}"><rect x={c?seam:-24} y={r?1:-24} width={c?24-seam:24+seam} height={r?23:25}/></clipPath>
      <g transform="translate({cx+(c?1:-1)*(6+(i+q)%4)*across} {sy+(r?5:-5)*halves+((q+i)%3-1)*5*across}) scale(1.09) rotate({turn} {c?9:-9} {r?9:-9})">
        <g clip-path="url(#{id}-fruit{i}-{q})"><use href="#{id}-plum"/>
          <path d="M-19 1q11 -4 20 -2q10 -1 18 2l-1 2q-20 -2 -36 2Z" fill="#a16e72" stroke="none" opacity={halves}/>
          <path d="M{seam} -18q3 10 1 17q2 9 .4 19l-2 0q1 -16 -1 -26Z" fill="#b3847c" stroke="none" opacity={across}/>
        </g>
      </g>
    {/each}
  {/each}
  {@const cx=plums[Math.floor(k/2)]}
  {@const sy=119+Math.floor(k/2)%2*4}
  {@const draw=part(f,.08,.70)}
  {@const hor=k%2===0}
  <g opacity={ease(f,.01,.08)-ease(f,.76,.98)}><ChefKnife transform="translate({hor?cx-25+51*draw:cx+[-5,3,-2][Math.floor(k/2)]*1.09} {hor?sy+1:sy-30+60*draw}) {hor?'scale(-.44 .44)':'rotate(-105) scale(.58)'} translate(48 22)"/></g>
{/if}
