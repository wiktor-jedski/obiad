<svelte:options namespace="svg" />
<script lang="ts">
  import KhmerPrep from './SamlarKariKhmerRedCurryPrep.svelte';
  import PepperPrep from './ChiliConCarnePepper.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { board, bowl, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { timer } from './PadThai.svelte';
  import { shells } from './CrackedEgg.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import BalloonWhisk from './BalloonWhisk.svelte';
  import { meat, chicken, pineapple, sauceBowl, pourCup, vinegarFlask } from './SweetAndSourChickenFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const chunks=[[-18,-3],[3,-5],[21,0],[-8,2],[-25,3],[8,2],[0,-1]];
</script>

{#snippet toss()}
  {@const rest=step===3}
  {@const turn=rest?0:part(p,.44,.94)*3}
  {@const rock=Math.sin(2*Math.PI*turn)}
  {@const lift=Math.sin(Math.PI*(turn%1))**2}
  {@const coat=rest?1:ease(p,.46,.88)}
  {@const setDown=rest?1-ease(p,0,.14):0}
  <g transform={rest?'translate(87 124) scale(.83) translate(-157 -130)':undefined}>
  <path d="M53 182 Q152 175 269 182" fill="none" stroke="#a69170" opacity=".55"/>
  <g transform="translate({157+8*rock} {130-5*lift-8*setDown}) rotate({-10*rock})">
    <g transform="scale(1.11 .97)">{@render bowl()}</g>
    {#each meat as s (s.i)}
      <g transform="translate({s.x*.87+(s.i%2?7:-7)*lift} {s.y*.89-(24+5*(s.i%3))*lift}) rotate({s.angle+lift*((s.i%3-1)*32)}) scale(1.08)">
        {@render chicken(s.i,coat,0)}
      </g>
    {/each}
  </g>
  </g>
  {#if rest}
      {@const inside=ease(p,.08,.54)}
    <g transform="translate(39 13)">{@render timer('15 min',ease(p,.15,.94))}</g>
    <path d="M161 32 V173" stroke="#a89b81" stroke-width="1.3" stroke-dasharray="3 5" opacity=".66"/>
    <g transform="translate(39 17) scale(.86)">
      {@render fridge()}
      <path d="M207 23 Q198 26 201 37 Q204 45 214 42 Q208 48 200 44 Q190 40 193 31 Q196 23 207 23Z" fill="#6a848e" stroke="none"/>
      <g transform="translate({204+14*inside} {131-12*inside}) scale({.47-.08*inside})">
        {@render bowl()}
        {#each meat as s (s.i)}<g transform="translate({s.x*.87} {s.y*.89}) rotate({s.angle})">{@render chicken(s.i,1,0)}</g>{/each}
        <ellipse rx="71" ry="17" fill="#c8e3df" fill-opacity=".29" stroke="#769a9a" stroke-width="2.6"/>
      </g>
    </g>
  {:else}
    {@const egg=part(p,0,.30)}
    {@const head=part(egg,.28,.46)}
    {@const tail=part(egg,.51,.63)}
    {@const open=ease(egg,.17,.43)}
    {@const exit=ease(egg,.63,.93)}
    {@const lipX=126+16*open}
    {#if egg<1}
      <g transform="translate({lipX+21*exit} {55-54*exit}) rotate({-22*open})" opacity={open*(1-exit)}>
        <ellipse cx="-2" cy="-2" rx="8.5" ry="10" fill="#efac38" stroke="#ad792c" stroke-width="1.3"/>
        <path d="M-7 -4 q0 -4 3 -5" fill="none" stroke="#ffe59a" stroke-width="2"/>
      </g>
      <g transform="translate(-53 -3)">{@render shells(egg)}</g>
      {#if head>tail}
        <path d="M{mix(lipX,135,tail)} {mix(62,129,tail)} L{mix(lipX,135,head)} {mix(62,129,head)}" fill="none" stroke="#eee9c7" stroke-width={5.5+3*(1-tail)} opacity=".86"/>
      {/if}
    {/if}
    <ellipse cx="135" cy="129" rx={16*ease(egg,.43,.70)} ry={4*ease(egg,.43,.70)} fill="#eee9c0" opacity={.75*(1-ease(p,.44,.51))} stroke="none"/>
    {#if p>=.15 && p<.55}<g opacity={1-ease(p,.45,.53)}>{@render powder(part(p,.15,.38),164,128,'#fff5dc')}</g>{/if}
    {#if p>=.28 && p<.55}<g opacity={1-ease(p,.45,.53)}>{@render powder(part(p,.28,.46),190,130,'#f8f7ed',true)}</g>{/if}
  {/if}
{/snippet}

{#snippet bellPeppers()}
  {@const swap=ease(p,.44,.53)}
  {@const balance=ease(p,.91,.99)}
  <g transform="translate({109-50*swap+22*balance} {111-18*swap+19*balance}) scale({.73-.34*swap+.18*balance}) translate(-160 -117)">
    <PepperPrep progress={part(p,.015,.47)}/>
  </g>
  <g class="yellow" transform="translate({257-48*swap+27*balance} {93+18*swap+1*balance}) scale({.37+.36*swap-.16*balance}) translate(-160 -117)">
    {#if p<.49}{@render board()}<g transform="translate(145 117) scale(1.05)">{@render whole('pepper',2)}</g>
    {:else}<PepperPrep progress={part(p,.49,.95)}/>{/if}
  </g>
{/snippet}

{#snippet drain()}
  {@const tilt=ease(p,.04,.24)-ease(p,.60,.77)}
  {@const leave=ease(p,.64,.85)}
  {@const juice=ease(p,.26,.33)-ease(p,.62,.71)}
  {@const drip=ease(p,.32,.38)-ease(p,.82,.92)}
  {@const raise=ease(p,.82,.98)}
  <g transform="translate(157 154) scale(1.22)">{@render measuringCup(.25*ease(p,.35,.85),'#e7bb55')}</g>
  <g transform="translate(157 {102-12*raise}) scale(.79)">{@render sieve()}</g>
  {#if leave<1}
    <g transform="translate({113-69*leave} {50-21*leave}) rotate({100*tilt}) scale(1.04) translate(-19 0)" opacity={1-leave}>
      {@render openedCan('corn',0)}
      <path d="M-18 9 Q0 15 18 9 V31 Q0 37 -18 31Z" fill="#528e74" stroke="none"/>
      <g transform="translate(0 22) rotate(-13)"><ellipse cy="1" rx="6.4" ry="8.5" fill="#e9b64d" stroke="#956f36" stroke-width="1"/><path d="M-5 -3 l8 10 M0 -5 l5 5 M-5 3 l8 -8 M-1 8 l7 -8" fill="none" stroke="#b5853c" stroke-width="1"/><path d="M0 -6 l-6 -9 5 4 1 -7 2 7 6 -4 -6 9Z" fill="#83a85b" stroke="#416b4b" stroke-width=".9"/></g>
      <ellipse rx={16*(1-ease(p,.24,.63))} ry={3.5*(1-ease(p,.24,.63))} fill="#ecc766" stroke="none"/>
    </g>
  {/if}
  {#if juice>0}<path d="M113 50 Q129 62 146 101" fill="none" stroke="#eeca66" stroke-width={5.5*juice}/>{/if}
  {#each chunks as xy,i (xy)}
    {@const fall=part(p,.24+i*.045,.35+i*.045)}
    {#if fall>0}<g transform="translate({mix(113,157+xy[0],fall)} {mix(50,101+xy[1],fall*fall)-12*raise}) rotate({(i*31%55-25)*fall}) scale(.83)">{@render pineapple(i)}</g>{/if}
  {/each}
  {#each [-4,0,4] as x,i (x)}
    {@const f=(p*12+i*.32)%1}
    <ellipse cx={157+x} cy={131-12*raise+15*f} rx="1.7" ry="2.6" fill="#f4d67e" stroke="none" opacity={drip}/>
  {/each}
{/snippet}

{#snippet dressing()}
  {@const juice=part(p,0,.23)}
  {@const vinegar=part(p,.17,.37)}
  {@const ketchup=part(p,.31,.52)}
  {@const red=ease(ketchup,.33,.79)}
  {@const beat=part(p,.59,.9)}
  {@const uniform=ease(beat,0,.85)}
  {@const angle=beat*Math.PI*8}
  <g transform="translate(156 132) scale(1.19 1.02)">
    {@render sauceBowl(.42*ease(juice,.33,.8)+.22*ease(vinegar,.33,.8)+.32*red,`rgb(${mix(230,185,uniform)} ${mix(186,79,uniform)} ${mix(97,47,uniform)})`)}
    {#if red>0}<g transform="translate({26*(1-uniform)} 0) scale({red*(.39+.61*uniform)} {red*(.57+.43*uniform)})" opacity={1-uniform}><path d="M-42 -2 Q-33 -12 -12 -8 Q11 -14 30 -5 Q49 2 34 9 Q16 13 -7 8 Q-31 13 -42 4Z" fill="#b7382a" stroke="#a53426" stroke-width="1.1"/></g>{/if}
  </g>
  {#if juice<1}{@render pourCup(juice,109,66,125,133,'#ebc469',.25,1.02)}{/if}
  {#if vinegar>0 && vinegar<1}
    <g transform="translate(247 75) scale(.85)" opacity={ease(vinegar,0,.13)-ease(vinegar,.81,1)}>{@render vinegarFlask()}</g>
    {@render pourCup(vinegar,161,63,157,133,'#e1e9d8',.25)}
  {/if}
  {#if ketchup>0 && ketchup<1}{@render pourCup(ketchup,208,60,185,132,'#b7382a',.25)}{/if}
  {#if p>=.41 && uniform<1}<g opacity={1-uniform}>{@render powder(part(p,.41,.58),144,132,'#a97141')}</g>{/if}
  {#if p>=.48 && uniform<1}<g opacity={1-uniform}>{@render powder(part(p,.48,.62),175,133,'#fffae9',true)}</g>{/if}
  {#if p>.56 && p<.99}
    {@const down=ease(p,.56,.63)-ease(p,.90,.98)}
    <path d="M{134+8*Math.sin(angle)} 134 q14 5 30 1 m5 -4 q8 -1 9 -3" fill="none" stroke="#efb57c" opacity={.75*down} stroke-width="2"/>
    <g class="whisk" transform="translate({155+32*Math.sin(angle)+37*(1-down)} {129+5*Math.cos(angle)-31*(1-down)}) rotate({24+11*Math.sin(angle)})" opacity={down}><BalloonWhisk/></g>
  {/if}
{/snippet}

{#if step===1}<KhmerPrep step={6} progress={p}/>
{:else if step===2 || step===3}{@render toss()}
{:else if step===4}{@render bellPeppers()}
{:else if step===5}<KhmerPrep step={3} progress={p}/>
{:else if step===6}{@render drain()}
{:else if step===7}{@render dressing()}{/if}

<style>
  /* Recolour the fruit alone: the cutting board, blade, pith and seeds retain their original materials. */
  .yellow :global([fill='#cf5543']) { fill: #e6bd4b; }
  .yellow :global([stroke='#f28b65']), .yellow :global([stroke='#ec996b']) { stroke: #f8db82; }
  /* The cut walls are SVG use instances: colour the instance, not its shadow tree. */
  .yellow :global(use[href$='-wall']) { filter: sepia(1) saturate(2.4) hue-rotate(6deg) brightness(1.3); }
  .yellow :global([stroke='#92392f']) { stroke: #a77a31; }
  .yellow :global([style*='hue-rotate(-79deg)']) { filter: hue-rotate(-38deg) saturate(1.6) !important; }
  .whisk :global(path[fill='none']:not([stroke])) { stroke: #c4cfce; }
</style>
