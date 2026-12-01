<svelte:options namespace="svg" />

<script module lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner, fat, stream } from './CarbonaraFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { stir } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { porkCube } from './PaprikaCreamPorkStewFood.svelte';
  import { morsel } from './CurryWithZucchiniChickpeasAndMushroomsFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { batterBowl, beat, cupPour } from './PancakeBatter.svelte';
  import { part, ease, mix, spoon } from './ZucchiniKitchen.svelte';

  export { finishedPan };
  export const sauceColor = '#d9bc97';
  const onion = sites(24);
  const fungi = sites(15);
  const flour = sites(12);
  const seasonings = ['salt','pepper','nutmeg'] as const;
  // Final positions of the seared loin in PaprikaCreamPorkStew, step 13.
  const pork = [[-53,-10],[-24,-16],[11,-17],[45,-12],[-66,4],[-28,2],[5,0],[61,3],[-37,17],[0,17],[36,14]];
</script>

<script lang="ts">
  let { step, progress: p }: { step: number; progress: number } = $props();
</script>

{#snippet pan(oil: number)}
  <Skillet />
  {#each [-57,-24,8,31,54] as x,i (x)}<path d="M{146+x} {118+(i%3-1)*12} l7 1 m3 -1 3 0" stroke="#926846" stroke-width="2.3" />{/each}
  {@render fat(oil,.52)}
{/snippet}

{#snippet vegetables(kind:'onion'|'mushroom', load:number, brown:number, turning:number, level=1)}
  {@const pieces = kind==='onion'?onion:fungi}
  {#each pieces as s (s.i)}
    {@const r=s.i/(pieces.length-1)}
    {@const angle=.43*Math.sin(turning*Math.PI)*Math.sin(turning*Math.PI*4+s.x)}
    {@const x=146+level*80*(Math.cos(angle)*s.x-Math.sin(angle)*s.y)}
    {@const y=119+level*21*(Math.sin(angle)*s.x+Math.cos(angle)*s.y)}
    {@const size=kind==='onion'?.94-.14*brown:1.04-.18*brown}
    <g transform="{feedPose(load,116,66,43,s.x,s.y,r,x,y)} rotate({s.angle+angle*55}) scale({size})">
      {@render morsel(kind,s.i,brown)}
      {#if kind==='onion'}
        <path d="M-4 -2 L0 -5 5 -3 V3 L1 5 -4 3Z" fill="#d5a657" stroke="#ac834c" stroke-width=".75" opacity={.75*brown} />
        <path d="M-3.5 2 l4.4 2.2 3.6 -1.6" stroke="#aa713f" stroke-width="1.2" fill="none" opacity={.9*brown} />
      {/if}
    </g>
  {/each}
{/snippet}

{#snippet liquid(stock:number, cream:number, thick:number, level=1)}
  {#if stock>0}
    <ellipse cx={mix(174,146,stock)} cy="120" rx={93*stock*level} ry={29.5*stock*level}
      fill={cream===1?sauceColor:`rgb(${mix(174,217,cream)} ${mix(132,188,cream)} ${mix(74,151,cream)})`} stroke="none" />
    {#if thick>0}<g opacity={thick} transform="translate(146 120) scale({level})" fill="none" stroke="#f3d9b8" stroke-width="2.1">
      <path d="M-72 -2 q8 -6 22 -6 M14 16 q16 1 32 -4 M58 -12 l9 2" />
    </g>{/if}
  {/if}
{/snippet}

{#snippet finishedPan(level=1)}
  {@render pan(.64)}{@render liquid(1,1,1,level)}
  {@render vegetables('onion',1,1,0,level)}{@render vegetables('mushroom',1,1,0,level)}
{/snippet}

{#snippet transferMeat()}
  {@const zoom=ease(p,.43,.65)}
  {@const tilt=ease(p,.56,.73)}
  {@const leave=ease(p,.87,.99)}
  {@const sx=mix(207,164,zoom)-48*leave}
  {@const sy=mix(150,93,zoom)-15*leave}
  {@const scale=mix(1,.57,zoom)}
  {@const panPose=`translate(${sx} ${sy}) rotate(${30*tilt}) scale(${scale}) translate(-207 -150)`}
  <g transform="translate({mix(146,78,zoom)} {mix(169,147,zoom)}) scale({scale})">{@render burner(0,0,.8*(1-zoom))}</g>
  <g transform="translate({201+132*(1-zoom)} 149) scale(1.31 1.28)" opacity={zoom}>{@render plate()}</g>
  <g transform={panPose}>
    <Skillet /><ellipse cx="159" cy="121" rx="56" ry="14" fill="#d8af58" fill-opacity=".8" stroke="none" />
  </g>
  {#each pork as xy,i (xy)}
    {@const at=.61+i*.014}
    {@const slip=ease(p,at,at+.075)}
    {@const drop=part(p,at+.075,at+.17)}
    {#if drop===0}
      <g transform="{panPose} translate({mix(146+xy[0],207,slip)} {mix(118+xy[1],150,slip)}) rotate({i%3*9-8}) scale(.89)">
        {@render porkCube(1)}
        <path d="m-5 -3 1 0 m7 1 1 .3" stroke="#594938" stroke-width="1.6" opacity={zoom}/>
      </g>
    {:else}
      <g transform="translate({mix(164,201+xy[0]*.91,drop)} {mix(93,147+xy[1]*.83,drop*drop)}) rotate({i%3*9-8+30*(1-drop)}) scale({mix(.51,.89,drop)})">
        {@render porkCube(1)}<path d="m-5 -3 1 0 m7 1 1 .3" stroke="#594938" stroke-width="1.6" />
      </g>
    {/if}
  {/each}
  {#if zoom<1}<g transform={panPose} opacity={1-zoom}>
    {@render seasoning(part(p,0,.23),'salt',133,117,43)}
    {#if p>=.22}{@render seasoning(part(p,.22,.46),'pepper',159,121,42)}{/if}
  </g>{/if}
{/snippet}

{#snippet fryVegetables(mushrooms:boolean)}
  {@const load=mushrooms?part(p,0,.48):part(p,.19,.61)}
  {@const brown=ease(p,mushrooms?.47:.52,.96)}
  {@const turn=part(p,mushrooms?.41:.48,.975)}
  {@const juices=mushrooms?(ease(p,.31,.53)-ease(p,.57,.91)):0}
  {@render burner(146,169,.91)}{@render pan(mushrooms?.84:.25+.59*ease(p,.07,.22))}
  {#if juices>0}<ellipse cx="146" cy="120" rx={79*Math.sqrt(juices)} ry={24*Math.sqrt(juices)} fill="#a18e70" stroke="#b59d76" stroke-width="1.1" />{/if}
  {#if load<1}<g transform={tipPose(load,116,66,43,67)}>{@render plate()}</g>{/if}
  {@render vegetables('onion',mushrooms?1:load,mushrooms?1:brown,turn)}
  {#if mushrooms}{@render vegetables('mushroom',load,brown,turn)}{:else}{@render oilBottle(p)}{/if}
  {@render bubbles(p,146,119,72,17,.64*juices)}{@render stir(turn)}
  <g transform="translate(156 94)">{@render steam(p,mushrooms?.36*brown+.41*juices:.31*brown)}</g>
{/snippet}

{#snippet whiskCream()}
  {@const pour=part(p,0,.31)}
  {@const whisk=part(p,.56,.98)}
  {@const smooth=ease(whisk,.12,.87)}
  <g transform="translate(147 126) scale(1.14)">{@render batterBowl('#fff4da',ease(pour,.25,.7))}</g>
  {#each [0,1] as i (i)}
    {@const t=part(p,.22+i*.17,.42+i*.17)}
    {@const enter=ease(t,0,.19)}
    {@const tip=ease(t,.20,.53)}
    {@const leave=ease(t,.67,1)}
    {@const x=131+i*33}
    {#if t>0 && t<1}
      <g transform="translate({x+30*(1-enter)+29*leave} {80-16*(1-enter)-25*leave}) rotate({39*tip}) scale(.91)" opacity={enter*(1-leave)}>
        {@render spoon()}<path d="M-13 1 Q-11 -4 -8 -4 Q-4 -11 3 -8 Q11 -8 12 -3 Q7 1 -2 4Z" fill="#fff9e9" stroke="#b9aa89" stroke-width="1.1" opacity={1-ease(t,.28,.59)} />
      </g>
    {/if}
    {#each flour as f (f.i)}
      {@const fall=part(t,.31+f.i*.014,.63+f.i*.017)}
      {#if fall>0 && smooth<1}<ellipse cx={x+mix(f.x*6,f.x*14,fall)+12*smooth*f.y} cy={mix(81,124+4*f.y,fall*fall)} rx={2.2+(1.2+f.i%2)*fall} ry={1.6+1.5*fall} fill="#fffdf2" stroke="#d9ccad" stroke-width=".8" opacity={1-smooth} />{/if}
    {/each}
  {/each}
  <path d="M108 127 q6 6 22 5 t28 -4 q24 -8 35 -2" fill="none" stroke="#e1cfae" stroke-width="2.3" opacity={Math.sin(whisk*Math.PI)} />
  {@render cupPour(pour,181,125,'#fff3d4',.83,65)}{@render beat(147,124,whisk)}
{/snippet}

{#if step===6}{@render transferMeat()}
{:else if step===9 || step===10}{@render fryVegetables(step===10)}
{:else if step===11}
  {@const pour=part(p,0,.65)}
  {@const stock=ease(pour,.245,.72)}
  {@const boil=ease(p,.52,.9)}
  {@render burner(146,169,.94)}{@render pan(.84)}{@render liquid(stock,0,0)}
  {@render vegetables('onion',1,1,0)}{@render vegetables('mushroom',1,1,0)}
  {@render cupPour(pour,178,120,'#bc914f',1,65)}{@render bubbles(p,146,120,81,22,boil)}
  {#if boil>0}
    <g fill="#c69e64" stroke="#ffe0a6" stroke-width="1.7" opacity={boil}>
      {#each [[81,123],[112,102],[145,132],[180,108],[206,125]] as xy,i (xy)}
        {@const rise=(p*5+i*.37)%1}
        <ellipse cx={xy[0]} cy={xy[1]-rise*2} rx={2.2+3.1*rise} ry={1.4+1.9*rise} opacity={1-.52*rise} />
      {/each}
    </g>
  {/if}
  <g transform="translate(149 93)">{@render steam(p,.26+.65*boil)}</g>
{:else if step===12}{@render whiskCream()}
{:else if step===13}
  {@const pour=part(p,0,.50)}
  {@const empty=ease(pour,.22,.76)}
  {@const turn=part(p,.30,.97)}
  {@const blended=ease(p,.34,.78)}
  {@const thick=ease(p,.68,.96)}
  {@render burner(146,169,.68)}{@render pan(.84)}{@render liquid(1,blended,thick)}
  {#if empty>0 && blended<1}
    <g transform="translate(136 120) scale({empty})" opacity={1-blended}>
      <path d="M-36 1 Q-37 -7 -23 -9 Q-11 -11 1 -8 Q12 -13 22 -7 Q38 -4 36 2 Q26 12 10 8 Q-1 13 -15 7 Q-31 10 -36 1Z" fill="#fff0d4" stroke="none" />
    </g>
  {/if}
  {@render vegetables('onion',1,1,turn)}{@render vegetables('mushroom',1,1,turn)}
  <path d="M84 118 Q106 134 134 125 T198 118 Q211 118 210 113" fill="none" stroke="#f4dbb8" stroke-width={5*Math.sin(Math.PI*blended)} />
  {@render bubbles(p*(1-.27*thick),146,120,76,21,.58-.33*thick)}
  {#if pour<1}<g transform={tipPose(pour,132,64,43,71)}>{@render batterBowl('#fff0d4',1-empty)}</g>{/if}
  {@render stream('M132 64 Q138 85 136 120',.18,.79,pour,'#fff0d4',6)}
  {@render stir(turn)}<g transform="translate(155 95)">{@render steam(p,.58)}</g>
{:else if step===14}
  {@render burner(146,169,.46)}{@render finishedPan()}
  {@render bubbles(p*.73,146,120,76,21,.25)}
  {#each seasonings as kind,i (kind)}
    {#if p>=i*.315}{@render seasoning(part(p,i*.315,.32+i*.315),kind,120+i*27,119,29)}{/if}
  {/each}
  <g transform="translate(154 94)">{@render steam(p,.47)}</g>
{/if}
