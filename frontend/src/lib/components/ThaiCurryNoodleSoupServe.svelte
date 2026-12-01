<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { pot, ring as chilliRing } from './LaksaKingPrawnNoodlesFood.svelte';
  import { ring as onionRing } from './PotatoSaladFood.svelte';
  import { basilBit } from './PorotosGranadosChileanBeanStewFood.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { broth, portion, prawnStage, sides, surface } from './ThaiCurryNoodleSoupFood.svelte';

  let { step, progress: p }: {step: number; progress: number} = $props();
  const id = $props.id();
  const scoops = $derived(step===10 ? 2*part(p,.14,.895) : 2);
  const place = $derived(step===10 ? ease(p,.0,.14) : 1);
  const exit = $derived(step===10 ? ease(p,.89,.985) : 1);
  const scale = $derived(mix(1,.66,place));
  const panY = $derived(mix(110,64,place)-55*exit);
  const bowlY = 128;
  const garnishSites = [
    [-31,-6,9],[7,2,-13],[45,3,14],[-16,4,-21],[-46,1,18],[27,-5,-22],
    [1,-7,11],[21,7,5],[-29,6,9],[33,0,-13],[-9,-5,18],[8,8,7]
  ];
  function bx(side: number) { return 160 + side*76; }
  function served(j: number) { return ease(scoops-j,.655,.84); }
</script>

{#snippet source()}
  {@const first = ease(scoops,.17,.27)}
  {@const second = ease(scoops,1.17,1.27)}
  {@const taken = .5*(first+second)}
  <g transform="translate(160 {panY}) scale({scale}) translate(-160 -110)" opacity={1-exit}>
    <g opacity={1-place}>{@render burner(160,182,.30*(1-place))}</g>
    {@render pot('#897665')}
    {#if taken<1}
      {@render surface(160+23*(first-second),110+5*taken,77*(1-.31*first)*Math.sqrt(1-second),19.4*(1-.22*first)*Math.sqrt(1-second),broth,1)}
      <g opacity={.49*(1-taken)}>{@render steam(131,89,p)}{@render steam(188,85,p+.27)}</g>
    {/if}
  </g>
{/snippet}

{#snippet dishes()}
  {#each sides as side,j (side)}
    {@const fill = served(j)}
    <g transform="translate({bx(side)} {bowlY+16*(1-place)}) scale(.98)" opacity={ease(place,.25,.95)}>
      {@render bowl()}
      {#if fill>0}{@render surface(0,1.3*(1-fill),63*Math.sqrt(fill),13.3*Math.sqrt(fill),broth,fill)}{/if}
    </g>
  {/each}
{/snippet}

{#snippet carry(side: number, j: number)}
  {@const f = part(scoops-j)}
  {@const dip = ease(f,.025,.17)}
  {@const gather = ease(f,.165,.265)}
  {@const travel = ease(f,.27,.60)}
  {@const tip = ease(f,.58,.73)-ease(f,.81,.94)}
  {@const fall = part(f,.645,.84)}
  {@const retreat = ease(f,.83,.97)}
  {@const sx = 160+side*34*scale}
  {@const sy = panY+2.5*j*scale*ease(scoops,.17,.27)}
  {@const lx = mix(sx,bx(side)-9,travel)+14*retreat}
  {@const ly = mix(sy,bowlY-33,travel)-12*Math.sin(Math.PI*travel)-17*(1-dip)-33*retreat}
  {@const angle = 44*tip-27*(1-dip)}
  {@const lipX = lx+12.6*Math.cos(angle*Math.PI/180)}
  {@const lipY = ly+12.6*Math.sin(angle*Math.PI/180)}
  {@const head = part(f,.60,.655)}
  {@const tail = part(f,.79,.84)}
  {#if f>0 && f<1}
    {#if head>tail}
      <path d="M{lipX} {lipY} Q{lipX+4} {lipY+10} {bx(side)} {bowlY}" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke={broth} stroke-width="6"/>
    {/if}
    <g transform="translate({lx} {ly}) rotate({angle}) scale(1.18) translate(11 1)" opacity={ease(f,0,.045)-ease(f,.92,1)}>
      <KitchenLadle full={gather-ease(f,.63,.82)} liquid={broth}/>
    </g>
  {/if}
  <!-- Collapse each portion at the ladle's submerged bowl. The strands and
       prawns leave the tipped lip together and open out on the receiving soup. -->
  {@const carryX = mix(sx,lx+9*tip,gather)}
  {@const carryY = mix(sy,ly-2+6*tip,gather)}
  <g transform="translate({mix(carryX,bx(side),fall)} {mix(carryY,bowlY-1,fall*fall)}) rotate({angle*gather*(1-fall)}) scale({mix(mix(scale,.34,gather),1.31,fall)} {mix(mix(scale,.38,gather),.97,fall)})">
    {@render portion(id,side)}
  </g>
{/snippet}

{#snippet garnish(i: number)}
  {#if i%4===0}{@render chopped()}
  {:else if i%4===1}<g transform="scale(1.55)">{@render basilBit(i)}<path d="m-2.2 1 4.2 -1.6" stroke="#9db979" stroke-width=".6"/></g>
  {:else if i%4===2}{@render onionRing(i%3)}
  {:else}<g transform="scale(.73)">{@render chilliRing(i)}</g>{/if}
{/snippet}

{#snippet scatter()}
  {@const cross = ease(p,.41,.58)}
  {@const leave = ease(p,.91,.995)}
  {@const lx = mix(92,237,cross)-39*leave}
  {@const ly = 67-10*Math.sin(Math.PI*cross)-100*leave}
  {@const angle = 32*(ease(p,.035,.12)-ease(p,.35,.42)+ease(p,.535,.62)-ease(p,.85,.92))}
  {@const a = angle*Math.PI/180}
  {#if leave<1}<g transform="translate({lx} {ly}) rotate({angle}) translate(-31 0) scale(.437)" opacity={1-leave}>{@render bowl()}</g>{/if}
  {#each sides as side,j (side)}
    {@const time = part(p,.035+.50*j,.395+.50*j)}
    {#each garnishSites as site,i (site)}
      {@const release = .24+.46*i/(garnishSites.length-1)}
      {@const slide = ease(time,release-.17,release)}
      {@const fall = part(time,release,release+.24)}
      {@const dx = (-31 + site[0]*.39 + side*5)*(1-slide)}
      {@const dy = (side*2+site[1]*.41)*(1-slide)}
      {@const tx = bx(side)+side*site[0]}
      <g transform="translate({mix(lx+dx*Math.cos(a)-dy*Math.sin(a),tx,fall)} {mix(ly+dx*Math.sin(a)+dy*Math.cos(a),bowlY+site[1]-1,fall*fall)}) rotate({angle*(1-fall)+site[2]*(side+fall)}) scale({mix(.65,.94,fall)})">{@render garnish(i)}</g>
    {/each}
  {/each}
{/snippet}

{@render prawnStage(id,1)}
{#if step===10 && exit<1}{@render source()}{/if}
{@render dishes()}
{#each sides as side,j (side)}
  {@render carry(side,j)}
  {#if served(j)>0}<g opacity={.41*served(j)}>{@render steam(bx(side),bowlY-19,p+j*.42)}</g>{/if}
{/each}
{#if step===11}{@render scatter()}{/if}
