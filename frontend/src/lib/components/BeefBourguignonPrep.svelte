<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { root, rootShape, die } from './BeefBourguignonFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const edges=[-22,-13,-5,3,11,22];
  const strips=[0,1,2,3], chops=[0,1,2,3,4];
  const cols=[-52,-29,-10,10,29,52], rows=[-42,-13,13,42];
  const peelLanes=[-42,-30,-18,-6,6,18,30,42];
  const clove='M-21 1Q-19 -5 -12 -10Q-6 -15 -3 -20Q0 -17 0 -12Q11 -15 17 -8Q26 2 17 10Q11 16 -1 14Q-14 14 -21 5Z';
</script>

{#snippet baconSlab()}
  <path d="M143 106 Q144 100 154 99 L226 98 Q239 96 242 103 L245 135 Q245 142 238 144 L151 146 Q144 146 143 140Z" fill="#ca887b" stroke="#925949" stroke-width="1.7"/>
  <path d="M144 106 Q149 102 161 103 Q181 105 196 101 Q212 98 227 99 L239 100 L242 105 Q222 103 207 107 Q191 111 171 108 Q156 106 145 111Z" fill="#eed8bb" stroke="none"/>
  <path d="M144 116 Q159 110 174 114 T206 114 Q222 109 243 110 L243 114 Q223 113 207 118 T175 118 Q160 114 144 121Z M144 128 Q158 123 172 125 T201 126 Q222 121 244 122 L244 126 Q219 125 202 130 T171 130 Q157 128 144 133Z M145 139 Q160 134 178 137 T208 137 Q227 133 244 133 L244 137 Q228 137 209 141 T177 141 Q160 138 146 143Z" fill="#f3d9b8" stroke="none"/>
{/snippet}

{#snippet slices()}
  {@const g=4*part(p,.015,.47)}
  {@const b=3*part(p,.50,.96)}
  {@render board()}
  {#each [105,140] as y,r (y)}
    {@const contact=r?.69:.36}
    {@const done=Math.min(4,Math.max(0,Math.floor(g+1-contact)))}
    <g transform="translate(90 {y}) scale(.94 .81)">
      {#each chops as i (i)}
        {@const free=i<done||done===4}
        {@const split=free?ease(g,Math.min(i,3)+contact,Math.min(i,3)+contact+.16):0}
        <clipPath id="{id}-cl{r}-{i}"><rect x={edges[i]} y="-23" width={edges[i+1]-edges[i]} height="44"/></clipPath>
        <g transform="translate({-(4-i)*4.7*split} {2*(i%2)*split})">
          <g clip-path="url(#{id}-cl{r}-{i})"><path d={clove} fill="#ecddbb" stroke="#b4a07f" stroke-width="1.7"/><path d="M-15 5q6 -13 12 -15" fill="none" stroke="#fbf4df" stroke-width="2"/></g>
          {#if free && i<4}<ellipse cx={edges[i+1]-1} cy="0" rx={2.2*split} ry={i===0?8.2:11.5} fill="#faf1d8" stroke="#bea989" stroke-width="1"/>{/if}
        </g>
      {/each}
    </g>
  {/each}
  {#each strips as r (r)}
    {@const shift=strips.slice(r,3).reduce((sum,j)=>sum+ease(b,j+.75,j+.99),0)}
    {@const bottom=[149,134,124,114][r]}
    {@const top=[134,124,114,94][r]}
    {@const cut=r<3?ease(b-r,.09,.75):0}
    <clipPath id="{id}-bacon{r}"><rect x="139" y={top} width="111" height={bottom-top}/></clipPath>
    <g transform="translate({1.6*shift} {5.9*shift})"><g clip-path="url(#{id}-bacon{r})">
      {@render baconSlab()}
      {#if cut>0}<path d="M243 {top+.65}H{mix(243,143,cut)}" stroke="#995f52" stroke-width="1.1" fill="none"/>{/if}
    </g></g>
  {/each}
  {#if p<.495}
    {@const k=Math.min(3,Math.floor(g))}
    {@const f=g-k}
    {@const ty=f<.36?mix(68,109,ease(f,.04,.36)):f<.69?mix(109,145,part(f,.36,.69)):mix(145,68,ease(f,.72,.95))}
    <g opacity={1-ease(p,.47,.495)}><ChefKnife transform="translate({90+.94*mix(edges[k+1],edges[Math.min(k+2,4)],ease(f,.94,1))} {ty}) rotate(-100) scale(.46) translate(48 22)"/></g>
  {:else if p<.99}
    {@const k=Math.min(2,Math.floor(b))}
    {@const f=b-k}
    {@const sweep=ease(f,.09,.75)}
    <g opacity={ease(p,.495,.515)-ease(p,.96,.99)}><ChefKnife transform="translate({mix(243,143,sweep)+100*ease(f,.82,1)} {134-10*k-24*(1-ease(f,0,.09)+ease(f,.77,.93))}) rotate(-8) scale(.54) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet peelRoot()}
  {@const clock=8*part(p,.02,.94)}
  {@const k=Math.min(7,Math.floor(clock))}
  {@const f=clock-k}
  {@render board()}
  <g transform="translate(150 119) scale(1.32 1.08)">
    {@render root(false)}
    {#each peelLanes as x,j (x)}
      {@const sweep=ease(clock-j,.10,.75)}
      {@const top=-42+85*sweep}
      {#if sweep<1}<clipPath id="{id}-skin{j}"><rect x={x-6.15} y={top} width="12.3" height={44-top}/></clipPath><g clip-path="url(#{id}-skin{j})">{@render root(true)}</g>{/if}
      {#if sweep>.02}
        {@const drop=ease(clock-j,.73,.96)}
        <g transform="translate({mix(x,52+(j%3)*10,drop)} {mix(Math.min(36,top),10+j*3,drop)}) rotate({-11+48*drop+j%3*8}) scale(1 {sweep*.85})"><path d="M-4 -1q6 5 1 11q-5 5 -1 10q6 7 11 2q-5 0 -6 -6q-1 -2 2 -7q3 -7 -1 -11Z" fill="#b79b74" stroke="#927650" stroke-width="1"/><path d="M1 1q3 4 -.4 11" fill="none" stroke="#d8c6a0"/></g>
      {/if}
    {/each}
    {#if p<.99}<g transform="translate({mix(peelLanes[k],peelLanes[Math.min(k+1,7)],ease(f,.8,1))} {-42+83*ease(f,.10,.75)-83*ease(f,.78,1)-12*(1-ease(p,.015,.04))}) rotate(-12) scale(.8)" opacity={1-ease(p,.94,.99)}>{@render peeler()}</g>{/if}
  </g>
{/snippet}

{#snippet cubeRoot()}
  {@const clock=6*part(p,.03,.95)}
  {@const pass=Math.min(5,Math.floor(clock))}
  {@const f=clock-pass}
  {@const horizontal=pass<2}
  {@const returnStroke=ease(f,.76,1)}
  {@const crossStart=150+1.32*cols[1]}
  {@const horizontalY=119+1.08*(pass===0?rows[1]:rows[2]+3)}
  {@const tipX=horizontal?mix(mix(80,220,ease(f,.10,.74)),pass===0?80:crossStart,returnStroke):150+1.32*mix(cols[pass-1],cols[Math.min(pass,4)],returnStroke)}
  {@const tipY=horizontal?mix(horizontalY-17*(1-ease(f,.01,.10)),pass===0?119+1.08*(rows[2]+3)-17:66,returnStroke)-12*Math.sin(Math.PI*returnStroke):mix(66,174,part(f,.12,.73))-108*returnStroke}
  {@const angle=horizontal?-177+(pass?85*returnStroke:0):-92}
  {@render board()}
  <g transform="translate(150 119) scale(1.32 1.08)">
    <defs><clipPath id="{id}-inside"><path d={rootShape}/></clipPath></defs>
    {#each [0,1,2] as r (r)}
      {@const gapY=(r>0?3*ease(clock,.74,.98):0)+(r===2?3*ease(clock,1.74,1.98):0)}
      {@const contact=.12+.61*(119+1.08*(rows[r+1]+gapY)-66)/108}
      {#each chops as c (c)}
        {@const free=ease(clock,2+Math.min(c,3)+contact,2+Math.min(c,3)+contact+.16)}
        {@const edge=(c===0 || c===4) && r!==1}
        {@const cx=(cols[c]+cols[c+1])/2+(c===0?2:c===4?-2:0)}
        {@const cy=(rows[r]+rows[r+1])/2+(1-r)*(edge?9:5)}
        <g transform="translate({(c-2)*4*free} {gapY+((r-1)*2+c%2)*free})">
          {#if free<1}
            <clipPath id="{id}-piece{r}-{c}"><rect x={cols[c]} y={rows[r]} width={cols[c+1]-cols[c]} height={rows[r+1]-rows[r]}/></clipPath>
            <g clip-path="url(#{id}-piece{r}-{c})" opacity={1-free}>{@render root(false)}
              <g clip-path="url(#{id}-inside)" fill="none" stroke="#ad9875" stroke-width="1.5">
                {#if r<2 && clock>r+.10}<path d="M-54 {rows[r+1]-.6} H{mix(-54,54,ease(clock-r,.10,.74))}"/>{/if}
                {#if c<4 && clock>2+c+.12}<path d="M{cols[c+1]-.6} -46 V{mix(-46,48,part(clock-2-c,.12,.73))}"/>{/if}
              </g>
            </g>
          {/if}
          {#if free>0}<g transform="translate({cx} {cy}) rotate({((c*7+r*3)%17-8)*free}) scale({edge?.84:1} {edge?.86:1.04})" opacity={free}>{@render die()}</g>{/if}
        </g>
      {/each}
    {/each}
  </g>
  {#if p<.99}<g opacity={1-ease(p,.95,.99)}><ChefKnife transform="translate({tipX} {tipY}) rotate({angle}) scale(.45) translate(48 22)"/></g>{/if}
{/snippet}

{#if step===7}{@render slices()}{:else if step===19}{@render peelRoot()}{:else if step===20}{@render cubeRoot()}{/if}
