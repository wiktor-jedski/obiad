<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, fork, measuringCup } from './CarbonaraFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { timer } from './PadThai.svelte';
  import { season } from './EggplantAdoboFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { pistoOil } from './PistoPan.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { aubergine, morsel, sauce, eggplants, grains, bits } from './StovetopEggplantWithHarissaChickpeasAndCuminYogurtFood.svelte';

  let { step, progress:p, id }: {step:number;progress:number;id:string} = $props();
  const source = [[44,43],[85,40],[125,45],[44,56],[84,53],[125,58]];
  const arc = (u:number) => Math.sin(Math.PI*u);
</script>

{#snippet hob(heat:number,oil=1)}
  {@render burner(146,177,heat)}<Skillet />{@render pistoOil(oil)}
{/snippet}

{#snippet heatOil()}
  {@const doses = 4*part(p,.02,.72)}
  {@const k = Math.min(3,Math.floor(doses))}
  {@const f = doses-k}
  {@const carry = ease(f,.30,.48)-ease(f,.82,1)}
  {@const tip = ease(f,.48,.60)-ease(f,.76,.87)}
  {@const fill = ease(f,.055,.23)-ease(f,.56,.77)}
  {@const stream = ease(f,.56,.63)-ease(f,.72,.80)}
  {@const sx = 123+24*carry}
  {@const sy = 77-5*carry}
  {@render hob(.44+.60*ease(p,0,.24),(k+ease(f,.62,.80))/4)}
  {#if p<.79}
    <g opacity={1-ease(p,.72,.79)}>
      {#if f<.29}<g transform="translate(123 74) scale(.70) translate(-159 -120)" opacity={(k===0?1:ease(f,0,.045))*(1-ease(f,.24,.29))}>{@render oilBottle(.30*part(f,0,.34))}</g>{/if}
      <g transform="translate({sx} {sy}) rotate({-42*tip}) scale(.79)">{@render spoon()}
        <ellipse rx={10.8*fill} ry={4.5*fill} transform="rotate(-20)" fill="#dcb751" stroke="#c29f4c" stroke-width=".7"/>
      </g>
      {#if stream>0}<path d="M{sx-7} {sy+6} Q{sx-8} 96 147 115" stroke="#e9c363" fill="none" stroke-width={3.5*stream}/>{/if}
    </g>
  {/if}
  <g opacity={ease(p,.68,.89)} stroke="#fff0ad" fill="none" stroke-width="1.7">
    {#each [106,151,177] as x,i (x)}{@const dx=2.5*Math.sin(18*p+i)}<path d="M{x+dx} {115+i%2*4} q6 -3 13 -1.5 t10 -1.5" opacity={.55+.33*Math.sin(p*15+i)}/>{/each}
  </g>
{/snippet}

{#snippet addEggplants()}
  {@const t = 6*part(p,.035,.82)}
  {@const leave = ease(p,.82,.93)}
  {@render hob(1.04-.4*ease(p,.76,.96))}
  {#if leave<1}<g transform="translate({84-29*leave} {50-19*leave}) scale(.76 .96)" opacity={1-leave}>{@render plate()}</g>{/if}
  {#each eggplants as [x,y,a],i (x)}
    {@const f = t-i}
    {@const place = ease(f,.15,.78)}
    {@const ex = mix(source[i][0],x,place)}
    {@const ey = mix(source[i][1],y,place)-13*arc(place)}
    <g transform="translate({ex} {ey}) rotate({mix(-5+4*(i%3),a,place)}) scale({mix(.32,.46,place)} {mix(.28,.44,place)})">{@render aubergine(id,0,0)}</g>
    {#if f>0 && f<1}
      {@const grip = ease(f,0,.15)-ease(f,.78,1)}
      <g transform="translate({ex+4} {ey-1-12*(1-grip)}) rotate(25) scale(.64)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>
    {/if}
  {/each}
{/snippet}

{#snippet brownAllSides()}
  {@const t = 6*part(p,.14,.95)}
  {@render hob(.64)}
  {#each eggplants as [x,y,a],i (x)}
    {@const f=t-i}
    {@const roll=ease(f,.16,.80)}
    {@const lift=arc(roll)}
    {@const brown=.14*ease(p,.08,.54)+.44*roll}
    <g transform="translate({x+3*lift} {y-10*lift}) rotate({a+22*lift}) scale(.46 {.44*(1-.46*lift)})">
      {@render aubergine(id,brown,ease(p,.10+i*.035,.20+i*.035))}
    </g>
    {#if f>0 && f<1}
      {@const grip=ease(f,0,.16)-ease(f,.8,1)}
      <g transform="translate({x+4+3*lift} {y-2-10*lift-17*(1-grip)}) rotate({3+16*lift}) scale(.67)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>
    {/if}
  {/each}
  {@render season('salt',part(p,.015,.29),116,113)}
  {@render season('pepper',part(p,.30,.55),186,119)}
{/snippet}

{#snippet coolScorch()}
  {@const lower=ease(p,.24,.43)}
  {@const smoke=(.20+.80*ease(p,.015,.24))*(1-ease(p,.47,.86))}
  {@const tilt=ease(p,.38,.54)-ease(p,.74,.87)}
  {@const sweep=part(p,.49,.73)}
  {@const sx=98+15*sweep}
  {@const exit=ease(p,.74,.9)}
  {@render hob(.64-.31*lower)}
  {#each eggplants as [x,y,a],i (x)}<g transform="translate({x} {y}) rotate({a}) scale(.46 .44)">{@render aubergine(id,.58+(i===0?.12*ease(p,.01,.23):0),1)}</g>{/each}
  <g fill="none" opacity={smoke}>
    {#each [91,100,111] as x,i (x)}
      {@const wave=Math.sin(p*18+i)*4}
      <path d="M{x} {101-i*2} C{x-12} 83 {x+14+wave} 85 {x+6} 69 S{x-2+wave} 51 {x+10} {37+i*3}" stroke="#beb9b5" stroke-width={3.3+i*.55} opacity={.63-i*.08}/>
    {/each}
  </g>
  {#if p>.34 && exit<1}
    <g transform="translate({sx+14*exit} {64-19*exit}) rotate({-36*tilt}) scale(.85)" opacity={ease(p,.34,.39)*(1-exit)}>
      {@render spoon()}<ellipse rx={10*(1-sweep)} ry={4.8*(1-sweep)} transform="rotate(-19)" fill="#a7d5da" stroke="#8ab8bf" stroke-width=".8"/>
    </g>
  {/if}
  {#each [0,1,2,3,4,5,6] as i (i)}
    {@const at=.49+.038*i}
    {@const fall=part(p,at,at+.115)}
    {@const along=part(at,.49,.73)}
    {@const x=92+15*along}
    {@const y=106-3*along+(i%2?1:-1)}
    {#if fall>0 && fall<1}<path transform="translate({x+2*fall} {mix(70,y,fall*fall)})" d="M0 -3 Q-3 1 -1 3 Q2 5 2 2Z" fill="#b2dade" stroke="#79aeb9" stroke-width=".75"/>{/if}
    {#if p>at+.115 && p<at+.23}<ellipse cx={x+2} cy={y} rx={2.2+5*part(p,at+.115,at+.23)} ry="1.5" stroke="#d7e4c9" stroke-width="1" fill="none" opacity={1-part(p,at+.115,at+.23)}/>{/if}
  {/each}
{/snippet}

{#snippet turnAndProbe()}
  {@const stand=ease(p,.36,.48)-ease(p,.59,.70)}
  {@const angle=84*stand}
  {@const rad=angle*Math.PI/180}
  {@const probe=ease(p,.74,.90)}
  {@render hob(.33)}
  {#each eggplants as [x,y,a],i (x)}
    {@const f=2*part(p,.018,.34)-(i===1?0:1)}
    {@const roll=(i===1||i===5)?ease(f,.15,.77):0}
    {@const lift=arc(roll)}
    {@const ex=i===4?x+22*(1-Math.cos(rad)):x+2*lift}
    {@const ey=i===4?y-22*Math.sin(rad):y-9*lift}
    <g transform="translate({ex} {ey}) rotate({a+(i===4?angle:18*lift)}) scale(.46 {.44*(1-.48*lift)})">{@render aubergine(id,.58+.25*ease(p,.04,.74),1)}</g>
    {#if (i===1||i===5) && f>0 && f<1}
      {@const grip=ease(f,0,.15)-ease(f,.77,1)}
      <g transform="translate({ex+4} {ey-1-14*(1-grip)}) rotate({6*lift}) scale(.68)" opacity={Math.min(1,4*grip)}>{@render tongs(1-grip)}</g>
    {:else if i===4 && p>.31 && p<.739}
      {@const grip=ease(p,.31,.36)-ease(p,.70,.739)}
      <g transform="translate({ex+2} {ey-1-15*(1-grip)}) rotate({-19*stand}) scale(.69)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>
    {/if}
  {/each}
  <g transform="translate(6 6) scale(.83)">{@render timer('~20 min',part(p,0,.83))}</g>
  {#if p>.71}
    <clipPath id="{id}-probe-depth"><rect x="136" y="16" width="96" height="106"/></clipPath>
    <g clip-path="url(#{id}-probe-depth)" opacity={ease(p,.71,.75)}>
      <g transform="translate({171-16*probe} {84+48*probe}) scale(.88)">{@render fork()}</g>
    </g>
  {/if}
{/snippet}

{#snippet cookMixture()}
  {@const pouring=step===9}
  {@const tilt=pouring?25*ease(p,.01,.16):0}
  {@const rad=tilt*Math.PI/180}
  {@const bx=82}
  {@const by=52}
  {@const clear=ease(p,.41,.53)}
  {@const cook=pouring?ease(p,.44,.94):1}
  {@const loosen=pouring?0:ease(p,.55,.92)}
  {@const stir=pouring?part(p,.52,.92):part(p,.61,.94)}
  {@const turn=2*Math.PI*stir}
  {@const swish=Math.sin(Math.PI*stir)}
  {@render hob(.33,pouring?1-cook:0)}
  {@render sauce(cook,loosen)}
  {#if !pouring}
    {@const water=ease(p,.45,.58)*(1-ease(p,.63,.89))}
    <ellipse cx="156" cy="117" rx={28*water} ry={6*water} fill="#d8c29a" opacity=".8" stroke="none"/>
  {/if}
  {#each eggplants as [x,y,a] (x)}<g transform="translate({x} {y}) rotate({a}) scale(.46 .44)">{@render aubergine(id,.83,1)}</g>{/each}
  {#if pouring && clear<1}<g transform="translate({bx-28*clear} {by-22*clear}) rotate({tilt}) scale(.73 .70)" opacity={1-clear}>{@render bowl()}</g>{/if}
  {#each bits as b (b.i)}
    {@const at=.09+.19*part((1-b.x)/2)}
    {@const slide=pouring?ease(p,at-.075,at):1}
    {@const drop=pouring?part(p,at,at+.13):1}
    {@const dx=mix(b.x*41,50.4,slide)}
    {@const dy=mix(b.y*7-1,-1,slide)}
    {@const x=mix(bx+dx*Math.cos(rad)-dy*Math.sin(rad),b.px,drop)}
    {@const y=mix(by+dx*Math.sin(rad)+dy*Math.cos(rad),b.py,drop*drop)}
    {@const push=swish*Math.sin(turn+b.i*1.93)}
    <g transform="translate({x+6*push} {y+2*push}) rotate({b.angle+tilt*(1-drop)+28*push}) scale({mix(.72,1,drop)})">{@render morsel(b.tomato,b.i,1,cook)}</g>
  {/each}
  {#if !pouring}
    {@render season('salt',part(p,0,.19),123,121)}
    {@render season('pepper',part(p,.19,.38),180,128)}
    {#each grains as g (g.i)}
      {#if p>(g.i%2?.28:.08)+.003*g.i}<circle cx={146+67*g.x+4*swish*Math.sin(g.i)} cy={124+18*g.y} r=".77" fill={g.i%2?'#41332b':'#f6dfbd'} stroke="none"/>{/if}
    {/each}
    {#if p>.34 && p<.67}
      {@const tip=ease(p,.36,.47)-ease(p,.57,.65)}
      {@const stream=ease(p,.43,.48)-ease(p,.55,.595)}
      <g transform="translate(168 66) rotate({-21-46*tip}) scale(.69) translate(27 25)" opacity={ease(p,.34,.39)-ease(p,.61,.67)}>{@render measuringCup(.23-.18*ease(p,.44,.57),'#99c9d1')}</g>
      {#if stream>0}<path d="M168 66 Q154 84 156 117" stroke="#a8d1d6" stroke-width={3.7*stream} fill="none"/>{/if}
    {/if}
  {/if}
  {#if stir>0 && stir<1}
    {@const contact=ease(stir,0,.13)-ease(stir,.85,1)}
    <g opacity={contact}><WoodenSpoon x={146+55*Math.sin(turn)} y={119+11*Math.cos(turn)-17*(1-contact)} angle={24+15*Math.sin(turn)} /></g>
  {/if}
  {#if cook>0}
    <g opacity={.40*cook}>{@render steam(141,95,p)}</g>
    {#each [90,120,165,216] as x,i (x)}
      {@const bubble=(p*4+i*.29)%1}
      <ellipse cx={x} cy={116+5*(i%2)} rx={1.4+2.9*bubble} ry={.8+1.1*bubble} fill="none" stroke="#f8bc71" stroke-width="1.1" opacity={cook*(1-bubble)}/>
    {/each}
  {/if}
  {#if pouring && p>.43}<g transform="translate(4 8) scale(.80)" opacity={ease(p,.43,.54)}>{@render timer('~5 min',part(p,.47,.95))}</g>{/if}
{/snippet}

{#if step===3}{@render heatOil()}
{:else if step===4}{@render addEggplants()}
{:else if step===5}{@render brownAllSides()}
{:else if step===6}{@render coolScorch()}
{:else if step===7}{@render turnAndProbe()}
{:else if step===9 || step===10}{@render cookMixture()}{/if}
