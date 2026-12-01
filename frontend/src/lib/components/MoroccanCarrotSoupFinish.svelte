<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { ladle } from './CreamyCornSoupRecipeFood.svelte';
  import { seasoning } from './ChickenHandiFood.svelte';
  import { burner, stream } from './CarbonaraFood.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { bubbles, steam, plate } from './PierogiFood.svelte';
  import { lemonSqueeze } from './TarbesSaladFood.svelte';
  import { hotPad } from './LambTagineFood.svelte';
  import { spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { soupBowl, surface, puree, broth } from './MoroccanCarrotSoupFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const water='#a6cbce';
</script>

{#snippet pan(x:number,y:number,size:number,full:number,color:string,boil:number,warmth:number,spice=0,stir=0)}
  <g transform="translate({x} {y}) scale({size})">
    <g transform="translate(-160 -112)"><SoupVessel fill="#465556"/></g>
    <g transform="scale(.94 1.08)">{@render surface(id+'-pan',full,color,spice,stir)}</g>
    {#if boil>0}<g transform="translate(-160 {-111+8*(1-full)})">{@render bubbles(p,boil)}</g>{/if}
    <g transform="translate(-14 -12)">{@render steam(p,warmth)}</g>
  </g>
{/snippet}
{#snippet hob(x:number,s:number,heat:number)}
  <g transform="translate({x} {112+60*s}) scale({s})">{@render burner(0,0,heat)}</g>
{/snippet}
{#snippet stir(x:number,t:number,size:number)}
  {@const reach=ease(t,0,.13)-ease(t,.86,1)}
  {@const angle=3.5*Math.PI*part(t,.10,.9)}
  {#if reach>0}
    <g transform="translate({x} 112) scale({size})" opacity={reach}>
      <path d="M{-10+35*Math.sin(angle)} {3+7*Math.cos(angle)}q8 3 19 -.5" fill="none" stroke="#f6bc75" stroke-width="1.7"/>
      <WoodenSpoon x={35*Math.sin(angle)} y={4+7*Math.cos(angle)-30*(1-reach)} angle={15+8*Math.sin(angle)}/>
    </g>
  {/if}
{/snippet}

{#snippet transfer()}
  {@const lift=ease(p,.02,.28)}
  {@const tilt=-35*ease(p,.19,.41)}
  {@const out=ease(p,.64,.78)}
  {@const tx=mix(175-71*1.16,173,lift)+15*out}
  {@const ty=mix(136,70,lift)-8*out}
  {@const full=ease(p,.345,.651)}
  {@const x=156-28*(1-lift)}
  {@const heat=ease(p,.54,.88)}
  <g opacity={lift}>{@render hob(x,1.18,.72*heat)}
    {@render pan(x,112,1.18,.61*full,puree,0,.43*heat)}
  </g>
  {#if out<1}<g transform="translate({tx} {ty}) rotate({tilt}) scale({mix(1.16,.71,lift)}) translate(71 0)" opacity={1-out}>
    {@render soupBowl(id+'-from',.94*(1-full),puree)}
  </g>{/if}
  {@render stream(`M${tx} ${ty} Q${tx-8} ${ty+8} ${x+5} ${126-4*full}`, .297,.675,p,puree,8)}
{/snippet}

{#snippet dilute()}
  {@const dose=2*part(p,.027,.676)}
  {@const k=Math.min(1,Math.floor(dose))}
  {@const f=dose-k}
  {@const waterIn=(k+ease(f,.25,.71))/2}
  {@const boil=ease(p,.65,.945)}
  {@const color=`hsl(${26+4*waterIn} ${69+4*waterIn}% ${52.4+5.25*waterIn}%)`}
  {@render hob(156,1.18,.72+.26*boil)}
  {@render pan(156,112,1.18,.61+.37*waterIn,color,boil,.43+.54*boil)}
  {#if dose<2}<g opacity={ease(p,0,.03)*ease(f,0,.10)}>{@render cupPour(f,170,123-10*waterIn,water,1,55)}</g>{/if}
{/snippet}

{#snippet season()}
  {@const spice=part(p,.022,.34)}
  {@const fold=part(p,.335,.656)}
  {@const salt=part(p,.632,.853)}
  {@const finalStir=part(p,.839,.98)}
  {@render hob(156,1.18,.78)}
  {@render pan(156,112,1.18,.98,broth,.60,.83,ease(fold,.15,1),fold*8+finalStir*4)}
  <g transform="translate(156 112) scale(.93 .85) translate(-146 -120)">
    <g opacity={1-ease(fold,.18,.96)}>{@render seasoning('garam',spice,133,122,fold,fold*5)}</g>
    {#if p>=.625}<g opacity={ease(p,.625,.65)*(1-ease(finalStir,.24,.93))}>{@render seasoning('salt',salt,158,121,finalStir,finalStir*4)}</g>{/if}
  </g>
  {@render stir(156,fold,1.12)}{@render stir(156,finalStir,1.12)}
{/snippet}

{#snippet lemon()}
  {@const move=ease(p,.026,.29)}
  {@const s=mix(1.18,.95,move)}
  {@const x=mix(156,204,move)}
  {@const squeeze=part(p,.315,.535)}
  {@const tip=ease(p,.525,.585)-ease(p,.637,.70)}
  {@const pour=ease(p,.564,.649)}
  {@const out=ease(p,.642,.711)}
  {@const fold=part(p,.684,.977)}
  {@render hob(156-84*move,s,.78*(1-ease(p,.023,.20)))}
  <g transform="translate({315-111*move} 164)" opacity={move}>{@render hotPad()}</g>
  {@render pan(x,112-16*Math.sin(Math.PI*move),s,.98,broth,.60*(1-move),.83-.18*move,1,fold*8)}
  {#if p>=.288 && out<1}
    <g transform="translate({193+31*out} {73-27*out}) rotate({-36*tip}) scale(.74)" opacity={ease(p,.288,.32)*(1-out)}>
      {@render spoon()}<ellipse rx={10.7*ease(squeeze,.34,.78)*(1-pour)} ry={4*ease(squeeze,.34,.78)*(1-pour)} transform="rotate(-20)" fill="#edda82" stroke="none"/>
    </g>
    {#if squeeze<1}<g opacity={ease(p,.303,.326)}>{@render lemonSqueeze(squeeze,193,44,71,.79)}</g>{/if}
  {/if}
  {@render stream('M186 78q-3 13 3 36',.542,.666,p,'#e7d77f',3.3)}
  <path d="M183 115q6 -3 13 0t9 .5" stroke="#ebc977" stroke-width="2.4" fill="none" opacity={pour*(1-ease(fold,.1,.76))}/>
  {@render stir(204,fold,.95)}
{/snippet}

{#snippet serve()}
  {@const set=ease(p,.018,.194)}
  {@const hero=ease(p,.826,.989)}
  {@const x=mix(204,80,set)-6*hero}
  {@const y=mix(112,114,set)}
  {@const size=mix(.95,.77,set)}
  {@const bx=mix(235,226,set)-67*hero}
  {@const by=mix(126,115,hero)}
  {@const bs=mix(.88,1.14,hero)}
  {@const time=2*part(p,.184,.814)}
  {@const k=Math.min(1,Math.floor(time))}
  {@const t=time-k}
  {@const dip=ease(t,.015,.165)}
  {@const take=ease(t,.147,.207)}
  {@const lift=ease(t,.21,.36)}
  {@const carry=ease(t,.32,.607)}
  {@const back=ease(t,.82,1)}
  {@const empty=ease(t,.646,.818)}
  {@const tilt=44*(ease(t,.58,.708)-ease(t,.815,.9))}
  {@const lx=mix(mix(80,218,carry),80,back)}
  {@const ly=mix(mix(mix(77,114+k*4,dip)-38*lift,94,carry),77,back)}
  {@const amount=(k+empty)/2}
  {#if set<1}<g opacity={1-set}>{@render hob(72,.95,0)}</g>{/if}
  <g opacity={1-hero}>
    <g transform="translate({x} {y+55*size}) scale({size})">{@render hotPad()}</g>
    {@render pan(x,y,size,.98-.30*(k+take),broth,0,.65,1)}
  </g>
  <g opacity={set}>
    <g transform="translate({bx} {by+46*bs}) scale({bs*1.29} {bs*.84})">{@render plate()}</g>
    <g transform="translate({bx} {by}) scale({bs})">{@render soupBowl(id+'-serve',amount*.98,broth,1)}<g transform="translate(0 -8)">{@render steam(p,amount*.94)}</g></g>
  </g>
  {#if p>.167 && p<.848}
    {@const a=tilt*Math.PI/180}
    {@const lipX=lx+12*Math.cos(a)}
    {@const lipY=ly+12*Math.sin(a)}
    {@render stream(`M${lipX} ${lipY} Q${lipX+4} ${lipY+6} ${bx+2} ${by+11*(1-amount)}`, .615,.836,t,broth,4.8)}
    <g opacity={ease(p,.167,.198)*(1-ease(p,.780,.848))}>{@render ladle(lx,ly,tilt,take*(1-empty),.97,broth)}</g>
  {/if}
{/snippet}

{#if step===10}{@render transfer()}{:else if step===11}{@render dilute()}{:else if step===12}{@render season()}{:else if step===13}{@render lemon()}{:else}{@render serve()}{/if}
