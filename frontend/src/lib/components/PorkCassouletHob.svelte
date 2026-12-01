<svelte:options namespace="svg" />
<script lang="ts">
  import { burner } from './CarbonaraFood.svelte';
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { cupPour, paste, bubbles, stream } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { salt } from './RatatouilleFood.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { vessel, shoulder, vegetable, seeds, herbage, scattering, pork, veg, fennel, fond, herbal, spot, vegBed, porkBed, braise, liquid, juice, stirrer, rotateX, rotateY } from './PorkCassouletFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const cx=158,cy=111;
  const scoops=[[-41,-2],[-9,6],[24,-6],[49,4]];
  const fat=(t:number)=>`hsl(47 63% ${83-12*t}%)`;
</script>

{#snippet fatPool(amount:number)}
  {#if amount>0}<g opacity={Math.min(1,amount*5)}><ellipse rx={78*Math.sqrt(amount)} ry={17.2*Math.sqrt(amount)} fill="#d5b972" stroke="#ba9f5d" stroke-width="1.1"/><path d="M-62 -3q6 -3 13 -3m22 18q10 2 17 2m46 -23 10 1" stroke="#fff0ad" fill="none" opacity={amount} stroke-width="1.8"/></g>{/if}
{/snippet}
{#snippet fatDollop(t:number)}<path d="M-10 2Q-13 0 -9 -4Q-9 -8 -2 -7Q4 -11 8 -6Q14 -4 12 1Q7 6 -1 5Z" fill={fat(t)} stroke="#bca979" stroke-width="1.3"/><path d="M-6 -4q3 -3 8 -2" fill="none" stroke="#fff5da" stroke-width="1.4"/>{/snippet}
{#snippet fondLayer(amount:number,release=0)}
  {#if amount>0}<g opacity={amount}>
    {#each fond as s (s.i)}
      {@const free=ease(release,(s.x+1)*.39,(s.x+1)*.39+.19)}
      <g transform="translate({74*s.x+10*free} {14*s.y-2.7*free}) rotate({s.angle+50*free}) scale({1-.6*free})" opacity={1-.5*free}>{@render spot(s.i)}</g>
    {/each}
  </g>{/if}
{/snippet}

{#snippet sear()}
  {@const fatTime=4*part(p,.02,.34)}
  {@const pool=ease(p,.08,.39)}
  {@const load=part(p,.385,.66)}
  {@const turn=part(p,.645,.97)}
  {@const spin=2*Math.PI*ease(turn,.12,.87)}
  {@const seared=ease(p,.65,.95)}
  {@render burner(cx,181,1)}
  <g transform="translate({cx} {cy})">{@render vessel()}{@render fatPool(pool)}{@render fondLayer(seared)}
    {#each scoops as xy,i (xy)}
      {@const f=fatTime-i}
      {@const fall=part(f,.3,.57)}
      {@const melt=ease(p,.08+i*.078,.21+i*.060)}
      {#if f>=0 && melt<1}
        <g transform="translate({xy[0]} {xy[1]-44})" opacity={1-ease(f,.58,.96)}>
          <g transform="rotate({-26*ease(f,.15,.4)}) scale(.72)">{@render spoon()}</g>
        </g>
        <g transform="translate({xy[0]} {xy[1]-44*(1-fall*fall)}) scale({.68+.12*fall} {(.68+.12*fall)*(1-.9*melt)})" opacity={1-melt}>{@render fatDollop(melt)}</g>
      {/if}
    {/each}
  </g>
  {#if p>=.365}
    <g opacity={ease(p,.365,.386)}>
      {#if load<1}<g opacity={1-ease(load,.84,.99)}>{@render feeder(Math.min(load,.84))}</g>{/if}
      {#each pork as s,i (s)}
        <g transform={transfer(load,i,pork.length,cx+74*rotateX(s[0]/74,s[1]/15,spin),cy+15*rotateY(s[0]/74,s[1]/15,spin),s[2],.72)}>
          {@render shoulder(ease(seared,i*.025,.81+i*.025))}
        </g>
      {/each}
    </g>
  {/if}
  <g transform="translate({cx} {cy})">{@render stirrer(turn,2*Math.PI)}</g>
{/snippet}

{#snippet soften()}
  {@const heat=1-.67*ease(p,.015,.19)}
  {@const load=part(p,.12,.56)}
  {@const sprinkle=part(p,.52,.70)}
  {@const turn=part(p,.674,.98)}
  {@const a=2*Math.PI*ease(turn,.12,.87)}
  {@const soft=ease(p,.60,.96)}
  {@render burner(cx,181,heat)}
  <g transform="translate({cx} {cy})">{@render vessel()}{@render fatPool(1)}{@render fondLayer(1)}{@render porkBed(a)}</g>
  {#if load<1}<g opacity={1-ease(load,.84,.99)}>{@render feeder(Math.min(load,.84))}</g>{/if}
  {#each veg as s (s.i)}
    <g transform={transfer(load,s.i,veg.length,cx+74*rotateX(s.x,s.y,a),cy+15*rotateY(s.x,s.y,a),s.angle,1)}>{@render vegetable(s.i,soft)}</g>
  {/each}
  {#if p>.48}<g opacity={ease(p,.48,.52)}>
    {#if sprinkle<1}<g transform="translate({cx-5+29*ease(sprinkle,.77,1)} {cy-49-24*ease(sprinkle,.77,1)}) rotate({-27*ease(sprinkle,.05,.22)}) scale(.71)" opacity={1-ease(sprinkle,.77,1)}>{@render spoon()}</g>{/if}
    {#each fennel as s (s.i)}
      {@const at=.16+.37*s.i/fennel.length}
      {@const drop=part(sprinkle,at,at+.28)}
      <g transform="translate({cx+mix(-5+7*s.x,72*rotateX(s.x,s.y,a+.45),drop)} {cy+mix(-49+3*s.y,15*rotateY(s.x,s.y,a+.45),drop*drop)}) rotate({s.angle})">{@render seeds()}</g>
    {/each}
  </g>{/if}
  <g transform="translate({cx} {cy})">{@render stirrer(turn,2*Math.PI)}</g>
{/snippet}

{#snippet vinegarBed(amount:number)}
  {@render fatPool(1)}
  {#if amount>0}<ellipse cx={-19*(1-amount)} rx={78*Math.sqrt(amount)} ry={17.1*Math.sqrt(amount)} fill="#a26346" opacity=".77" stroke="none"/><path d="M-58 -5q12 -4 23 -4m49 23q18 -.4 28 -4" stroke="#e9b385" stroke-width="1.6" fill="none" opacity={amount}/>{/if}
{/snippet}
{#snippet deglaze()}
  {@const dose=2*part(p,.015,.425)}
  {@const scrape=part(p,.452,.94)}
  {@const x=-73+146*scrape}
  {@const a=.12*Math.sin(Math.PI*scrape)}
  {@render burner(cx,181,.33)}
  <g transform="translate({cx} {cy})">
    {@render vessel()}{@render vinegarBed(ease(dose,.26,1.7))}{@render fondLayer(1,scrape)}
    {@render vegBed(a)}{@render porkBed(a)}
    {#each [0,1] as i (i)}
      {@const f=dose-i}
      {#if f>=0 && f<1}
        {@const tip=ease(f,.06,.27)-ease(f,.69,.97)}
        {@const liquid=1-ease(f,.23,.69)}
        {@render stream(-27+i*28,-46,-22+i*28,0,'#a24f44',3.3,ease(f,.22,.33)-ease(f,.61,.72))}
        <g transform="translate({-21+i*28} -46) rotate({-30*tip}) scale(.83)" opacity={1-ease(f,.86,1)}>{@render spoon()}<ellipse rx={10.7*liquid} ry={4.2*liquid} transform="rotate(-20)" fill="#99483f" stroke="none"/></g>
      {/if}
    {/each}
    {#if p>.426 && p<.99}
      {@const touch=ease(p,.426,.47)-ease(p,.94,.99)}
      <g opacity={touch}><WoodenSpoon x={x} y={2.2+5*Math.sin(scrape*3*Math.PI)-24*(1-touch)} angle={44-12*Math.sin(scrape*Math.PI)}/></g>
    {/if}
  </g>
{/snippet}

{#snippet stock()}
  {@const pour=part(p,.01,.33)}
  {@const level=ease(pour,.22,.77)}
  {@const dollop=part(p,.33,.495)}
  {@const drop=ease(dollop,.29,.68)}
  {@const scatter=part(p,.49,.73)}
  {@const turn=part(p,.707,.975)}
  {@const blend=ease(turn,.12,.75)}
  {@const a=2*Math.PI*ease(turn,.12,.87)}
  {@render burner(cx,181,.33)}
  <g transform="translate({cx} {cy})">
    {@render vessel()}{@render vinegarBed(1)}{@render fondLayer(1,1)}{@render liquid(level,0,blend)}{@render vegBed(a)}{@render porkBed(a,1,level)}
    {#if dollop>0 && blend<1}
      {#if dollop<1}<g transform="translate(13 -44) rotate({-36*drop}) scale(.78)" opacity={1-ease(dollop,.69,1)}>{@render spoon()}</g>{/if}
      <g transform="translate({13-9*drop-15*blend} {-44+48*drop}) rotate({-20*drop}) scale({.44+.50*blend} {.49-.26*blend})" opacity={1-blend}>{@render paste()}</g>
    {/if}
    {#if p>=.48}<g opacity={ease(p,.48,.49)}>{@render scattering(scatter,'herbs',0,.6+a,true)}</g>{/if}
    {@render stirrer(turn,2*Math.PI)}
  </g>
  {#if pour<1}<g opacity={1-ease(pour,.84,1)}>{@render cupPour(pour,178,61,163,cy,'#d7bd75',1,.84)}</g>{/if}
{/snippet}

{#snippet simmer()}
  {@const heat=.33+.67*ease(p,.02,.30)-.69*ease(p,.46,.64)}
  {@const active=ease(p,.08,.39)}
  {@const low=ease(p,.46,.64)}
  {@render burner(cx,181,heat)}
  <g transform="translate({cx} {cy})">{@render vessel()}{@render braise(.13*low,false,.038*Math.sin(p*22)*active,false)}
    {@render bubbles(p,0,0,74,14,active*(1-.59*low))}
    {#if low<1}<g opacity={active*(1-low)} transform="scale(1.19 1.33)">{@render bubbles(p+.2,0,0,55,10,active)}</g>{/if}
    <g opacity={active*(.87-.42*low)}>{@render steam(-24,-17,p)}{@render steam(20,-19,p+.24)}</g>
  </g>
  {#if low>0}<g opacity={low}>{@render clock(247,51,'10 min',part(p,.61,.97))}</g>{/if}
{/snippet}
{#snippet taste()}
  {@const touch=ease(p,.05,.19)-ease(p,.26,.41)}
  {@const lift=ease(p,.24,.42)}
  {@const full=ease(p,.17,.23)}
  {@const saltTime=part(p,.43,.70)}
  {@const pepperTime=part(p,.69,.97)}
  {@render burner(cx,181,.31)}
  <g transform="translate({cx} {cy})">{@render vessel()}{@render braise(.13,false,0,false)}{@render bubbles(p,0,0,73,14,.32)}
    {#if p<.45}<g transform="translate({-32-37*lift} {-39+39*touch-22*lift}) rotate({8*lift}) scale(.77)" opacity={1-ease(p,.38,.45)}>{@render spoon()}<ellipse rx={10*full} ry={4*full} transform="rotate(-21)" fill={juice(.13)} stroke="none"/></g>{/if}
    {#each fennel as s (s.i)}
      {@const t=s.i%2?pepperTime:saltTime}
      {@const at=.17+.49*s.i/fennel.length}
      {@const f=part(t,at,at+.26)}
      {#if t>=at}<circle cx={mix(-48+91*at,72*s.y,f)} cy={mix(-49,15*s.x,f*f)} r={s.i%2?1.05:1} fill={s.i%2?'#584737':'#fff0cf'} stroke="none"/>{/if}
    {/each}
    {@render salt(-48+91*saltTime,-49,saltTime)}{@render salt(-48+91*pepperTime,-49,pepperTime,true)}
  </g>
{/snippet}
{#if step===6}{@render sear()}{:else if step===7}{@render soften()}{:else if step===8}{@render deglaze()}{:else if step===9}{@render stock()}{:else if step===10}{@render simmer()}{:else if step===11}{@render taste()}{/if}
