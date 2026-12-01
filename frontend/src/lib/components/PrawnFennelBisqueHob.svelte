<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import Blender from './CannelloniWithPumpkinAndBechamelBlender.svelte';
  import { burner, counterBase, panToCounter } from './CarbonaraFood.svelte';
  import { cover, oilBottle, steam, thermometer } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { pour } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { swirl, jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { bits, blended, diced, grit, pot, prawnBit, shell, shells, simmer, soupBowl, stock, strained, surface, vegetable } from './PrawnFennelBisqueFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const lip={x:124,y:80,r:67,s:.85};
  const tomatoes=diced.slice(0,13);
  function orbit(dx:number,dy:number,t:number){const a=t*Math.PI*2;return [160+dx*Math.cos(a)-dy*4.3*Math.sin(a),109+dx*Math.sin(a)/4.3+dy*Math.cos(a)];}
  function bisqueTone(c:number){return `rgb(${mix(200,229,c)} ${mix(122,154,c)} ${mix(83,112,c)})`;}
</script>

{#snippet saucer(t:number)}
  {#if t<1}<g transform={tipped(t,lip)} opacity={1-ease(t,.83,1)}>{@render plate()}</g>{/if}
{/snippet}
{#snippet shellsInPot(load:number,cook:number,turn=0,broken=0,wet=0)}
  {#each shells as s,i (s)}
    {@const at=orbit(s[0],s[1],turn)}
    {@const loc=transfer(load,lip,s[0]*.94,s[1]*1.3,at[0],at[1],i)}
    {#if broken<1}<g transform="translate({loc.x} {loc.y}) rotate({s[2]+loc.turn+25*Math.sin(turn*6.28)}) scale({mix(.43,.34,loc.fall)*(1-.67*broken)})" opacity={(1-.29*wet)*(1-broken)}>{@render shell(cook)}</g>{/if}
  {/each}
{/snippet}
{#snippet vegInPot(load:number,soft:number,turn=0,broken=0,wet=0)}
  {#each diced as s (s.i)}
    {@const at=orbit(65*s.x,14*s.y,turn)}
    {@const loc=transfer(load,lip,s.x*57,s.y*13,at[0],at[1],s.i)}
    {#if broken<1}<g transform="translate({loc.x} {loc.y}) rotate({s.angle+loc.turn}) scale({(.84-.08*soft)*(1-.61*broken)})" opacity={(1-.17*wet)*(1-broken)}>{@render vegetable(s.i,soft)}</g>{/if}
  {/each}
{/snippet}
{#snippet tomatoPieces(load:number,turn=0,broken=0)}
  {#each tomatoes as s (s.i)}
    {@const f=part(load,.15+.034*s.i,.42+.034*s.i)}
    {@const at=orbit(67*s.y,-12*s.x,turn)}
    {#if f>0 && broken<1}<path d="m-5 -2 3 -2 6 1 1 4 -5 1.4 -4 -.7Z" transform="translate({mix(126,at[0],f)} {mix(62,at[1],f*f)}) rotate({s.angle+22*f}) scale({1-.6*broken})" fill="#d46343" stroke="#a74431" stroke-width="1" opacity={1-broken}/>{/if}
  {/each}
{/snippet}
{#snippet meatInPot(load:number,cook:number,turn=0,broken=0)}
  {#each bits as s (s.i)}
    {@const at=orbit(66*s.x,12*s.y,turn)}
    {@const loc=transfer(load,lip,48*s.x,11*s.y,at[0],at[1],s.i)}
    {#if broken<1}<g transform="translate({loc.x} {loc.y}) rotate({loc.turn+s.angle}) scale({(s.i===0?1.27:.88)*(1-.71*broken)})" opacity={1-broken}>{@render prawnBit(s.i,cook)}</g>{/if}
  {/each}
{/snippet}
{#snippet stir(t:number)}
  {#if t>0 && t<1}
    {@const dip=ease(t,0,.12)-ease(t,.88,1)}
    {@const a=2*Math.PI*ease(t,.12,.87)}
    <g opacity={Math.min(1,dip*3)}><WoodenSpoon x={160+39*Math.cos(a)+18*(1-dip)} y={109+10*Math.sin(a)-38*(1-dip)} angle={22+11*Math.cos(a)}/></g>
  {/if}
{/snippet}
{#snippet hot(t:number,strength:number)}
  {@render simmer(t,strength)}
  {#if strength>0}<g opacity={strength*.81}>{@render steam(155,87,t)}</g>{/if}
{/snippet}
{#snippet covered(lift:number,fog:number)}<g transform="translate(160 109) scale(.86 .8) translate(-146 -120)">{@render cover(lift,fog)}</g>{/snippet}

{#snippet oil(amount:number)}
  {#if amount>0}<g transform="translate(160 109) scale({Math.sqrt(amount)})">
    <path d="M-65 -1 Q-61 -10 -40 -9 Q-24 -13 -3 -9 Q22 -13 45 -7 Q68 -6 65 1 Q52 11 28 9 Q7 15 -18 9 Q-57 12 -65 -1Z" fill="#cfa956" fill-opacity=".72" stroke="#d8ba75" stroke-width="1"/>
    <path d="M-49 -3 q8 -4 17 -3 M17 6 q12 1 21 -2" fill="none" stroke="#f2d89b" stroke-width="1.8"/>
  </g>{/if}
{/snippet}
{#snippet fry()}
  {@const load=part(p,.19,.51)}
  {@const cook=ease(p,.47,.91)}
  {@const stirring=part(p,.40,.91)}
  {@render burner(160,177,.79)}{@render pot()}{@render oil(ease(p,.064,.175))}
  {@render saucer(load)}{@render shellsInPot(load,cook,ease(stirring,.12,.87))}
  <g transform="translate(0 -11)">{@render oilBottle(p)}</g>
  {@render hot(p,.34*cook)}{@render stir(stirring)}
  {#if cook>0}<g opacity={cook}>{@render clock(57,49,'5 min',cook)}</g>{/if}
{/snippet}
{#snippet soften()}
  {@const load=part(p,.02,.47)}
  {@const soft=ease(p,.40,.94)}
  {@const stirring=part(p,.38,.96)}
  {@const turn=ease(stirring,.12,.87)}
  {@render burner(160,177,.64)}{@render pot()}{@render oil(1)}
  {@render shellsInPot(1,1,turn)}{@render saucer(load)}{@render vegInPot(load,soft,turn)}{@render hot(p,.32+soft*.17)}{@render stir(stirring)}
  {#if soft>0}<g opacity={Math.min(1,soft*3)}>{@render clock(55,47,'10 min',soft)}</g>{/if}
{/snippet}
{#snippet alcohol()}
  {@const wine=ease(p,.10,.39)}
  {@const brandy=part(p,.36,.66)}
  {@const tip=ease(brandy,.08,.28)-ease(brandy,.72,.96)}
  {@const alcohol=ease(brandy,.29,.69)}
  {@const boil=ease(p,.57,.79)}
  {@render burner(160,177,.64+.36*boil)}{@render pot()}{@render oil(1)}{@render surface('#cba565',wine)}
  {@render shellsInPot(1,1,0,0,wine*.4)}{@render vegInPot(1,1,0,0,wine*.4)}
  {@render pour(part(p,0,.47),156,61,109,'#e1cf8b',.92)}
  {#if brandy>0 && brandy<1}<g opacity={Math.min(1,brandy*8)*(1-ease(brandy,.83,1))}>
    {@render jet(brandy,.26,.65,177,87,170,109,'#ab682f',3.3)}
    <g transform="translate(183 76) rotate({-41*tip}) scale(.94)">{@render spoon()}
      <ellipse cx="-2" cy="-1.6" rx={10*(1-alcohol)} ry={4.5*(1-alcohol)} fill="#ac6631" stroke="none"/></g></g>{/if}
  {@render hot(p,.25+.75*boil)}
  {#if boil>0}<g opacity={boil}>{@render clock(54,48,'1 min',part(p,.68,.96))}</g>{/if}
{/snippet}
{#snippet seasonStock()}
  {@const load=part(p,.015,.32)}
  {@const tom=ease(load,.17,.69)}
  {@const fish=part(p,.28,.59)}
  {@const wet=ease(fish,.25,.78)}
  {@const stirring=part(p,.68,.966)}
  {@const turn=ease(stirring,.12,.87)}
  {@render burner(160,177,.51)}{@render pot()}{@render surface('#cba565')}
  {#if tom>0}<g opacity={tom}>{@render surface(`rgb(${mix(170,188,wet)} ${mix(71,97,wet)} ${mix(44,66,wet)})`)}</g>{/if}
  {@render shellsInPot(1,1,turn,0,.35+.65*wet)}{@render vegInPot(1,1,turn,0,.35+.65*wet)}
  {#if load<1}<g transform="translate(126 62) rotate({99*ease(load,0,.3)}) scale(.83) translate(-19 0)" opacity={1-ease(load,.78,1)}>{@render openedCan('tomato',1-tom)}</g>{/if}
  {@render jet(load,.14,.63,126,62,143,109,'#b9442e',6.5)}{@render tomatoPieces(load,turn)}
  {#if fish>0}{@render pour(fish,179,57,109,'#d7b376',1.06)}{/if}
  {#each [0,1] as i (i)}
    {@const add=part(p,.545+.094*i,.657+.094*i)}
    {#if add>0}
      {@const x=147+i*32}
      {#if add<1}<g transform="translate({x} 68) rotate({-40*ease(add,.05,.29)}) translate(15 0)" opacity={Math.min(1,add*8)*(1-ease(add,.78,.99))}>
        <path d="M-16 0 Q-13 12 0 12 Q13 12 16 0Z" fill="#d0a276"/><ellipse rx="16" ry="5" fill="#f3dcc0"/>
        <ellipse rx={8*(1-ease(add,.20,.64))} ry={3.5*(1-ease(add,.20,.64))} fill="#b74723" stroke="none"/>
      </g>{/if}
      {#each tomatoes as s (s.i)}
        {@const fall=part(add,.20+s.i*.022,.50+s.i*.022)}
        {@const xy=orbit(x-160+s.x*12,4*s.y,turn)}
        {#if fall>0}<circle cx={mix(x,xy[0],fall)} cy={mix(68,xy[1],fall*fall)} r="1.25" fill="#b74723" opacity={1-.82*turn} stroke="none"/>{/if}
      {/each}
    {/if}
  {/each}
  {@render stir(stirring)}
{/snippet}
{#snippet simmerStock()}
  {@const lid=ease(p,.04,.42)}
  {@const elapsed=part(p,.40,.95)}
  {@render burner(160,177,.44)}{@render pot(stock)}{@render surface(stock)}{@render shellsInPot(1,1,0,0,1)}{@render vegInPot(1,1,0,0,1)}{@render tomatoPieces(1)}
  {@render simmer(p,.42)}{@render covered(1-lid,elapsed)}
  {#if lid>0}<g opacity={lid}>{@render steam(107,83,p)}{@render clock(52,47,'30 min',elapsed)}</g>{/if}
{/snippet}
{#snippet blend(first:boolean)}
  {@const open=first?ease(p,.01,.17):1}
  {@const move=ease(p,first?.10:.01,first?.36:.23)}
  {@const dip=ease(p,first?.32:.17,first?.47:.36)}
  {@const run=part(p,first?.47:.36,.84)}
  {@const broken=ease(run,.01,.98)}
  {@const exit=ease(p,.85,.981)}
  {@const xx=160+31*(1-dip)+19*Math.sin(run*Math.PI*4)+19*exit}
  {@const yy=78+41*dip-47*exit}
  <g transform="translate(14 0)">{@render counterBase(move,.36*(1-move))}
    <g transform={panToCounter(move)}><g transform="translate({-14+146*move} 0)">
      {@render pot(first?stock:strained)}{@render surface(first?stock:strained)}
      {#if first}{@render shellsInPot(1,1,run,broken,1)}{@render vegInPot(1,1,run,broken,1)}{@render tomatoPieces(1,run,broken)}{@render grit(run,broken)}
      {:else}<g opacity={broken}>{@render surface(blended)}</g>{@render meatInPot(1,1,run,broken)}{/if}
      {@render swirl(run,'#efb388',Math.sin(run*Math.PI),160,109)}
      {#if first}{@render covered(open,1-open)}{/if}
      {#if dip>0 && exit<1}
        <clipPath id="{id}-waterline"><rect x="40" y="-50" width="230" height="160"/></clipPath>
        <g clip-path="url(#{id}-waterline)" opacity={Math.min(1,dip*4)*(1-ease(exit,.7,1))}><g transform="translate({xx} {yy}) rotate({20-10*dip+4*Math.sin(run*12.566)+13*exit}) scale(.93)"><Blender/></g></g>
      {/if}
    </g></g>
  </g>
{/snippet}
{#snippet cookPrawns()}
  {@const pourIn=part(p,0,.325)}
  {@const liquid=ease(pourIn,.22,.79)}
  {@const load=part(p,.285,.58)}
  {@const cook=ease(p,.585,.845)}
  {@render burner(160,177,.64)}{@render pot()}{@render surface(strained,liquid)}
  {#if pourIn<1}
    <g transform="translate(136 77) rotate({46*ease(pourIn,.02,.27)}) scale(.67 .60) translate(-68 0)" opacity={1-ease(pourIn,.81,1)}>{@render soupBowl(1-liquid,strained)}</g>
    {@render jet(pourIn,.16,.71,135,77,151,110,strained,6.6)}
  {/if}
  {#if load>0}<g opacity={Math.min(1,load*9)}>{@render saucer(load)}{@render meatInPot(load,cook)}</g>{/if}
  {@render hot(p,.5*cook)}
  {#if cook>0}<g opacity={Math.min(1,cook*3)}>{@render clock(60,48,'10 min',part(p,.585,.845))}</g>{/if}
  <g transform="translate({160+66*bits[0].x-171} {109+12*bits[0].y-134})">{@render thermometer(p,'63°C')}</g>
{/snippet}
{#snippet reheat()}
  {@const add=part(p,.01,.55)}
  {@const milk=ease(add,.29,.78)}
  {@const stirring=part(p,.46,.91)}
  {@const combined=ease(stirring,.10,.85)}
  {@render burner(160,177,.37)}{@render pot()}{@render surface(bisqueTone(combined))}
  {#if milk>0 && combined<1}<g transform="translate({mix(173,160,combined)} 109) scale({.73*milk+.4*combined} {.33*milk+.59*combined})" opacity={1-combined}><path d="M-30 -3 Q-19 -13 1 -10 Q18 -12 30 -5 Q43 2 28 8 Q15 14 -6 9 Q-35 12 -30 -3Z" fill="#f7e5c4" stroke="none"/></g>{/if}
  {@render pour(add,179,60,109,'#f9e9cf',.97)}{@render swirl(combined,'#fae2b9',Math.sin(combined*Math.PI),160,109)}{@render stir(stirring)}{@render hot(p,.32*ease(p,.47,.89))}
{/snippet}

{#if step===3}{@render fry()}{:else if step===4}{@render soften()}{:else if step===5}{@render alcohol()}{:else if step===6}{@render seasonStock()}{:else if step===7}{@render simmerStock()}{:else if step===9 || step===12}{@render blend(step===9)}{:else if step===11}{@render cookPrawns()}{:else if step===15}{@render reheat()}{/if}
