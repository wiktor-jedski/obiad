<svelte:options namespace="svg" />
<script lang="ts">
  import BoxGrater from './BoxGrater.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { board, bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { sauce } from './ThaiDrumsticksFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const curls=sites(32), crystals=sites(12);
  const portions=['garlic','chilli','chilli','curry','salt'] as const;
  type Portion=typeof portions[number];
  const land=[[-27,-2],[18,-3],[26,1],[-5,4],[42,0]];
</script>

{#snippet orange(zested:number)}
  <path d="M-23 -2C-24 -15 -14 -23 -2 -22C10 -25 24 -15 24 -2C26 12 13 24 -1 23C-14 24 -24 13 -23 -2Z" fill="#ed932e" stroke="#b56b2c"/>
  <path d="M-19 -5q2-9 10-12 M4 -18l2 -.3 M-16 10l1 1m25-10 1.5-.5m-6 14 2-.8" fill="none" stroke="#ffd482" stroke-width="2.4"/>
  <path d="M-2 -20q4-3 7 0l-2 2-4-.4Z" fill="#8c803d" stroke="none"/>
  <path d="M-21 -6Q-18 -20 -6 -20Q5 -21 16 -14Q8 -13 3 -8Q-4 -5 -8 2Q-12 9 -20 11Q-24 3 -21 -6ZM-9 13Q1 2 15 -2Q20 -5 22 -6Q24 1 21 7Q10 10 5 16Q-2 22 -10 19Z" fill="#f7e5b7" stroke="none" opacity={zested}/>
  <path d="M-17 1q8-11 20-15 M-13 5Q-5-7 10-12m-5 25q4-5 11-7" fill="none" stroke="#ffefd4" stroke-width="2" opacity={zested}/>
{/snippet}
{#snippet orangeHalf()}
  <path d="M-25 -2Q-22 -23 -4 -24Q16 -27 24 -9L26 0Q27 11 1 14Q-22 14 -25 -2Z" fill="#edac52" stroke="#b77a37"/>
  <path d="M-20 -9q4-10 14-12m4 8q6-7 15-6" stroke="#f7e3b2" stroke-width="5" fill="none"/>
  <ellipse rx="25" ry="10" cy="1" fill="#f5a32d" stroke="#ffebbf" stroke-width="2.6"/>
  {#each [0,45,90,135,180,225,270,315] as a (a)}
    <path d="M0 1L{23*Math.cos(a*Math.PI/180)} {1+8.7*Math.sin(a*Math.PI/180)}" stroke="#ffe0a0" stroke-width="1.25"/>
  {/each}
{/snippet}
{#snippet curl(i:number)}<path d="M-2.9 .7q1.9-3.1 3.6-1.6l1.9-1.2" fill="none" stroke={i%3?'#e98c24':'#ffc057'} stroke-width="1.8"/>{/snippet}
{#snippet citrusBase(juice:number)}
  <g transform="translate(164 137) scale(1.09 .95)">{@render bowl()}
    {#if juice>0}<g transform="scale({Math.sqrt(juice)})"><ellipse rx="56" ry="12" fill="#efa946" stroke="#d99638" stroke-width="1"/><path d="M-46 -2q10-6 23-6 m45 14q8-.2 15-3" fill="none" stroke="#ffdc8d" stroke-width="1.8"/></g>{/if}
  </g>
{/snippet}
{#snippet zestHeap(juice:number)}
  {#each curls as c (c.i)}<g transform="translate({164+(17+18*juice)*c.x} {136+(4+3.5*juice)*c.y}) rotate({c.angle+12*juice})">{@render curl(c.i)}</g>{/each}
{/snippet}

{#snippet grate()}
  {@const t=4*part(p,.12,.82)}
  {@const n=Math.min(3,Math.floor(t))}
  {@const f=t-n}
  {@const down=ease(f,.04,.57)}
  {@const slide=down-ease(f,.63,.97)}
  {@const inPlace=ease(p,.02,.12)}
  {@const leave=ease(p,.84,.97)}
  {@render board()}{@render citrusBase(0)}
  <defs><pattern id="{id}-rasp" width="6" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(12)"><path d="M1 3q1-3 3-.8l.5 1" fill="#647b7e" stroke="none"/><path d="M1 3.6q2 1 3.4-.8" stroke="#f5f4e3" stroke-width=".9" fill="none"/></pattern></defs>
  <g transform="translate({29+165*leave} {1-125*leave}) scale(.83)"><BoxGrater/>
    <path d="M155 47l51 4-14 95-62-7Z" fill="#bfcccc" stroke="none"/><path d="M155 47l51 4-14 95-62-7Z" fill="url(#{id}-rasp)" stroke="none"/>
  </g>
  {#each curls as c (c.i)}
    {@const release=Math.floor(c.i/8)+.20+(c.i%8)*.055}
    {@const fall=part((p-.12)*4/.70,release,release+.29)}
    {#if fall>0}<g transform="translate({mix(158+c.i%6*3,164+17*c.x,fall)} {mix(120,136+4*c.y,fall*fall)}) rotate({c.angle+55*(1-fall)})">{@render curl(c.i)}</g>{/if}
  {/each}
  <g transform="translate({mix(mix(72,159,inPlace)-14*slide,66,leave)} {mix(mix(123,53,inPlace)+46*slide,128,leave)}) rotate({-17+19*slide+7*(n+down)})">{@render orange((n+down)/4)}</g>
{/snippet}
{#snippet squeeze()}
  {@const t=2*part(p,.025,.97)}
  {@const n=Math.min(1,Math.floor(t))}
  {@const f=t-n}
  {@const catchJuice=ease(f,.23,.47)}
  {@const pour=ease(f,.62,.79)}
  {@const spoonX=133+24*ease(f,.49,.59)}
  {@const spoonY=99+4*ease(f,.49,.59)}
  {@const arrive=ease(f,.02,.16)-ease(f,.83,.98)}
  {@render board()}{@render citrusBase((n+pour)/2)}{@render zestHeap((n+pour)/2)}
  {#each [0,1] as i (i)}
    {@const a=ease(t-i,.015,.21)-ease(t-i,.49,.66)}
    {@const press=ease(t-i,.22,.46)-.61*ease(t-i,.48,.64)}
    <g transform="translate({mix(56+20*i,133,a)} {mix(122+26*i,61,a)}) rotate({(i?12:-16)*(1-a)}) scale({.78*(1-.36*press)} {.78*(1+.11*press)})">{@render orangeHalf()}</g>
  {/each}
  <g transform="translate({spoonX+80*(1-arrive)} {spoonY-28*(1-arrive)}) rotate({12+61*ease(f,.59,.78)}) scale(.91)" opacity={arrive}>
    {@render spoon()}
    {#if catchJuice>0 && pour<1}<ellipse transform="rotate(-20)" rx={11.8*Math.sqrt(catchJuice*(1-pour))} ry={5.5*Math.sqrt(catchJuice*(1-pour))} fill="#f2a438" stroke="none"/>{/if}
  </g>
  {#if f>.22 && f<.49}
    {@const flow=ease(f,.22,.27)-ease(f,.44,.49)}
    <path d="M133 71q-2 12 .2 {25*ease(f,.22,.25)}" fill="none" stroke="#f2ad40" stroke-width={3.5*flow}/>
  {/if}
  {#if f>.60 && f<.81}
    {@const flow=ease(f,.60,.64)-ease(f,.76,.81)}
    <path d="M154 109q2 9 2 {27*ease(f,.60,.63)}" fill="none" stroke="#f0a43b" stroke-width={3.6*flow}/>
  {/if}
{/snippet}

{#snippet portion(kind:Portion)}
  {#if kind==='garlic'}<g transform="scale(.72)">{@render garlicMash()}</g>
  {:else if kind==='salt'}{#each crystals as c (c.i)}<path d="M-1.7 .3l1-2 2.4 .9-.6 2Z" transform="translate({c.x*9} {c.y*3}) rotate({c.angle})" fill="#fff7e2" stroke="#bfb198" stroke-width=".58"/>{/each}
  {:else if kind==='chilli'}<ellipse rx="12.4" ry="5.1" transform="rotate(-15)" fill="#e97539" stroke="#bf502b" stroke-width=".95"/><path d="M-8 -1q3-3 7-3" fill="none" stroke="#ffd29b" stroke-width="1.3"/><path d="m-3 1 2-1m5-.5 2-1m1-2 1.3-.6" stroke="#f5ca6d" stroke-width="1.5"/>
  {:else}<path d="M-13 0q1-4 5-6q1-3 6-4q-1 3 3 2q6-2 8 3q5 1 4 5q-2 5-18 5q-7 0-8-5Z" fill="#a4402a" stroke="#893923" stroke-width="1.15"/><path d="M-8 -1q3-5 8-5m0 7q3-2 7-2" fill="none" stroke="#ca6342" stroke-width="1.35"/>{/if}
{/snippet}
{#snippet marinade()}
  {@const t=5*part(p,.02,.60)}
  {@const blend=ease(p,.66,.91)}
  {@const turn=2*Math.PI*2.35*part(p,.64,.92)}
  {@const engage=ease(p,.60,.655)-ease(p,.925,.99)}
  {@render board()}{@render citrusBase(1)}
  <g opacity={1-blend}>{@render zestHeap(1)}</g>
  {#each portions as kind,i}
    {@const f=t-i}
    {@const drop=ease(f,.43,.70)}
    {@const lx=164+land[i][0]}
    {@const ly=137+land[i][1]}
    {@const scale=kind==='salt'?.48:.93}
    {#if f>=0 && f<1}
      {@const approach=ease(f,0,.26)-ease(f,.72,1)}
      <g transform="translate({lx+55*(1-approach)} {75-25*(1-approach)}) rotate({6+61*ease(f,.30,.55)}) scale({scale})" opacity={approach}>
        {@render spoon()}<g opacity={1-ease(f,.42,.53)}>{@render portion(kind)}</g>
      </g>
    {/if}
    {#if drop>0 && blend<1}
      <g transform="translate({lx+8*Math.sin(drop*Math.PI)+blend*9*Math.sin(turn+i)} {mix(81,ly,drop*drop)+3*blend*Math.cos(turn+i)}) rotate({-15*(1-drop)+25*blend}) scale({scale*(1+.65*drop)} {scale*(1-.28*drop)})" opacity={1-blend}>
        {@render portion(kind)}
      </g>
    {/if}
  {/each}
  {#if blend>0}<g transform="translate(164 137)" opacity={blend}>{@render sauce(61,11)}</g>{/if}
  {#if engage>0}<g opacity={Math.min(1,engage*5)}><WoodenSpoon x={164+33*Math.cos(turn)+28*(1-engage)} y={136+6*Math.sin(turn)-44*(1-engage)} angle={22+16*Math.sin(turn)}/></g>{/if}
{/snippet}

{#if step===3}{@render grate()}{:else if step===4}{@render squeeze()}{:else if step===6}{@render marinade()}{/if}
