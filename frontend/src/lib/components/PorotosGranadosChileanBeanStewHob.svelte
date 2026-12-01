<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { bowl, spoon, onionDie, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { cupPour, bubbles } from './OssobucoFood.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { bean } from './EasyWhiteBeanSoupFood.svelte';
  import { bean as lima } from './FavaFood.svelte';
  import { cube } from './RoastedPumpkinWithFetaFood.svelte';
  import { pepperBit, basilBit, kernel } from './PorotosGranadosChileanBeanStewFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const onions=sites(19);
  const veg=sites(33).map(s=>({...s,kind:s.i%3}));
  const corn=sites(28), herbs=sites(18), garnish=sites(12);
  const tau=Math.PI*2;
  const rad=Math.PI/180;
  const broth='#d8ac64';
</script>

{#snippet base(heat:number)}
  {@render burner(160,172,heat)}<SoupVessel fill="#aa9174" />
  <path d="M108 111 C114 105 137 102 153 104 Q181 99 200 107 Q219 113 201 118 Q184 121 166 119 Q139 127 119 119 Q101 117 108 111Z" fill="#e6b753" stroke="#b38c45" stroke-width="1.1" />
{/snippet}
{#snippet glass(lift:number,fog:number)}<g transform="translate(160 112) scale(.673 .61) translate(-146 -120)">{@render cover(lift,fog)}</g>{/snippet}
{#snippet onionPiece(soft:number)}
  <g opacity={1-.43*soft} transform="scale(.73 {.73-.29*soft})">{@render onionDie()}</g>
{/snippet}
{#snippet cookedOnions(sw=0)}
  {#each onions as s (s.i)}
    <g transform="translate({160+53*(s.x*Math.cos(sw)-s.y*Math.sin(sw))} {112+10*(s.x*Math.sin(sw)+s.y*Math.cos(sw))}) rotate({s.angle})">{@render onionPiece(1)}</g>
  {/each}
{/snippet}
{#snippet coveredOnion()}
  {@const tilt=24*(ease(p,.04,.16)-ease(p,.36,.46))}
  {@const exit=ease(p,.34,.47)}
  {@const sx=91-170*exit}
  {@const soft=ease(p,.55,.88)}
  {@render base(.78)}
  {#if exit<1}<g transform="translate({sx} 62) rotate({tilt}) scale(.50 .55)">{@render plate()}</g>{/if}
  {#each onions as s (s.i)}
    {@const at=.14+s.i*.0045}
    {@const slide=ease(p,at-.075,at)}
    {@const fall=ease(p,at,at+.115)}
    {@const dx=mix(s.x*30,34,slide)}
    {@const dy=s.y*5*(1-slide)}
    <g transform="translate({mix(sx+dx*Math.cos(tilt*rad)-dy*Math.sin(tilt*rad),160+53*s.x,fall)} {mix(60+dy*Math.cos(tilt*rad)+dx*Math.sin(tilt*rad),112+10*s.y,fall*fall)}) rotate({s.angle+tilt*(1-fall)})">{@render onionPiece(soft)}</g>
  {/each}
  {@render glass(1-ease(p,.39,.52)+ease(p,.84,.97),soft)}
  {#if p>.52}<g opacity={ease(p,.52,.62)}>{@render steam(141,90,p)}{@render clock(254,142,'5 min',soft)}</g>{/if}
{/snippet}

{#snippet morsel(kind:number,i:number,soft:number)}
  {#if kind===0}
    {#if soft<1}<g opacity={1-soft} transform="scale(.64 .69)">{@render cube()}</g>{/if}
    {#if soft>0}
      <g opacity={soft} fill="#ec9b3b" stroke="#c27f35" stroke-width=".95">
        <path d="M-6 1 Q-7 -2 -5 -3 Q-3 -7 0 -5 L3 -4 Q5 -3 4 0 Q2 4 -3 4Z" />
        <path d="M{3+soft} 1 q2 -3 4 -2 l.8 3 -2 1.5 -3 -1Z" />
        <path d="M-4 -1 q1 -2 3 -2" fill="none" stroke="#ffc773" />
      </g>
    {/if}
  {:else if kind===1}<g transform="scale(.64 .69)">{@render bean(i)}</g>
  {:else}<g transform="scale(.47 .43)">{@render lima()}</g>{/if}
{/snippet}
{#snippet vegPieces(soft:number,sw:number,depth:number)}
  {#each veg as s (s.i)}
    {@const x=160+53*(s.x*Math.cos(sw)-s.y*Math.sin(sw))}
    {@const y=111+11*(s.x*Math.sin(sw)+s.y*Math.cos(sw))}
    <g transform="translate({x} {y+depth}) rotate({s.angle+sw*11}) scale({1-.10*depth} {1-.23*depth})" opacity={1-(s.i%4===0?.73:.12)*depth}>
      {@render morsel(s.kind,s.i,soft)}
    </g>
  {/each}
{/snippet}
{#snippet sauce(stock:number,soft:number,thick:number)}
  {#if stock>0}
    <ellipse cx={mix(177,160,stock)} cy="112" rx={60*stock} ry={14.9*stock} fill={broth} stroke="none" />
    <ellipse cx="160" cy="112" rx="60" ry="14.9" fill="#dd9e4b" stroke="none" opacity={soft*.90} />
    {#if thick>0}<ellipse cx="160" cy="112" rx="60" ry="14.9" fill="#e4a64b" stroke="none" opacity={thick}/>{/if}
  {/if}
{/snippet}
{#snippet stirred(sw:number,reach:number)}
  {#if reach>0}<g opacity={Math.min(1,2*reach)}><WoodenSpoon x={160+35*Math.cos(sw)+15*(1-reach)} y={113+8.5*Math.sin(sw)-39*(1-reach)} angle={24+12*Math.cos(sw)}/></g>{/if}
{/snippet}
{#snippet addVegetables()}
  {@const sw=tau*ease(p,.70,.95)}
  {@render base(.72)}{@render cookedOnions(sw)}
  {#each [0,1,2] as kind (kind)}
    {@const t=part(p,.218*kind,.218*kind+.25)}
    {@const reach=ease(t,0,.13)}
    {@const leave=ease(t,.73,1)}
    {@const x=(kind===1?101:86)-150*(1-reach)-150*leave}
    {@const y=kind===1?53:58}
    {@const turn=(kind===1?84:34)*(ease(t,.12,.32)-ease(t,.73,.92))}
    {#if (kind===0 || reach>0) && leave<1}
      {#if kind===1}
        <g transform="translate({x} {y}) rotate({turn}) scale(.81)">
          {@render openedCan('bean',1-ease(t,.27,.68))}
          <g transform="translate(0 22)"><ellipse rx="12" ry="9" fill="#efcf9b" stroke="none" />{@render bean(1)}</g>
        </g>
      {:else}<g transform="translate({x} {y}) rotate({turn}) scale(.43 .46)">{@render bowl()}</g>{/if}
    {/if}
    {#each veg as s (s.i)}
      {#if s.kind===kind && (reach>0 || leave===1)}
        {@const at=.30+Math.floor(s.i/3)*.033}
        {@const slide=ease(t,at-.12,at)}
        {@const fall=ease(t,at,at+.16)}
        {@const dx=mix((kind===1?10:21)*s.x,kind===1?15:27,slide)}
        {@const dy=(kind===1?1.5:4)*s.y*(1-slide)}
        {@const targetX=160+53*(s.x*Math.cos(sw)-s.y*Math.sin(sw))}
        {@const targetY=111+11*(s.x*Math.sin(sw)+s.y*Math.cos(sw))}
        <g transform="translate({mix(x+dx*Math.cos(turn*rad)-dy*Math.sin(turn*rad),targetX,fall)} {mix(y+dx*Math.sin(turn*rad)+dy*Math.cos(turn*rad),targetY,fall*fall)}) rotate({s.angle+turn*(1-fall)+sw*11})">
          {@render morsel(kind,s.i,0)}
        </g>
      {/if}
    {/each}
  {/each}
  {@render stirred(sw,ease(p,.65,.71)-ease(p,.95,1))}
{/snippet}
{#snippet stockPour()}
  {@const pours=3*part(p,.02,.97)}
  {@const k=Math.min(2,Math.floor(pours))}
  {@const f=pours-k}
  {@const stock=(k+ease(f,.24,.80))/3}
  {@const visit=ease(f,0,.10)-ease(f,.88,1)}
  {@render base(.70)}{@render sauce(stock,0,0)}<g opacity={1-.66*stock}>{@render cookedOnions()}</g>{@render vegPieces(0,0,stock)}
  {#if visit>0}
    <g transform="translate({120*(1-visit)} {-25*(1-visit)})">{@render cupPour(part(f,.10,.9),181,53,177,111,broth,1,.77)}</g>
  {/if}
{/snippet}
{#snippet simmer()}
  {@const soft=ease(p,.31,.89)}
  {@render base(.48)}{@render sauce(1,soft,0)}<g opacity=".34">{@render cookedOnions()}</g>{@render vegPieces(soft,0,1)}
  {@render bubbles(p,160,111,54,10,.48)}
  {@render glass(1-ease(p,.06,.24),.88*soft)}
  {#if p>.19}<g opacity={ease(p,.19,.33)}>{@render steam(124,89,p)}{@render clock(251,145,'30–45′',soft)}</g>{/if}
{/snippet}

{#snippet finishBits(sw:number)}
  {#each corn as s (s.i)}
    <g transform="translate({160+52*(s.x*Math.cos(sw+.55)-s.y*Math.sin(sw+.55))} {112+11*(s.x*Math.sin(sw+.55)+s.y*Math.cos(sw+.55))}) rotate({s.angle}) scale(.79 .67)">{@render kernel(s.i)}</g>
  {/each}
  {#each herbs as s (s.i)}
    <g transform="translate({160+53*(s.x*Math.cos(sw+2)-s.y*Math.sin(sw+2))} {112+11*(s.x*Math.sin(sw+2)+s.y*Math.cos(sw+2))}) rotate({s.angle}) scale(.7)">{@render basilBit(s.i)}</g>
  {/each}
{/snippet}
{#snippet cornAndBasil()}
  {@const sw=tau*ease(p,.68,.94)}
  {@const add=part(p,.10,.39)*.38}
  {@const out=ease(add,.27,.38)}
  {@const sx=91-124*out}
  {@const angle=33*(ease(add,.015,.12)-out)}
  {@render base(.49)}{@render sauce(1,1,0)}<g opacity=".34">{@render cookedOnions(sw)}</g>{@render vegPieces(1,sw,1)}
  {@render glass(ease(p,0,.12),.88)}
  {#if out<1}<g transform="translate({sx} 57) rotate({angle}) scale(.52 .43)">{@render bowl()}</g>{/if}
  {#each corn as s (s.i)}
    {@const at=.094+.0035*s.i}
    {@const slide=ease(add,at-.06,at)}
    {@const fall=ease(add,at,at+.092)}
    {@const dx=mix(28*s.x,34,slide)}
    {@const dy=4*s.y*(1-slide)}
    <g transform="translate({mix(sx+dx*Math.cos(angle*rad)-dy*Math.sin(angle*rad),160+52*(s.x*Math.cos(sw+.55)-s.y*Math.sin(sw+.55)),fall)} {mix(57+dx*Math.sin(angle*rad)+dy*Math.cos(angle*rad),112+11*(s.x*Math.sin(sw+.55)+s.y*Math.cos(sw+.55)),fall*fall)}) rotate({s.angle}) scale(.79 .67)">{@render kernel(s.i)}</g>
  {/each}
  {#each [0,1] as spoonful (spoonful)}
    {@const t=part(p,.37+spoonful*.15,.54+spoonful*.15)}
    {@const visit=ease(t,0,.22)-ease(t,.77,1)}
    {@const tip=-56*ease(t,.28,.59)}
    {@const x=151+32*spoonful+136*(1-visit)}
    {@const y=61-24*(1-visit)}
    {#if t>0 && t<1}<g transform="translate({x} {y}) rotate({tip}) scale(.83)">{@render spoon()}</g>{/if}
    {#each herbs as s (s.i)}
      {#if s.i%2===spoonful && t>0}
        {@const fall=ease(t,.36+Math.floor(s.i/2)*.031,.54+Math.floor(s.i/2)*.031)}
        <g transform="translate({mix(x+8*s.x,160+53*(s.x*Math.cos(sw+2)-s.y*Math.sin(sw+2)),fall)} {mix(y-1+4*s.y,112+11*(s.x*Math.sin(sw+2)+s.y*Math.cos(sw+2)),fall*fall)}) rotate({s.angle}) scale(.7)">{@render basilBit(s.i)}</g>
      {/if}
    {/each}
  {/each}
  {@render stirred(sw,ease(p,.64,.70)-ease(p,.94,.99))}
{/snippet}
{#snippet thickStew(thick:number,sw=0)}
  {@render sauce(1,1,thick)}<g opacity=".34">{@render cookedOnions(sw)}</g>{@render vegPieces(1,sw,1)}{@render finishBits(sw)}
  {#if thick>0}
    <path d="M109 109 q10 -6 21 -4 m10 13 q14 5 31 1 m10 -17 q13 0 17 4 m-12 9 10 -2" fill="none" stroke="#b97e35" stroke-width="1.6" opacity={thick*.9}/>
    <path d="M115 108 q6 -3 12 -3 m17 12 q13 4 24 1 m14 -16 8 1" fill="none" stroke="#ffcf78" stroke-width="2.3" opacity={thick}/>
  {/if}
{/snippet}
{#snippet thicken()}
  {@const thick=ease(p,.05,.79)}
  {@const dip=ease(p,.50,.61)}
  {@const sweep=ease(p,.61,.75)}
  {@const lift=ease(p,.77,.89)}
  {@const retreat=ease(p,.94,1)}
  {@const x=127+49*sweep+36*retreat}
  {@const y=111-40*(1-dip)-39*lift-22*retreat}
  {@render base(.50)}{@render thickStew(thick)}
  {@render bubbles(p,160,112,53,10,.55-.30*thick)}{@render steam(140,90,p)}
  {@render clock(251,143,'10 min',thick)}
  {#if sweep>0}<path d="M127 112 Q147 109 {127+49*sweep} 113" fill="none" stroke="#b57a32" stroke-width={2.2*thick} opacity={1-.68*ease(p,.78,.99)}/>{/if}
  {#if p>.46 && retreat<1}
    {@const ribbon=ease(p,.78,.85)-ease(p,.89,.954)}
    {#if ribbon>0}<path d="M{x-1} {y+2} C{x+2} {y+10} {x-5} 105 {x} 111" fill="none" stroke="#d49a49" stroke-width={4.6*ribbon}/>{/if}
    <g opacity={ease(p,.46,.51)-retreat}><WoodenSpoon {x} {y} angle={22+15*sweep}/>
      {#if sweep>0}<g transform="translate({x+1} {y-.5}) rotate(36)" opacity={sweep}><path d="M-7 0 Q-9 -4 -4 -7 Q-2 -10 3 -8 Q8 -7 8 -2 Q10 2 4 4 Q-3 6 -7 0Z" fill="#e5ac54" stroke="#c3893e" stroke-width="1"/><g transform="scale(.6)">{@render kernel(0)}</g><g transform="translate(-4 -2) scale(.44)">{@render basilBit(1)}</g></g>{/if}
    </g>
  {/if}
{/snippet}
{#snippet serve()}
  {@const first=ease(p,.05,.19)}
  {@const second=ease(p,.45,.61)}
  {@const exit=ease(p,.86,.98)}
  {@const sx=53+18*first+126*second+112*exit}
  {@const sy=58-9*first-38*exit}
  {@const tilt=28*(ease(p,.15,.25)-ease(p,.36,.46)+ease(p,.60,.69)-ease(p,.79,.87))}
  {#each [0,1] as portion (portion)}
    <g transform="translate({82+148*portion} {119+9*portion}) scale(.96)">
      {@render bowl()}<g transform="translate(0 0) scale(1.05 .94) translate(-160 -112)">{@render thickStew(1,portion*.8)}</g>
      <g opacity=".65">{@render steam(-11,-15,p+.3*portion)}</g>
    </g>
  {/each}
  {#if exit<1}<g transform="translate({sx} {sy}) rotate({tilt}) scale(.48 .45)">{@render bowl()}</g>{/if}
  {#each [0,1] as portion (portion)}
    {#each garnish as s (s.i)}
      {@const at=.197+.45*portion+.0085*s.i}
      {@const slide=ease(p,at-.047,at)}
      {@const fall=ease(p,at,at+.115)}
      {@const dx=mix(24*s.x+(portion===1?-4:4),30,slide)}
      {@const dy=4*s.y*(1-slide)}
      <g transform="translate({mix(sx+dx*Math.cos(tilt*rad)-dy*Math.sin(tilt*rad),82+148*portion+48*s.x,fall)} {mix(sy+dx*Math.sin(tilt*rad)+dy*Math.cos(tilt*rad),119+9*portion+10*s.y,fall*fall)}) rotate({s.angle+tilt*(1-fall)}) scale({.87+.28*fall})">{@render pepperBit(s.i)}</g>
    {/each}
  {/each}
{/snippet}

{#if step===13}{@render serve()}
{:else}
  <g transform="translate(160 107) scale(1.12) translate(-160 -112)">
    {#if step===6}{@render coveredOnion()}{:else if step===7}{@render addVegetables()}{:else if step===8}{@render stockPour()}{:else if step===9}{@render simmer()}{:else if step===11}{@render cornAndBasil()}{:else if step===12}{@render thicken()}{/if}
  </g>
{/if}
