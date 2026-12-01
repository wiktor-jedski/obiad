<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { pot, lid, cupPour, stream } from './OssobucoFood.svelte';
  import { bubbling, vapour } from './BeefPumpkinStewFood.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { rosemary } from './BakedGiltheadBreamFood.svelte';
  import { butter } from './BeefStroganoffFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { bite, produce, links, log, juices } from './RosemaryBraisedRedCabbageWithKabanosFood.svelte';
  let {step,progress:p,serving=0}: {step:number;progress:number;serving?:number}=$props();
  const sugar=sites(26);
  const herbs=[[-31,-8,-14],[17,0,23]];
  const veg=$derived(step>6?1:part(p,0,.286));
  const pats=$derived(step>6?1:part(p,.258,.472));
  const oil=$derived(step>6?1:part(p,.455,.605));
  const vinegar=$derived(step>6?1:part(p,.588,.78));
  const sweet=$derived(step>6?1:part(p,.756,.995));
  const water=$derived(step>7?1:step===7?part(p,.012,.39):0);
  const cover=$derived(step===8?ease(p,.12,.232)-ease(p,.34,.407)+ease(p,.532,.595)-ease(p,.643,.707)+ease(p,.911,.98):step===9?1-ease(p,.02,.16)+ease(p,.614,.744):step===10?1-ease(p,.024,.20):0);
  const heat=$derived(step<8 || serving>0?0:step===8?.83*ease(p,0,.105)-.53*ease(p,.114,.19):.30);
  const soft=$derived(step<8?0:step===8?ease(p,.17,.93):1);
  const waterCheck=$derived(part(p,.702,.839));
  const reduction=$derived(step===10?ease(p,.215,.96):0);
  const wet=$derived(step<8?.28*ease(vinegar,.24,.8)+.72*ease(water,.24,.8):step===8?1-.83*ease(p,.34,.70)+.68*ease(waterCheck,.24,.8):.85);
  const linksIn=$derived(step<9?0:step===9?part(p,.157,.605):1);
  const linkSoft=$derived(step===9?ease(p,.63,.94):step===10?1:0);
  const stir=$derived(step===7?part(p,.337,.598):step===8?part(p,.389,.542)+part(p,.814,.92):0);
  const beat=$derived(stir*Math.PI*4);
  const turn=$derived(.65*Math.sin(beat));
  const cos=$derived(Math.cos(turn));
  const sin=$derived(Math.sin(turn));
  const dissolved=$derived(step<7?0:step===7?ease(p,.338,.568):1);
  const salt=$derived(step>7?1:step===7?part(p,.57,.795):0);
  const pepper=$derived(step>7?1:step===7?part(p,.773,.985):0);
  const taken=$derived(Math.max(0,serving-1));
</script>

{#snippet vegetables()}
  {#if veg<1}<g transform={tipPose(veg,142,54,60,67)}>{@render plate()}</g>{/if}
  {#each produce as s (s.i)}
    {@const xx=cos*s.x-sin*s.y}
    {@const yy=sin*s.x+cos*s.y}
    {@const x=160+(81-15*soft)*xx}
    {@const y=92+yy*(19-4*soft)-(1-s.x*s.x-s.y*s.y)*(12-8*soft)+4*reduction}
    {@const visible=1-(s.x<.18 && s.i%3===0?Math.min(1,taken):s.x>.18 && s.i%3===1?Math.max(0,taken-1):0)}
    {#if visible>0}<g transform={veg<1?feedPose(veg,142,54,60,s.x,s.y,.68*(1-s.x)/2+.32*s.i/76,x,y):`translate(${x} ${y})`} opacity={visible}>
      <g transform="rotate({s.angle*(1-.45*soft)+11*turn}) scale({.73+.12*(s.i%3)-.09*soft})">{@render bite(s.kind,s.i,soft)}</g>
    </g>{/if}
  {/each}
{/snippet}
{#snippet sprigsAndButter()}
  {#if pats>0}
    {#if pats<1}<g transform={tipPose(pats,154,59,39,67)} opacity={ease(pats,0,.045)}>{@render plate()}</g>{/if}
    {#each herbs as h,i (h)}
      <g transform={feedPose(pats,154,59,39,i*.85-.4,-.23+.46*i,.23+.28*i,160+h[0]*cos-h[1]*sin,92+h[1]+4*turn+soft*2)} opacity={ease(pats,0,.045)}><g transform="rotate({h[2]+9*turn}) scale(.59 .53)">{@render rosemary(soft)}</g></g>
    {/each}
    {#if soft<.85}<g transform={feedPose(pats,154,59,39,.33,.32,.72,183+8*turn,91+2*turn)} opacity={ease(pats,0,.045)*(1-ease(soft,.05,.85))}><g transform="scale({.79-.29*soft} {.82-.40*soft})">{@render butter()}</g></g>{/if}
  {/if}
{/snippet}
{#snippet sugars()}
  {#if sweet>0 && dissolved<1}
    {#if sweet<1}<g transform={tipPose(sweet,171,56,32,71)} opacity={ease(sweet,0,.045)}>{@render bowl()}</g>{/if}
    {#each sugar as s (s.i)}
      {@const x=174+s.x*15+13*turn}
      {@const y=94+s.y*3.5-6*(1-s.x*s.x-s.y*s.y)}
      <g transform={feedPose(sweet,171,56,32,s.x,s.y,(1-s.x)*.43+.14*s.i/25,x,y)} opacity={ease(sweet,0,.045)*(1-dissolved)}>
        <path d="M-3.6 .8l.5 -2.7 2 -1.6 2.8 .7 1.7 2.2 -.8 2.1 -3.4 .3Z" fill={s.i%3?'#ac7845':'#c69764'} stroke="#8d613e" stroke-width=".65"/><path d="m-1.6 -.8 1.2 -.7" stroke="#e1b688" stroke-width=".9"/>
      </g>
    {/each}
  {/if}
{/snippet}
{#snippet sausageTransfer()}
  {#if linksIn>0}
    {#if linksIn<1}<g transform={tipPose(linksIn,151,53,60,67)} opacity={ease(linksIn,0,.045)}>{@render plate()}</g>{/if}
    {#each links as s (s.i)}
      {@const x=160+s.x*(76-7*reduction)}
      {@const y=90+s.y*(18-2.5*reduction)+2*linkSoft+4*reduction}
      {@const visible=1-(s.i===0 || s.i===7?Math.min(1,taken):s.i===4 || s.i===10?Math.max(0,taken-1):0)}
      {#if visible>0}<g transform={linksIn<1?feedPose(linksIn,151,53,60,(s.i%3-1)*.72,(Math.floor(s.i/3)-3.5)/4,.73*(2-s.i%3)/2+.27*s.i/23,x,y):`translate(${x} ${y})`} opacity={visible*ease(linksIn,0,.045)}>
        <g transform="rotate({s.angle*.69}) scale({.60+.16*(s.i%3)/2+.12*ease(linksIn,.26,.82)})">{@render log(s.i,linkSoft)}</g>
      </g>{/if}
    {/each}
    <!-- Settled links nestle between the soft folded leaves rather than floating over them. -->
    {#each produce as s (s.i)}
      {#if s.kind==='cabbage' && s.i%3===0 && (taken===0 || s.x>.18)}<g opacity={linkSoft} transform="translate({160+66*s.x} {90+15*s.y+4*reduction}) rotate({s.angle*.7}) scale(.76)">{@render bite(s.kind,s.i,1)}</g>{/if}
    {/each}
  {/if}
{/snippet}
{#snippet oilSpoon()}
  {@const tilt=ease(oil,.065,.30)-ease(oil,.77,.94)}
  {@const fill=1-ease(oil,.28,.74)}
  <g opacity={ease(oil,0,.07)-ease(oil,.91,1)}>
    {@render stream(145,53,146,91,'#dabb5e',3.3,ease(oil,.26,.36)-ease(oil,.68,.78))}
    <g transform="translate(145 {53-18*(1-tilt)}) rotate({-46*tilt}) scale(.88) translate(12 -2)">{@render spoon()}
      {#if fill>0}<ellipse rx={10.5*Math.sqrt(fill)} ry={4*fill} fill="#dbb650" stroke="#b69b4c" stroke-width=".9" transform="rotate(-20)"/>{/if}
    </g>
  </g>
{/snippet}
{#snippet stirring(t:number)}
  {@const contact=ease(t,0,.09)-ease(t,.90,1)}
  {#if contact>0}<g opacity={contact}><WoodenSpoon x={160+55*Math.sin(beat)} y={92+10*Math.cos(beat)-47*(1-contact)} angle={15+20*Math.sin(beat)}/></g>{/if}
{/snippet}

{#if !serving}{@render burner(160,179,heat)}{/if}
{@render pot('#937e71')}
{@render juices(wet,soft,reduction)}
{#if oil>.27 && soft<1}<ellipse cx="147" cy="93" rx={16*ease(oil,.27,.76)} ry={4*ease(oil,.27,.76)} fill="#d5b35c" stroke="#b29753" stroke-width=".9" opacity={.88-.83*dissolved}/>{/if}
{@render vegetables()}
{@render sprigsAndButter()}
{@render sugars()}
{#if step===6 && oil>0 && oil<1}{@render oilSpoon()}{/if}
{#if step===6 && vinegar>0 && vinegar<1}<g opacity={ease(vinegar,0,.05)-ease(vinegar,.92,1)}>{@render cupPour(vinegar,190,53,185,92,'#973d54',.65,.73)}</g>{/if}
{#if step===7 && water>0 && water<1}<g opacity={ease(water,0,.05)-ease(water,.92,1)}>{@render cupPour(water,186,52,180,91,'#a5cfdb',.93,.84)}</g>{/if}
{#if salt>0}<g opacity={1-.62*soft}>{@render seasoning(salt,'salt',135,91,36)}</g>{/if}
{#if pepper>0}<g opacity={1-.46*soft}>{@render seasoning(pepper,'pepper',184,94,38)}</g>{/if}
{#if step>=9}{@render sausageTransfer()}{/if}
{#if step>=8 && !serving}
  <g transform="translate(160 {93+3*reduction})" opacity={1-cover}>{@render bubbling(p,heat*(1-.58*reduction))}{@render vapour(p,heat*(1+.55*reduction))}</g>
{/if}
{#if step===7}{@render stirring(stir)}
{:else if step===8}
  {#if waterCheck>0 && waterCheck<1}<g opacity={ease(waterCheck,0,.07)-ease(waterCheck,.91,1)}>{@render cupPour(waterCheck,187,49,183,94,'#afd6de',.27,.64)}</g>{/if}
  {@render stirring(stir>1?stir-1:stir)}
{/if}
{#if cover>0}
  <g transform="translate({160+68*(1-cover)} {93-156*(1-cover)}) rotate({-20*(1-cover)})">{@render lid()}</g>
  {#if cover>.985 && heat>0}<g transform="translate(81 87) scale(.43)">{@render vapour(p,.5)}</g>{/if}
{/if}
{#if step>=8 && !serving}
  {@const elapsed=step===8?part(p,.203,.98):step===9?part(p,.735,.98):part(p,.20,.97)}
  {#if elapsed>0}<g opacity={ease(elapsed,0,.07)}>{@render clock(274,29,step===8?'1½ h':step===9?'20 min':'10 min',elapsed)}</g>{/if}
{/if}
