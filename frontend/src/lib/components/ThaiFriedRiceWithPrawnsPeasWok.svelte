<svelte:options namespace="svg" />
<script lang="ts">
  import { burner, wok, bowl } from './KitchenWok.svelte';
  import { tipped, transfer, type Lip } from './KungPoPrawnsFood.svelte';
  import { oilBottle, thermometer, steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { riceBase } from './ChickenFriedRiceFood.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { part, ease, mix, spoon } from './ZucchiniKitchen.svelte';
  import { rice, peas, prawns, aromatics, herbs, morsel, type Bite } from './ThaiFriedRiceWithPrawnsPeasFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  // Distinct pouring lips keep the rice and frozen peas in separate vessels.
  const left:Lip={x:111,y:63,r:30,s:1.04}, right:Lip={x:202,y:62,r:-30,s:.86};
  const vegLoad=$derived(step===3?part(p,.21,.56):1);
  const prawnLoad=$derived(step===4?part(p,.015,.43):1);
  const riceLoad=$derived(step===5?part(p,.015,.33):1);
  const peaLoad=$derived(step===5?part(p,.21,.48):1);
  const herbLoad=$derived(step===7?part(p,.015,.40):1);
  const stir=$derived(step===3?part(p,.50,.96):step===4?part(p,.39,.96):step===6?part(p,.57,.97):step===7?part(p,.36,.83):0);
  const swing=$derived(Math.sin(stir*4*Math.PI));
  const toss=$derived(step===5?part(p,.49,.79):0);
  const lift=$derived(Math.sin(toss*3*Math.PI)**2);
  const turning=$derived(Math.sin(toss*6*Math.PI));
  const depth=$derived(step<5?0:step===5?ease(riceLoad,.42,.90):1);
  const tone=$derived(step<6?.67:step===6?mix(.67,1.30,ease(p,.58,.88)):1.30);
  const heat=$derived(step===3?.82*ease(p,0,.09):step===7?.82-.58*ease(p,.77,.94):.82);
  const cook=$derived(step===4?.57*ease(p,.41,.92):step===5?.57+.43*ease(p,.45,.77):1);
  const brown=$derived(step===3?ease(p,.53,.90):1);
</script>

{#snippet feeder(t:number,c:Lip)}
  {@const leave=ease(t,.83,1)}
  {#if leave<1}<g transform="translate({-55*leave*Math.sign(c.r)} {-36*leave})" opacity={1-leave}><g transform={tipped(t,c)}>{@render bowl()}</g></g>{/if}
{/snippet}
{#snippet food(v:Bite,t:number,c:Lip)}
  {@const angle=swing*(.42+.04*(v.i%4))}
  {@const x=144+v.x*Math.cos(angle)-v.y*4.85*Math.sin(angle)-lift*(5+v.y*.25)}
  {@const y=120+v.y*Math.cos(angle)+v.x/4.85*Math.sin(angle)-depth*(v.kind==='rice'?4:6)-lift*(v.kind==='rice'?9:12+(v.i%4)*2)}
  {@const at=t<1?transfer(t,c,22*v.x/76,4.7*v.y/15-2,x,y,v.i):null}
  <g transform="translate({at?.x??x} {at?.y??y}) rotate({v.a+(at?.turn??0)+swing*17+turning*9}) scale({v.s})">{@render morsel(v.kind,v.i,v.kind==='prawn'?cook:brown,tone,step===5?1-ease(p,.49,.72):0)}</g>
{/snippet}
{#snippet sauce(t:number,x:number,color:string)}
  {@const tilt=ease(t,.10,.31)-ease(t,.69,.88)}
  {@const head=part(t,.28,.40)}
  {@const tail=part(t,.61,.74)}
  {@const load=1-ease(t,.28,.62)}
  {@const leave=ease(t,.78,1)}
  {#if t>=0 && t<1}
    <g opacity={1-leave}>
      {#if head>tail}<path d="M{x} 82 Q{x+3} 96 {x+3} 113" pathLength="1" stroke={color} fill="none" stroke-width="3.4" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
      <g transform="translate({x+29*leave} {82-18*leave}) rotate({-46*tilt}) scale(.89) translate(13 -4)">{@render spoon()}
        {#if load>0}<ellipse cx={-1-4*(1-load)} cy="-1.6" rx={11*Math.sqrt(load)} ry={4.5*Math.sqrt(load)} transform="rotate(-20)" stroke="none" fill={color}/>{/if}
      </g>
    </g>
  {/if}
{/snippet}

{@render burner(heat)}
<g transform="translate({lift*6} {-lift*8}) rotate({turning*6} 144 120)">
  <g transform="translate(144 120)">{@render wok(step===3?ease(p,.04,.16):1)}</g>
  {#if step===3 && p<.21}{@render oilBottle(p/.21*.31)}{/if}
  {#if step===3 && p>=.21 && vegLoad<1}{@render feeder(vegLoad,left)}{/if}
  {#if step===4 && prawnLoad<1}{@render feeder(prawnLoad,left)}{/if}
  {#if step===5}
    {#if riceLoad<1}{@render feeder(riceLoad,left)}{/if}
    {#if peaLoad<1}{@render feeder(peaLoad,right)}{/if}
  {/if}
  {#if step===7 && herbLoad<1}{@render feeder(herbLoad,right)}{/if}
  {#if step>=5}
    {#if depth>0}<g transform="translate({144-5*lift} {117-9*lift}) scale({Math.sqrt(depth)} {Math.sqrt(depth)})">{@render riceBase(tone)}</g>{/if}
    {#each rice as v (v.i)}{@render food(v,riceLoad,left)}{/each}
  {/if}
  {#if step!==3 || p>=.21}{#each aromatics as v (v.kind+v.i)}{@render food(v,vegLoad,left)}{/each}{/if}
  {#if step>=5}{#each peas as v (v.i)}{@render food(v,peaLoad,right)}{/each}{/if}
  {#if step>=4}{#each prawns as v (v.i)}{@render food(v,prawnLoad,left)}{/each}{/if}
  {#if step===6}
    {@const soy=part(p,.01,.30)}
    {@const fish=part(p,.29,.58)}
    {@const mixed=ease(p,.58,.85)}
    {#each [[soy,115,'#50342c'],[fish,176,'#b78345']] as pour,i (i)}
      {@const spread=ease(Number(pour[0]),.39,.71)}
      {#if spread>0&&mixed<1}<path d="M-12 0q1 -3 8 -2q5 -4 9 -1q8 -.4 8 3q-1 4 -11 3q-7 2 -14 -3Z" transform="translate({Number(pour[1])+3+8*swing} 113) scale({spread*(1+mixed*1.7)} {spread})" fill={String(pour[2])} stroke="none" opacity={.88*(1-mixed)}/>{/if}
    {/each}
    {#if p<.30}{@render sauce(soy,115,'#50342c')}{/if}
    {#if p>=.29 && p<.58}{@render sauce(fish,176,'#b78345')}{/if}
  {/if}
  {#if step===7}{#each herbs as v (v.i)}{@render food(v,herbLoad,right)}{/each}{/if}
  {#if stir>0 && stir<1}
    {@const into=ease(stir,0,.09)-ease(stir,.88,1)}
    <g opacity={into}><WoodenSpoon x={144+48*swing+19*(1-into)} y={117+8*Math.cos(stir*4*Math.PI)-42*(1-into)} angle={27+13*swing}/></g>
  {/if}
</g>
{#if (step===3 || step===4) && stir>0}<g opacity={ease(stir,0,.17)}>{@render timer(step===3?'2–3 min':'1 min',part(stir,.12,.95))}</g>{/if}
{#if step===5 && p>.64 || step>5}<g opacity={step===5?.8*ease(p,.64,.79):.63}>{@render steam(141,88,p)}</g>{/if}
{#if step===5 && p>.79}
  <!-- The probe enters the thick part of the near-right prawn after the wok comes to rest. -->
  <g transform="translate(-5 -14)">{@render thermometer(.68+.32*part(p,.79,.98),'63°C')}</g>
{/if}
