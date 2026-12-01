<svelte:options namespace="svg" />
<script lang="ts">
  import { burner } from './CarbonaraFood.svelte';
  import { spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { cover } from './BeefMandiFood.svelte';
  import { pot } from './OssobucoFood.svelte';
  import { patio, foil, coal } from './ChickenMandiCharcoal.svelte';
  import { ricePot, minutes } from './ChickenMandiFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const cx=120, cy=117, size=.78, cupY=cy-4;
</script>

{#snippet fire(heat:number)}
  <g transform="translate(251 145) scale(.60)">{@render burner(0,0,heat)}</g>
{/snippet}
{#snippet ember(hot:number)}
  {@render coal(hot)}
  <g opacity={hot}>
    <path d="M-9 .7 l3 -4 3.2 .3 3.1 -3.4 3.1 1.5 3.9 -1.2 -1.1 4.1 -3 1 -2.8 -1.6 -2.8 2.8 -4.1 -.7 -1.8 2Z" fill="#d6512c" stroke="none"/>
    <path d="m-7 1.4 2.7 -3.1 3.3 .8 2.2 -3.2 m1.9 1.1 3.1 1.4 1.8 -1" stroke="#ffac56" fill="none" stroke-width="1.5"/>
  </g>
{/snippet}
{#snippet haze(x:number,y:number,n:number,t:number,steam=false)}
  {#if n>0}<g transform="translate({x} {y})" opacity={n} fill="none" stroke-linecap="round">
    {#each [-5,1,6] as dx,i (dx)}
      {@const wave=4*Math.sin(t*22+i)}
      <path d="M{dx} -4 q{-8+wave} -6 0 -13 t{2+wave} -12 q{-6-wave} -7 -1 -15" stroke={steam?'#dce8df':'#8c877f'} stroke-width={steam?2.3:4.7} opacity=".65"/>
      <path d="M{dx} -4 q{-8+wave} -6 0 -13 t{2+wave} -12 q{-6-wave} -7 -1 -15" stroke="#f4f2e7" stroke-width="1.8"/>
    {/each}
  </g>{/if}
{/snippet}
{#snippet outside(closed:number)}
  <g transform="translate({cx} {cy}) scale({size}) translate(-160 -93)">{@render ricePot(id,closed)}</g>
{/snippet}
{#snippet lid(closed:number)}
  <g transform="translate({cx} {cy}) scale({size}) translate(-160 -93)">{@render cover(closed,-1)}</g>
{/snippet}

{#snippet heatCoal()}
  {@const close=ease(p,.02,.15)}
  {@const walk=ease(p,.16,.51)}
  {@const coalDown=ease(p,.50,.66)}
  {@const hot=ease(p,.65,.95)}
  {@const release=ease(p,.91,.985)}
  {@const x=251+18*(1-coalDown)}
  {@const y=136-39*(1-coalDown)}
  <g transform="translate({320*(1-walk)} 0)">{@render patio()}{@render fire((ease(p,.46,.56)-ease(p,.93,1))*.97)}</g>
  {#if walk<1}<g transform="translate({-325*walk} 0)">{@render burner(160,180,.2*(1-close))}</g>{/if}
  <g transform="translate({mix(160,cx,walk)} {mix(93,cy,walk)-22*Math.sin(walk*Math.PI)}) scale({mix(1,size,walk)}) translate(-160 -93)">{@render ricePot(id,close)}</g>
  {#if p>.45}<g opacity={ease(p,.45,.5)}>
    <g transform="translate({x} {y}) scale(1.13)">{@render ember(hot)}</g>
    {#if release<1}<g opacity={1-release} transform="translate({x+23*release} {y-2-29*release}) scale(.81)">{@render tongs(.46+.8*release)}</g>{/if}
  </g>{/if}
{/snippet}

{#snippet placeCup()}
  {@const opening=ease(p,.01,.17)}
  {@const pick=ease(p,.16,.244)}
  {@const place=ease(p,.245,.44)}
  {@const seek=ease(p,.46,.60)}
  {@const carry=ease(p,.65,.87)}
  {@const release=ease(p,.88,.99)}
  {@const fx=mix(211,cx,place)}
  {@const fy=mix(159,cupY,place)-34*Math.sin(place*Math.PI)}
  {@const x=mix(251,cx,carry)}
  {@const y=mix(136,cupY-4,carry)-45*Math.sin(carry*Math.PI)}
  {@render patio()}{@render fire(0)}{@render outside(0)}
  <g transform="translate({fx} {fy}) scale(.68)">{@render foil()}</g>
  <g transform="translate({x} {y}) scale(1.13)">{@render ember(1)}</g>
  {@render lid(1-opening)}
  {#if pick>0 && release<1}
    {@const jawX=mix(fx+16*(1-pick),x,seek)+21*release}
    {@const jawY=mix(fy-1-26*(1-pick),y-1,seek)-32*Math.sin(Math.PI*seek)-25*release}
    {@const open=mix(1.38-.36*pick,.46,ease(p,.60,.65))+.6*Math.sin(Math.PI*seek)+.7*release}
    <g opacity={ease(p,.16,.19)*(1-release)} transform="translate({jawX} {jawY}) scale(.88)">{@render tongs(open)}</g>
  {/if}
{/snippet}

{#snippet smoke()}
  {@const tip=ease(p,.035,.15)}
  {@const drain=ease(p,.13,.255)}
  {@const out=ease(p,.245,.34)}
  {@const closed=ease(p,.26,.41)}
  {@render patio()}{@render outside(0)}
  <g transform="translate({cx} {cupY}) scale(.68)">{@render foil()}</g>
  <g transform="translate({cx} {cupY-4}) scale(1.13)">{@render ember(1)}</g>
  {#if out<1}<g opacity={1-out} transform="translate({cx+6+30*out} {cupY-45-24*out}) rotate({-42*tip}) scale(.75)">
    {@render spoon()}<ellipse rx={10*(1-drain)} ry={4.6*(1-drain)} transform="rotate(-20)" fill="#e6be5e" stroke="none"/>
  </g>{/if}
  {#each [0,1,2] as i (i)}
    {@const drop=part(p,.12+.043*i,.202+.043*i)}
    {#if drop>0 && drop<1}<path d="M0 -3 q-3.4 4 0 5.2 q3 -.2 0 -5.2Z" transform="translate({cx+1} {mix(cupY-41,cupY-7,drop*drop)})" fill="#ecc951" stroke="#bd9b49" stroke-width=".8"/>{/if}
  {/each}
  {@render haze(cx,cupY-8,(ease(p,.202,.26)-ease(p,.32,.412)),p)}
  {@render lid(closed)}
  {#if p>.39}<g opacity={ease(p,.39,.45)}>{@render minutes(250,79,'5–10 min',part(p,.42,.98),.97)}</g>{/if}
{/snippet}

{#snippet extinguish()}
  {@const open=ease(p,.02,.20)}
  {@const reach=ease(p,.19,.32)}
  {@const carry=ease(p,.34,.65)}
  {@const tip=ease(p,.655,.75)-ease(p,.846,.93)}
  {@const fall=part(p,.724,.815)}
  {@const cool=ease(p,.81,.97)}
  {@const cupX=mix(cx,246,carry)}
  {@const cupHeight=mix(cupY,94,carry)-34*Math.sin(Math.PI*carry)}
  {@const a=53*tip*Math.PI/180}
  {@const slide=ease(p,.68,.73)}
  {@const x0=cupX+(10*slide)*Math.cos(a)+4*Math.sin(a)}
  {@const y0=cupHeight+(10*slide)*Math.sin(a)-4*Math.cos(a)}
  {@const x=mix(x0,258,fall)}
  {@const y=mix(y0,142,fall*fall)}
  {@render patio()}{@render outside(0)}
  <g transform="translate(254 137) scale(.45) translate(-160 -93)">{@render pot('#9dbec2')}</g>
  <ellipse cx="254" cy="137" rx="41" ry="9" fill="#a8cdd0" stroke="none"/>
  <path d="M220 137 q6 -3 12 -3 m39 7 11 -3" fill="none" stroke="#e1eae0" stroke-width="1.2"/>
  <g transform="translate({cupX} {cupHeight}) rotate({53*tip}) scale(.68)">{@render foil()}</g>
  <g transform="translate({x} {y}) rotate({31*fall}) scale(1.13)" opacity={1-.50*cool}>{@render ember(1-cool)}</g>
  {#if cool>0}<ellipse cx="259" cy="141" rx={6+11*cool} ry={2+2.4*cool} fill="none" stroke="#e1ece0" stroke-width="1.5" opacity={1-.52*cool}/>{/if}
  {@render haze(x,y-5,.40*open*(1-fall),p)}
  {@render haze(258,137,ease(p,.80,.85)-ease(p,.87,.99),p,true)}
  {@render lid(1-open)}
  {#if reach>0}<g opacity={ease(p,.19,.24)} transform="translate({cupX+14*(1-reach)} {cupHeight-1-29*(1-reach)}) rotate({17*tip}) scale(.89)">{@render tongs(.92+.65*(1-reach))}</g>{/if}
{/snippet}
{#if step===17}{@render heatCoal()}{:else if step===18}{@render placeCup()}{:else if step===19}{@render smoke()}{:else if step===20}{@render extinguish()}{/if}
