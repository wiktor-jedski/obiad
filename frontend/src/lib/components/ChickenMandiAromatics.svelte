<svelte:options namespace="svg" />
<script module lang="ts">
  import { burner } from './CarbonaraFood.svelte';
  import { steam, oilBottle } from './ChickenCouscousTools.svelte';
  import { pot, bay } from './OssobucoFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { cutPiece } from './SpaghettiAllaPuttanescaFood.svelte';
  import { morsel } from './CurryRiceWithChickenFood.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { mix, part, ease } from './ZucchiniKitchen.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { minutes } from './ChickenMandiFood.svelte';
  export { friedBed };
  const onions=sites(39), garlic=sites(32), spiceSites=sites(47), colors=['#aa663e','#be9354','#937140','#554b3b'];
  const chillies=[[-41,-2,19],[38,6,-14]];
  const herbs=spiceSites.map(s=>({...s,kind:s.i<2?0:s.i<8?1:s.i<13?2:3+(s.i%4)}));
  function spot(x:number,y:number,angle:number,a:number,k=1){
    return `translate(${160+81*(x*Math.cos(a)-y*Math.sin(a))} ${94+15*(x*Math.sin(a)+y*Math.cos(a))}) rotate(${angle+22*a}) scale(${k})`;
  }
</script>
<script lang="ts">
  let {step,progress:p}:{step:number;progress:number}=$props();
</script>

{#snippet oil(amount:number)}
  {#if amount>0}<g transform="translate(158 95) scale({Math.sqrt(amount)})">
    <path d="M-75 1 C-77 -4 -66 -8 -47 -8 Q-21 -10 -10 -14 Q11 -16 34 -10 Q62 -10 74 -1 Q80 6 62 8 Q39 9 23 12 Q3 16 -17 12 Q-35 7 -56 8 Q-76 9 -75 1Z" fill="#c6a14c" stroke="none"/>
    <path d="M-63 -2 q7 -4 18 -4 M26 10 q18 -2 29 -3" fill="none" stroke="#e9c977" stroke-width="1.7"/>
  </g>{/if}
{/snippet}
{#snippet chilli()}
  <path d="M-17 -2 Q-19 -6 -15 -7 Q-11 -9 -6 -5 Q6 3 19 -3 Q12 8 0 7 Q-11 5 -17 -2Z" fill="#658743" stroke="#495f34" stroke-width="1.25"/>
  <path d="M-15 -6 q-4 -.5 -7 -5 l-1 1 q2 6 7 7Z" fill="#516c3f" stroke="#51653a" stroke-width="1"/>
  <path d="M-13 -4 Q-4 3 4 3" fill="none" stroke="#a4bc77" stroke-width="1.3"/>
{/snippet}
{#snippet spice(i:number,kind:number)}
  {#if kind===0}<g transform="scale(.72)">{@render bay()}</g>
  {:else if kind===1}
    <path d="M-4.9 .1 Q-2.9 -4.4 1.4 -3.2 L5 -.5 Q1.6 3.8 -2.2 3.2Z" fill="#a6ab64" stroke="#717848" stroke-width="1"/>
    <path d="M-3.5 .2 Q-.2 -1.7 3.6 -.4" stroke="#cfd292" stroke-width=".9" fill="none"/>
  {:else if kind===2}
    <path d="m-2.8 1.7 4.7 -3.2" stroke="#5d4334" stroke-width="1.8"/><circle cx="1.9" cy="-1.6" r="1.8" fill="#79553e" stroke="#513c31" stroke-width=".7"/>
  {:else}<path d="m-2.8 .5 1.6 -2.3 2.8 .3 1.1 1.8 -2.4 .9Z" fill={colors[kind-3]} stroke="none"/>
    {#if i%3===0}<circle cx="2.3" cy="1.5" r="1" fill={colors[kind-3]} stroke="none"/>{/if}
  {/if}
{/snippet}
{#snippet friedBed(stage:number,angle=0)}
  {@render oil(1)}
  {#each onions as s (s.i)}<g transform={spot(s.x,s.y,s.angle,angle,.91)}>{@render morsel('onion',s.i,1,1)}</g>{/each}
  {#if stage>=1}
    {#each garlic as s (s.i)}<g transform={spot(s.x,s.y,s.angle,angle+.39,.77)}>{@render cutPiece('garlic',s.i)}</g>{/each}
    {#each chillies as c (c)}<g transform={spot(c[0]/81,c[1]/15,c[2],angle)}>{@render chilli()}</g>{/each}
  {/if}
  {#if stage>=2}{#each herbs as s (s.i)}<g transform={spot(s.x,s.y,s.angle,angle+.22,.83)}>{@render spice(s.i,s.kind)}</g>{/each}{/if}
{/snippet}
{#snippet stir(t:number)}
  {@const a=t*Math.PI*4}
  {@const reach=ease(t,0,.09)-ease(t,.9,1)}
  {#if reach>0}<g opacity={reach}><WoodenSpoon x={160-49*Math.cos(a)} y={94+11*Math.sin(a)-24*(1-reach)} angle={35+10*Math.sin(a)}/></g>{/if}
{/snippet}
{#snippet alliums(onion:boolean)}
  {@const add=onion?part(p,.19,.56):part(p,.015,.47)}
  {@const turn=onion?part(p,.52,.97):part(p,.43,.93)}
  {@const a=.46*Math.sin(turn*Math.PI*4)}
  {@const brown=ease(turn,.1,.92)}
  {@render burner(160,180,.72)}{@render pot('#806958')}
  {#if onion}{@render oil(ease(p,.02,.16))}{:else}{@render friedBed(0,a)}{/if}
  {#if onion && p<.21}<g transform="translate(0 -25)">{@render oilBottle(.31*part(p,0,.20))}</g>{/if}
  {#if !onion || p>=.15}
    <g opacity={onion?ease(p,.15,.19):1}>
      {#if add<1}{@render feeder(add)}{/if}
      {#each (onion?onions:garlic) as s (s.i)}
        {@const dir=a+(onion?0:.39)}
        {@const x=160+81*(s.x*Math.cos(dir)-s.y*Math.sin(dir))}
        {@const y=94+15*(s.x*Math.sin(dir)+s.y*Math.cos(dir))}
        <g transform={transfer(add,s.i,onion?onions.length:garlic.length,x,y,s.angle+22*dir,onion?.91:.77)}>
          {#if onion}{@render morsel('onion',s.i,brown,brown)}{:else}{@render cutPiece('garlic',s.i)}{/if}
        </g>
      {/each}
      {#if !onion}{#each chillies as c,i (c)}
        <g transform={transfer(add,6+19*i,32,160+c[0]*Math.cos(a)-c[1]*81/15*Math.sin(a),94+c[1]*Math.cos(a)+c[0]*15/81*Math.sin(a),c[2]+22*a,1)}>{@render chilli()}</g>
      {/each}{/if}
    </g>
  {/if}
  {@render stir(turn)}
  {#if brown>0}<g opacity={.5*brown}>{@render steam(141,74,p)}{@render steam(192,75,p+.18)}</g>{/if}
  {#if !onion && turn>.2}<g opacity={ease(turn,.2,.39)}>{@render minutes(45,34,'1–2 min',brown,.82)}</g>{/if}
{/snippet}
{#snippet spices()}
  {@const turn=part(p,.52,.98)}
  {@const a=.49*Math.sin(turn*4*Math.PI)}
  {@const tilt=ease(p,.045,.22)}
  {@const out=ease(p,.48,.61)}
  {@render burner(160,180,.7)}{@render pot('#806958')}{@render friedBed(1,a)}
  {#if out<1}<g opacity={1-out} transform="translate({155-45*out} {46-18*out}) rotate({10*tilt}) scale(1.36 .77)">{@render plate()}</g>{/if}
  {#each herbs as s (s.i)}
    {@const col=s.kind}
    {@const x0=91+21*col+3.1*((s.i*5)%3-1)}
    {@const y0=46+(.17*tilt)*(x0-155)+(s.kind===0?(s.i?3:-4):((s.i*3)%7-3)*.65)}
    {@const fall=part(p,.12+.026*col+.009*(s.i%6),.32+.026*col+.009*(s.i%6))}
    {@const dir=a+.22}
    {@const x1=160+81*(s.x*Math.cos(dir)-s.y*Math.sin(dir))}
    {@const y1=94+15*(s.x*Math.sin(dir)+s.y*Math.cos(dir))}
    <g transform="translate({mix(x0,x1,fall)} {mix(y0,y1,fall*fall)}) rotate({s.angle+22*dir}) scale({mix(1.02,.83,fall)})">{@render spice(s.i,col)}</g>
  {/each}
  {#each colors as color,i (color)}
    {@const x=91+21*(3+i)}
    {@const left=1-ease(p,.18+.026*i,.35+.026*i)}
    {#if left>0}<path d="M-7 0 Q-6 -3 -3 -4 Q0 -8 3 -5 Q7 -3 8 .5 Q2 4 -7 0Z" transform="translate({x} {46+.17*tilt*(x-155)}) scale({left})" fill={color} stroke="none"/>{/if}
  {/each}
  {@render stir(turn)}<g opacity={.46+.32*turn}>{@render steam(145,72,p)}</g>
{/snippet}
{#if step===6 || step===7}{@render alliums(step===6)}{:else if step===8}{@render spices()}{/if}
