<svelte:options namespace="svg" />

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon, sieve, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { seasoning } from './SeswaaFood.svelte';
  import { bubbling, vapour } from './BeefPumpkinStewFood.svelte';
  import { paste, stream } from './OssobucoFood.svelte';
  import { timer } from './PadThai.svelte';
  import { stew, meat, veg, casserole, morsel, oil, fond } from './BeefBourguignonFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const plateMeat=[[103,90],[148,86],[194,87],[112,112],[157,108],[204,110]];
  const panSites=[[-31,-7],[28,-5],[-3,9]], stash=[[-25,-3],[-1,-5],[21,-2],[-18,4],[4,2],[22,4]];
  const panX=111,panY=113,panScale=.73;
</script>

{#snippet fatKnob()}
  <path d="M-15 2 Q-18 -3 -12 -7 Q-11 -12 -4 -10 Q4 -18 9 -9 Q17 -8 16 -1 Q20 5 10 7 Q-2 11 -15 5Z" fill="#f4e8c9" stroke="#bda988" stroke-width="1.3"/><path d="M-9 -5 q4 -4 9 -3 m0 6 q5 -2 9 -1" stroke="#fffae7" fill="none"/>
{/snippet}
{#snippet melt()}
  {@const heat=ease(p,.02,.28)}
  {@const tip=ease(p,.18,.36)}
  {@const drop=ease(p,.33,.51)}
  {@const melt=ease(p,.52,.94)}
  {@render casserole(heat)}
  <g transform="translate(160 93)">{@render oil(melt)}{@render bubbling(p,melt*.13)}</g>
  {#if p<.65}<g transform="translate({155+50*ease(p,.47,.65)} {44+16*tip-4*ease(p,.47,.65)}) rotate({-41*tip}) scale(.72)" opacity={1-ease(p,.47,.65)}>{@render spoon()}</g>{/if}
  {#if melt<1}<g transform="translate({156+4*drop} {40+16*tip+37*drop}) scale({.70*(1-melt)} {.66*(1-melt)})">{@render fatKnob()}</g>{/if}
{/snippet}
{#snippet seasonBeef()}
  <g transform="translate(154 113) scale(1.67 1.48)">{@render plate()}</g>
  <g transform="translate(0 13)">
    {#each plateMeat as s,i (s)}<g transform="translate({s[0]} {s[1]}) scale(1.31 1.24)">{@render morsel('beef',i,0)}</g>{/each}
    {@render seasoning(part(p,0,.49),false,132)}{@render seasoning(part(p,.49,.97),true,181)}
  </g>
{/snippet}
{#snippet collector(amount:number)}
  <g transform="translate(235 151) scale(.79 .75)">{@render bowl()}{#if amount>0}<ellipse rx={52*Math.sqrt(amount)} ry={11*Math.sqrt(amount)} fill="#895033" stroke="#a56d46" stroke-width="1.2"/>{/if}</g>
  <g transform="translate(235 111) scale(.71)">{@render sieve()}</g>
{/snippet}
{#snippet droplets(t:number,volume:number)}
  {#if t>0 && t<1}{#each [-10,2,11] as d,i (d)}
    {@const f=(t*3+i*.32)%1}
    <path d="M0 -3q-3 4 -.6 5q3 1 .6 -5Z" transform="translate({235+d} {136+14*f*f})" fill="#9a6945" stroke="none" opacity={volume*Math.sin(Math.PI*f)}/>
  {/each}{/if}
{/snippet}
{#snippet brownBatches()}
  {@const clock=2*part(p,.015,.97)}
  {@const batch=Math.min(1,Math.floor(clock))}
  {@const f=clock-batch}
  {@const tilt=ease(f,.035,.15)}
  {@const leave=ease(f,.34,.43)}
  {@const px=mix(207,146,tilt)+43*leave}
  {@const py=58-16*leave}
  {@const a=-.47*tilt}
  {@const sear=ease(f,.34,.54)}
  {@const gather=batch===0?ease(f,.75,.81):0}
  {@const carry=batch===0?ease(f,.81,.94):0}
  {@const dump=batch===0?ease(f,.94,.995):0}
  {@const sx=mix(panX,235,carry)}
  {@const sy=mix(panY,110,carry)-33*Math.sin(carry*Math.PI)}
  <g transform="translate({panX} {panY}) scale({panScale}) translate(-160 -93)">{@render casserole(.91)}<g transform="translate(160 93)">{@render oil(.73)}{@render fond((batch+sear)/2)}{@render bubbling(p,.34*sear*(1-gather))}</g></g>
  {@render collector(.36*(batch+carry))}
  {#if leave<1}<g transform="translate({px} {py}) rotate({a*180/Math.PI}) scale(.76 .63)" opacity={(batch?ease(f,0,.035):1)*(1-leave)}>{@render plate()}</g>{/if}
  {#if batch===0 && f>.72}<g transform="translate({sx} {sy+4-10*(1-gather)-9*dump}) scale(.76)" opacity={ease(f,.72,.76)-ease(f,.97,1)}>{@render slotted()}</g>{/if}
  {#each meat as m,i (m)}
    {@const j=i%3}
    {@const active=Math.floor(i/3)===batch}
    {@const st=stash[i]}
    {@const pan=panSites[j]}
    {@const slide=ease(f,.08+j*.026,.16+j*.026)}
    {@const drop=active?ease(f,.16+j*.026,.283+j*.026):0}
    {@const flip=active?ease(f,.50+j*.075,.575+j*.075):0}
    {@const done=i<batch*3}
    {@const u=mix((j-1)*20,-47,slide)}
    {@const v=j%2*4-2}
    {@const rawX=px+u*Math.cos(a)-v*Math.sin(a)}
    {@const rawY=py+u*Math.sin(a)+v*Math.cos(a)}
    {@const x=done?235+st[0]:mix(mix(mix(rawX,panX+pan[0],drop),sx+(j-1)*11,gather),235+st[0],dump)}
    {@const y=done?110+st[1]:mix(mix(mix(rawY,panY+pan[1],drop*drop),sy+j%2,gather),110+st[1],dump)}
    {#if done || active}<g transform="translate({x} {y-9*Math.sin(flip*Math.PI)}) rotate({m.a+115*Math.sin(flip*Math.PI)}) scale(.78 {.80*(1-.64*Math.sin(flip*Math.PI))})" opacity={active && batch?ease(f,0,.035):1}>{@render morsel('beef',i,done?1:.25*sear+.75*flip)}</g>{/if}
  {/each}
  {#if f>.45 && f<.76}
    {@const turn=3*part(f,.50,.725)}
    {@const j=Math.min(2,Math.floor(turn))}
    {@const stroke=turn-j}
    {@const s=panSites[j]}
    {@const next=panSites[Math.min(2,j+1)]}
    <g transform="translate({panX+mix(s[0],next[0],ease(stroke,.83,1))} {panY+mix(s[1],next[1],ease(stroke,.83,1))-9*Math.sin(stroke*Math.PI)-16*(1-ease(f,.45,.50))}) rotate({18*Math.sin(stroke*Math.PI)}) scale(.8)" opacity={ease(f,.45,.50)-ease(f,.725,.76)}>{@render tongs(Math.cos(stroke*Math.PI)**2)}</g>
  {/if}
  {#if batch===0}{@render droplets(carry,.9)}{/if}
  <g transform="translate(0 4) scale(.76)">{@render timer('3–5 min',sear)}</g>
{/snippet}
{#snippet drainBeef()}
  {@const clock=3*part(p,.015,.93)}
  {@const j=Math.min(2,Math.floor(clock))}
  {@const f=clock-j}
  {@const lift=ease(f,.24,.68)}
  {@const drop=ease(f,.69,.84)}
  {@const reset=ease(f,.85,1)}
  {@const source=panSites[j]}
  {@const target=stash[3+j]}
  {@const x=mix(panX+source[0],235+target[0],lift)}
  {@const y=mix(panY+source[1],95+target[1],lift)-31*Math.sin(lift*Math.PI)}
  <g transform="translate({panX} {panY}) scale({panScale}) translate(-160 -93)">{@render casserole(.65)}<g transform="translate(160 93)">{@render oil(.43)}{@render fond(1)}</g></g>
  {@render collector(.36+.62*(j+drop)/3)}
  <g transform="translate({mix(x,panX+panSites[Math.min(2,j+1)][0],reset)} {mix(y+4,panY+panSites[Math.min(2,j+1)][1]-14,reset)-18*(1-ease(f,.02,.24))}) rotate({17*drop*(1-reset)}) scale(.76)" opacity={1-ease(p,.925,.985)}>{@render slotted()}</g>
  {#each meat as m,i (m)}
    {@const k=i-3}
    {@const x0=k<j?235+stash[i][0]:k===j?x:panX+panSites[k][0]}
    {@const y0=k<j?110+stash[i][1]:k===j?y+15*drop:panY+panSites[k][1]}
    <g transform="translate({x0} {y0}) rotate({m.a}) scale(.78)">{@render morsel('beef',i,1)}</g>
  {/each}
  {@render droplets(part(p,.06,.975),1)}
{/snippet}
{#snippet stirSpoon(t:number,phase:number)}
  {@const touch=ease(t,0,.13)-ease(t,.86,1)}
  {#if touch>0}<g opacity={touch}><WoodenSpoon x={160+60*Math.sin(phase)} y={93+11*Math.cos(phase)-25*(1-touch)} angle={26-16*Math.sin(phase)}/></g>{/if}
{/snippet}
{#snippet aromatics()}
  {@const feed=part(p,.02,.53)}
  {@const stir=part(p,.46,.99)}
  {@const phase=stir*4*Math.PI}
  {@const cook=ease(p,.45,.91)}
  {@const tilt=ease(feed,.03,.20)}
  {@const leave=ease(feed,.81,1)}
  {@render casserole(.85)}<g transform="translate(160 93)">{@render oil(.49)}{@render fond(1)}</g>
  {#if leave<1}<g transform="translate({125-67*leave} {48-23*leave}) rotate({18*tilt}) scale(.93 .68)" opacity={1-leave}>{@render plate()}</g>{/if}
  {#each veg as s,i (s)}
    {@const fall=ease(feed,.13+.032*i,.36+.032*i)}
    {@const x=mix(125+.58*s.x,160+s.x+5*Math.sin(phase)*cook,fall)}
    {@const y=mix(48+.53*s.y+.18*s.x*tilt,93+s.y+2*Math.cos(phase)*Math.sin(phase),fall*fall)}
    <g transform="translate({x} {y}) rotate({s.a+11*Math.sin(phase)})">{@render morsel(s.k,i,cook)}</g>
  {/each}
  <g transform="translate(160 93)">{@render bubbling(p,.3*cook)}{@render vapour(p,.35*cook)}</g>{@render stirSpoon(stir,phase)}
{/snippet}
{#snippet pasteStep()}
  {@const load=ease(p,.02,.21)}
  {@const drop=ease(p,.22,.33)}
  {@const stir=part(p,.34,.98)}
  {@const blend=ease(stir,.08,.83)}
  {@const phase=4*Math.PI*stir}
  {@render casserole(.65)}
  <g transform="translate(160 93)">{@render oil(.49)}{@render fond(1)}<ellipse rx={88*blend} ry={19*blend} fill="#ac532e" stroke="none" opacity=".8"/>
    {#each veg as s,i (s)}<g transform="translate({s.x+4*Math.sin(phase)} {s.y+2*Math.sin(phase)}) rotate({s.a+12*Math.sin(phase)})">{@render morsel(s.k,i,1)}</g>{/each}
    {#if blend>0}<path d="M-62 1q14 -7 33 -4m33 15q18 5 38 -1m-21 -18 17 2" stroke="#bb552c" stroke-width="3" opacity={blend} fill="none"/>{/if}
  </g>
  {#if p<.42}<g transform="translate({151+10*load+36*ease(p,.31,.42)} {49+11*load-4*ease(p,.31,.42)}) rotate({-40*load}) scale(.72)" opacity={1-ease(p,.31,.42)}>{@render spoon()}</g>{/if}
  {#if blend<1}<g transform="translate({151+10*load+35*Math.sin(phase)*blend} {46+11*load+36*drop}) scale({.60*(1-blend)} {.6*(1-blend)})">{@render paste()}</g>{/if}
  {@render stirSpoon(stir,phase)}
{/snippet}
{#snippet returnBeef()}
  {@const tip=ease(p,.06,.2)}
  {@const lift=ease(p,.39,.5)}
  {@const pour=part(p,.47,.76)}
  {@const drain=ease(pour,.22,.76)}
  {@const stir=part(p,.73,.99)}
  {@const wave=Math.sin(stir*4*Math.PI)}
  {@render casserole(.58)}<g transform="translate(160 93)">{@render oil(.4)}<ellipse rx="88" ry="19" fill="#aa542f" stroke="none"/><ellipse rx={84*drain} ry={18*drain} fill="#875035" stroke="none"/></g>
  {#if lift<1}<g transform="translate({102-81*lift} {41-30*lift}) rotate({24*tip}) scale(.83 .68)" opacity={1-lift}>{@render sieve()}</g>{/if}
  {#each stew as s,i (s)}
    {@const j=meat.indexOf(s)}
    {@const fall=s.k==='beef'?ease(p,.11+j*.036,.23+j*.036):1}
    <g transform="translate({mix(102+.41*s.x,160+s.x+4*wave,fall)} {mix(40+.39*s.y+.15*s.x*tip,93+s.y+2*wave,fall*fall)}) rotate({s.a+7*wave})">{@render morsel(s.k,i,1,.20*drain)}</g>
  {/each}
  {#if p>.45 && p<.81}
    {@const tilted=ease(pour,0,.24)-ease(pour,.78,1)}
    <g opacity={ease(p,.45,.49)-ease(p,.76,.81)}>
      {@render stream(169,50,157,94,'#97603c',4,ease(pour,.20,.30)-ease(pour,.73,.81))}
      <g transform="translate(169 50) rotate({-42*tilted}) scale(.72 .6) translate(68 0)">{@render bowl()}<ellipse rx={58*(1-drain)} ry={12*(1-drain)} fill="#915535" stroke="none"/></g>
    </g>
  {/if}
  {@render stirSpoon(stir,4*Math.PI*stir)}
{/snippet}

{#if step===2}{@render melt()}{:else if step===3}{@render seasonBeef()}{:else if step===4}{@render brownBatches()}{:else if step===5}{@render drainBeef()}{:else if step===8}{@render aromatics()}{:else if step===9}{@render pasteStep()}{:else if step===10}{@render returnBeef()}{/if}
