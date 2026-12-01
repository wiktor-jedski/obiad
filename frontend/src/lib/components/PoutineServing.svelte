<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { ease, mix, part, bowl } from './ZucchiniKitchen.svelte';
  import { drainPlate, drainSite, fry, curd, platter, pile, curds, gravy } from './PoutineFood.svelte';
  let {step,progress:p}: {step:number;progress:number} = $props();
  const id=$props.id();
  function lip(t:number) { return 116+94*ease(t,.18,.81)-184*ease(t,.86,1); }
  function tilt(t:number) { return 39*(ease(t,.04,.22)-ease(t,.84,.96)); }
  const rad=Math.PI/180;
  const cover=$derived(step===8 ? ease(p,.54,.835) : 0);
  const hitX=$derived(116+85*cover);
  function ribbonY(x:number) {return 135+3.4*Math.sin((x-116)*.105);}
  const ribbon=Array.from({length:44},(_,i)=>{const x=116+85*i/43;return `${i?'L':'M'}${x.toFixed(2)} ${ribbonY(x).toFixed(2)}`}).join(' ');
</script>

{#snippet potatoes()}
  {#each pile as site,i (site)}
    <g transform="translate({site[0]} {site[1]}) rotate({site[2]}) scale(1.08)">{@render fry(i,1)}</g>
  {/each}
{/snippet}

<g stroke="#443a2d" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
  {#if step===6}
    {@const move=ease(p,.025,.245)}
    {@const tip=ease(p,.24,.415)-ease(p,.79,.92)}
    {@const exit=ease(p,.8,.99)}
    {@const cx=mix(155,81,move)-174*exit}
    {@const cy=mix(131,73,move)-12*exit}
    {@const angle=27*tip}
    {@const size=mix(1,.83,move)}
    <g transform="translate({279*(1-move)} 0)">{@render platter()}</g>
    <g transform="translate({cx} {cy}) rotate({angle}) scale({size}) translate(-228 -145)">{@render drainPlate(1)}</g>
    {#each pile as site,i (site)}
      {@const src=drainSite(Math.floor(i/9),i%9)}
      {@const at=.358+.341*(17-i)/17}
      {@const slide=ease(p,at-.105,at)}
      {@const fall=part(p,at,at+.144)}
      {@const dx=mix(src.x-228,54,slide)*size}
      {@const dy=mix(src.y-145,0,slide)*size}
      {@const x=cx+dx*Math.cos(angle*rad)-dy*Math.sin(angle*rad)}
      {@const y=cy+dx*Math.sin(angle*rad)+dy*Math.cos(angle*rad)}
      <g transform="translate({mix(x,site[0],fall)} {mix(y,site[1],fall*fall)}) rotate({mix(src.a+angle,site[2],ease(fall))}) scale({mix(.69*size,1.08,fall)})">{@render fry(i,1)}</g>
    {/each}
  {:else}
    {@render platter()}
    {#if step===8 && cover>0}
      <!-- Gravy spreads out from successive points of contact, *below* the mound. -->
      {#each [123,145,169,192] as x,i (x)}
        {@const grow=ease(hitX,x-7,x+8)}
        <g transform="translate({x} {ribbonY(x)+6}) scale({grow} {grow})" stroke-width="1.1">
          <path d="M-23 1 Q-26 -5 -14 -7 Q-4 -11 2 -7 Q13 -10 18 -6 Q30 -4 23 2 Q26 6 16 8 Q9 13 -1 9 Q-11 13 -17 8 Q-28 7 -23 1Z" fill={gravy} stroke="#613422"/>
          <path d="M-16 7 q6 3 12 1 m12 0 7 -2" fill="none" stroke="#b77c50"/>
        </g>
      {/each}
    {/if}
    {@render potatoes()}
    {#if step===7 && p<1}
      <g transform="translate({lip(p)} {67-32*ease(p,.86,1)}) rotate({tilt(p)}) scale(.59) translate(-71 0)">{@render bowl()}</g>
    {/if}
    {#each curds as site,i (site)}
      {@const t=step===8 ? 1 : p}
      {@const at=.22+.49*i/(curds.length-1)}
      {@const slide=ease(t,at-.115,at)}
      {@const fall=part(t,at,at+.16)}
      {@const seated=Math.min(at,t)}
      {@const dx=(-44+(i*19)%72-71)*.59*(1-slide)}
      {@const dy=(-3+(i%3)*2)*.59*(1-slide)}
      {@const lx=lip(seated)+dx*Math.cos(tilt(seated)*rad)-dy*Math.sin(tilt(seated)*rad)}
      {@const ly=67+dx*Math.sin(tilt(seated)*rad)+dy*Math.cos(tilt(seated)*rad)}
      <g transform="translate({mix(lx,site[0],fall)} {mix(ly,site[1],fall*fall)}) rotate({mix(site[2]*.4+tilt(seated),site[2],fall)}) scale({site[3]*mix(.65,1,fall)})">{@render curd(i)}</g>
    {/each}
    {#if step===8}
      {@const dip=ease(p,.035,.18)}
      {@const lift=ease(p,.215,.345)}
      {@const move=ease(p,.28,.49)}
      {@const tip=ease(p,.465,.534)-ease(p,.85,.92)}
      {@const exit=ease(p,.9,.99)}
      {@const angle=52*tip}
      {@const lx=mix(mix(75,63,dip),hitX-13*Math.cos(angle*rad),move)+104*exit}
      {@const ly=mix(mix(58,76,dip)-18*lift,70,move)-100*exit}
      {@const full=ease(p,.15,.23)*(1-ease(p,.53,.85))}
      {@const flow=ease(p,.507,.54)-ease(p,.819,.852)}
      {@const reach=ease(p,.507,.54)}
      {#if cover>0}
        <defs>
          <clipPath id="{id}-food">
            {#each pile as site,i (site)}<rect transform="translate({site[0]} {site[1]}) rotate({site[2]}) scale(1.08)" x={-(19+i*3%8)} y="-3.2" width={2*(19+i*3%8)} height="6" rx="2"/>{/each}
            {#each curds as site (site)}<ellipse transform="translate({site[0]} {site[1]}) rotate({site[2]}) scale({site[3]})" rx="8.5" ry="6.4"/>{/each}
          </clipPath>
          <clipPath id="{id}-reach"><rect x="110" y="112" width={hitX-110+2} height="50"/></clipPath>
        </defs>
        <g clip-path="url(#{id}-food)"><g clip-path="url(#{id}-reach)">
          <path d={ribbon} fill="none" stroke={gravy} stroke-width="6.6"/>
          <path d={ribbon} transform="translate(0 -.9)" fill="none" stroke="#ac714b" stroke-width="1.4"/>
        </g></g>
      {/if}
      {#if exit<1}
        <g transform="translate({63-157*exit} 76) scale(.53)">{@render saucepan(id,1-.15*ease(p,.15,.22),gravy)}{@render steam(1,-5,p)}</g>
        {#if flow>0}
          {@const sx=lx+13*Math.cos(angle*rad)}
          {@const sy=ly+13*Math.sin(angle*rad)}
          <path d="M{sx} {sy} Q{sx+1.6} {sy+8} {hitX} {mix(sy,ribbonY(hitX),reach)}" fill="none" stroke={gravy} stroke-width={5.8*flow}/>
          <path d="M{sx+1} {sy+1} q2 8 1.3 14" fill="none" stroke="#bd8660" stroke-width={1.3*flow}/>
        {/if}
        <g transform="translate({lx} {ly}) rotate({angle}) translate(11 1)"><KitchenLadle {full} liquid={gravy}/></g>
      {/if}
      {#if cover>.2}<g opacity={ease(cover,.2,1)}>{@render steam(160,115,p)}</g>{/if}
    {/if}
  {/if}
</g>
