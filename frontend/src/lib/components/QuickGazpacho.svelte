<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './QuickGazpachoPrep.svelte';
  import Blender from './AjiBreadSauce.svelte';
  import { jug } from './AjiFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { bowl, spoon, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { shaker, tongs } from './KatsuCoating.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { cutPiece } from './SpaghettiAllaPuttanescaFood.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { sites } from './MejadraKitchen.svelte';

  let {step, progress:p}: {step:number; progress:number} = $props();
  const id = $props.id();
  const vegetables = sites(19);
  const flakes = sites(16);
  const dish = {x:146,y:49,r:67,s:.64};
  const cubes = [
    {sx:235,sy:135,dx:-25,dy:1,a:-12},
    {sx:259,sy:131,dx:20,dy:-4,a:14},
    {sx:256,sy:147,dx:5,dy:7,a:-6}
  ];
  const passata = '#b64030', juice = '#c9cd7e', vinegar = '#a77243';
  const smoothRed = '#d25e43';
  const soupColor = (t:number) => `rgb(${182+28*t} ${64+30*t} ${48+19*t})`;
  // A tilted vessel empties over the higher of its lip and inner shoulder.
  const spillHeight = (slope:number, lipX:number, lipY:number, shoulderX:number, shoulderY:number) =>
    Math.min(lipY-lipX*slope, shoulderY-shoulderX*slope);
</script>

{#snippet motor(run:boolean)}
  <g clip-path="url(#{id}-motor)"><Blender step={8} progress={run?.5:0} /></g>
{/snippet}
{#snippet lid(open:number)}
  <g transform="translate({93*open} {114*open-51*Math.sin(Math.PI*open)}) rotate({7*open} 157 52)">
    <g clip-path="url(#{id}-cap)"><Blender step={8} progress={1} /></g>
  </g>
{/snippet}

<!-- Local coordinates follow the detachable jug, including while it tips. -->
{#snippet pitcher(level:number, fine:number, angle=0, spin=0, seasoning=0, flow=0)}
  {@const slope = -Math.tan(angle*Math.PI/180)}
  {@const h = Math.max(34-56*level,spillHeight(slope,-37,-42,-27,-31))}
  {@render jug(0,0,0)}
  {#if level>0}
    <g clip-path="url(#{id}-inside)">
      <path d="M-48 {h-48*slope} L42 {h+42*slope} V650 H-48Z" stroke="none" fill={soupColor(fine)} />
      <path d="M-47 {h-47*slope} Q-6 {h-6*slope+4} 40 {h+40*slope}" stroke={fine>.5?'#ee9670':'#db7355'} fill="none" stroke-width="2.5" />
      {#if spin>0}<g opacity={Math.sin(Math.PI*spin)} fill="none" stroke="#f2a77e" stroke-width="1.7">
        <path d="M-21 {h+3} q13 5 38 -1 m-32 6 q12 5 25 -1 m-21 6q6 4 14 0" transform="translate({2*Math.sin(spin*24)} 0)" />
      </g>{/if}
      {#if seasoning>0}
        {#each flakes as g (g.i)}
          {#if g.i<seasoning*flakes.length}<ellipse cx={g.x*21} cy={h+g.x*21*slope+2+g.y*1.7} rx=".86" ry=".59" fill="#773c2e" stroke="none" />{/if}
        {/each}
      {/if}
    </g>
  {/if}
  {#if flow>0}<path d="M-26 -30 L-39 -44" stroke={smoothRed} stroke-width={5.5*flow} fill="none" />{/if}
  <path d="M-24 -27l4 24 M16 -21h6m-7 9h6m-7 9h6m-7 9h6" stroke="#e9eee4" stroke-width="1.5" opacity=".77" fill="none" />
{/snippet}

{#snippet morsel(i:number)}
  {#if i===18}<g transform="scale(.60)">{@render garlicMash()}</g>
  {:else if i>12}{@render cutPiece('chilli',i)}
  {:else}
    <path d="M-6 -3 Q-2 -5 5 -4 L6 1 4 4 -5 4Z" fill={i%3?'#da5741':'#cd4734'} stroke="#9b402c" stroke-width=".95" />
    <path d="M-5 -2 Q0 -3 4 -3 L3 0 Q0 -1 -4 1Z" fill="#ee9264" stroke="none" />
  {/if}
{/snippet}

{#snippet pourCup(t:number, x:number, tx:number, top:number, color:string, level:number, size:number)}
  {@const empty = part(t,.24,.8)}
  {@const flow = ease(t,.22,.28)-ease(t,.76,.82)}
  {@const fullHeight = 19-38*level}
  {@const firstTip = Math.atan((fullHeight+24)/26)*180/Math.PI}
  {@const angle = mix(firstTip,85,empty)*(ease(t,.04,.22)-ease(t,.82,1))}
  {@const slope = Math.tan(angle*Math.PI/180)}
  {@const h = Math.max(fullHeight,spillHeight(slope,-26,-24,-20,-17))}
  {@render stream(x,47,tx,top,color,4.7,flow)}
  <g transform="translate({x} 47) rotate({-angle}) scale({size}) translate(27 25)">
    {@render measuringCup(0)}
    {#if empty<1}
      <g clip-path="url(#{id}-cup)">
        <path d="M-28 {h-28*slope} L24 {h+24*slope} V550 H-28Z" fill={color} fill-opacity=".92" stroke="none" />
      </g>
    {/if}
    {#if flow>0}<path d="M-19 -16 L-27 -25" fill="none" stroke={color} stroke-width={3.8*flow} />{/if}
  </g>
{/snippet}

{#snippet blend()}
  {@const tomato = part(p,0,.225)}
  {@const load = part(p,.19,.425)}
  {@const citrus = part(p,.425,.56)}
  {@const sherry = part(p,.56,.67)}
  {@const spin = part(p,.755,.966)}
  {@const fine = ease(spin,.03,.93)}
  {@const theta = spin*7*Math.PI}
  {@const level = .66*part(tomato,.24,.8)+.24*ease(load,.48,.80)+.086*part(citrus,.24,.8)+.014*ease(sherry,.38,.72)}
  {@const top = 99+34-level*56}
  {@const wobble = 1.1*Math.sin(theta*2)*Math.sin(Math.PI*spin)}
  {@const appear = ease(p,.175,.20)}
  {@const clearDish = ease(load,.85,1)}
  {@render motor(spin>0 && spin<1)}
  <g transform="translate({158+wobble} 99)">{@render pitcher(level,fine,0,spin)}</g>
  {#if p<.233}<g opacity={1-ease(p,.205,.233)}>{@render pourCup(tomato,165,154,top,passata,1,.82)}</g>{/if}
  {#if appear>0 && clearDish<1}<g opacity={appear*(1-clearDish)} transform="translate({-55*clearDish} {-15*clearDish})"><g transform={tipped(load,dish)}>{@render plate()}</g></g>{/if}
  {#if appear>0 && fine<1}
    {#each vegetables as s (s.i)}
      {@const radius = 20*(1-.55*fine)}
      {@const tx = 158+wobble+radius*(s.x*Math.cos(theta)-s.y*Math.sin(theta))}
      {@const ty = mix(top+2+4*s.y,top+14+(s.y*Math.cos(theta)+s.x*Math.sin(theta))*9,fine)}
      {@const pos = transfer(load,dish,s.x*51,s.y*13,tx,ty,s.i)}
      <g transform="translate({pos.x} {pos.y}) rotate({s.angle+pos.turn+spin*240}) scale({mix(.78,.87,pos.fall)*(1-fine)})" opacity={appear}>
        {@render morsel(s.i)}
      </g>
    {/each}
  {/if}
  {#if p>=.412 && p<.567}<g opacity={ease(p,.412,.427)-ease(p,.545,.567)}>{@render pourCup(citrus,171,165,top,juice,.36,.78)}</g>{/if}
  {#if p>=.546 && p<.683}
    {@const tip = ease(sherry,.12,.38)-ease(sherry,.72,.95)}
    {@const left = 1-ease(sherry,.36,.70)}
    <g opacity={ease(p,.546,.56)-ease(p,.66,.683)}>
      {@render stream(159,52,156,top,vinegar,2.4,ease(sherry,.36,.45)-ease(sherry,.65,.76))}
      <g transform="translate(164 49) rotate({-32*tip}) scale(.79)">{@render spoon()}
        {#if left>0}<ellipse cx={-5*(1-left)} cy="-1" rx={10.8*left} ry={4.25*left} transform="rotate(-20)" fill={vinegar} stroke="none" />{/if}
      </g>
    </g>
  {/if}
  <g transform="translate({wobble} 0)">{@render lid(1-ease(p,.669,.75))}</g>
{/snippet}

{#snippet taste()}
  {@const open = ease(p,.015,.185)}
  {@const down = ease(p,.18,.34)}
  {@const scoop = ease(p,.33,.41)}
  {@const carry = ease(p,.40,.52)}
  {@const add = part(p,.565,.965)}
  {@const sx = mix(216,151,down)+69*carry}
  {@const sy = mix(48,80,down)-48*carry}
  {@render motor(false)}<g transform="translate(158 99)">{@render pitcher(1,1,0,0,ease(add,.27,.87))}</g>
  {@render lid(open)}
  {#if p>.14 && p<.595}
    <g transform="translate({sx} {sy}) rotate({16-20*down+30*carry}) scale(.83)" opacity={ease(p,.14,.18)-ease(p,.545,.595)}>
      {@render spoon()}<ellipse rx={10.9*scoop} ry={4.5*scoop} transform="rotate(-19)" fill={smoothRed} stroke="none" />
    </g>
  {/if}
  {#if p>.55 && p<.984}
    <g opacity={ease(p,.55,.615)-ease(p,.90,.984)} transform="translate(0 {-28-15*(1-ease(add,0,.13)+ease(add,.86,1))})">{@render shaker(157,true,add)}</g>
    {#each flakes as s (s.i)}
      {@const drop = part(add,.16+s.i*.027,.45+s.i*.027)}
      {#if drop>0 && drop<1}<circle cx={mix(158+4*Math.sin(s.i),158+20*s.x,drop)} cy={mix(36,78+1.7*s.y,drop*drop)} r="1.15" fill="#624331" stroke="none" />{/if}
    {/each}
  {/if}
{/snippet}

{#snippet ice()}
  <path d="M-8 -7 Q-7 -9 -5 -9 L4 -10 9 -5 8 5 Q8 7 5 8 L-4 9 -10 4Z" fill="#c1e0e0" stroke="#65939a" stroke-width="1.1" />
  <path d="M-8 -7 -1 -3 8 -5 3 -9Z" fill="#e9f5ee" stroke="none" />
  <path d="M-1 -3 -2 7 M-7 -6l5 3 9 -2" fill="none" stroke="#95bfc4" stroke-width="1" />
  <path d="M-6 -4l-.7 5 M2 0l3 -.5" fill="none" stroke="#f1fbf3" stroke-width="1.7" />
{/snippet}

{#snippet serve()}
  {@const approach = ease(p,.025,.225)}
  {@const filled = ease(p,.239,.501)}
  {@const retire = ease(p,.506,.622)}
  {@const centre = ease(p,.935,1)}
  {@const size = mix(1,.84,approach)}
  {@const lipX = mix(118,121,approach)+196*retire}
  {@const lipY = mix(54,73,approach)-10*Math.sin(approach*Math.PI)-52*retire}
  {@const angle = -30*approach-54*filled+69*retire}
  {@const bx = mix(-78,117,approach)+43*centre}
  {@const by = 132}
  {@const tc = 3*part(p,.592,.944)}
  {@const k = Math.min(2,Math.floor(tc))}
  {@const stage = tc-k}
  {@const plateIn = ease(p,.489,.59)-ease(p,.94,1)}
  {@const flow = ease(p,.233,.263)-ease(p,.479,.506)}
  <g transform="translate({240*approach} 0)" opacity={1-approach}>{@render motor(false)}{@render lid(1)}</g>
  <g transform="translate({bx} {by}) scale(1.09 .98)">
    {@render bowl()}
    {#if filled>0}
      <ellipse cx={5*(1-filled)} cy={4*(1-filled)} rx={63*Math.sqrt(filled)} ry={13.1*Math.sqrt(filled)} fill={smoothRed} stroke="#aa4934" stroke-width="1.1" />
      <g opacity={filled} fill="none" stroke="#f29c72" stroke-width="1.7"><path d="M-47 -4 q8 -4 22 -4 M17 8q18 1 29 -4" /></g>
      {#each flakes as s (s.i)}<ellipse cx={53*s.x*Math.sqrt(filled)} cy={10*s.y*Math.sqrt(filled)} rx=".8" ry=".55" fill="#893e30" stroke="none" opacity={filled} />{/each}
    {/if}
  </g>
  {#if retire<1}
    <g transform="translate({lipX} {lipY}) rotate({angle}) scale({size}) translate(40 45)" opacity={1-ease(retire,.55,1)}>{@render pitcher(1-filled,1,angle,0,1,flow)}</g>
    {@render stream(lipX,lipY,117,by+2*(1-filled),smoothRed,6.6,flow)}
  {/if}
  {#if plateIn>0}<g transform="translate({250+86*(1-plateIn)} 140) scale(.59 .78)">{@render plate()}</g>{/if}
  {#each cubes as c,i (c.sx)}
    {@const t = part(tc-i)}
    {@const carry = ease(t,.23,.63)}
    {@const fall = part(t,.63,.78)}
    {@const impact = ease(t,.78,.85)-ease(t,.85,.98)}
    {@const x = mix(c.sx+86*(1-plateIn),bx+c.dx,carry)}
    {@const y = mix(c.sy,by+c.dy-23,carry)-26*Math.sin(Math.PI*carry)+23*fall*fall+3*impact}
    <g transform="translate({x} {y}) rotate({c.a+11*carry})" opacity={Math.max(plateIn,carry)}>
      <clipPath id="{id}-cube-{i}"><rect x="-14" y="-14" width="28" height={28-11*ease(t,.76,.83)} /></clipPath>
      <g clip-path="url(#{id}-cube-{i})">{@render ice()}</g>
    </g>
    {#if t>=.78 && t<1}<ellipse cx={x} cy={by+c.dy+3} rx={8+14*part(t,.78,1)} ry={1+4*part(t,.78,1)} fill="none" stroke="#f4ab83" stroke-width="1.2" opacity={1-ease(t,.83,1)} />{/if}
  {/each}
  {#if p>.56 && p<.972}
    {@const c = cubes[k]}
    {@const move = ease(stage,.23,.63)}
    {@const back = ease(stage,.70,1)}
    {@const next = cubes[Math.min(2,k+1)]}
    {@const leave = ease(p,.94,.972)}
    {@const x = mix(mix(c.sx,bx+c.dx,move),next.sx,back)+29*leave}
    {@const y = mix(mix(c.sy,by+c.dy-23,move)-26*Math.sin(Math.PI*move),next.sy-24,back)-24*(1-ease(stage,0,.14))-43*leave}
    <g transform="translate({x} {y+24*back*(1-ease(stage,0,.14))}) rotate(4) scale(.81)" opacity={ease(p,.56,.591)-leave}>{@render tongs(1-ease(stage,.14,.23)+ease(stage,.63,.71))}</g>
  {/if}
{/snippet}

<g stroke="#493a30" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=4}<Prep {step} progress={p} />
  {:else if step>=5 && step<=7}
    <defs>
      <clipPath id="{id}-inside"><path d="M-37 -42 L27 -42 L21 31 Q5 37 -17 32 L-27 -31Z" /></clipPath>
      <clipPath id="{id}-cup"><path d="M-26 -24 L-16 -22 H21 L17 20 Q0 24 -16 20 L-20 -17Z" /></clipPath>
      <clipPath id="{id}-motor"><rect x="113" y="139" width="90" height="46" /></clipPath>
      <clipPath id="{id}-cap"><rect x="115" y="35" width="78" height="22" /></clipPath>
    </defs>
    <g transform="translate(0 10)">
      {#if step===5}{@render blend()}{:else if step===6}{@render taste()}{:else}{@render serve()}{/if}
    </g>
  {/if}
</g>
