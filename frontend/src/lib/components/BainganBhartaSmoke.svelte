<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { arc, aubergine, blades, vapour } from './BainganBhartaFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const nicks=[[-27,-3],[-1,-8],[27,8]];
</script>

{#snippet patio()}
  <path d="M0 0H320V156H0Z" fill="#d5e7e1" stroke="none"/><circle cx="45" cy="31" r="13" fill="#f4db99" stroke="none"/>
  <path d="M0 94Q29 68 55 80T119 82Q161 57 202 78T275 76Q302 66 320 79V154H0Z" fill="#a8bea5" stroke="none"/>
  <path d="M0 112q24 -19 44 -12t47 0q28 -20 56 -10t52 8q28 -21 54 -11t67 -3v60H0Z" fill="#92a592" stroke="none"/>
  <path d="M0 125L320 117V200H0Z" fill="#be9e79" stroke="none"/><path d="M0 149l320 -9M0 182l320 -10m-77 16 24 -1M14 137l39 -1" stroke="#a68969" stroke-width="1.5" fill="none"/>
  <g stroke="#6c7f64" stroke-width="2"><path d="M320 16q-15 5 -33 27m16 -17 -2 14" fill="none"/><path d="M308 24q-4 -9 -12 -9q1 7 12 9Zm-9 10q8 -5 15 -2q-6 7 -15 2Zm-9 6q-8 -.6 -12 7q8 1 12 -7Z" fill="#84a077"/></g>
{/snippet}
{#snippet ember(hot:number)}
  <path d="M-12 -1l3 -7 8 -4 9 2 6 6 -1 8 -7 4 -8 1 -8 -4Z" fill={`hsl(${20-14*hot} ${6+50*hot}% ${23+10*hot}%)`} stroke="#3f3530" stroke-width="1.65"/>
  <path d="m-9 -4 6 -4 5 -2 5 2 -4 3 -5 -.6 -5 4Z" fill="#77716a" stroke="none"/>
  <g opacity={hot} fill="none" stroke-linecap="round"><path d="m-10 1 5 -2 5 2 2 -5 4 -2m-6 7 5 2 5 -4m-9 5 -3 2" stroke="#e55a35" stroke-width="3.2"/><path d="m-8 .5 3 -1.5 4 2m3 -5 4 -2m-3 9 5 -3" stroke="#ffbe55" stroke-width="1.25"/></g>
{/snippet}
{#snippet metalCup()}
  <ellipse rx="17" ry="6.6" fill="#d6e0d9" stroke="#617477" stroke-width="1.4"/><ellipse rx="13.6" ry="4.4" fill="#748683" stroke="none"/>
{/snippet}
{#snippet platter()}
  <g transform="translate(129 145) scale(1.13 1.12)">{@render plate()}</g>
{/snippet}
{#snippet parked(cut:number)}
  <g transform="translate(107 134) rotate(3) scale(1.06 .98)">{@render aubergine(id,1,0,true)}
    {#each nicks as xy,i (xy)}
      {@const length=ease(cut,i+.23,i+.60)}
      {#if length>0}<g transform="translate({xy[0]-6} {xy[1]+1}) rotate(-20) scale({length} 1)">
        <path d="M0 0Q6 -4.5 14 -1Q8 .3 3 2Z" fill="#e1c48b" stroke="#342a25" stroke-width="1.1"/>
      </g>{/if}
    {/each}
  </g>
{/snippet}
{#snippet dome(closed:number,leaving=false)}
  {#if closed>0}
    <g transform="translate({129+(leaving?-65:38)*(1-closed)} {140-124*(1-closed)}) rotate({(leaving?-19:15)*(1-closed)})" opacity={Math.min(1,3*closed)}>
      <!-- The shell is inverted: only the outer wall and the thin contact rim face the viewer. -->
      <path d="M-93 1Q-94 -24 -75 -47Q-56 -73 -19 -78Q2 -84 27 -77Q64 -67 81 -42Q93 -23 94 0Q77 17 22 22Q-42 26 -83 12Z" fill="#779a97" stroke="#4b6768"/>
      <path d="M-91 1Q-64 20 1 20Q66 20 91 0L92 5Q64 25 0 25Q-62 24 -92 6Z" fill="#bccdc2" stroke="#627f7c" stroke-width="1.4"/><ellipse cy="-78" rx="19" ry="4.4" fill="#adbfaf" stroke="#6c8680" stroke-width="1.2"/>
      <path d="M-71 -26q10 -22 31 -33m-23 23 10 -11" stroke="#b6cfc2" fill="none" stroke-width="3.3"/>
    </g>
  {/if}
{/snippet}
{#snippet warmCoal()}
  {@const approach=ease(p,.02,.28)}
  {@const glow=ease(p,.29,.88)}
  {@const x=mix(209,152,approach)}
  {@const y=mix(87,119,approach)}
  <g transform="translate(151 155) scale(.74 .9) translate(-151 -155)">{@render burner(151,155,1.9+.08*Math.sin(p*32))}</g>
  <g transform="translate({x} {y}) scale(1.37)">{@render ember(glow)}</g>
  <g transform="translate({x+1} {y-2}) rotate(-9) scale(1.16)">{@render tongs(.23)}</g>
{/snippet}
{#snippet nickSkin()}
  {@const set=ease(p,.025,.27)}
  {@const n=3*part(p,.35,.95)}
  {@const k=Math.min(2,Math.floor(n))}
  {@const f=n-k}
  {@const xy=nicks[k]}
  {@const next=nicks[Math.min(k+1,2)]}
  {@const hit=ease(f,.035,.23)-ease(f,.62,.86)}
  {@render platter()}
  <g transform="translate({64*(1-set)} {-54*(1-set)})">{@render parked(n)}</g>
  {#if p<.35}<g transform="translate({93+64*(1-set)+12*ease(p,.26,.35)} {126-54*(1-set)-34*ease(p,.26,.35)}) scale(.89)" opacity={1-ease(p,.28,.35)}>{@render tongs(.2+ease(p,.26,.31))}</g>{/if}
  {#if p>=.33}<g opacity={ease(p,.33,.36)-ease(p,.95,.99)}><ChefKnife transform={blades(107+1.06*mix(xy[0],next[0],ease(f,.85,1))-5+11*ease(f,.23,.60)-11*ease(f,.85,1),134+.98*mix(xy[1],next[1],ease(f,.85,1))-28*(1-hit)-4*ease(f,.23,.60),-43,.69)}/></g>{/if}
{/snippet}
{#snippet smoking()}
  {@const place=step===9}
  {@const oil=step===10}
  {@const quench=step===11}
  {@const open=quench?ease(p,.025,.27):0}
  {@const grab=quench?ease(p,.27,.39):1}
  {@const carry=place?ease(p,.14,.69):quench?ease(p,.4,.70):0}
  {@const letGo=place?ease(p,.68,.85):quench?ease(p,.72,.84):0}
  {@const cx=place?mix(260,189,carry):quench?mix(189,263,carry):189}
  {@const cy=place?mix(99,132,carry)-32*arc(carry):quench?mix(132,153,carry)-49*arc(carry):132}
  {@const closed=oil?ease(p,.39,.56):quench?1-open:0}
  {@render platter()}{@render parked(3)}
  <g transform="translate(189 130) scale(.82)">{@render metalCup()}</g>
  {#if place}<g transform="translate(262 124) scale(.47 .55) translate(-151 -153)">{@render burner(151,153,1.85*(1-ease(p,.12,.43)))}</g>{/if}
  {#if quench}
    <g transform="translate(263 145) scale(.56 .65)">{@render bowl()}<ellipse rx="64" ry="13.8" fill="#94bfc4" stroke="#749fa7"/></g>
  {/if}
  <g transform="translate({cx} {cy}) scale(.76)">{@render ember(1-(quench?ease(p,.68,.93):0))}</g>
  <g transform="translate(189 130) scale(.82)">
    <path d="M-17 0A17 6.6 0 0 0 17 0Q16 10 12 16Q0 22 -12 16Q-16 8 -17 0Z" fill="#9dacaa" stroke="#617477" stroke-width="1.4"/>
    <path d="M-13 7l3 6 4 1" stroke="#e3e9de" stroke-width="2" fill="none"/>
  </g>
  {#if quench && carry>.82}
    <clipPath id="{id}-bath"><ellipse cx="263" cy="145" rx="36" ry="9"/></clipPath>
    <g opacity={ease(carry,.82,1)}>
      <!-- The coal sinks below the surface; the bowl's near wall occludes it. -->
      <path d="M224 145A39 11.6 0 0 0 302 145Q298 169 280 176Q263 183 246 176Q229 169 224 145Z" fill="#62999a"/><path d="M231 155q4 13 14 17" stroke="#b9d6c7" fill="none" stroke-width="2"/>
      <g clip-path="url(#{id}-bath)"><ellipse cx="263" cy="145" rx="36" ry="9" fill="#bce3df" fill-opacity=".64" stroke="none"/>
        {#each [0,1] as i (i)}{@const q=part(p,.66+i*.06,.84+i*.06)}<ellipse cx="263" cy="145" rx={6+34*q} ry={2+7*q} fill="none" stroke="#e1efdf" opacity={arc(q)}/>{/each}
      </g>
    </g>
  {/if}
  {#if place || (quench && open>.75)}
    <g transform="translate({cx+20*(1-grab)+19*letGo} {cy-2-31*(1-grab)-39*letGo}) rotate(-10) scale(.86)" opacity={(quench?ease(open,.75,1):1)*(1-letGo)}>{@render tongs(.29+.94*(1-grab)+letGo)}</g>
  {/if}
  {#if oil}
    {@const tip=ease(p,.035,.17)}
    {@const retract=ease(p,.29,.40)}
    <g transform="translate({192+29*retract} {77-26*retract}) rotate({-44*tip}) scale(.75)" opacity={1-retract}>{@render spoon()}<ellipse rx={10*(1-ease(p,.14,.30))} ry={3.5*(1-ease(p,.14,.30))} fill="#debb58" stroke="none"/></g>
    {#each [0,1,2] as i (i)}{@const drop=part(p,.11+.045*i,.21+.045*i)}{#if drop>0 && drop<1}<path d="M0 -3q-3.8 5 -.8 6q3.7 1 .8 -6Z" transform="translate(189 {80+45*drop*drop})" fill="#edc35b" stroke="#ad8842" stroke-width=".8"/>{/if}{/each}
    {@render vapour(189,125,p,ease(p,.205,.28)*(1-ease(p,.43,.55)),true)}
  {:else if quench}
    {@render vapour(172,122,p,ease(open,.18,.72)*(1-ease(p,.23,.43)),true)}
    {@render vapour(263,144,p,(ease(p,.68,.72)-ease(p,.74,.91))*.7)}
  {/if}
  {@render dome(closed,quench)}
  {#if oil && p>.55}<g opacity={ease(p,.55,.65)}>{@render clock(254,69,'1–2 min',part(p,.55,.96))}</g>{/if}
{/snippet}
{@render patio()}
{#if step===7}{@render warmCoal()}{:else if step===8}{@render nickSkin()}{:else if step>=9 && step<=11}{@render smoking()}{/if}
