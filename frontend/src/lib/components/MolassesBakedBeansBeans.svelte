<svelte:options namespace="svg" />
<script lang="ts">
  import { pan,clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { colander,basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { bubbles,stream } from './OssobucoFood.svelte';
  import { part,ease,mix } from './ZucchiniKitchen.svelte';
  import { beans,navy,beansInPot,liquid,stockBowl,point,water,stock,quantity,waterPour } from './MolassesBakedBeansFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#snippet soaking()}
  {@const fill=ease(p,.10,.39)}
  {@const night=ease(p,.41,.92)}
  <g transform="translate(153 105)">
    {@render pan(0,0,'#887361')}{@render beansInPot(night)}{@render liquid(fill,water,.56)}
  </g>
  {@render waterPour(part(p,0,.54),180,104,'1.5 L')}
  {#if night>0}<g transform="translate(54 31)" opacity={ease(night,0,.16)}>
    <rect width="66" height="39" rx="8" fill="#535d77" stroke="#414b63" stroke-width="1.7" />
    <path d="M10 28q22 -23 46 -10" fill="none" stroke="#adb6c8" stroke-dasharray="2 4" stroke-width="1" />
    <g transform="translate({14+37*night} {23-9*Math.sin(Math.PI*night)})"><path d="M3 -9C-8 -10 -12 4 -2 9Q5 13 10 5C1 7 -4 -2 3 -9Z" fill="#fae4a4" stroke="#ecce89" stroke-width="1" /></g>
    <path d="M16 9v4m-2 -2h4m32 -3v4m-2 -2h4" stroke="#e7e2c7" stroke-width="1.3" />
  </g>{/if}
{/snippet}

{#snippet section(level:number)}
  <g transform="translate(153 122)" opacity={ease(level,0,.23)}>
    <clipPath id="{id}-section"><path d="M-48 5Q0 16 48 5l-3 25Q0 42 -45 30Z" /></clipPath>
    <g clip-path="url(#{id}-section)">
      <rect x="-50" y="3" width="100" height="39" fill="#997d5c" />
      <path d="M-50 {28-21*level}Q0 {39-21*level} 50 {28-21*level}V42H-50Z" fill="#b4d7d4" stroke="#e2eece" stroke-width="1.3" />
      {#each beans as b (b.i)}<g transform="translate({47*b.x} {30+3*b.y-4*b.x*b.x}) rotate({b.angle}) scale(.50 .47)">{@render navy(b.i)}</g>{/each}
    </g>
    <path d="M-48 5Q0 16 48 5l-3 25Q0 42 -45 30Z" fill="none" stroke="#814631" stroke-width="1.4" />
    {#if level>.6}<g opacity={ease(level,.6,1)}><path d="M49 8h7m-3 0v19m-4 0h7" stroke="#fff0c8" fill="none" stroke-width="1.5" /><text x="60" y="22" fill="#fff2cd" stroke="#784530" stroke-width="1.9" paint-order="stroke" font-size="10" font-family="system-ui,sans-serif" font-weight="700">5 cm</text></g>{/if}
  </g>
{/snippet}

{#snippet drain(save:boolean)}
  {@const t=part(p,0,save?.66:.39)}
  {@const bring=ease(t,.015,.25)}
  {@const pour=ease(t,.30,.81)}
  {@const tip=30*(ease(t,.14,.33)-ease(t,.80,1))}
  {@const reset=save?ease(p,.64,.85):ease(p,.38,.54)}
  {@const lift=save?ease(p,.66,.97):reset}
  {@const toss=save?0:part(p,.54,.73)}
  {@const clear=save?0:ease(p,.72,.82)}
  {@const refresh=save?0:part(p,.755,.98)}
  {@const fresh=ease(refresh,.18,.72)}
  {@const size=mix(1,.64,bring)+.36*(save?0:reset)}
  {@const lipX=mix(235,154,bring)+(save?-18:81)*reset}
  {@const lipY=mix(105,65,bring)+(save?-4:40)*reset}
  {@const basketSize=.76}
  {@const sx=mix(201,save?80:111,lift)-12*clear}
  {@const sy=mix(save?89:104,save?116:61,lift)+6*(1-bring)-3*clear}
  {@const tilt=30*(ease(toss,.015,.24)-ease(toss,.78,1))}
  {@const sieveLipX=sx+60*basketSize}
  {@const bowlX=201+21*lift}
  {@const bowlY=145+6*(1-bring)}
  {@const flow=ease(t,.28,.35)-ease(t,.75,.84)}
  {@const filtered=ease(t,.34,.43)-ease(t,.81,.94)}
  {#if save}
    <g opacity={bring} transform="translate({bowlX} {bowlY}) scale(.85 .78)">{@render stockBowl(pour)}</g>
    {#if lift>0}<g opacity={lift}>{@render quantity(bowlX,bowlY+27,'750 mL')}</g>{/if}
  {:else if reset<1}<g opacity={bring*(1-reset)} transform="translate(0 {6*(1-bring)+6*reset})">{@render basin()}</g>{/if}
  {#if filtered>0}<g opacity={filtered} stroke={save?stock:'#acc3bb'} stroke-width="2.3" fill="none">
    {#each [-12,-3,8,15] as dx (dx)}<path d="M{sx+dx} {sy+26}q{dx*-.18} 3 {-dx*.3} {save?25:32}" stroke-dasharray="4 5" stroke-dashoffset={-t*115} />{/each}
  </g>{/if}
  {#if reset<1 || !save}
    <g opacity={save?1-reset:1} transform="translate({lipX} {lipY}) rotate({tip}) scale({size}) translate(-82 0)">
      {@render pan(0,0,'#8a7561')}
      {#if pour<1}<g opacity={ease(t,0,.26)} transform="translate({78*pour} 0) scale({1-pour})"><ellipse rx="81" ry="19" fill={save?stock:water} stroke="none" /></g>{/if}
    </g>
  {/if}
  {#if clear<1}<g opacity={bring*(1-clear)} transform="translate({sieveLipX} {sy}) rotate({tilt}) scale({basketSize}) translate(-60 0)">{@render colander()}</g>{/if}
  {@render stream(lipX,lipY,194,sy,save?stock:'#acbeb2',7,flow)}
  {#each beans as b (b.i)}
    {@const at=.30+.31*b.i/beans.length}
    {@const slide=ease(t,at-.075,at)}
    {@const fall=part(t,at,at+.18)}
    {@const second=.20+.38*(1-b.x)/2}
    {@const slideBack=ease(toss,second-.14,second)}
    {@const fallBack=part(toss,second,second+.21)}
    {@const start=point(lipX,lipY,size,tip,(-82+74*b.x)*(1-slide),15*b.y*(1-slide))}
    {@const caught=point(sieveLipX,sy,basketSize,tilt,(-60+51*b.x)*(1-slideBack),8*b.y*(1-slideBack))}
    {@const x=mix(mix(start[0],caught[0],fall),153+74*b.x,fallBack)}
    {@const y=mix(mix(start[1],caught[1],fall*fall),105+15*b.y,fallBack*fallBack)}
    <g transform="translate({x} {y}) rotate({b.angle+tip*(1-fall)+tilt*fall*(1-fallBack)}) scale({mix(mix(.79*size,.60,fall),.79,fallBack)} {mix(mix(.70*size,.54,fall),.70,fallBack)})">{@render navy(b.i)}</g>
  {/each}
  {#if t<.26}
    <g transform="translate({lipX} {lipY}) rotate({tip}) scale({size}) translate(-82 0)">{@render liquid(1,save?stock:water,(save?.60:.56)*(1-ease(t,0,.26)))}</g>
  {/if}
  {#if !save && refresh>0}
    <g transform="translate(153 105)">{@render liquid(fresh,water,.63)}</g>
    <g opacity={ease(refresh,0,.09)}>{@render waterPour(refresh,176,105)}</g>
    {@render section(fresh)}
  {/if}
{/snippet}

{#snippet simmer()}
  {@const heat=ease(p,.025,.32)}
  {@const cooked=ease(p,.20,.95)}
  {@render burner(153,177,.39*heat)}
  <g transform="translate(153 105)">
    {@render pan(0,0,'#8a7561')}{@render beansInPot()}
    {@render liquid(1,`color-mix(in srgb, ${water}, ${stock} ${100*cooked}%)`,.60)}
  </g>
  {@render bubbles(p,153,105,73,14,.77*heat)}
  <g opacity={heat}>{@render steam(111,84,p)}{@render steam(182,82,p+.42)}{@render clock(249,54,'30 min',cooked)}</g>
{/snippet}
{#if step===1}{@render soaking()}{:else if step===2 || step===4}{@render drain(step===4)}{:else if step===3}{@render simmer()}{/if}
