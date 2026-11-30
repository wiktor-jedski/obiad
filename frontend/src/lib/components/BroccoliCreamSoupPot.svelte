<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { burner, counterBase, panToCounter } from './CarbonaraFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { seasoning } from './BeefStroganoffFood.svelte';
  import { cupPour, lid } from './OssobucoFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { timer } from './PadThai.svelte';
  import { board, onionDie, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { broth, crown, smoothSurface, stalkPiece } from './BroccoliCreamSoupFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  type Food = { kind: 'floret'|'stalk'|'onion'; x:number; y:number; bx:number; by:number; a:number; size:number; reserved?:boolean };
  const chunks: Food[] = ([
    {kind:'floret',x:124,y:110,bx:77,by:119,a:-34,size:.81},
    {kind:'floret',x:151,y:102,bx:115,by:106,a:-9,size:.88},
    {kind:'floret',x:195,y:107,bx:143,by:140,a:36,size:.79},
    {kind:'floret',x:163,y:113,bx:78,by:151,a:-21,size:.63,reserved:true},
    {kind:'floret',x:184,y:114,bx:136,by:95,a:17,size:.66,reserved:true},
    ...Array.from({length:7},(_,i): Food => ({kind:'stalk',x:115+(i*29%90),y:107+(i*11%15),bx:172+i%3*17,by:103+Math.floor(i/3)*17,a:i*17-35,size:.9})),
    ...Array.from({length:17},(_,i): Food => ({kind:'onion',x:117+(i*19%89),y:107+(i*9%15),bx:220+(i*17%44),by:100+(i*13%48),a:i*31,size:.55+(i%3)*.07})),
  ] satisfies Food[]).sort((a,b)=>a.y-b.y);
  const reserved = chunks.filter(c=>c.reserved);
  const boilingSites = [[111,113],[131,122],[149,124],[169,122],[193,120],[209,114],[171,106]];
  const boardTip = $derived(ease(p,.02,.28));
  const cook = $derived(step<=9?0:step===10?ease(p,.33,.94):1);
  const blend = $derived(step===12?ease(p,.49,.82):step===13?1:0);
  const move = $derived(step===12?ease(p,.02,.27):step===13?1:0);
  const liquid = $derived(step<8?0:step===8?ease(p,.23,.80):1);
  const heat = $derived(step<=8?0:step===9?ease(p,.04,.62):step===10?1-.76*ease(p,.08,.32):step===11?.24:0);
</script>

{#snippet food(c:Food)}
  {#if c.kind==='floret'}{@render crown(cook)}{:else if c.kind==='stalk'}{@render stalkPiece()}{:else}{@render onionDie()}{/if}
{/snippet}

{#snippet contents()}
  {#each chunks as c,i (c)}
    {#if !(step>=11 && c.reserved) && blend<1}
      {@const cutover = .36+(264-c.bx)*.00165}
      {@const slide = step===7?ease(p,cutover-.20,cutover):1}
      {@const drop = step===7?ease(p,cutover,cutover+.23):1}
      {@const a = boardTip*22*Math.PI/180}
      {@const dx = .46*(c.bx-275)*(1-slide)}
      {@const dy = .53*(c.by-128)*(1-slide)}
      {@const sx = 149+Math.cos(a)*dx-Math.sin(a)*dy}
      {@const sy = 77+Math.sin(a)*dx+Math.cos(a)*dy}
      {@const softened = cook*(c.kind==='floret'?2:1)}
      {@const vortex = Math.PI*2*blend+i*.46}
      {@const churn = step===12?Math.sin(blend*Math.PI):0}
      {@const float = step===9?1.5*heat*Math.sin(p*23+i):0}
      {@const x = mix(mix(sx,c.x,drop),161,blend)+14*churn*Math.cos(vortex)}
      {@const y = mix(sy,c.y+softened,drop*drop)+float+4*churn*Math.sin(vortex)}
      <g transform="translate({x} {y}) rotate({c.a+22*boardTip*(1-drop)+71*churn}) scale({c.size*mix(.58,1,drop)*(1-blend)})">{@render food(c)}</g>
    {/if}
  {/each}
{/snippet}

{#snippet stock()}
  {#if liquid>0}
    <ellipse cx="160" cy={115-3*liquid} rx={60*Math.sqrt(liquid)} ry={14.9*liquid} fill={broth} stroke="none" />
    <path d="M108 114 q5 4 16 6 M192 119 l9 -3" fill="none" stroke="#edda94" stroke-width={1.6*liquid} opacity={ease(liquid,.8,1)} />
  {/if}
{/snippet}

{#snippet potLid(up:number)}
  <g transform="translate({160+42*up} {111-67*up}) rotate({18*up}) scale(.655 .94)" opacity={1-ease(up,.76,1)}>{@render lid()}</g>
{/snippet}

{#snippet reserve()}
  {@const approach = ease(p,.20,.43)}
  {@const lift = ease(p,.43,.58)}
  {@const carry = ease(p,.56,.77)}
  {@const lower = ease(p,.75,.86)}
  {@const release = ease(p,.84,.93)}
  {@const away = ease(p,.88,1)}
  {@const x = mix(216,174,approach)+100*carry}
  {@const y = mix(77,119,approach)-42*lift+44*lower}
  <g transform="translate(279 134) scale(.49 .57)">{@render plate()}</g>
  {#if p>.18 && away<1}
    <g transform="translate({x+18*away} {y-16*away}) rotate({-21*release}) scale(.83)" opacity={ease(p,.18,.27)*(1-away)}>{@render slotted()}</g>
  {/if}
  {#each reserved as c,i (c)}
    <g transform="translate({c.x+100*carry+(3+4*i)*release} {c.y+2-42*lift+44*lower+(13-i*4)*release}) rotate({c.a+13*release}) scale({c.size})">{@render crown()}</g>
  {/each}
{/snippet}

{#snippet blender()}
  {@const enter = ease(p,.27,.46)}
  {@const run = part(p,.48,.83)}
  {@const out = ease(p,.85,.98)}
  {@const swirl = Math.sin(run*4*Math.PI)}
  {@const x = mix(212,161,enter)+14*swirl+40*out}
  {@const y = mix(78,124,enter)-59*out}
  <clipPath id="{id}-waterline"><rect x="55" y="-140" width="248" height="253" /></clipPath>
  {#if enter>0 && out<1}
    <g clip-path="url(#{id}-waterline)" opacity={ease(enter,0,.24)*(1-ease(out,.71,1))}>
      <g transform="translate({x} {y}) rotate({30-15*enter+4*swirl+18*out})">
        <path d="M-3 -47 H3 L3 -10 Q10 -9 12 -2 L13 3 L8 4 5 1 1 4 -4 1 -8 3 -13 1 -11 -4 Q-9 -10 -3 -10Z" fill="#b8cbca" stroke="#566a69" stroke-width="1.7" />
        <path d="M-1 -44 V-12 M-8 -3 Q-7 -6 -4 -7" fill="none" stroke="#eff2dd" stroke-width="1.7" />
        <path d="M-6 -44 Q-8 -52 -7 -59 Q-11 -70 -10 -86 Q-9 -95 1 -95 Q12 -94 12 -84 L10 -61 Q5 -53 6 -44Z" fill="#e6dfc9" stroke="#536363" />
        <path d="M-8 -61 Q1 -58 10 -61 L7 -52 Q1 -49 -7 -52Z" fill="#779494" stroke="#536363" stroke-width="1.2" />
        <rect x="-4" y="-85" width="9" height="16" rx="4.3" fill="#597573" stroke="#455958" stroke-width="1.1" />
        <path d="M0 -81 V-78 M-2 -78 a2.5 2.5 0 1 0 4 0" fill="none" stroke="#e1e9d8" stroke-width=".9" />
      </g>
    </g>
  {/if}
  {#if run>0 && run<1}<g fill="none" stroke="#d3dc99" stroke-width="1.6" opacity={Math.sin(run*Math.PI)}>
    <path d="M{x-20} 114 C{x-26} 108 {x+15} 104 {x+18} 110 Q{x+19} 113 {x+7} 115 M{x-33} 117 Q{x-14} 124 {x+22} 117" />
  </g>{/if}
{/snippet}

{#if step>=12}{@render counterBase(move,0)}{:else}{@render burner(146,177,heat)}{/if}
<g transform={step>=12?panToCounter(move):undefined}>
  <g transform="translate({-14+146*move} 0)">
    <SoupVessel fill="#837557" />
    {@render stock()}
    {#if step===9 || step===10}
      {@const vigor = step===9?ease(p,.29,.88):heat}
      <clipPath id="{id}-broth"><ellipse cx="160" cy="112" rx="60" ry="14.9" /></clipPath>
      <g clip-path="url(#{id}-broth)" fill="none" stroke="#fff0bf" stroke-width="1.7" opacity={vigor}>
        {#each boilingSites as site,i (site)}
          {@const phase = (p*4+i*.37)%1}
          <ellipse cx={site[0]} cy={site[1]} rx={1+5*phase} ry={.8+2.7*phase} opacity={Math.sin(phase*Math.PI)} />
        {/each}
      </g>
    {/if}
    {#if blend>0}<g transform="translate(160 112)" opacity={blend}>{@render smoothSurface(step===13?ease(p,.17,.89):0)}</g>{/if}
    {#if step===7 && p<.97}
      <g transform="translate(149 77) rotate({boardTip*22}) scale(.46 .53) translate(-275 -128)" opacity={1-ease(p,.83,.97)}>{@render board()}</g>
    {/if}
    {@render contents()}
    {#if step===8}
      <g opacity={1-ease(p,.89,1)}>{@render cupPour(p,184,58,187,115,broth,.50,1.05)}</g>
    {:else if step===9 || step===10}
      {@const boil = step===9?ease(p,.29,.88):1}
      <g transform="translate(157 85)">{@render steam(p,boil*(step===10?1-ease(p,.04,.37):1))}</g>
      {#if step===10}
        {@const up = 1-ease(p,.03,.35)}
        {@render potLid(up)}
        <g transform="translate(221 99) scale(.43 .76)">{@render steam(p,1-up)}</g>
      {/if}
    {:else if step===11}
      {@render reserve()}
      {@render potLid(ease(p,.015,.25))}
    {:else if step===12}
      {@render blender()}
    {:else if step===13}
      {@render seasoning(p,144,177,114)}
    {/if}
  </g>
</g>
{#if step===10}<g opacity={ease(p,.31,.43)}>{@render timer('20 min',part(p,.35,.98))}</g>{/if}
