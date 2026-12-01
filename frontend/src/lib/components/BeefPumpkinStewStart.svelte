<svelte:options namespace="svg" />

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { butter } from './PaprikaCreamPorkStewFood.svelte';
  import { butterPool } from './TiroleanDumplingsFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { jug } from './AjiFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { timer } from './PadThai.svelte';
  import { vessel, beef, allium, crust, surface, braised, bubbling, vapour, onions, meats, crusts } from './BeefPumpkinStewFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const flour=sites(44);
  const panSpots=[[-48,-3],[-13,3],[27,-5],[53,5]];
  const batches=[0,3,6,10];
</script>

{#snippet rawBowl()}
  <path d="M-70 0 Q-65 24 -41 37 Q-24 47 0 46 Q25 47 41 37 Q65 25 70 0Z" fill="#9ba9ad" />
  <path d="M-60 12 Q-47 34 -22 38 M26 37 Q45 30 55 18" fill="none" stroke="#e5eceb" stroke-width="3" />
  <ellipse rx="71" ry="17" fill="#e2e8e8" /><ellipse rx="65" ry="13" fill="#88989e" stroke="#606e75" stroke-width="1.5" />
{/snippet}

{#snippet coat()}
  {@const tilt=ease(p,.025,.11)-ease(p,.27,.39)}
  {@const pour=ease(p,.105,.27)}
  {@const t=3*part(p,.32,.94)}
  {@const k=Math.min(2,Math.floor(t))}
  {@const f=t-k}
  {@const arc=Math.sin(Math.PI*part(f,.19,.87))}
  {@const jerk=ease(f,.04,.22)-ease(f,.22,.47)}
  {@const rock=8*jerk-4*Math.sin(f*Math.PI)}
  <g transform="translate({155+8*jerk} {123-8*jerk}) rotate({rock}) scale(1.44 .96)">{@render rawBowl()}
    {#each flour as s (s.i)}
      <ellipse cx={57*s.x} cy={s.y*9} rx={3.5*pour} ry={1.6*pour} opacity={Math.max(.14,.92-.26*t)} fill="#eee3cb" stroke="none" />
    {/each}
  </g>
  {#each meats as m,i (m)}
    {@const flip=part(f,.18,.86)}
    {@const coating=.28*pour+.72*(k+flip)/3}
    {@const dx=m[0]*1.17}
    <g transform="translate({155+dx+7*jerk+(i%2?7:-7)*arc} {121+m[1]*1.35-8*jerk-(31+i%4*6)*arc+Math.sin(rock*Math.PI/180)*dx}) rotate({(i%3-1)*11+rock+(i%2?1:-1)*360*flip}) scale(.79 .75)">{@render beef(0,coating)}</g>
  {/each}
  {#if p<.39}
    <g opacity={1-ease(p,.29,.39)} transform="translate(175 60) rotate({-64*tilt}) scale(.88) translate(27 25)">{@render measuringCup(.53*(1-pour),'#fff4d9')}</g>
    {#each flour as s (s.i)}
      {@const fall=part(p,.1+s.i*.003,.163+s.i*.003)}
      {#if fall>0 && fall<1}<ellipse cx={mix(175,154+s.x*66,fall)} cy={mix(60,119+s.y*7,fall*fall)} rx="2.3" ry="1.5" fill="#f7edda" stroke="none" />{/if}
    {/each}
  {/if}
{/snippet}

{#snippet melt()}
  {@const feed=part(p,.02,.57)}
  {@const melted=(ease(p,.25,.7)+ease(p,.34,.82)+ease(p,.45,.95))/3}
  <g transform="translate(160 93)">{@render vessel(.8)}{@render butterPool(melted,0)}{@render bubbling(p,melted*.17)}</g>
  {#if feed<1}<g transform={tipPose(feed,150,56,35,67)}>{@render plate()}</g>{/if}
  {#each [-1,0,1] as n,i (n)}
    {@const melt=ease(p,[.25,.34,.45][i],[.7,.82,.95][i])}
    {#if melt<1}<g transform={feedPose(feed,150,56,35,.55-.55*i,(i%2)*.6-.25,i/2,160+31*n,92+3*(i%2))}><g transform="scale({.65*(1-melt)} {.65*(1-melt)})">{@render butter()}</g></g>{/if}
  {/each}
{/snippet}

{#snippet potBottom(age:number, scrape:number, wave:number)}
  {@render butterPool(1-.27*age,age*.5)}
  {#each crusts as c (c.i)}
    <g transform="translate({(75-55*scrape)*c.x+18*wave*scrape} {(15-6*scrape)*c.y+3*wave*scrape})" opacity={age}>{@render crust(c.i,scrape)}</g>
  {/each}
{/snippet}

{#snippet brownBatches()}
  {@const time=3*part(p,.025,.96)}
  {@const batch=Math.min(2,Math.floor(time))}
  {@const f=time-batch}
  {@const enter=ease(f,.025,.22)}
  {@const tilt=24*(ease(f,0,.07)-ease(f,.22,.33))}
  {@const radians=tilt*Math.PI/180}
  {@const sear=ease(f,.23,.55)}
  {@const turn=ease(f,.36,.48)}
  {@const gather=ease(f,.55,.68)}
  {@const carry=ease(f,.68,.86)}
  {@const deposit=ease(f,.86,.97)}
  {@const spoonX=mix(102,238,carry)}
  {@const spoonY=mix(119,103,carry)-39*Math.sin(carry*Math.PI)}
  <g transform="translate(101 117) scale(.71)">{@render vessel(.8)}{@render potBottom((batch+sear)/3,0,0)}{@render bubbling(p,.19+.35*enter*(1-gather))}{@render vapour(p,.36*enter*(1-gather))}</g>
  <g transform="translate(244 120) scale(.88 .92)">{@render bowl()}</g>
  <g transform="translate(113 61) rotate({tilt}) translate(-50 0) scale(.71 .63)" opacity={1-ease(time,2.24,2.43)}>{@render rawBowl()}</g>
  {#if f>.29 && f<.5}
    <g transform="translate({mix(66,137,turn)} {118-9*Math.sin(turn*Math.PI)}) scale(.69) rotate(-17)" opacity={ease(f,.29,.36)-ease(f,.47,.5)}>{@render spatula()}</g>
  {/if}
  {#if f>.49 && deposit<1}<g transform="translate({spoonX} {spoonY+5-12*(1-ease(f,.49,.59))-14*deposit}) rotate({22*deposit}) scale(.84)" opacity={ease(f,.49,.56)-ease(f,.95,.98)}>{@render slotted()}</g>{/if}
  {#each meats as m,i (m)}
    {@const local=i-batches[batch]}
    {@const done=i<batches[batch]}
    {@const active=!done && i<batches[batch+1]}
    {@const pan=panSpots[active?local:0]}
    {@const slide=active?ease(f,.01+local*.019,.07+local*.019):0}
    {@const drop=active?ease(f,.07+local*.019,.16+local*.019):0}
    {@const fromX=(-50+m[0]*.63)*(1-slide)}
    {@const fromY=(m[1]*.6-2)*(1-slide)}
    {@const rawX=113+fromX*Math.cos(radians)-fromY*Math.sin(radians)}
    {@const rawY=61+fromX*Math.sin(radians)+fromY*Math.cos(radians)}
    {@const bowlX=244+m[0]*.78}
    {@const bowlY=118+m[1]*.83}
    {@const dx=(local-(batches[batch+1]-batches[batch]-1)/2)*8.9}
    {@const x=done?bowlX:mix(mix(mix(rawX,101+pan[0]*.71,drop),spoonX+dx,active?gather:0),bowlX,active?deposit:0)}
    {@const y=done?bowlY:mix(mix(mix(rawY,117+pan[1]*.71,drop*drop),spoonY+(local%2)*3,active?gather:0),bowlY,active?deposit*deposit:0)}
    {@const flip=active?ease(f,.32+local*.025,.42+local*.025):0}
    <g transform="translate({x} {y-(active?8*Math.sin(flip*Math.PI):0)}) rotate({(i%3-1)*12+180*flip*(1-gather)}) scale(.59 {.51*(1-.48*Math.sin(flip*Math.PI))})">{@render beef(done?1:active?sear:0,done?0:1-(active?sear:0))}</g>
  {/each}
{/snippet}

{#snippet saute()}
  {@const add=part(p,.015,.41)}
  {@const soften=ease(p,.38,.9)}
  {@const phase=part(p,.35,.9)*Math.PI*4}
  {@const sweep=Math.sin(phase)}
  <g transform="translate(160 93)">{@render vessel(.8)}{@render potBottom(1,soften,sweep)}</g>
  {#if add<1}<g transform={tipPose(add,145,60,44,67)}>{@render plate()}</g>{/if}
  {#each onions as s (s.i)}
    <g transform={feedPose(add,145,60,44,s.x,s.y,s.i/33,160+78*s.x+sweep*9,93+16*s.y+sweep*2)}><g transform="rotate({s.angle+soften*19})">{@render allium(s.i,soften)}</g></g>
  {/each}
  <g transform="translate(160 93)">{@render bubbling(p,.19+.2*soften)}{@render vapour(p,.24+.37*soften)}</g>
  {#if p>.31 && p<.98}
    {@const touch=ease(p,.31,.38)-ease(p,.90,.98)}
    <g opacity={touch}><WoodenSpoon x={160+61*sweep} y={95+11*Math.cos(phase)-25*(1-touch)} angle={33-15*sweep} /></g>
  {/if}
  <g transform="translate(3 5) scale(.83)">{@render timer('1 min',soften)}</g>
{/snippet}

{#snippet stockJug(t:number, poured:number)}
  {@const tilt=ease(t,.04,.24)-ease(t,.81,.97)}
  {@const h=mix(-22,120,poured)}
  {@const slope=(h+43)/37*tilt}
  {@const lipY=33+32*tilt}
  <g opacity={ease(t,0,.06)-ease(t,.90,1)}>
    {@render stream(184,lipY,178,93,'#986344',5,ease(t,.24,.31)-ease(t,.73,.81))}
    <g transform="translate(184 {lipY}) rotate({-Math.atan(slope)*180/Math.PI}) scale(.73) translate(37 43)">
      {@render jug(0,0,0)}
      <clipPath id="{id}-stock"><path d="M-37 -43 L27 -42 L20 31 Q5 37 -17 33 L-28 -32Z" /></clipPath>
      {#if poured<1}<g clip-path="url(#{id}-stock)" opacity={1-ease(poured,.94,1)}>
        <path d="M-45 {h-45*slope} L37 {h+37*slope} V330 H-45Z" fill="#986344" stroke="none" />
        <path d="M-45 {h-45*slope} L37 {h+37*slope}" stroke="#e2b27a" stroke-width="2" />
      </g>{/if}
      <g fill="#fff6de" stroke="#544437" stroke-width="1.8" paint-order="stroke" font-size="11" font-family="sans-serif" font-weight="bold">
        <text x="5" y="-17">4</text><text x="4" y="6">2</text><text x="-14" y="26">cups</text>
      </g>
      <path d="M15 -22h7 M16 -10h5 M14 1h6 M15 13h4" fill="none" stroke="#ede7cb" stroke-width="1.6" />
    </g>
  </g>
{/snippet}

{#snippet buildStew()}
  {@const returnBeef=part(p,0,.33)}
  {@const stockT=part(p,.32,.64)}
  {@const stock=part(stockT,.24,.8)}
  {@const mashT=part(p,.62,.97)}
  {@const tilt=ease(mashT,.03,.24)}
  {@const mash=ease(mashT,.28,.84)}
  {@const leave=ease(mashT,.85,1)}
  <g transform="translate(160 93)">
    {@render vessel(.8)}{@render potBottom(1,1,0)}{@render surface(stock,mash,0,0)}
    {#each onions as s (s.i)}<g transform="translate({78*s.x} {16*s.y}) rotate({s.angle+19}) scale({1-.35*stock} {1-.5*stock})" opacity={1-.32*stock}>{@render allium(s.i,1)}</g>{/each}
  </g>
  {#if returnBeef<1}<g transform={tipPose(returnBeef,151,53,43,71)}>{@render bowl()}</g>{/if}
  {#each meats as m,i (m)}
    {#if returnBeef<.8}
      <g transform={feedPose(returnBeef,151,53,43,m[0]/70,m[1]/13,i/(meats.length-1),160+m[0],93+m[1])}><g transform="rotate({(i%3-1)*11}) scale(.79 .64)">{@render beef(1)}</g></g>
    {:else}<g transform="translate(160 93)">{@render braised(i,.49*stock+.45*mash)}</g>{/if}
  {/each}
  {#if p>=.32 && stockT<1}{@render stockJug(stockT,stock)}{/if}
  {#if p>=.62 && leave<1}
    <g transform="translate({150-80*leave} {58-46*leave}) rotate({42*tilt}) scale(.61) translate(-64 0)">
      {@render bowl()}
      {#if mash<1}<g transform="translate({34*mash} 0) scale({1-mash} {1-.85*mash})">
        <path d="M-61 0 Q-58 -10 -40 -11 Q-32 -19 -18 -14 Q-3 -23 10 -16 Q34 -20 40 -10 Q54 -11 60 -1 Q50 12 0 12 Q-45 11 -61 0Z" fill="#dc7c32" stroke="#b2632d" /><path d="M-42 -3 Q-25 -14 -12 -7 T20 -8 M-22 4 q14 -5 29 -3" fill="none" stroke="#f4ab58" stroke-width="2.6" />
      </g>{/if}
    </g>
    {@const stream=ease(mashT,.23,.34)-ease(mashT,.75,.86)}
    {#if stream>0}<path d="M150 58 Q153 65 164 72 Q175 78 175 {58+35*ease(mashT,.23,.34)}" stroke="#e18639" stroke-width={11*stream} fill="none" />{/if}
    {#if mashT>.08 && mashT<.87}<g opacity={ease(mashT,.08,.19)-ease(mashT,.78,.87)}><WoodenSpoon x={mix(119,149,part(mashT,.18,.77))} y={mix(40,59,part(mashT,.18,.77))} angle={62} /></g>{/if}
  {/if}
  <g transform="translate(160 93)">{@render vapour(p,.44)}</g>
{/snippet}

{#if step===4}{@render coat()}
{:else if step===5}{@render melt()}
{:else if step===6}{@render brownBatches()}
{:else if step===7}{@render saute()}
{:else if step===8}{@render buildStew()}{/if}
