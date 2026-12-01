<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { film } from './BrownStewChickenFood.svelte';
  import { inBowl, portions, sauce, chicken, sheet, pad, marinatingDish } from './AyamPercikFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const plateX=237,plateY=45,plateK=.65,bowlX=67,bowlY=43,bowlK=.56;
  const pourOrder=[0,1,2,5,4,3];
</script>

{#snippet chill()}
  {@const tilt=ease(p,.02,.12)-ease(p,.42,.49)}
  {@const sauceOut=part(p,.11,.435)}
  {@const sweep=6*part(p,.135,.43)}
  {@const row=Math.min(5,Math.floor(sweep))}
  {@const from=inBowl[pourOrder[row]]}
  {@const to=inBowl[pourOrder[Math.min(5,row+1)]]}
  {@const slide=ease(sweep-row,.50,1)}
  {@const cover=ease(p,.45,.60)}
  {@const set=ease(p,.60,.77)}
  {@const shelve=ease(p,.74,.92)}
  {@const close=ease(p,.92,1)}
  {@const x=mix(166-65*set,217,shelve)}
  {@const y=mix(129,121,shelve)-17*Math.sin(Math.PI*shelve)}
  {@const k=mix(1.16-.22*set,.31,shelve)}
  {@const contactX=x+k*mix(from[0],to[0],slide)}
  {@const contactY=y+k*mix(from[1],to[1],slide)-2}
  {@const lipX=contactX-3}
  {@const lipY=contactY-44}
  {#if set>0}<g opacity={set}><clipPath id="{id}-fridge"><path d="M151 8h131v51h-6v115h6v15H151Z"/></clipPath><g clip-path="url(#{id}-fridge)">{@render fridge()}</g></g>{/if}
  <g transform="translate({x} {y}) scale({k})">
    {@render marinatingDish(ease(p,.14,.44))}
    {#each inBowl as s,i (s)}
      {@const coat=ease(sweep-pourOrder.indexOf(i),0,.50)}
      <g transform="translate({s[0]} {s[1]}) rotate({s[2]}) scale({i===4?1.06:.92})">{@render chicken(coat)}</g>
    {/each}
    {#if cover>0}<g transform="translate(0 {-78*(1-cover)}) scale(1.34 1.10)" opacity={Math.min(1,cover*2)}>{@render film()}</g>{/if}
  </g>
  {#if p<.50}
    {@const front=ease(p,.11,.135)}
    {@const tail=ease(p,.431,.45)}
    {@const away=ease(p,.437,.50)}
    <g transform="translate({lipX+28*away} {lipY-7*away}) rotate({23*tilt}) scale(-.38 .38) translate(-44 -119)" opacity={1-away}>
      <Skillet/><g transform="translate({mix(146,49,sauceOut)} 120) scale({.94*(1-sauceOut)} {.92*(1-sauceOut)})">{@render sauce(1)}</g>
    </g>
    {#if front>tail}<path d="M{lipX} {lipY} Q{contactX+2} {lipY+18} {contactX} {contactY}" pathLength="1" stroke-dasharray="{front-tail} 2" stroke-dashoffset={-tail} fill="none" stroke="#d58b55" stroke-width="7.2"/>{/if}
  {/if}
  {#if set>0}
    {@const edge=mix(310,158,close)}
    {@const slant=12*(1-close)}
    <g opacity={set}><path d="M276 60L{edge} {60+slant}V{173+slant}L276 173Z" fill={edge>276?'#dce6db':'#c3d3cc'} stroke="#7c9590"/>
      {#if edge>276}<path d="M279 105l{edge-280} {slant}v8l{280-edge} {-slant}Z M279 142l{edge-280} {slant}v7l{280-edge} {-slant}Z" fill="#afc5b7" stroke="#93afa7"/>{:else}<path d="M{edge+8} {74+slant}h{.20*(276-edge)}" stroke="#758f89" stroke-width="4"/>{/if}
    </g>
    <g transform="translate(90 86)" opacity={ease(p,.88,1)}><circle r="24" fill="#556878" stroke="#aabaad"/><path d="M7 -15A17 17 0 1 0 14 9A17 17 0 0 1 7 -15Z" fill="#f5dda1" stroke="none"/><path d="M12 -9v6m-3 -3h6" stroke="#fae9b5" stroke-width="1.7"/></g>
  {/if}
{/snippet}

{#snippet lift()}
  {@const time=6*part(p,.02,.96)}
  {@const n=Math.min(5,Math.floor(time))}
  {@const t=time-n}
  <g transform="translate(90 128) scale(.91)">{@render marinatingDish(1)}</g>
  <g transform="translate(232 133) scale(.84 1.16)">{@render plate()}</g>
  {#each inBowl as s,i (s)}
    {@const tr=ease(time-i,.20,.77)}
    {@const sourceX=90+.91*s[0]}
    {@const sourceY=128+.91*s[1]}
    {@const destX=232+.78*s[0]}
    {@const destY=131+.9*s[1]}
    {@const x=mix(sourceX,destX,tr)}
    {@const y=mix(sourceY,destY,tr)-56*Math.sin(Math.PI*tr)}
    <g transform="translate({x} {y}) rotate({s[2]+12*Math.sin(Math.PI*tr)}) scale({mix(.78,.76,tr)*(i===4?1.13:1)})">{@render chicken(1)}</g>
    {#if i===n&&tr>0&&tr<.52}
      {@const drip=part(tr,.03,.44)}
      <path d="M0 -3q-.5 2 -1.6 3.5q-.5 2 1.6 2q2 0 1.6 -2Z" transform="translate({mix(x,sourceX+13,drip)} {mix(y+8,128,drip*drip)})" fill="#ce8351" stroke="none"/>
    {/if}
  {/each}
  {@const tr=ease(t,.20,.77)}
  {@const s=inBowl[n]}
  {@const grip=ease(t,.02,.16)-ease(t,.78,.96)}
  {@const end=ease(p,.96,1)}
  <g transform="translate({mix(90+.91*s[0],232+.78*s[0],tr)} {mix(128+.91*s[1],131+.90*s[1],tr)-56*Math.sin(Math.PI*tr)-24*(1-grip)-21*end}) scale(.69)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>
{/snippet}

{#snippet saucer()}<g transform="translate({plateX} {plateY}) scale({plateK} {.71*plateK})">{@render plate()}</g>{/snippet}
{#snippet sourceBowl(level:number)}<g transform="translate({bowlX} {bowlY}) scale({bowlK} {.82*bowlK})">{@render marinatingDish(level)}</g>{/snippet}
{#snippet plateChicken(i:number)}
  <g transform="translate({plateX+inBowl[i][0]*plateK*.89} {plateY+inBowl[i][1]*plateK*.87}) rotate({inBowl[i][2]}) scale({plateK*.86*(i===4?1.1:1)})">{@render chicken(1)}</g>
{/snippet}
{#snippet sheetWork()}
  {@const time=6*part(p,.025,.97)}
  {@const n=Math.min(5,Math.floor(time))}
  {@const t=time-n}
  {@const q=portions[n]}
  {@const placement=step===16}
  {@const topping=step===17}
  {@render sheet()}
  {@render sourceBowl(placement?.71:topping?.71*(1-time/6):1-.29*time/6)}
  {#if !topping}{@render saucer()}{/if}
  {#each portions as pos,i (pos)}
    {@const f=time-i}
    {@const place=ease(f,.23,.77)}
    {@const spread=ease(f,.50,.84)}
    {#if !topping}<g transform="translate({pos.x} {pos.y}) rotate({pos.a}) scale({pos.k})">{@render pad(placement?1:ease(f,.56,.78))}</g>{/if}
    {#if step===15}{@render plateChicken(i)}
    {:else if placement}
      {@const sx=plateX+inBowl[i][0]*plateK*.89}
      {@const sy=plateY+inBowl[i][1]*plateK*.87}
      <g transform="translate({mix(sx,pos.x,place)} {mix(sy,pos.y,place)-28*Math.sin(Math.PI*place)}) rotate({mix(inBowl[i][2],pos.a,place)}) scale({mix(plateK*.86*(i===4?1.1:1),pos.k,place)})">{@render chicken(1)}</g>
    {:else}<g transform="translate({pos.x} {pos.y}) rotate({pos.a}) scale({pos.k})">
      {#if spread<1}{@render chicken(1)}{/if}
      {#if spread>0}
        <clipPath id="{id}-coat-{i}"><rect x="-24" y="-15" width={50*spread} height="31"/></clipPath>
        <g clip-path="url(#{id}-coat-{i})">{@render chicken(1,1)}</g>
      {/if}
    </g>{/if}
  {/each}
  {#if placement}
    {@const grip=ease(t,.02,.18)-ease(t,.77,.94)}
    {@const go=ease(t,.23,.77)}
    <g transform="translate({mix(plateX+inBowl[n][0]*plateK*.89,q.x,go)} {mix(plateY+inBowl[n][1]*plateK*.87,q.y,go)-28*Math.sin(Math.PI*go)-12*(1-grip)}) rotate(43) scale(.62)" opacity={Math.min(1,grip*5)}>{@render tongs(1-grip)}</g>
  {:else}
    {@const reach=ease(t,.15,.51)}
    {@const back=n===5?0:ease(t,.82,1)}
    {@const move=reach-back}
    {@const dip=ease(t,0,.10)-ease(t,.12,.20)}
    {@const sweep=topping?ease(t,.51,.84):0}
    {@const full=ease(t,.08,.15)-ease(t,.52,.76)}
    {@const end=ease(p,.97,1)}
    {@const x=mix(bowlX,q.x+(topping?-13+25*sweep:0),move)}
    {@const y=mix(bowlY-10+10*dip,q.y-(topping?4:8),move)-22*Math.sin(Math.PI*move)-40*end}
    <g transform="translate({x} {y}) rotate({32-24*ease(t,.52,.76)}) scale(.65)" opacity={1-end}>
      {@render spoon()}<ellipse rx={12*full} ry={5*full} transform="rotate(-20)" fill="#c6814e" stroke="none"/>
    </g>
    {#if !topping&&t>.51&&t<.77}<path d="M{q.x-2} {q.y-8}q3 3 1 7" fill="none" stroke="#c48152" stroke-width={3.5*Math.sin(Math.PI*part(t,.51,.77))}/>{/if}
  {/if}
{/snippet}

{#if step===11}{@render chill()}{:else if step===14}{@render lift()}{:else if step>=15&&step<=17}{@render sheetWork()}{/if}
