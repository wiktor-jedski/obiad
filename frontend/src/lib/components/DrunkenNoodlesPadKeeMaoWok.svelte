<svelte:options namespace="svg" />
<script lang="ts">
  import { burner, wok, bowl } from './KitchenWok.svelte';
  import { plate } from './PierogiFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { sieve, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { timer } from './PadThai.svelte';
  import { thermometer, steam } from './ChickenCouscousTools.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { sauce } from './BeefAndBroccoliStirFryFood.svelte';
  import { broccoliDefs, food, bite, type Kind } from './DrunkenNoodlesPadKeeMaoFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const stage:Record<Kind,number>={aromatic:8,steak:9,broccoli:10,noodles:11,basil:12};
  const load=$derived(part(p,.012,step===11?.30:step===12?.35:.40));
  const stir=$derived(step===11?0:part(p,step===12?.34:.38,step===12?.79:.935));
  const toss=$derived(step===11?part(p,.51,.813):0);
  const pour=$derived(step===11?part(p,.275,.535):step>11?1:0);
  const pooled=$derived(ease(pour,.25,.82)*(1-ease(toss,.15,.94)));
  const sauceIn=$derived(ease(pour,.24,.84));
  const air=$derived(Math.pow(Math.sin(toss*2*Math.PI),2));
  const swing=$derived(Math.sin(toss*4*Math.PI));
  const fold=$derived(stir*Math.PI*4);
  const stageEnd=$derived(step===8?'20 s':step===11?'1–2 min':'1 min');
  const panX=$derived(144+8*swing);
  const panY=$derived(121-9*air);
  const brothX=197, brothY=66;
  const refX=125, refY=63, rim=43;
  const wilt=$derived(step===12?ease(stir,.11,.84):step>12?1:0);
  const doneness=$derived(step===9?.82*ease(stir,.12,.90):step===10?.82+.07*ease(stir,.12,.88):step===11?.89+.11*ease(toss,.2,.96):step>=12?1:0);
  const aromatics=$derived(step===8?ease(stir,.09,.9):1);
  function gloss(x:number){return step>11?1:step!==11?0:sauceIn*(.04+.56*Math.max(0,1-Math.abs(x-18)/64))*(1-ease(toss,.05,.92))+ease(toss,.05,.92);}

  // Serving re-frames the same wok, pivots it around the near lip, and slides
  // the food down its cooking surface before each piece leaves the rim.
  const move=$derived(ease(p,.018,.235));
  const tip=$derived(31*ease(p,.21,.37));
  const rad=$derived(tip*Math.PI/180);
  const panSize=$derived(mix(1,.63,move));
  const leave=$derived(ease(p,.62,.75));
  const lipX=$derived(mix(238,153,move)-235*leave);
  const lipY=$derived(mix(121,92,move)-50*leave);
  const plateX=$derived(mix(260,166,move));
  const plateY=$derived(mix(62,138,move));
  function servingPose(s:(typeof food)[number]){
    const begin=.365+.131*s.order;
    const slide=ease(p,begin-.093,begin), fall=part(p,begin,begin+.118);
    const x=(s.x-94)*(1-slide)*panSize, y=s.y*(1-slide)*panSize;
    const sx=lipX+x*Math.cos(rad)-y*Math.sin(rad), sy=lipY+x*Math.sin(rad)+y*Math.cos(rad);
    const destX=plateX+s.x*1.11, destY=plateY+s.y*1.15;
    return `translate(${mix(sx,destX,fall)} ${mix(sy,destY,fall*fall)}) rotate(${s.angle+(1-fall)*tip}) scale(${s.size*mix(panSize,1.10,fall)})`;
  }
</script>

{@render broccoliDefs(id)}
{#if step===13}
  {#if move<1}<g transform="translate({-88*move} 0)" opacity={1-move}>{@render burner(0)}</g>{/if}
  <g transform="translate({plateX} {plateY}) scale({mix(.78,1.66,move)} {mix(.70,1.53,move)})">{@render plate()}</g>
  {#if leave<1}<g transform="translate({lipX} {lipY}) rotate({tip}) scale({panSize}) translate(-94 0)" opacity={1-leave}>{@render wok(.35)}</g>{/if}
  {#each food as s (`${s.kind}${s.i}`)}
    <g transform={servingPose(s)}>{@render bite(id,s.kind,s.i,1,1,1)}</g>
  {/each}
  <g opacity={.55*ease(p,.51,.67)*(1-.68*ease(p,.74,.98))}>{@render steam(170,112,p)}</g>
  {#if p>=.64}<g opacity={ease(p,.64,.71)}>{@render timer('3 min',part(p,.71,.985))}</g>{/if}
{:else}
  {@render burner(step===12?1-ease(p,.80,.93):1)}
  <g transform="translate({panX} {panY}) rotate({8*swing})">
    {@render wok(1-.65*(step===11?ease(toss,.13,.92):step>11?1:0))}
    {#if step===11 && pooled>0}<g transform="translate(18 0) scale({Math.sqrt(pooled)})"><ellipse rx="47" ry="8.5" fill={sauce} stroke="#63452c" stroke-width="1"/></g>{/if}
  </g>
  {#if load<1}
    <g transform={tipPose(load,refX,refY,rim,step===11?60:67)} opacity={1-ease(load,.81,1)}>
      {#if step===11}{@render sieve()}{:else}{@render plate()}{/if}
    </g>
  {/if}
  {#each food as s (`${s.kind}${s.i}`)}
    {#if step>=stage[s.kind]}
      {@const t=stage[s.kind]===step?load:1}
      {@const landed=ease(t,.24+.36*s.order,.43+.36*s.order)}
      {@const angle=fold+.22*Math.sin(fold)*Math.sin(s.i+1)}
      {@const rx=s.x*Math.cos(angle)-s.y*4.12*Math.sin(angle)}
      {@const ry=s.y*Math.cos(angle)+s.x/4.12*Math.sin(angle)}
      {@const sx=rx+air*(7+s.order*5)}
      {@const sy=ry-air*(21+9*s.order)}
      {@const r=8*swing*Math.PI/180}
      {@const x=panX+sx*Math.cos(r)-sy*Math.sin(r)}
      {@const y=panY+sx*Math.sin(r)+sy*Math.cos(r)}
      {@const spin=13*Math.sin(angle)+12*swing}
      <g transform="{feedPose(t,refX,refY,rim,s.x/75,s.y/16,s.order,x,y)} rotate({s.angle+spin}) scale({s.size*mix(.51,1,landed)})">
        {@render bite(id,s.kind,s.i,s.kind==='aromatic'?aromatics:doneness,gloss(s.x),s.kind==='basil'?wilt:step===10?ease(stir,.14,.95):step>10?1:0)}
      </g>
    {/if}
  {/each}
  {#if step===11 && p>=.275 && pour<1}
    {@const tilt=ease(pour,.02,.23)-ease(pour,.81,.99)}
    {@const empty=ease(pour,.22,.79)}
    {@const out=ease(pour,.82,1)}
    <g transform="translate({brothX+48*out} {brothY-21*out}) rotate({-37*tilt}) translate(37 0) scale(1.23)" opacity={1-out}>{@render bowl(sauce,1-empty)}</g>
    {@render jet(pour,.17,.77,brothX,brothY,163,120,sauce,5.3)}
    {#if empty>0}<g transform="translate(163 120) scale({empty} {empty})" fill="none" stroke="#9f6135" stroke-width="2.4"><path d="M-13 1 q6 -5 12 -1 t12 -.8 M-4 3 q6 -2 14 -.9"/></g>{/if}
  {/if}
  {#if stir>0 && stir<1}
    {@const down=ease(stir,0,.085)-ease(stir,.915,1)}
    {@const a=4*Math.PI*part(stir,.085,.915)}
    <g transform="translate({144+44*Math.cos(a)+14*(1-down)} {119+9*Math.sin(a)-32*(1-down)}) rotate({-4+15*Math.sin(a)}) scale(.78)" opacity={down}>{@render spatula()}</g>
  {/if}
  {#if step<11}
    {@render bubbles(p,144,122,66,13,step===8?.60*ease(load,.31,.74):.52)}
  {/if}
  {#if step>=9}<g opacity={step===11?.70:.4}>{@render steam(panX-7,panY-25-air*14,p)}</g>{/if}
  {#if step===11}
    <g transform="translate(1 -2)">{@render thermometer(.68+.32*part(p,.821,.985),'63°C')}</g>
  {/if}
  {#if step<=11 && p>(step===11?.51:.38)}
    {@const start=step===11?.51:.38}
    <g opacity={ease(p,start,start+.045)}>{@render timer(stageEnd,part(p,start,step===11?.818:.936))}</g>
  {/if}
{/if}
