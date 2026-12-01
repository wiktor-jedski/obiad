<svelte:options namespace="svg" />

<script lang="ts">
  import { colander, noodles, bite } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { stream } from './CarbonaraFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { sauceJug, pink, onSaucer, piece } from './PastaWithStrawberriesFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const dishes=[{x:83,y:131},{x:237,y:147}];
  const portions=dishes.flatMap((d,side)=>{
    const group=noodles.filter(s=>s.i%2===side);
    const spots=sites(group.length);
    return group.map((s,i)=>({...s, side, order:i/(group.length-1),
      px:d.x+39*spots[i].x, py:d.y+9*spots[i].y-6*(1-spots[i].x*spots[i].x),
    }));
  }).sort((a,b)=>a.py-b.py);
  const onPlate=dishes.map((_,side)=>portions.filter(s=>s.side===side));
  const spread=[[[-22,-4],[16,-6],[2,6]],[[-19,1],[9,-7],[20,5]]];
  const divide=(side:number)=>part(p,side?.49:.08,side?.91:.49);
  const pour=(side:number)=>part(p,side?.535:.035,side?.963:.463);
  const amount=(t:number)=>ease(t,.266,.732);
</script>

{#snippet plates()}
  {#each dishes as d (d.x)}
    <g transform="translate({d.x} {d.y})">
      <path d="M-66 1 Q-61 16 -37 25 Q0 37 37 25 Q62 15 66 1Z" fill="#adc8c5" stroke="#627d80" />
      <path d="M-23 27 q24 5 45 0 l-2 4 q-20 6 -41 0Z" fill="#adc8c5" stroke="#627d80" stroke-width="1.3" />
      {@render plate()}
    </g>
  {/each}
{/snippet}

{#snippet portion()}
  {@const l=divide(0)}
  {@const r=divide(1)}
  {@const lean=(ease(r,.03,.21)-ease(r,.72,.95))-(ease(l,.03,.21)-ease(l,.72,.95))}
  {@const angle=33*lean}
  {@const a=angle*Math.PI/180}
  {@const exit=ease(p,.892,1)}
  {@const cx=160+25*lean}
  {@const cy=99-42*ease(p,0,.14)-67*exit}
  {@const size=1-.18*ease(p,0,.14)}
  {#if exit<1}<g transform="translate({cx} {cy}) rotate({angle}) scale({size})" opacity={1-exit}>{@render colander()}</g>{/if}
  {#each portions as s (s.key)}
    {@const t=s.side?r:l}
    {@const when=.28+.29*s.order}
    {@const slip=ease(t,when-.16,when)}
    {@const f=part(t,when,when+.23)}
    {@const dx=mix(44*s.x,s.side?59:-59,slip)*size}
    {@const dy=mix(-4+8*s.y-4*(1-s.x*s.x),0,slip)*size}
    {@const x=cx+dx*Math.cos(a)-dy*Math.sin(a)}
    {@const y=cy+dx*Math.sin(a)+dy*Math.cos(a)}
    <g transform="translate({mix(x,s.px,f)} {mix(y,s.py,f*f)}) rotate({s.angle+angle*(1-f)}) scale({mix(.89*size,1.04,f)})">{@render bite('pasta',s.i)}</g>
  {/each}
  <g transform="translate({cx} {cy-18})" opacity={1-ease(p,.63,.89)}>{@render steam(p,.65)}</g>
{/snippet}

{#snippet dressed()}
  {#each dishes as d,side (d.x)}
    {@const coat=step===9?1:amount(pour(side))}
    {@const radius=Math.sqrt(coat)}
    {#if coat>0}
      <g transform="translate({d.x} {d.y}) scale({radius})">
        <path d="M-49 -1Q-48 -8 -32 -8Q-12 -17 9 -13Q29 -15 44 -7Q55 -2 48 4Q45 11 22 11Q10 17 -8 12Q-28 15 -38 9Q-53 6 -49 -1Z" fill={pink} stroke="#cd738c" stroke-width="1.3" />
      </g>
    {/if}
    {#each onPlate[side] as s (s.key)}
      {@const distance=Math.min(.91,Math.hypot((s.px-d.x)/64,(s.py-d.y+5)/30))}
      {@const glaze=ease(radius,distance-.075,distance+.09)}
      <g transform="translate({s.px} {s.py}) rotate({s.angle}) scale(1.04)">
        {@render bite('pasta',s.i)}
        {#if glaze>0}<g opacity={glaze}>
          <path d="M-8 -3Q-6 -5 -1 -5.6L2 -7L9 -.7Q6 1 4 1.3Q3.5 .8 2.8 2.5Q1 5 .4 2.6Q-1.6 1 -3 2Q-4 3 -5 .3Z" fill={pink} stroke="#cb7388" stroke-width=".65" />
          <path d="m-4 -3.4 4.7 -1.7" stroke="#ffd6db" fill="none" stroke-width="1.35" />
        </g>{/if}
      </g>
    {/each}
  {/each}
{/snippet}

{#snippet dress()}
  {@const l=pour(0)}
  {@const r=pour(1)}
  {@const side=p<.50?0:1}
  {@const t=side?r:l}
  {@const across=ease(p,.455,.54)}
  {@const full=1-.49*amount(l)-.51*amount(r)}
  {@const tilt=ease(t,.014,.235)-ease(t,.723,.97)}
  {@const h=33-58*full}
  {@const slope=(h+43)/37*tilt}
  {@const exit=ease(p,.948,1)}
  {@const x=mix(dishes[0].x,dishes[1].x,across)}
  {@const y=mix(dishes[0].y,dishes[1].y,across)-77-52*exit-11*Math.sin(across*Math.PI)}
  {@const d=dishes[side]}
  {#if exit<1}
    <g transform="translate({x} {y}) rotate({-Math.atan(slope)*180/Math.PI}) scale(.70) translate(37 43)" opacity={1-exit}>{@render sauceJug(id,h,slope,pink)}</g>
  {/if}
  {@render stream(`M${d.x} ${d.y-77} q-2 9 -2 18 t2 53`,.21,.752,t,pink,6.6)}
  {@render stream(`M${d.x-1.5} ${d.y-77} q-2 9 -2 18 t2 53`,.21,.752,t,'#ffd3da',1.55)}
{/snippet}

{#snippet top()}
  {@const left=part(p,.035,.465)}
  {@const right=part(p,.505,.935)}
  {@const across=ease(p,.44,.54)}
  {@const lean=(ease(right,.03,.23)-ease(right,.72,.98))-(ease(left,.03,.23)-ease(left,.72,.98))}
  {@const angle=lean*37}
  {@const a=angle*Math.PI/180}
  {@const exit=ease(p,.906,.998)}
  {@const cx=mix(113,200,across)}
  {@const cy=65-12*Math.sin(across*Math.PI)-60*exit}
  {#if exit<1}<g transform="translate({cx} {cy}) rotate({angle}) scale(.68 .83)" opacity={1-exit}>{@render plate()}</g>{/if}
  {#each onSaucer as spot,j (spot)}
    {@const side=j<3?0:1}
    {@const k=j%3}
    {@const t=side?right:left}
    {@const release=.28+.135*k}
    {@const slip=ease(t,release-.17,release)}
    {@const fall=part(t,release,release+.23)}
    {@const dx=mix(spot[0]*.78,side?44:-44,slip)}
    {@const dy=mix(spot[1]*.70,0,slip)}
    {@const x=cx+dx*Math.cos(a)-dy*Math.sin(a)}
    {@const y=cy+dx*Math.sin(a)+dy*Math.cos(a)}
    {@const dest=spread[side][k]}
    <g transform="translate({mix(x,dishes[side].x+dest[0],fall)} {mix(y,dishes[side].y+dest[1]-7,fall*fall)}) rotate({angle*(1-fall)+(k-1)*12+fall*13}) scale({mix(.56,.71,fall)})">{@render piece(id,k)}</g>
  {/each}
{/snippet}

{@render plates()}
{#if step===7}{@render portion()}
{:else}
  {@render dressed()}
  {#if step===8}{@render dress()}{:else}{@render top()}{/if}
{/if}
{#each dishes as d,side (d.x)}
  <g transform="translate({d.x+12} {d.y-16}) scale(.84)">{@render steam(p,step===7?.44*ease(divide(side),.55,.97):.33)}</g>
{/each}
