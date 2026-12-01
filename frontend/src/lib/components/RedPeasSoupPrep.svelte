<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import Scallions from './ChickenFriedRiceCuts.svelte';
  import DicePepper from './ShakshukaDice.svelte';
  import { board,ease,mix,part } from './ZucchiniKitchen.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { potato } from './PierogiFood.svelte';
  import { stovetop,activity,contents } from './RedPeasSoupFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const edges=Array.from({length:15},(_,i)=>-2+i*10.4);
  const intervals=edges.slice(0,-1), cuts=intervals.length-1;
  const cloves=[83,153,224], tubers=[99,216], sides=[-1,1];
</script>

{#if step===4}
  {@const t=cuts*part(p,.035,.94)}
  {@const k=Math.min(cuts-1,Math.floor(t))}
  {@const f=t-k}
  {@const split=k+Number(f>=.56)}
  {@render board()}
  <g transform="translate(108 117)">
    <defs><g id="{id}-root">{@render carrot()}</g></defs>
    {#if split<cuts}
      <clipPath id="{id}-remaining"><rect x={edges[split]} y="-17" width={145-edges[split]} height="34"/></clipPath>
      <use href="#{id}-root" clip-path="url(#{id}-remaining)"/>
    {/if}
    {#each intervals as left,i (left)}
      {#if i<split || split===cuts}
        {@const j=Math.min(cuts-1,i)}
        {@const slide=ease(t,j+.56,j+.92)}
        {@const right=edges[i+1]}
        {@const face=i===cuts?left:right}
        {@const radius=2+Math.min(1,face/112)*11}
        <clipPath id="{id}-coin{i}"><rect x={left} y="-18" width={right-left} height="36"/></clipPath>
        <g transform="translate({(i===cuts?7:-4.6*(cuts-i))*slide} {(i%2===0?10:-8)*slide})">
          <use href="#{id}-root" clip-path="url(#{id}-coin{i})"/>
          <ellipse cx={face} rx={.65+3.1*slide} ry={radius} fill="#f5a452" stroke="#aa632f" stroke-width="1.2"/>
          <ellipse cx={face} rx={.28+1.5*slide} ry={radius*.52} fill="#df8338" stroke="none"/>
        </g>
      {/if}
    {/each}
    {#if p<.99}<g opacity={1-ease(p,.94,.99)}><ChefKnife transform="translate({mix(edges[k+1],edges[Math.min(k+2,cuts)],ease(f,.81,1))} {-28+43*(part(f,.09,.56)-ease(f,.63,.88))}) rotate(-101) scale(.61) translate(48 22)"/></g>{/if}
  </g>
{:else if step===5}
  <g transform="translate(-4 6)">
    <Scallions step={6} progress={part(p,.025,.50)}/>
    <g transform="translate(252 124) scale(-.57 .57)"><DicePepper kind="pepper" red progress={part(p,.51,.97)} knife={p>=.51}/></g>
  </g>
{:else if step===6}
  <OnionPrep action="dice" progress={p}/>
{:else if step===7}
  {@const t=cloves.length*part(p,.035,.93)}
  {@const k=Math.min(cloves.length-1,Math.floor(t))}
  {@const f=t-k}
  {@render board()}
  {#each cloves as x,i (x)}
    {@const press=ease(t,i+.35,i+.53)}
    <g transform="translate({x} 125) rotate({i%2?7:-6}) scale({.73+.16*press} {.75-.44*press})">
      {@render whole('garlic')}
      {#if press>0}<path opacity={press} d="M-15 12l8 -11 -3 -5 9 -10m-3 27 6 -8 -2 -5 9 -7" fill="none" stroke="#a2875e" stroke-width="2.4"/>{/if}
    </g>
  {/each}
  {@const down=ease(f,.07,.53)-ease(f,.60,.82)}
  {#if p<.99}<g opacity={1-ease(p,.93,.99)}><ChefKnife transform="translate({mix(cloves[k],cloves[Math.min(k+1,cloves.length-1)],ease(f,.81,1))+6} {82+53*down}) rotate(-4) scale(.94)"/></g>{/if}
{:else if step===13}
  {@const t=4*part(p,.035,.94)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  <g transform="translate(262 33) scale(.36) translate(-160 -96)">{@render stovetop(.37)}<g transform="translate(160 103)">{@render contents(1,1,0)}</g>{@render activity(p,.23)}</g>
  {@render board()}
  <defs>
    <g id="{id}-potato">{@render potato(true)}</g>
    <clipPath id="{id}-skin"><path d="M-34 2 C-35 -13 -24 -22 -12 -20 C-4 -19 -2 -23 10 -22 C25 -22 36 -11 35 4 C34 17 21 22 9 21 C-5 20 -15 25 -26 17 Q-34 13 -34 2Z"/></clipPath>
  </defs>
  {#each tubers as x,h (x)}
    {@const half=ease(t,2*h+.61,2*h+.90)}
    {#each sides as sy (sy)}{#each sides as sx (sx)}
      {@const hit=sy<0?.36:.62}
      {@const quarter=ease(t,2*h+1+hit,2*h+1+hit+.24)}
      <clipPath id="{id}-q{h}-{sy}-{sx}"><rect x={sx<0?-38:0} y={sy<0?-25:0} width="38" height="25"/></clipPath>
      <g transform="translate({x+sx*7*quarter} {119+sy*6*half}) rotate({sx*sy*4*quarter})">
        <g clip-path="url(#{id}-q{h}-{sy}-{sx})">
          <use href="#{id}-potato"/>
          <g clip-path="url(#{id}-skin)">
            <path d="M-36 0Q-7 {sy*17*half} 36 0Z" fill="#f9dfa6" stroke="#b79760" stroke-width={half}/>
            <path d="M0 -23Q{sx*14*quarter} -4 0 23Z" fill="#ffebbc" stroke="#b79760" stroke-width={quarter}/>
          </g>
        </g>
      </g>
    {/each}{/each}
  {/each}
  {#if p<.985}<g opacity={1-ease(p,.94,.985)}>
    {#if k%2===0}
      {@const facing=k===0?1:-1}
      <ChefKnife transform="translate({tubers[k/2]+facing*(40-80*part(f,.1,.61))} {119-25*(1-ease(f,0,.1))-31*ease(f,.64,.92)}) scale({facing*.59} .59) translate(48 22)"/>
    {:else}<ChefKnife transform="translate({tubers[(k-1)/2]} {79+70*(part(f,.08,.62)-ease(f,.67,.91))}) rotate(-101) scale(.54) translate(48 22)"/>{/if}
  </g>{/if}
{/if}
