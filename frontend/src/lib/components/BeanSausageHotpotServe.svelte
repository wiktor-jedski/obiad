<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { bowl,ease,mix,part } from './ZucchiniKitchen.svelte';
  import { pan } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { crustyBread } from './CarbonadaCriollaFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { beans,links,bedOfLinks,bedOfBeans,link,tomato,cookedSauce,butterBean,xAt,yAt } from './BeanSausageHotpotFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const portion=12,selected=7;
  const potX=87,potY=80,small=.63,bowlX=210,bowlY=119;
  const startX=potX+links[selected][0]*small,startY=potY+links[selected][1]*small;
  const t=$derived(part(p,.012,.533));
  const dip=$derived(ease(t,0,.19));
  const catchBeans=$derived(ease(t,.17,.30));
  const travel=$derived(ease(t,.30,.67));
  const empty=$derived(ease(t,.69,.88));
  const retreat=$derived(ease(t,.87,1));
  const angle=$derived(33*(ease(t,.65,.79)-retreat));
  const lx=$derived(mix(potX+3,bowlX-6,travel)+26*retreat);
  const ly=$derived(mix(potY-3,bowlY-27,travel)-11*(1-dip)-18*Math.sin(travel*Math.PI)-16*retreat);
  const s=$derived(part(p,.522,.88));
  const carry=$derived(ease(s,.18,.79));
  const sx=$derived(mix(startX,bowlX+4,carry));
  const sy=$derived(mix(startY,bowlY,carry)-46*Math.sin(Math.PI*carry));
  const bread=$derived(ease(p,.80,.98));
</script>

<!-- One scoop of beans and sauce, then a whole link. The portions that leave
     the casserole are the same pieces that travel to the serving bowl. -->
<g transform="translate({potX} {potY}) scale({small})">
  {@render pan(0,0,'#846746')}{@render tomato(1-.065*travel,true)}{@render bedOfLinks(8,0,0,6)}{@render bedOfBeans(0,portion)}{@render bedOfLinks(8,0,6,selected)}
  {@render steam(-20,-20,p)}
</g>
<g transform="translate({bowlX} {bowlY}) scale(1.09 1.06)">
  {@render bowl()}
  {#if empty>0}<g transform="translate({-5*(1-empty)} {3*(1-empty)}) scale({Math.sqrt(empty)})">
    <ellipse rx="63" ry="13.6" fill={cookedSauce} stroke="none"/>
    <path d="M-48 -3q8 -3 14 -3m43 16 11 -1m18 -14 6 1" stroke="#d97b53" fill="none" stroke-width="1.7"/>
  </g>{/if}
</g>
{#if t<1}
  {@const rad=angle*Math.PI/180}
  {@render stream(lx+xAt(13,-1,rad),ly+yAt(13,-1,rad),bowlX-1,bowlY,cookedSauce,5.8,ease(t,.677,.73)-ease(t,.835,.89))}
  <g transform="translate({lx} {ly}) rotate({angle}) scale(1.10) translate(11 1)" opacity={1-retreat}>
    <KitchenLadle full={catchBeans*(1-empty)} liquid={cookedSauce}/>
  </g>
{/if}
{#each beans as b (b.i)}
  {#if b.i<portion}
    {@const at=.695+.085*b.i/(portion-1)}
    {@const slip=ease(t,at-.039,at)}
    {@const fall=part(t,at,at+.096)}
    {@const rad=angle*Math.PI/180}
    {@const dx=mix(b.x*16,13,slip)}
    {@const dy=b.y*7*(1-slip)}
    {@const cx=mix(potX+74*b.x*small,lx+xAt(dx,dy,rad),catchBeans)}
    {@const cy=mix(potY+15.7*b.y*small,ly+yAt(dx,dy,rad),catchBeans)}
    <g transform="translate({mix(cx,bowlX+91*b.x,fall)} {mix(cy,bowlY+16*b.y,fall*fall)}) rotate({b.angle+angle*(1-fall)}) scale({mix(.69*small,.80,fall)} {mix(.61*small,.70,fall)})">{@render butterBean(b.i)}</g>
  {/if}
{/each}
<g transform="translate({sx} {sy}) rotate({mix(links[selected][2],-10,carry)}) scale({mix(small,1.43,carry)})">{@render link(1)}</g>
{#if s>0 && s<1}
  {@const grip=ease(s,.08,.18)-ease(s,.80,.87)}
  <g transform="translate({sx+2} {sy-2-26*(1-ease(s,0,.16))-32*ease(s,.82,1)}) scale(.75)" opacity={ease(s,0,.08)-ease(s,.90,1)}>{@render tongs(1-grip)}</g>
{/if}
{#if bread>0}<g transform="translate({mix(52,99,bread)} 152)" opacity={bread}>
  <g transform="scale(.72 .74)">{@render plate()}</g>
  <g transform="translate(0 -5) rotate(-13) scale(.93)">{@render crustyBread()}</g>
</g>{/if}
{#if empty>0}<g opacity={empty*.64}>{@render steam(bowlX+22,bowlY-16,p+.4)}</g>{/if}
