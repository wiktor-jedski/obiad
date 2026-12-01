<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { leaf } from './RibollitaFood.svelte';
  import DrainBeans from './PorkCassouletFinish.svelte';
  import { shower } from './RatatouilleFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const edges=[-75,-52,-31,-10,11,32,53,76];
  const onionEdges=[-47,-37,-27,-17,-7,3,13,23,33,47];
</script>

{#snippet celery()}
  <path d="M-71 -4Q-41 -1 4 -4L65 -8Q75 -9 74 -1Q75 7 59 5Q15 1 -34 5Q-63 7 -72 4Q-76 1 -71 -4Z" fill="#b1c978" stroke="#778d50" stroke-width="1.7"/>
  <path d="M-69 0Q-30 3 12 -2L68 -5M-61 3Q-19 4 22 0l44 -2" fill="none" stroke="#e1e9ab" stroke-width="1.8"/>
{/snippet}
{#snippet chopped(t:number,leaves:boolean)}
  {@const time=6*part(t,.035,.92)}
  {@const n=Math.min(5,Math.floor(time))}
  {@const f=time-n}
  {@const rows=leaves?[98,130,155]:[106,139]}
  {@render board()}
  <defs>
    {#each rows as y,r (y)}<g id="{id}-whole{r}">
      {#if leaves}<g transform="scale(.99 .58)">{@render leaf(r)}</g>
      {:else if r===0}{@render celery()}
      {:else}<g transform="translate(-72 0) scale(1.02 .95)">{@render carrot()}</g>{/if}
    </g>{/each}
  </defs>
  {#each rows as y,r (y)}
    {@const contact=.08+.59*(y+(leaves?9:5)-72)/98}
    {#each edges.slice(1) as right,j (right)}
      {@const release=ease(time,Math.min(j,5)+contact,Math.min(j,5)+contact+.20)}
      <clipPath id="{id}-cell{r}-{j}"><rect x={edges[j]} y="-24" width={right-edges[j]} height="50"/></clipPath>
      <g transform="translate({155+(j-6)*6*release} {y+(leaves?((r+j)%2?1.7:-1.7):((r+j)%2?2:-2))*release})">
        <g clip-path="url(#{id}-cell{r}-{j})"><use href="#{id}-whole{r}"/></g>
        {#if !leaves && j<6 && release>0}
          {#if r===0}<path d="M{right-1} -3.2q2 2 3 0l-.4 5q-1 2 -2.6 .1Z" fill="#e2e8ad" stroke="#8c9f69" stroke-width=".85" opacity={release}/>
          {:else}<ellipse cx={right-.4} rx="1.7" ry={2.2+j*1.6} fill="#ffb765" stroke="#bd763c" stroke-width="1" opacity={release}/>{/if}
        {/if}
      </g>
    {/each}
  {/each}
  {#if t>0 && t<.99}<g opacity={ease(t,0,.03)-ease(t,.93,.99)}>
    <ChefKnife transform="translate({155+mix(edges[n+1],edges[Math.min(6,n+2)],ease(f,.80,1))} {72+98*(part(f,.08,.67)-ease(f,.69,.89))}) rotate(-98) scale(.49) translate(48 22)"/>
  </g>{/if}
{/snippet}
{#snippet bulb()}
  <!-- The bulb is on its side so every cross-cut exposes a ring, not a dice. -->
  <path d="M-45 0Q-42 -6 -37 -8C-35 -20 -21 -30 -5 -29C13 -30 29 -21 35 -11Q39 -6 46 -6L45 -1Q37 .5 35 6C27 26 10 32 -9 30C-23 29 -35 20 -38 9Q-41 4 -45 4Z" fill="#904970" stroke="#653953" stroke-width="2"/>
  <path d="M-39 1Q-9 -32 34 -7M-39 3Q-9 -15 32 -4M-38 5Q-9 20 32 2M-34 12Q-10 34 27 13" fill="none" stroke="#bb7598" stroke-width="1.8"/><path d="m-43 -1 -4 -3m4 5 -4 1" fill="none" stroke="#745346"/>
{/snippet}
{#snippet redSlices()}
  {@const time=8*part(p,.035,.94)}
  {@const n=Math.min(7,Math.floor(time))}
  {@const f=time-n}
  {@render board()}
  <defs><g id="{id}-bulb">{@render bulb()}</g></defs>
  {#each onionEdges.slice(1) as edge,j (edge)}
    {@const mid=(edge+onionEdges[j])/2}
    {@const radius=30*Math.sqrt(Math.max(.04,1-(mid/45)**2))}
    {@const stroke=Math.min(7,j)}
    {@const cutRadius=30*Math.sqrt(Math.max(.04,1-(onionEdges[stroke+1]/45)**2))}
    {@const hit=.12+.48*(40+cutRadius)/80}
    {@const fall=ease(time,stroke+hit,stroke+hit+.22)}
    {@const cx=184+mid+(j-8)*12*fall}
    {@const cy=122+((j%3)-1)*5*fall}
    {#if fall<1}<clipPath id="{id}-bulb{j}"><rect x={onionEdges[j]-Number(j===0)*2} y="-38" width={edge-onionEdges[j]+Number(j===0)*2} height="77"/></clipPath>
      <g transform="translate({cx-mid} {cy})" opacity={1-fall}><use href="#{id}-bulb" clip-path="url(#{id}-bulb{j})"/></g>{/if}
    {#if fall>0}<g transform="translate({cx} {cy}) rotate({-4+4*(j%3)})" opacity={fall}>
      <ellipse cx="1.5" rx={3+4.4*fall} ry={radius} fill="#9f5682" stroke="#7c4067" stroke-width="1.5"/>
      <ellipse rx={3+4.4*fall} ry={radius} fill="#f0d7e5" stroke="#a95d8a" stroke-width="1.4"/>
      {#each [.36,.71] as s (s)}<ellipse rx={(3+4.4*fall)*s} ry={radius*s} fill="none" stroke="#bd83a5" stroke-width="1.3"/>{/each}
    </g>{/if}
  {/each}
  {#if p<.99}<g opacity={1-ease(p,.94,.99)}><ChefKnife transform="translate({184+mix(onionEdges[n+1],onionEdges[Math.min(8,n+2)],ease(f,.81,1))} {82+80*(part(f,.12,.60)-ease(f,.67,.87))}) rotate(-98) scale(.56) translate(48 22)"/></g>{/if}
{/snippet}

{#if step===1}
  {@const focus=ease(p,.38,.50)}
  <g transform="translate({mix(-1,-6,focus)} {mix(1,-8,focus)}) scale({mix(.86,.43,focus)})"><OnionPrep action="dice" progress={part(p,.015,.375)}/></g>
  <g transform="translate({mix(191,26,focus)} {mix(89,25,focus)}) scale({mix(.40,.90,focus)})">{@render chopped(part(p,.49,.98),false)}</g>
{:else if step===6}
  {@const rinse=ease(p,.535,.615)-ease(p,.86,.93)}
  <DrainBeans step={14} progress={part(p,0,.56)}/>
  {@render shower(184,40,58,rinse)}
  {#each [-23,-8,8,21] as dx,i (dx)}
    {@const phase=(p*8+i*.23)%1}
    <path d="M{179+dx} {145+16*phase}l{dx*.04} 4" fill="none" stroke="#99c9ce" stroke-width="2.6" opacity={rinse*Math.sin(Math.PI*phase)}/>
  {/each}
{:else if step===10}{@render chopped(p,true)}
{:else if step===11}{@render redSlices()}{/if}
