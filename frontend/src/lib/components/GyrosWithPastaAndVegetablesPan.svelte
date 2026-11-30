<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { stir, oil } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { cupPour, bubbles, stream } from './OssobucoFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { bowl, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { timer } from './PadThai.svelte';
  import { bite, meat, vegetables, pasta, all, spoonfuls, type Bit } from './GyrosWithPastaAndVegetablesFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const broth='#c8a05b';
  const grains=sites(15);
  function panX(b:Bit,t=0){const a=Math.sin(t*4*Math.PI)*.49;return 146+76*(b.x*Math.cos(a)-b.y*Math.sin(a));}
  function panY(b:Bit,t=0){const a=Math.sin(t*4*Math.PI)*.49;return 120+21*(b.x*Math.sin(a)+b.y*Math.cos(a));}
  function panAngle(b:Bit,t:number){return b.angle*.77+17*Math.sin(t*4*Math.PI);}
  function separate(b:Bit){return Math.min(2,Math.max(0,Math.floor((b.x+1)*1.5)));}
  const colorAt=(b:Bit)=>b.kind==='chicken'||b.kind==='onion';
</script>

{#snippet pan(heat:number)}
  {@render burner(146,170,heat)}<Skillet metalHandle />
{/snippet}
{#snippet liquid(amount:number,hot:number)}
  {#if amount>0}
    <ellipse cx={146+14*(1-amount)} cy="122" rx={90*Math.sqrt(amount)} ry={26*Math.sqrt(amount)} fill={broth} stroke="#bb9357" stroke-width="1.2" />
    {#if hot>0}{@render bubbles(p,146,122,77*Math.sqrt(amount),21*Math.sqrt(amount),hot)}{/if}
    <path d="M94 118 q10 -5 19 -6 m56 22 q12 -1 19 -5" fill="none" stroke="#ebce8a" stroke-width="1.8" opacity={amount} />
  {/if}
{/snippet}
{#snippet wisps(intensity:number)}
  <g transform="translate(164 94)">{@render steam(p,intensity)}</g>
{/snippet}
{#snippet inPan(bits:Bit[],t:number,brown:number,veg:number,salt=0)}
  {#each bits as b (b.key)}<g transform="translate({panX(b,t)} {panY(b,t)}) rotate({panAngle(b,t)})">{@render bite(b,id,1,brown,veg,salt)}</g>{/each}
{/snippet}
{#snippet add(t:number,bits:Bit[],dish:'bowl'|'plate'|'sieve',stirring:number,brown:number,veg:number,salt=0)}
  {@const lipX=dish==='sieve'?118:125}
  {@const lipY=dish==='sieve'?79:70}
  {@const radius=47}
  {#if t<1}
    <g transform={tipPose(t,lipX,lipY,radius,dish==='sieve'?61:dish==='bowl'?71:67)}>
      {#if dish==='bowl'}{@render bowl()}{:else if dish==='sieve'}{@render sieve()}{:else}{@render plate()}{/if}
    </g>
  {/if}
  {#each bits as b (b.key)}
    {@const r=(1-b.x)/2}
    {@const landed=ease(t,.24+.36*r,.43+.36*r)}
    <g transform="{feedPose(t,lipX,lipY,radius,b.x,b.y,r,panX(b,stirring),panY(b,stirring))} rotate({panAngle(b,stirring)+21*(1-landed)*ease(t,.04,.24)}) scale({mix(.62,1,landed)})">{@render bite(b,id,1,brown,veg,salt)}</g>
  {/each}
{/snippet}

{#snippet fryMeat()}
  {@const heat=ease(p,.018,.16)}
  {@const load=part(p,.16,.51)}
  {@const turn=part(p,.48,.96)}
  {@const brown=ease(p,.48,.93)}
  {@render pan(heat*.94)}
  {#if heat>0 && load<.65}<g opacity={Math.sin(heat*Math.PI*.72)*(1-ease(load,.2,.65))} fill="none" stroke="#d5cbad" stroke-width="1.7"><path d="M101 120 q-4 -5 1 -10 t0 -9 M170 124 q3 -4 0 -8 t0 -8" /></g>{/if}
  {@render oil(.47*ease(load,.23,.69),heat*.65,p)}
  {#if p>=.16}<g opacity={ease(p,.16,.185)}>{@render add(load,meat,'bowl',turn,brown,0)}</g>{/if}
  {@render stir(turn)}{@render wisps(.64*brown)}
{/snippet}

{#snippet season(t:number,pepper:boolean)}
  {@const sx=pepper?164:118}
  {#if t>0 && t<1}<g opacity={ease(t,0,.1)-ease(t,.80,1)}>{@render shaker(sx,pepper,t)}</g>{/if}
  {#each grains as g (g.i)}
    {@const fall=part(t,.08+g.i*.036,.28+g.i*.036)}
    {#if fall>0 && fall<1}<ellipse cx={mix(sx+4*Math.sin(g.i),sx+g.x*44,fall)} cy={mix(63,118+g.y*15,fall*fall)} rx="1.55" ry="1.1" fill={pepper?'#4b382d':'#fff4d8'} stroke="none" />{/if}
  {/each}
{/snippet}

<!-- The slotted spoon drains each load over the pan. The reserved solids and cooking liquid have separate destinations. -->
{#snippet reserve(veg:boolean)}
  {@const bits=veg?vegetables:meat}
  {@const frame=ease(p,veg?.014:.28,veg?.12:.41)}
  {@const time=3*part(p,veg?.12:.41,veg?.63:.967)}
  {@const seasonSalt=veg?0:part(p,.009,.15)}
  {@const pepper=veg?0:part(p,.14,.29)}
  {@const ps=mix(1,.70,frame)}
  {@const px=mix(146,98,frame)}
  {@const py=mix(120,119,frame)}
  {@const pour=veg?part(p,.635,.995):0}
  {@const pick=ease(pour,.04,.22)-ease(pour,.81,.99)}
  {@const tip=ease(pour,.19,.39)-ease(pour,.72,.84)}
  {@const remain=1-ease(pour,.35,.72)}
  {@const lipX=mix(px-103*ps,70,pick)}
  {@const lipY=mix(py,77,pick)}
  {@const size=mix(ps,.55,pick)}
  <g transform="translate({px} {py}) scale({ps}) translate(-146 -120)">{@render burner(146,170,.58*(1-frame))}</g>
  {#if pour>0}<g transform="translate(58 {181-36*ease(pour,0,.2)+22*ease(pour,.77,.97)}) scale(.62 .59)" opacity={ease(pour,0,.15)}>{@render bowl()}<ellipse rx={37*Math.sqrt(1-remain)} ry={7*Math.sqrt(1-remain)} fill={broth} stroke="none" /></g>{/if}
  <g transform="translate({lipX} {lipY}) rotate({-35*tip}) scale({size}) translate(-43 -120)">
    <Skillet metalHandle />
    {#if veg}
      {#if remain>0}<ellipse cx={mix(146,48+38*remain,tip)} cy="122" rx={mix(75,34,tip)*Math.sqrt(remain)} ry={mix(22,12,tip)*Math.sqrt(remain)} fill={broth} stroke="#b69157" stroke-width="1.2" />{/if}
    {:else}{@render oil(.47,.55,p)}{/if}
  </g>
  {#if pour>0}{@render stream(lipX,lipY,59,145,broth,4.6,ease(pour,.33,.41)-ease(pour,.68,.76))}{/if}
  {#if frame>0}<g transform="translate({325-84*frame} 139) scale(.99 .96)" opacity={frame}>{@render plate()}</g>{/if}
  {#each [0,1,2] as group (group)}
    {@const q=time-group}
    {@const carry=ease(q,.29,.69)}
    {@const sx=px+(group-1)*44*ps}
    {@const dx=241+(group-1)*20}
    {@const cx=mix(sx,dx,carry)}
    {@const cy=mix(py+2,135,carry)-32*Math.sin(Math.PI*carry)}
    {#if q>0 && q<1}<g transform="translate({cx} {cy-18*(1-ease(q,0,.13))-23*ease(q,.83,.97)}) rotate({7*carry}) scale(.79)" opacity={ease(q,0,.10)-ease(q,.89,1)}>{@render slotted()}</g>{/if}
  {/each}
  {#each bits as b (b.key)}
    {@const g=separate(b)}
    {@const q=time-g}
    {@const gather=ease(q,.12,.28)}
    {@const carry=ease(q,.29,.69)}
    {@const unload=ease(q,.69,.83)}
    {@const off=b.x*76-(g-1)*44}
    {@const lx=mix(px+ps*b.x*76,px+ps*(g-1)*44+off*.34,gather)}
    {@const ly=mix(py+ps*b.y*21,py+b.y*6,gather)}
    {@const x=mix(lx,mix(241+(g-1)*20+off*.34,241+48*b.x,unload),carry)}
    {@const y=mix(ly,mix(133+b.y*6,137+11*b.y,unload),carry)-32*Math.sin(Math.PI*carry)}
    <g transform="translate({x} {y}) rotate({b.angle*.77}) scale({mix(ps,.74,carry)})">{@render bite(b,id,1,1,1,veg?0:ease(pepper,.18,.77))}</g>
  {/each}
  {#if !veg}{@render season(seasonSalt,false)}{@render season(pepper,true)}{/if}
{/snippet}

{#snippet vegetablesInPan()}
  {@const load=step===11 ? part(p,.02,.46) : 1}
  {@const turn=step===11 ? part(p,.48,.92) : step===13 ? (p<.51 ? part(p,.09,.38) : part(p,.59,.9)) : 0}
  {@const tender=step===11 ? ease(p,.51,.95)*.45 : step===13 ? .45+.55*ease(p,.13,.94) : .45}
  {@const measure=part(p,.08,.91)}
  {@const liquidLevel=step===12 ? .97*ease(measure,.23,.8) : step===13 ? .97-.28*ease(p,.05,.97) : 0}
  {@render pan(step===13?.55:.85)}{@render oil(.47,.73,p)}
  {@render liquid(liquidLevel,step===13?.69:0)}
  {#if step===11}{@render add(load,vegetables,'plate',turn,1,tender)}{:else}{@render inPan(vegetables,turn,1,tender)}{/if}
  {#if step===12}
    <g opacity={ease(p,0,.08)-ease(p,.91,.995)}>{@render cupPour(measure,171,63,157,122,broth,1,.96)}</g>
  {:else}{@render stir(turn,step===13)}{/if}
  {@render wisps(step===11?.34*ease(p,.48,.88):step===12?.43:.69)}
{/snippet}

{#snippet warmingPasta()}
  {@const oilTime=part(p,.025,.32)}
  {@const amount=(ease(oilTime*2,.37,.67)+ease(oilTime*2,1.37,1.67))*.43}
  {@const load=part(p,.36,.66)}
  {@const turn=part(p,.65,.95)}
  {@render pan(ease(p,0,.12)*.77)}{@render oil(amount,ease(p,.23,.42),p)}
  {#if p>=.025 && p<.32}{@render spoonfuls(oilTime,159,120,true)}{/if}
  {#if p>=.35}<g opacity={ease(p,.35,.38)}>{@render add(load,pasta,'sieve',turn,1,1)}</g>{/if}
  {#if p>.64}<g transform="translate(214 4) scale(.91)" opacity={ease(p,.64,.70)}>{@render timer('3 min',turn)}</g>{/if}
  {@render stir(turn)}{@render wisps(.57*ease(p,.64,.93))}
{/snippet}

{#snippet serving()}
  {@const addMeat=part(p,.018,.24)}
  {@const addVeg=part(p,.235,.46)}
  {@const fold=part(p,.455,.66)}
  {@const lift=ease(p,.675,.772)}
  {@const angle=32*ease(p,.77,.838)}
  {@const a=angle*Math.PI/180}
  {@const leave=ease(p,.948,.994)}
  {@const lipX=mix(249,161,lift)-111*leave}
  {@const lipY=mix(120,72,lift)-65*leave}
  {@const size=mix(1,.58,lift)}
  {@const platterY=219-77*lift}
  {#if lift<1}<g opacity={1-lift}>{@render burner(146,170,.75)}</g>{/if}
  {#if lift>0}<g transform="translate(161 {platterY}) scale(1.55 1.56)">{@render plate()}</g>{/if}
  {#if leave<1}<g transform="translate({lipX} {lipY}) rotate({angle}) scale({size}) translate(-249 -120)" opacity={1-leave}><Skillet metalHandle />{@render oil(.86,.61,p)}</g>{/if}
  {#if p<.675}
    {@render inPan(pasta,fold,1,1)}
    {#if p>.009}<g opacity={ease(p,.009,.031)}>{@render add(addMeat,meat,'plate',fold,1,1,1)}</g>{/if}
    {#if p>.224}<g opacity={ease(p,.224,.252)}>{@render add(addVeg,vegetables,'plate',fold,1,1)}</g>{/if}
    {@render stir(fold,true)}{@render wisps(.62)}
  {:else}
    <!-- Move the entire loaded skillet first, then slide the food to its lip and onto the plate. -->
    {#each all as b (b.key)}
      {@const r=(1-b.x)/2}
      {@const release=.81+.076*r}
      {@const slide=ease(p,release-.046,release)}
      {@const fall=part(p,release,release+.072)}
      {@const dx=(panX(b)-249)*size*(1-slide)}
      {@const dy=(panY(b)-120)*size*(1-slide)}
      {@const x=mix(lipX+dx*Math.cos(a)-dy*Math.sin(a),161+76*b.x,fall)}
      {@const y=mix(lipY+dx*Math.sin(a)+dy*Math.cos(a),platterY-2+21*b.y,fall*fall)}
      <g transform="translate({x} {y}) rotate({panAngle(b,0)+angle*(1-fall)}) scale({mix(size,1,fall)})">{@render bite(b,id,1,1,1,colorAt(b)?1:0)}</g>
    {/each}
    <g transform="translate(168 109)">{@render steam(p,.6*ease(p,.88,.97))}</g>
  {/if}
{/snippet}

{#if step===9}{@render fryMeat()}{:else if step===10 || step===14}{@render reserve(step===14)}{:else if step>=11 && step<=13}{@render vegetablesInPan()}{:else if step===15}{@render warmingPasta()}{:else if step===16}{@render serving()}{/if}
