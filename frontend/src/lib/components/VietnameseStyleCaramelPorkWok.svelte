<svelte:options namespace="svg" />
<script lang="ts">
  import { burner, wok, bowl } from './KitchenWok.svelte';
  import { oilBottle, thermometer, steam } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { minutes } from './ChickenMandiFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { hotPad } from './LambTagineFood.svelte';
  import { measure } from './SzechuanBeefFood.svelte';
  import { pourCup } from './SweetAndSourChickenFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { ease, part, mix, spoon } from './ZucchiniKitchen.svelte';
  import { pork, aromatic, sauce, aromatics, seasonedPork, stirrer, porkSites, spices, plateX, plateY, plateDX, plateDY, rim, turn, orbitX, orbitY } from './VietnameseStyleCaramelPorkFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const sugar = sites(38);
  const doses = [[.26,.435,-26],[.44,.615,2],[.62,.755,25]];
</script>

{#snippet reserved()}
  <g transform="translate({plateX} {plateY})">
    <g transform="scale({rim/67})">{@render plate()}</g>
    {#each porkSites as s (s.i)}<g transform="translate({plateDX(s.x)} {plateDY(s.y)}) rotate({s.angle}) scale({s.size*.7})">{@render pork(s.i,1)}</g>{/each}
  </g>
{/snippet}

{#snippet soften()}
  {@const load=part(p,.19,.49)}
  {@const stir=part(p,.47,.95)}
  {@const a=turn(stir)}
  {@const soft=ease(stir,.17,.89)}
  {@render reserved()}{@render burner(mix(1,.32,ease(p,.02,.15)))}
  <g transform="translate(144 121)">{@render wok(.34+.37*ease(p,.051,.157)-.26*soft)}</g>
  {#if p>=.15 && load<1}<g opacity={ease(p,.15,.19)} transform="translate(320 0) scale(-1 1)"><g transform={tipPose(load,146,69,41,67)}>{@render plate()}</g></g>{/if}
  {#if p>=.15}
    <g transform="translate(320 0) scale(-1 1)" opacity={ease(p,.15,.19)}>
      {#each spices as s (s.i)}
        {@const cluster=s.i%5<3?-.43:s.i%5===3?.2:.61}
        <g transform={feedPose(load,146,69,41,cluster+s.x*.30,s.y*.69,s.i/(spices.length-1),176-orbitX(71*s.x,15*s.y,a),121+orbitY(71*s.x,15*s.y,a))}><g transform="scale(-1 1) rotate({s.angle+15*Math.sin(a)})">{@render aromatic(s.i,soft)}</g></g>
      {/each}
    </g>
  {/if}
  {@render stirrer(stir,144,121)}
  {#if stir>0}<g opacity={ease(stir,0,.14)}>{@render clock(249,51,'2 min',stir)}</g>{/if}
  {#if p<.191}{@render oilBottle(.30*part(p,0,.191))}{/if}
{/snippet}

{#snippet dissolve()}
  {@const dry=part(p,.018,.27)}
  {@const fish=part(p,.265,.44)}
  {@const water=part(p,.434,.66)}
  {@const stir=part(p,.60,.965)}
  {@const a=turn(stir)}
  {@const amount=.14*ease(fish,.34,.72)+.86*ease(water,.34,.76)}
  {@const boil=ease(p,.68,.94)}
  {@render reserved()}{@render burner(mix(.32,1,ease(p,.45,.69)))}
  <g transform="translate(144 121)">
    {@render wok(.45)}{@render sauce(amount,0,boil,p)}{@render aromatics(1,a)}
  </g>
  {#if dry<1}<g transform={tipPose(dry,164,64,26,30)}>{@render bowl()}</g>{/if}
  {#each sugar as s (s.i)}
    {@const ax=-7+s.x*(16+37*stir)}
    {@const ay=2+s.y*(4+9*stir)}
    {@const melt=ease(stir,.10+.008*s.i,.58+.008*s.i)}
    {#if melt<1}<g transform={feedPose(dry,164,64,26,s.x,s.y,s.i/(sugar.length-1),144+orbitX(ax,ay,a),121+orbitY(ax,ay,a))} opacity={1-melt}>
      <g transform="rotate({s.angle}) scale({1-.72*melt})" stroke-width=".65"><path d="m-3 -.5 .8 -1.9 2.4 -.8 2.9 1.4 .3 2 -2.3 1.5 -3 -.5Z" fill={s.i%3?'#ac7541':'#c99860'} stroke="#8d5a35"/><path d="m-1.6 -1.4 1 -.4m1.3 1.1 .7 -.4" stroke="#e9c48e"/></g>
    </g>{/if}
  {/each}
  {#if p>=.265 && fish<1}{@render measure(fish,131,69,140,121,'#7c4c28',.76)}{/if}
  {#if p>=.434 && water<1}{@render pourCup(water,182,61,163,120,'#add5db',.79,.83)}{/if}
  {@render stirrer(stir,144,121)}
  {#if boil>0}<g opacity={.7*boil}>{@render steam(141,105,p)}</g>{/if}
{/snippet}

{#snippet glazePork()}
  {@const load=part(p,0,.35)}
  {@const glaze=ease(p,.34,.82)}
  {@const motion=1.6*(1-ease(p,.63,.85))*ease(p,.20,.34)}
  {@render burner(1)}
  <g transform="translate(144 121)">{@render wok(0)}{@render sauce(1,glaze,1-.48*glaze,p)}{@render aromatics(1)}</g>
  {#if load<1}<g transform={tipPose(load,plateX+rim,plateY,rim,67)}>{@render plate()}</g>{/if}
  {#each porkSites as s (s.i)}
    {@const landed=ease(load,.24+.36*s.i/11,.43+.36*s.i/11)}
    <g transform={feedPose(load,plateX+rim,plateY,rim,plateDX(s.x)/(rim*.76),plateDY(s.y)/(rim*.22),s.i/11,144+s.x,121+s.y+motion*Math.sin(28*p+s.i))}><g transform="rotate({s.angle+10*Math.sin(landed*Math.PI)}) scale({s.size*mix(.7,1,landed)})">{@render pork(s.i,1,glaze)}</g></g>
  {/each}
  <g opacity={.7}>{@render steam(135,103,p)}</g>
  {#if load>.76}<g opacity={ease(load,.76,.98)}>{@render minutes(75,41,'8–10 min',part(p,.30,.85))}</g>{/if}
  <g transform="translate(-16 -1)">{@render thermometer(p,'63°C')}</g>
{/snippet}

{#snippet rest()}
  {@const move=ease(p,.12,.48)}
  {@const elapsed=part(p,.48,.96)}
  <g transform="translate({-224*move} 0)">{@render burner(1-ease(p,.17,.42))}</g>
  <g opacity={move} transform="translate({380-224*move} 174)">{@render hotPad()}</g>
  <g transform="translate({144+12*move} {121-9*move-22*Math.sin(Math.PI*move)})">
    {@render wok(0)}{@render sauce(1,1,.52*(1-ease(p,.12,.5)),p)}{@render aromatics(1)}{@render seasonedPork(1)}
    <g opacity={mix(.68,.24,elapsed)}>{@render steam(-9,-17,p)}</g>
  </g>
  {#if p<.12}<g transform="translate({-16+17*ease(p,0,.12)} {-1-34*ease(p,0,.12)})" opacity={1-ease(p,.015,.12)}>{@render thermometer(1,'63°C')}</g>{/if}
  {#if move>.8}<g opacity={ease(move,.8,1)}>{@render clock(106,46,'3 min',elapsed)}</g>{/if}
{/snippet}

{#snippet season()}
  {@const sample=part(p,.008,.25)}
  {@const dip=ease(sample,.04,.32)}
  {@const lift=ease(sample,.46,.98)}
  {@const stir=part(p,.72,.975)}
  {@const a=turn(stir)}
  {@const blend=ease(stir,.12,.85)}
  <g transform="translate(164 174)">{@render hotPad()}</g>
  <g transform="translate(164 112)">
    {@render wok(0)}{@render sauce(1,1,0,p,blend)}{@render aromatics(1,a)}
    {#each doses as d,i (d)}
      {@const fed=ease(part(p,d[0],d[1]),.32,.72)}
      {@const r=Math.sqrt(fed)*(1-blend)}
      {#if r>0}<g transform="translate({orbitX(d[2],4,a)} {orbitY(d[2],4,a)}) scale({r})"><path d="M-12 .5Q-8 -3 -2 -2.9Q2 -4 7 -2Q14 -.8 13 1.5Q8 4 0 3Q-9 4 -12 .5Z" fill={i===2?'#864b23':'#bf492a'} stroke={i===2?'#6c3e22':'#953820'} stroke-width=".85"/><path d="M-6 -.8l5 -.9" stroke="#efa26c" stroke-width="1"/></g>{/if}
    {/each}
    {@render seasonedPork(1,a)}
  </g>
  {#if sample<1}
    <g transform="translate({mix(109,131,dip)-70*lift} {mix(59,121,dip)-124*lift}) rotate({-10+14*dip-22*lift}) scale(.78)">
      {@render spoon()}
      {#if dip>.97}<ellipse rx={12*ease(sample,.30,.45)} ry={4.9*ease(sample,.30,.45)} fill="#925124" stroke="#b57a45" stroke-width=".7" transform="rotate(-20)"/>{/if}
    </g>
  {/if}
  {#each doses as d,i (d)}{#if p>=d[0] && p<d[1]}{@render measure(part(p,d[0],d[1]),153+i*15,59,164+d[2],116,i===2?'#875128':'#c34829',i===2?.51:.65)}{/if}{/each}
  {@render stirrer(stir,164,112,46)}
{/snippet}

{#if step===6}{@render soften()}{:else if step===7}{@render dissolve()}{:else if step===8}{@render glazePork()}{:else if step===9}{@render rest()}{:else if step===10}<g transform="translate(-8 0)">{@render season()}</g>{/if}
