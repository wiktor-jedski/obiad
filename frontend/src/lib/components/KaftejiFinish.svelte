<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { cover, steam, thermometer } from './ChickenCouscousTools.svelte';
  import { world } from './ChineseTomatoEggStirFryFood.svelte';
  import { salt as shaker } from './RatatouilleFood.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { hotPad } from './LambTagineFood.svelte';
  import { batches, ingredient, dish, grains } from './KaftejiFood.svelte';
  import Chop from './KaftejiChop.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const stations=[47,121,195,267];
  const landing=[[-30,-7],[28,-8],[-29,11],[37,9]];
</script>

{#snippet counterPan()}
  <g transform="translate(146 170) scale(.93 .86)">{@render hotPad()}</g><Skillet/>
{/snippet}

{#if step===19}
  {@const load=4*part(p,.035,.63)}
  {@const stir=part(p,.64,.96)}
  {@const angle=stir*2*Math.PI}
  {@render counterPan()}
  {#each batches as batch,k (batch)}
    {@const f=part(load-k)}
    {@const tip=ease(f,.06,.24)-ease(f,.72,.89)}
    {@const away=ease(f,.76,.98)}
    {@const dir=k<2?1:-1}
    {@const size=.455}
    {@const move=ease(f,.02,.22)}
    {@const lipX=mix(stations[k]+dir*71*size,146+landing[k][0],move)}
    {@const lipY=mix(47,73,move)-29*away}
    {@const theta=.68*tip*dir}
    {#if f<1}<g transform="translate({lipX} {lipY}) rotate({theta*57.2958}) scale({size}) translate({-dir*71} 0)" opacity={1-away}>{@render bowl()}</g>{/if}
    {#each batch as s,j (s.i)}
      {@const at=.27+.35*j/Math.max(1,batch.length-1)}
      {@const slide=ease(f,at-.14,at)}
      {@const fall=part(f,at,at+.18)}
      {@const dx=(-dir*71+s.x*.63)*size*(1-slide)}
      {@const dy=s.y*.36*size*(1-slide)}
      {@const x=lipX+dx*Math.cos(theta)-dy*Math.sin(theta)}
      {@const y=lipY+dx*Math.sin(theta)+dy*Math.cos(theta)}
      {@const ax=mix(landing[k][0]+s.x*.38,s.x,ease(stir))}
      {@const ay=mix(landing[k][1]+s.y*.42,s.y,ease(stir))}
      {@const targetX=146+ax*Math.cos(angle)-ay*2.7*Math.sin(angle)}
      {@const targetY=120+ay*Math.cos(angle)+ax/2.95*Math.sin(angle)}
      <g transform="translate({mix(x,targetX,fall)} {mix(y,targetY,fall*fall)}) rotate({s.a+theta*57.3*(1-fall)+17*Math.sin(angle)}) scale({mix(.49,.78,fall)} {mix(.49,.79,fall)})">{@render ingredient(s.kind,s.i,1,1)}</g>
    {/each}
  {/each}
  {#if stir>0 && stir<1}
    {@const touch=ease(stir,0,.09)-ease(stir,.9,1)}
    <g opacity={Math.min(1,touch*3)}><WoodenSpoon x={146+53*Math.cos(angle)} y={120+16*Math.sin(angle)-27*(1-touch)} angle={21+16*Math.cos(angle)}/></g>
  {/if}
{:else if step===21}
  {@const tip=ease(p,.05,.22)-ease(p,.815,.93)}
  {@const fill=ease(p,.28,.80)}
  {@const level=1-ease(p,.224,.75)}
  {@const gone=ease(p,.84,.97)}
  {@const lx=61+170*fill+24*(1-tip)+14*gone}
  {@const ly=68+3*Math.sin(fill*Math.PI)-24*gone}
  {@const head=part(p,.224,.28)}
  {@const tail=part(p,.75,.806)}
  {@render counterPan()}
  <g transform="translate(146 120)">{@render dish(id,fill,0)}</g>
  {#if head>tail}<path d="M{lx} {ly} Q{lx+4} {ly+15} {lx+2} {120+3*Math.sin(fill*7)}" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke="#edc055" stroke-width={5.5+3*Math.sin(Math.PI*fill)}/>{/if}
  {#if gone<1}<g transform="translate({lx} {ly}) rotate({47*tip}) scale(.55) translate(-71 0)" opacity={1-gone}>
    {@render bowl()}
    {#if level>0}<g transform="translate({7*tip+63*(1-level)} 0) scale({level} {Math.sqrt(level)})">
      <ellipse rx="63" ry="13" fill="#f3c65a" stroke="#bf9c5e" stroke-width="1.1"/>
      <path d="M-50 -2q12 -6 28 -5m42 14q12 0 22 -3" fill="none" stroke="#ffe59a" stroke-width="2.1"/>
    </g>{/if}
  </g>{/if}
{:else if step===22}
  {@const frame=ease(p,.01,.14)}
  {@const place=ease(p,.15,.29)}
  {@const x=146-42*frame+42*place}
  {@const y=120-10*Math.sin(place*Math.PI)}
  {@const k=1-.12*frame+.12*place}
  {@const closed=ease(p,.29,.45)-ease(p,.75,.86)}
  {@const set=ease(p,.45,.77)}
  <g transform="translate({146-153*place} 170) scale(.93 .86)" opacity={1-place}>{@render hotPad()}</g>
  <g transform="translate({300*(1-frame)+64*(1-place)} 0)">{@render burner(146,170,.82)}</g>
  <g transform="translate({x} {y}) scale({k})"><g transform="translate(-146 -120)"><Skillet/></g>{@render dish(id,1,set)}</g>
  {#if set>.4}<g opacity={.55*set}>{@render steam(x-19,y-23,p)}</g>{/if}
  <g transform="translate({x} {y}) scale({k}) translate(-146 -120)">{@render cover(1-closed,set*closed)}</g>
  <g transform="translate(-25 -14)">{@render thermometer(.65+.35*part(p,.846,.972),'71°C')}</g>
{:else if step===23}
  {@const lift=ease(p,.04,.32)}
  {@const tilt=ease(p,.27,.46)-ease(p,.76,.93)}
  {@const away=ease(p,.73,.96)}
  {@const pose={x:mix(146,204,lift)+100*away,y:mix(120,79,lift)-40*away,k:mix(1,.73,lift),a:-23*tilt}}
  {@const glide=ease(p,.38,.72)}
  {@const slip=ease(p,.39,.62)}
  {@const slide=ease(p,.53,.76)}
  {@const from=world(pose,-68*slip,8*slip)}
  {@const bx=mix(-176,159,lift)}
  <g opacity={1-lift}>{@render burner(146,170,.7*(1-lift))}</g>
  <g transform="translate({bx} 138) translate(-158 -119)">{@render board()}</g>
  <g transform="translate({pose.x} {pose.y}) rotate({pose.a}) scale({pose.k}) translate(-146 -120)" opacity={1-away}><Skillet/></g>
  <g transform="translate({mix(from.x,159,slide)} {mix(from.y,138,slide)}) rotate({pose.a*(1-glide)}) scale({mix(pose.k,1,slide)})">{@render dish(id,1,1)}</g>
{:else if step===24}
  {@const salt=part(p,.035,.47)}
  {@const pepper=part(p,.49,.935)}
  <g transform="translate(1 19)">{@render board()}</g>
  <g transform="translate(159 138)">{@render dish(id,1,1)}
    {#each grains as g (g.i)}
      {@const t=g.pepper?pepper:salt}
      {@const at=.12+.59*(g.x+80)/160}
      {@const f=part(t,at,at+.20)}
      {#if t>=at}<ellipse cx={g.x+3*Math.sin(Math.PI*f)} cy={mix(-57,g.y,f*f)} rx={g.pepper?1.12:1.45} ry=".86" fill={g.pepper?'#3f352b':'#fff9e8'} stroke={g.pepper?'#493925':'#ae975d'} stroke-width=".42"/>{/if}
    {/each}
  </g>
  {#each [false,true] as dark (dark)}
    {@const t=dark?pepper:salt}
    {#if t>0 && t<1}{@render shaker(79+160*part(t,.12,.71),80,t,dark)}{/if}
  {/each}
{:else if step===25}<Chop progress={p}/>{/if}
