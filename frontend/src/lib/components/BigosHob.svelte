<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, fat } from './CarbonaraFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { timer } from './PadThai.svelte';
  import { bubbles, cupPour, lid } from './OssobucoFood.svelte';
  import { spoon, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { vessel, surface, morsel, pork, plums, skilletMix, gravy, dx, dy, type Piece } from './BigosFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const tasteBits=[skilletMix[2],plums[0],pork[1]];
  const id=$props.id();
</script>

{#snippet fry(isPork:boolean)}
  {@const t=isPork?part(p,.19,.50):part(p,.025,.42)}
  {@const work=part(p,isPork?.44:.37,isPork?.76:.93)}
  {@const brown=ease(work,.09,.94)}
  {@const inPan=part(work,.06,.94)}
  {@const reach=ease(work,.01,.14)-ease(work,.81,.97)}
  {@render burner(146,169,.79)}<Skillet metalHandle={!isPork} />
  {@render fat(isPork?ease(p,.04,.16):.8*ease(work,.18,.88),isPork?.28:1)}
  {#if isPork && p<.2}{@render oilBottle(.31*part(p,0,.2))}{/if}
  {#if t<1}<g transform={tipPose(t,132,66,47,67)}>{@render plate()}</g>{/if}
  {#each isPork?pork:skilletMix as s (s.key)}
    {@const sweep=Math.sin(inPan*4*Math.PI+s.x*.65)*Math.sin(inPan*Math.PI)}
    {@const x=146+72*s.x+13*sweep}
    {@const y=120+18*s.y+4*sweep}
    <g transform="{feedPose(t,132,66,47,s.x,s.y,s.order,x,y)} rotate({s.angle+17*sweep}) scale({isPork?1.49:1.04})">{@render morsel(s,brown)}</g>
  {/each}
  {#if reach>0}<g opacity={Math.min(1,reach*5)}><WoodenSpoon x={146+53*Math.sin(inPan*4*Math.PI)} y={119+11*Math.cos(inPan*4*Math.PI)-39*(1-reach)} angle={20+18*Math.sin(inPan*4*Math.PI)} /></g>{/if}
  <g opacity={.75*brown}>{@render steam(170,89,p)}</g>
  {#if isPork && p>=.74}{@render seasoning(part(p,.74,.98),'salt',145,119,51)}{/if}
{/snippet}

{#snippet emptyPan(t:number, contents:Piece[], fromPork:boolean)}
  {@const enter=ease(t,0,.15)}
  {@const leave=ease(t,.81,.99)}
  {@const panX=mix(320,210,enter)+188*leave}
  {@const panY=69+13*(1-enter)-30*leave}
  {@const a=-.53*ease(t,.18,.38)*(1-ease(t,.77,.94))}
  {@const size=.57}
  {#if t<1}
    <g transform="translate({panX} {panY}) rotate({a*180/Math.PI}) scale({size}) translate(-146 -120)"><Skillet metalHandle={!fromPork} />{@render fat(.67,.6)}</g>
  {/if}
  {#each contents as s (s.key)}
    {@const release=.36+.23*s.order}
    {@const slip=ease(t,release-.14,release)}
    {@const drop=part(t,release,release+.19)}
    {@const x=mix(72*s.x,-95,slip)*size}
    {@const y=18*s.y*(1-slip)*size}
    <g transform="translate({mix(panX+x*Math.cos(a)-y*Math.sin(a),160+1.15*dx(s),drop)} {mix(panY+x*Math.sin(a)+y*Math.cos(a),122+1.15*dy(s),drop*drop)}) rotate({mix(s.angle+57*a,s.angle*.72,drop)}) scale({mix(size*(fromPork?1.49:1.04),1.15,drop)})">{@render morsel(s)}</g>
  {/each}
{/snippet}
{#snippet addMeat()}
  <g transform="translate(160 122) scale(1.15)">{@render vessel()}{@render surface(11)}</g>
  {@render emptyPan(part(p,-.08,.46),pork,true)}
  {#if p>=.45}{@render emptyPan(part(p,.45,.98),skilletMix,false)}{/if}
{/snippet}
{#snippet addWine()}
  {@const t=part(p,.01,.42)}
  {@const wine=part(p,.42,.94)}
  {@const spread=ease(wine,.24,.8)}
  <g transform="translate(160 122) scale(1.15)">
    {@render vessel()}{@render surface(17)}
    {#if spread>0}<clipPath id="{id}-pool"><ellipse rx="60" ry="15" /></clipPath>
      <g clip-path="url(#{id}-pool)"><ellipse cx={14-14*spread} rx={68*Math.sqrt(spread)} ry={16*Math.sqrt(spread)} fill="#773847" opacity=".36" stroke="none" /></g>
    {/if}
  </g>
  {#if t<1}<g transform={tipPose(t,135,69,40,67)}>{@render plate()}</g>{/if}
  {#each plums as s (s.key)}<g transform="{feedPose(t,135,69,40,s.x,s.y,s.order,160+dx(s)*1.15,122+dy(s)*1.15)} rotate({s.angle*.72}) scale(1.15)">{@render morsel(s)}</g>{/each}
  {#if p>=.38 && wine<1}
    <g opacity={ease(p,.38,.43)-ease(wine,.83,1)}>
      {@render cupPour(wine,185,59,176,122,'#812f44',.5,.94)}
      <text x="211" y="31" text-anchor="middle" fill="#f3ecd9" stroke="none" font-family="system-ui,sans-serif" font-size="12" opacity={1-ease(wine,.04,.27)}>250 ml</text>
    </g>
  {/if}
{/snippet}
{#snippet braise(taste:boolean)}
  {@const place=taste?1-ease(p,0,.21):ease(p,.035,.29)}
  {@const cooked=taste?1:ease(p,.29,.94)}
  {@const heat=taste?.43:.34+.27*cooked}
  {@render burner(160,184,heat)}
  <g transform="translate(160 120) scale(1.2)">{@render vessel()}{@render surface(19,cooked)}
    {#if !taste}<ellipse rx="59" ry="15" fill="#783645" opacity={.28*(1-cooked)} stroke="none" />{/if}
    {@render bubbles(p,0,0,53,10,.5)}
  </g>
  {#if place>0}<g transform="translate({174+62*(1-place)} {114-116*(1-place)}) rotate(5) scale(.74 .8)">{@render lid()}</g>{/if}
  <g opacity={heat}>{@render steam(116,102,p)}</g>
  {#if taste}
    {@const dip=ease(p,.19,.32)}
    {@const lift=ease(p,.33,.51)}
    {@const x=mix(94,147,dip)+31*lift}
    {@const y=mix(51,120,dip)-140*lift}
    {#if p>.16 && lift<1}<g transform="translate({x} {y}) rotate({10-19*dip}) scale(.94)" opacity={ease(p,.16,.22)}>{@render spoon()}
      {#if p>=.31}<g opacity={ease(p,.31,.34)}><ellipse cy="-1.6" rx="10" ry="4.3" fill={gravy} stroke="none" />{#each tasteBits as s,i (s.key)}<g transform="translate({-5+i*4} {-2-i%2}) scale(.43)">{@render morsel(s,1,1)}</g>{/each}</g>{/if}
    </g>{/if}
    {#if p>=.52}{@render seasoning(part(p,.52,.755),'salt',144,120,31)}{/if}
    {#if p>=.755}{@render seasoning(part(p,.755,.99),'pepper',178,120,30)}{/if}
  {:else}<g opacity={cooked}>{@render timer('≥1 h',cooked)}</g>{/if}
{/snippet}

{#if step===13 || step===16}{@render fry(step===13)}
{:else if step===17}{@render addMeat()}
{:else if step===19}{@render addWine()}
{:else if step===20 || step===21}{@render braise(step===21)}{/if}
