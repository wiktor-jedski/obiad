<svelte:options namespace="svg" />
<script lang="ts">
  import { mixingBowl } from './JapaneseKatsudonFood.svelte';
  import { stockJug } from './FishStewWithRouilleFood.svelte';
  import { spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  let { progress:p }: {progress:number} = $props();
  const grains=sites(13);
  const additions=[
    { start:.21, x:129, s:.96, color:'#503529' },
    { start:.38, x:169, s:.71, color:'#dcb36e' },
    { start:.55, x:155, s:.71, color:'#fff9e6' }
  ];
  const stock=$derived(part(p,.012,.235));
  const tilt=$derived(ease(stock,.04,.22)-ease(stock,.74,.92));
  const stockFlow=$derived(ease(stock,.23,.74));
  const mixed=$derived(ease(p,.75,.93));
  const turn=$derived(part(p,.725,.935)*4*Math.PI);
  const dip=$derived(ease(p,.686,.747)-ease(p,.925,.99));
  const dark=$derived(.31*ease(p,.286,.337)+.69*mixed);
  const color=$derived(`rgb(${mix(214,155,dark)} ${mix(169,98,dark)} ${mix(95,57,dark)})`);
</script>

{#snippet measure(i:number)}
  {@const a=additions[i]}
  {@const t=part(p,a.start,a.start+.17)}
  {@const approach=ease(t,0,.24)}
  {@const away=ease(t,.78,1)}
  {@const tip=ease(t,.22,.46)-ease(t,.76,.93)}
  {@const empty=ease(t,.41,.69)}
  {@const x=a.x+41*(1-approach)+33*away}
  {@const y=81-19*(1-approach)-28*away}
  {#if t>0 && t<1}
    <g transform="translate({x} {y}) rotate({-44*tip}) scale({a.s}) translate(12 -3)" opacity={approach*(1-away)}>
      {@render spoon()}
      {#if empty<1}<g transform="translate({-8*empty} {2*empty}) scale({1-empty})">
        {#if i<2}<ellipse rx="12.3" ry="4.7" transform="rotate(-20)" fill={a.color} stroke="none" /><path d="M-7 0l6 -2.4" fill="none" stroke="#f9e3b2" stroke-width="1" />
        {:else}<path d="M-12 3q2 -5 5 -6q3 -4 5 -3q4 -3 8 -.3q4 .7 3 3q-8 7 -21 6Z" fill="#fff9e5" stroke="#bdb298" stroke-width=".8" />
          {#each grains as g (g.i)}<rect x={g.x*7-1} y={g.y*2-2} width="1.7" height="1.5" fill="#e2d9bf" stroke="none" />{/each}
        {/if}
      </g>{/if}
    </g>
    {#if i<2}
      {@const front=part(t,.41,.53)}
      {@const tail=part(t,.65,.77)}
      {#if front>tail}<path d="M{x} {mix(y,130,tail)}V{mix(y,130,front)}" fill="none" stroke={a.color} stroke-width={i===0?3.7:2.9} />{/if}
    {:else}
      {#each grains as g (g.i)}
        {@const fall=part(t,.41+.17*g.i/12,.57+.17*g.i/12)}
        {#if fall>0 && fall<1}<rect x={x+g.x*4*fall} y={mix(y,130,fall*fall)} width="2.1" height="1.7" fill="#fff7de" stroke="#b4a68e" stroke-width=".6" />{/if}
      {/each}
    {/if}
  {/if}
{/snippet}

<g transform="translate(153 132) scale(1.09 1.04)">
  {@render mixingBowl(color,.86*ease(stock,.33,.79)+.14*ease(p,.29,.49))}
  {#if p>.29 && mixed<1}
    <path d="M-34 -2Q-22 -8 -7 -3T22 0Q35 2 28 5Q15 9 -3 4Q-14 0 -29 3Z" transform="translate({6*Math.sin(turn)} 0) scale({ease(p,.29,.34)} 1)" fill="#75503b" opacity={.88*(1-mixed)} stroke="none" />
  {/if}
  {#if p>.644 && mixed<1}<g opacity={1-mixed}>{#each grains as g (g.i)}<rect x={3+g.x*(5+19*mixed)} y={g.y*2+Math.sin(turn)*mixed} width="1.6" height="1.5" fill="#fff6d8" stroke="none" />{/each}</g>{/if}
  {#if dip>0}<path d="M-40 1q8 -8 34 -7q36 1 36 7q-2 5 -29 5q-11 -.4 -18 -3" transform="translate({Math.sin(turn)*3} 0)" stroke="#e9c18b" opacity={.65*dip} stroke-width="1.6" fill="none" />{/if}
</g>
{#if stock<1}
  {@const lipX=133-46*ease(stock,.82,1)}
  {@const head=part(stock,.22,.33)}
  {@const tail=part(stock,.68,.79)}
  <g class="stock" transform="translate({lipX} 66) rotate({-61*tilt}) scale(.9) translate(27 25)" opacity={1-ease(stock,.83,1)}>{@render stockJug(.6*(1-stockFlow),'#d6a95f')}</g>
  {#if head>tail}<path d="M{133} {mix(66,131,tail)}V{mix(66,131,head)}" fill="none" stroke="#cca25d" stroke-width="5" />{/if}
{/if}
{#each additions as a,i (a.start)}{@render measure(i)}{/each}
{#if dip>0}<g transform="translate({153+33*Math.sin(turn)+31*(1-dip)} {130+5*Math.cos(turn)-40*(1-dip)}) rotate({-15+12*Math.sin(turn)})" opacity={dip}>{@render spoon()}</g>{/if}

<style>
  .stock :global(.metric text) { display:none; }
</style>
