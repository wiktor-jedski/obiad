<svelte:options namespace="svg" />
<script lang="ts">
  import BalloonWhisk from './BalloonWhisk.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { bowl as pinchBowl } from './KitchenWok.svelte';
  import { masher } from './PorkChopsInMustardCreamSauceTools.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { yogurt } from './ShawarmaFood.svelte';
  import { lemonSqueeze } from './TarbesSaladFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { arch, dipBowl, fibers } from './BabaGhanoushFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const cx=156,cy=124,z=1.29;
  const grains=fibers.slice(0,14);
  const liquids=[{from:64,to:117,y:65,color:'#e4ce7c'}, {from:143,to:151,y:62,color:'#c69b65'}, {from:218,to:178,y:67,color:'#d8b640'}];
</script>

{#snippet base(mashed:number,whisked=0,cream=0,swirl=0)}
  <g transform="translate({cx} {cy}) scale({z} 1.16)">{@render dipBowl(mashed,whisked,cream,0,swirl)}</g>
{/snippet}

{#snippet mash()}
  {@const carry=ease(p,.02,.105)}
  {@const release=part(p,.105,.17)}
  {@const retreat=ease(p,.14,.21)}
  {@const salt=2*part(p,.19,.47)}
  {@const t=5*part(p,.48,.93)}
  {@const n=Math.min(4,Math.floor(t))}
  {@const f=t-n}
  {@const hit=ease(f,.06,.41)-ease(f,.59,.85)}
  {@const softened=(n+ease(f,.33,.62))/5}
  {@const at=[116,145,185,170,135]}
  {@render base(softened)}
  {#if retreat<1}<g transform="translate({mix(86,137,carry)-22*retreat} {mix(68,96,carry)-18*arch(carry)-25*retreat}) rotate({-29*ease(p,.095,.135)}) scale(.85)" opacity={1-retreat}>{@render spoon()}</g>{/if}
  {#if p>=.18 && p<.48}
    {@const f=salt-Math.min(1,Math.floor(salt))}
    <g transform="translate(181 {73-6*arch(ease(f,.78,1))}) rotate({-36*(ease(f,.06,.25)-ease(f,.7,.95))}) scale(.71)" opacity={ease(p,.18,.20)-ease(p,.455,.48)}>{@render spoon()}</g>
  {/if}
  <g opacity={1-softened}>
    <g transform="translate({mix(86,137,carry)+2*release} {mix(65,93,carry)-18*arch(carry)+29*release*release}) scale(1.05)">{@render garlicMash()}</g>
    {#each [0,1] as i (i)}
      {@const run=part(salt-i)}
      {#each grains as s (s.i)}
        {@const fall=part(run,.19+.016*s.i,.50+.016*s.i)}
        {#if salt>=i && run>0}<path d="m-1.6 -.4 1 -1.5 2 .3 .5 1.4 -1.7 1Z" transform="translate({mix(181+s.x*8,177+17*s.x,fall)} {mix(71+s.y*2,121+s.y*5,fall*fall)}) rotate({s.angle})" fill="#fff9e4" stroke="#bcae91" stroke-width=".6"/>{/if}
      {/each}
    {/each}
  </g>
  {#if p>.45 && p<.985}<g transform="translate({mix(at[n],at[Math.min(n+1,4)],ease(f,.74,1))} {cy-31+31*hit-24*ease(p,.93,.985)}) rotate({5-5*hit}) scale(1.00)" opacity={ease(p,.45,.48)-ease(p,.93,.985)}>{@render masher()}</g>{/if}
  <g opacity={ease(p,.42,.49)}>{@render clock(245,53,'5 min',part(p,.48,.93))}</g>
{/snippet}

{#snippet squeeze()}
  {@const t=2*part(p,.03,.95)}
  {@const n=Math.min(1,Math.floor(t))}
  {@const f=t-n}
  {@const press=part(f,.27,.91)}
  {@const close=ease(press,.12,.43)-ease(press,.57,.79)}
  {@const juice=.5*(ease(t,.57,.77)+ease(t,1.57,1.77))}
  <g transform="translate(65 126) scale(.71 .84)">{@render plate()}</g>
  <g transform="translate(187 144) scale(1.02 .88)">{@render bowl()}
    {#if juice>0}<ellipse rx={63*Math.sqrt(juice)} ry={13.4*Math.sqrt(juice)} fill="#e6d18b" stroke="#c6b67d" stroke-width="1"/><path d="M-30 4q10 2 17 1m20 3 12 -1.5" fill="none" stroke="#fff0c1" opacity={juice}/>{/if}
  </g>
  <!-- Hinged citrus press: the half is loaded into the cup before its handles meet. -->
  <g transform="translate(187 84)" stroke="#556e70" stroke-width="1.7">
    <path d="M-25 -1q1 23 22 24q20 1 27 -18l64 2q7 0 7 -5q0 -4 -6 -5l-67 -2Z" fill="#87a8a9"/><ellipse cy="-1" rx="25" ry="7" fill="#c6d9cd"/>
  </g>
  {#each [0,1] as i (i)}
    {@const run=part(t-i)}
    {@const lift=ease(run,.025,.27)}
    {@const x=mix(46+36*i,187,lift)}
    {@const y=mix(119,80,lift)-29*arch(lift)}
    {@render lemonSqueeze(part(run,.27,.91),x,y,144,.66+.18*lift)}
  {/each}
  <g transform="translate(187 84)" stroke="#526b6e" stroke-width="1.5">
    <path d="M-25 -1q9 9 25 8q18 1 25 -8q-5 18 -24 22q-19 -.5 -26 -22Z" fill="#94b7b6"/><path d="M-17 6q6 7 11 8" stroke="#e0eade" fill="none" stroke-width="2"/>
    <g transform="rotate({-30+29*close} -25 -3)"><path d="M-25 -6q13 -6 33 -4l79 -2q7 0 7 5q0 4 -6 4l-65 3q-3 9 -15 10q-15 1 -21 -7l-12 -1Z" fill="#b9cdc8"/><path d="M-11 -7q11 -2 23 -1m18 .1 50 -.6" fill="none" stroke="#eaf0e0" stroke-width="2.4"/></g><circle cx="-25" cy="-3" r="3" fill="#dbe1cf"/>
  </g>
{/snippet}

{#snippet whiskIn()}
  {@const dose=4*part(p,.015,.61)}
  {@const beat=part(p,.62,.94)}
  {@const blended=ease(beat,.12,.92)}
  {@const contact=ease(p,.59,.66)-ease(p,.92,.99)}
  {@const theta=5*Math.PI*beat}
  {@render base(1,blended,0,beat)}
  {#each liquids as l,i (l)}
    {@const t=part(dose-i)}
    {@const up=ease(t,0,.24)}
    {@const tilt=ease(t,.15,.35)-ease(t,.77,.94)}
    {@const leave=ease(t,.81,1)}
    {@const amount=ease(t,.38,.80)}
    {@const lipX=mix(l.from,l.to,up)}
    {@const lipY=mix(l.y,75,up)-14*arch(up)}
    {#if amount>0 && blended<1}<g transform="translate({l.to} {cy-1}) scale({Math.sqrt(amount)} {Math.sqrt(amount)})" opacity={1-blended}>
      <path d={i===1?'M-15 2q1 -5 9 -6q7 -2 10 1q8 -.4 14 2q1 4 -8 5q-11 3 -25 -2Z':'M-16 0q1 -4 13 -4q11 -1 18 2q5 3 -8 5q-16 1 -23 -3Z'} fill={l.color} stroke="none"/>
      <path d="M-9 -.5q7 -2 14 -.5" stroke={i===1?'#e4bf89':'#f3e19c'} stroke-width="1.6" fill="none"/>
    </g>{/if}
    {#if t<1}<g opacity={1-leave}>
      {@render jet(t,.30,.71,lipX,lipY,l.to,cy-1,l.color,i===1?6.6:4.2)}
      <g transform="translate({lipX+28*leave} {lipY-24*leave}) rotate({-57*tilt}) scale(.69)">
        {#if i===2}<g transform="translate(27 25)">{@render measuringCup((3/16)*(1-amount),l.color)}</g>
        {:else}<g transform="translate(30 0)">{@render pinchBowl(l.color,1-amount)}
          {#if i===1 && amount<1}<path d="M-16 0q4 -3 10 -.8q6 2 13 -.5" stroke="#e7c793" fill="none" stroke-width="1.4" opacity={1-amount}/>{/if}
        </g>{/if}
      </g>
    </g>{/if}
  {/each}
  {#each grains as s (s.i)}
    {@const run=part(dose-3)}
    {@const fall=part(run,.21+s.i*.022,.50+s.i*.022)}
    <circle cx={mix(264+s.x*4,190+s.x*14,ease(run,0,.2)*.94+fall*.06)} cy={mix(74+s.y,cy+4*s.y,fall*fall)} r={1.04+s.i%2*.25} fill="#b3583c" stroke="none" opacity={1-.83*blended}/>
  {/each}
  {#if dose<4}
    {@const run=part(dose-3)}
    <g transform="translate({mix(264,194,ease(run,0,.20))+23*ease(run,.80,1)} {75-22*ease(run,.80,1)}) rotate({-32*ease(run,.15,.35)}) scale(.52)" opacity={1-ease(run,.8,1)}>{@render spoon()}<ellipse rx={9*(1-ease(run,.23,.7))} ry={3*(1-ease(run,.23,.7))} fill="#bd5737" stroke="none"/></g>
  {/if}
  {#if contact>0}<g transform="translate({cx+34*Math.sin(theta)} {cy-1+7*Math.cos(theta)-33*(1-contact)}) rotate({20+10*Math.sin(theta)}) scale(1.03)" opacity={Math.min(1,3*contact)}><BalloonWhisk/></g>{/if}
{/snippet}

{#snippet addYogurt()}
  {@const t=2*part(p,.025,.54)}
  {@const n=Math.min(1,Math.floor(t))}
  {@const f=t-n}
  {@const carry=ease(f,.14,.56)}
  {@const back=n===0?ease(f,.76,1):0}
  {@const sx=mix(mix(68,139+n*28,carry),68,back)}
  {@const sy=mix(mix(77,105,carry),77,back)-24*arch(carry)-15*arch(back)}
  {@const stir=part(p,.56,.94)}
  {@const blended=ease(stir,.08,.91)}
  {@const theta=5*Math.PI*stir}
  {@const contact=ease(p,.53,.60)-ease(p,.93,.99)}
  {@render base(1,1,blended,stir)}
  {@const yogurtLeft=1-.5*(ease(t,0,.14)+ease(t,1,1.14))}
  <g transform="translate(65 77) scale(.50 .55)">{@render bowl()}{#if yogurtLeft>0}<g transform="scale({Math.sqrt(yogurtLeft)})">{@render yogurt(0)}</g>{/if}</g>
  {#each [0,1] as i (i)}
    {@const release=ease(t-i,.57,.75)}
    {#if release>0 && blended<1}<g transform="translate({139+i*28} {mix(104,cy,release*release)}) scale({.7+.3*release} {.9-.2*release})" opacity={1-blended}>
      <path d="M-12 1q2 -5 7 -6q1 -5 5 -6q-.6 5 5 6q7 .5 8 6q-8 7 -25 0Z" fill="#f7f2e3" stroke="#c7bfad" stroke-width="1"/>
      <path d="M-8 .2q2 -3 7 -3" fill="none" stroke="#ded5c5" stroke-width="1.5"/>
    </g>{/if}
  {/each}
  {#if p<.57}<g transform="translate({sx} {sy-7*(1-ease(f,0,.12))-25*ease(p,.535,.57)}) rotate({-24*ease(f,.47,.59)}) scale(.82)" opacity={1-ease(p,.535,.57)}>{@render spoon()}
    <g transform="scale({ease(f,0,.14)*(1-ease(f,.57,.66))})"><path d="M-12 1q3 -7 8 -6q3 -5 5 -5q0 3 4 5q7 0 8 5q-11 6 -25 1Z" fill="#f7f2e3" stroke="#c7bfad" stroke-width="1"/></g>
  </g>{/if}
  {#if contact>0}<g opacity={Math.min(1,3*contact)}><WoodenSpoon x={cx+36*Math.sin(theta)} y={cy+7*Math.cos(theta)-36*(1-contact)} angle={26+13*Math.cos(theta)}/></g>{/if}
{/snippet}

{#if step===9}{@render mash()}{:else if step===10}{@render squeeze()}{:else if step===11}{@render whiskIn()}{:else if step===12}{@render addYogurt()}{/if}
