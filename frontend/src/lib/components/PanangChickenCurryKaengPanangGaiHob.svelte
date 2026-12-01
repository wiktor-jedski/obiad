<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { paste, ribbon } from './BeefRendangFood.svelte';
  import { tin } from './SamlarKariKhmerRedCurryFood.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { amber, milk, curry, foodDefs, pieces, morsel, sauceGlints, type Kind } from './PanangChickenCurryKaengPanangGaiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id(), sugar=sites(20), loads=[0,1,2], leftLeaves=sites(7);
  const numbers={chicken:9,bean:10,leaf:7,basil:5}, starts={chicken:13,bean:14,leaf:17,basil:19};
  const stepsWithFolding:Record<number,[number,number]>={12:[.30,.92],13:[.38,.94],14:[.43,.95],15:[.72,.96],16:[.47,.94],17:[.34,.59],18:[.79,.96],19:[.36,.63]};
  const done=(kind:Kind)=>step>starts[kind]?1:part(p,.035,kind==='leaf'||kind==='basil'?.42:.50);
  const tCream=(n:number)=>part(p,n*.216,n*.216+.216);
  const cream=$derived(step>11?1:loads.reduce((sum,n)=>sum+ease(tCream(n),.85,.99)/3,0));
  const fold=$derived(stepsWithFolding[step]?part(p,...stepsWithFolding[step]):0);
  const wave=$derived(Math.sin(4*Math.PI*fold));
  const emulsify=$derived(step===12?ease(fold,0,.91):step>12?1:0);
  const pour=$derived(step>16?1:step===16?ease(p,.226,.57):0);
  const blend=$derived(step>16?1:step===16?ease(p,.40,.91):0);
  const level=$derived(.36*cream+.21*emulsify+.42*pour);
  const base=$derived(`rgb(${mix(mix(255,176,emulsify),213,blend)} ${mix(mix(242,73,emulsify),123,blend)} ${mix(mix(214,39,emulsify),73,blend)})`);
  const off=$derived(step===19?ease(p,.66,.97):0);
  const boil=$derived(step===11?ease(p,.65,.90):step===12?.88:step<16?.25:.62);
  function browning(i:number){return step>13?1:ease(p,.41+.017*i,.77+.018*i)}
  const timings:Record<number,[string,number,number]>={12:['1 min',.38,.90],13:['3–4 m',.44,.94],17:['3–5 m',.40,.75]};
</script>

{#snippet creamFromTop()}
  {@const leave=ease(p,.65,.79)}
  {#if leave<1}<g transform="translate({-81-36*leave} {-31-15*leave}) scale(.92)" opacity={1-leave}>{@render tin('coconut',1-.3*cream)}</g>{/if}
  {#each loads as n (n)}
    {@const t=tCream(n)}
    {@const dig=ease(t,.06,.22)}
    {@const carry=ease(t,.24,.62)}
    {@const empty=ease(t,.62,.75)}
    {@const back=ease(t,.82,1)}
    {@const dx=-17+n*12}
    {@const x=mix(-81,dx,carry)+(-81-dx)*back}
    {@const y=mix(-42+12*dig,-26,carry)-17*Math.sin(Math.PI*carry)-16*back}
    {#if t<1 && (n===0 || t>0)}
      <g transform="translate({x} {y}) rotate({-46*empty}) scale(.72)">{@render spoon()}
        <path d="M-12 1q-2 -3 2 -5q2 -4 6 -4q5 -4 11 -1q6 4 3 6q-8 7 -22 4Z" opacity={dig*(1-empty)} fill="#fff5dc" stroke="#d7cba8" stroke-width="1"/>
      </g>
      {#if empty>0 && t<.9}{@const drop=part(t,.66,.87)}<path transform="translate({dx-5} {mix(-25,1,drop*drop)}) scale({.72+.35*drop} {.72-.45*drop})" d="M-9 0q1 -6 6 -6q6 -3 11 2q4 5 -4 7q-9 4 -13 -3Z" fill={milk} stroke="#e6dabb" stroke-width=".9" opacity={1-ease(t,.85,.9)}/>{/if}
    {/if}
  {/each}
{/snippet}

{#snippet reservedPaste()}
  {@const enter=ease(p,0,.19)}
  {@const tip=ease(p,.17,.27)}
  {@const fall=part(p,.24,.36)}
  {@const leave=ease(p,.28,.40)}
  {#if leave<1}<g transform="translate({-67+61*enter+17*leave} {-35-5*Math.sin(Math.PI*enter)-15*leave}) rotate({-41*tip}) scale(.8)" opacity={1-leave}>{@render spoon()}
    {#if p<.24}<g transform="scale(.56)">{@render paste()}</g>{/if}
  </g>{/if}
  {#if p>=.24 && emulsify<1}<g transform="translate({-7+wave*11} {mix(-35,0,fall*fall)}) scale({.45+.53*emulsify} {.45-.20*emulsify})" opacity={1-emulsify}>{@render paste()}</g>{/if}
  {#if fold>0 && fold<1}<path d="M-29 1q9 -7 33 -5t16 8q-8 3 -26 1t-17 1" fill="none" stroke="#af542f" stroke-width={1+4*Math.sin(Math.PI*fold)} opacity={1-emulsify}/>{/if}
{/snippet}

{#snippet feedFood()}
  {#each ['chicken','bean','leaf','basil'] as name (name)}
    {@const kind=name as Kind}
    {#if starts[kind]===step}
      {@const t=done(kind)}
      {#if t<1}<g transform={tipPose(t,-22,-40,38,67)}>{@render plate()}
        {#if kind==='leaf'}{#each leftLeaves as s (s.i)}<g transform="translate({-28+13*s.x} {7*s.y}) rotate({s.angle}) scale(.70)">{@render ribbon(s.i)}</g>{/each}{/if}
      </g>{/if}
    {/if}
  {/each}
  {#each pieces as s (s.key)}
    {#if step>=starts[s.kind]}
      {@const t=done(s.kind)}
      {@const brown=s.kind==='chicken'?browning(s.i):s.kind==='basil' && step===19?ease(fold,.05,.9):1}
      {@const flip=step===13 && s.kind==='chicken'?Math.sin(Math.PI*ease(p,.43+.017*s.i,.73+.018*s.i)):0}
      {@const moved=8*wave*s.y/12}
      {@const size=s.kind==='chicken'?.88:.81}
      <g transform="{feedPose(t,-22,-40,38,s.x/51,s.y/12,s.i/(numbers[s.kind]-1),s.x+moved,s.y+2.6*wave*s.x/42-4*flip)} rotate({s.a+wave*9+16*flip}) scale({size} {size*(1-.66*flip)})">{@render morsel(id,s.kind,s.i,brown)}</g>
    {/if}
  {/each}
{/snippet}

{#snippet measuredSeason(t:number,justATouch=false)}
  {@const fishEnd=justATouch?.91:.58}
  {@const draws=justATouch?1:2}
  {@const fish=draws*part(t,.008,fishEnd)}
  {@const n=Math.min(draws-1,Math.floor(fish))}
  {@const f=fish-n}
  {@const dip=ease(f,.04,.22)}
  {@const carry=ease(f,.24,.59)}
  {@const empty=ease(f,.62,.81)}
  {@const back=ease(f,.84,1)}
  {@const dx=-15+n*23}
  {@const sx=mix(-81,dx,carry)+(-81-dx)*back}
  {@const sy=mix(-49+13*dip,-27,carry)-17*Math.sin(Math.PI*carry)-13*back}
  {#if fish<draws}
    <g transform="translate(-81 -36) scale(.39)">{@render bowl()}<ellipse rx="63" ry="13" fill={amber} stroke="none"/><path d="M-26 24l9 -6v5q15 -12 32 2q-12 14 -31 5l-10 5Z" fill="#d5e5ce" stroke="#577b75" stroke-width="1.7"/><circle cx="9" cy="24.3" r="1.9" fill="#577b75" stroke="none"/></g>
    <g transform="translate({sx} {sy}) rotate({-42*empty}) scale(.72)">{@render spoon()}<ellipse transform="rotate(-20)" rx={11*dip*(1-empty)} ry={4*dip*(1-empty)} fill={amber} stroke="none"/></g>
    {@const head=ease(f,.61,.71)}
    {@const tail=ease(f,.76,.87)}
    {#if head>tail}<path d="M{dx-5} -26q-1 13 0 26" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke={amber} stroke-width={justATouch?2.1:3.3}/>{/if}
  {/if}
  {#each loads.slice(0,draws) as j (j)}
    <ellipse cx={-19+23*j+6*wave} cy="0" rx={6*ease(fish,j+.69,j+.89)} ry={2.2*ease(fish,j+.69,j+.89)} fill={amber} opacity={1-ease(fold,.01,.58)} stroke="none"/>
  {/each}
  {#if !justATouch && t>=fishEnd}
    {@const q=part(t,fishEnd,.99)}
    {@const leave=ease(q,.71,1)}
    {#if q<1}<g transform="translate({15+24*leave} {-34-15*leave}) rotate({-39*ease(q,.10,.41)}) scale(.79)" opacity={1-leave}>{@render spoon()}</g>{/if}
    {#each sugar as s (s.i)}
      {@const fall=ease(q,.18+s.i*.009,.56+s.i*.01)}
      {@const dissolve=ease(fold,.12+s.i*.009,.67+s.i*.009)}
      {#if dissolve<1}<path transform="translate({mix(14+s.x*9,8+s.x*12,fall)+wave*4} {mix(-35+s.y*3,2+s.y*4,fall*fall)}) rotate({s.angle}) scale({1-dissolve})" d="m-1.6 -1.2 2.8 -.9 1.3 1.9 -2.2 1.7 -2.3 -.5Z" fill={s.i%3?'#ae783e':'#d99d57'} stroke="#8f653e" stroke-width=".5"/>{/if}
    {/each}
  {/if}
{/snippet}

{#snippet pourMilk()}
  {@const tilt=ease(p,.025,.18)-ease(p,.52,.67)}
  {@const leave=ease(p,.58,.72)}
  {@const head=ease(p,.16,.23)}
  {@const tail=ease(p,.50,.57)}
  {@const lipY=-36}
  {#if leave<1}<g transform="translate({-31-45*leave} {lipY-15*leave}) rotate({107*tilt}) scale(.99) translate(-18 0)" opacity={1-leave}>{@render tin('coconut',.72*(1-pour))}</g>{/if}
  {#if head>tail}<path d="M-31 {lipY} Q-25 -29 -21 0" pathLength="1" fill="none" stroke={milk} stroke-width="5.6" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
{/snippet}
{#snippet sample()}
  {@const t=part(p,.015,.42)}
  {@const reach=ease(t,.03,.35)}
  {@const load=ease(t,.35,.47)}
  {@const carry=ease(t,.48,.96)}
  {#if t<1}<g transform="translate({-23+14*reach+39*carry} {-27+27*reach-110*carry}) rotate({-6-10*carry}) scale(.78)">{@render spoon()}<ellipse transform="rotate(-21)" rx={11*load} ry={4.5*load} fill={curry} stroke="none"/></g>{/if}
  {#if p>=.42}{@render measuredSeason(part(p,.43,.83),true)}{/if}
{/snippet}

{@render foodDefs(id)}
{@render burner(146,183,step===11?.9*ease(p,.54,.75):step===19?.64*(1-off):step>=17?.66:.9)}
<g transform="translate({mix(146,69,off)} {mix(110,102,off)-12*Math.sin(Math.PI*off)}) scale({mix(1.23,.76,off)})">
    {@render saucepan(id,level,base)}
    {#if step===16 && pour>0 && blend<1}
      <clipPath id="{id}-swirl"><ellipse cy={2*(1-level)} rx={60*Math.sqrt(level)} ry={14.9*Math.sqrt(level)}/></clipPath>
      <g clip-path="url(#{id}-swirl)" opacity={1-blend}>
        <ellipse cx={-21+19*pour} rx={2+42*pour} ry={1+9*pour} fill="#fbe3c2" stroke="none"/>
        <path d="M-34 2q7 -7 29 -6t26 9q-13 3 -29 0t-28 1" fill="none" stroke="#c1784f" stroke-width="2.7" opacity={pour}/>
      </g>
    {/if}
    {#if blend>0}<g opacity={blend}>{@render sauceGlints()}</g>{/if}
    {#if step===11}{@render creamFromTop()}{:else if step===12}{@render reservedPaste()}{/if}
    {@render feedFood()}
    {#if boil>0}{@render bubbles(p,0,1,step<=12?32:53,step<=12?6:11,boil)}{/if}
    {#if step===15}{@render measuredSeason(part(p,0,.78))}
    {:else if step===16}{@render pourMilk()}
    {:else if step===18}{@render sample()}{/if}
    {#if fold>0 && fold<1}
      {@const reach=ease(fold,0,.11)-ease(fold,.87,1)}
      <g opacity={reach}><WoodenSpoon x={32*wave} y={7*Math.cos(4*Math.PI*fold)-22*(1-reach)} angle={26-17*wave}/></g>
    {/if}
    {#if step===17 && p>.60}
      <g transform="translate(12 -9) scale(.80) translate(-171 -134)">{@render thermometer(p,'74°C')}</g>
    {/if}
    {#if step>=17}<g opacity=".55">{@render steam(-31,-11,p)}</g>{/if}
</g>
{#if timings[step] && p>timings[step][1]}
  {@const c=timings[step]}<g opacity={ease(p,c[1],c[1]+.045)}>{@render clock(56,38,c[0],part(p,c[1],c[2]))}</g>
{/if}
