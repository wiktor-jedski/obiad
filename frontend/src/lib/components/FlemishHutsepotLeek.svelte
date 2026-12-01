<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { halfRing } from './FlemishHutsepotFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const signs=[-1,1];
  const edges=[-91,-72,-54,-36,-18,0,18,36,54,72,92];
  const pieces=edges.slice(0,-1);
  const grit=[[-54,4],[-28,8],[-4,3],[18,10],[44,6],[65,11]];
  const spread=$derived(step===8?ease(p,.625,.87):1);
  const fan=$derived(step===9?ease(p,.04,.22)-ease(p,.83,.97):0);
</script>

<defs>
  <linearGradient id="{id}-stem"><stop stop-color="#f3efd0"/><stop offset=".40" stop-color="#e4e6b9"/><stop offset=".65" stop-color="#afc68b"/><stop offset="1" stop-color="#5e8a61"/></linearGradient>
  <linearGradient id="{id}-core"><stop stop-color="#f6f1d4"/><stop offset=".48" stop-color="#dce4b5"/><stop offset="1" stop-color="#84a97b"/></linearGradient>
</defs>

{#snippet half(open:number, face:number)}
  <path d="M-89 0 Q-89 11 -83 14 C-46 15 0 11 25 13 Q56 18 89 21 L86 10 Q63 7 44 2 L73 .5 L74 -2 L-86 -1Z" fill="url(#{id}-stem)" stroke="#84966e" stroke-width="1.7" />
  <path d="M9 10 Q49 9 86 13 L89 21 Q48 15 24 13Z" fill="#6b9870" stroke="#617f55" stroke-width="1.2" />
  <path d="M-84 10 Q-14 10 20 7 Q51 4 80 7 M23 10 Q55 12 77 17" fill="none" stroke="#b6cba3" stroke-width="1.4" />
  {#each [0,1] as i (i)}
    <g transform="rotate({-(i+1)*4*open} -80 2)">
      <path d={i===0?'M-86 4 Q-34 6 8 3 Q34 0 79 4 L85 12 Q50 8 21 9 Q-20 9 -85 9Z':'M-87 0 Q-48 -.6 11 -1 Q36 -3 70 -2 L80 4 Q48 1 17 4 Q-21 7 -85 5Z'} fill="url(#{id}-core)" stroke="#99ae87" stroke-width={.7+.55*open} />
    </g>
  {/each}
  <g opacity={face}>
    <path d="M-87 .3 Q-45 -1 9 -1 L70 -2 Q45 2 15 4 Q-40 7 -86 4Z" transform="rotate({-8*open} -80 2)" fill="#ecefca" stroke="#b3c29d" stroke-width=".9" />
  </g>
{/snippet}

{#if step===8}
  {@const travel=ease(p,.12,.645)}
  {@const leave=ease(p,.74,.96)}
  {@render board()}
  {#each signs as side (side)}
    <g transform="translate(158 {115+side*13*spread}) scale(1 {side})">{@render half(0,spread)}</g>
  {/each}
  <path d="M71 115 Q139 114 185 115 L242 115" stroke="#a8ad86" stroke-width="1.9" fill="none" pathLength="1" stroke-dasharray="{travel} 2" opacity={1-spread}/>
  {#if leave<1}<g opacity={1-leave}><ChefKnife transform="translate({mix(66,249,travel)+10*leave} {115-33*(1-ease(p,.02,.12))-37*leave}) scale(-.45 .45) translate(48 22)" /></g>{/if}
{:else if step===9}
  {@const sweep=part(p,.19,.81)}
  {@const water=ease(p,.12,.22)-ease(p,.81,.9)}
  {@render basin()}
  {#each signs as side,h (side)}
    <g transform="translate(158 {111+side*(14+6*fan)}) scale(1 {side})">{@render half(fan,1)}
      {#each grit as g,j (g)}
        {@const at=(g[0]+74)/155-.025}
        {@const loose=ease(sweep,at,at+.08)}
        {#if loose<1}<g transform="translate({g[0]+4*loose} {g[1]+side*21*loose})" opacity={1-loose} fill="#79684e" stroke="none"><ellipse rx="2.1" ry="1.3"/><circle cx="3.5" cy="-1.6" r=".95"/></g>{/if}
      {/each}
    </g>
  {/each}
  {@render shower(85+154*sweep,39,88,water)}
  {#each [-9,0,9] as dx,j (dx)}
    {@const f=(p*7+j*.32)%1}
    <path d="M0 0 q-2 5 -1 8 q3 2 4 -1Z" fill="#a3d8df" stroke="#729fa5" stroke-width=".6" opacity={water*(1-f)} transform="translate({82+154*sweep+dx+f*dx} {91+f*70})"/>
    {#if sweep>.08 && sweep<.94}<circle cx={83+154*sweep+dx} cy={131+f*32} r="1.4" fill="#968264" stroke="none" opacity={water*(1-f)} />{/if}
  {/each}
{:else if step===10}
  {@const clock=9*part(p,.035,.94)}
  {@const k=Math.min(8,Math.floor(clock))}
  {@const f=clock-k}
  {@render board()}
  {#each signs as side,h (side)}
    {@const hit=h===0?.34:.60}
    {@const done=k+Number(f>=hit)}
    {@const y=114+side*15}
    {#if done<9}
      <g transform="translate(158 {y}) scale(1 {side})">
        <clipPath id="{id}-stem{h}"><rect x={edges[done]} y="-6" width={93-edges[done]} height="33"/></clipPath>
        <g clip-path="url(#{id}-stem{h})">{@render half(0,1)}</g>
      </g>
    {/if}
    {#each pieces as left,j (left)}
      {#if j<done || done===9}
        {@const free=ease(clock,Math.min(j,8)+hit,Math.min(j,8)+hit+.29)}
        {@const mid=(left+edges[j+1])/2}
        <g transform="translate({158+mix(mid,-113+25*j,free)} {y+side*(7+3*free)+3*(j%2)*free}) rotate({(side*9-(j%3)*4)*free})">
          {#if free<1}<g opacity={1-free} transform="translate({-mid} {-7*side}) scale(1 {side})"><clipPath id="{id}-piece{h}{j}"><rect x={left} y="-6" width={edges[j+1]-left} height="33"/></clipPath><g clip-path="url(#{id}-piece{h}{j})">{@render half(0,1)}</g></g>{/if}
          {#if free>0}<g opacity={free}>
            {#if j<7}<g transform="scale(.86)">{@render halfRing(j/8)}</g>
            {:else}<path d="M-8 -7 l16 2 2 10 -15 2Z" fill="#82a778" stroke="#5d855f" stroke-width="1.4"/><path d="m-6 -3 12 1 m-11 4 11 .3" fill="none" stroke="#bad29b" stroke-width="1.45" />{/if}
          </g>{/if}
        </g>
      {/if}
    {/each}
  {/each}
  {#if p<.99}<g opacity={1-ease(p,.94,.99)}><ChefKnife transform="translate({158+mix(edges[k+1],edges[Math.min(k+2,9)],ease(f,.85,1))} {77+76*(ease(f,.06,.62)-ease(f,.67,.85))}) rotate(-104) scale(.6) translate(48 22)" /></g>{/if}
{/if}
