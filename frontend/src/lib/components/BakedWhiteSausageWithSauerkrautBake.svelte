<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { board, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { dish, links } from './BakedWhiteSausageWithOnionAndApplesFood.svelte';
  import { bowl } from './KitchenWok.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { cupPour } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { holes, holeY, greasedDish, bed, link, sauceBowl } from './BakedWhiteSausageWithSauerkrautFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const rawScale=.92, dishScale=.84;
  const strokes=[[-49,-24],[49,-24],[90,-11],[-90,-11],[-98,3],[98,3],[78,17],[-78,17],[-41,28],[41,28]];
  const ends=strokes.slice(1);
  function point(i:number, u:number, v:number, raw=false) {
    const [x,y,a]=links[i], r=a*Math.PI/180, size=raw?rawScale:dishScale;
    return [160+x*(raw?1.18:1)+size*(u*Math.cos(r)-v*Math.sin(r)),121+y*(raw?1.62:1)+size*(u*Math.sin(r)+v*Math.cos(r))];
  }
  function prick(n:number) {
    const x=holes[n%2];
    return point(Math.floor(n/2),x,holeY(x),true);
  }
</script>

{#snippet oilDish()}
  {@const t=part(p,.19,.88)*ends.length}
  {@const i=Math.min(ends.length-1,Math.floor(t))}
  {@const move=ease(p,.035,.19)}
  {@const retreat=ease(p,.88,1)}
  {@const x=160+mix(strokes[i][0],ends[i][0],t-i)}
  {@const y=121+mix(strokes[i][1],ends[i][1],t-i)}
  <g transform="translate(160 121)">
    {@render dish()}
    <clipPath id="{id}-oil"><ellipse rx="108.5" ry="35.7" /></clipPath>
    <g clip-path="url(#{id}-oil)" fill="none" opacity=".62">
      {#each ends as pt,k (pt)}
        {@const f=part(t-k)}
        {#if f>0}<path d="M{strokes[k]} L{mix(strokes[k][0],pt[0],f)} {mix(strokes[k][1],pt[1],f)}" stroke="#efd98b" stroke-width="15.6" />{/if}
      {/each}
    </g>
    {#if retreat>0}<g opacity={retreat}>{@render greasedDish()}</g>{/if}
  </g>
  <g transform="translate(70 62) scale(.93)" opacity={1-retreat}>{@render bowl('#d2b45a',1-.3*move)}</g>
  <g transform="translate({mix(70,x,move)+17*retreat} {mix(62,y,move)-17*Math.sin(move*Math.PI)-28*retreat}) rotate({20+5*Math.sin(t*Math.PI)}) scale(.78) translate(0 -5)" opacity={1-retreat}>{@render brushHead()}</g>
{/snippet}

{#snippet prickCasings()}
  {@const t=part(p,.035,.93)*10}
  {@const n=Math.min(9,Math.floor(t))}
  {@const f=t-n}
  {@const reach=ease(f,.03,.43)-ease(f,.58,.82)}
  {@const move=ease(f,.82,1)}
  {@const a=prick(n)}
  {@const b=prick(Math.min(9,n+1))}
  {@render board()}
  {#each links as l,j (l)}
    <g transform="translate({160+l[0]*1.18} {121+l[1]*1.62}) rotate({l[2]}) scale({rawScale})">
      {@render link(id+'-raw-'+j,Math.max(0,Math.min(2,n+ease(f,.43,.52)-j*2)))}
    </g>
  {/each}
  <g transform="translate({mix(a[0],b[0],move)+8*(1-reach)} {mix(a[1],b[1],move)-24*(1-reach)-22*ease(p,.93,1)}) rotate(19)" opacity={1-ease(p,.94,1)}>
    <path d="M0 0 L-1.6 -9 L-1.4 -47 Q0 -53 1.5 -47 L1.6 -9Z" fill="#d5ab73" stroke="#96764e" stroke-width="1" />
    <path d="M-.3 -12 l.1 -29" stroke="#f3d9a1" stroke-width="1" />
  </g>
{/snippet}

{#snippet assemble()}
  {@const set=ease(p,.015,.17)}
  {@const exit=ease(p,.89,.99)}
  {@const size=mix(1,.64,set)}
  {@const bx=mix(160,111,set)-211*exit}
  {@const by=mix(121,54,set)-57*exit}
  {@const time=part(p,.17,.89)*5}
  <g transform="translate({bx} {by}) scale({size}) translate(-160 -121)">{@render board()}</g>
  <g transform="translate(160 121)" opacity={set}>{@render greasedDish()}{@render bed()}</g>
  {#each links as l,i (l)}
    {@const t=part(time-i)}
    {@const grip=ease(t,.02,.17)-ease(t,.81,.97)}
    {@const carry=ease(t,.19,.80)}
    {@const arc=Math.sin(carry*Math.PI)}
    {@const x=mix(bx+l[0]*1.18*size,160+l[0],carry)}
    {@const y=mix(by+l[1]*1.62*size,121+l[1],carry)-32*arc}
    <g transform="translate({x} {y}) rotate({l[2]+7*arc}) scale({mix(size*rawScale,dishScale,carry)})">{@render link(id+'-place-'+i)}</g>
    {#if t>0 && t<1}<g transform="translate({x} {y-4-23*(1-grip)}) rotate({40-34*carry}) scale(.69)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>{/if}
  {/each}
{/snippet}

{#snippet brushLinks()}
  {@const time=part(p,.03,.95)*5}
  {@const i=Math.min(4,Math.floor(time))}
  {@const f=time-i}
  {@const sweep=ease(f,.34,.72)}
  {@const dip=ease(f,0,.10)-ease(f,.12,.19)}
  {@const travel=ease(f,.11,.34)-(i===4?0:ease(f,.75,1))}
  {@const sx=-36+74*sweep}
  {@const to=point(i,sx,-7+.004*sx*sx)}
  {@const x=mix(83,to[0],travel)}
  {@const y=mix(60-12*(1-dip),to[1],travel)-15*Math.sin(travel*Math.PI)-29*ease(p,.95,1)}
  <g transform="translate(83 60) scale(1.05)" opacity={1-ease(p,.94,1)}>{@render sauceBowl(1-.84*time/5)}</g>
  <g transform="translate(160 121)">{@render greasedDish()}{@render bed()}
    {#each links as l,j (l)}
      <g transform="translate({l[0]} {l[1]}) rotate({l[2]}) scale({dishScale})">{@render link(id+'-glazing-'+j,2,ease(time-j,.34,.72))}</g>
    {/each}
  </g>
  <g transform="translate({x} {y}) rotate({28+12*sweep}) scale(.77) translate(0 -5)" opacity={1-ease(p,.95,1)}>
    {@render brushHead()}<path d="M-10 4 l4 1 4 -.6 4 1 6 -1" stroke="#b58a45" stroke-width="2.6" fill="none" />
  </g>
{/snippet}

{#snippet roast(toast:number, wet:number)}
  {@render greasedDish()}{@render bed(toast,wet)}
  {#each links as l,i (l)}
    <g transform="translate({l[0]} {l[1]}) rotate({l[2]}) scale({dishScale})">{@render link(id+'-roast-'+i,2,1,toast)}</g>
  {/each}
{/snippet}

{#snippet addLiquid()}
  {@const t=part(p,.035,.91)}
  {@const wet=ease(t,.22,.79)}
  <g transform="translate(160 121)">{@render roast(.40,wet)}</g>
  <g opacity={1-ease(t,.86,1)}>{@render cupPour(t,83,56,66,121,'#d7ad60',.5,.9)}</g>
  <g opacity=".42">{@render steam(224,90,p)}</g>
{/snippet}

{#snippet bake()}
  {@const final=step===18}
  {@const enter=ease(p,.04,.24)}
  {@const close=ease(p,.24,.35)}
  {@const open=ease(p,.71,.81)}
  {@const withdraw=ease(p,.81,.98)}
  {@const brown=ease(p,.36,.71)}
  {@const toasted=final?.4+.6*brown:.4*brown}
  {@const wet=final?1-.69*brown:0}
  {@const sizeX=mix(.98,.73,enter)+.27*withdraw}
  {@const sizeY=mix(.89,.43,enter)+.57*withdraw}
  {@const unload=mix(145,103,enter)+18*withdraw}
  <g transform="translate(0 {-199*withdraw})">
    <KitchenOven setting="180°C" timing="≈30 min" heat={1} door={1-close+open}>
      <g transform="translate(160 {unload+199*withdraw}) scale({sizeX} {sizeY})">
        {@render roast(toasted,wet)}
        <g opacity={withdraw*.63}>{@render steam(21,-26,p)}</g>
      </g>
    </KitchenOven>
  </g>
{/snippet}

{#if step===10}{@render oilDish()}
{:else if step===12}{@render prickCasings()}
{:else if step===13}{@render assemble()}
{:else if step===15}{@render brushLinks()}
{:else if step===17}{@render addLiquid()}
{:else if step===16 || step===18}{@render bake()}{/if}
