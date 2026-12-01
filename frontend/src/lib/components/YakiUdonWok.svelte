<svelte:options namespace="svg" />
<script lang="ts">
  import { burner, wok, bowl } from './KitchenWok.svelte';
  import { spoonPour } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { ease, part, mix, spoon } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { vegetable, udon, bites, greens, type Bite } from './YakiUdonFood.svelte';
  import { additions, amount, seasoningMarks } from './YakiUdonCondiments.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const oil='#c99e51';
  const vegLoad=$derived(step===7?part(p,.01,.46):1);
  const capLoad=$derived(step===8?part(p,.015,.41):1);
  const scoop=$derived(step===8?part(p,.29,.63):1);
  const noodleLoad=$derived(step===9?part(p,.32,.82):1);
  const saute=$derived(step===7?part(p,.42,.97):step===8?part(p,.60,.97):0);
  const soft=$derived(step===7?ease(saute,.1,.91):1);
  const capSoft=$derived(step===8?ease(saute,.08,.91):1);
  const twist=$derived(Math.sin(saute*Math.PI*4)*1.12);
  const fry=$derived(step===11?part(p,.025,.93):0);
  const lift=$derived(Math.sin(fry*Math.PI*3)**2);
  const wave=$derived(Math.sin(fry*Math.PI*6));
  const coat=$derived(step===12?1:step===11?ease(fry,.05,.97):0);
  const sauce=$derived(step===10?.4*amount(p,0)+.38*amount(p,1)+.22*amount(p,3):step===11?1-coat:0);
  const tx=$derived(144+7*wave);
  const ty=$derived(121-9*lift);
  function end(s:Bite){
    const x=s.x*Math.cos(twist)-s.y*4.4*Math.sin(twist);
    const y=s.y*Math.cos(twist)+s.x/4.4*Math.sin(twist);
    return [144+x+wave*(3+s.i%4),121+y-lift*(15+s.i%5*2)];
  }
</script>

{#snippet greenPose(s:Bite,x:number,y:number)}
  {@const carry=ease(scoop,.06,.49)}
  {@const drop=part(scoop,.51+s.i*.022,.69+s.i*.023)}
  {@const fx=mix(247,157,carry)+s.x*.10}
  {@const fy=mix(65,67,carry)-23*Math.sin(Math.PI*carry)+s.y*.15}
  <g transform="translate({mix(fx,x,drop)} {mix(fy,y,drop*drop)}) rotate({s.angle*.72}) scale(.83)">{@render vegetable('green',s.i)}</g>
{/snippet}
{#snippet bits(front:boolean)}
  {#each bites as s (s.key)}
    {#if s.front===front && (step>=8 || (s.kind!=='shiitake' && s.kind!=='green'))}
      {@const cap=s.kind==='shiitake'}
      {@const green=s.kind==='green'}
      {@const t=cap?capLoad:vegLoad}
      {@const ready=cap?capSoft:soft}
      {@const xy=end(s)}
      {#if green && step===8}{@render greenPose(s,xy[0],xy[1])}
      {:else}
        <g transform="{feedPose(t,126,69,50,s.x/75,s.y/17,cap?s.i/9:s.order,xy[0],xy[1])} rotate({s.angle*.72+twist*24+wave*8}) scale({green?.83:cap?.82:.87})">{@render vegetable(s.kind,s.i,ready)}</g>
      {/if}
    {/if}
  {/each}
{/snippet}

{#snippet cords()}
  {@const angle=.61*ease(noodleLoad,.04,.24)}
  {#each [0,1,2,3,4,5,6] as i (i)}
    {@const at=.24+i*.053}
    {@const slide=ease(noodleLoad,at-.14,at)}
    {@const fall=part(noodleLoad,at,at+.19)}
    {@const dx=-40*(1-slide)}
    {@const size=mix(.66-.42*slide,1.30,fall)}
    {@const y=mix(59+dx*Math.sin(angle)-1,115,fall*fall)-lift*(18+i*1.8)}
    <g transform="translate({mix(122+dx*Math.cos(angle),144,fall)+4*wave} {y}) rotate({35*ease(noodleLoad,.04,.24)*(1-fall)+wave*4}) scale({size} {.71+.28*fall+.77*Math.sin(Math.PI*fall)+.18*lift})">{@render udon(1,coat,i)}</g>
  {/each}
{/snippet}

{#if step===6}
  {@const pour=part(p,.018,.56)}
  {@const o=ease(pour,.37,.79)}
  {@const roll=part(p,.51,.88)}
  {@const swing=Math.sin(roll*Math.PI*2)}
  {@render burner(ease(p,.025,.48))}
  <g transform="translate({144+4*swing} {121-5*Math.sin(roll*Math.PI)}) rotate({6*swing})">
    {@render wok(o*(.32+.68*ease(roll)))}
    {#if o>0 && roll<1}<ellipse cx={10-18*swing} cy="0" rx={15*o} ry={3.5*o} fill={oil} stroke="#aa8747" stroke-width="1" opacity={1-roll}/>{/if}
    <path d="M-48 1q8 -3 15 -2 m45 5q9 .5 17 -2" fill="none" stroke="#ffe2a0" stroke-width="1.7" opacity={ease(p,.66,.94)}/>
  </g>
  {@render spoonPour(pour,154,121,oil,false)}
{:else}
  {@render burner(1)}
  <g transform="translate({tx} {ty}) rotate({-7*wave}) translate(-144 -121)">
    <g transform="translate(144 121)">{@render wok(1)}
      {#if sauce>0}<g transform="scale({Math.sqrt(sauce)})"><ellipse rx="76" ry="15.4" fill={step===10 && amount(p,1)<.01?'#d8aa62':'#8c5938'} stroke="#a6774f" stroke-width="1.2"/><path d="M-61 -3q10 -4 23 -4 m61 14q12 -.6 22 -3" fill="none" stroke="#e8b47d" stroke-width="1.8"/></g>{/if}
    </g>
    {#if step===7 && vegLoad<1}<g transform={tipPose(vegLoad,126,69,50,67)}>{@render plate()}</g>{/if}
    {#if step===8}
      {#if capLoad<1}<g transform={tipPose(capLoad,126,69,50,67)}>{@render plate()}</g>{/if}
      <g transform="translate(247 66) scale(.85)">{@render bowl()}
        {#each greens.slice(7) as s (s.i)}<g transform="translate({s.x*21} {s.y*4}) rotate({s.angle}) scale(.85)">{@render vegetable('green',s.i)}</g>{/each}
      </g>
      {#if scoop<1}
        {@const carry=ease(scoop,.06,.49)}
        {@const leave=ease(scoop,.75,1)}
        <g transform="translate({mix(247,157,carry)+30*leave} {mix(65,67,carry)-23*Math.sin(Math.PI*carry)-22*leave}) rotate({43*ease(scoop,.44,.60)}) scale(.73)" opacity={1-leave}>{@render spoon()}</g>
      {/if}
    {/if}
    {#if step===9 && noodleLoad<1}<g transform={tipPose(noodleLoad,122,59,40,60)}>{@render colander()}</g>{/if}
    {@render bits(false)}
    {#if step>=9}{@render cords()}{/if}
    {@render bits(true)}
    {#if step===10 || step===11}<g transform="translate({4*wave} {-23*lift})">{@render seasoningMarks(step===10?p:1,coat)}</g>{/if}
  </g>
  {#if step===9}{@render spoonPour(part(p,.012,.33),176,119,oil,false)}{/if}
  {#if step===10}{@render additions(p)}{/if}
  {#if saute>0 && saute<1}
    {@const contact=ease(saute,0,.09)-ease(saute,.91,1)}
    <g transform="translate({145+40*Math.sin(Math.PI*4*saute)+24*(1-contact)} {119+9*Math.cos(Math.PI*4*saute)-38*(1-contact)}) rotate({13*twist}) scale(.83)" opacity={contact}>{@render spatula()}</g>
  {/if}
  {#if step===7 || step===8}<g opacity={ease(saute,0,.14)}>{@render clock(59,42,step===7?'5 min':'1 min',saute)}</g>{/if}
  <g opacity={step===7?.64*soft:step===9?.22+.62*ease(p,.70,.97):step>=11?.62+.38*coat:.60}>{@render steam(tx-23,ty-22-21*lift,p)}</g>
  {#if step>=11}<g opacity={.88*coat}>{@render steam(tx+31,ty-23-21*lift,p+.34)}</g>{/if}
{/if}
