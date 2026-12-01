<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { rosemary } from './BakedGiltheadBreamFood.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { shower, towel } from './RatatouilleFood.svelte';
  import { wetMark } from './TarbesSaladFood.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { fork } from './CarbonaraFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const rows=[91,119,147];
  const leaves=[-27,-17,-7,3,13,22];
  const pile=Array.from({length:36},(_,i)=>({x:(i%4-1.5)*12+3*Math.sin(i),y:(Math.floor(i/4)-4)*2.1,a:(i*17)%30-15}));
  const cuts=[-32,-24,-16,-8,0,8,16,24,32];
  const chips=cuts.slice(1).map((right,i)=>pile.flatMap((n,j)=>{
    const left=Math.max(cuts[i],n.x-9), end=Math.min(right,n.x+9);
    if(end<=left)return [];
    return [{n,j,center:(left+end)/2,dx:Math.sin(7*j+i)*2.6,dy:Math.cos(j+5*i)*3,a:Math.sin(3*j+i)*55}];
  }));
</script>

{#snippet needle()}
  <path d="M-9 .7 Q-2 -3 9 -.9 Q2 2.8 -9 .7Z" fill="#73946a" stroke="#4f714f" stroke-width=".9"/>
{/snippet}
{#snippet needlePile()}
  {#each pile as n (n)}<g transform="translate({n.x} {n.y}) rotate({n.a})">{@render needle()}</g>{/each}
{/snippet}

{#if step===2}
  {@const lift=ease(p,.40,.62)}
  {@const sweep=ease(p,.07,.37)}
  {@const water=ease(p,.03,.075)-ease(p,.37,.43)}
  {@const tapX=mix(85,160,sweep)}
  {@const pat=ease(p,.64,.73)-ease(p,.75,.80)+ease(p,.80,.87)-ease(p,.91,.98)}
  <g transform="translate(-17 8) scale(.70 1.05) translate(0 -38)">{@render basin()}</g>
  <g transform="translate(230 134) rotate(4) scale(1.03 1.55)">{@render towel(0)}</g>
  {#each rows as row,i (row)}
    {@const wet=ease(p,.07+i*.024,.24+i*.04)*(1-ease(p,.71+i*.026,.86+i*.03))}
    <g transform="translate({mix(120+i*2,226+i*3,lift)} {mix(110+i*9,108+i*17,lift)-29*Math.sin(Math.PI*lift)}) rotate({mix(-13+i*11,-10+i*8,lift)}) scale(1.22)">
      {@render rosemary()}
      {#if wet>0}<g opacity={wet}>{@render wetMark(-18,-1)}{@render wetMark(9,-3)}</g>{/if}
    </g>
  {/each}
  <g opacity={1-ease(p,.42,.55)}>{@render shower(tapX,43,59,water)}</g>
  {#if p>.58 && p<.99}<g transform="translate({232+64*(1-ease(p,.58,.65))+59*ease(p,.91,.99)} {87+32*pat}) rotate({-4+7*pat}) scale(.98 {1.1-.24*pat})" opacity={ease(p,.58,.64)-ease(p,.93,.99)}>{@render towel(ease(p,.71,.88))}</g>{/if}
{:else if step===3}
  {@const t=3*part(p,.035,.94)}
  {@render board()}
  {#each rows as row,h (row)}
    {@const f=t-h}
    {@const pull=ease(f,.10,.82)}
    {@const edge=-40+81*pull}
    <g transform="translate(113 {row}) scale(1.42)">
      <path d="M-36 4 Q-4 .5 32 -3" fill="none" stroke="#8c8458" stroke-width="2.3"/>
      <clipPath id="{id}-attached{h}"><rect x={edge} y="-22" width="83" height="42"/></clipPath>
      {#if pull<1}<g clip-path="url(#{id}-attached{h})">{@render rosemary()}</g>{/if}
    </g>
    {#each leaves as root,j (root)}
      {#each [-1,1] as side,k (side)}
        {@const detach=ease(edge,root,root+13)}
        {@const n=pile[12*h+2*j+k]}
        {#if detach>0}
          <g transform="translate({mix(113+1.42*(root+6),224+n.x,detach)} {mix(row+side*6,117+n.y,detach)-8*Math.sin(Math.PI*detach)}) rotate({mix(side*27,n.a,detach)})" opacity={Math.min(1,detach*4)}>{@render needle()}</g>
        {/if}
      {/each}
    {/each}
    {#if f>0 && f<1}<g transform="translate({113+1.42*edge} {row-14*(1-ease(f,0,.1))-17*ease(f,.83,1)}) rotate(-14) scale(.70)" opacity={ease(f,0,.08)-ease(f,.88,1)}>{@render fork()}</g>{/if}
  {/each}
{:else if step===4}
  {@const t=7*part(p,.025,.59)}
  {@const k=Math.min(6,Math.floor(t))}
  {@const f=t-k}
  {@const count=Math.floor(t+.46)}
  {@const scoop=ease(p,.62,.72)}
  {@const carry=ease(p,.72,.865)}
  {@const tip=ease(p,.861,.937)}
  {@const settle=ease(p,.935,1)}
  {@const bx=236-76*settle}
  <g transform="translate({-16-225*settle} 19) scale(.74 .87)">{@render board()}</g>
  <g transform="translate({bx} 127) scale(.85)">{@render bowl()}</g>
  <defs>
    <g id="{id}-needles">{@render needlePile()}</g>
    {#each cuts.slice(1) as right,i (right)}
      <clipPath id="{id}-chip{i}"><rect x={cuts[i]} y="-21" width={right-cuts[i]} height="42"/></clipPath>
    {/each}
  </defs>
  {#if count<7}
    <clipPath id="{id}-rest"><rect x={cuts[count]} y="-21" width="74" height="42"/></clipPath>
    <g transform="translate(103 120) scale(1.3)"><use href="#{id}-needles" clip-path="url(#{id}-rest)"/></g>
  {/if}
  {#if scoop>0 && settle<1}
    <g opacity={Math.min(1,4*scoop)*(1-settle)}><ChefKnife transform="translate({mix(43+60*scoop,225,carry)} {mix(124,101,carry)-19*Math.sin(Math.PI*carry)}) rotate({-4-29*tip}) scale(1.05) translate(12 18)"/></g>
  {/if}
  {#each cuts.slice(1) as right,i (right)}
    {#if i<count || count===7}
      {@const release=ease(t,Math.min(i,6)+.54,Math.min(i,6)+.90)}
      {@const center=(cuts[i]+right)/2}
      {@const landing=ease(p,.857+i*.004,.917+i*.004)}
      {@const x=mix(mix(103+1.3*center+(i-4)*release*.95,225+center*.55,carry),bx+center*.71,landing)}
      {@const y=mix(120+(i%2?2:-2)*release-18*carry-18*Math.sin(Math.PI*carry),126+2*Math.sin(i),landing*landing)}
      <g transform="translate({x} {y}) scale({mix(1.3,.73,landing)} {mix(1.3,.54,landing)}) translate({-center} 0)">
        {#each chips[i] as chip (chip.j)}
          <g transform="translate({chip.dx*release} {chip.dy*release}) rotate({chip.a*release} {chip.center} {chip.n.y})" clip-path="url(#{id}-chip{i})">
            <g transform="translate({chip.n.x} {chip.n.y}) rotate({chip.n.a})">{@render needle()}</g>
          </g>
        {/each}
      </g>
    {/if}
  {/each}
  {#if p<.64}
    {@const bladeX=mix(cuts[k+1],cuts[Math.min(7,k+2)],ease(f,.79,1))}
    {@const down=ease(f,.06,.54)-ease(f,.60,.84)}
    <g opacity={1-ease(p,.59,.64)}><ChefKnife transform="translate({103+1.3*bladeX} {91+44*down}) rotate(-104) scale(.62) translate(48 22)"/></g>
  {/if}
{/if}
