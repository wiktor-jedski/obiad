<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import Onions from './BakedWhiteSausageWithOnionAndApplesOnions.svelte';
  import Pan, { onionBed } from './BakedWhiteSausageWithOnionAndBeerPan.svelte';
  import Marinade from './BakedWhiteSausageWithOnionAndBeerMarinade.svelte';
  import { board, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { link, holes, holeY, sauceBowl } from './BakedWhiteSausageWithSauerkrautFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { stream } from './OssobucoFood.svelte';

  let {step, progress:p}: {step:number; progress:number} = $props();
  const id=$props.id();
  const links=[[-45,-13,-5],[45,-13,6],[-46,14,5],[46,14,-5]];
  const rawScale=1.19, dishScale=1.04;
  function point(i:number, x:number, y:number, raw=false) {
    const [dx,dy,degrees]=links[i], a=degrees*Math.PI/180, size=raw?rawScale:dishScale;
    return [160+dx*(raw?1.26:1)+size*(x*Math.cos(a)-y*Math.sin(a)),121+dy*(raw?1.65:1)+size*(x*Math.sin(a)+y*Math.cos(a))];
  }
  function prick(n:number) {
    const x=holes[n%holes.length];
    return point(Math.floor(n/holes.length),x,holeY(x),true);
  }
</script>

{#snippet casings()}
  {@const t=part(p,.035,.94)*8}
  {@const n=Math.min(7,Math.floor(t))}
  {@const f=t-n}
  {@const down=ease(f,.04,.43)-ease(f,.56,.82)}
  {@const across=ease(f,.82,1)}
  {@const a=prick(n)}
  {@const b=prick(Math.min(7,n+1))}
  {@render board()}
  {#each links as l,i (l)}
    <g transform="translate({160+l[0]*1.26} {121+l[1]*1.65}) rotate({l[2]}) scale({rawScale})">
      {@render link(id+'-prick-'+i,Math.min(2,Math.max(0,n+ease(f,.43,.53)-i*2)))}
    </g>
  {/each}
  <g transform="translate({mix(a[0],b[0],across)+8*(1-down)} {mix(a[1],b[1],across)-24*(1-down)-24*ease(p,.94,1)}) rotate(19)" opacity={1-ease(p,.94,1)}>
    <path d="M0 0 L-1.6 -9 L-1.4 -47 Q0 -53 1.5 -47 L1.6 -9Z" fill="#d5ab73" stroke="#96764e" stroke-width="1" />
    <path d="M-.3 -12 l.1 -29" stroke="#f3d9a1" stroke-width="1" />
  </g>
{/snippet}

{#snippet arrange()}
  {@const set=ease(p,.02,.17)}
  {@const exit=ease(p,.89,.99)}
  {@const size=mix(1,.61,set)}
  {@const bx=mix(160,105,set)-209*exit}
  {@const by=mix(121,48,set)-56*exit}
  {@const time=part(p,.17,.89)*4}
  <g transform="translate({bx} {by}) scale({size}) translate(-160 -121)">{@render board()}</g>
  <g transform="translate(160 121)" opacity={set}>{@render onionBed()}</g>
  {#each links as l,i (l)}
    {@const f=part(time-i)}
    {@const grasp=ease(f,.02,.17)-ease(f,.82,.97)}
    {@const carry=ease(f,.18,.81)}
    {@const lift=Math.sin(carry*Math.PI)}
    {@const x=mix(bx+l[0]*1.26*size,160+l[0],carry)}
    {@const y=mix(by+l[1]*1.65*size,121+l[1],carry)-30*lift}
    <g transform="translate({x} {y}) rotate({l[2]+6*lift}) scale({mix(size*rawScale,dishScale,carry)})">{@render link(id+'-place-'+i)}</g>
    {#if f>0 && f<1}<g transform="translate({x} {y-5-21*(1-grasp)}) rotate({35-36*carry}) scale(.72)" opacity={Math.min(1,grasp*4)}>{@render tongs(1-grasp)}</g>{/if}
  {/each}
{/snippet}

{#snippet glazedDish(brushTime:number, roast=0, basted=0)}
  {@render onionBed(1,roast)}
  {#each links as l,i (l)}
    <g transform="translate({l[0]} {l[1]}) rotate({l[2]}) scale({dishScale})">
      {@render link(id+'-dish-'+i,2,ease(brushTime-i,.36,.76),roast)}
      {#if i===2 && basted>0}
        <g opacity={basted}>
          <path d="M-12 -7 Q-4 -11 4 -8 Q9 -7 13 -4 Q8 -5 5 -4 Q1 -6 -3 -5 Q-7 -4 -12 -7Z" fill="#df9b47" stroke="none" />
          <path d="M-10 -7 q6 -3 11 -1" stroke="#ffcf80" fill="none" stroke-width="1.7" />
        </g>
      {/if}
    </g>
  {/each}
{/snippet}

{#snippet brush()}
  {@const time=part(p,.025,.955)*4}
  {@const n=Math.min(3,Math.floor(time))}
  {@const f=time-n}
  {@const dip=ease(f,.01,.11)-ease(f,.13,.23)}
  {@const travel=ease(f,.12,.36)-(n===3?0:ease(f,.77,1))}
  {@const sweep=ease(f,.36,.76)}
  {@const u=-36+74*sweep}
  {@const dest=point(n,u,-7+.004*u*u)}
  {@const x=mix(81,dest[0],travel)}
  {@const y=mix(62-8*(1-dip),dest[1],travel)-15*Math.sin(travel*Math.PI)-25*ease(p,.955,1)}
  <g transform="translate(81 62) scale(1.09)" opacity={1-ease(p,.94,1)}>{@render sauceBowl(1-.8*time/4)}</g>
  <g transform="translate(160 121)">{@render glazedDish(time)}</g>
  <g transform="translate({x} {y}) rotate({29+13*sweep}) scale(.79) translate(0 -5)" opacity={1-ease(p,.955,1)}>
    {@render brushHead()}<path d="M-10 4 l4 1 4 -.6 4 1 6 -1" fill="none" stroke="#bd904a" stroke-width="2.6" opacity={1-.58*sweep} />
  </g>
{/snippet}

{#snippet baste(t:number)}
  {@const dip=ease(t,.01,.22)-ease(t,.28,.48)}
  {@const lift=ease(t,.27,.54)}
  {@const away=ease(t,.80,1)}
  {@const fill=ease(t,.20,.27)-ease(t,.60,.77)}
  {@const tilt=36*(ease(t,.55,.63)-ease(t,.76,.87))}
  {@const lx=mix(8,-45,lift)-29*away}
  {@const ly=mix(27-27*(1-dip),-30,lift)-31*away}
  {@render stream(lx,ly,-45,7,'#c68f45',3.3,ease(t,.60,.66)-ease(t,.74,.80))}
  <g transform="translate({lx} {ly}) rotate({tilt}) scale(.74)" opacity={ease(t,0,.08)*(1-away)}><KitchenLadle full={fill} liquid="#c68f45" /></g>
{/snippet}

{#snippet bake()}
  {@const enter=ease(p,.015,.17)}
  {@const close=ease(p,.17,.24)}
  {@const reopen=ease(p,.35,.415)}
  {@const pull=ease(p,.415,.475)}
  {@const back=ease(p,.68,.73)}
  {@const reclose=ease(p,.73,.78)}
  {@const lastOpen=ease(p,.84,.9)}
  {@const takeOut=ease(p,.9,.985)}
  {@const t=part(p,.475,.68)}
  {@const brown=.44*ease(p,.24,.35)+.56*ease(p,.78,.85)}
  {@const ovenY=-193*(1-enter+takeOut)}
  {@const y=121-17*enter+41*(pull-back)+17*takeOut}
  {@const sx=1-.28*enter+.21*(pull-back)+.28*takeOut}
  {@const sy=1-.54*enter+.44*(pull-back)+.54*takeOut}
  <g transform="translate(0 {ovenY})">
    <KitchenOven setting="180°C" timing="≈60 min" heat={1} door={1-close+reopen-reclose+lastOpen}>
      <g transform="translate(160 {y-ovenY}) scale({sx} {sy})">
        {@render glazedDish(4,brown,ease(t,.62,.8))}
        {#if t>0 && t<1}{@render baste(t)}{/if}
        {#if takeOut>0}<g opacity={.78*takeOut}>{@render steam(10,-22,p)}</g>{/if}
      </g>
    </KitchenOven>
  </g>
{/snippet}

<g stroke="#42382e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<KitchenOven setting="180°C" fanSetting="OFF" heat={ease(p,.10,.86)} />
  {:else if step===2}<Onions progress={p} />
  {:else if step>=3 && step<=5}<Pan {step} progress={p} />
  {:else if step===6}{@render casings()}
  {:else if step===7}{@render arrange()}
  {:else if step===8}<Marinade progress={p} />
  {:else if step===9}{@render brush()}
  {:else if step===10}{@render bake()}{/if}
</g>
