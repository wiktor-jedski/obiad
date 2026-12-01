<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { cover } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { salad, bite, herb, dillBits, type Bite } from './PotatoSaladOlivierSaladFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cx=163,cy=124;
  const grains=sites(16);
  const group: Record<Bite,number>={potato:0,carrot:0,egg:-.69,sausage:-.32,pickle:.08,pea:.46,onion:.78};
  const mixed=$derived(step===13?part(p,.59,.95):1);
  const fold=$derived(step===14?part(p,.52,.95):0);
  const add=$derived(part(p,.015,.60));
  const mayo=$derived(step===14?ease(p,.12,.33):step>14?1:0);
  const sample=$derived(step===15?ease(p,.17,.41):0);
  const into=$derived(step===16?ease(p,.15,.28):0);
  const closed=$derived(step===16?ease(p,.28,.35)-ease(p,.50,.57):0);
  const out=$derived(step===16?ease(p,.57,.70):0);
  const open=$derived(1-ease(p,0,.15)+ease(p,.665,.76));
  const bx=$derived(step===16?mix(mix(cx,218,into),82,out):cx);
  const by=$derived(step===16?mix(mix(cy,121,into),121,out):cy);
  const scale=$derived(step===16?mix(mix(1,.39,into),.73,out):1);
  const serve=$derived(step===16?ease(p,.77,.94):0);
  const slideOff=$derived(step===16?ease(p,.89,.965):0);
  const shotX=$derived(mix(bx,224,serve));
  const shotY=$derived(mix(by-9*scale,141,serve)-37*Math.sin(Math.PI*serve));
  const sampleX=$derived(cx+11-46*sample);
  const sampleY=$derived(cy-13-161*sample);
  const stir=$derived(step===13?mixed:fold);
  const salt=$derived(step===15?part(p,.43,.69):1);
  const pepper=$derived(step===15?part(p,.69,.97):1);
  const atX=(v:(typeof salad)[number])=>v.x*72;
  const atY=(v:(typeof salad)[number])=>v.y*17-11*(1-v.x*v.x);
  const tossed=(x:number,t:number)=>ease(t,.02+(69-x)/180,.21+(69-x)/180);
  const isSample=(i:number)=>i===0||i===2||i===5;
</script>

{#snippet mound(cream:number,amount:number)}
  <path d="M-71 2q-4 -5 5 -10q.5 -6 11 -7q7 -7 18 -5q13 -11 23 -6q13 -9 24 -3q13 -4 23 3q13 -3 20 5q12 -.5 15 8q9 1 7 11q-5 7 -24 9q-24 8 -55 5q-29 1 -53 -4q-12 -1 -14 -6Z" transform="scale({.91+.09*amount} {.67+.24*amount})" fill={cream>.5?'#eee0b9':'#e9cd96'} stroke="#b69b71" stroke-width="1.3"/>
{/snippet}
{#snippet spoonStroke(t:number)}
  {@const reach=ease(t,0,.07)-ease(t,.89,1)}
  {#if reach>0}
    <g opacity={Math.min(1,reach*3)}><WoodenSpoon x={cx+70-146*t+13*(1-reach)} y={cy-4-7*Math.sin(t*Math.PI)-42*(1-reach)} angle={27-35*t}/></g>
  {/if}
{/snippet}
{#snippet dressing()}
  {@const pour=part(p,.01,.37)}
  {@const tilt=ease(pour,.03,.24)-ease(pour,.78,1)}
  {@const head=part(pour,.23,.39)}
  {@const tail=part(pour,.66,.82)}
  {#if head>tail}
    <path d="M183 64q-10 14 -12 44" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke="#cabb98" stroke-width="10"/>
    <path d="M183 64q-10 14 -12 44" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke="#fff0cc" stroke-width="7.6"/>
  {/if}
  {#if pour<1}
    <g transform="translate(183 64) rotate({-85*tilt}) scale(.87) translate(27 25)" opacity={1-ease(pour,.86,1)}>{@render measuringCup(1-ease(pour,.23,.72),'#f4e5c1')}</g>
  {/if}
  {@const pinch=part(p,.32,.54)}
  {#if pinch>0 && pinch<1}
    {@const tip=ease(pinch,.17,.41)-ease(pinch,.70,.9)}
    <g transform="translate({155+20*(1-ease(pinch,0,.2))} {71-11*(1-ease(pinch,0,.2))}) rotate({-44*tip}) scale(.83)" opacity={ease(pinch,0,.11)-ease(pinch,.81,1)}>
      {@render spoon()}
      {#each herb as h (h.i)}{#if pinch<.27+.33*h.i/27}<g transform="translate({h.x*9} {h.y*4-1})">{@render dillBits(h.i)}</g>{/if}{/each}
    </g>
  {/if}
{/snippet}
{#snippet drizzleDill()}
  {@const pinch=step===14?part(p,.32,.54):1}
  {#each herb as h (h.i)}
    {@const start=.27+.33*h.i/27}
    {#if pinch>=start}
      {@const fall=part(pinch,start,start+.24)}
      {@const spread=step===14?ease(fold,.12,.94):1}
      <g transform="translate({mix(151+h.x*7,cx+mix(-14+h.x*16,70*h.x,spread),fall)} {mix(76+h.y*4,cy+mix(-15+h.y*5,16*h.y-12*(1-h.x*h.x),spread),fall*fall)})">{@render dillBits(h.i)}</g>
    {/if}
  {/each}
{/snippet}
{#snippet season(t:number, peppery:boolean)}
  {@const source=peppery?183:141}
  {#if t>0 && t<1}<g opacity={ease(t,0,.11)-ease(t,.86,1)}>{@render shaker(source,peppery,t)}</g>{/if}
  {#each grains as g (g.i)}
    {@const fall=part(t,.15+.58*g.i/15,.30+.58*g.i/15)}
    {#if fall>0}<circle cx={mix(source+4*Math.sin(g.i),source+g.x*28,fall)} cy={mix(64,cy-11+g.y*11,fall*fall)} r={peppery?1.05:1.28} stroke="none" fill={peppery?'#594a3d':'#fff9e6'}/>{/if}
  {/each}
{/snippet}
{#snippet scene()}
  {#if step===16}
    <clipPath id="{id}-fridge-body"><rect width="276" height="200"/></clipPath>
    <g transform="translate({158*(1-into+out)} 0)" opacity={into*(1-out)}><g clip-path="url(#{id}-fridge-body)">{@render fridge()}</g></g>
    <g transform="translate({224+126*(1-out)} 147) scale(.87)" opacity={out}>{@render plate()}</g>
  {/if}
  <g transform="translate({bx} {by}) scale({scale})">
    <g transform="scale(1.16 1.02)">{@render bowl()}</g>
    {@render mound(step===14?fold:step>=15?1:0,step===13?ease(add,.28,.8):1)}
  </g>
  {#if step===13 && add<1}<g transform={tipPose(add,143,69,53,86)}>{@render plate()}</g>{/if}
  {#if step===13 || step===14}{@render spoonStroke(stir)}{/if}
  {#if step===15 && p<.42}
    <g transform="translate({sampleX+22*(1-ease(p,0,.16))} {sampleY+6-39*(1-ease(p,0,.16))}) scale(.98)">{@render spoon()}</g>
  {/if}
  {#if step===16 && p>.715 && p<.995}
    {@const reach=ease(p,.715,.77)}
    {@const away=ease(p,.94,.995)}
    <g transform="translate({shotX+17*(1-reach)+31*away} {shotY+5-33*(1-reach)-44*away}) rotate({-29*slideOff}) scale(1.65 1.22)" opacity={reach*(1-away)}>{@render spoon()}</g>
  {/if}
  {#if step===16 && serve>0}
    <g transform="translate({shotX} {shotY-1}) scale({mix(.38,.51,slideOff)} {mix(.5,.71,slideOff)})" opacity={ease(serve,0,.13)}>{@render mound(1,1)}</g>
  {/if}
  {#each salad as v (v.i)}
    {@const x=atX(v)}
    {@const y=atY(v)}
    {@const root=v.kind==='potato' || v.kind==='carrot'}
    {@const turn=tossed(x,stir)}
    {@const reach=step===13?turn:1}
    {@const bump=step===13 || step===14?Math.sin(Math.PI*turn):0}
    {@const tx=bx+scale*mix(root?x:group[v.kind]*52+v.x*16,x,reach)+7*bump}
    {@const ty=by+scale*mix(root?y+3:v.y*8-9,y,reach)-10*bump}
    {@const small=v.kind==='onion'?.87:1}
    {@const coating=step===14?turn:step>14?1:0}
    {#if step===16 && v.i<23 && !isSample(v.i) && serve>0}
      <g transform="translate({shotX+mix(scale*x,x*.92,slideOff)} {shotY+mix(scale*(y+9),y*.84+6,slideOff)}) rotate({v.angle*.54}) scale({mix(scale,.95,slideOff)*small})">{@render bite(v.kind,v.i,1)}</g>
    {:else if step===15 && isSample(v.i) && p>=.17}
      <g transform="translate({sampleX+(x-11)*(1-.55*sample)} {sampleY+(y+13)*(1-.5*sample)}) rotate({v.angle*.54}) scale({small})">{@render bite(v.kind,v.i,1)}</g>
    {:else if !(step===16 && isSample(v.i))}
      <g transform={step===13 && !root && add<1?feedPose(add,143,69,53,group[v.kind]+v.x*.16,v.y*.82,v.i/69,tx,ty):`translate(${tx} ${ty})`}>
        <g transform="rotate({v.angle*.54+20*bump}) scale({scale*small})">{@render bite(v.kind,v.i,coating)}</g>
      </g>
    {/if}
  {/each}
  {#if step===14}
    {@const pool=mayo*(1-ease(fold,.27,.87))}
    {#if pool>0}<g transform="translate(170 110) scale({pool})">
      <path d="M-24 3q.5 -5 8 -7q2 -5 10 -3q8 -5 14 0q11 -.4 14 7q-2 7 -16 8q-17 4 -30 -5Z" fill="#fff1cd" stroke="#cdbb96" stroke-width="1.35"/>
      <path d="M-13 0q7 2 14 -1t11 1" fill="none" stroke="#dfcfaa" stroke-width="1.5"/>
    </g>{/if}
    {@render dressing()}{@render drizzleDill()}
  {:else if step===15}
    {@render drizzleDill()}{@render season(salt,false)}{@render season(pepper,true)}
  {:else if step===16}
    <g transform="translate({bx} {by}) scale({scale}) translate({-cx} {-cy})">{@render drizzleDill()}{@render season(1,false)}{@render season(1,true)}</g>
    {#if serve>0}<g transform="translate({shotX} {shotY}) scale({mix(.65,.87,slideOff)})">{#each herb.slice(0,8) as h (h.i)}<g transform="translate({h.x*52} {h.y*15-4})">{@render dillBits(h.i)}</g>{/each}</g>{/if}
    <g transform="translate({bx} {by}) scale({scale*.86} {scale*.61}) translate(-146 -120)">{@render cover(open,0)}</g>
    {#if into>0 && out<1}
      {@const span=mix(34,-116,closed)}
      {@const rise=12*(1-closed)}
      <g transform="translate({276+158*(1-into+out)} 60)" opacity={into*(1-out)}>
        <path d="M0 0l{span} {rise}v112l{-span} {-rise}Z" fill="#dbe6db"/>
        {#if span>0}
          <path d="M{span*.13} 7l{span*.72} {rise*.72}v94l{-span*.72} {-rise*.72}Z" fill="#b8cec1" stroke="#9db1a7" stroke-width="1.3"/>
          {#each [43,80] as y (y)}<path d="M{span*.13} {y}l{span*.72} {rise*.72}v7l{-span*.72} {-rise*.72}Z" fill="#e5eee0" stroke="#96afa3" stroke-width="1.2"/>{/each}
        {:else}
          <path d="M{span*.86} {12+rise*.86}l{-.18*span} {-.18*rise}" stroke="#778d8d" stroke-width="4"/>
        {/if}
      </g>
    {/if}
    <g opacity={ease(p,.34,.38)-ease(p,.50,.54)}>{@render clock(98,69,'≥1 h',part(p,.36,.50))}</g>
  {/if}
{/snippet}
{@render scene()}
