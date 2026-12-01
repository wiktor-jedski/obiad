<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oil } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { onions as onionDie } from './KaspressknodelCheeseDumplingsFood.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { kidney } from './CabbageAndMincedMeatCasseroleFood.svelte';
  import { aromatic, canLip, curry } from './KidneyBeanCurryFood.svelte';

  let { step, progress:p }: {step:number;progress:number}=$props();
  const onions=sites(39), aromatics=sites(36), foam=sites(24);
  const spoons=[{x:108,y:120,color:'#ad8046'},{x:137,y:112,color:'#c24d2f'},{x:165,y:124,color:'#89603b'},{x:174,y:120,color:'#89603b'}];
  const load=$derived(part(p,.01,step===5?.31:.37));
  const soft=$derived(step===5?ease(p,.42,.94):1);
  const turn=$derived(step===5?part(p,.44,.91):step===6?part(p,.31,.89):step===7?part(p,.63,.94):0);
  const coat=$derived(step===7?ease(turn,.1,.84):+(step>7));
  const spin=$derived(2*Math.PI*2*part(turn,.1,.87));
  const sway=$derived(.53*Math.sin(spin));
  const cos=$derived(Math.cos(sway)), sin=$derived(Math.sin(sway));
  const tomato=$derived(step===8?part(p,.01,.49):+(step>8));
  const beans=$derived(step===8?part(p,.49,.98):+(step>8));
  const boil=$derived(step===9?ease(p,.08,.91):step===10?1-.83*ease(p,.025,.32):step===11?.16:0);
  const reduction=$derived(step===10?ease(p,.23,.96):+(step===11));
  const heat=$derived(step===9?.77+.73*ease(p,.02,.39):step===10?1.50-1.05*ease(p,.025,.29):step===11?.45:.77);
</script>

{#snippet addBowl(rim:number)}
  {#if load<1}<g transform={tipPose(load,119,62,rim,71)}>{@render bowl()}</g>{/if}
{/snippet}

{#snippet onionLayer()}
  {#each onions as s (s.i)}
    {@const x=146+77*(s.x*cos-s.y*sin)}
    {@const y=120+21*(s.x*sin+s.y*cos)}
    <g transform={step===5?feedPose(load,119,62,43,s.x,s.y,s.i/38,x,y):`translate(${x} ${y})`}>
      <g transform="rotate({s.angle+19*sway}) scale(.9 {.82-.16*soft})">
        {@render onionDie(soft*(s.i%5===1?.79:.22+s.i%3*.065))}
        {#if coat>0}<path d="M-4 -2 L0 -5 L5 -3V3L1 5L-4 3Z" fill="#bd7036" stroke="#9b663b" stroke-width=".9" opacity={.83*coat}/>{/if}
      </g>
    </g>
  {/each}
{/snippet}

{#snippet aromaticLayer()}
  {#each aromatics as s (s.i)}
    {@const x=146+78*(-s.y*cos-s.x*sin)}
    {@const y=120+21*(-s.y*sin+s.x*cos)}
    <g transform={step===6?feedPose(load,119,62,37,s.x,s.y,s.i/35,x,y):`translate(${x} ${y})`}>
      <g transform="rotate({s.angle+16*sway})">{@render aromatic(s.i,coat)}</g>
    </g>
  {/each}
{/snippet}

{#snippet seasonBase()}
  <g opacity={1-coat}>
    {#each spoons as measure,i (measure)}
      {@const t=(p-.01-i*.153)/.160}
      {#if t>=0}
        {@render powder(t,measure.x,measure.y,measure.color,true)}
        {@const pile=ease(t,.47,.86)}
        {#if pile>0}<path transform="translate({measure.x} {measure.y}) scale({pile*(1+.8*coat)} {pile*(1-.5*coat)})" d="M-10 1Q-9 -1 -6 -2Q-4 -5 0 -4Q4 -6 7 -2L10 .8Q4 4 -10 1Z" fill={measure.color} stroke="#875535" stroke-width=".8"/>{/if}
      {/if}
    {/each}
  </g>
{/snippet}

{#snippet stirring()}
  {#if turn>0 && turn<1}
    {@const reach=ease(turn,0,.1)-ease(turn,.87,1)}
    <g opacity={reach}><WoodenSpoon x={146+54*Math.cos(spin)} y={119+14*Math.sin(spin)-34*(1-reach)} angle={22+17*Math.cos(spin)}/></g>
  {/if}
{/snippet}

{#snippet can(kind:'tomato'|'bean',t:number)}
  {@const lip=canLip[kind]}
  {@const tilt=ease(t,.02,.22)-ease(t,.81,.97)}
  {@const exit=ease(t,.82,1)}
  {@const flow=ease(t,.20,.27)-ease(t,.76,.83)}
  {#if t<1}
    {@render stream(lip[0],lip[1]+1,lip[0],120,kind==='bean'?'#ad7261':'#c95a3c',kind==='bean'?6.5:8.3,flow)}
    <g transform="translate({lip[0]-30*exit} {lip[1]-48*exit}) rotate({111*tilt}) translate(-19 0)" opacity={1-exit}>{@render openedCan(kind,1-ease(t,.21,.80))}</g>
  {/if}
{/snippet}

{#snippet bubbling()}
  {#each foam as s (s.i)}
    {@const strength=part(boil*foam.length-s.i)}
    {#if strength>0}
      {@const wave=(p*(3.3+2*boil)+s.i*.31)%1}
      {@const swell=Math.sin(Math.PI*wave)*strength}
      <g transform="translate({146+74*s.x} {120+19*s.y+2*reduction})" opacity={strength*(1-.54*wave)}>
        <ellipse rx={.9+swell*(2.3+2.7*boil)} ry={.55+swell*(1.3+1.5*boil)} fill={wave>.74?'#a45636':'#d28b59'} fill-opacity=".72" stroke="#eca96d" stroke-width={.7+.6*boil}/>
        {#if wave>.28 && wave<.74}<path d="M-2 -.7q1 -1.6 3.2 -1.2" fill="none" stroke="#f7cb90" stroke-width=".9"/>{/if}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet taste()}
  {@const dip=ease(p,.02,.15)}
  {@const lift=ease(p,.17,.38)}
  {#if p<.41}
    <g transform="translate({mix(149,227,lift)} {mix(76,120,dip)-118*lift}) rotate({-7+10*lift}) scale(.81)" opacity={1-ease(p,.34,.41)}>
      {@render spoon()}
      {#if dip>.99}
        <g opacity={ease(p,.15,.19)}><ellipse cy="-1.3" rx="12.7" ry="5.1" transform="rotate(-20)" fill="#ab5736" stroke="none"/><g transform="translate(-2 -2) rotate(-17) scale(.73)">{@render kidney()}</g></g>
      {/if}
    </g>
  {/if}
  {#if p>.40}{@render seasoning(part(p,.40,.72),'salt',156,121,26)}{/if}
{/snippet}

{@render burner(146,169,heat)}<Skillet/>
{@render oil(.57,1,p)}
{#if coat>0}<ellipse cx="146" cy="120" rx="73" ry="17" fill="#ab703a" stroke="none" opacity={.82*coat}/>{/if}
{#if step===5}{@render addBowl(43)}{/if}
{@render onionLayer()}
{#if step===5 && p>.235}<g opacity={1-ease(p,.45,.69)}>{@render seasoning(part(p,.235,.46),'salt',145,119,22)}</g>{/if}
{#if step>=6}
  {#if step===6}{@render addBowl(37)}{/if}
  {@render aromaticLayer()}
{/if}
{#if step===7}{@render seasonBase()}{/if}
{#if step>=8}
  {#if step===8}
    {#if p<.49}{@render can('tomato',tomato)}{:else}{@render can('bean',beans)}{/if}
  {/if}
  {@render curry(tomato,beans,reduction,boil,p)}
{/if}
{#if step>=9}{@render bubbling()}{/if}
{#if step<=7}{@render stirring()}{/if}
{#if step===11}{@render taste()}{/if}
<g opacity={step===5?.28*soft:step===6||step===7?.34:step===8?.28:Math.min(.95,.30+boil*.65)}>{@render steam(170,91,p)}</g>
{#if step===6 || step===7 || step===10}
  {@const elapsed=part(p,step===7?.64:step===10?.24:.36,.96)}
  {#if elapsed>0}<g transform="translate(209 0)" opacity={ease(elapsed,0,.12)}>{@render timer(step===6?'2 min':step===7?'1 min':'15 min',elapsed)}</g>{/if}
{/if}
