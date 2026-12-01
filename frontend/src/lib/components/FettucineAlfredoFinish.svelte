<svelte:options namespace="svg" />

<script lang="ts">
  import { burner, measuringCup } from './CarbonaraFood.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { mill } from './IrishStewFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { crumb, grated, nest, portions, sauce, spatula, water } from './FettucineAlfredoFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const herbs = sites(14);
  const course = [[221,107],[104,149]];
  const table = [[225,119],[86,128]];
  const pepperTargets = [[112,117],[127,125],[142,118],[159,121],[172,125]];
</script>

<!-- The head slides below the near ribbons, carries them up and over, then releases them. -->
{#snippet panContents(turns:number, coat:number, gloss:number, head:number, wet=0)}
  {@const a = turns*2*Math.PI}
  {@const sweep = Math.sin(a)}
  {@const toolX = -33*Math.cos(a)}
  {@const toolY = 3-13*Math.abs(sweep)-27*(1-head)}
  {@render saucepan(id,.95,sauce)}
  {#if wet>0}
    <ellipse cx="-13" cy="2" rx={45*Math.sqrt(wet)} ry={11*Math.sqrt(wet)} fill={water} stroke="#b6c8ba" stroke-width="1" />
    <path d="M-44 4 Q-34 9 -21 8" fill="none" stroke="#f9fcdf" stroke-width="1.7" opacity={wet} />
  {/if}
  {#if head>0}<g opacity={head}>{@render spatula(toolX,toolY,31+14*sweep)}</g>{/if}
  {#each portions as side (side)}
    {@const lift = Math.max(0,-side*sweep)*head}
    <g transform="translate({side*(24-11*lift)} {1.5*side-11*lift}) rotate({-14*side*lift}) scale({.78-.05*lift} {.70+.38*lift})">{@render nest(coat,gloss,side>0)}</g>
  {/each}
  {#each grated as s (s.i)}
    {@const spice = s.i%8===1 || s.i%8===5}
    {#if coat<1 || spice}
      <g transform="translate({(47.7*s.x+5*coat*Math.sin(s.i))*(1-.09*head*Math.abs(sweep))} {9.2*s.y-4.6*(1-s.x*s.x)-.9-5*head*Math.max(0,-Math.sign(s.x)*sweep)}) rotate({s.angle+19*coat}) scale({.70*(spice ? 1 : 1-.64*coat)})" opacity={spice ? 1 : 1-coat}>{@render crumb(s.i)}</g>
    {/if}
  {/each}
{/snippet}

{#snippet fold()}
  {@const head = 1-ease(p,.89,.98)}
  {@render burner(141,178,.46)}
  <g transform="translate(141 119) scale(1.09)">{@render panContents(1.5*part(p,.12,.89),ease(p,.15,.87),.45+.22*ease(p,.20,.89),head)}</g>
  <g transform="translate(129 97)">{@render steam(p,.56)}</g>
{/snippet}

{#snippet loosen()}
  {@const time = part(p,.025,.79)*3}
  {@const k = Math.min(2,Math.floor(time))}
  {@const f = time-k}
  {@const dip = ease(f,.025,.17)}
  {@const take = ease(f,.23,.54)}
  {@const tip = ease(f,.54,.64)-ease(f,.77,.84)}
  {@const empty = ease(f,.62,.75)}
  {@const back = ease(f,.80,1)}
  {@const leave = ease(p,.77,.86)}
  {@const cx = 50}
  {@const cy = 132}
  {@const tx = 178}
  {@const sx = mix(cx,tx-24,take-back)}
  {@const sy = cy-35+(30+5*k)*dip-(60+5*k)*take-22*Math.sin(Math.PI*take)+30*back-22*Math.sin(Math.PI*back)-28*leave}
  {@const pool = Math.min(1,.34*(k+empty)*(1-ease(p,.75,.98))+.58*(ease(f,.63,.77)-ease(f,.78,1)))}
  {@const head = ease(p,.12,.23)-ease(p,.91,.99)}
  {@render burner(tx,175,.42)}
  <g transform="translate({tx} 120)">{@render panContents(2*part(p,.11,.93),1,.55+.45*ease(p,.18,.96),head,pool)}</g>
  <g transform="translate({cx} {cy}) scale(.98)">{@render measuringCup(.59-.12*(k+ease(f,.18,.28)),water)}</g>
  {#if leave<1}
    {@const flow = ease(f,.60,.65)-ease(f,.735,.78)}
    {#if flow>0}<path d="M{sx-8} {sy+8} Q{sx-18} {sy+17} {tx-30} 122" stroke="#b0cdca" stroke-width={3.5*flow} fill="none" />{/if}
    <g transform="translate({sx} {sy}) rotate({-42*tip-8}) scale(.83)" opacity={1-leave}>
      {@render spoon()}<ellipse rx="11" ry="4.7" transform="rotate(-20)" fill={water} stroke="#94b3aa" stroke-width=".8" opacity={ease(f,.16,.23)-empty} />
    </g>
  {/if}
  <g transform="translate(169 98)">{@render steam(p,.62)}</g>
{/snippet}

{#snippet taste()}
  {@const dip = ease(p,.07,.29)}
  {@const lift = ease(p,.31,.57)}
  {@const away = ease(p,.48,.60)}
  {@const x = 181-17*dip+72*lift}
  {@const y = 81+39*dip-92*lift}
  {@render burner(141,178,.35)}
  <g transform="translate(141 119) scale(1.09)">{@render panContents(0,1,1,0)}</g>
  <g transform="translate(120 97)">{@render steam(p,.48)}</g>
  {#if away<1}<g transform="translate({x} {y}) rotate({9+14*lift}) scale(.91)" opacity={1-away}>
    {@render spoon()}
    <g opacity={ease(p,.23,.31)} transform="rotate(-21)"><ellipse rx="11.5" ry="5.1" fill={sauce} stroke="#c9b991" stroke-width=".9" /><path d="M-7 0 q3 -3 9 -2" fill="none" stroke="#fffcee" stroke-width="1.6" /><circle cx="5" cy="1" r=".95" fill="#54452f" stroke="none" /></g>
  </g>{/if}
  {@render mill(part(p,.59,.97),147,71,118,28,pepperTargets)}
{/snippet}

{#snippet serve()}
  {@const clear = ease(p,.61,.77)}
  {@const time = part(p,.035,.61)*2}
  {@const garnish = part(p,.74,.98)*2}
  {@const n = Math.min(1,Math.floor(garnish))}
  {@const gf = garnish-n}
  {@const shift = ease(garnish,.76,1.04)}
  {@const lipX = mix(table[0][0],table[1][0],shift)-8}
  {@const lipY = mix(table[0][1],table[1][1],shift)-46}
  {@const herbIn = ease(p,.69,.76)}
  {@const herbOut = ease(p,.964,1)}
  <g transform="translate({72-13*clear} {87-12*clear}) scale(.69)" opacity={1-clear}>{@render saucepan(id,.65*(1-time/2),sauce)}</g>
  {#each course as loc,i (loc)}
    <g transform="translate({mix(loc[0],table[i][0],clear)} {mix(loc[1],table[i][1],clear)}) scale({.86+.11*clear})">{@render bowl()}<g transform="translate(0 -14)">{@render steam(p,.30+.32*ease(time,i+.5,i+.83))}</g></g>
  {/each}
  {#each portions as side,i (side)}
    {@const f = part(time-i)}
    {@const grip = ease(f,.02,.22)}
    {@const move = ease(f,.23,.73)}
    {@const open = ease(f,.73,.96)}
    {@const stretch = Math.sin(Math.PI*move)}
    {@const x = mix(72+side*16.5,mix(course[i][0],table[i][0],clear),move)}
    {@const y = mix(87+side,mix(course[i][1],table[i][1],clear)-4,move)-25*stretch}
    {@const size = mix(.54,1.12+.10*clear,move)}
    <g transform="translate({x} {y}) rotate({side*10*stretch}) scale({size*(1-.27*stretch)} {size*(.92+.84*stretch)})">
      {@render nest(1,1,side>0)}
      {#each herbs as s (s.i)}{#if s.i%2===0}<circle cx={25*s.x} cy={8*s.y} r=".96" fill="#67513a" stroke="none" />{/if}{/each}
    </g>
    {#if time>i && time<i+.99}<g transform="translate({x+8*(1-grip)+10*open} {y-5-26*(1-grip)-25*open}) scale(.87)" opacity={ease(f,0,.12)-ease(f,.85,.98)}>{@render tongs(1-grip+open)}</g>{/if}
  {/each}
  {#if herbIn>0}
    {@const tip = 37*(ease(gf,.04,.20)-ease(gf,.74,.89))}
    {#if herbOut<1}<g transform="translate({lipX} {lipY-24*(1-herbIn)-29*herbOut}) rotate({tip}) translate(-21 0) scale(.30)" opacity={herbIn-herbOut}>{@render bowl()}</g>{/if}
    {#each course as loc,i (loc)}
      {#each herbs as s (s.i)}
        {@const at = i+.23+.021*s.i}
        {@const slide = ease(garnish,at-.14,at)}
        {@const fall = part(garnish,at,at+.18)}
        {@const dx = (-21+12*s.x)*(1-slide)}
        {@const dy = (2*s.y)*(1-slide)}
        {@const a = tip*Math.PI/180}
        <g transform="translate({mix(lipX+dx*Math.cos(a)-dy*Math.sin(a),table[i][0]+29*s.x,fall)} {mix(lipY+dx*Math.sin(a)+dy*Math.cos(a)-24*(1-herbIn),table[i][1]-7+8*s.y,fall*fall)}) rotate({s.angle+40*fall}) scale({.49+.15*fall})" opacity={herbIn}>{@render chopped()}</g>
      {/each}
    {/each}
  {/if}
{/snippet}

{#if step===9}{@render fold()}{:else if step===10}{@render loosen()}{:else if step===11}{@render taste()}{:else if step===12}{@render serve()}{/if}
