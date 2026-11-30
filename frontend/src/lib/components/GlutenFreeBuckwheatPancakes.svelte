<svelte:options namespace="svg" />

<script lang="ts">
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { batterBowl, beat, cupPour } from './PancakeBatter.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import CrepePrep from './MeatCroquettesCrepes.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import Skillet from './Skillet.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import ThinPancake from './ThinPancake.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { timer } from './PadThai.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const eggBatter = 'hsl(46 60% 75%)';
  const grains = Array.from({ length: 28 }, (_, i) => {
    const r = Math.sqrt((i + .5) / 28);
    return { i, x: r * Math.cos(i * 2.4), y: r * Math.sin(i * 2.4) };
  });
</script>

{#snippet flour(mixed: number, left = 1)}
  {@const height = mix(27, 12, mixed)}
  {#if left > 0}
    <g transform="scale({Math.sqrt(left)} {left})">
      <path d="M-58 2 Q-50 -3 -42 -4 Q-32 {-height*.48} -22 {-height*.53} Q-8 {-height-4} 0 {-height} Q13 {-height+1} 20 {-height*.66} Q34 {-height*.43} 43 -5 Q54 -3 59 2 Q50 8 24 10 Q-22 14 -52 6Z" fill="#c4b099" stroke="#9b8572" stroke-width="1.3" />
      {#each grains as g (g.i)}
        <ellipse cx={50*g.x} cy={-height*.32*(1-Math.abs(g.x))+g.y*(6+height*.18)} rx={.85+(g.i%3)*.27} ry=".68" fill={g.i%4 ? '#98816d' : '#f5e5c9'} stroke="none" />
      {/each}
    </g>
  {/if}
{/snippet}

{#snippet granules(t: number, x: number, top: number, floor: number, white: string)}
  {#each grains as g (g.i)}
    {@const f = part(t, g.i*.019, .43+g.i*.019)}
    {#if f>0 && f<1}<circle cx={x+g.x*(2+6*f)} cy={mix(top,floor,f*f)} r={.92+(g.i%2)*.34} fill={white} stroke="#ada38f" stroke-width=".45" />{/if}
  {/each}
{/snippet}

{#snippet mixMarks(t: number)}
  {#if t>0 && t<1}
    <g fill="none" stroke="#b6a082" stroke-width="1.5" opacity={Math.sin(t*Math.PI)} transform="translate({5*Math.sin(t*8*Math.PI)} 0)">
      <path d="M-48 -1 Q-30 -12 -3 -6 M40 1 Q26 10 5 7 M-27 4 Q-15 9 -5 5" />
    </g>
  {/if}
{/snippet}

{#snippet oilPan(amount: number)}
  <Skillet />
  {#if amount>0}
    <g transform="translate({mix(159,146,amount)} 120) scale({Math.sqrt(amount)})" stroke="none">
      <ellipse rx="93" ry="29" fill="#d2bb7d" opacity={.19+.44*(1-amount)} />
      <path d="M-71 12 q22 7 47 7 m33 -37 q27 -1 46 5" fill="none" stroke="#dac891" stroke-width="1.7" opacity=".64" />
    </g>
  {/if}
{/snippet}

{#snippet cook(t: number)}
  {#if t < .39}
    <CrepePrep step={25} progress={part(t,0,.39)} />
  {:else if t < .72}
    <CrepePrep step={26} progress={part(t,.39,.72)} />
  {:else}
    {@const check = ease(t,.78,.88)-ease(t,.93,1)}
    {@const under = ease(t,.73,.81)-ease(t,.94,1)}
    {@render burner(146,170,1)}{@render oilPan(1)}
    {#if under>0}<g transform="translate({248-42*under} {128-5*check-17*(1-under)}) rotate(-12) scale(.72)" opacity={under}>{@render spatula()}</g>{/if}
    <g transform="translate(146 120)">
      {#if check > 0}
        <defs>
          <clipPath id="{id}-flat"><rect x="-93" y="-32" width="142.5" height="64" /></clipPath>
          <clipPath id="{id}-edge"><rect x="48" y="-32" width="45" height="64" /></clipPath>
        </defs>
        <g clip-path="url(#{id}-flat)"><g transform="scale(1 -1)"><ThinPancake brown={.75} /></g></g>
        <g transform="translate(48 0) matrix(1 {-check*.21} 0 1 0 0) translate(-48 0)" clip-path="url(#{id}-edge)"><g transform="scale(1 -1)"><ThinPancake brown={.75} /></g></g>
        <path d="M48 22 Q73 {15-2*check} 86 {-4-8*check} Q87 {8-2*check} 75 13 Q60 21 48 22Z" fill="#d5a166" stroke="#ae814b" stroke-width="1.2" opacity={check} />
      {:else}
        <g transform="scale(1 -1)"><ThinPancake brown={.75} /></g>
      {/if}
    </g>
  {/if}
{/snippet}

{#snippet transfer(px: number, py: number, size: number, move: number, tool: number, layer: number)}
  {@const x = mix(px,235+2*layer,move)}
  {@const y = mix(py,145-4.5*layer,move)-29*Math.sin(Math.PI*move)}
  {#if tool > 0}
    <g transform="translate({x+18+mix(44,18,move)*(1-tool)} {y+6-12*(1-tool)}) rotate(-9) scale(.67)" opacity={tool}>{@render spatula()}</g>
  {/if}
  <g transform="translate({x} {y}) scale({mix(size,.7,move)} {-mix(size,.5,move)})"><ThinPancake brown={.75} /></g>
{/snippet}

<g stroke="#41382d" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}
    {@const salt = part(p,0,.26)}
    {@const sweet = part(p,.19,.61)}
    {@const carry = ease(sweet,.03,.43)}
    {@const tip = ease(sweet,.39,.56)-ease(sweet,.77,.94)}
    {@const emptied = ease(sweet,.49,.79)}
    {@const whisk = part(p,.54,1)}
    {@const mixed = ease(whisk,.16,.85)}
    <g transform="translate(158 128)">
      {@render bowl()}{@render flour(mixed)}
      {#each grains as g (g.i)}
        {@const deposited = g.i%3 ? ease(sweet,.60+g.i*.007,.65+g.i*.007) : ease(salt,.27+g.i*.013,.34+g.i*.013)}
        {#if deposited>0 && mixed<1}<ellipse cx={(g.i%3?-18:18)+g.x*(5+25*mixed)} cy={-10+g.y*(3+3*mixed)} rx={1.3*deposited} ry=".9" fill="#fff7e1" stroke="none" opacity={1-mixed} />{/if}
      {/each}
      {@render mixMarks(whisk)}
    </g>
    {#if salt<1}
      <g transform="translate(0 {-25*ease(salt,.72,1)})" opacity={1-ease(salt,.72,1)}>{@render shaker(176,false,salt)}</g>
      {@render granules(part(salt,.07,.8),177,63,114,'#fffdf2')}
    {/if}
    {#if sweet<1}
      <g transform="translate({51-68*ease(sweet,.79,1)} 91) scale(.43)" opacity={1-ease(sweet,.79,1)}>
        {@render batterBowl('#f4ecda')}
        {#each grains as g (g.i)}<rect x={g.x*53} y={g.y*8-2} width="3.5" height="2.7" fill={g.i%2?'#fffdf4':'#d6cbb0'} stroke="none" />{/each}
      </g>
      <g transform="translate({mix(53,141,carry)+48*ease(sweet,.79,1)} {mix(89,65,carry)-17*Math.sin(Math.PI*carry)-36*ease(sweet,.79,1)}) rotate({-42*tip}) scale(.69)" opacity={1-ease(sweet,.8,1)}>
        {@render spoon()}
        {#if emptied<1}<path d="M-13 2 Q-10 -4 -5 -5 Q1 -10 8 -6 L13 -3 Q3 2 -12 4Z" transform="scale({1-emptied})" fill="#fff8e6" stroke="#c2b79d" stroke-width="1.2" />{/if}
      </g>
      {@render granules(part(sweet,.47,.86),140,68,116,'#fff4d7')}
    {/if}
    {@render beat(158,123,whisk)}
  {:else if step===2}
    {@const jug = part(p,.09,.92)}
    {@const milk = ease(jug,.266,.74)}
    {@const blend = ease(jug,.31,.89)}
    {@const whisk = part(p,0,1)}
    <g transform="translate(158 128)">
      {@render batterBowl(`hsl(46 ${26+16*blend}% ${93-11*blend}%)`,milk)}
      {@render flour(1,1-ease(jug,.28,.66))}
      {#if milk>0 && blend<1}
        {#each grains as g (g.i)}
          <ellipse cx={47*g.x+4*Math.sin(p*29+g.i)} cy={8*g.y} rx={(2.2+g.i%3)*Math.sqrt(milk)*(1-blend)} ry={1.7*Math.sqrt(milk)*(1-blend)} fill="#baaa93" stroke="none" />
        {/each}
      {/if}
      {@render mixMarks(whisk)}
    </g>
    {@render cupPour(jug,123,129,'#fff9e8',.97,74)}
    {@render beat(161,126,whisk)}
  {:else if step===3}
    <CrepePrep step={21} progress={p} />
  {:else if step===4 || step===6}
    {@const rest = step===4 ? ease(p,.08,.92) : 1}
    {@const stir = step===6 ? part(p,.15,.83) : 0}
    {@const angle = stir*6*Math.PI}
    {@const dip = step===6 ? ease(p,.03,.16)-ease(p,.83,.98) : 0}
    <g transform="translate(158 128)">
      {@render batterBowl(eggBatter)}
      {#each grains as g (g.i)}
        {@const swirl = angle*(.66+.22*(g.i%3))}
        <ellipse cx={53*(g.x*Math.cos(swirl)-g.y*Math.sin(swirl))} cy={9*(g.x*Math.sin(swirl)+g.y*Math.cos(swirl))} rx=".95" ry=".57" fill="#ad936d" stroke="none" />
        {#if step===4 && g.i%3===0 && rest<1}
          {@const r = (2.1+g.i%4)*(1-ease(rest,.03+g.i*.013,.45+g.i*.016))}
          <ellipse cx={g.x*47} cy={g.y*8} rx={r} ry={r*.52} fill="#f5e5b7" stroke="#bda980" stroke-width={r*.22} />
        {/if}
      {/each}
      {@render mixMarks(stir)}
    </g>
    {#if step===4}
      <g transform="translate(27 24) scale(1.15)">{@render timer('15–20 min',rest)}</g>
    {:else if dip>0}
      <g opacity={Math.min(1,dip*4)}><WoodenSpoon x={158+39*Math.sin(angle)+33*(1-dip)} y={128+7*Math.cos(angle)-43*(1-dip)} angle={26+15*Math.sin(angle)} /></g>
      <path d="M{152+39*Math.sin(angle)} {131+7*Math.cos(angle)} q6 2 12 -1" fill="none" stroke={eggBatter} stroke-width="3" opacity={dip} />
    {/if}
  {:else if step===5}
    {@const oilTime = .62*p}
    {@const oil = ease(oilTime,.046,.33)}
    {@const warm = ease(p,.46,.88)}
    {@render burner(146,170,.70*ease(p,.02,.31))}{@render oilPan(oil)}
    {@render oilBottle(oilTime)}
    <g opacity={warm} fill="none" stroke="#ede0ae" stroke-width="1.65">
      <path d="M{94+4*warm} 122 q6 -2 12 -.5 t12 -.5 M165 111 q6 -2 11 -.5 t11 -.5" />
    </g>
    <g opacity={ease(p,.48,.72)} transform="translate(146 67)" stroke="#c4b99e" stroke-width="1.3">
      <path d="M-100 -3 v6 m0 -3 h73 m54 0 h73 m0 -3 v6" fill="none" />
      <text y="4" text-anchor="middle" stroke="none" fill="#dfd6c2" font-size="12" font-family="sans-serif">24 cm</text>
    </g>
  {:else if step===7}
    <CrepePrep step={24} progress={p} />
  {:else if step===8}
    {@render cook(p)}
  {:else if step===9}
    {@const frame = ease(p,0,.14)}
    {@const px = mix(146,82,frame)}
    {@const py = mix(120,113,frame)}
    {@const size = mix(1,.68,frame)}
    {@const head = part(p,.325,.35)}
    {@const tail = part(p,.405,.433)}
    {@const poured = ease(p,.35,.433)}
    {@const spread = ease(p,.37,.47)}
    {@const roll = 7*Math.sin(spread*2*Math.PI)}
    <g transform="translate({px} {py}) scale({size}) translate(-146 -120)">
      {#if p>=.47 && p<.82}
        {@render cook(part(p,.47,.82))}
      {:else}
        {@render burner(146,170,1-ease(p,.85,.93))}
        <g transform="rotate({roll} 146 120)">
          {@render oilPan(1)}
          {#if poured>0 && p<.47}
            <g transform="translate({146+roll} 120) scale({Math.sqrt(poured)*(.36+.64*spread)} {Math.sqrt(poured)*(.43+.57*spread)})">
              <ThinPancake brown={0} /><ellipse rx="59" ry="16" stroke="none" fill="#f1e2bb" />
            </g>
          {/if}
        </g>
      {/if}
    </g>
    <g transform="translate(235 146) scale(.86)" opacity={ease(p,.055,.14)}>{@render plate()}</g>
    {@render transfer(px,py,size,ease(p,.13,.28),ease(p,.085,.13)-ease(p,.28,.315),0)}
    {#if p>.275 && p<.46}
      {@const tip = ease(p,.29,.33)-ease(p,.41,.455)}
      <g transform="translate({px} 76) rotate({-42*tip}) scale(.83) translate(24 1)" opacity={ease(p,.275,.305)-ease(p,.432,.46)}>
        <KitchenLadle full={1-ease(p,.325,.405)} liquid={eggBatter} />
      </g>
      {#if head>tail}<path d="M{px} 76 q-4 18 0 {py-76}" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke={eggBatter} stroke-width="3.6" />{/if}
    {/if}
    {#if p>=.82}
      {@render transfer(px,py,size,ease(p,.86,.96),ease(p,.82,.86)-ease(p,.96,1),1)}
    {/if}
  {/if}
</g>
