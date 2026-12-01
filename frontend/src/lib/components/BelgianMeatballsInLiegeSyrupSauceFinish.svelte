<svelte:options namespace="svg" />

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { bowl } from './KitchenWok.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { timer } from './PadThai.svelte';
  import { plate, mash, steam } from './PierogiFood.svelte';
  import { bubbles, lid, stream } from './OssobucoFood.svelte';
  import { crescent } from './BakedWhiteSausageWithOnionAndApplesFood.svelte';
  import { balls, hob, sauce, leaf, boule, gravyColor, syrupColor, mustardColor, syrupCrock } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';

  let {step,progress:p}: {step:number;progress:number}=$props();
  const id=$props.id();
  const serving=[[-2,1],[42,8]];
  const condiments=[syrupColor,'#e1d7a2',mustardColor];
</script>

{#snippet stewing(reduced:number,spin=0)}
  {@render hob(.44)}{@render sauce(1,1,reduced,spin)}
  {@render bubbles(p,146,120,81,22,.55)}
  {#each balls as xy,i (xy)}
    <g transform="translate({xy[0]+2.7*Math.sin(spin+i)*Math.sin(spin*.5)} {xy[1]+1.8*Math.sin(spin)}) scale(.93)">{@render boule(1,.66+.34*reduced)}</g>
  {/each}
  {@render leaf(196+3*Math.sin(spin),134-2*Math.sin(spin),-12+8*Math.sin(spin))}
{/snippet}

{#snippet simmer()}
  {@const closed=ease(p,.025,.16)-ease(p,.40,.48)+ease(p,.69,.76)-ease(p,.90,.98)}
  {@const stir=part(p,.47,.69)}
  {@const spin=2*Math.PI*part(stir,.12,.88)}
  {@const reach=ease(stir,0,.13)-ease(stir,.88,1)}
  {@render stewing(ease(p,.28,.93),spin)}
  <g transform="translate(128 92)">{@render steam(p,.62*(1-closed))}</g>
  {#if reach>0}<g opacity={Math.min(1,4*reach)}><WoodenSpoon x={146+42*Math.cos(spin)} y={121+10*Math.sin(spin)-39*(1-reach)} angle={33+16*Math.cos(spin)} /></g>{/if}
  <g transform="translate({mix(108,146,closed)} {mix(45,120,closed)}) rotate({-7*(1-closed)}) scale({mix(.86,1.015,closed)} {mix(.70,1.44,closed)})">{@render lid()}</g>
  <g transform="translate(217 6) scale(.88)">{@render timer('25–30 min',part(p,.19,.91))}</g>
{/snippet}

{#snippet taste()}
  {@const dip=ease(p,.015,.15)}
  {@const lift=ease(p,.16,.34)}
  {@const sample=ease(p,.13,.18)}
  {@const load=ease(p,.36,.46)}
  {@const carry=ease(p,.47,.6)}
  {@const empty=ease(p,.61,.71)}
  {@const stir=part(p,.72,.97)}
  {@const spin=2*Math.PI*part(stir,.10,.9)}
  {@render stewing(1,spin)}
  <!-- The recipe offers alternatives. Only the spoon from the dark fruit syrup
       is used; the pale vinegar and seeded mustard are left as they were. -->
  {#each condiments as color,i (color)}
    <g transform="translate({68+61*i} 48) scale(.79)">
      {#if i===0}{@render syrupCrock(1-.19*load)}
      {:else}
        {@render bowl(color)}
        {#if i===2}<path d="m-12 -1 1 .5 m6 -2 .7 .3 m6 2 1 .4 m7 -2 1 .3" stroke="#88683a" stroke-width="2" />{/if}
      {/if}
    </g>
  {/each}
  {#if lift<1}
    <g transform="translate({mix(174,148,dip)+42*lift} {mix(76,119,dip)-142*lift}) rotate({-9+10*dip-8*lift}) scale(.83)">
      {@render spoon()}
      <ellipse cx=".5" cy="-.5" rx={11*sample} ry={5*sample} transform="rotate(-20)" fill={gravyColor} stroke="none" />
    </g>
  {/if}
  {#if p>=.35 && p<.77}
    {@const sx=mix(68,141,carry)}
    {@const sy=mix(48-16*(1-load),88,carry)-17*Math.sin(Math.PI*carry)}
    {@const tip=ease(p,.59,.65)}
    {@const away=ease(p,.70,.77)}
    {@const flow=ease(p,.60,.625)-ease(p,.68,.71)}
    <path d="M{sx-7} {sy+4} Q{sx-12} {sy+9} 132 {mix(sy+4,118,ease(p,.60,.625))}" fill="none" stroke={syrupColor} stroke-width={5.3*flow} />
    <g transform="translate({sx+13*away} {sy-21*away}) rotate({-42*tip}) scale(.79)" opacity={1-away}>
      {@render spoon()}<ellipse rx={10.8*load*(1-empty)} ry={4.6*load*(1-empty)} fill={syrupColor} stroke="none" transform="rotate(-21)" />
    </g>
  {/if}
  <g transform="translate({132+8*Math.sin(spin)} 118) scale({ease(p,.624,.71)*(1-ease(stir,.14,.81))})">
    <path d="M-10 2 q-5 -3 0 -6 q5 -2 12 .5 q7 3 12 0 q-4 6 -12 4Z" fill={syrupColor} stroke="none" />
  </g>
  {#if stir>0 && stir<1}
    {@const reach=ease(stir,0,.11)-ease(stir,.89,1)}
    <g opacity={Math.min(1,4*reach)}><WoodenSpoon x={146+32*Math.sin(spin)} y={118+6*Math.cos(spin)-33*(1-reach)} angle={30+14*Math.sin(spin)} /></g>
  {/if}
{/snippet}

{#snippet serve()}
  {@const pluck=ease(p,.065,.22)}
  {@const grip=ease(p,.01,.067)}
  {@const frame=ease(p,.22,.38)}
  {@const hero=ease(p,.87,.99)}
  {@const px=mix(146,85,frame)-202*hero}
  {@const py=mix(120,73,frame)-26*hero}
  {@const panScale=mix(1,.62,frame)}
  {@const dx=mix(432,214,frame)-54*hero}
  {@const dy=142-18*hero}
  {@const size=.86+.36*hero}
  {@const handoff=2*part(p,.365,.625)}
  {@const scoop=ease(p,.625,.675)}
  {@const full=ease(p,.666,.69)}
  {@const carry=ease(p,.688,.778)}
  {@const tilt=ease(p,.770,.804)}
  {@const sauceOnPlate=ease(p,.797,.862)}
  {@const retreat=ease(p,.858,.909)}
  <g transform="translate({px} {py}) scale({panScale}) translate(-146 -120)">
    {@render hob(.12)}{@render sauce(1,1,1)}
    {#each balls.slice(0,5) as xy (xy)}<g transform="translate({xy[0]} {xy[1]}) scale(.93)">{@render boule(1,1)}</g>{/each}
  </g>
  <g transform="translate({dx} {dy}) scale({size})">
    <g transform="scale(1.65 1.56)">{@render plate()}</g>
    <g transform="translate(-49 -4) scale(1.14)">{@render mash()}</g>
    {#if sauceOnPlate>0}
      <clipPath id="{id}-rim"><ellipse rx="91" ry="23.5" /></clipPath>
      <g clip-path="url(#{id}-rim)"><g transform="translate({-2+17*sauceOnPlate} {5+3*sauceOnPlate}) scale({Math.sqrt(sauceOnPlate)})">
        <path d="M-47 1 Q-49 -7 -36 -11 Q-19 -18 -3 -14 Q11 -16 22 -11 Q36 -12 44 -5 Q55 4 41 10 Q28 15 9 13 Q-8 17 -24 12 Q-42 12 -47 1Z" fill={gravyColor} stroke="#704027" stroke-width="1.3" />
        <path d="M-37 5 q7 4 15 3 m31 3 9 -1" fill="none" stroke="#d8a169" stroke-width="1.7" />
        {#each [-27,11,33] as x,i (x)}<g transform="translate({x} {3+4*(i%2)}) rotate({i*18-12}) scale(.58)">{@render crescent(1,1)}</g>{/each}
      </g></g>
    {/if}
  </g>
  {#each serving as point,i (point)}
    {@const f=handoff-i}
    {@const move=ease(f,.15,.80)}
    {@const source=balls[6-i]}
    {@const x=mix(px+(source[0]-146)*panScale,dx+point[0]*size,move)}
    {@const y=mix(py+(source[1]-120)*panScale,dy+point[1]*size,move)-29*Math.sin(Math.PI*move)}
    <g transform="translate({x} {y}) scale({mix(.93*panScale,1.15*size,move)})">
      {@render boule(1,1)}
      {#if i===0 && sauceOnPlate>0}<g opacity={sauceOnPlate}><path d="M-12 -5 Q-11 -13 -3 -13 Q6 -16 11 -9 Q15 -4 10 -2 Q7 -3 5 1 Q2 5 -1 1 Q-2 -3 -5 -1 Q-11 0 -12 -5Z" fill="#784025" stroke="none" /><path d="M-8 -8 q4 -4 9 -3" fill="none" stroke="#e9b579" stroke-width="1.4" /></g>{/if}
    </g>
    {#if f>0 && f<1}
      {@const close=ease(f,0,.15)-ease(f,.81,.97)}
      <g transform="translate({x} {y-23*(1-close)}) scale(.79)" opacity={Math.min(1,4*close)}>{@render tongs(.6+.65*(1-close))}</g>
    {/if}
  {/each}
  {#if pluck<1}
    {@const x=196+92*pluck}
    {@const y=134-83*pluck-28*Math.sin(Math.PI*pluck)}
    <g opacity={1-ease(pluck,.85,1)}>{@render leaf(x,y,-12+42*pluck)}
      <g transform="translate({x-6} {y-1-30*(1-grip)}) rotate(-9) scale(.72)">{@render tongs(.08+.77*(1-grip))}</g>
    </g>
  {/if}
  {#if p>=.625 && retreat<1}
    {@const lx=mix(px+(.8-10*(1-scoop))*panScale,dx-13*size,carry)+18*retreat}
    {@const ly=mix(py-28*(1-scoop),dy-40*size,carry)-31*Math.sin(carry*Math.PI)-36*retreat}
    {@const angle=22*tilt}
    {@const lipX=lx+12*.85*Math.cos(angle*Math.PI/180)}
    {@const lipY=ly+12*.85*Math.sin(angle*Math.PI/180)}
    {@const head=ease(p,.782,.797)}
    {@const flow=head-ease(p,.847,.861)}
    {@render stream(lipX,lipY,dx-2*size,mix(lipY,dy-12*size,head),gravyColor,4.7,flow)}
    <g transform="translate({lx} {ly}) rotate({angle}) scale(.85) translate(11 1)" opacity={1-retreat}><KitchenLadle full={full*(1-sauceOnPlate)} liquid={gravyColor} /></g>
  {/if}
  <g transform="translate({dx+5} {dy-13})">{@render steam(p,.75*hero)}</g>
{/snippet}

{#if step===16}{@render simmer()}{:else if step===17}{@render taste()}{:else if step===18}{@render serve()}{/if}
