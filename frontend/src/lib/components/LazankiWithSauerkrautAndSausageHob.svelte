<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import MushroomPan from './MushroomCroquettePrep.svelte';
  import { burner, fat } from './CarbonaraFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { ease, mix, part, sieve, spoon } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { bite, colander, meats, panAngle, panX, panY, pieces, veg, type Piece } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const grains=sites(35);
  const filling=pieces.filter(s=>s.kind!=='pasta');
  const potX=(s:Piece)=>s.x*54;
  const potY=(s:Piece)=>s.y*11-3*(1-s.x*s.x);
</script>

{#snippet saltPepper(t:number,x:number,y:number,spread:number)}
  {@render seasoning(part(t,0,.51),'salt',x-17,y,spread)}
  {#if t>.44}{@render seasoning(part(t,.44,1),'pepper',x+18,y,spread)}{/if}
{/snippet}
{#snippet aromatics()}
  {#if step===9}<MushroomPan step={3} progress={p} />
  {:else}
    <!-- Stop at the evaporation and browning result; this recipe does not cool the skillet. -->
    <MushroomPan step={4} progress={step===10 ? .75*p : .75} />
    {#if step===10}<g opacity={ease(p,.31,.42)}>{@render timer('≈10 min',part(p,.40,.96))}</g>
    {:else}{@render saltPepper(p,146,119,49)}{/if}
  {/if}
{/snippet}
{#snippet stir(t:number,x:number,y:number,width:number,fold=false)}
  {@const reach=ease(t,0,.12)-ease(t,.86,1)}
  {#if reach>0}
    {@const sweep=Math.sin(t*Math.PI*(fold?3:4))}
    <g opacity={Math.min(1,reach*4)}><WoodenSpoon x={x+width*sweep} y={y+6*Math.cos(t*4*Math.PI)-32*(1-reach)-(fold?7*Math.max(0,-sweep):0)} angle={22+18*sweep} /></g>
  {/if}
{/snippet}
{#snippet fryMeats()}
  {@const bacon=step===16}
  {@const add=bacon?part(p,.14,.53):part(p,.015,.48)}
  {@const enter=bacon?ease(p,.075,.16):1}
  {@const lip=134-140*(1-enter)}
  {@const work=part(p,bacon?.53:.43,.95)}
  {@const renderFat=bacon?ease(p,.49,.93):1}
  {@render burner(146,170,bacon?.13+.58*ease(p,.02,.22):.72)}
  <Skillet />
  <g opacity=".55">{@render fat(.40,.35)}</g>
  {@render fat(.95*renderFat,1)}
  {#if add<1}<g transform={tipPose(add,lip,65,46,67)}>{@render plate()}</g>{/if}
  {#each meats as s (s.key)}
    {#if !bacon || s.kind==='bacon'}
      {@const incoming=bacon || s.kind==='sausage'}
      {@const push=Math.sin(work*Math.PI)*Math.sin(work*4*Math.PI+s.x)}
      {@const x=146+panX(s)+9*push}
      {@const y=120+panY(s)+2.5*push*s.y}
      {@const pose=incoming ? feedPose(add,lip,65,46,s.x,s.y,s.order,x,y) : `translate(${x} ${y})`}
      {@const brown=s.kind==='bacon' ? bacon?.58*renderFat:.58+.42*ease(work,.05,.91) : ease(work,.09,.91)}
      <g transform="{pose} rotate({s.angle+13*push})">{@render bite(s.kind,s.i,brown)}</g>
    {/if}
  {/each}
  {@render stir(work,146,120,54)}
  <g opacity={.57*(bacon?renderFat:1)}>{@render steam(141,95,p)}</g>
{/snippet}
{#snippet transfer()}
  {@const meat=step===18}
  {@const move=ease(p,.02,.29)}
  {@const put=ease(p,.72,.95)}
  {@const turn=ease(p,.23,.38)*(1-ease(p,.71,.88))}
  {@const a=-turn*.54}
  {@const size=1-.43*move}
  {@const cx=146+74*move}
  {@const cy=120-50*move+36*put}
  {@const potCentre=mix(-109,106,move)}
  {#if move<1}<g opacity={1-move}>{@render burner(146,170,.56)}</g>{/if}
  <g transform="translate({potCentre} 124) scale(1.09) translate(-160 -112)"><SoupVessel /></g>
  {#if meat}
    {#each veg as s (s.key)}<g transform="translate({potCentre+potX(s)*1.09} {124+potY(s)*1.09}) rotate({s.angle}) scale(.97)">{@render bite(s.kind,s.i)}</g>{/each}
  {/if}
  <g transform="translate({cx} {cy}) rotate({a*180/Math.PI}) scale({size}) translate(-146 -120)"><Skillet />{@render fat(meat?.86:.94,meat?1:.25)}</g>
  {#each meat?meats:veg as s (s.key)}
    {@const rel=.355+(1+s.x)*.145}
    {@const slip=ease(p,rel-.11,rel)}
    {@const drop=part(p,rel,rel+.16)}
    {@const dx=mix(panX(s),-94,slip)*size}
    {@const dy=panY(s)*(1-slip)*size}
    <g transform="translate({mix(cx+dx*Math.cos(a)-dy*Math.sin(a),potCentre+potX(s)*1.09,drop)} {mix(cy+dx*Math.sin(a)+dy*Math.cos(a),124+potY(s)*1.09,drop*drop)}) rotate({mix(panAngle(s)+a*180/Math.PI,s.angle,drop)}) scale({mix(size,.97,drop)})">
      {@render bite(s.kind,s.i)}
      {#if !meat && s.i%3===0}<circle r="1" fill={s.i%2?'#554232':'#fff3d4'} stroke="none" />{/if}
    </g>
  {/each}
{/snippet}
{#snippet paprika(t:number)}
  {@const tip=ease(t,.06,.24)}
  {@const leave=ease(t,.68,.96)}
  {#if leave<1}<g transform="translate({169+62*leave} {59-30*leave}) rotate({34*tip}) scale(.86)" opacity={1-leave}>
    {@render spoon()}
    <path d="M-12 1 q0 -5 7 -8 q8 -4 15 0 q2 4 -5 7 q-8 3 -17 1Z" fill="#b84629" stroke="#8e4029" stroke-width="1" opacity={1-ease(t,.21,.65)} />
  </g>{/if}
  {#each grains as g (g.i)}
    {@const at=.18+.014*g.i}
    {@const fall=part(t,at,at+.2)}
    {#if fall>0}<ellipse cx={mix(167+4*g.x,165+53*g.x,fall)} cy={mix(60,112+12*g.y,fall*fall)} rx="1.7" ry="1.1" fill={g.i%3?'#b84c30':'#da7340'} stroke="none" />{/if}
  {/each}
{/snippet}
{#snippet mixAndServe()}
  {@const kraut=step===20}
  {@const finish=step===22}
  {@const addition=kraut || finish}
  {@const add=part(p,0,kraut?.44:.34)}
  {@const work=kraut?part(p,.39,.95):finish?part(p,.27,.61):0}
  {@const move=finish?ease(p,.60,.735):0}
  {@const tip=finish?ease(p,.69,.78)-ease(p,.91,.98):0}
  {@const leave=finish?ease(p,.92,1):0}
  {@const a=-tip*.63}
  {@const size=1.28-.49*move}
  {@const cx=160+75*move+177*leave}
  {@const cy=112-44*move-29*leave}
  {@const plateX=135+25*leave}
  {@const plateY=143-5*leave}
  {#if move<1}<g opacity={1-move} transform="translate(160 183) scale(1.14)">{@render burner(0,0,kraut?.64:.38)}</g>{/if}
  {#if move>0}<g transform="translate({plateX-184*(1-move)} {plateY}) scale(1.72 1.65)" opacity={move}>{@render plate()}</g>{/if}
  <g transform="translate({cx} {cy}) rotate({a*180/Math.PI}) scale({size}) translate(-160 -112)"><SoupVessel /></g>
  {#if addition && add<1}<g transform={tipPose(add,118,63,40,60)}>
    {#if kraut}<g transform="scale(-1 1)">{@render sieve()}</g>{:else}{@render colander()}{/if}
  </g>{/if}
  {#each finish?pieces:filling as s (s.key)}
    {@const inc=(kraut && s.kind==='kraut') || (finish && s.kind==='pasta')}
    {@const wave=Math.sin(work*Math.PI)*Math.sin(3*Math.PI*work+s.x*.7)}
    {@const fold=inc?ease(work,.04,.90):1}
    {@const x=potX(s)*(inc?.55+.45*fold:1)+(inc?14*(1-fold):0)+wave*(7+4*s.y)}
    {@const y=potY(s)-Math.max(0,wave)*5*(1-s.y)}
    {@const release=.755+(1+s.x)*.055}
    {@const slip=finish?ease(p,release-.065,release):0}
    {@const drop=finish?part(p,release,release+.093):0}
    {@const dx=mix(x,-61,slip)*size}
    {@const dy=y*(1-slip)*size}
    {@const px=mix(cx+dx*Math.cos(a)-dy*Math.sin(a),plateX+74*s.x,drop)}
    {@const py=mix(cy+dx*Math.sin(a)+dy*Math.cos(a),plateY+17*s.y-9*(1-s.x*s.x),drop*drop)}
    {@const pose=inc ? feedPose(add,118,63,40,s.x,s.y,s.order,px,py) : `translate(${px} ${py})`}
    <g transform="{pose} rotate({s.angle+16*wave+a*57*(1-drop)}) scale({mix(.86+.12*size,1.05,drop)})">
      {@render bite(s.kind,s.i)}
      {#if finish && s.kind!=='pasta' && s.i%2===0}<path d="m-1.6 -.8 1.3 -.3 m2 2 1 -.4" stroke={s.i%4?'#b95230':'#5f4834'} stroke-width="1.25" />{/if}
    </g>
  {/each}
  {#if addition}
    {@render stir(work,160,113,49,finish)}
    {#if kraut}<g opacity={ease(p,.38,.50)}>{@render timer('≈5 min',work)}</g>{/if}
  {:else}
    {@render saltPepper(part(p,0,.64),153,113,39)}
    {#if p>.58}{@render paprika(part(p,.58,1))}{/if}
  {/if}
  <g opacity={.66*(1-move)}>{@render steam(173,88,p)}</g>
  {#if move>0}<g opacity={ease(p,.83,.96)}>{@render steam(plateX,114,p)}</g>{/if}
{/snippet}

{#if step>=9 && step<=11}{@render aromatics()}
{:else if step===12 || step===18}{@render transfer()}
{:else if step===16 || step===17}{@render fryMeats()}
{:else if step>=20 && step<=22}{@render mixAndServe()}{/if}
