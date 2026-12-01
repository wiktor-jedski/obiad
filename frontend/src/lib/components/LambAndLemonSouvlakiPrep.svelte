<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import BalloonWhisk from './BalloonWhisk.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { board, bowl, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { dill } from './CabbageSoupShchiFood.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { dressing, gold, minced, reservedDish } from './LambAndLemonSouvlakiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const colEdges=[-22,-12,-5,2,9,16,29], rowEdges=[-21,-4,4,22];
  const cols=[0,1,2,3,4,5], rows=[0,1,2];
  const cloves=[111,140];
  const dust=sites(36), salt=sites(14), chips=sites(7);
  const peel='M-28 1Q-32 -4 -26 -7Q-23 -17 -11 -19Q7 -24 20 -15Q24 -10 28 -9Q34 -9 32 -3Q30 1 25 3Q19 16 6 18Q-13 22 -21 12Q-25 8 -27 8Q-32 6 -28 1Z';
</script>

{#snippet chop()}
  {@const along=4*part(p,.035,.28)}
  {@const across=5*part(p,.30,.62)}
  {@const herbs=6*part(p,.655,.96)}
  {@render board()}
  <defs>
    <g id="{id}-clove" transform="rotate(62)">{@render garlic()}</g>
    <g id="{id}-sprigs">{#each [-13,4,20] as a,i (a)}<g transform="translate({i*2-2} {i*3-3}) rotate({a}) scale(1.38)">{@render dill()}</g>{/each}</g>
  </defs>
  {#each cloves as y,k (y)}
    {#each rows as r (r)}
      {#each cols as c (c)}
        {@const horizontal=ease(along,2*k+.17+c*.095,2*k+.28+c*.095)}
        {@const lower=ease(along,2*k+1.17+c*.095,2*k+1.28+c*.095)}
        {@const dy=-(r===0?2.1*horizontal:0)-(r<2?2.1*lower:0)}
        {@const cx=(colEdges[c]+colEdges[c+1])/2}
        {@const cy=(rowEdges[r]+rowEdges[r+1])/2}
        {@const hit=.03+.81*(y+dy+Math.min(rowEdges[r+1],15)-86)/76}
        {@const loose=ease(across,Math.min(c,4)+hit,Math.min(c,4)+hit+.14)}
        {@const bit=dust[k*18+r*6+c]}
        <clipPath id="{id}-c{k}-{r}-{c}"><rect x={colEdges[c]} y={rowEdges[r]} width={colEdges[c+1]-colEdges[c]} height={rowEdges[r+1]-rowEdges[r]}/></clipPath>
        <g transform="translate({99+loose*(3*c-19+5*bit.x)} {y+dy+loose*(4*r+8*bit.y)}) rotate({loose*(bit.angle*1.7+24)} {cx} {cy})"><g clip-path="url(#{id}-c{k}-{r}-{c})"><use href="#{id}-clove"/></g></g>
      {/each}
    {/each}
  {/each}
  {#each cols as c (c)}
    {@const cut=ease(herbs,c+.55,c+.72)}
    <clipPath id="{id}-d{c}"><rect x={-34+12*c} y="-41" width="12" height="75"/></clipPath>
    <g transform="translate(208 130)">
      {#if cut<1}<g clip-path="url(#{id}-d{c})" opacity={1-cut}><use href="#{id}-sprigs"/></g>{/if}
      {#if cut>0}{#each chips as bit (bit.i)}<g transform="translate({-29+12*c+bit.x*5-4*cut} {11-3.5*c+bit.y*11+(bit.i%3-1)*cut*4}) rotate({bit.angle+c*7})" opacity={cut}>{@render minced(bit.i,true)}</g>{/each}{/if}
    </g>
  {/each}
  {#if p<.30}
    {@const k=Math.min(3,Math.floor(along))}
    {@const f=along-k}
    <g opacity={1-ease(p,.276,.30)}><ChefKnife transform="translate({78+53*part(f,.055,.78)} {cloves[Math.floor(k/2)]+rowEdges[1+k%2]-18*(1-ease(p,0,.035))-15*ease(f,.81,.97)}) scale(-.54 .54) translate(48 22)"/></g>
  {:else if p<.655}
    {@const k=Math.min(4,Math.floor(across))}
    {@const f=across-k}
    <g opacity={ease(p,.30,.308)-ease(p,.615,.65)}><ChefKnife transform="translate({99+colEdges[k+1]} {86+76*part(f,.03,.84)-16*ease(f,.86,1)}) rotate(-111) scale(.61) translate(48 22)"/></g>
  {:else}
    {@const k=Math.min(5,Math.floor(herbs))}
    {@const f=herbs-k}
    <g opacity={ease(p,.655,.667)-ease(p,.956,.993)}><ChefKnife transform="translate({185+12*k} {103-2.8*k+46*part(f,.07,.80)-19*ease(f,.81,1)}) rotate(-111) scale(.64) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet mortar()}
  {@const pounding=4*part(p,.39,.87)}
  {@const n=Math.min(3,Math.floor(pounding))}
  {@const f=pounding-n}
  {@const down=ease(f,.11,.44)-ease(f,.55,.88)}
  {@const mash=(n+ease(f,.38,.54))/4}
  <path d="M124 145q6 13 -4 17q-3 5 1 8q37 12 77 -.3q4 -3 0 -7q-11 -7 -4 -19Z" fill="#8c9590" stroke="#555f5b"/>
  <path d="M80 107q5 38 40 48q36 15 79 0q31 -10 40 -48Z" fill="#9da8a0" stroke="#53615d"/>
  <path d="M91 116q10 25 34 32m2 1 6 1.8" stroke="#c2c9b9" stroke-width="3.5" fill="none"/>
  <ellipse cx="160" cy="105" rx="80" ry="25" fill="#c4cbbe"/><ellipse cx="160" cy="106" rx="70" ry="18.8" fill="#798780" stroke="#64726d"/>
  <g transform="translate(157 109)">
    {#if mash>0}<g transform="scale({1+1.8*mash} {.6+.72*mash})" opacity={Math.min(1,2*mash)}>{@render garlicMash()}</g>{/if}
    {#each dust as b (b.i)}{#if (b.i+.9)/dust.length>mash}<g transform="translate({40*b.x*(1-.5*mash)} {11*b.y*(1-.6*mash)}) rotate({b.angle})">{@render minced(b.i,false)}</g>{/if}{/each}
  </g>
  {#each [0,1] as j (j)}
    {@const t=part(p,.015+.15*j,.17+.15*j)}
    {@const tip=ease(t,.14,.45)}
    {#if p<.335 && (j===0 || t>0) && t<1}
      <g transform="translate({166+36*ease(t,.78,1)} {63-18*ease(t,.78,1)}) rotate({-44*tip}) scale(.89)" opacity={1-ease(t,.77,1)}>{@render spoon()}
        <g opacity={1-ease(t,.31,.59)} fill="#faf8e9" stroke="#b6b7a4" stroke-width=".8"><path d="M-13 1q2 -5 5 -5q2 -5 5 -4q3 -4 7 -2q7 2 7 5q-5 5 -24 6Z"/></g>
      </g>
    {/if}
    {#each salt as s (s.i)}
      {@const fall=part(t,.32+.14*(s.i%4)/3,.73+.14*(s.i%4)/3)}
      {#if fall>0 && mash<(s.i+.5)/salt.length}<rect transform="translate({mix(157+s.x*6,152+s.x*26+9*j,fall)} {mix(67+s.y,108+8*s.y,fall*fall)}) rotate({s.angle+38*fall})" width="2.5" height="2.1" rx=".4" fill="#fffbea" stroke="#c2c5b5" stroke-width=".65"/>{/if}
    {/each}
  {/each}
  {#if p>.31 && p<.985}
    {@const enter=ease(p,.31,.39)}
    {@const leave=ease(p,.87,.985)}
    <g transform="translate({151+6*(n%2)+9*down+41*(1-enter+leave)} {76+32*down-32*(1-enter+leave)}) rotate({33-8*down})" opacity={enter-leave}>
      <path d="M-12 1q-6 -5 -3 -12q2 -9 7 -13l2 -43q0 -8 7 -8q9 0 9 8l-1 44q6 6 7 14q2 12 -9 15q-12 3 -19 -5Z" fill="#a9b5ad" stroke="#5d6b66"/>
      <path d="M-7 -14q-4 5 -3 9m11 -60 -1 37" fill="none" stroke="#dce1d2" stroke-width="3"/>
    </g>
  {/if}
{/snippet}

{#snippet zest()}
  {@const t=4*part(p,.12,.83)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@const down=ease(f,.04,.65)}
  {@const slide=down-ease(f,.7,1)}
  {@const rub=(k+down)/4}
  {@const enter=ease(p,.01,.12)}
  {@const leave=ease(p,.84,.97)}
  {@render board()}<BoxGrater/>
  <defs><pattern id="{id}-rasp" width="6.3" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(12)"><path d="M1 3q1 -3 3 -.8l.6 1.1" fill="#5e7375" stroke="none"/><path d="M.9 3.6q2 1.1 3.4 -.8" stroke="#f1f3dc" fill="none" stroke-width=".9"/></pattern></defs>
  <path d="M155 47l51 4 -14 95 -62 -7Z" fill="#bac9c8" stroke="none"/><path d="M155 47l51 4 -14 95 -62 -7Z" fill="url(#{id}-rasp)" stroke="none"/>
  {#each dust as b (b.i)}
    {@const local=b.i%9/9}
    {@const a=Math.floor(b.i/9)+.12+.48*local}
    {@const fall=part((p-.12)*4/.71,a,a+.43)}
    {#if fall>0}<path d="M-2.6 .8q.6 -2.6 2.4 -1.7t2.6 -.9" transform="translate({mix(166-12*local,158+23*b.x,fall)} {mix(67+53*local,154+6*b.y,fall*fall)}) rotate({b.angle+25*fall})" stroke={b.i%3?'#e4b535':'#ebc950'} stroke-width="2.1" fill="none"/>{/if}
  {/each}
  <g transform="translate({mix(mix(85,165,enter)-15*slide,81,leave)} {mix(mix(89,67,enter)+54*slide,133,leave)}) rotate({-19+14*slide+5*k})">
    <path d={peel} fill="#f1c341" stroke="#a88b3b"/><path d={peel} fill="#f1e4a5" stroke="none" opacity={rub*.97}/>
    <path d="M-19 -6q5 -9 17 -10m-11 20 .7 .8m28 -6 1 -.8" stroke="#fff0aa" stroke-width="2.4" fill="none"/>
    <path d="M-16 -5q8 -6 18 -6m-15 12q14 -10 27 -9m-19 16q9 -5 16 -5" stroke="#fff1bd" stroke-width="3.7" fill="none" opacity={rub}/>
  </g>
{/snippet}

{#snippet half()}
  <path d="M-26 -1q1 -18 19 -21q4 -5 8 -1q21 0 26 20q0 11 -23 14q-26 1 -30 -12Z" fill="#e9dc9f" stroke="#a99b62"/>
  <path d="M-21 -10q3 -5 11 -7m16 -2q7 .8 10 5" fill="none" stroke="#fff0bf" stroke-width="2.7"/>
  <ellipse cy="1" rx="25.6" ry="10" fill="#f4d15d" stroke="#fff0bd" stroke-width="2.5"/>
  <path d="M0 1l-20 -2M0 1l-11 -7M0 1l5 -8M0 1l18 -5M0 1l21 3M0 1l6 7M0 1l-16 5" fill="none" stroke="#fff0ad" stroke-width="1.7"/>
{/snippet}

{#snippet squeeze()}
  {@const first=part(p,.035,.46)}
  {@const last=part(p,.47,.925)}
  {@const juice=.5*(ease(first,.28,.7)+ease(last,.28,.7))}
  <g transform="translate(158 129) scale(1.12 .92)">{@render bowl()}
    {#if juice>0}<ellipse cy={5-4*juice} rx={61*Math.sqrt(juice)} ry={13*Math.sqrt(juice)} fill="#ecdd90" stroke="#c5af62" stroke-width=".85"/><path d="M-27 4q13 2 21 1" fill="none" stroke="#fff0ba" opacity={juice}/>{/if}
  </g>
  {#each [first,last] as t,i}
    {@const reach=ease(t,0,.25)-ease(t,.75,1)}
    {@const press=ease(t,.25,.5)-.55*ease(t,.65,.79)}
    {@const x=mix(i?260:54,157+5*i,reach)}
    {@const y=mix(126,65,reach)}
    <g transform="translate({x} {y}) rotate({(i?12:-14)*(1-reach)+7*reach}) scale({1-.31*press} {1+.10*press})">{@render half()}</g>
    {#each salt as b (b.i)}
      {@const fall=part(t,.28+.26*b.i/salt.length,.47+.26*b.i/salt.length)}
      {#if fall>0 && fall<1}<ellipse cx={x+b.x*12} cy={mix(y+10,129+3*b.y,fall*fall)} rx="1.6" ry="3" fill="#f5dd86" stroke="#cbb36a" stroke-width=".75"/>{/if}
    {/each}
  {/each}
{/snippet}

{#snippet whisk()}
  {@const oil=ease(p,.05,.22)}
  {@const blend=ease(p,.39,.89)}
  {@const t=part(p,.32,.88)}
  {@const a=5*Math.PI*t}
  <g transform="translate(158 120) scale(1.27 1.13)">{@render bowl()}
    <ellipse rx="63" ry="13.3" fill="#ebdc97" stroke="none"/>
    <ellipse cx={-19*(1-blend)} rx={42*oil} ry={9*oil} fill="#bba446" stroke="none"/>
    <g transform="translate({29-23*blend} {-2+3*blend}) scale({1-.25*blend})" opacity={1-blend}>{@render garlicMash()}</g>
    {#each dust as b (b.i)}<g transform="translate({mix(b.i%2?-26:7,56*b.x,blend)+b.x*9*(1-blend)} {mix(b.i%2?1:-5,11*b.y,blend)+b.y*4*(1-blend)}) rotate({b.angle+50*blend})" opacity={1-.85*blend}>
      {#if b.i%2}{@render minced(b.i,true)}{:else}<path d="M-2 .9q1 -2.5 2.6 -1.6l1.9 -.7" stroke="#e8b533" fill="none" stroke-width="1.9"/>{/if}
    </g>{/each}
    {#if blend>0}<g opacity={blend}>{@render dressing(1)}</g>{/if}
  </g>
  {@render oilBottle(p)}
  {#if p>.23 && p<.98}
    {@const enter=ease(p,.23,.33)-ease(p,.88,.98)}
    <g transform="translate({164+38*Math.sin(a)+38*(1-enter)} {119+6*Math.cos(a)-47*(1-enter)}) rotate({28+12*Math.sin(a)}) scale(1.09)" opacity={Math.min(1,enter*4)}><BalloonWhisk/></g>
    <path d="M-18 1q7 4 19 2m4 -.5 5 -1.3" transform="translate({164+38*Math.sin(a)} {120+6*Math.cos(a)})" fill="none" stroke="#f9e6aa" stroke-width="1.7" opacity={Math.sin(Math.PI*t)}/>
  {/if}
{/snippet}

{#snippet reserve()}
  {@const down=ease(p,.06,.22)-ease(p,.29,.45)}
  {@const lift=ease(p,.30,.58)}
  {@const pour=ease(p,.64,.78)}
  {@const tip=ease(p,.60,.67)-ease(p,.78,.85)}
  {@const exit=ease(p,.84,.97)}
  {@const x=mix(111,225,lift)+exit*36}
  {@const y=mix(77+35*down,74,lift)-16*Math.sin(lift*Math.PI)-exit*44}
  <g transform="translate(108 113) scale(1.13)">{@render bowl()}{@render dressing(1-.21*ease(p,.22,.33))}</g>
  <g transform="translate({230+15*exit} {130-13*exit}) scale(.89)">{@render reservedDish(.91*pour)}</g>
  {@render stream(x+7,y+6,230,130,gold,3.8,ease(p,.628,.67)-ease(p,.763,.80))}
  {#if exit<1}<g transform="translate({x} {y}) rotate({38*tip}) scale(.86) translate(11 0)" opacity={1-exit}><KitchenLadle full={ease(p,.20,.27)-pour} liquid={gold}/></g>{/if}
{/snippet}

{#if step===1}{@render chop()}{:else if step===2}{@render mortar()}{:else if step===3}{@render zest()}{:else if step===4}{@render squeeze()}{:else if step===5}{@render whisk()}{:else if step===6}{@render reserve()}{/if}
