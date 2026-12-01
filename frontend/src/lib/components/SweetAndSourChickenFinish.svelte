<svelte:options namespace="svg" />
<script lang="ts">
  import { burner, wok } from './KitchenWok.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { plate } from './PierogiFood.svelte';
  import { bowl, spoon, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { meat, chicken, peppers, pepper, ginger, shred, fruit, pineapple, surface, redSauce, sauceBowl, vinegarFlask } from './SweetAndSourChickenFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const cx=144,cy=114;
  const stir=$derived(step===14?part(p,.40,.94):step===18?part(p,.73,.96):0);
  const angle=$derived(.83*Math.sin(stir*4*Math.PI));
  const coat=$derived(step===14?0:step===15?ease(p,.50,.74):1);
  const simmer=$derived(step===14?0:step===15?ease(p,.72,.92):1);
  const clock=$derived(step===15?part(p,.70,1):p);
  const heat=$derived(step===14?.57:step===15?.57+.43*ease(p,.51,.73):1);
  const entry=$derived(step===14?part(p,0,.4):step===15?part(p,0,.47):step===16?part(p,.025,.5):1);
  const tilt=$derived((step===16?-38:43)*ease(entry,.035,.28));
  const a=$derived(tilt*Math.PI/180);
  const side=$derived(step===16?-1:1);
  const bx=$derived(step===16?230:87);
  const by=53;
  const clear=$derived(ease(entry,.79,.99));
  function tipPoint(i:number,x:number,y:number,ex:number,ey:number,width:number,enabled:boolean){
    if(!enabled)return {x:ex,y:ey,fall:1};
    const delay=(i%5)*.045, slide=ease(entry,.09+delay,.35+delay), fall=part(entry,.35+delay,.61+delay);
    const localX=mix(x,width*side,slide),localY=mix(y,0,slide);
    return {x:mix(bx+localX*Math.cos(a)-localY*Math.sin(a),ex,fall),y:mix(by+localY*Math.cos(a)+localX*Math.sin(a),ey,fall*fall),fall};
  }
  function station(x:number,y:number){return {x:cx+x*Math.cos(angle)-y*4*Math.sin(angle),y:cy+y*Math.cos(angle)+x*.19*Math.sin(angle)};}
</script>

{#snippet source()}
  {#if step<=16 && clear<1}
    <g transform="translate({bx-48*side*clear} {by-32*clear}) rotate({tilt})" opacity={1-clear}>
      {#if step===14}<g transform="scale(.72 .69)">{@render bowl()}</g>
      {:else if step===15}<g transform="scale(-.66 .66)">{@render sieve()}</g>
      {:else}<g transform="scale(.85 .88)">{@render plate()}</g>{/if}
    </g>
  {/if}
{/snippet}

{#snippet vegetables()}
  {#each peppers as s (s.i)}
    {@const end=station(s.x,s.y)}
    {@const at=tipPoint(s.i,s.x*.54,s.y*.51,end.x,end.y,49,step===14)}
    <g transform="translate({at.x} {at.y}) rotate({s.angle+angle*32}) scale(.81 {.79-.09*(step>14?1:stir)})">{@render pepper(s.i,coat)}</g>
  {/each}
  {#if step===14 && p<.48}
    {@const tip=ease(p,.17,.28)}
    {@const empty=ease(p,.24,.39)}
    <g transform="translate(187 {65-15*ease(p,.39,.47)}) rotate({-32*tip}) scale(.80)" opacity={ease(p,.13,.20)-ease(p,.39,.46)}>
      {@render spoon()}
      {#each ginger as s (s.i)}<g transform="translate({s.x*8} {-2+s.y*3}) rotate({s.angle}) scale({.59*(1-empty)})">{@render shred()}</g>{/each}
    </g>
  {/if}
  {#each ginger as s (s.i)}
    {@const fall=step===14?part(p,.245+s.i*.004,.345+s.i*.004):1}
    {@const spread=step===14?ease(p,.40,.60):1}
    {@const at=station(mix(31+8*s.x,70*s.x,spread),mix(-3+s.y*3,s.y*13,spread))}
    {#if fall>0}<g transform="translate({mix(185+s.x*5,at.x,fall)} {mix(65,at.y,fall*fall)}) rotate({s.angle+angle*29}) scale(.79)">{@render shred()}</g>{/if}
  {/each}
{/snippet}

{#snippet fruitAndMeat()}
  {#each fruit as s (s.i)}
    {@const dest=station(s.x,s.y)}
    {@const at=tipPoint(s.i,s.x*.37,s.y*.48,dest.x,dest.y,40,step===15)}
    <g transform="translate({at.x} {at.y}) rotate({s.angle+angle*24}) scale(.79)">{@render pineapple(s.i)}</g>
  {/each}
  {#if step>=16}
    {#each meat as s (s.i)}
      {@const dest=station(s.x,s.y)}
      {@const at=tipPoint(s.i,s.x*.69,s.y*.70,dest.x,dest.y,56,step===16)}
      {@const glaze=step===16?at.fall*ease(p,.26,.88):1}
      <g transform="translate({at.x} {at.y}) rotate({s.angle-2+angle*27}) scale({s.i===11?1.08:.82})">{@render chicken(s.i,0,1,1,glaze)}</g>
    {/each}
  {/if}
{/snippet}

{#snippet pourSauce()}
  {@const t=part(p,.36,.78)}
  {@const tilt=ease(t,.06,.26)-ease(t,.73,.91)}
  {@const head=part(t,.22,.33)}
  {@const tail=part(t,.67,.80)}
  {#if t>0 && t<1}
    <g transform="translate({123-31*(1-tilt)} {58-8*(1-tilt)}) rotate({51*tilt}) scale(.71) translate(-70 0)" opacity={ease(t,0,.10)-ease(t,.86,1)}>{@render sauceBowl(1-ease(t,.22,.72),redSauce)}</g>
    {#if head>tail}<path d="M123 {mix(58,114,tail)} L123 {mix(58,114,head)}" stroke={redSauce} stroke-width="6.4" fill="none"/>{/if}
  {/if}
{/snippet}

{#snippet stirFood()}
  {@const dip=step===14?ease(p,.36,.46)-ease(p,.92,.99):ease(p,.70,.78)-ease(p,.92,.99)}
  {#if dip>0}<g opacity={dip}><WoodenSpoon x={cx+47*Math.sin(4*Math.PI*stir)} y={cy+7*Math.cos(4*Math.PI*stir)-26*(1-dip)} angle={26+15*Math.sin(4*Math.PI*stir)}/></g>{/if}
{/snippet}

{#snippet check()}
  {@const first=ease(p,.015,.22)-ease(p,.30,.42)}
  {@const again=ease(p,.69,.88)}
  {#if first>0 || again>0}
    <g transform="translate({cx+meat[11].x-171} {cy+meat[11].y-134})">{@render thermometer(.68+.22*Math.max(first,again),again>0?'74°C':'68°C')}</g>
  {/if}
  {#if p>.31 && p<.77}<g opacity={ease(p,.31,.41)-ease(p,.68,.77)}>{@render timer('1 min',ease(p,.40,.68))}</g>{/if}
{/snippet}

{#snippet taste()}
  {@const down=ease(p,.02,.18)}
  {@const up=ease(p,.22,.40)}
  {@const sample=ease(p,.15,.23)}
  {#if p<.48}
    <g transform="translate({cx+14+42*(1-down)-83*up} {cy-31*(1-down)-72*up}) rotate({-4+7*up}) scale(.81)" opacity={1-ease(p,.36,.46)}>
      {@render spoon()}<ellipse rx={sample*11.7} ry={sample*4.8} fill={redSauce} stroke="none" transform="rotate(-20)"/>
    </g>
  {/if}
  {#if p>.41 && p<.89}
    <g transform="translate(259 60) scale(.85)" opacity={ease(p,.41,.49)-ease(p,.75,.88)}>{@render vinegarFlask()}</g>
    <g opacity={ease(p,.41,.47)-ease(p,.75,.88)}>{@render powder(part(p,.43,.75),144,cy,'#99653c')}</g>
  {/if}
  {@render stirFood()}
{/snippet}

{@render burner(heat)}
<g transform="translate({cx} {cy})">{@render wok(1)}{@render surface(coat,simmer,clock)}</g>
{@render source()}{@render vegetables()}
{#if step>=15}{@render fruitAndMeat()}{/if}
{#if step===14}
  {@render stirFood()}
  {#if p>.40}<g opacity={ease(p,.40,.48)}>{@render timer('1 min',stir)}</g>{/if}
{:else if step===15}{@render pourSauce()}
{:else if step===16}
  {#if p>.39}<g opacity={ease(p,.39,.50)}>{@render timer('1–2 min',ease(p,.46,.94))}</g>{/if}
{:else if step===17}{@render check()}
{:else if step===18}{@render taste()}{/if}
{#if simmer>0}<g opacity={.54*simmer*(step===17?.6:1)}>{@render steam(111,95,clock)}</g>{/if}
