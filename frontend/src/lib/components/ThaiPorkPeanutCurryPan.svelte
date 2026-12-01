<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, stream } from './CarbonaraFood.svelte';
  import { vessel, tin } from './SamlarKariKhmerRedCurryFood.svelte';
  import { oilBottle, cover, thermometer, steam } from './ChickenCouscousTools.svelte';
  import { plate } from './PierogiFood.svelte';
  import { paste, bubbles } from './OssobucoFood.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { swirl } from './LaksaKingPrawnNoodlesFood.svelte';
  import { pour, seasoning } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { medallion, cob, green, herbs, pork, cobs, curry } from './ThaiPorkPeanutCurryFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const crystals=sites(15);
  const transfer=$derived(step===11?part(p,.225,.56):part(p,.018,.50));
  const cornPlate=$derived(step===11?ease(p,.17,.225):1);
  const stir=$derived(step===6?part(p,.40,.93):step===7?part(p,.47,.93):step===8?part(p,.50,.93):step===9?part(p,.74,.98):step===10?part(p,.395,.55):step===12?part(p,.38,.62):step===15?part(p,.18,.88):0);
  const moving=$derived(Math.sin(Math.PI*stir)*Math.sin(4*Math.PI*stir));
  const browned=$derived(step===7?ease(p,.48,.95):Number(step>7));
  const blended=$derived(step===8?ease(stir,0,.94):Number(step>8));
  const milk=$derived(step===9?ease(p,.29,.46):Number(step>9));
  const thick=$derived(step===11?ease(p,.57,.97):Number(step>11));
  const sauce=$derived(`rgb(${mix(169,220,milk)-13*thick} ${mix(80,147,milk)-17*thick} ${mix(45,99,milk)-17*thick})`);
  const heat=$derived(step===5?ease(p,.2,.65)*.65:step===10?.43:step===11?.43+.57*ease(p,.45,.65):step===15?.8*ease(p,.035,.23):.67);
  const boiling=$derived(step===10?.33:step===11?.33+.65*ease(p,.46,.66):step===12?.68:step===15?.7*ease(p,.49,.93):0);
  const scaleY=$derived(1-.24*milk+.10*thick);
</script>

{#snippet ingredientPlate()}
  {#if transfer<1}<g transform={tipPose(Math.min(transfer,.81),128,63,46,67)} opacity={cornPlate*(1-ease(transfer,.81,1))}>{@render plate()}</g>{/if}
{/snippet}
{#snippet potContents()}
  {@const oil=step===5?ease(p,.133,.45):1}
  {#if oil>0}
    <g transform="translate(158 110) scale({Math.sqrt(oil)})">
      <path d="M-66 3 C-69 -1 -48 -7 -28 -7 Q-9 -6 9 -10 Q37 -14 57 -7 C64 -4 49 -2 65 0 Q74 6 39 9 Q17 12 -5 8 C-23 5 -51 11 -66 3Z" fill="#d0af63" fill-opacity=".72" stroke="#b09a66" stroke-width="1"/>
      <path d="M-56 2 q7 -4 21 -5 M20 6 q16 1 27 -3" stroke="#f3d996" fill="none" stroke-width="1.7"/>
    </g>
  {/if}
  {#if blended>0}<ellipse cx="160" cy="111" rx={77+2*milk-1.6*thick} ry={17.9+1.6*milk-1.1*thick} fill={sauce} opacity={blended} stroke="none"/>{/if}
  {#if step===6 || step===7 || step===11}{@render ingredientPlate()}{/if}
  {#if step>=6}
    {#each herbs as s (s.i)}
      {@const x=160+73*s.x+5*Math.sin(s.i)*moving}
      {@const y=111+16*s.y+1.8*Math.cos(s.i)*moving}
      <g transform="{step===6?feedPose(transfer,128,63,46,s.x,s.y,s.i/(herbs.length-1),x,y):`translate(${x} ${y})`} rotate({s.angle+12*moving}) scale({.94-.22*milk})" opacity={1-.27*milk}>{@render green(s.i,step===6?ease(p,.47,.91):1)}</g>
    {/each}
  {/if}
  {#if step>=7}
    {#each pork as m,i (m)}
      {@const x=160+m[0]+5*moving*Math.cos(i)}
      {@const y=111+m[1]+2*moving*Math.sin(i)}
      <g transform="{step===7?feedPose(transfer,128,63,46,m[0]/64,m[1]/13,i/(pork.length-1),x,y):`translate(${x} ${y})`} rotate({m[2]+9*moving}) scale(.89 {.86*scaleY})">{@render medallion(i,browned,blended)}</g>
    {/each}
  {/if}
  {#if step>=11}
    {#each cobs as c,i (c)}
      {@const x=160+c[0]+4*moving*Math.cos(i)}
      {@const y=111+c[1]+2*moving*Math.sin(i)}
      <g transform="{step===11?feedPose(transfer,128,63,46,c[0]/64,c[1]/13,i/(cobs.length-1),x,y):`translate(${x} ${y})`} rotate({c[2]+11*moving}) scale(.84 .8)" opacity={cornPlate}>{@render cob(i,thick)}</g>
    {/each}
  {/if}
{/snippet}
{#snippet stirSpoon()}
  {#if stir>0 && stir<1}
    {@const reach=ease(stir,0,.13)-ease(stir,.85,1)}
    {@const orbit=ease(stir,.10,.9)*Math.PI*4}
    <g opacity={Math.min(1,reach*3)}><WoodenSpoon x={162+48*Math.sin(orbit)} y={111+7*Math.cos(orbit)-32*(1-reach)} angle={26+19*Math.cos(orbit)}/></g>
  {/if}
{/snippet}
{#snippet dollop(red:boolean)}
  {#if red}<g transform="scale(.72 .68)">{@render paste()}</g><path d="m-5 -3 2 -1 m6 4 2 -1" stroke="#e88743" stroke-width="1.4"/>
  {:else}<path d="M-14 3 Q-17 -2 -10 -4 Q-4 -6 -3 -12 Q0 -10 3 -8 Q11 -8 13 -4 Q18 2 10 5 Q-2 9 -14 3Z" fill="#c48948" stroke="#916138" stroke-width="1.25"/><path d="M-9 .7 q4 -4 10 -4 q6 -.5 7 -2 M-4 3 q6 1 11 -2" fill="none" stroke="#edc187" stroke-width="1.5"/>{/if}
{/snippet}
{#snippet pastes()}
  {#each [true,false] as red,i (red)}
    {@const f=part(p,i*.24,.29+i*.24)}
    {@const x=red?131:183}
    {@const drop=ease(f,.31,.64)}
    {@const exit=ease(f,.66,.99)}
    {#if f<1}<g transform="translate({x+(red?-28:28)*exit} {64-19*exit}) scale({red?-1:1} 1) rotate({-41*ease(f,.12,.42)})" opacity={1-exit}>{@render spoon()}</g>{/if}
    {#if blended<1}<g transform="translate({x+(red?5:-5)*drop+13*moving} {mix(62,110,drop*drop)}) rotate({-15*drop}) scale({1+.52*blended} {1-.5*blended})" opacity={1-blended}>{@render dollop(red)}</g>{/if}
  {/each}
  {@render swirl(stir,'#e1a15e',.70*Math.sin(stir*Math.PI),160,111)}
{/snippet}
{#snippet liquids()}
  {@const dose=part(p,.01,.23)}
  {@const pourSoy=ease(dose,.19,.73)}
  {#if dose<1}
    {#each [126,172] as x,i (x)}
      <g transform="translate({x+(i?18:-18)*ease(dose,.74,1)} {62-14*ease(dose,.74,1)}) scale({i?1:-1} 1) rotate({-34*ease(dose,.11,.44)})" opacity={1-ease(dose,.75,1)}>
        {@render spoon()}
        {#if i}<ellipse cy="-1" rx={11*(1-pourSoy)} ry={4.5*(1-pourSoy)} fill="#573528" stroke="none"/>{/if}
      </g>
    {/each}
    {@render stream('M166 64 Q169 82 164 112',.19,.76,dose,'#613a2a',3.3)}
  {/if}
  {#each crystals as s (s.i)}
    {@const fall=part(dose,.1+s.i*.028,.38+s.i*.029)}
    <path d="m-2 -1 1.8 -1.5 2.4 1 .2 2.5 -3 1Z" transform="translate({mix(126+9*s.x,125+12*s.x,fall)} {mix(59+4*s.y,111+3*s.y,fall*fall)}) rotate({s.angle})" fill="#ad7741" stroke="#875c38" stroke-width=".65" opacity={1-milk}/>
  {/each}
  <ellipse cx="164" cy="112" rx={14*pourSoy} ry={3.7*pourSoy} fill="#603d2c" stroke="none" opacity={1-milk}/>
  {@const firstTip=ease(p,.23,.29)-ease(p,.43,.50)}
  {@const waterIn=ease(p,.51,.575)}
  {@const secondTip=ease(p,.59,.65)-ease(p,.74,.81)}
  {@const waterOut=ease(p,.65,.75)}
  {#if p>=.18 && p<.85}
    {@const show=ease(p,.18,.235)-ease(p,.77,.85)}
    {@render stream('M179 54 Q178 87 172 110',.28,.455,p,'#fff0d4',6.5)}
    {@render stream('M179 54 Q177 87 172 110',.64,.755,p,'#adcfd2',4.5)}
    <g transform="translate({179+24*(1-show)} {54-13*(1-show)}) rotate({-105*(firstTip+secondTip)}) translate(18 0)" opacity={show}>
      {@render tin('coconut',1-milk)}
      {#if p>=.48}
        {@const depth=13*(waterIn-waterOut)}
        <g opacity={ease(p,.48,.52)} stroke="none">
          <path d="M-17 8 Q0 13 17 8 V30 Q0 35 -17 30Z" fill="#e2ece9"/>
          {#if depth>0}<path d="M-17 {30-depth} Q0 {35-depth} 17 {30-depth} V30 Q0 35 -17 30Z" fill="#81b6c4"/>{/if}
          <path d="M-16 17.5 l8 1.5" stroke="#496a70" stroke-width="1.8"/>
          <text x="5" y="23" text-anchor="middle" fill="#36535c" font-family="system-ui,sans-serif" font-size="15" font-weight="700">½</text>
        </g>
      {/if}
    </g>
    {#if p>=.48 && p<.605}{@render pour(part(p,.48,.605),202,34,53,'#b7d8da',.53)}{/if}
  {/if}
  {@render swirl(stir,'#fae2b9',milk*(1-ease(stir,.13,.94))*.90,160,111)}
{/snippet}
{#snippet simmerLid()}
  {@const lift=step===10?1-ease(p,.025,.17)+ease(p,.32,.40)-ease(p,.55,.63):ease(p,.055,.20)}
  {@const ajar=step===10?ease(p,.67,.75):1}
  {#if lift<1}
    <g transform="translate({-12*lift} {-24*lift}) rotate({-24*ajar} 74 111)" opacity={1-lift}>
      <g transform="translate(160 111) scale(.9 .82) translate(-146 -120)">{@render cover(0,step===10?ease(p,.19,.32):1)}</g>
    </g>
  {/if}
{/snippet}
{#snippet limeAndTaste()}
  {#each [127,170] as x,i (x)}
    {@const f=part(p,.005+i*.16,.23+i*.16)}
    {@const squeeze=Math.sin(Math.PI*ease(f,.12,.77))}
    {#if f<1}<g transform="translate({x} {67-19*ease(f,.78,1)}) rotate({157-i*22}) scale({.76-.13*squeeze} {.70+.04*squeeze})" opacity={1-ease(f,.77,1)}>{@render limeHalf()}</g>{/if}
    {#each [-5,2,7] as dx,j (dx)}
      {@const d=part(f,.20+j*.1,.60+j*.1)}
      {#if d>0 && d<1}<path d="M0 -3 q-3 5 .2 5 q3 0 -.2 -5Z" fill="#d5df90" stroke="#9aa45e" stroke-width=".7" transform="translate({x+dx} {mix(74,111,d*d)})"/>{/if}
    {/each}
    <ellipse cx={x} cy="110" rx={10*ease(f,.60,.82)} ry={2.8*ease(f,.60,.82)} fill="#e8cb81" stroke="none" opacity={.8*(1-ease(stir,.18,.9))}/>
  {/each}
  {#if p>.58 && p<.83}
    {@const f=part(p,.58,.83)}
    {@const dip=ease(f,.03,.24)}
    {@const lift=ease(f,.30,.80)}
    <g transform="translate({186+46*lift} {111-32*(1-dip)-60*lift}) scale(.80)" opacity={ease(f,0,.12)-ease(f,.81,1)}>{@render spoon()}<ellipse rx={10*ease(f,.24,.35)} ry={3.5*ease(f,.24,.35)} fill={curry} stroke="none"/></g>
  {/if}
  {#if p>.81 && p<.99}
    {@const q=part(p,.81,.99)}
    <g opacity={ease(q,0,.11)-ease(q,.79,1)}>{@render shaker(171,false,q)}</g>
    {#each crystals as s (s.i)}
      {@const fall=part(q,.1+s.i*.03,.52+s.i*.03)}
      {#if fall>0 && fall<1}<g transform="translate({171+s.x*(6+13*fall)} {mix(64,111,fall*fall)}) scale(.72)">{@render seasoning('salt',s.i)}</g>{/if}
    {/each}
  {/if}
{/snippet}

{@render burner(160,183,heat)}
<g transform="translate(160 111)">{@render vessel('#928072')}</g>
{@render potContents()}
{#if boiling>0}{@render bubbles(p,160,111,70,14,boiling)}{/if}
{#if step===5}
  <g transform="translate(-1 -10)">{@render oilBottle(.32*part(p,0,.73))}</g>
  <g fill="none" stroke="#f8e6a3" opacity={ease(p,.55,.90)}><path d="M110 112 q9 -4 18 -3 t18 -2 M174 115 q12 1 25 -3" stroke-width="1.7"/></g>
{:else if step===8}{@render pastes()}
{:else if step===9}{@render liquids()}
{:else if step===12}{@render limeAndTaste()}{/if}
{@render stirSpoon()}
{#if step===10 || step===11}{@render simmerLid()}{/if}
{#if (step===10 && p>.715) || (step===11 && p<.12)}
  {@const withdraw=step===11?ease(p,0,.12):0}
  <g transform="translate({17+13*withdraw} {-16-16*withdraw})" opacity={1-withdraw}>{@render thermometer(step===10?.68+.32*part(p,.715,.89):1,'63°C')}</g>
{/if}
{#if step===15}
  {#each [114,160,202] as x,i (x)}<g opacity={ease(p,.43+i*.065,.80+i*.052)}>{@render steam(x,100-(i%2)*8,p+i*.13)}</g>{/each}
{/if}
{#if [6,7,8,10,11].includes(step)}{@render clock(step===6 || step===7 || step===11?277:43,38,step===6?'1 min':step===7?'5 min':step===8?'30 s':step===10?'15 min':'3 min',ease(p,step===10?.18:.47,step===10?.86:.95))}{/if}
