<svelte:options namespace="svg" />

<script lang="ts">
  import StuffedPeppers from './StuffedPeppers.svelte';
  import Skillet from './Skillet.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { pan } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { potatoCube } from './PaprikaCreamPorkStewFood.svelte';
  import { mince } from './CabbageRollFood.svelte';
  import { carrotDie } from './PoultryHeartGoulashFood.svelte';
  import { shavings, feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { ease, part, mix, bowl, onionDie } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { steam } from './PierogiFood.svelte';
  let {step,progress:p}: {step:number;progress:number}=$props();
  const id=$props.id();
  // Local coordinates are relative to the centre of the rectangular baker's well.
  const well='M-100 -38H100Q105 -38 107 -31L119 25Q121 35 110 35H-110Q-121 35 -119 25L-107 -31Q-105 -38 -100 -38Z';
  const potatoes = sites(39).map((s,i)=>({...s,dx:(i%10-4.5)*(20+Math.floor(i/10)*.6)+(Math.floor(i/10)%2?3:-2),dy:-27+Math.floor(i/10)*17+(i%3)*1.5}));
  const beef = sites(72).map((s,i)=>({...s,dx:(i%12-5.5)*(16+Math.floor(i/12)*.6)+2*Math.sin(i*17),dy:-28+Math.floor(i/12)*11+(i%2)*2}));
  const cheese=sites(63).map(s=>({...s,dx:-97+(s.i%11)*18.8+(Math.floor(s.i/11)%2)*4,dy:-27+Math.floor(s.i/11)*10.7+Math.sin(s.i)*2.5}));
  const crust=cheese.filter(s=>s.i%3!==1);
  const addP=$derived(step===13?part(p,0,.39):1);
  const addB=$derived(step===13?part(p,.25,.67):1);
  const combine=$derived(step===13?ease(p,.57,.95):1);
  const baked=$derived(step===15?ease(p,.40,.77):step>=24?1:0);
  const wet=$derived(step===14?ease(p,.227,.69):step===15?1-baked:0);
  const pour=$derived(step===24?part(p,.235,.77):step>=25?1:0);
  const golden=$derived(step===26?.80*ease(p,.39,.75):step===27?.24+.76*ease(p,.37,.70):0);
  const coverage=$derived(step===25?part(p,.13,.78):step>=26?1:0);
  const coverX=(t:number)=>mix(-86,88,t);
</script>

<defs>
  <clipPath id="{id}-well"><path d={well} /></clipPath>
  <clipPath id="{id}-water"><ellipse cx={mix(-47,0,wet)} rx={145*Math.sqrt(wet)} ry={60*Math.sqrt(wet)} /></clipPath>
  <clipPath id="{id}-cream"><ellipse cx={mix(-86,0,pour)} rx={136*Math.sqrt(pour)} ry={117*Math.sqrt(pour)} /></clipPath>
</defs>

{#snippet dish()}
  <!-- The beginning of the approved loading scene is the oiled, empty baker. -->
  <g transform="translate(-160 -119)"><StuffedPeppers step={5} progress={0} /></g>
{/snippet}
{#snippet meatBit(i:number,cooked:number)}
  <g transform="scale(.72)">{@render mince(1)}<path d="M-7 0q1 4 5 3l4 2 5-2q-3 6-10 4l-4-3Z" fill="#994b30" stroke="none" opacity=".8" /></g>
  {#if i%7===0}<g transform="translate(4 -2) scale(.43)">{@render carrotDie()}</g>
  {:else if i%5===0}<g transform="translate(-4 1) scale(.42)" opacity={.77-.18*cooked}>{@render onionDie()}</g>{/if}
{/snippet}
{#snippet filling()}
  {#if step===13 && addP<1}<g transform={tipPose(addP,-33,-67,35,60)}>{@render colander()}</g>{/if}
  {#if step===13 && p>.25 && addB<1}
    {@const retreat=ease(addB,.81,1)}
    <g transform="translate({31+103*retreat} {-69-40*retreat}) rotate({-36*ease(addB,.04,.24)}) scale(.54) translate(-44 -118)" opacity={ease(addB,0,.08)}><Skillet metalHandle /></g>
  {/if}
  {#if combine>0}<g clip-path="url(#{id}-well)"><path d={well} fill={`hsl(${19+4*baked} 48% ${46-6*baked}%)`} opacity={combine*.96} stroke="none" /></g>{/if}
  {#each potatoes as s (s.i)}
    {@const dx=mix(-34+s.x*55,s.dx,combine)}
    {@const dy=mix(s.y*20,s.dy,combine)}
    <g transform={feedPose(addP,-33,-67,35,s.x,s.y,s.i/38,dx,dy)}><g transform="rotate({s.angle*.33}) scale({mix(.32,.68,part(addP,.28,.8))})">
      {@render potatoCube()}{#if baked>0}<g opacity={baked}>{@render potatoCube(1)}</g>{/if}
    </g></g>
  {/each}
  {#if step!==13 || p>.25}
    {#each beef as s (s.i)}
      {@const at=.24+s.i*.36/71}
      {@const slide=ease(addB,at-.17,at)}
      {@const fall=part(addB,at,at+.19)}
      {@const ang=-.63*ease(addB,.04,.24)}
      {@const sx=(55+43*s.x)*(1-slide)}
      {@const sy=11*s.y*(1-slide)}
      {@const dx=mix(36+s.x*37,s.dx,combine)}
      {@const dy=mix(-2+s.y*14,s.dy,combine)}
      <g transform="translate({mix(31+sx*Math.cos(ang)-sy*Math.sin(ang),dx,fall)} {mix(-69+sx*Math.sin(ang)+sy*Math.cos(ang),dy,fall*fall)}) rotate({s.angle}) scale({mix(.58,1,fall)})" opacity={step===13?ease(addB,0,.08):1}>{@render meatBit(s.i,baked)}</g>
    {/each}
  {/if}
  {#if wet>0}<g clip-path="url(#{id}-well)"><g clip-path="url(#{id}-water)">
    <path d={well} fill="#b5b79e" opacity={.40*wet} stroke="none" />
    <path d="M-103 -19q12 -4 23 -4m33 9q13 3 21 0m47 2q18 -4 27 -3m10 33q18 1 32 -4m-172 3q17 3 30 1m53 9q13 1 24 -1" fill="none" stroke="#e9e5c4" stroke-width="2.1" opacity={wet} />
  </g></g>{/if}
{/snippet}

{#snippet topping()}
  {#if pour>0}<g clip-path="url(#{id}-well)"><g clip-path="url(#{id}-cream)">
    <path d={well} fill={`hsl(${45-8*golden} ${76-4*golden}% ${76-16*golden}%)`} stroke="#ba974e" stroke-width="1.7" />
    {#each crust as s (s.i)}
      <g transform="translate({s.dx} {s.dy}) rotate({s.angle*.31})">
        <path d="M-5 0q.6-2 2-2.8l2.7.4 1.8-1 2.4 2.4-1.6 2.4-3 .8-2-.7-1 .4Z" fill={golden>.45?'#e1ae67':'#f9e1aa'} stroke="none" />
        {#if golden>0}<path d="M-7 1q-2-2 1-3l4-1 2-1 3 1 4 .3 1 2-4 2-3 -.5-2 1Z" fill={s.i%4?'#b87837':'#a5692e'} opacity={golden*(.45+(s.i%4)*.13)} stroke="none" />{/if}
      </g>
    {/each}
    <path d="M-90 -23q10 -4 25 -4m44 14q15-2 25 0m29 35q19 .6 36 -4" stroke="#fff0c1" opacity={1-.6*golden} fill="none" stroke-width="2.4" />
  </g></g>{/if}
  {#if step>=25}
    {@const leave=step===25?ease(p,.83,.98):1}
    {@const lip=mix(-88,89,coverage)}
    {#if leave<1}<g transform="translate({lip+36*leave} {-61-35*leave}) rotate({32*ease(p,.01,.14)}) scale(.39) translate(-71 0)" opacity={1-leave}>{@render bowl()}</g>{/if}
    {#each cheese as s (s.i)}
      {@const at=.7*(s.dx+103)/207}
      {@const slip=ease(coverage,at-.13,at)}
      {@const fall=part(coverage,at,at+.23)}
      {@const distance=(-27+19*s.x)*(1-slip)}
      {@const angle=.56*(step===25?ease(p,.01,.14):1)}
      {@const from=fall>0?mix(-88,89,at):lip}
      <g transform="translate({mix(from+distance*Math.cos(angle)-4*s.y*(1-slip)*Math.sin(angle),s.dx,fall)} {mix(-61+distance*Math.sin(angle)+4*s.y*(1-slip)*Math.cos(angle),s.dy,fall*fall)}) rotate({s.angle+66*Math.sin(fall*Math.PI)}) scale({mix(.57,.84,fall)} {mix(.57,.84,fall)*(1-.44*golden)})" opacity={1-.93*golden}>{@render shavings(s.i)}</g>
    {/each}
  {/if}
{/snippet}

{#snippet assembled()}
  {@render dish()}{@render filling()}{@render topping()}
{/snippet}
{#if step===12}
  {@const tilt=ease(p,.02,.09)-ease(p,.19,.26)}
  {@const oil=ease(p,.10,.19)}
  {@const away=ease(p,.22,.33)}
  {@const radius=(38-10*tilt)*Math.sqrt(1-oil)}
  <g transform="translate(160 128) scale(.88) translate(-160 -119)"><StuffedPeppers step={2} progress={part(p,.21,.97)} /></g>
  {#if oil>0}<ellipse cx="85" cy="111" rx={13*Math.sqrt(oil)} ry={4*Math.sqrt(oil)} fill="#e1c161" opacity={1-ease(p,.31,.44)} stroke="none" />{/if}
  {#if p>.07 && p<.21}<path d="M92 57Q88 70 85 111" pathLength="1" stroke-dasharray="{part(p,.07,.10)-part(p,.18,.21)} 2" stroke-dashoffset={-part(p,.18,.21)} fill="none" stroke="#e2bf5e" stroke-width="3.1" />{/if}
  {#if away<1}<g transform="translate({92+40*away} {57-34*away}) rotate({-46*tilt}) scale(.36) translate(71 0)" opacity={1-away}>
    {@render bowl()}<ellipse cx={(-71+radius)*tilt} rx={radius} ry={8*Math.sqrt(1-oil)} fill="#e6c369" stroke="none" />
  </g>{/if}
{:else if step===15 || step===26 || step===27}
  {@const broil=step===27}
  {@const insert=ease(p,.02,.25)}
  {@const shut=ease(p,.25,.39)}
  {@const open=ease(p,.72,.83)}
  {@const out=ease(p,.84,.99)}
  {@const front=1-insert+out}
  <KitchenOven heat={1} setting={broil?'BROIL':'175°C'} timing={step===15?'40–50 min':broil?'1–2 min':'15 min'} door={1-shut+open}>
    {#if broil}<path d="M83 77q8 -7 16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0" fill="none" stroke="#ff8e4b" stroke-width="3" opacity={(shut-open)*(.72+.28*Math.sin(12*Math.PI*p)**2)} />{/if}
    <g transform="translate(160 {mix(100,128,front)}) scale({mix(.57,.88,front)} {mix(.46,.88,front)})">
      {@render assembled()}
      {#if open>0}<g transform="translate(-4 -37)">{@render steam(p,.72*open)}</g>{/if}
    </g>
  </KitchenOven>
{:else}
  <g transform="translate(160 128) scale(.88)">
    {@render assembled()}
    {#if step===13}
      {@const t=part(p,.54,.97)}
      {@const down=ease(t,0,.12)-ease(t,.86,1)}
      {#if down>0}<g opacity={Math.min(1,3*down)}><WoodenSpoon x={-60*Math.cos(3*Math.PI*t)} y={15*Math.sin(4*Math.PI*t)-31*(1-down)} angle={22+21*Math.sin(3*Math.PI*t)} /></g>{/if}
    {:else if step===14}
      {@render cupPour(p,-42,-1,'#a5cfcd',1,72)}
      {#if p>.24 && p<.69}<ellipse cx="-47" cy="-1" rx={3+(p*51)%7} ry={1+(p*15)%2} fill="none" stroke="#e8f4e3" stroke-width="1.4" />{/if}
    {:else if step===24}
      {@const tip=ease(p,.04,.19)-ease(p,.78,.9)}
      {@const retreat=ease(p,.84,.99)}
      {@const x=coverX(pour)}
      {@const y=-60}
      {@const head=part(p,.18,.235)}
      {@const tail=part(p,.744,.80)}
      {#if head>tail}<path d="M{x} {y}Q{x+3} -39 {x} -1" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke="#ebc87b" stroke-width="8.5" />{/if}
      {#if retreat<1}<g transform="translate({x+32*retreat} {y-23*retreat}) rotate({-44*tip}) scale(.66) translate(81 0)" opacity={1-retreat}>
        {@render pan(0,0,'#817768')}
        {#if pour<1}
          {@const radius=(78-34*tip)*Math.sqrt(1-pour)}
          <ellipse cx={(-81+radius)*tip} rx={radius} ry={15*Math.sqrt(1-pour)} fill="#edc978" stroke="none" />
        {/if}
      </g>{/if}
    {/if}
  </g>
{/if}
