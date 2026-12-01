<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, measuringCup } from './CarbonaraFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { spoon, onionDie, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { openedCan, bubbles, stirring } from './ChiliConCarneFood.svelte';
  import { seasoning } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { piece } from './BelgianStoempFood.svelte';
  import { bay } from './OssobucoFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { tomato } from './PortugueseFishStewCaldeiradaDePeixeFood.svelte';
  import Catch from './PortugueseFishStewCaldeiradaDePeixeCatch.svelte';
  import Serve from './PortugueseFishStewCaldeiradaDePeixeServe.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const veg=sites(32), herbs=sites(28), potatoes=sites(11), garnish=sites(20), grains=sites(17);
  const plums=[[87,119,70,118],[167,108,165,99],[194,130,211,127]];
  const soft=$derived(step===4?ease(p,.65,.95):1);
  const wine=$derived(step<8?0:step===8?ease(p,.09,.31):1);
  const reduction=$derived(step<8?0:step===8?ease(p,.64,.97):1);
  const juice=$derived(step<10?0:step===10?ease(p,.38,.55):1);
  const water=$derived(step<10?0:step===10?ease(p,.68,.80):1);
  const stewed=$derived(step<12?0:step===12?ease(p,.07,.94):1);
  const serve=$derived(step===26?ease(p,.285,.435):0);
  const serving=$derived(step===26?3*part(p,.44,.965):0);
  const panX=$derived(mix(146,85,serve)), panY=$derived(mix(120,83,serve)), size=$derived(mix(1,.70,serve));
  const turn=$derived(step===4?part(p,.62,.97):step===7?part(p,.55,.98):0);
  const sauce=$derived(`hsl(${mix(12,18,stewed)} ${mix(61,65,water)}% ${mix(40,55,water)-5*stewed}%)`);
  function amount(at:number,a:number,b:number) { return step<at?0:step>at?1:part(p,a,b); }
</script>

{#snippet plateAt(x:number,y:number,t:number)}
  {#if t<1}<g transform="translate({x-45*ease(t,.76,1)} {y-24*ease(t,.76,1)}) rotate({18*ease(t,.02,.28)}) scale(.55 .58)" opacity={1-ease(t,.76,1)}>{@render plate()}</g>{/if}
{/snippet}
{#snippet additions(kind:'veg'|'herbs'|'potato',t:number,x:number,y:number)}
  {@const list=kind==='veg'?veg:kind==='herbs'?herbs:potatoes}
  {#each list as s (s.i)}
    {@const at=.17+.48*s.i/list.length}
    {@const slide=ease(t,at-.14,at)}
    {@const fall=ease(t,at,at+.18)}
    {@const sx=mix(x+s.x*33,x+39,slide)}
    {@const sy=mix(y-3+s.y*7,y+11,slide)}
    {@const wave=Math.sin(turn*Math.PI)*Math.sin(4*turn*Math.PI+s.angle)}
    {@const zone=kind==='potato'?-1:1}
    {@const dx=146+zone*78*s.x+5*wave}
    {@const dy=120+zone*21*s.y+2*wave}
    <g transform="translate({mix(sx,dx,fall)} {mix(sy,dy,fall*fall)-7*Math.sin(Math.PI*fall)}) rotate({s.angle+13*wave})" opacity={kind==='potato'?1:1-(kind==='veg'?.68:.51)*juice}>
      {#if kind==='potato'}<g transform="scale({.55+.10*fall} {.57-.09*stewed})">{@render piece(s.i%3)}</g>
      {:else if kind==='herbs'}
        {#if s.i%3===0}{@render seasoning('garlic',s.i)}{:else if s.i%3===1}{@render seasoning('chilli',s.i)}{:else}<path d="m-2 -1.4 4.7 -.5 .3 2.5 -4.6 .8Z" fill="#77904c" stroke="#587241" stroke-width=".6"/>{/if}
      {:else if s.i%3!==0}<g transform="scale({.80-.10*soft} {.78-.19*soft})" opacity={1-.18*soft}>{@render onionDie()}</g>
      {:else}<path d="m-5 -3 8 -.8 1.8 5.2 -6 .9 -3 -1.8Z" transform="scale(1 {1-.23*soft})" fill="#ce503a" stroke="#8e402e" stroke-width="1.1"/><path d="m-3 -1 4 -.6" stroke="#f19465" stroke-width="1.1"/>{/if}
    </g>
  {/each}
{/snippet}
{#snippet measure(t:number,x:number,y:number,color:string,label:string)}
  {@const pour=ease(t,.14,.27)-ease(t,.72,.84)}
  {@const leave=ease(t,.83,1)}
  {#if t<1}
    <g transform="translate({x+32*leave} {y-16*leave}) rotate({-61*pour}) scale(.83) translate(27 25)" opacity={1-leave}>
      {@render measuringCup(.83*(1-ease(t,.24,.75)),color)}
      <rect x="-18" y="-12" width="26" height="18" rx="2" fill="#f0e9ce" stroke="none"/><text x="-5" y=".6" text-anchor="middle" font-family="system-ui,sans-serif" font-size="8.5" font-weight="700" stroke="none" fill="#514a3e">{label}</text>
    </g>
    {@const head=ease(t,.22,.33)}
    {@const tail=ease(t,.73,.81)}
    {#if head>tail}<path d="M{x} {y}Q{x-4} {y+19} {x-9} 119" fill="none" stroke={color} pathLength="1" stroke-width="4.7" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
  {/if}
{/snippet}
{#snippet plumsInSauce()}
  {@const can=amount(10,.27,.64)}
  {#each plums as loc,i (loc)}
    {@const fall=part(can,.22+i*.16,.46+i*.16)}
    {@const f=step<11?0:step===11?part(p,.02+i*.316,.02+(i+1)*.316):1}
    {@const push=ease(f,.22,.53)}
    {@const crush=ease(f,.46,.74)}
    {@const x=mix(mix(119,loc[0],fall),mix(loc[2],loc[0],stewed),push)}
    {@const y=mix(mix(64,loc[1],fall*fall),mix(loc[3],loc[1],stewed),push)}
    {#if fall>0}<g transform="translate({x} {y}) rotate({-12+i*12+16*fall}) scale({.73-.11*stewed} {.72-.18*stewed})" opacity={1-.48*stewed}>{@render tomato(crush,stewed)}</g>{/if}
    {#if step===11 && f>0 && f<1}<g opacity={ease(f,0,.1)-ease(f,.88,.99)}><WoodenSpoon x={x+(i===0?8:-5)*(1-.55*crush)} y={y-25*(1-ease(f,.05,.22))-23*ease(f,.80,.99)} angle={i===0?46:20}/></g>{/if}
  {/each}
  {#if step===10 && p>=.27 && can<1}
    {@const tilt=ease(can,.03,.24)-ease(can,.73,.9)}
    <g transform="translate(119 64) rotate({-110*tilt}) scale(.85) translate(19 0)" opacity={1-ease(can,.82,1)}>{@render openedCan('tomato',1-ease(can,.22,.74))}</g>
    {#if can>.22 && can<.78}<path d="M119 64 q3 20 -3 51" fill="none" stroke="#cc5b40" stroke-width={4*(ease(can,.22,.3)-ease(can,.70,.78))}/>{/if}
  {/if}
{/snippet}
{#snippet splashSeasoning()}
  {@const salt=step===16?part(p,.42,.90):1}
  {#each grains as s (s.i)}
    {@const at=s.i*.039}
    {@const f=ease(salt,at,at+.24)}
    {#if salt>at}<circle cx={mix(114+66*at,120+62*at+s.x*18,f)} cy={mix(63,118+s.y*15,f*f)} r="1.15" fill="#fff4d8" stroke="#a99270" stroke-width=".35" opacity={1-.48*f}/>{/if}
  {/each}
  {#if step===16 && p<.43}
    {@const dip=ease(p,.02,.18)}{@const lift=ease(p,.19,.40)}
    <g transform="translate({mix(149,190,lift)} {mix(86+34*dip,66,lift)}) scale(.87)" opacity={1-ease(p,.37,.43)}>{@render spoon()}
      {#if lift>0}<ellipse rx="10" ry="4.1" transform="rotate(-20)" fill={sauce} stroke="none"/>{/if}
    </g>
  {:else if step===16 && salt<1}<g opacity={ease(p,.42,.46)-ease(p,.80,.90)}>{@render shaker(114+66*Math.min(.7,salt),false,salt)}</g>{/if}
{/snippet}

{#snippet pan()}
  {@const oil=amount(4,.07,.22)}
  {@const liquid=wine*(1-.5*reduction)}
  {@render burner(146,174,step===4?.72*ease(p,.01,.14):.67)}<Skillet/>
  {#if oil>0}<ellipse cx={mix(159,146,oil)} cy="120" rx={82*Math.sqrt(oil)} ry={23*Math.sqrt(oil)} fill="#ac9552" stroke="#cdaf66" stroke-width="1.2"/>{/if}
  {#if wine>0}
    {#if reduction>0 && juice<1}<ellipse cx="146" cy="120" rx="93" ry="29" fill="#a27e4c" stroke="#c8ac72" stroke-width="1.2" opacity={.75*reduction}/>{/if}
    <ellipse cx="146" cy={119+4*reduction} rx={93*Math.sqrt(liquid)} ry={29*Math.sqrt(liquid)} fill="#d5b05c" stroke="#ebce86" stroke-width="1.3"/>
  {/if}
  {#if juice>0}<ellipse cx="146" cy={122-2*water} rx={mix(65,93,juice*(.64+.36*water))} ry={mix(19,29,juice*(.64+.36*water))} fill={sauce} stroke="#aa523a" stroke-width="1.5" opacity={juice}/>{/if}
  {#if step>4 || p>=.245}
    {@const add=amount(4,.245,.64)}
    {#if step===4}{@render plateAt(88,56,add)}{/if}{@render additions('veg',add,88,56)}
  {/if}
  {#if step>=7}
    {@const add=amount(7,.015,.59)}
    {#if step===7}{@render plateAt(109,55,add)}{/if}{@render additions('herbs',add,109,55)}
  {/if}
  {#if step===4}{@render oilBottle(.31*part(p,0,.245))}{/if}
  {#if step===4 || step===7}{@render stirring(turn)}{/if}
  {#if step===8 && p<.36}{@render measure(part(p,0,.36),143,58,'#dec781','400 ml')}{/if}
  {#if step>=8}
    {@const t=amount(8,.33,.62)}
    {#if step===8 && p>=.33}{@render plateAt(179,61,t)}{/if}
    {#if step>8 || p>=.33}
      {#each [-9,-3,2,7,12,17,22] as dx,i (dx)}
        {@const drop=ease(t,.10+i*.041,.50+i*.041)}
        <path d="M-3 -2q2 5 5 2t3 2" transform="translate({mix(172+dx*.49,129+dx,drop)} {mix(59+i%2,119+4*(i%3),drop*drop)}) rotate({i*27})" fill="none" stroke="#aa5225" stroke-width="1.6" opacity={1-.50*juice}/>
      {/each}
      {@const drop=ease(t,.45,.84)}
      <g transform="translate({mix(191,191,drop)} {mix(60,117,drop*drop)}) rotate({21+37*drop}) scale(.70)" opacity={1-.39*juice}>{@render bay()}</g>
    {/if}
  {/if}
  {#if step>=10}
    {@const add=amount(10,0,.295)}
    {#if step===10}{@render plateAt(87,59,add)}{/if}
    {@render additions('potato',add,87,59)}{@render plumsInSauce()}
    {#if step===10 && p>=.61 && p<.89}{@render measure(part(p,.61,.89),178,61,'#a8cdd3','300 ml')}{/if}
  {/if}
  {#if step===8 || step>=10}
    {@const boil=step===8?ease(p,.59,.78):step===10?ease(p,.83,.97):.80}
    {@render bubbles(p,boil)}
    {#if step===8 || step===10 || step===12}<g opacity={.75*boil}>{@render steam(163,91,p)}</g>{/if}
  {/if}
  {#if step===12}{@render clock(251,59,'20–25′',part(p,.04,.94))}{/if}
  {#if step>=16}{@render splashSeasoning()}{/if}
  {#if step>=17}<Catch {step} progress={p} {serving}/>{/if}
  {#if step===26}
    {@const t=part(p,0,.29)}
    {@render plateAt(126,55,t)}
    {#each garnish as s (s.i)}
      {@const fall=ease(t,.10+.48*s.i/garnish.length,.42+.48*s.i/garnish.length)}
      <g transform="translate({mix(126+25*s.x,146+79*s.x,fall)} {mix(51+5*s.y,117+24*s.y,fall*fall)}) rotate({s.angle+39*fall}) scale(.96)">{@render chopped()}</g>
    {/each}
  {/if}
{/snippet}

<g transform="translate({panX} {panY}) scale({size}) translate(-146 -120)">{@render pan()}</g>
{#if step===26 && serve>0}<Serve layout={serve} {serving}/>{/if}
