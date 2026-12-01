<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, stream } from './CarbonaraFood.svelte';
  import { bubbles, steam, plate } from './PierogiFood.svelte';
  import { timer } from './PadThai.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { pieces, morsel, stockCube, chunky, smooth, pitcher, water, cream } from './CreamyCornSoupRecipeFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const spots=sites(18);
  const piles={corn:[-.34,0,.49,.79],potato:[.48,-.22,.30,.43],scallion:[.28,.55,.18,.23],garlic:[-.09,-.64,.18,.13],cilantro:[-.1,.59,.22,.21]};
  const ticks=sites(20);
</script>

{#snippet vessel(heat:number)}
  <g transform="translate(160 112) scale(1.13) translate(-160 -112)">{@render burner(160,172,heat)}<SoupVessel fill="#877260"/></g>
{/snippet}
{#snippet addSeason(t:number,pepper:boolean,cx:number)}
  {@const tilt=ease(t,.06,.33)}
  {@const out=ease(t,.70,1)}
  <g transform="translate({cx+34*out} {63-37*out}) rotate({-37*tilt}) scale(.69)" opacity={1-out}>{@render spoon()}
    <path d="M-12 1 q0 -6 6 -7 q8 -5 16 -1 q5 4 -4 7 q-9 5 -18 1Z" fill={pepper?'#504439':'#fffae8'} stroke={pepper?'#3e322a':'#c8b994'} opacity={1-ease(t,.16,.50)} stroke-width="1"/>
  </g>
  {#each spots as s (s.i)}
    {@const at=.17+s.i*.016}
    {@const fall=part(t,at,at+.28)}
    {#if fall>0}<ellipse cx={cx+mix(s.x*5,22*s.x,fall)} cy={mix(63+s.y*2,112+8*s.y,fall*fall)} rx="1" ry=".75" stroke-width=".45" fill={pepper?'#554438':'#fff8df'} stroke={pepper?'#493729':'#b8a57e'}/>{/if}
  {/each}
{/snippet}

{#snippet assemble()}
  {@const pour=part(p,0,.30)}
  {@const level=ease(pour,.22,.80)}
  {@const tip=ease(pour,.025,.75)-ease(pour,.84,.97)}
  {@const tilt=-65*tip}
  {@const add=part(p,.28,.69)}
  {@const cubes=part(p,.64,.78)}
  {@render vessel(0)}
  <g transform="translate(160 112) scale(1.13)">{@render chunky(id,level,0,0,p,false)}</g>
  {#if pour<1}
    <g transform="translate({169+54*ease(pour,.83,1)} {62-37*ease(pour,.83,1)}) rotate({tilt}) scale(.67) translate(40 45)" opacity={1-ease(pour,.88,1)}>
      {@render pitcher(id+'-water',.97*(1-level),1,0,tilt,true)}
      <text x="-8" y="-23" fill="#3e585e" stroke="none" font-size="10" font-family="system-ui,sans-serif">6</text><text x="-12" y="23" fill="#3e585e" stroke="none" font-size="9" font-family="system-ui,sans-serif">cups</text>
    </g>
    {@render stream('M169 62 Q162 75 158 113',.18,.83,pour,water,7)}
  {/if}
  {#if p>=.27}
    {@const show=ease(p,.27,.31)}
    <g opacity={show}>
      {#if add<1}<g transform={tipPose(Math.min(add,.81),146,69,55,67)} opacity={1-ease(add,.81,1)}>{@render plate()}</g>{/if}
      {#each pieces as s (s.i)}
        {@const pile=piles[s.kind]}
        <g transform={feedPose(add,146,69,55,pile[0]+s.x*pile[2],pile[1]+s.y*pile[3],s.i/52,160+61.02*s.x,112+13.108*s.y)}><g transform="rotate({s.angle}) scale(.94)">{@render morsel(s)}</g></g>
      {/each}
    </g>
  {/if}
  {#if p>=.625}
    {@const gone=ease(cubes,.64,.98)}
    <g opacity={ease(p,.625,.65)}>
      <g transform="translate({144-45*gone} {67-32*gone}) rotate({32*ease(cubes,.03,.35)}) scale(.9)" opacity={1-gone}>{@render spoon()}</g>
      {#each [0,1] as i (i)}
        {@const fall=part(cubes,.19+i*.20,.52+i*.20)}
        <g transform="translate({mix(139+10*i,160+1.13*(-13+39*i),fall)} {mix(62+4*i,112+1.13*(-4+7*i),fall*fall)}) rotate({-9+i*19+15*fall}) scale(1.05)">{@render stockCube()}</g>
      {/each}
    </g>
  {/if}
  {#if p>=.754 && p<.893}{@render addSeason(part(p,.754,.893),false,144)}{/if}
  {#if p>=.853}{@render addSeason(part(p,.853,.99),true,174)}{/if}
{/snippet}

{#snippet cook()}
  {@const boil=step===8?ease(p,.09,.83):1-.78*ease(p,.055,.34)}
  {@const heat=step===8?ease(p,.01,.22):1-.61*ease(p,.04,.32)}
  {@const tint=step===8?ease(p,.15,.65):1}
  {@render vessel(heat)}
  <g transform="translate(160 112) scale(1.13)">
    {@render chunky(id,1,tint,boil,p,true,1-tint)}
    <g transform="translate(-160 -112)">{@render bubbles(p,boil*.76)}</g>
    {#each ticks as s (s.i)}
      {@const f=(p*4.8+.17*s.i)%1}
      <ellipse cx={55*s.x} cy={11*s.y-1.6*f} rx={(1+f*3.5)*boil} ry={(1+f*1.6)*boil} fill="#ffe6aa" fill-opacity={.31*(1-f)} stroke="#fff1c1" stroke-width={1.2*boil} opacity={boil*(1-.66*f)}/>
    {/each}
    <g transform="translate(0 -14)">{@render steam(p,.16+.84*boil)}</g>
  </g>
  {#if step===9}{@render timer('4 min',part(p,.24,.94))}{/if}
{/snippet}

{#snippet creamSoup()}
  {@const pour=part(p,.01,.49)}
  {@const added=ease(pour,.24,.73)}
  {@const stirring=part(p,.35,.92)}
  {@const turns=stirring*5*Math.PI}
  {@const smoothness=ease(p,.41,.88)}
  {@const sweep=ease(p,.35,.43)-ease(p,.91,.98)}
  {@render vessel(0)}
  <g transform="translate(160 112) scale(1.13)">
    {@render smooth(id,.92+.08*added,smoothness,Math.sin(turns))}
    {#if added>0 && smoothness<1}<g opacity={1-smoothness}>
      <ellipse cx="-3" cy="1" rx={28*added} ry={5.9*added} fill={cream} stroke="none"/>
      <path d="M-3 1 Q-30 -8 -40 -1 Q-45 7 0 8 Q42 10 43 -2 Q41 -11 1 -10" fill="none" stroke={cream} stroke-width={2.6+1.8*added} pathLength="1" stroke-dasharray="{stirring} 2"/>
    </g>{/if}
  </g>
  {#if pour<1}{@render cupPour(pour,161,112,cream,1,63)}{/if}
  {#if sweep>0}<g opacity={sweep}><WoodenSpoon x={160+sweep*43*Math.sin(turns)} y={111+7*Math.cos(turns)-27*(1-sweep)} angle={24+14*Math.sin(turns)}/></g>{/if}
{/snippet}

{#snippet warm()}
  {@const hot=ease(p,.02,.34)}
  {@const clock=part(p,.10,.95)}
  {@const f=clock<.49?part(clock,.07,.38):part(clock,.61,.92)}
  {@const stir=ease(f,0,.18)-ease(f,.81,1)}
  {@const turns=f*3*Math.PI}
  {@render vessel(.64*hot)}
  <g transform="translate(160 112) scale(1.13)">
    {@render smooth(id,1,1,stir*Math.sin(turns))}
    <g transform="translate(0 -15)">{@render steam(p,.13+.68*hot)}</g>
    {#each [-41,-19,36] as x,i (x)}<ellipse cx={x} cy={i===2?4:-6} rx={1.4+hot*((p*3+i*.3)%1)*1.3} ry=".9" fill="none" stroke="#fff2bd" stroke-width="1.1" opacity={hot}/>{/each}
  </g>
  {#if stir>0}<g opacity={stir}><WoodenSpoon x={161+40*stir*Math.sin(turns)} y={109+7*Math.cos(turns)-25*(1-stir)} angle={22+18*Math.sin(turns)}/></g>{/if}
  {@render timer('15 min',clock)}
{/snippet}

{#if step===7}{@render assemble()}
{:else if step===8 || step===9}{@render cook()}
{:else if step===12}{@render creamSoup()}
{:else if step===13}{@render warm()}{/if}
