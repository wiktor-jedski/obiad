<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { olive } from './AjiFood.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { pourCup } from './SweetAndSourChickenFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { riceLayer, joint, tops, wedge, citrus, olives } from './ChickenBasquaiseFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const tray=[[50,40],[91,38],[53,54],[96,52]];
  const simmerSites=[[104,88],[192,85],[165,103]];
</script>

{#snippet wine(t:number)}
  {@const tilt=ease(t,.05,.22)-ease(t,.75,.93)}
  {@const head=part(t,.23,.33)}
  {@const tail=part(t,.69,.79)}
  {#if head>tail}<path d="M{mix(194,177,tail)} {mix(56,96,tail)} L{mix(194,177,head)} {mix(56,96,head)}" stroke="#f1dda4" stroke-width="4" fill="none"/>{/if}
  <g transform="translate({194+90*ease(t,.81,1)} {56-23*(1-tilt)}) rotate({-114*tilt}) scale(.72)" opacity={1-ease(t,.83,1)}>
    <path d="M-5 0 h10 v22 q0 6 6 10 q7 5 7 11 v47 q0 6 -5 6 h-26 q-5 0 -5 -6 v-47 q0 -6 7 -11 q6 -4 6 -10Z" fill="#71845c" stroke="#45563e" stroke-width="2.2"/>
    <path d="M-5 4 h10 M-13 40 v10" stroke="#b8c89c" stroke-width="2.4"/><path d="M-17 53 q17 3 34 0 v29 q-17 4 -34 0Z" fill="#ece7c7" stroke="#a99c77" stroke-width="1.3"/>
    <g fill="#a7a681" stroke="#73774e" stroke-width="1"><circle cx="-4" cy="64" r="3"/><circle cx="2" cy="64" r="3"/><circle cx="-2" cy="69" r="3"/><circle cx="3" cy="69" r="2.7"/><circle cy="73" r="2.8"/><path d="M-1 61 q2 -6 8 -5 q-1 5 -8 5Z" fill="#7c8b59"/></g>
    <path d="M-6 0 h12 v4 h-12Z" fill="#b2af84" stroke="#666e4f" stroke-width="1"/>
  </g>
{/snippet}

{#snippet liquids()}
  {@const stock=part(p,.015,.48)}
  {@const white=part(p,.47,.97)}
  {@const level=.7*ease(stock,.32,.76)+.3*ease(white,.33,.79)}
  {@render burner(160,177,.67)}
  {@render riceLayer(0,level,0)}
  {#if stock<1}{@render pourCup(stock,118,53,145,93,'#d7ad60',1,.67)}{/if}
  {#if p>=.47}<g opacity={ease(p,.47,.52)}>{@render wine(white)}</g>{/if}
{/snippet}

{#snippet gentleBubbles()}
  {#each simmerSites as site,i (site)}
    {@const f=(p*3+i*.37)%1}
    <g transform="translate({site[0]} {site[1]}) scale({.77+f*.42})" opacity={.88-.42*f}>
      <path d="M-4 0 Q-3 -5 0 -4 Q4 -4 4 0 Q1 2 -4 0Z" fill="#d89c5b" stroke="#f8d8a4" stroke-width="1.35"/>
    </g>
  {/each}
{/snippet}

{#snippet simmer()}
  {@const lower=ease(p,.42,.68)}
  {@render burner(160,177,.97-.68*lower)}
  {@render riceLayer(0,1,0)}
  {@render bubbles(p,160,93,84,17,ease(p,.02,.28)*(1-lower))}
  {#if lower>0}<g opacity={lower}>{@render gentleBubbles()}</g>{/if}
  <g transform="translate(266 155)">
    <path d="M-18 7 a20 20 0 1 1 35 -1" fill="none" stroke="#a79a87" stroke-width="2"/><path d="m-15 -11 2.7 2 m13 -9 v3 m16 6 -3 1.5" stroke="#786d5e" stroke-width="1.7"/>
    <circle r="13" fill="#777977" stroke="#494742"/><circle r="9.8" fill="#999b93" stroke="none"/>
    <path d="M0 -1 v-9" transform="rotate({68-121*lower})" stroke="#fff0c8" stroke-width="3.2"/>
  </g>
  <g opacity={.57*ease(p,.16,.43)}>{@render steam(196,74,p)}</g>
{/snippet}

{#snippet submerge()}
  {@const contact=ease(p,.08,.37)-ease(p,.71,.95)}
  {@const press=ease(p,.36,.68)}
  {@render burner(160,177,.29)}
  {@render riceLayer(0,1,press)}
  {#if press>0}<g opacity={ease(p,.34,.45)-ease(p,.73,.96)} fill="none" stroke="#e9b879" stroke-width="1.6"><ellipse cx="140" cy="96" rx={14+14*press} ry={2+3.3*press}/><path d="M110 97 q3 4 14 5 m37 -12 7 2"/></g>{/if}
  <g opacity={1-ease(p,.89,.98)}><WoodenSpoon x={149+7*(1-contact)-15*press} y={94-33*(1-contact)+7*press} angle={42-15*contact}/></g>
  {@render gentleBubbles()}
{/snippet}

{#snippet assemble()}
  {@render burner(160,177,.29)}
  {@render riceLayer(0,1,1)}
  {@const gone=ease(p,.51,.64)}
  {#if gone<1}<g transform="translate({74-136*gone} {46-18*gone}) scale(.71 .84)">{@render plate()}{@render towel(.92)}</g>{/if}
  {#each [0,1] as kind (kind)}
    {@const count=kind?olives.length:citrus.length}
    {@const f=kind?part(p,.76,.98):part(p,.57,.80)}
    {@const side=-1}
    {@const cx=kind?254:179}
    {@const k=.48}
    {@const angle=side*42*(ease(f,.03,.29)-ease(f,.79,.96))}
    {@const r=angle*Math.PI/180}
    {@const lip=side*60*k}
    {@const bx=cx+lip-Math.cos(r)*lip+50*ease(f,.80,1)}
    {@const by=38-Math.sin(r)*lip-53*ease(f,.80,1)}
    {#if f<1}<g transform="translate({bx} {by}) rotate({angle}) scale({k})">{@render bowl()}</g>{/if}
    {#each (kind?olives:citrus) as pos,i (pos)}
      {@const slide=ease(f,.10,.34+i*.013)}
      {@const fall=ease(f,.28+i*.014,.63+i*.014)}
      {@const dx=mix(((i%4)-1.5)*12,lip,slide)}
      {@const dy=((i/4|0)-1)*4*(1-slide)}
      {@const x=mix(bx+dx*Math.cos(r)-dy*Math.sin(r),pos[0],fall)}
      {@const y=mix(by+dx*Math.sin(r)+dy*Math.cos(r),pos[1],fall*fall)}
      <g transform="translate({x} {y}) rotate({kind?i*37:pos[2]}) scale({kind?.52:.59})">{#if kind}{@render olive()}{:else}{@render wedge()}{/if}</g>
    {/each}
  {/each}
  {#each tops as j,i (j)}
    {@const f=part(p,.01+i*.136,.152+i*.136)}
    {@const move=ease(f,.16,.84)}
    {@const grasp=ease(f,0,.19)-ease(f,.83,1)}
    {@const x=mix(tray[i][0],j.x,move)}
    {@const y=mix(tray[i][1],j.y,move)-17*Math.sin(move*Math.PI)}
    <g transform="translate({x} {y}) rotate({j.a*move}) scale(.78)">{@render joint(id,i,1,1,0)}</g>
    {#if f>0 && f<1}<g transform="translate({x} {y-7*(1-grasp)}) rotate(20) scale(.68)" opacity={Math.min(1,grasp*4)}>{@render tongs(1-grasp)}</g>{/if}
  {/each}
{/snippet}
{#if step===13}{@render liquids()}{:else if step===14}{@render simmer()}{:else if step===15}{@render submerge()}{:else if step===16}{@render assemble()}{/if}
