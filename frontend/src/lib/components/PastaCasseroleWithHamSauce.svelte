<svelte:options namespace="svg" />

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, stream } from './CarbonaraFood.svelte';
  import { paste, cupPour, bubbles } from './OssobucoFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { slurryBowl } from './PoultryHeartGoulashFood.svelte';
  import { seasoning as shake } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { ease, part, mix, spoon } from './ZucchiniKitchen.svelte';
  import { cream, sauce, saucepan, flake, seasoning } from './PastaCasseroleWithHamFood.svelte';

  let {step, progress: p}: {step: number; progress: number} = $props();
  const id = $props.id();
  const cx = 142, cy = 110;
  const stockColor = '#dda850';
  const broth = $derived(step===5 ? ease(p,.085,.275) : 1);
  const dairy = $derived(step===5 ? ease(p,.397,.569) : 1);
  const rolling = $derived(step===5 ? ease(p,.62,.94) : step===6 ? 1-.52*ease(p,.04,.55) : .36);
  const red = $derived(step===6 ? ease(p,.52,.9) : +(step>6));
  const slurry = $derived(step===8 ? ease(p,.27,.87) : +(step>8));
  const color = $derived(`rgb(${221+21*dairy-25*red+6*slurry} ${168+49*dairy-77*red+8*slurry} ${80+88*dairy-73*red+9*slurry})`);
  const stirring = $derived(step===6 ? part(p,.48,.96) : step===8 ? part(p,.035,.94) : 0);
  const angle = $derived(stirring*6*Math.PI);
  const reach = $derived(ease(stirring,0,.1)-ease(stirring,.9,1));
</script>

{#snippet measure(t:number, x:number, liquid:string, size:number)}
  <g transform="translate({26*ease(t,.82,1)} {-16*ease(t,.82,1)})" opacity={1-ease(t,.83,1)}>
    {@render cupPour(t,x,53,x-6,cy,liquid,1,size)}
  </g>
{/snippet}

{#snippet pasteMeasure(t:number, x:number)}
  {@const tilt = ease(t,.09,.34)}
  {@const release = ease(t,.30,.48)}
  {@const leave = ease(t,.68,.99)}
  {#if leave<1}
    <g transform="translate({x+38*leave} {61-8*(1-ease(t,0,.14))-26*leave}) rotate({48*tilt}) scale(.89)" opacity={1-leave}>
      {@render spoon()}
      {#if release<1}<g transform="translate({5*release} {-1+3*release}) scale({.59*(1-release)})">{@render paste()}</g>{/if}
    </g>
  {/if}
  {#if t>.3 && t<.61}
    {@const fall = part(t,.30,.61)}
    <g transform="translate({x+2} {mix(65,cy,fall*fall)}) scale({.6*release} {.64*release})">{@render paste()}</g>
  {/if}
{/snippet}

{#snippet dust(t:number, herb:boolean)}
  {@const x = herb ? 176 : 130}
  {@const leave = ease(t,.74,.98)}
  {@const tilt = ease(t,.07,.27)}
  {#if leave<1}
    <g transform="translate({x+27*leave} {60-19*leave}) rotate({37*tilt}) scale(.82)" opacity={1-leave}>
      {@render spoon()}
      {#if !herb}<path d="M-12 1 q0 -6 7 -8 q8 -4 15 0 q2 4 -5 7 q-8 3 -17 1Z" fill="#b74b2c" stroke="#8d402c" stroke-width="1" opacity={1-ease(t,.13,.63)} />{/if}
      {#each seasoning as s (s.i)}
        {#if t<.14+.022*s.i}<g transform="translate({9*s.x} {4*s.y-1}) rotate({s.angle})">{@render flake(s.i,herb)}</g>{/if}
      {/each}
    </g>
  {/if}
  {#each seasoning as s (s.i)}
    {@const at=.14+.022*s.i}
    {@const drop=part(t,at,at+.19)}
    {#if drop>0}<g transform="translate({mix(x+5*s.x,x+29*s.x,drop)} {mix(62+2*s.y,cy+10*s.y,drop*drop)}) rotate({s.angle+45*drop})">{@render flake(s.i,herb)}</g>{/if}
  {/each}
{/snippet}

{@render burner(cx,178,step===5 ? .68+.32*rolling : step===6 ? .74 : .40)}
<g transform="translate({cx} {cy}) scale(1.25)">{@render saucepan(id,.82*broth+.18*dairy,color)}</g>
{#if broth>0}
  <g opacity={Math.min(1,broth*3)} fill="none" stroke-width="1.6">
    <path d="M91 106 q12 -6 28 -6 M170 123 q16 -2 23 -5" stroke={red>.6 ? '#f4bd94' : '#f8dfaa'} />
  </g>
{/if}
{#if rolling>0}
  {#if step===5 || step===9}
    {#each seasoning as s (s.i)}
      {#if step===5 || s.i%4===0}
        {@const f = (p*(step===5 ? 7 : 3)+s.i*.217)%1}
        <ellipse cx={cx+61*s.x} cy={cy+12*s.y-1.6*f} rx={1.6+4*f} ry={.9+2.3*f} fill={step===5 ? '#fff0c8' : 'none'} stroke={step===5 ? '#bb945b' : '#ac6946'} stroke-width="1.4" opacity={(step===5 ? rolling : 1)*Math.sin(Math.PI*f)} />
      {/if}
    {/each}
  {:else}
    {@render bubbles(p,cx,cy,65,13,rolling)}
  {/if}
  <g transform="translate(136 91)">{@render steam(p,.9*rolling)}</g>
{/if}

{#if step===5}
  {#if p<.34}{@render measure(part(p,0,.34),139,stockColor,.87)}{/if}
  {#if p>=.32 && p<.64}{@render measure(part(p,.32,.64),153,cream,.64)}{/if}
  {@const streak = ease(p,.395,.47)-ease(p,.54,.73)}
  {#if streak>0}<path d="M147 110 q-8 3 -22 2 q-18 -4 -28 0 M149 111 q17 6 36 2" fill="none" stroke={cream} stroke-width={3.5*streak} opacity={streak} />{/if}
{:else if step===6}
  {#if p<.24}{@render pasteMeasure(part(p,0,.24),126)}{/if}
  {#if p>=.24 && p<.48}{@render pasteMeasure(part(p,.24,.48),151)}{/if}
  {#each [126,151] as x,i (x)}
    {#if p>=(i+.61)*.24 && red<1}
      <g transform="translate({x+2+11*Math.sin(angle+i)*red} {cy+2*Math.sin(angle+i)*red}) scale({.60*(1-red)})">{@render paste()}</g>
    {/if}
  {/each}
  {#if red>0 && red<1}
    <path d="M115 110 C101 103 145 99 170 105 S177 120 137 117 Q109 115 131 110 Q143 106 155 110" transform="translate({4*Math.sin(angle)} 0)" pathLength="1" stroke-dasharray="{Math.min(1,red*4)} 2" fill="none" stroke="#ba5a35" stroke-width="3.6" opacity={Math.sin(Math.PI*red)} />
  {/if}
{:else if step===8}
  {@const tip = ease(p,.09,.22)-ease(p,.69,.84)}
  {@const dry = part(p,.238,.68)}
  {@const away = ease(p,.79,.96)}
  {@const swirl = ease(p,.265,.4)-ease(p,.65,.89)}
  {#if swirl>0}<path d="M112 110 q13 7 39 5 c30 -2 36 -8 12 -9 q-22 0 -29 5" fill="none" stroke="#fae7cd" stroke-width={3.5*swirl} opacity={swirl} />{/if}
  {@render stream('M108 58 Q116 73 112 110',.202,.72,p,'#f8ecd5',5.1)}
  {#if away<1}<g transform="translate({108-20*away} {58-26*away}) rotate({40*tip}) scale(.56) translate(-71 0)" opacity={1-away}>
    {@render slurryBowl(1-dry,1,tip)}
  </g>{/if}
{:else if step===9}
  {@render clock(80,47,'1 min',ease(p,.04,.95))}
  {@const dip = ease(p,.28,.41)}
  {@const lift = ease(p,.43,.58)}
  {@const retreat = ease(p,.81,.97)}
  {@const spoonY = 83+27*dip-34*lift-22*retreat}
  {#if p>.2 && retreat<1}
    <g transform="translate({160+13*lift+26*retreat} {spoonY}) rotate(19) scale(.8)" opacity={ease(p,.2,.3)-retreat}>
      {@render spoon()}<ellipse rx={10*dip} ry={4.5*dip} transform="rotate(-20)" fill={sauce} stroke="none" />
    </g>
  {/if}
  {#if p>.54 && p<.8}
    {@const drip = part(p,.54,.80)}
    <path d="M{171} {spoonY+4} q1 5 -1 9" stroke={sauce} stroke-width="2.6" fill="none" opacity={1-drip} />
    {#each [0,.48] as at (at)}
      {@const drop = part(drip,at,at+.46)}
      {#if drop>0 && drop<1}<ellipse cx="170" cy={mix(87,cy,drop*drop)} rx="1.8" ry="2.8" fill={sauce} stroke="none" />{/if}
    {/each}
  {/if}
{:else if step===10}
  {@render shake(part(p,0,.26),'salt',113,cy,28)}
  {#if p>=.245}{@render shake(part(p,.245,.50),'pepper',159,cy,36)}{/if}
  {#if p>=.485}{@render dust(part(p,.485,.745),false)}{/if}
  {#if p>=.73}{@render dust(part(p,.73,.99),true)}{/if}
{/if}

{#if reach>0}
  <g opacity={Math.min(1,reach*2)}><WoodenSpoon x={cx+37*Math.sin(angle)+12} y={cy+8*Math.cos(angle)-31*(1-reach)} angle={29+14*Math.sin(angle)} /></g>
{/if}
