<svelte:options namespace="svg" />
<script lang="ts">
  import BalloonWhisk from './BalloonWhisk.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { timer } from './PadThai.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { portion, chopped, speck, vegetables, cuts, bits, mixingBowl, film, dust, milk } from './BrownStewChickenFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const spoons=[0,0,1,2,2];
</script>

{#snippet chickenBowl(season:number)}
  {@render mixingBowl(season,season>0)}
  {#if season>0}{@render vegetables(60,12,false,0,.7)}{/if}
  {#each cuts as c,i (c)}<g transform="translate({c.x} {c.y}) rotate({c.a}) scale(.82)">{@render portion(id,i,0,season)}</g>{/each}
{/snippet}

{#snippet lime()}
  {@const squeezes=3*part(p,.035,.34)}
  {@const n=Math.min(2,Math.floor(squeezes))}
  {@const f=squeezes-n}
  {@const press=ease(f,.06,.33)-ease(f,.63,.88)}
  {@const x=106+45*(n+(n<2?ease(f,.77,1):0))}
  {@const rub=6*part(p,.36,.68)}
  {@const tilt=ease(p,.71,.83)-ease(p,.925,.99)}
  {@const discard=ease(p,.814,.925)}
  {@const bx=150-20*tilt}
  {@const by=117-20*tilt}
  {@const angle=27*tilt*Math.PI/180}
  {@const lipX=bx+71*1.23*Math.cos(angle)}
  {@const lipY=by+71*1.23*Math.sin(angle)}
  {@const tray=ease(p,.66,.76)}
  {@const guard=ease(p,.69,.735)-ease(p,.956,.995)}
  {@const juice=ease(squeezes,.25,2.52)*(1-discard)}
  {#if tray>0}<g transform="translate({222+110*(1-tray)+45*ease(p,.935,.995)} 163) scale(.43)">{@render mixingBowl(discard*.24)}</g>{/if}
  <g transform="translate({bx} {by}) rotate({27*tilt}) scale(1.23)">
    {@render bowl()}
    {#if juice>0}<ellipse cx={30*tilt} cy="1" rx={(62-31*tilt)*Math.sqrt(juice)} ry={(13-5*tilt)*Math.sqrt(juice)} fill="#dddfa1" stroke="none"/>{/if}
    {#each cuts as c,i (c)}
      {@const rubbed=ease(rub-i,.15,.73)}
      <g transform="translate({c.x*(1-.07*tilt)+2*tilt} {c.y}) rotate({c.a}) scale(.82)">
        {@render portion(id,i)}
        <path d="M-15 -1 q5 -6 13 -4 m-9 7 4 -1" stroke="#fff0c1" stroke-width="2.3" fill="none" opacity={.88*rubbed}/>
      </g>
    {/each}
    {#if guard>0}<g transform="translate(57 {3-17*(1-guard)}) rotate(-30) scale(.7)" opacity={guard}>{@render slotted()}</g>{/if}
  </g>
  {#if p<.36}
    <g transform="translate({x} {49-23*ease(p,.33,.36)}) rotate(164) scale({.94-.24*press} {.94+.08*press})" opacity={1-ease(p,.338,.36)}>{@render limeHalf()}</g>
    {#each [0,1,2,3,4] as j (j)}
      {@const drop=part(f,.17+j*.064,.44+j*.064)}
      {#if drop>0 && drop<1}<path d="M{x-3+j*1.7+(j%2?7:-7)*drop} {57+49*drop*drop}q-2.5 4 0 5.3q3 -.4 0 -5.3Z" fill="#d5dc8c" stroke="#869950" stroke-width=".7"/>{/if}
    {/each}
  {/if}
  {#if p>.35 && p<.70}
    {@const k=Math.min(5,Math.floor(rub))}
    {@const f=rub-k}
    {@const next=cuts[Math.min(5,k+1)]}
    {@const walk=ease(f,.78,1)}
    {@const swipe=Math.sin(part(f,.07,.78)*2*Math.PI)}
    <g transform="translate({bx+1.23*mix(cuts[k].x+12*swipe,next.x,walk)} {by+1.23*mix(cuts[k].y,next.y,walk)-4-10*Math.sin(walk*Math.PI)-20*(1-ease(p,.35,.365))-30*ease(p,.675,.70)}) rotate({20+14*swipe}) scale(.68)" opacity={ease(p,.35,.365)-ease(p,.68,.70)}>{@render brushHead()}</g>
  {/if}
  {#if p>.81 && p<.935}
    {@const head=part(p,.81,.834)}
    {@const tail=part(p,.912,.935)}
    <path d="M{lipX} {lipY} Q{lipX+7} {lipY+6} 222 163" fill="none" stroke="#d7d99a" stroke-width="3.8" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>
  {/if}
{/snippet}

{#snippet seasonings()}
  {@const tip=ease(p,.025,.115)-ease(p,.24,.31)}
  {@const load=part(p,.106,.258)}
  {@const measures=5*part(p,.28,.66)}
  {@const soy=(ease(measures,3.35,3.72)+ease(measures,4.35,4.72))/2}
  {@const toss=part(p,.69,.955)*3}
  {@const bounce=Math.sin(Math.PI*(toss%1))**2}
  {@const rotation=Math.sin(toss*2*Math.PI)}
  <g transform="translate({160+3*rotation} {120-4*bounce}) rotate({3.4*rotation}) scale(1.30)">
    {@render mixingBowl(soy*.92,true)}
    {#each cuts as c,i (c)}
      {@const lift=Math.max(0,Math.sin((toss-i*.045)*Math.PI*2))*bounce}
      <g transform="translate({c.x+6*rotation} {c.y-13*lift}) rotate({c.a+16*lift*(i%2?1:-1)}) scale(.82)">{@render portion(id,i,0,soy*(.48+.52*ease(toss,0,2.2)))}</g>
    {/each}
    {#each bits as b (b.i)}
      {#if b.k!==5}
        {@const drop=ease(load,b.i%7*.046,.62+b.i%7*.046)}
        {#if drop>0}<g transform="translate({mix(-31+b.u*4,57*b.u,drop)+5*rotation} {mix(-42,10*b.v,drop*drop)-10*bounce*(.5+.5*b.v)}) rotate({b.a+65*drop+15*rotation}) scale(.80)">{@render chopped(b.k,b.i)}</g>{/if}
      {/if}
    {/each}
    {#each bits.slice(0,21) as b (b.i)}
      {@const k=b.i%3}
      {@const d=ease(measures-k,.38+b.i%4*.04,.72+b.i%4*.04)}
      {#if d>0}<g transform="translate({mix(-24+k*22+b.u*5,53*b.u,ease(toss,0,1.7))} {mix(-43,6*b.v,d*d)-6*bounce}) rotate({b.a})" opacity={d}>{@render speck(b.i,k===2)}</g>{/if}
    {/each}
  </g>
  {#if p<.32}
    <g transform="translate({120-56*ease(p,.25,.32)} {64-31*ease(p,.25,.32)}) rotate({49*tip}) scale(.55) translate(-71 0)" opacity={1-ease(p,.265,.32)}>{@render mixingBowl()}
      {#each bits as b (b.i)}{#if b.k!==5 && load<b.i%7*.046+.03}<g transform="translate({56*b.u} {10*b.v}) rotate({b.a})">{@render chopped(b.k,b.i)}</g>{/if}{/each}
    </g>
  {/if}
  {#if p>.28 && p<.66}
    {@const k=Math.min(4,Math.floor(measures))}
    {@const f=measures-k}
    {@const kind=spoons[k]}
    {@const at=kind===2?154+(k-3)*20:129+k*28}
    {@const lower=ease(f,0,.27)-ease(f,.73,1)}
    {@const tip=ease(f,.26,.56)-ease(f,.75,.95)}
    <g transform="translate({at+18*(1-lower)} {64-18*(1-lower)}) rotate({54*tip}) scale({kind===2?.76:.59})" opacity={ease(f,0,.14)-ease(f,.83,1)}>
      {@render spoon()}
      <g transform="scale({1-ease(f,.31,.59)})">
        {#if kind===2}<ellipse rx="12" ry="5.1" transform="rotate(-20)" fill="#513529" stroke="none"/>
        {:else}{#each bits.slice(0,16) as b (b.i)}<g transform="translate({10*b.u} {4*b.v-1}) rotate({b.a})">{@render speck(b.i,kind===1)}</g>{/each}{/if}
      </g>
    </g>
    {#if kind===2 && f>.33 && f<.77}<path d="M{at-4} 68 Q{at-8} 81 {at-8} 116" fill="none" stroke="#684332" stroke-width={3*(ease(f,.33,.43)-ease(f,.64,.77))}/>{/if}
  {/if}
  {#if p>.67 && p<.98}<g transform="translate({166+36*rotation} {119-17*bounce-25*(1-ease(p,.67,.70))-26*ease(p,.95,.98)}) rotate({11+15*rotation}) scale(.83)" opacity={ease(p,.67,.70)-ease(p,.95,.98)}>{@render tongs(.15+.45*(1-bounce))}</g>{/if}
{/snippet}

{#snippet refrigerate()}
  {@const cover=ease(p,.025,.22)}
  {@const stow=ease(p,.24,.57)}
  {@const close=ease(p,.59,.78)}
  <clipPath id="{id}-cabinet"><rect x="149" width="128" height="196"/></clipPath>
  <g clip-path="url(#{id}-cabinet)">{@render fridge()}</g>
  <g transform="translate({mix(77,216,stow)} {mix(120,122,stow)-20*Math.sin(stow*Math.PI)}) scale({mix(.98,.31,stow)})">
    {@render chickenBowl(1)}
    <g transform="translate(0 {-39*(1-cover)})" opacity={.44+.56*cover}>{@render film()}</g>
  </g>
  {@const edge=mix(310,158,close)}
  {@const depth=12*(1-close)}
  <path d="M276 60 L{edge} {60+depth} V{173+depth} L276 173Z" fill={edge>276?'#dbe6db':'#c3d2c8'} stroke="#788f8d"/>
  {#if edge>276}{#each [103,139] as y (y)}<path d="M277 {y} l{edge-278} {depth} v7 l{278-edge} {-depth}Z" fill="#bbcebd" stroke="#94a99f" stroke-width="1"/>{/each}
  {:else}<path d="M{edge+.08*(276-edge)} {77+depth} l{(276-edge)*.26} {-depth*.26}" stroke="#748c89" stroke-width="4.2"/>{/if}
  <g transform="translate(24 9)" opacity={ease(p,.70,.79)}>{@render timer('≥ 1 h',part(p,.74,.98))}</g>
{/snippet}

{#snippet reserve()}
  {@const t=6*part(p,.02,.96)}
  <g transform="translate(84 112) scale(.98)">{@render mixingBowl(1,true)}{@render vegetables(61,12,false,0,.8)}</g>
  <g transform="translate(235 131) scale(.84 1)">{@render plate()}</g>
  {#each cuts as c,i (c)}
    {@const f=part(t-i)}
    {@const lift=ease(f,.10,.29)}
    {@const carry=ease(f,.57,.88)}
    {@const shake=(ease(f,.28,.34)-ease(f,.52,.57))*Math.sin(38*f)}
    {@const x=mix(84+c.x*.98,235+c.x*.94,carry)+5*shake}
    {@const y=mix(112+c.y*.98-36*lift,131+c.y*.94,carry)-17*Math.sin(carry*Math.PI)}
    <g transform="translate({x} {y}) rotate({c.a+7*shake}) scale(.76)">{@render portion(id,i,0,1)}</g>
    {#if f>0 && f<1}<g transform="translate({x} {y-2-17*(1-ease(f,0,.10))-16*ease(f,.89,1)}) scale(.66)" opacity={ease(f,0,.07)-ease(f,.92,1)}>{@render tongs(1-ease(f,.03,.10)+ease(f,.88,.95))}</g>{/if}
    {#each [0,1,2] as j (j)}
      {@const loose=part(f,.30+j*.058,.47+j*.058)}
      {#if lift>0 && loose<1 && carry===0}<g transform="translate({x-5+j*4+loose*(j-1)*4} {mix(y+2,112+c.y*.9,loose*loose)}) scale(.57)">{@render chopped((i+j)%5,j)}</g>{/if}
    {/each}
  {/each}
{/snippet}

{#snippet slurry()}
  {@const t=2*part(p,.04,.45)}
  {@const beat=part(p,.47,.94)}
  {@const a=beat*7*Math.PI}
  <g transform="translate(61 152) rotate(-17) scale(.78)">
    <path d="M-27 0 Q-27 18 -13 26 Q3 36 17 24 Q26 16 28 1Z" fill="#865838" stroke="#5d402c"/>
    <path d="M-22 8 l4 7 m1 -5 5 10 m5 -8 3 11 m5 -13 1 11 m8 -15 -3 9" stroke="#b58a54" fill="none" stroke-width="1.7"/>
    <ellipse rx="28" ry="12" fill="#f7edce" stroke="#735234" stroke-width="2.2"/><ellipse cy="1" rx="19" ry="6.8" fill="#d8cbb1" stroke="#eee3c5"/>
  </g>
  <g transform="translate(169 119) scale(1.19)">
    {@render bowl()}<ellipse rx="63" ry="13" fill={milk} stroke="#ded5bc" stroke-width="1"/>
    {#each [0,1] as i (i)}
      {@const drop=ease(t-i,.32,.72)}
      {#if drop>0 && beat<1}<g transform="translate({-16+i*26+9*beat*Math.sin(a+i)} {mix(-39,1-i*3,drop*drop)}) scale({1-.85*beat} {1-beat})" opacity={1-beat}>{@render dust()}</g>{/if}
    {/each}
    {#if beat>0}<g fill="none" stroke="#d8ceb3" stroke-width="1.4" opacity={.35+.45*Math.sin(a)**2}><path d="M-46 2 q13 7 32 4 m37 -12 q11 -.5 19 2"/><ellipse cx={24*Math.sin(a)} cy={4*Math.cos(a)} rx={6+3*Math.sin(a)} ry="1.8"/></g>{/if}
  </g>
  {#if p<.46}
    {@const k=Math.min(1,Math.floor(t))}
    {@const f=t-k}
    <g transform="translate({150+30*k} {72-18*(1-ease(f,0,.20))-20*ease(f,.73,1)}) rotate({49*ease(f,.27,.54)}) scale(.83)" opacity={1-ease(f,.81,1)}>{@render spoon()}<g transform="scale({1-ease(f,.30,.48)})">{@render dust()}</g></g>
  {/if}
  {#if p>.444 && p<.99}<g transform="translate({169+28*Math.sin(a)} {118+4*Math.cos(a)-27*(1-ease(p,.444,.49))-28*ease(p,.94,.99)}) rotate({25+16*Math.sin(a)}) scale(.92)" opacity={ease(p,.444,.48)-ease(p,.96,.99)}><BalloonWhisk/></g>{/if}
{/snippet}

{#if step===3}{@render lime()}{:else if step===4}{@render seasonings()}{:else if step===5}{@render refrigerate()}{:else if step===7}{@render reserve()}{:else if step===12}{@render slurry()}{/if}
