<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { pistoOil } from './PistoPan.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { sliver } from './GambasAlAjilloPot.svelte';
  import { meat } from './PrawnFennelBisqueFood.svelte';
  import { garnish as parsley } from './PotatoSaladFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { ease, mix, part, spoon } from './ZucchiniKitchen.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const cloves = sites(21);
  const prawns = [[-44,-15,-9],[-3,-16,174],[39,-14,8],[-68,0,160],[-23,0,2],[23,1,175],[67,2,16],[-44,16,7],[-3,16,168],[41,17,-13]];
  const leaves = sites(prawns.length * 2);
  const tau = 2*Math.PI;
  const sherry = '#c69250';
  const load = $derived(step === 4 ? part(p,0,.62) : step === 5 ? part(p,0,.41) : 1);
  const dish = $derived({ x:151, y:58+44*ease(load,.02,.34), r:85, s:.83 });
  const spread = $derived(step === 4 ? ease(load,.42,.90) : 1);
  const stir = $derived(step === 4 ? 0 : step === 5 ? part(p,.44,.89) : 1);
  const dose = $derived(step === 6 ? 2*part(p,.015,.64) : step === 7 ? 2 : 0);
  const firstWine = $derived(ease(dose,.62,.82));
  const secondWine = $derived(ease(dose,1.62,1.82));
  const wine = $derived((firstWine+secondWine)/2);
  const reduced = $derived(step === 6 ? ease(p,.64,.94) : step === 7 ? 1 : 0);
  const cooked = $derived(step === 5 ? .52*ease(p,.49,.95) : step === 6 ? .52+.48*ease(p,.23,.95) : step === 7 ? 1 : 0);
  const scatter = $derived(step === 7 ? part(p,0,.39) : 0);
  const herbDish = $derived({x:149,y:55+20*ease(scatter,.02,.34),r:85,s:.60});
  const lift = $derived(step === 7 ? ease(p,.40,.58) : 0);
  const serve = $derived(step === 7 ? part(p,.57,.94) : 0);
  const retreat = $derived(step === 7 ? ease(p,.90,.995) : 0);
  const lip = $derived({x:49+110*lift,y:120-21*lift-22*Math.sin(Math.PI*lift)+18*ease(serve,.02,.34),s:1-.43*lift,r:-97});
  const drain = $derived(ease(serve,.21,.76));

  // Each morsel moves as the spoon sweeps past its position on the oval pan surface.
  function pose(x:number, y:number, i:number, isPrawn:boolean) {
    const dx = x, dy = y*3.4;
    const start = (Math.atan2(dy,dx)+Math.PI)/(tau+1.4);
    const push = ease(stir,start,start+.15);
    const a = .40*push;
    x = dx*Math.cos(a)-dy*Math.sin(a);
    y = (dx*Math.sin(a)+dy*Math.cos(a))/3.4;
    if (step === 7) {
      const pos = transfer(serve,lip,x,y,160+.99*x,137+.92*y,i);
      return {x:pos.x,y:pos.y,turn:pos.turn+10*push,scale:mix(lip.s,1.04,pos.fall)};
    }
    if ((step === 4 && !isPrawn) || (step === 5 && isPrawn)) {
      const pos = transfer(load,dish,dx*.85,dy*.19,146+x,120+y,i);
      return {x:pos.x,y:pos.y,turn:pos.turn+10*push,scale:mix(.71,1,pos.fall)};
    }
    return {x:146+x,y:120+y,turn:10*push,scale:1};
  }
</script>

{#snippet liquid()}
  <g transform="translate({-96*drain} 0) scale({1-drain} {Math.sqrt(1-drain)})">
    <g transform="translate({7*(1-spread)} {-5*(1-spread)}) scale({1+.34*spread} {1+.98*spread}) translate(-153 -115)">{@render pistoOil(1)}</g>
    {#if wine>0}
      <g transform="translate({16*(1-wine)} 0) scale({Math.sqrt(wine)*(1-.09*reduced)} {Math.sqrt(wine)*(1-.18*reduced)})">
        <ellipse rx="91" ry="26" fill="#d5ab70" stroke="#b08b50" stroke-width="1.3" />
        <path d="M-77 -7 q8 -5 22 -6 M30 19 q17 -.7 29 -5 M53 -14 l7 1" stroke="#fbe3ab" stroke-width="2" fill="none" />
      </g>
    {/if}
  </g>
{/snippet}

{#snippet shrimp()}
  {#if cooked<1}{@render meat(0,true)}{/if}
  {#if cooked>0}<g mask={cooked<1?`url(#${id}-setting)`:undefined}>{@render meat(1,true)}</g>{/if}
{/snippet}

{#snippet jet(x:number,y:number,tx:number,ty:number,t:number,from:number,to:number,width:number)}
  {@const head=part(t,from,from+.065)}
  {@const tail=part(t,to,to+.065)}
  {#if head>tail}<path d="M{x} {y} Q{tx} {y+8} {tx} {ty}" fill="none" stroke={sherry} stroke-width={width} pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
{/snippet}

{#snippet measureSherry()}
  {@const f=dose-Math.min(1,Math.floor(dose))}
  {@const bottleTilt=ease(f,.0,.13)-ease(f,.35,.47)}
  {@const carry=ease(f,.40,.55)-ease(f,.87,.99)}
  {@const tip=ease(f,.51,.63)-ease(f,.80,.88)}
  {@const level=ease(f,.16,.37)-ease(f,.59,.79)}
  {@const sy=75+2*carry}
  {@const sx=121+52*carry}
  {@const exit=ease(p,.62,.70)}
  {#if exit<1}
    {@render jet(119,52,121,75,f,.115,.305,3.2)}
    <!-- The wine bottle pivots on the same narrow mouth as the shared Basquaise wine drawing. -->
    <g transform="translate({98+21*bottleTilt-68*exit} {26+26*bottleTilt-15*exit}) rotate({-116*bottleTilt}) scale(.70)" opacity={1-exit}>
      <path d="M-5 0h10v22q0 6 6 10q7 5 7 11v47q0 6 -5 6h-26q-5 0 -5 -6v-47q0 -6 7 -11q6 -4 6 -10Z" fill="#69754e" stroke="#444d38" stroke-width="2.2"/>
      <path d="M-5 5h10v12H-5Z" fill="#a25a48" stroke="#704a39" stroke-width="1.3"/>
      <path d="M-13 40v10" stroke="#b8c89c" stroke-width="2.4"/><path d="M-17 53q17 3 34 0v29q-17 4 -34 0Z" fill="#f1e5c4" stroke="#a99c77" stroke-width="1.3"/>
      <path d="M-11 60h22m-21 17h20" stroke="#b99863" stroke-width="1.3"/><text y="72" text-anchor="middle" fill="#734736" stroke="none" font-family="serif" font-size="10" font-weight="bold">FINO</text>
      <path d="M-6 0h12v4h-12Z" fill="#908563" stroke="#55563d" stroke-width="1"/>
    </g>
    {@render jet(sx-11,sy+6,162,120,f,.56,.76,3.9)}
    <g transform="translate({sx+69*exit} {sy-30*exit}) rotate({-43*tip}) scale(.88)" opacity={1-exit}>
      {@render spoon()}
      {#if level>0}<ellipse cx={-3*tip} rx={10.9*Math.sqrt(level)} ry={4.5*level} transform="rotate(-21)" fill={sherry} stroke="#aa7b47" stroke-width=".65"/>{/if}
    </g>
  {/if}
{/snippet}

<defs>
  <radialGradient id="{id}-center"><stop offset="0.64" stop-color="black"/><stop offset="1" stop-color="white"/></radialGradient>
  <mask id="{id}-setting" maskUnits="userSpaceOnUse" x="-38" y="-29" width="77" height="58">
    <rect x="-38" y="-29" width="77" height="58" fill="white"/>
    <ellipse cx="-11" cy="-7" rx={67*(1-cooked)} ry={47*(1-cooked)} fill="url(#{id}-center)"/>
  </mask>
</defs>

{#if lift<.5}<g opacity={1-ease(lift,0,.5)}>{@render burner(146,169,.8*(1-lift))}</g>{/if}
{#if lift>.5}
  <g transform="translate(160 137)" opacity={ease(lift,.5,.9)}>
    <g transform="scale(1.43 1.65)">{@render plate()}</g>
    {#if drain>0}<g transform="scale({Math.sqrt(drain)})"><ellipse rx="86" ry="22" fill="#d8af73" stroke="#ba945d" stroke-width="1.4"/><path d="M-74 -6 q8 -5 19 -6 M34 17 l14 -2" fill="none" stroke="#fbe3ab"/></g>{/if}
  </g>
{/if}
{#if retreat<1}
  <g transform="translate({8*retreat} {-4*retreat}) {tipped(serve,lip)}" opacity={1-retreat}>
    <g transform="translate(-146 -120)"><Skillet metalHandle /></g>
    {#if drain<1}{@render liquid()}{/if}
    {#if lift===0}{@render bubbles(p,0,0,81,18,(step===4?.72*ease(load,.54,.91):.74)*(1+wine*.25))}{/if}
  </g>
{/if}
{#if serve>0}{@render jet(lip.x,lip.y,160,137,serve,.15,.71,5.3)}{/if}

{#if step===4 && load<1}<g transform={tipped(load,dish)} opacity={1-ease(load,.81,1)}>{@render plate()}</g>{/if}
{#each cloves as c (c.i)}
  {@const pos=pose(c.x*77,c.y*20,c.i,false)}
  <g transform="translate({pos.x} {pos.y}) rotate({c.angle+82+pos.turn}) scale({pos.scale*.49})">{@render sliver(.31*spread)}</g>
{/each}
{#if step===5 && load<1}<g transform={tipped(load,dish)} opacity={1-ease(load,.81,1)}>{@render plate()}</g>{/if}
{#if step>=5}
  {#each prawns as prawn,i (prawn)}
    {@const pos=pose(prawn[0],prawn[1],i,true)}
    <g transform="translate({pos.x} {pos.y}) rotate({prawn[2]+pos.turn}) scale({.68*pos.scale} {.51*pos.scale})">{@render shrimp()}</g>
  {/each}
{/if}
{#if step===5}
  {@const down=ease(p,.39,.45)-ease(p,.89,.965)}
  {@const theta=-Math.PI+stir*(tau+1.4)}
  {#if down>0}<g opacity={Math.min(1,down*3)}><WoodenSpoon x={146+56*Math.cos(theta)} y={120+15*Math.sin(theta)-38*(1-down)} angle={23+14*Math.cos(theta)}/></g>{/if}
  <g opacity={ease(p,.41,.53)}>{@render clock(263,48,'~2 min',stir)}</g>
{:else if step===6}
  {@render measureSherry()}
{:else if step===7}
  {#if scatter<1}<g transform={tipped(scatter,herbDish)} opacity={1-ease(scatter,.82,1)}>{@render plate()}</g>{/if}
  {#each leaves as leaf (leaf.i)}
    {@const i=Math.floor(leaf.i/2)}
    {@const f=prawns[i]}
    {@const pos=pose(f[0],f[1],i,true)}
    {@const a=(f[2]+pos.turn)*Math.PI/180}
    {@const lx=(leaf.i%2?7:-13)*.68*pos.scale}
    {@const ly=(leaf.i%2?-6:-7)*.51*pos.scale}
    {@const targetX=pos.x+lx*Math.cos(a)-ly*Math.sin(a)}
    {@const targetY=pos.y+lx*Math.sin(a)+ly*Math.cos(a)}
    {@const h=transfer(scatter,herbDish,leaf.x*57,leaf.y*12,targetX,targetY,leaf.i)}
    <g transform="translate({h.x} {h.y}) rotate({leaf.angle+h.turn+pos.turn}) scale({.50*pos.scale})">{@render parsley(1)}</g>
  {/each}
{/if}
<g opacity={step===4?.42*ease(load,.66,1):step===6?.50+.30*wine:.46*(1-lift)}>{@render steam(200,94,p)}</g>
{#if drain>0}<g opacity={.42*drain}>{@render steam(189,113,p)}</g>{/if}
