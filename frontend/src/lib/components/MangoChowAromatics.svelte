<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { dish, garnish, pile, onion, leaves, bonnet, bonnetCap } from './MangoChowFood.svelte';
  let {step,progress:p}: {step:number;progress:number} = $props();
  const id = $props.id();
  const greens = [
    {x:92,y:98,left:-52,right:56,n:8},
    {x:94,y:133,left:-38,right:39,n:7},
  ];
  const chilli = Array.from({length:10},(_,i)=>({i,host:[0,2,3,5,6,8,9,11,12,14][i]}));
  const scoops = [[90,99],[73,130],[111,130],[91,126]];
  function utensil(t:number, group:number) {
    const [sx,sy]=scoops[group];
    const enter=ease(t,0,.19), carry=ease(t,.33,.68), leave=ease(t,.88,1);
    return { x:mix(sx-19*(1-enter),223,carry)+36*leave,
      y:mix(sy-22*(1-enter),105,carry)-30*Math.sin(Math.PI*carry)-36*leave,
      a:56*ease(t,.67,.82), show:enter*(1-leave) };
  }
</script>

{#snippet spoonPose(t:number,group:number)}
  {@const s = utensil(t,group)}
  {#if s.show>0}<g transform="translate({s.x} {s.y}) rotate({s.a}) scale(.92)" opacity={s.show}>{@render spoon()}</g>{/if}
{/snippet}

{#snippet transferBit(t:number,group:number,kind:number,i:number,x:number,y:number,host:number)}
  {@const u = utensil(t,group)}
  {@const load = ease(t,.18,.33)}
  {@const drop = ease(t,.72+(i%3)*.016,.9+(i%3)*.016)}
  {@const offset = (i%3-1)*4}
  {@const bx = mix(x,u.x+offset,load)}
  {@const by = mix(y,u.y-3+(i%2)*2,load)}
  <g transform="translate({mix(bx,230+.98*(pile[host][0]+(kind===2?4:-2)),drop)} {mix(by,141+.98*(pile[host][1]-(kind===2?4:5)),drop)-3*Math.sin(Math.PI*drop)}) rotate({mix(14*i%72-36,kind===2?7*host:13*host,drop)}) scale({mix(1,.98*(kind===2?.84:.78),drop)})">
    {@render garnish(kind,host)}
  </g>
{/snippet}

<g transform="translate(-12 5) scale(.71 .90)">{@render board()}</g>
<g transform="translate(230 141) scale(.98)">{@render dish(step-1)}</g>

{#if step===3}
  {@const cut = part(p,.045,.51)*15}
  {@const active = Math.min(14,Math.floor(cut))}
  {@const k = active<8 ? 0 : 1}
  {@const src = greens[k]}
  {@const beat = cut-active}
  {@const pour = part(p,.505,.99)*3}
  {#each greens as g,j (g.x)}
    {@const count = Math.min(g.n,Math.max(0, Math.floor(cut-(j?8:0)+.5)))}
    {@const edge = mix(g.left,g.right,count/g.n)}
    <defs><clipPath id="{id}-green-{j}"><rect x={edge} y="-30" width={g.right-edge} height="60"/></clipPath></defs>
    {#if count<g.n}<g transform="translate({g.x} {g.y})"><g clip-path="url(#{id}-green-{j})">
      {#if j===0}{@render onion()}{:else}{@render leaves()}{/if}
    </g></g>{/if}
  {/each}
  {#each [0,1,2] as group (group)}{@render spoonPose(part(pour-group),group)}{/each}
  {#each greens as g,j (g.x)}
    {#each Array(g.n) as _,i (i)}
      {@const local = cut-(j?8:0)-i}
      {#if local>=.5}
        {@const split = ease(local,.5,.88)}
        {@const x = g.x+mix(g.left,g.right,(i+.5)/g.n)-3*split}
        {@const group = j===0?0:(i<4?1:2)}
        {@render transferBit(part(pour-group),group,j,i,x,g.y+(i%2?4:-4)*split,j===0?2*i:2*i+1)}
      {/if}
    {/each}
  {/each}
  {#if cut<15}
    {@const x = src.x+mix(src.left,src.right,((k?active-8:active)+1)/src.n)}
    {@const down = ease(beat,.12,.5)-ease(beat,.62,.94)}
    <ChefKnife transform={`translate(${x+3} ${src.y-26*(1-down)}) rotate(-89) scale(.66)`}/>
  {/if}
{:else}
  {@const open = ease(p,.145,.255)}
  {@const mince = part(p,.546,.812)*10}
  {@const pour = part(p,.822,.99)}
  {#each [-1,1] as side,h (side)}
    {@const cx = 94+side*20*open}
    {@const count = Math.max(0,Math.min(5,Math.floor(mince-h*5+.5)))}
    {@const lo = side<0?-29:0}
    {@const edge = lo+count*5.8}
    {@const scoop = ease(p,h===0?.275:.366,h===0?.35:.441)}
    <defs>
      <clipPath id="{id}-bonnet-{h}"><rect x={edge} y="-26" width={29-count*5.8} height="48" /></clipPath>
      <clipPath id="{id}-cap-{h}"><rect x={lo} y="-26" width="29" height="27" /></clipPath>
      <clipPath id="{id}-row-{h}-top"><rect x="-32" y="-26" width="64" height="26"/></clipPath>
      <clipPath id="{id}-row-{h}-bottom"><rect x="-32" y="0" width="64" height="23"/></clipPath>
    </defs>
    {#if count<5}
      {#each [-1,1] as row (row)}
      <g transform="translate({cx} {121+row*2.7*ease(p,.494+.015*h,.53+.015*h)})" clip-path="url(#{id}-bonnet-{h})">
        <g clip-path="url(#{id}-row-{h}-{row<0?'top':'bottom'})">
        {@render bonnet()}
        <g opacity={open} transform="scale({side} 1)">
          <path d="M0 -10 Q13 -16 21 -5 Q29 4 19 10 Q12 15 3 12 L0 10Z" fill="#ff9850" stroke="#ad4b2d" stroke-width="1.3" />
          <path d="M1 -6 Q14 -10 18 -4 Q24 4 15 8 L2 8Z" fill="#b9442a" stroke="none" />
        </g>
        </g>
      </g>
      {/each}
    {/if}
    <!-- Lift both the membrane and the attached seeds out of each opened lobe. -->
    <g transform="translate({cx+side*(4+22*scoop)} {121-28*scoop}) rotate({side*49*scoop})">
      <g transform="translate({-side*4} 0)" clip-path="url(#{id}-cap-{h})">{@render bonnetCap()}</g>
      <g opacity={open}>
        <path d="M-2 -8 Q1 -4 5 -3 L2 1 L4 5 L0 8 L-3 5 L-1 0 L-4 -5Z" fill="#ffe3a3" stroke="#bc8d54" stroke-width="1" />
        {#each [[-4,-3],[4,-1],[-3,4],[4,5]] as seed,i (seed)}
          <ellipse cx={seed[0]+(i%2?3:-3)*scoop} cy={seed[1]+(i%3)*2*scoop} rx="2.2" ry="1.45" fill="#fff0c1" stroke="#bf965b" stroke-width=".7" />
        {/each}
      </g>
    </g>
    {#if p>(h===0?.244:.34) && p<(h===0?.364:.466)}
      {@const a = part(p,h===0?.244:.340,h===0?.364:.466)}
      <g transform="translate({cx+side*(4+22*scoop)} {121-28*scoop-19*(1-ease(a,0,.24))}) rotate(-17) scale(.46)" opacity={ease(a,0,.16)-ease(a,.85,1)}>{@render spoon()}</g>
    {/if}
  {/each}
  {@render spoonPose(pour,3)}
  {#each chilli as c (c.i)}
    {@const h = Math.floor(c.i/5)}
    {@const local = mince-c.i}
    {#if local>=.5}
      {@const sep = ease(local,.5,.85)}
      {@const x = 94+(h?20:-20)+(h?0:-29)+(c.i%5+.5)*5.8-3*sep}
      {@render transferBit(pour,3,2,c.i,x,121+(c.i%2?5:-4)*sep,c.host)}
    {/if}
  {/each}
  {#if p<.228}
    {@const press = ease(p,.05,.145)-ease(p,.167,.224)}
    <g opacity={1-ease(p,.184,.228)}><ChefKnife transform={`translate(96 ${121-33*(1-press)}) rotate(-90) scale(.9)`}/></g>
  {:else if p>.448 && p<.546}
    {@const press = ease(p,.453,.494)-ease(p,.512,.544)}
    <g opacity={ease(p,.448,.46)-ease(p,.523,.546)}><ChefKnife transform={`translate(${82+49*ease(p,.474,.514)} ${121-28*(1-press)}) scale(1.05)`}/></g>
  {:else if p>=.546 && p<.824}
    {@const k = Math.min(9,Math.floor(mince))}
    {@const beat = mince-k}
    {@const down = ease(beat,.12,.5)-ease(beat,.62,.94)}
    <g opacity={ease(p,.546,.558)-ease(p,.811,.824)}><ChefKnife transform={`translate(${97+(k<5?-49:20)+(k%5+1)*5.8} ${122-26*(1-down)}) rotate(-90) scale(.71)`}/></g>
  {/if}
{/if}
