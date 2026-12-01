<svelte:options namespace="svg" />
<script lang="ts">
  import Grill from './CurryKebabs.svelte';
  import { flesh, fruit } from './GrilledEggplantWithCoconutMilkFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { arc, fan, stalk } from './TortangTalongFood.svelte';
  let {step, progress:p, id}: {step:number; progress:number; id:string} = $props();
  const grillAt = [[109,98],[184,98],[106,126],[181,126]];
  const peelAt = [[64,95],[139,95],[60,128],[139,128]];
  const pressAt = [[99,100],[219,100],[95,144],[219,144]];
  const trayX = (i:number) => 206+23*i;
  const trayY = (i:number) => 114+3*(i%2);
  const lean = 62*Math.PI/180;
</script>

{#if step===1}
  {@const t = part(p,.04,.94)*4}
  {@const n = Math.min(3,Math.floor(t))}
  {@const f = t-n}
  {@const next = grillAt[Math.min(3,n+1)]}
  {@const turn = ease(f,.17,.68)}
  {@const travel = ease(f,.78,1)}
  <Grill step={5} progress={1}/>
  {#each grillAt as pos,i (pos)}
    {@const flip = ease(t,i+.17,i+.68)}
    {@const lift = arc(flip)}
    {@const face = -Math.cos(Math.PI*flip)}
    {@const char = .52*ease(p,.04,.54)+.48*ease(t,i+.46,i+.93)}
    <g transform="translate({pos[0]} {pos[1]-8*lift}) rotate({-4-10*lift}) scale(.61 {.58-.15*char}) skewX({14*lift})">
      {#if lift>.001}
        <path d={flesh} transform="scale(1 {.85*lift})" fill={`hsl(${mix(322,384,char)} ${mix(20,14,char)}% ${mix(35,21,char)}%)`} stroke="#493a38"/>
      {/if}
      <g transform="scale(1 {face})">{@render fruit(id,char)}{@render stalk(char<.5 ? 1 : 0)}</g>
    </g>
  {/each}
  <g transform="translate({mix(grillAt[n][0],next[0],travel)} {mix(grillAt[n][1],next[1],travel)-8*arc(turn)-18*(1-ease(f,0,.15))-18*ease(f,.72,.84)*(1-travel)}) rotate({-13-15*arc(turn)}) scale(.72)" opacity={1-ease(p,.928,.985)}>{@render tongs(1-ease(f,.04,.17)+ease(f,.69,.78))}</g>
{:else if step===2}
  {@const t = 4*part(p,.12,.96)}
  {@const n = Math.min(3,Math.floor(t))}
  {@const f = t-n}
  <g transform="translate(-13 -10) scale(.71 1.05)">{@render board()}</g>
  <g transform="translate(241 117) scale(.86 1.65)">{@render plate()}</g>
  {#each peelAt as pos,i (pos)}
    {@const q = part(t-i)}
    {@const peel = ease(q,.075,.42)}
    {@const throwSkin = ease(q,.42,.55)}
    {@const carry = ease(q,.69,.90)}
    {@const x = mix(pos[0],trayX(i),carry)}
    {@const y = mix(pos[1],trayY(i),carry)-28*arc(carry)}
    {@const width = mix(.62,.48,carry)}
    {@const height = mix(.56,.46,carry)}
    <g transform="translate({x} {y}) rotate({62*carry}) scale({width} {height})">
      <use href="#{id}-flesh"/>
      {#if peel<1}
        <clipPath id="{id}-skin-{i}"><rect x={mix(-54,57,peel)} y="-24" width={111*(1-peel)} height="50"/></clipPath>
        <use href="#{id}-burnt" clip-path="url(#{id}-skin-{i})"/>
      {/if}
      {@render stalk()}
    </g>
    {#if peel>0}
      {@const peelX = mix(pos[0]+.62*mix(-46,55,peel),46+34*i,throwSkin)}
      {@const peelY = mix(pos[1]-4-13*peel,159+2*(i%2),throwSkin)-11*arc(throwSkin)}
      <g transform="translate({peelX} {peelY}) rotate({-10*peel+30*throwSkin}) scale({peel} {.8*peel})">
        <path d="M0 0Q-7 -8 -15 -3Q-23 4 -14 11Q-8 15 -7 18Q-1 18 2 15Q1 8 -6 6Q-15 2 -9 0Q-4 -1 -2 4Z" fill="#503d32" stroke="#3d322c" stroke-width="1.3"/>
        <path d="M-12 -2q-8 4 -2 10l5 4 M-5 8l5 6" fill="none" stroke="#a28a69" stroke-width="1.3"/>
      </g>
    {/if}
    {#if p<.13}<path d="M{pos[0]+5} {pos[1]-14}q-5 -6 -1 -11t-1 -11" stroke="#c6b59e" stroke-width="1.7" fill="none" opacity={1-ease(p,0,.12)}/>{/if}
  {/each}
  {@const pos = peelAt[n]}
  {@const rip = ease(f,.075,.42)}
  {@const away = ease(f,.42,.55)}
  {@const back = ease(f,.56,.67)}
  {@const carry = ease(f,.69,.90)}
  {@const travel = ease(f,.92,1)}
  {@const angle = lean*carry}
  {@const carryX = mix(pos[0],trayX(n),carry)-49*mix(.62,.48,carry)*Math.cos(angle)+6*mix(.56,.46,carry)*Math.sin(angle)}
  {@const carryY = mix(pos[1],trayY(n),carry)-28*arc(carry)-49*mix(.62,.48,carry)*Math.sin(angle)-6*mix(.56,.46,carry)*Math.cos(angle)}
  {@const jawX = mix(mix(mix(pos[0]+.62*mix(-46,55,rip),46+34*n,away),carryX,back),peelAt[Math.min(3,n+1)][0]-.62*46,travel)}
  {@const jawY = mix(mix(mix(pos[1]-4-13*rip,159+2*(n%2),away)-11*arc(away),carryY,back)-12*arc(back),peelAt[Math.min(3,n+1)][1]-24,travel)-20*(1-ease(f,0,.075))}
  <g transform="translate({jawX} {jawY}) rotate(-14) scale(.61)" opacity={ease(p,.075,.12)-ease(p,.95,.99)}>{@render tongs(1-ease(f,0,.075)+ease(f,.54,.57)-ease(f,.62,.68)+ease(f,.90,.96))}</g>
{:else if step===5}
  {@const t = 8*part(p,.03,.95)}
  {@const k = Math.min(7,Math.floor(t))}
  {@const f = t-k}
  {@const n = Math.floor(k/2)}
  {@const next = Math.min(7,k+1)}
  {@const travel = ease(f,.74,1)}
  {@const hit = ease(f,.04,.33)-ease(f,.57,.81)}
  {@render board()}
  {#each pressAt as pos,i (pos)}
    {@const first = ease(t,2*i+.31,2*i+.53)}
    {@const last = ease(t,2*i+1.31,2*i+1.53)}
    <g transform="translate({pos[0]} {pos[1]}) scale(.84 .60)">
      {@render fan(id,(first+last)/2)}
      {#each [-9,27] as location,j (location)}
        <g opacity={j===0 ? first : last} transform="translate({location} 1) rotate(-17)" stroke="#9f8252" stroke-width="1.5" fill="none">
          {#each [-6,-2,2,6] as dx (dx)}<path d="M{dx} -4 l1 8"/>{/each}
        </g>
      {/each}
    </g>
  {/each}
  <g transform="translate({mix(pressAt[n][0]+(k%2?27:-9)*.84,pressAt[Math.floor(next/2)][0]+(next%2?27:-9)*.84,travel)} {mix(pressAt[n][1],pressAt[Math.floor(next/2)][1],travel)-24*(1-hit)+3*ease(f,.33,.52)*(1-ease(f,.57,.81))}) rotate({-30+12*hit}) scale(.92)" opacity={1-ease(p,.94,.99)}>{@render fork()}</g>
{/if}
