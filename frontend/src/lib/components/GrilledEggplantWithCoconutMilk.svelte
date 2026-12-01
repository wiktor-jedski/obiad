<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './GrilledEggplantWithCoconutMilkPrep.svelte';
  import Dressing from './GrilledEggplantWithCoconutMilkDressing.svelte';
  import ScallionSlices from './PotatoSaladPrep.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { bowl as pinchBowl } from './KitchenWok.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { platter } from './GrilledCornWithGarlicMayoGratedCheeseFood.svelte';
  import { ring } from './PotatoSaladFood.svelte';
  import { jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { bites, greens, cream, definitions, piece, dressing, flake } from './GrilledEggplantWithCoconutMilkFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const tau=Math.PI*2;
  const arc=(t:number)=>Math.sin(Math.PI*t);
  const garnish=greens.map(g=>({...g,at:.13+.57*(g.x+1)/2+.049*(1+g.y),gx:g.x*77,gy:g.y*24-1.6}));
  const plateY=129;
  const nudge=(n:number)=>n===2?-13:0;
  // The spoon visits the outer and inner food in turn. Each bite and ring moves
  // as the spoon passes its angle, rather than revolving the whole plate at once.
  function fold(x:number,y:number,t:number){
    const r=Math.hypot(x,y*3);
    const turn=(Math.atan2(y*3,x)/tau+1)%1;
    const pass=turn+(r<52?.89:0);
    const amount=ease(t*2.15,pass-.035,pass+.19);
    const a=amount*(r<52?.51:.36);
    return {x:x*Math.cos(a)-3*y*Math.sin(a),y:(x*Math.sin(a)+3*y*Math.cos(a))/3,a:amount*14};
  }
</script>

{#snippet arrange()}
  {@const stage=ease(p,.018,.23)}
  {@const leave=ease(p,.69,.83)}
  {@const zoom=ease(p,.79,.96)}
  {@const bx=mix(160,139,stage)-190*leave}
  {@const by=mix(121,69,stage)-68*leave}
  {@const size=mix(1,.74,stage)}
  {@const px=mix(454,mix(170,160,zoom),stage)}
  {@const py=mix(139,plateY,zoom)}
  {@const ps=mix(.88,1,zoom)}
  {@const swipe=3*part(p,.235,.71)}
  {@const row=Math.min(2,Math.floor(swipe))}
  {@const beat=swipe-row}
  <g transform="translate({px} {py}) scale({ps})">{@render platter()}</g>
  <g transform="translate({bx} {by}) scale({size}) translate(-160 -121)" opacity={1-leave}>{@render board()}</g>
  {#each bites as b (b.n)}
    {@const r=2-Math.floor(b.i/2)}
    {@const at=.06+.35*(b.bx-48)/226}
    {@const slip=ease(swipe-r,at,at+.45)}
    {@const toX=px+ps*(b.x+nudge(b.n)*(1-ease(p,.805,.925)))}
    {@const toY=py+ps*(b.y+Math.abs(nudge(b.n))*.33*(1-ease(p,.805,.925)))}
    <g transform="translate({mix(bx+(b.bx-160)*size,toX,slip)} {mix(by+(b.by-121)*size,toY,slip*slip)-3*arc(slip)}) rotate({b.a*slip}) scale({mix(.77*size,.68*ps,slip)} {mix(.59*size,.46*ps,slip)})">{@render piece(id,b.k,b.h)}</g>
  {/each}
  {#if p>.205 && p<.73}
    <g transform="translate({mix(52,227,ease(beat,.035,.59))-5} {by+(29-row*29)*size-10+16*ease(beat,.04,.62)-17*ease(beat,.69,.89)}) rotate(13) scale(.71)" opacity={ease(p,.205,.235)-ease(p,.69,.73)}>{@render spatula()}</g>
  {/if}
  {#if p>.77 && p<.98}
    {@const b=bites[2]}
    {@const grip=ease(p,.776,.806)-ease(p,.924,.97)}
    <g transform="translate({px+ps*(b.x+nudge(b.n)*(1-ease(p,.805,.925)))} {py+ps*(b.y+Math.abs(nudge(b.n))*.33*(1-ease(p,.805,.925)))-23*(1-grip)}) scale(.66)" opacity={grip}>{@render tongs(1-grip)}</g>
  {/if}
{/snippet}

{#snippet dish(dose:number,folded=0)}
  {@const wet=ease(dose,0,.97)}
  <g transform="translate(160 {plateY})">
    {@render platter()}
    {#if wet>0}
      <g clip-path="url(#{id}-well)">
        <ellipse cx={mix(-70,0,wet)} rx={100*Math.sqrt(wet)} ry={34*Math.sqrt(wet)} fill={cream} stroke="#d7c9a9" stroke-width="1.1"/>
        {#each greens as g (g.i)}
          {#if dose>(g.x+1)*.43+.03}<g transform="translate({g.x*96} {g.y*29}) rotate({g.angle}) scale(.65)">{@render flake(g.i)}</g>{/if}
        {/each}
      </g>
    {/if}
    {#each bites as b (b.n)}
      {@const pos=fold(b.x,b.y,folded)}
      {@const at=Math.max(0,(b.x+82)/200)}
      {@const coat=ease(dose,at,at+.13)}
      <g transform="translate({pos.x} {pos.y}) rotate({b.a+pos.a}) scale(.68 .46)">{@render piece(id,b.k,b.h,1,Math.min(1,coat*(.68+.32*folded)))}</g>
    {/each}
  </g>
{/snippet}

{#snippet pour()}
  {@const tilt=ease(p,.055,.22)-ease(p,.79,.93)}
  {@const sweep=ease(p,.26,.74)}
  {@const drain=part(p,.20,.79)}
  {@const amount=part(p,.25,.83)}
  {@const lipX=90+140*sweep}
  {@const lipY=76+3*Math.sin(sweep*Math.PI)}
  {@const away=ease(p,.84,.99)}
  {@render dish(amount)}
  {@render jet(p,.184,.753,lipX,lipY,lipX+1,plateY+1.4*Math.sin(sweep*tau),cream,5.6)}
  {#if away<1}<g transform="translate({lipX+36*away} {lipY-49*away}) rotate({-56*tilt}) scale(.61) translate(68 0)" opacity={1-away}>
    {@render bowl()}{@render dressing(1-ease(drain),1)}
  </g>{/if}
{/snippet}

{#snippet scatter()}
  {@const tilt=ease(p,.055,.15)-ease(p,.81,.94)}
  {@const lip=(q:number)=>76+168*part(q,.13,.76)}
  {@const away=ease(p,.83,.98)}
  {@render dish(1)}
  {#each garnish as g (g.i)}
    {@const fall=part(p,g.at,g.at+.14)}
    {#if fall>0}<g transform="translate({mix(lip(g.at),160+g.gx,fall)} {mix(65,plateY+g.gy,fall*fall)}) rotate({g.angle+94*(1-fall)}) scale({.84+.16*fall})">{@render ring(g.i)}</g>{/if}
  {/each}
  {#if away<1}<g transform="translate({lip(p)+22*away} {65-42*away}) rotate({-58*tilt}) translate(29 0)" opacity={1-away}>
    {@render pinchBowl()}
    {#each garnish as g (g.i)}{#if p<=g.at}<g transform="translate({g.x*22} {g.y*4-1}) rotate({g.angle}) scale(.60)">{@render ring(g.i)}</g>{/if}{/each}
  </g>{/if}
{/snippet}

{#snippet serve()}
  {@const stir=ease(p,.12,.87)}
  {@const lower=ease(p,.01,.14)-ease(p,.85,.98)}
  {@const theta=2.15*tau*stir}
  {@const radius=mix(77,42,ease(stir,.42,.51))}
  {@render dish(1,stir)}
  {#each garnish as g (g.i)}
    {@const pos=fold(g.gx,g.gy,stir)}
    <g transform="translate({160+pos.x} {plateY+pos.y}) rotate({g.angle+pos.a})">{@render ring(g.i)}</g>
  {/each}
  {#if lower>0}<g opacity={Math.min(1,1.9*lower)}><WoodenSpoon x={160+radius*Math.cos(theta)+12*(1-lower)} y={plateY+radius*Math.sin(theta)/3-53*(1-lower)} angle={26+13*Math.cos(theta)}/></g>{/if}
{/snippet}

<g stroke="#4a4033" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step===10}<ScallionSlices step={4} progress={p}/>
  {:else if step===7 || step===8}<Dressing {step} progress={p}/>
  {:else}
    {@render definitions(id)}
    <defs><clipPath id="{id}-well"><ellipse rx="96" ry="32"/></clipPath></defs>
    {#if step>=1 && step<=5}<Prep {step} progress={p} {id}/>
    {:else if step===6}{@render arrange()}{:else if step===9}{@render pour()}{:else if step===11}{@render scatter()}{:else if step===12}{@render serve()}{/if}
  {/if}
</g>
