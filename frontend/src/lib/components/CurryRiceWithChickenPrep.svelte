<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import ChickenBreast, { breastOutline } from './ChickenBreast.svelte';
  import { cube } from './ChickenCouscousFood.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import ShakshukaPrep from './ShakshukaPrep.svelte';
  import Dice from './ShakshukaDice.svelte';
  import { board, bowl, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { carrot, carrotShape } from './BeefStewFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { shreds } from './CurryRiceWithChickenFood.svelte';
  let {step, progress:p}: {step:number;progress:number} = $props();
  const id=$props.id();
  const xs=[90,124,151,179,216], ys=[84,111,131,157];
  const coarse=sites(47);
  const offcut='M101 120 q-5 -2 -10 3 q-8 9 -19 6 q4 10 16 6 l13 -6Z';
</script>

{#snippet chickenPrep()}
  {@const trim=ease(p,.09,.19)}
  {@const time=part(p,.19,.72)*5}
  {@const k=Math.min(4,Math.floor(time))}
  {@const f=time-k}
  {@const contact=k<2?.65:.52}
  {@const finished=k+Number(f>=contact)}
  {@const rows=Math.min(2,finished)}
  {@const cols=Math.max(0,finished-2)}
  <g style="filter:hue-rotate(133deg) saturate(.35)">{@render board()}</g>
  <g transform="translate(251 127) scale(.66 .86)">{@render bowl()}</g>
  <defs>
    <g id="{id}-fillet"><ChickenBreast /></g>
    <clipPath id="{id}-chicken"><path d={breastOutline} /></clipPath>
  </defs>
  <g transform="translate(-25 0)">
    <g transform="translate({-21*trim} {22*trim}) rotate({-17*trim} 85 130)">
      <path d={offcut} fill="#f2d8be" stroke="#b59080" stroke-width="1.3" />
      <path d="M77 131 q10 2 17 -6" stroke="#fff0db" fill="none" stroke-width="2.3" />
    </g>
    {#each ys.slice(0,rows+1) as y,r (y)}
      {#each xs.slice(0,cols+1) as x,c (x)}
        {@const right=c<cols?xs[c+1]:216}
        {@const bottom=r<rows?ys[r+1]:157}
        {@const gapY=-(r<=0?6*ease(time,.65,.95):0)-(r<=1?5*ease(time,1.65,1.95):0)}
        {@const gapX=-(c<=0?5*ease(time,2.52,2.85):0)-(c<=1?5*ease(time,3.52,3.85):0)-(c<=2?5*ease(time,4.52,4.85):0)}
        {@const move=ease(p,.744+(2-r)*.047,.875+(2-r)*.047)}
        {@const turn=ease(move,.18,.72)}
        {@const cx=(x+right)/2}
        {@const cy=(y+bottom)/2}
        <clipPath id="{id}-cell-{r}-{c}"><rect {x} {y} width={right-x} height={bottom-y} /></clipPath>
        <g transform="translate({mix(cx+gapX,276+(c-1.5)*16+(r%2?4:-3),move)} {mix(cy+gapY,117+r*7+(c%2)*2,move)-29*Math.sin(Math.PI*move)})">
          {#if turn<1}<g opacity={1-turn} transform="scale({1-.4*move}) translate({-cx} {-cy})" clip-path="url(#{id}-cell-{r}-{c})"><use href="#{id}-fillet" />
            <g clip-path="url(#{id}-chicken)" fill="none" stroke-width="2">
              {#if r>0}<path d="M{x} {y+.8}H{right}" stroke="#fad7c6" />{/if}
              {#if c>0}<path d="M{x+.8} {y}V{bottom}" stroke="#fad7c6" />{/if}
              {#if c<cols}<path d="M{right-1} {y}V{bottom}" stroke="#ab6a65" />{/if}
            </g>
          </g>{/if}
          {#if turn>0}
            <g opacity={turn} transform="rotate({((c*17+r*21)%46-23)*turn}) scale({(r===0 && c===3?.48:.78)*(1.35-.35*move)})">{@render cube(0,0)}</g>
          {/if}
        </g>
      {/each}
    {/each}
    {#if p<.19}
      {@const cut=ease(p,.025,.089)}
      <ChefKnife transform="translate(100 {112+18*cut-34*trim}) rotate(-89) scale(.61) translate(48 22)" />
    {:else if p<.745}
      {#if k<2}
        {@const sweep=ease(f,.06,.65)}
        <ChefKnife transform="translate({202-107*sweep} {ys[k+1]-24*(1-ease(f,0,.07)+ease(f,.67,.91))}) scale(.78) translate(48 22)" />
      {:else}
        {@const stroke=ease(f,.04,.52)-ease(f,.57,.82)}
        <ChefKnife transform="translate({mix(xs[k-1],xs[Math.min(3,k)],ease(f,.84,1))} {94+55*stroke-27*ease(p,.71,.745)}) rotate(-98) scale(.85) translate(48 22)" />
      {/if}
    {:else if p<.985}
      {@const sweep=ease(p,.745,.948)}
      <ChefKnife transform="translate({142+128*sweep} {147-15*sweep-28*Math.sin(sweep*Math.PI)-24*ease(p,.948,.985)}) rotate(-4) scale(-.73 .73)" />
    {/if}
  </g>
{/snippet}

{#snippet peelRinse()}
  {@const t=3*part(p,.025,.54)}
  {@const k=Math.min(2,Math.floor(t))}
  {@const f=t-k}
  {@const shift=ease(p,.54,.69)}
  {@const wet=ease(p,.68,.8)}
  <g transform="translate({-315*shift} 0)">{@render board()}
    {#each [0,1,2] as r (r)}
      {@const peel=ease(t-r,.08,.66)}
      {@const loose=ease(t-r,.66,.9)}
      {#if peel>0}<path d="M{220-128*peel+10*loose} {110+r*7+(29-r*1.5)*loose} q{19*peel} {-9*peel} {31*peel} {-3*peel} t{35*peel} {3*peel}" stroke="#ce7d3b" stroke-width="3.4" fill="none" />{/if}
    {/each}
  </g>
  <g transform="translate({160+330*(1-shift)} 149) scale(1.05 .66)">{@render bowl()}</g>
  <g transform="translate({158+330*(1-shift)} 116) scale(1.28 .85)">{@render sieve()}</g>
  <g transform="translate(90 {117-4*shift-16*Math.sin(shift*Math.PI)})">
    {@render carrot()}
    <clipPath id="{id}-skin"><path d={carrotShape} /></clipPath>
    <g clip-path="url(#{id}-skin)">
      {#each [0,1,2] as r (r)}
        {@const peel=ease(t-r,.08,.66)}
        <rect x="-2" y={-18+12*r} width={145*(1-peel)} height="12.2" fill={r===1?'#d88139':'#e18e40'} stroke="none" />
        {#each [22,52,79,103,127] as dx (dx)}
          {#if dx<143-145*peel}<path d="M{dx} {-9+10*r} l3 -1 m2 2 1 -1" stroke="#a96b40" stroke-width="1.1" />{/if}
        {/each}
      {/each}
    </g>
    {#each [31,63,90,116] as x,i (x)}<path d="M0 -3 q-3 4 -1 5 q4 1 1 -5Z" transform="translate({x} {i%2?1:-3})" fill="#d5e8d4" stroke="#99bcc1" stroke-width=".7" opacity={wet*.9} />{/each}
  </g>
  {#if p<.555}
    {@const sweep=ease(f,.08,.66)-ease(f,.74,1)}
    <g transform="translate({225-130*sweep} {107+8*k-13*Math.sin(ease(f,.7,1)*Math.PI)}) rotate(-72) scale(1.04)" opacity={1-ease(p,.53,.555)}>{@render peeler()}</g>
  {/if}
  {#if p>.58}{@render shower(106+115*ease(p,.69,.92),35,65,ease(p,.665,.72)-ease(p,.92,.975))}{/if}
{/snippet}

{#snippet grate()}
  {@const t=part(p,.055,.88)*6}
  {@const k=Math.min(5,Math.floor(t))}
  {@const f=t-k}
  {@const down=ease(f,.07,.63)-ease(f,.70,.99)}
  {@const used=(k+ease(f,.07,.63))/6}
  {@const leave=ease(p,.89,.985)}
  {@render board()}
  <g transform="translate({60*leave} {-143*leave})" opacity={1-leave}><BoxGrater /></g>
  {#if used<1}
    <g transform="translate({178-19*down+19*(1-ease(p,.01,.055))} {67+52*down-10*(1-ease(p,.01,.055))}) rotate(-14) scale(.88) translate({-141*used} 0)">
      <clipPath id="{id}-remain"><rect x={141*used} y="-17" width={142*(1-used)} height="35" /></clipPath>
      <g clip-path="url(#{id}-remain)">{@render carrot()}</g>
    </g>
  {/if}
  {#each coarse as s (s.i)}
    {@const batch=s.i%6}
    {@const release=batch+.1+Math.floor(s.i/6)*.053}
    {@const fall=part(t,release,release+.47)}
    {#if t>release}
      <g transform="translate({mix(151+s.x*12,154+s.x*49,fall)} {mix(141+s.y*2,153+s.y*9-3*(1-s.x*s.x),fall*fall)}) rotate({s.angle+26*(1-fall)}) scale(1.08)">{@render shreds(s.i)}</g>
    {/if}
  {/each}
{/snippet}

{#if step===3}{@render chickenPrep()}
{:else if step===4}<ShakshukaPrep step={1} progress={p} />
{:else if step===9 || step===10}
  <ShakshukaPrep step={step-7} progress={p} />
  {#if step===9}
    {#each [-1,1] as side,i (side)}
      {@const cut=part(p,.425+i*.16,.579+i*.16)}
      {#if cut>0 && cut<1}
        {@const press=ease(cut,0,.2)-ease(cut,.82,1)}
        {@const along=ease(cut,.19,.80)}
        <g opacity={press}><ChefKnife transform="translate({150-38*along} {117+25*side+5*Math.sin(Math.PI*along)-17*(1-press)}) rotate(-49) scale(.52) translate(48 22)" /></g>
      {/if}
    {/each}
  {/if}
{:else if step===11}
  {@const spread=ease(p,0,.12)}
  {@render board()}
  {#each [-1,1] as side,i (side)}
    {@const start=.12+i*.42}
    <g transform="translate({mix(145,i?201:97,spread)} {mix(117+side*25,i?132:113,spread)}) scale({mix(1.25,1.02,spread)} {mix(.97,.82,spread)})">
      <Dice kind="pepper" red progress={part(p,start,start+.42)} knife={p>=start && p<start+.42} />
    </g>
  {/each}
{:else if step===12}{@render peelRinse()}
{:else if step===13}{@render grate()}
{/if}
