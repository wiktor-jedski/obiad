<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { butter } from './BeefStroganoffFood.svelte';
  import { oilMeasure } from './BakedWhiteSausageWithSauerkrautFood.svelte';
  import { pistoOil } from './PistoPan.svelte';
  import { plate } from './PierogiFood.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { cupPour } from './OssobucoFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { saffron } from './LambBiryaniFood.svelte';
  import { crystals, mill } from './IrishStewFood.svelte';
  import { lamb, meat, onion, onions, reserve, sauce, saffronSites, gravy } from './KeleyaZaaraFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const arc=(t:number)=>Math.sin(Math.PI*t);
  const targets=meat.map(([x,y])=>[146+x,120+y]);
  const bubbleSites=[[-24,-1],[23,-7],[-35,14],[-72,-3],[-34,-16],[30,-18],[69,4],[12,16],[3,1]];
  const dose=$derived(step===4?4*part(p,.015,.78):4);
  const doseIndex=$derived(Math.min(3,Math.floor(dose)));
  const poured=$derived((doseIndex+ease(dose-doseIndex,.65,.82))/4);
  const high=$derived(step===4?ease(p,.04,.68):1);
  const lower=$derived(step===9?ease(p,.31,.52):Number(step>9));
  const water=$derived(step===8?ease(p,.17,.57):Number(step>8));
  const braise=$derived(step===9?ease(p,.40,.96):Number(step>9));
  const melted=$derived(step===10?ease(p,.50,.84):Number(step>10));
  const reduce=$derived(step===11?ease(p,.06,.93):Number(step>11));
  const closed=$derived(step===9?ease(p,.04,.32):step===10?1-ease(p,.02,.26):0);
  const load=$derived(step===5?part(p,0,.35):step===7?part(p,0,.44):1);
  const turn=$derived(step===5?6*part(p,.35,.92):6);
  const stir=$derived(step===7?part(p,.42,.90):step===10?part(p,.50,.90):0);
  const stirAngle=$derived(4*Math.PI*stir);
  const contact=$derived(step===7?ease(p,.35,.42)-ease(p,.90,.98):step===10?ease(p,.43,.50)-ease(p,.90,.98):0);
  const wave=$derived(arc(stir));
  const soft=$derived(step===7?.25*ease(p,.45,.91):step>=8?.25+.43*water+.32*braise:0);
  const boil=$derived(step===8?ease(p,.53,.88):step===9?1-.66*lower:step>=10?.34:0);
  const offsets=(i:number)=>[4.4*Math.cos(stirAngle+i)*wave,2.1*Math.sin(stirAngle+i)*wave];
</script>

{#snippet oil()}
  {#if poured>0}
    <g transform="translate({mix(155,146,poured)} 120) scale({1.34*Math.sqrt(poured)} {1.88*Math.sqrt(poured)}) translate(-153 -115)">{@render pistoOil(1)}</g>
    {#if step===4}<path d="M91 117q{8+3*Math.sin(p*29)} -5 19 -4m48 21q13 1 24 -3" fill="none" opacity={ease(p,.69,.88)} stroke="#fff0ad" stroke-width="1.7"/>{/if}
  {/if}
{/snippet}

{#snippet onionLayer()}
  {#if step===7 && load<1}<g transform={tipPose(load,145,67,45,71)}>{@render bowl()}</g>{/if}
  {#each onions as s (s.i)}
    {@const dx=146+79*s.x+offsets(s.i)[0]}
    {@const dy=120+18*s.y+offsets(s.i)[1]}
    <g transform={step===7 && load<1?feedPose(load,145,67,45,s.x,s.y,s.i/23,dx,dy):`translate(${dx} ${dy})`}>
      <g transform="rotate({s.angle+15*wave})">{@render onion(soft)}</g>
    </g>
  {/each}
{/snippet}

{#snippet meatLayer()}
  {#if step===5 && load<1}<g transform={tipPose(load,167,61,62,67)}>{@render plate()}</g>{/if}
  {#each meat as m,i (m)}
    {@const flip=ease(turn,i+.10,i+.75)}
    {@const roll=arc(flip)}
    {@const dx=146+m[0]+offsets(i)[0]}
    {@const dy=120+m[1]+offsets(i)[1]-10*roll}
    {@const sear=step===5?.22*ease(p,.27,.54)+.78*flip:1}
    <g transform={step===5 && load<1?feedPose(load,167,61,62,m[0]/52,m[1]/13,(5-i)/5,dx,dy):`translate(${dx} ${dy})`}>
      <g transform="rotate({m[2]+130*roll}) scale({.92*(1-.22*roll)} {.86*(1-.45*roll)})">
        {@render lamb(i,sear,.47*water-.26*reduce,.50*braise+.30*melted+.20*reduce,Number(step>=7))}
      </g>
    </g>
  {/each}
{/snippet}

{#snippet sprinkleSaffron()}
  {@const t=part(p,.005,.42)}
  {@const tip=ease(t,.06,.23)}
  {@const away=ease(t,.82,1)}
  {@const sx=112+61*ease(t,.20,.74)}
  {#if t<1}<g transform="translate({sx+34*away} {65-29*away}) rotate({-34*tip}) scale(.89)" opacity={1-away}>
    {@render spoon()}
    {#each saffronSites as s (s.i)}{#if t<.21+.034*s.i}<g transform="translate({s.x*9} {-2+s.y*3}) scale(.83)">{@render saffron(s.i)}</g>{/if}{/each}
  </g>{/if}
  {#each saffronSites as s (s.i)}
    {@const at=.21+.034*s.i}
    {@const fall=part(t,at,at+.22)}
    {@const target=targets[s.i%6]}
    {#if fall>0}<g transform="translate({mix(107+61*ease(at,.20,.74),target[0]+5*s.x,fall)} {mix(67,target[1]-5+2*s.y,fall*fall)}) rotate({s.angle*fall}) scale(.82)">{@render saffron(s.i)}</g>{/if}
  {/each}
{/snippet}

{#snippet pat()}
  {@const t=part(p,.23,.55)}
  {@const reach=ease(t,0,.35)}
  {@const tip=ease(t,.32,.54)}
  {@const drop=part(t,.45,.74)}
  {@const exit=ease(t,.73,1)}
  {@const x=mix(230,162,reach)}
  {@const y=mix(47,74,reach)}
  {#if p>.23 && t<1}<g transform="translate({x+32*exit} {y}) rotate({-37*tip}) scale(.87)" opacity={ease(t,0,.12)-exit}>{@render spoon()}</g>{/if}
  {#if p>.23 && melted<1}
    <g transform="translate({mix(x-3,148,drop)+14*wave*Math.sin(stirAngle)} {mix(y-3,119,drop*drop)}) scale({.90*(1-melted)} {.86*(1-melted)})" opacity={ease(t,0,.12)}>{@render butter()}</g>
    {#if drop===1 && melted>0}<g opacity={Math.sin(Math.PI*melted)} fill="none" stroke="#f2d57c" stroke-width="2.8"><path d="M135 124q15 7 28 -.5t22 -2" transform="translate({10*Math.sin(stirAngle)} {2*Math.cos(stirAngle)})"/></g>{/if}
  {/if}
{/snippet}

{#snippet taste()}
  {@const dip=ease(p,.025,.17)}
  {@const lift=ease(p,.22,.35)}
  {@const away=ease(p,.40,.48)}
  {@const x=mix(205,167,dip)+47*lift+10*away}
  {@const y=mix(70,126,dip)-55*lift}
  {#if away<1}<g transform="translate({x} {y}) rotate({13-17*lift}) scale(.91)" opacity={1-away}>
    {@render spoon()}
    {#if p>.15}<ellipse transform="rotate(-20)" rx={11*ease(p,.15,.23)} ry={4.5*ease(p,.15,.23)} fill={gravy} stroke="#99672d" stroke-width=".8"/>{/if}
  </g>{/if}
{/snippet}

{@render burner(146,175,high*(1.02-.60*lower))}<Skillet/>
{#if water<1}<g opacity={1-water}>{@render oil()}</g>{/if}
<g transform="translate(146 120)">{@render sauce(water,braise,melted,reduce)}</g>
{#if boil>0}
  <g transform="translate(146 120) scale({1-.18*reduce} {1-.27*reduce})" fill="none">
    {#each bubbleSites as site,i (site)}
      {@const cycle=(p*8+i*.37)%1}
      {@const strength=i<3?Math.min(1,boil*2.5):ease(boil,.34,1)}
      <g transform="translate({site[0]} {site[1]}) scale({.55+.65*cycle})" opacity={strength*(1-.65*cycle)}>
        <ellipse rx="4" ry="2.3" stroke="#996c36" stroke-width="1.45"/>
        <path d="M-3.1 -.7q1.4 -1.6 3.8 -1.25" stroke="#ffedbf" stroke-width="1.65"/>
      </g>
    {/each}
  </g>
{/if}
{#if step>=7}{@render onionLayer()}{/if}
{#if step>=5}{@render meatLayer()}{/if}
{#if boil>0}
  <g opacity={.42+.4*boil} transform="translate({-62*closed} {-3*closed})">{@render steam(141,93,p)}</g>
{/if}

{#if step===4 && dose<4}{@render oilMeasure(dose-doseIndex,155,120)}
{:else if step===5}
  {@const k=Math.min(5,Math.floor(turn))}
  {@const f=turn-k}
  {@const approach=ease(p,.30,.356)-ease(p,.92,.99)}
  {@const travel=ease(f,.77,1)}
  {@const next=targets[Math.min(5,k+1)]}
  {#if approach>0}<g transform="translate({mix(targets[k][0],next[0],travel)} {mix(targets[k][1],next[1],travel)-10*arc(ease(f,.10,.75))-34*(1-approach)}) rotate({14*arc(f)}) scale(.84)" opacity={approach}>
    {@render tongs(1-ease(f,0,.10)+ease(f,.75,.88))}
  </g>{/if}
  <g opacity={ease(p,.37,.45)}>{@render clock(263,48,'~5 min',turn/6)}</g>
{:else if step===6}
  {@render sprinkleSaffron()}
  {#if p>.39}{@render crystals(part(p,.39,.69),135,68,118,65,false,targets)}{/if}
  {#if p>.66}{@render mill(part(p,.66,.97),166,70,119,66,targets)}{/if}
{:else if step===7}
  {@render reserve(257,56,.41)}
{:else if step===8}
  {@const t=part(p,0,.66)}
  {#if t<1}<g opacity={1-ease(t,.85,1)}>{@render cupPour(t,192,66,171,120,'#a8d7dc',.48,.77)}</g>{/if}
{:else if step===9 || step===10}
  {#if closed>0}<g opacity={Math.min(1,4*closed)}>{@render cover(.42*(1-closed),braise)}</g>{/if}
  {#if step===9}<g opacity={ease(p,.41,.52)}>{@render clock(259,50,'~15 min',braise)}</g>
  {:else}{@render pat()}{/if}
{:else if step===11}
  <g opacity={ease(p,.06,.16)}>{@render clock(265,53,'5–10 min',reduce)}</g>
{:else if step===12}
  {@render taste()}
  {#if p>.48}{@render crystals(part(p,.48,.72),119,70,120,7)}{/if}
  {#if p>.72}{@render mill(part(p,.72,.98),166,73,125,8)}{/if}
{/if}
{#if contact>0}
  <g opacity={Math.min(1,contact*3)}><WoodenSpoon x={146+49*Math.sin(stirAngle)+18*(1-contact)} y={120+10*Math.cos(stirAngle)-47*(1-contact)} angle={22+16*Math.sin(stirAngle)}/></g>
{/if}
