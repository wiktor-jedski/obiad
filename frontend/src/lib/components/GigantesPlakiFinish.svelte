<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import Storage from './BreadOmeletteLeftovers.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { clock, herbs, pan } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { steam, oilBottle } from './ChickenCouscousTools.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { ease, part, mix, spoon } from './ZucchiniKitchen.svelte';
  import { beans, gigante, sauce, casserole, garnish, flecks } from './GigantesPlakiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const picks=beans.slice(0,6);
  const served=[[-29,-2,-13],[-4,-8,14],[23,-2,-23],[-22,9,23],[5,7,-16],[30,9,12]];
  const oilPoint=(u:number)=>[mix(-79,73,u),8*Math.sin(3*Math.PI*u)];
  const oilPath=Array.from({length:51},(_,i)=>(i?'L':'M')+oilPoint(i/50).join(' ')).join(' ');
</script>

{#snippet heatWisps(x:number,y:number,heat:number)}
  {#if heat>0}<g opacity={heat} transform="translate({x} {y})">{@render steam(-40,-20,p)}{@render steam(10,-22,p+.28)}{@render steam(49,-16,p+.50)}</g>{/if}
{/snippet}
{#snippet baking()}
  {@const load=ease(p,.03,.24)}
  {@const close=ease(p,.25,.37)-ease(p,.70,.81)}
  {@const baked=ease(p,.36,.78)}
  {@const out=ease(p,.81,.97)}
  {@const x=mix(162,160,load)}
  {@const y=mix(137,99,load)+24*out}
  {@const s=mix(1,.50,load)+.50*out}
  <g opacity={1-out}>
    <KitchenOven setting="180°C" timing="~1 h" heat={1} door={1-close}>
      {#if out===0}<g transform="translate({x} {y}) scale({s})">{@render casserole(baked)}{@render bubbles(p,0,0,94,22,.55*baked)}</g>{/if}
    </KitchenOven>
  </g>
  {#if out>0}<g transform="translate({x} {y-5*Math.sin(Math.PI*out)}) scale({s})">{@render casserole(1)}{@render heatWisps(0,0,out)}</g>{/if}
{/snippet}

{#snippet rest()}
  {@const lower=ease(p,.035,.28)}
  {@const cool=ease(p,.18,.93)}
  <g transform="translate(161 159) scale(2.21 1.11)">{@render towel(0)}</g>
  <g transform="translate(160 {110+13*lower})">{@render casserole(1)}{@render heatWisps(0,0,1-cool)}</g>
  {#if cool>0}<g transform="translate(249 49)" opacity={ease(cool,0,.20)}>
    <circle r="15" fill="#f2e6cb" stroke="#88785b" /><path d="M0 -12v2m0 20v2m-12 -12h2m20 0h2" fill="none" stroke="#a28e6c" stroke-width="1.7" />
    <path d="M0 0v-9" transform="rotate({260*cool})" stroke="#5d5949" /><path d="M0 0l-4 3" fill="none" stroke="#5d5949" />
  </g>{/if}
{/snippet}

{#snippet scatterParsley()}
  {@const reach=ease(p,.015,.11)}
  {@const away=ease(p,.85,.98)}
  {@const sweep=part(p,.12,.76)}
  {@const x=76+165*sweep+24*away}
  {@const y=65-21*(1-reach)-28*away+2.6*Math.sin(6*Math.PI*sweep)}
  {@const angle=33*reach+8*Math.sin(8*Math.PI*sweep)}
  <g transform="translate(161 159) scale(2.21 1.11)">{@render towel(0)}</g>
  <g transform="translate(160 123)">{@render casserole(1)}</g>
  {#if away<1}<g transform="translate({x} {y}) rotate({angle}) scale(.79)" opacity={1-away}>{@render spoon()}</g>{/if}
  {#each garnish as d (d.i)}
    {@const at=.12+.64*(d.x+1)/2}
    {@const fall=part(p,at,at+.135)}
    {@const sx=(fall>0?76+165*(d.x+1)/2:x)+d.x*6}
    {@const sy=(fall>0?65+2.6*Math.sin(3*Math.PI*(d.x+1)):y)-2+d.y*2}
    <g transform="translate({mix(sx,160+100*d.x,fall)} {mix(sy,123+22.88*d.y,fall*fall)}) rotate({d.angle*(.4+.6*fall)}) scale({mix(.78,1.22,fall)})">{@render herbs(d.i)}</g>
  {/each}
{/snippet}

{#snippet drizzle()}
  {@const u=.30*p}
  {@const trace=part(u,.045,.211)}
  {@const landing=oilPoint(trace)}
  <g transform="translate(161 159) scale(2.21 1.11)">{@render towel(0)}</g>
  <g transform="translate(160 123)">
    {@render casserole(1,true)}
    {#if trace>0}<path d={oilPath} pathLength="1" stroke="#edba55" stroke-width="2.8" stroke-dasharray="1" stroke-dashoffset={1-trace} fill="none" />{/if}
  </g>
  <g transform="translate({160+landing[0]} {123+landing[1]}) scale(.83) translate(-159 -120)" opacity={1-ease(u,.216,.263)}>{@render oilBottle(Math.min(u,.216))}</g>
{/snippet}

{#snippet reheat()}
  {@const hot=ease(p,.035,.45)}
  {@const set=ease(p,.46,.56)}
  {@const time=2*part(p,.56,.915)}
  {@const focus=ease(p,.92,.99)}
  {@const sx=mix(160,84,set)}
  {@const sy=mix(104,98,set)}
  {@const size=mix(1,.62,set)}
  {@const px=mix(227,161,focus)}
  {@const py=mix(139,122,focus)}
  {@const ps=mix(.92,1.46,focus)}
  {@const n=Math.min(1,Math.floor(time))}
  {@const f=time-n}
  {@const dip=ease(f,.04,.18)}
  {@const carry=ease(f,.24,.57)}
  {@const back=n===0?ease(f,.81,1):0}
  {@const reach=ease(f,0,.07)}
  {@const scoopX=sx}
  {@const scoopY=sy+(n===0?-3:4)}
  {@const x=mix(mix(scoopX,px-8,carry),scoopX,back)}
  {@const y=mix(mix(scoopY-22*(1-dip),py-34,carry)-17*Math.sin(Math.PI*carry),scoopY-22,back)}
  {@const full=ease(f,.13,.23)-ease(f,.60,.77)}
  {@const tilt=47*(ease(f,.55,.69)-ease(f,.77,.89))}
  {@const amount=(n+ease(f,.65,.82))/2}
  {@const st=part(p,.005,.45)}
  {@const turn=.48*Math.sin(4*Math.PI*st)*Math.sin(Math.PI*st)}
  {#if set<1}<g opacity={1-set}>{@render burner(160,176,.8*hot*(1-set))}</g>{/if}
  {#if focus<1}
    <g transform="translate({sx} {sy}) scale({size})" opacity={1-focus}>
      {@render pan(0,0,'#887361')}
      {#if amount<1}<g transform="scale({.85*Math.sqrt(1-amount)} {.61*Math.sqrt(1-amount)})">{@render sauce(1,turn)}{@render flecks()}</g>{/if}
      {#each picks as b,j (b.i)}
        {#if time<=Math.floor(j/3)+.09}
          <g transform="translate({1.6*served[j][0]*Math.cos(turn)-2*served[j][1]*Math.sin(turn)} {.46*served[j][0]*Math.sin(turn)+1.2*served[j][1]*Math.cos(turn)}) rotate({served[j][2]+17*turn}) scale(1.25 1.05)">{@render gigante(b.i,1,1,1)}</g>
        {/if}
      {/each}
      {@render heatWisps(0,0,hot*(1-amount))}
    </g>
  {/if}
  {#if st>0 && st<1}
    {@const reachPan=ease(st,0,.10)-ease(st,.88,1)}
    <g opacity={reachPan}><WoodenSpoon x={sx+46*Math.cos(st*4*Math.PI)} y={sy+9*Math.sin(st*4*Math.PI)-25*(1-reachPan)} angle={33+15*Math.cos(st*4*Math.PI)} /></g>
  {/if}
  {#if set>0}
    <g transform="translate({px} {py}) scale({ps})" opacity={set}>
      {@render plate()}
      {#if amount>0}<g transform="scale({.64*Math.sqrt(amount)} {.64*Math.sqrt(amount)})">{@render sauce(1)}{@render flecks()}</g>{/if}
    </g>
  {/if}
  {#if time>0 && time<2}
    <g transform="translate({x} {y}) rotate({tilt}) scale(.94) translate(11 1)" opacity={n===1?reach*(1-ease(f,.83,.98)):reach}><KitchenLadle {full} liquid="#ad4932" /></g>
    {@const head=part(f,.59,.666)}
    {@const tail=part(f,.755,.825)}
    {#if head>tail}<path d="M{x+9} {mix(y+5,py,tail)}Q{x+9} {mix(y+5,py,(head+tail)/2)} {x+8} {mix(y+5,py,head)}" stroke="#b25139" stroke-width="4.7" fill="none" />{/if}
  {/if}
  {#each picks as b,j (b.i)}
    {@const job=Math.floor(j/3)}
    {@const load=ease(time-job,.09,.19)}
    {@const drop=part(time-job,.61+.035*(j%3),.75+.035*(j%3))}
    {@const perched=5*(j%3-1)}
    {#if load>0}
      {@const ox=sx+1.6*served[j][0]*size}
      {@const oy=sy+1.2*served[j][1]*size}
      {@const xx=mix(mix(ox,x+perched,load),px+ps*served[j][0],drop)}
      {@const yy=mix(mix(oy,y-2+(j%3===1?-2:0),load),py+ps*served[j][1],drop*drop)}
      <g transform="translate({xx} {yy}) rotate({served[j][2]}) scale({mix(mix(size*1.25,.61,load),1.21*ps,drop)} {mix(mix(size*1.05,.56,load),1.04*ps,drop)})">{@render gigante(b.i,1,1,1)}</g>
    {/if}
  {/each}
  {#if amount>0}<g opacity={amount*.87}>{@render heatWisps(px,py,1)}</g>{/if}
{/snippet}

{#snippet storing()}
  {@const cool=1-ease(p,.015,.27)}
  <!-- Keep the shared snap lid, container, and open fridge; use the limit in this recipe. -->
  <clipPath id="{id}-cabinet"><path d="M0 105H148V0H320V200H0Z" /></clipPath>
  <g clip-path="url(#{id}-cabinet)"><Storage step={6} progress={part(p,.26,.98)}>
    {#snippet leftovers()}<g transform="scale(.50 .55)">{@render sauce(1)}{#each picks as b,j (b.i)}<g transform="translate({served[j][0]*2} {served[j][1]*1.4}) rotate({b.angle}) scale(1.7)">{@render gigante(b.i,1,1,1)}</g>{/each}{@render flecks()}</g>{/snippet}
  </Storage></g>
  {#if cool>0}<g transform="translate(76 146) scale(.67)">{@render heatWisps(0,0,cool)}</g>{/if}
  {@render clock(70,56,'≤ 2 h',ease(p,.04,.88))}
{/snippet}

{#if step===17}{@render baking()}
{:else if step===18}{@render rest()}
{:else if step===19}{@render scatterParsley()}
{:else if step===20}{@render drizzle()}
{:else if step===21}{@render storing()}
{:else if step===22}{@render reheat()}{/if}
