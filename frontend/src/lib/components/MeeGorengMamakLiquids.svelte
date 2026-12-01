<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import PotatoPot from './FishStewWithRouillePrep.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { plate, steam, bubbles } from './PierogiFood.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { noodle, soy, water } from './MeeGorengMamakFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const blocks=[[-23,-7,-3],[22,-7,4],[-22,6,5],[23,6,-5]];
  const dish={x:132,y:84,r:67,s:.91};
  const waves=[-6,-3,0,3,6];
</script>

{#snippet block(soft:number)}
  {#if soft<1}<g opacity={1-soft} transform="scale({1+.18*soft} {1-.38*soft})">
    <path d="M-20 -7l4 -6 33 1 4 3v16l-5 5 -33 -1 -3 -3Z" fill="#d5a856" stroke="#a97e3d" stroke-width="1.3"/>
    <path d="M-20 -7l4 -6 33 1 -2 5Z" fill="#ebc46e" stroke="#b58a43" stroke-width="1"/>
    {#each waves as y (y)}<path d="M-17 {y}q2 -4 4 0t4 0t4 0t4 0t4 0t4 0t4 0t4 0" fill="none" stroke="#f9dc88" stroke-width="2.3"/>{/each}
  </g>{/if}
  {#if soft>0}<g transform="scale({.55+.16*soft} {.82+.1*soft})" opacity={soft}>{@render noodle(0,.37+.63*soft)}</g>{/if}
{/snippet}

{#if step===6}
  {@const boiling=p<.58}
  {@const drain=part(p,.58,.97)}
  {#if !boiling && drain<.22}<g opacity={1-ease(drain,0,.22)}>{@render burner(151,173,.61*(1-ease(drain,0,.14)))}</g>{/if}
  <!-- Stop before the other recipe's time and fork check: here it is a knife test. -->
  <PotatoPot step={boiling?11:12} progress={boiling?.58*part(p,0,.53):drain}/>
  {#if boiling && p>.35}
    {@const probe=ease(p,.37,.45)-ease(p,.49,.565)}
    <g opacity={ease(p,.35,.39)-ease(p,.53,.58)}><ChefKnife transform="translate({203-35*probe} {68+40*probe}) rotate(-49) scale(.63) translate(48 22)"/></g>
  {/if}
{:else if step===11}
  {@const load=part(p,.035,.28)}
  {@const hot=ease(p,.19,.38)}
  {@const carry=ease(p,.54,.67)}
  {@const tilt=-25*ease(p,.62,.72)}
  {@const out=ease(p,.885,.985)}
  {@const drain=ease(p,.69,.88)}
  {@const scale=mix(1.13,.77,carry)}
  {@const lipX=mix(90,158,carry)+24*out}
  {@const lipY=mix(114,95,carry)-6*out}
  {@const rad=tilt*Math.PI/180}
  {#if carry<1}<g opacity={1-carry}>{@render burner(162,177,.79)}</g>{/if}
  <g opacity={carry}>{@render basin()}<g transform="translate(144 129) scale(1.05 .94)">{@render colander()}</g></g>
  {#if out<1}<g opacity={1-out} transform="translate({lipX} {lipY}) rotate({tilt}) scale({scale}) translate(64 0)">
    {@render saucepan(id,1-drain,water,1)}
    <g transform="translate(-160 -112)">{@render bubbles(p,hot*(1-carry))}</g>
  </g>{/if}
  {#if load<1}<g transform={tipped(load,dish)} opacity={1-ease(load,.81,1)}>{@render plate()}</g>{/if}
  {@render stream(lipX,lipY,145,128,water,6,ease(p,.68,.72)-ease(p,.84,.89))}
  {#each blocks as b,i (b)}
    {@const soften=ease(p,.275+i*.015,.48+i*.012)}
    {@const fall=part(p,.715+i*.031,.785+i*.031)}
    {@const slide=1-ease(p,.65+i*.031,.715+i*.031)}
    {@const u=(64+b[0])*scale*slide}
    {@const v=b[1]*scale*slide}
    {@const x=mix(lipX+u*Math.cos(rad)-v*Math.sin(rad),144+b[0]*1.17,fall)}
    {@const y=mix(lipY+u*Math.sin(rad)+v*Math.cos(rad),127+b[1]*1.05,fall*fall)}
    {@const at=transfer(load,dish,b[0]*1.07,b[1]*1.49,x,y,i)}
    <g transform="translate({at.x} {at.y+hot*(1-carry)*Math.sin(29*p+i)}) rotate({b[2]+at.turn+tilt*(1-fall)}) scale({mix(.86,mix(scale,.99,fall)*.89,at.fall)})">{@render block(soften)}</g>
  {/each}
  {#if carry<1}<ellipse cx="162" cy="114" rx="68" ry="17" fill={water} stroke="none" opacity={.19*ease(load,.7,1)*(1-carry)}/>{/if}
  {#each [-27,-11,0,13,28] as dx,i (dx)}{@const drop=(p*8+i*.23)%1}<ellipse cx={145+dx} cy={165+13*drop} rx="1.4" ry="2.6" fill={water} stroke="none" opacity={(ease(p,.72,.765)-ease(p,.91,.98))*Math.sin(Math.PI*drop)}/>{/each}
  <g transform="translate({mix(162,144,carry)} {mix(93,109,carry)})">{@render steam(p,.65*hot)}</g>
{:else if step===12}
  {@const tip=ease(p,.06,.24)-ease(p,.39,.50)}
  {@const pour=ease(p,.24,.39)}
  {@const enter=ease(p,.42,.55)}
  {@const stir=part(p,.51,.92)}
  {@const a=stir*4*Math.PI}
  {@const exit=ease(p,.92,.99)}
  <g transform="translate(155 123) scale(1.35)">{@render bowl()}
    <ellipse rx="63" ry="13.3" fill={water} stroke="none"/>
    <ellipse rx="63" ry="13.3" fill="#885d43" stroke="none" opacity={stir}/>
    <clipPath id="{id}-surface"><ellipse rx="63" ry="13.3"/></clipPath>
    <g clip-path="url(#{id}-surface)">
      <path d="M-19 0q1 -6 13 -4q11 -2 15 1q8 4 -9 5q-18 4 -19 -2Z" transform="translate({8+13*Math.sin(a)} 1) scale({pour*(.83+4*stir)} {pour*(1+3.1*stir)})" fill={soy} opacity={1-stir}/>
      {#if stir>0}<g transform="scale(1 .26) rotate({stir*550})" opacity={1-stir}><path d="M-35 -6q18 -29 48 -15q31 12 13 27q-17 10 -30 5q-10 -4 -3 -8" fill="none" stroke="#593a2c" stroke-width="5"/></g>{/if}
    </g><path d="M-47 -4q9 -4 19 -4m49 15 11 -1" stroke={stir>.5?'#b18d68':'#d7ece6'} stroke-width="1.4" fill="none"/>
  </g>
  {@render stream(165,72,165,123,soy,4.2,ease(p,.20,.25)-ease(p,.365,.41))}
  <g transform="translate({mix(179,164,tip)+enter*(26*Math.sin(a)-10)+exit*30} {mix(63,70,tip)+60*enter+5*Math.sin(2*a)-43*exit}) rotate({-27*tip+16*enter+8*Math.sin(a)}) scale(.92)" opacity={1-exit}>{@render spoon()}
    {#if pour<1}<ellipse rx={12*(1-pour)} ry={4.6*(1-pour)} transform="rotate(-20)" fill={soy} stroke="none"/>{/if}
  </g>
{/if}
