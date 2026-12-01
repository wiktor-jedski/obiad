<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { lid } from './OssobucoFood.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { riceMound } from './LambBiryaniFood.svelte';
  import { board, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { beef, beefSites, bite, batch, chillies, garnishNuts, stew, sauce, simmerRings } from './MassamanBeefCurryFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const thick=beefSites[3];
  const servings=[3,5];
  const bits=['beef','potato','chilli','nut','nut'] as const;
  const destinations=[[-4,-3],[9,0],[-5,1.3],[6,-5],[-10,-2.5]];
  const gravy=sauce(1,1,1,1);
</script>

{#snippet restBoard()}
  <g transform="translate(27 105) scale(.83 .44)">{@render board()}</g>
{/snippet}
{#snippet probe(x:number,y:number,scale:number,t:number)}
  <g transform="translate({x+(thick[0]-160)*scale} {y+(thick[1]-93)*scale}) scale(.94) translate(-171 -134)">{@render thermometer(.68+.19*t,'63°C')}</g>
{/snippet}

{#snippet braise()}
  {@const covered=ease(p,.02,.155)}
  {@const set=ease(p,.155,.265)}
  {@const insert=ease(p,.27,.39)}
  {@const close=ease(p,.395,.47)}
  {@const cook=ease(p,.47,.69)}
  {@const open=ease(p,.685,.765)}
  {@const uncover=ease(p,.771,.878)}
  {@const size=1-.29*set-.25*insert}
  {@const y=93+36*set-43*insert}
  {#snippet dish()}
    <g transform="translate(160 {y}) scale({size}) translate(-160 -93)">
      {@render stew(cook)}
      {#if covered<1}{@render simmerRings(p,1-covered)}{/if}
      {#if covered<1 || uncover>0}<g transform="translate(163 71)">{@render steam(p,.65*(1-covered+uncover))}</g>{/if}
      {#if covered>0 && uncover<1}
        <g transform="translate({160+38*(1-covered)-207*uncover} {93-38*(1-covered)-38*Math.sin(uncover*Math.PI)+26*uncover}) rotate({10*(1-covered)-18*uncover})" opacity={Math.min(1,covered*4)*(1-ease(uncover,.68,1))}>{@render lid()}</g>
      {/if}
    </g>
  {/snippet}
  {#if set<1}<g opacity={1-set}>{@render burner(160,177,.44*(1-set))}</g>{/if}
  {#if set>0}<g opacity={set}><KitchenOven heat={.70} setting="180°C" timing="2 h" door={1-close+open}>
    {#if insert===1}{@render dish()}{/if}
  </KitchenOven></g>{/if}
  {#if insert<1}{@render dish()}{/if}
  {#if cook>0 && open<1}<g transform="translate(-22 13)" opacity={ease(cook,0,.12)*(1-open)}>{@render timer('2 h',cook)}</g>{/if}
  {#if p>.873}{@render probe(160,y,size,ease(p,.873,.968))}{/if}
{/snippet}

{#snippet rest()}
  {@const retract=ease(p,.008,.16)}
  {@const out=ease(p,.158,.36)}
  {@const counter=ease(p,.356,.53)}
  {@const size=.46+.25*out+.29*counter}
  {@const y=86+43*out-36*counter-6*Math.sin(Math.PI*counter)}
  <g opacity={1-counter}><KitchenOven heat={.70} setting="180°C" timing="2 h" door={1}/></g>
  {#if counter>0}<g opacity={counter}>{@render restBoard()}</g>{/if}
  <g transform="translate(160 {y}) scale({size}) translate(-160 -93)">{@render stew(1)}
    <g transform="translate(161 73)">{@render steam(p,.79-.51*ease(p,.53,.98))}</g>
  </g>
  {#if retract<1}{@render probe(160,y,size,1-retract)}{/if}
  {#if counter>.85}<g opacity={ease(counter,.85,1)}>{@render timer('3 min',part(p,.53,.965))}</g>{/if}
{/snippet}

{#snippet garnish()}
  {@render restBoard()}
  {@render stew(1)}
  <g transform="translate(165 75)">{@render steam(p,.28)}</g>
  {@render batch(chillies,part(p,.013,.51),148,60,44,1,0)}
  {#if p>.485}{@render batch(garnishNuts,part(p,.485,.947),186,60,43,1,0)}{/if}
{/snippet}

{#snippet serve()}
  {@const space=ease(p,.005,.16)}
  {@const hero=ease(p,.88,.989)}
  {@const t=2*part(p,.16,.877)}
  {@const n=Math.min(1,Math.floor(t))}
  {@const f=t-n}
  {@const px=mix(160,88,space)-24*hero}
  {@const py=mix(93,92,space)-9*hero}
  {@const ps=1-.43*space-.17*hero}
  {@const plateX=216+8*(1-space)-33*hero}
  {@const plateY=138-10*hero}
  {@const plateScale=1+.22*hero}
  {@const meat=beefSites[servings[n]]}
  {@const srcX=px+(meat[0]-160)*ps}
  {@const srcY=py+(meat[1]-93)*ps}
  {@const dip=ease(f,.013,.15)-ease(f,.19,.32)}
  {@const travel=ease(f,.22,.52)-ease(f,.81,.99)}
  {@const destX=plateX+(n?34:10)*plateScale}
  {@const destY=plateY+(n?-2:6)*plateScale}
  {@const captured=ease(f,.125,.192)}
  {@const drained=ease(f,.54,.754)}
  {@const full=captured*(1-drained)}
  {@const angle=44*(ease(f,.50,.61)-ease(f,.77,.87))}
  {@const lx=mix(srcX,destX-6,travel)}
  {@const ly=mix(srcY-18*(1-dip),destY-30,travel)-25*Math.sin(Math.PI*travel)}
  {@const ladleOpacity=ease(p,.145,.16)-ease(p,.854,.895)}
  <g transform="translate({px} {py}) scale({ps}) translate(-160 -93)">
    {@render restBoard()}{@render stew(1,true,n+captured)}
  </g>
  <g transform="translate({plateX} {plateY}) scale({plateScale})" opacity={ease(space,.40,1)}>
    <g transform="scale(1.34 1.41)">{@render plate()}</g>
    {#each servings as s,j (s)}
      {@const pool=ease(t-j,.555,.795)}
      {#if pool>0}<g transform="translate({j?34:10} {j?-2:6}) scale({Math.sqrt(pool)} {pool})"><path d="M-24 0Q-25 -5 -18 -8Q-12 -12 -3 -10Q7 -14 14 -9Q25 -9 27 -3Q30 5 17 8Q3 13 -6 10Q-21 11 -24 4Z" fill={gravy} stroke="#aa653a" stroke-width="1.1"/><path d="M-20 1q2 -4 8 -5m19 11 8 -1.5" fill="none" stroke="#e9b476" stroke-width="1.4"/></g>{/if}
    {/each}
    <g transform="translate(-34 -3) rotate(-6)">{@render riceMound(40,13,1)}</g>
  </g>
  {#if drained>0 && drained<1}
    {@const head=part(f,.535,.578)}
    {@const tail=part(f,.704,.754)}
    <path d="M{lx+7} {ly+4}Q{destX+1} {ly+13} {destX} {destY}" fill="none" stroke={gravy} stroke-width="5.1" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>
  {/if}
  {#if ladleOpacity>0}<g transform="translate({lx} {ly}) rotate({angle}) scale(.88) translate(11 0)" opacity={ladleOpacity}><KitchenLadle {full} liquid={gravy}/></g>{/if}
  {#each servings as s,j (s)}
    {@const loaded=ease(t-j,.125,.192)}
    {#if loaded>0}
      {#each bits as kind,i (`${kind}${i}`)}
        {@const drop=part(t-j,.568+i*.022,.722+i*.019)}
        {@const dx=destinations[i][0]}
        {@const dy=destinations[i][1]}
        {@const tx=plateX+plateScale*((j?34:10)+dx)}
        {@const ty=plateY+plateScale*((j?-2:6)+dy)}
        {@const x=mix(lx+dx*.42,tx,drop)}
        {@const y=mix(ly-2+dy*.35,ty,drop*drop)}
        <g transform="translate({x} {y}) rotate({(i*19-17)*(1+j*.35)+angle*(1-drop)}) scale({mix(.38,(i===0?.81:i===1?.79:.68)*plateScale,drop)*Math.sqrt(loaded)})">
          {#if kind==='beef'}{@render beef(1,.70)}{:else}{@render bite(kind,1,i+j)}{/if}
        </g>
      {/each}
    {/if}
  {/each}
{/snippet}

{#if step===14}{@render braise()}{:else if step===15}{@render rest()}{:else if step===17}{@render garnish()}{:else if step===18}{@render serve()}{/if}
