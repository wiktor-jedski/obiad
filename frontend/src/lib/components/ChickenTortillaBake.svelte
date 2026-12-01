<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { tin } from './RadishPieFood.svelte';
  import { cheeseStrand } from './StuffedPeppersWithMincedMeatAndZucchiniFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { board, bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { groups, tortillaCenter, rolled } from './ChickenTortillaFood.svelte';

  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const cx=(g:number)=>95.5+43*g;
  const cy=127;
  const angle=60*Math.PI/180;
  function surface(g:number,u:number,v:number) {
    return [cx(g)+.91*u*Math.cos(angle)-1.3*v*Math.sin(angle),cy+.60*(.91*u*Math.sin(angle)+1.3*v*Math.cos(angle))];
  }
  const grains=groups.flatMap(g=>Array.from({length:13},(_,j)=>{
    const u=-34+(j%7)*10.7+Math.floor(j/7)*3, v=j<7?-5:1;
    const [x,y]=surface(g,u,v+(j%3)*1.3);
    return {i:g*13+j,x,y,a:(j*39+g*7)%91-45};
  }));
  const creamClock=$derived(step===11?4*part(p,.02,.97):step>=12?4:0);
  const scatter=$derived(step===12?part(p,.015,.97):step===13?1:0);
  const melted=$derived(step===13?ease(p,.42,.76):0);
  const at=(x:number)=>.14+.56*part(x,72,250);
  const leave=$derived(ease(scatter,.84,1));
  const sourceX=(t:number)=>mix(72,250,part(t,.14,.70));
</script>

{#snippet workBoard(frame:number)}
  <g transform="translate(0 {-20*frame}) scale(1 {1-.52*frame}) translate(-25 -51) scale(1.17 1.44)">{@render board()}</g>
{/snippet}
{#snippet dish()}
  <g transform="translate(160 {cy}) scale(1.26 1.20)">{@render tin()}</g>
{/snippet}
{#snippet cream(g:number,spread:number)}
  {#if spread>0}
    <clipPath id="{id}-swipe-{g}"><rect x="-41" y="-15" width={83*spread} height="30" /></clipPath>
    <g clip-path="url(#{id}-swipe-{g})">
      <path d="M-40 -3 Q-40 -8 -34 -8 Q-29 -12 -22 -9 Q-13 -13 -4 -10 Q6 -13 14 -9 Q24 -12 31 -8 Q41 -8 39 -3 Q42 3 35 4 Q32 8 25 6 Q17 4 12 7 Q5 8 -1 5 Q-11 8 -19 6 Q-25 8 -29 4 Q-36 6 -39 2Z" fill="#fff5df" stroke="#cabb9d" stroke-width="1" />
      <path d="M-34 -4 Q-22 -8 -12 -5 T10 -6 M0 2 q13 -4 23 -2" fill="none" stroke="#e1d6b8" stroke-width="1.7" />
    </g>
  {/if}
  {#if melted>0}
    <g opacity={melted}>
      <path d="M-37 -2 Q-38 -8 -30 -7 Q-22 -11 -15 -8 Q-7 -12 2 -9 Q10 -12 18 -8 Q25 -10 32 -7 Q39 -7 38 -2 Q40 3 33 4 Q25 3 21 6 Q18 10 16 6 Q12 3 5 6 Q0 8 -7 4 Q-12 2 -17 5 Q-23 8 -27 4 Q-35 6 -37 -2Z" fill="#efc76e" stroke="#c89550" stroke-width="1.05" />
      <path d="M-30 -3q5-4 12-1 m13-2q3-2 8-1 m9 6q6-3 13-2" stroke="#ffe89a" fill="none" stroke-width="1.85" />
      <path d="M-23 -4q3-2 5 0l-2 2-4-.4Z m23 3q4-3 7-1l-2 2-5 1Z m21-4q2-2 4-.3l-2 1.8-2-.2Z" fill="#c68c47" stroke="none" />
    </g>
  {/if}
{/snippet}
{#snippet dressed()}
  {@render dish()}
  {#each groups as g (g)}
    <g transform="translate({cx(g)} {cy}) scale(1 .60) rotate(60) scale(.91 1.3)">
      {@render rolled(g)}{@render cream(g,ease(creamClock-g,.43,.79))}
    </g>
  {/each}
  {#if step===13 && melted<1}
    {#each grains as s (s.i)}<g transform="translate({s.x} {s.y}) rotate({s.a}) scale(.87 {1-.47*melted})" opacity={1-melted}>{@render cheeseStrand()}</g>{/each}
  {/if}
{/snippet}

{#if step===10}
  {@const stage=ease(p,.005,.20)}
  {@const path=4*part(p,.205,.94)}
  {@const away=ease(p,.90,.995)}
  <g opacity={1-away} transform="translate(0 {-58*away})">{@render workBoard(stage)}</g>
  <g transform="translate(0 {135*(1-stage)})">{@render dish()}</g>
  {#each groups as g (g)}
    {@const from=tortillaCenter(g)}
    {@const f=part(path-g)}
    {@const fly=ease(f,.16,.74)}
    {@const x=mix(mix(from[0],53+71*g,stage),cx(g),fly)}
    {@const y=mix(mix(from[1]-24,58,stage),cy,fly)-26*Math.sin(Math.PI*fly)}
    {@const base=mix(1,.64,stage)}
    <g transform="translate({x} {y}) scale(1 {1-.40*fly}) rotate({60*fly}) scale({mix(base,.91,fly)} {mix(base,1.3,fly)})">{@render rolled(g)}</g>
    {#if f>0 && f<1}<g transform="translate({x} {y-2-26*(1-ease(f,0,.14)+ease(f,.77,1))}) scale(.76)" opacity={ease(f,0,.12)-ease(f,.86,1)}>{@render tongs(1-ease(f,.06,.16)+ease(f,.74,.87))}</g>{/if}
  {/each}
{:else if step===11}
  {@render dressed()}
  {@const g=Math.min(3,Math.floor(creamClock))}
  {@const f=creamClock-g}
  {@const take=ease(f,.045,.18)}
  {@const fly=ease(f,.18,.43)}
  {@const wipe=ease(f,.43,.79)}
  {@const back=ease(f,.79,1)}
  {@const tip=surface(g,mix(-41,42,wipe),-3)}
  {@const bx=48}
  {@const by=50}
  {@const x=mix(mix(bx,tip[0],fly),bx,back)}
  {@const y=mix(mix(by-11*(1-take),tip[1],fly)-24*Math.sin(Math.PI*fly),by-11,back)-24*Math.sin(Math.PI*back)}
  <g opacity={1-ease(p,.965,1)}>
    <g transform="translate({bx} {by}) scale(.45)">{@render bowl()}
      {#if creamClock<3.19}<path transform="scale({1-(g+take)*.22} {1-(g+take)*.20})" d="M-59 2Q-53 -8 -36 -7Q-24 -20 -10 -15Q7 -25 19 -15Q36 -18 44 -9Q64 -8 59 2Q41 13 0 12Q-33 14 -59 2Z" fill="#fff4de" stroke="#c9ba9c" stroke-width="1.6" />{/if}
    </g>
    <g transform="translate({x} {y}) rotate({-27*wipe*(1-back)}) scale(.86)">{@render spoon()}
      {#if take>0 && wipe<1}<path transform="scale({take*(1-wipe)})" d="M-13 0q1 -6 6 -5q5 -7 9 -3q9 -2 9 2q2 5 -11 8q-8 2 -13 -2Z" fill="#fff5e0" stroke="#cbbb9d" stroke-width="1" />{/if}
    </g>
  </g>
{:else if step===12}
  {@render dressed()}
  {@const bx=sourceX(scatter)}
  {#if leave<1}
    <g transform="translate({bx+79*leave} {62-24*leave}) rotate({34*ease(scatter,.02,.14)}) scale(.46) translate(-71 0)">
      {@render bowl()}
      {#each grains as s (s.i)}
        {#if scatter<at(s.x)}<g transform="translate({-45+(s.i%11)*8.8} {-7+Math.floor(s.i/11)*2.5}) rotate({s.a}) scale(1.18)">{@render cheeseStrand()}</g>{/if}
      {/each}
    </g>
  {/if}
  {#each grains as s (s.i)}
    {@const fall=part(scatter,at(s.x),at(s.x)+.16)}
    {#if fall>0}<g transform="translate({mix(sourceX(at(s.x)),s.x,fall)} {mix(62,s.y,fall*fall)}) rotate({s.a+61*(1-fall)}) scale(.87)">{@render cheeseStrand()}</g>{/if}
  {/each}
{:else if step===13}
  {@const load=ease(p,.025,.27)}
  {@const open=1-ease(p,.27,.39)+ease(p,.76,.87)}
  {@const out=ease(p,.87,.99)}
  <KitchenOven setting="200°C" timing="≈20 min" heat={1} door={open}>
    <g transform="translate(160 {mix(156,102,load)+54*out}) scale({mix(.94,.61,load)+.33*out} {mix(.79,.44,load)+.35*out}) translate(-160 {-cy})">
      {@render dressed()}
      {#if out>0}<g opacity={out*.65}>{@render steam(170,103,p)}</g>{/if}
    </g>
  </KitchenOven>
{/if}
