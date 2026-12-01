<svelte:options namespace="svg" />
<script lang="ts">
  import Leftovers from './BreadOmeletteLeftovers.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { pot } from './OssobucoFood.svelte';
  import { clock, herbs } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { riceMound, stir } from './LambBiryaniFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { tongs, shaker } from './KatsuCoating.svelte';
  import { wedge } from './ChickenBasquaiseFood.svelte';
  import { part, ease, mix, spoon } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { spices, spice, riceLid, bits, morsel, portion, parsley } from './SmokedHaddockKedgereeFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const starts=[[-.62,.08],[.60,-.03],[0,0],[-.47,-.6],[.26,.55],[.62,-.54]];
  const rimWedges=[[-68,-7,-37],[-60,12,-14],[55,-13,15],[66,8,36]];
  const scoop='M-47 -4Q-43 -17 -19 -20Q4 -29 34 -20Q60 -18 69 -8Q76 5 58 13Q39 20 17 20Q-11 24 -34 13Q-48 9 -47 -4Z';
</script>

{#snippet base(heat:number)}{@render burner(160,179,heat)}{@render pot('#c6a45e')}{/snippet}
{#snippet cover(amount:number)}
  {#if amount>0}<g opacity={ease(amount,0,.24)}>{@render riceLid(amount)}</g>{/if}
{/snippet}
{#snippet uncover()}
  {@const lift=ease(p,.02,.22)}
  {@const t=6*part(p,.235,.98)}
  {@const k=Math.min(5,Math.floor(t))}
  {@const f=t-k}
  {@const grab=ease(f,.23,.64)}
  {@const back=ease(f,.70,1)}
  {@const dishX=63-112*(1-lift)}
  {@const ox=160+spices[k][0]}
  {@const oy=93+spices[k][1]}
  {@const sx=dishX+26*starts[k][0]}
  {@const sy=47+9*starts[k][1]}
  {@render base(.24)}<g transform="translate(160 93)">{@render riceMound(81,25,1,1)}</g>
  <g transform="translate({dishX} 48) scale(.60 .64)">{@render plate()}</g>
  {#each spices as v,i (v)}
    {@const move=ease(t-i,.23,.64)}
    <g transform="translate({mix(160+v[0],dishX+26*starts[i][0],move)} {mix(93+v[1],47+9*starts[i][1],move)-16*Math.sin(Math.PI*move)}) rotate({v[2]+move*(i%2?7:-9)}) scale({1-.23*move})">{@render spice(i)}</g>
  {/each}
  <g transform="translate(158 70)">{@render steam(p,.74*lift)}</g>
  {@render cover(1-lift)}
  {#if p>=.22 && p<.986}
    {@const nx=160+spices[Math.min(5,k+1)][0]}
    {@const ny=93+spices[Math.min(5,k+1)][1]}
    <g transform="translate({mix(mix(ox,sx,grab),nx,back)} {mix(mix(oy,sy,grab)-16*Math.sin(Math.PI*grab),ny-12,back)-12*(1-ease(f,0,.20))-12*Math.sin(Math.PI*back)}) scale(.68)" opacity={ease(p,.22,.24)-ease(p,.964,.986)}>{@render tongs(1-ease(f,.08,.23)+ease(f,.63,.74))}</g>
  {/if}
{/snippet}
{#snippet fold()}
  {@const fish=part(p,0,.30)}
  {@const egg=part(p,.27,.54)}
  {@const t=2*part(p,.52,.97)}
  {@const n=Math.min(1,Math.floor(t))}
  {@const f=t-n}
  {@const down=ease(f,.065,.30)-ease(f,.57,.84)}
  {@const stroke=ease(f,.28,.74)}
  {@const fx=mix(n?123:216,n?216:123,stroke)}
  {@const fy=94+7*down-19*(1-ease(f,0,.28))-19*ease(f,.69,1)}
  {@render base(.23)}
  <g transform="translate(160 93)">{@render riceMound(81,25,1,1,Math.sin(Math.PI*stroke))}</g>
  {#if fish<1}<g transform={tipPose(fish,152,52,43,67)}>{@render plate()}</g>{/if}
  {#if p>=.27 && egg<1}<g transform={tipPose(egg,143,52,37,67)}>{@render plate()}</g>{/if}
  {#each bits as b (b.i)}
    {@const isEgg=b.i%3===1}
    {@const x=160+74*b.x}
    {@const near=1-part(Math.abs(fx-x),0,44)}
    {@const wave=near*Math.sin(Math.PI*stroke)}
    {#if !isEgg || p>=.27}<g transform={feedPose(isEgg?egg:fish,isEgg?143:152,52,isEgg?37:43,b.x,b.y,b.i/27,x+(n?1:-1)*8*wave,90+18*b.y-8*wave)}><g transform="rotate({b.angle+18*wave}) scale(.83)">{@render morsel(b.i)}</g></g>{/if}
  {/each}
  {#if p>.51 && p<.99}<g transform="translate({fx} {fy}) rotate({(n?-22:22)*Math.sin(Math.PI*stroke)})" opacity={ease(p,.51,.55)-ease(p,.96,.99)}>{@render fork()}</g>{/if}
{/snippet}
{#snippet warm()}
  {@const seat=ease(p,.04,.40)}
  {@render base(.25)}<g transform="translate(160 93)">{@render portion(0)}</g>
  {@render cover(seat)}
  <g transform="translate(246 87) scale(.57)">{@render steam(p,.61*ease(p,.38,.9))}</g>
  <g opacity={ease(p,.38,.55)}>{@render clock(263,43,'2–3 min',part(p,.43,.98))}</g>
{/snippet}
{#snippet seasoning(t:number,pepper:boolean)}
  {@const x=pepper?187:143}
  {#if t>0 && t<1}<g opacity={ease(t,0,.12)-ease(t,.83,1)}>{@render shaker(x,pepper,t)}</g>{/if}
  {#each parsley as s (s.i)}
    {@const at=.12+s.i*.022}
    {@const fall=part(t,at,at+.22)}
    {#if fall>0}<ellipse cx={mix(x+5*Math.sin(at*7*Math.PI),x+27*s.x,fall)} cy={mix(63,92+8*s.y,fall*fall)} rx=".97" ry=".78" fill={pepper?'#554438':'#fff7e2'} stroke="none"/>{/if}
  {/each}
{/snippet}
{#snippet herbRice()}
  {@const lift=ease(p,0,.18)}
  {@const add=part(p,.14,.44)}
  {@const turn=part(p,.36,.72)}
  {@const angle=ease(turn,.09,.9)*Math.PI*2}
  {@render base(.24)}<g transform="translate(160 93)">{@render portion(0,Math.sin(angle))}</g>
  {@render cover(1-lift)}
  {#if p>=.14 && add<1}<g transform={tipPose(add,147,55,33,67)}>{@render plate()}
    {#each parsley as s (s.i)}{#if s.i>=19}<g transform="translate({24*s.x-12} {6*s.y}) scale(.9)">{@render herbs(s.i)}</g>{/if}{/each}
  </g>{/if}
  {#if p>=.14}{#each parsley as s (s.i)}{#if s.i<19}
    {@const x=160+70*(s.y*Math.cos(angle)-s.x*Math.sin(angle))}
    {@const y=89+17*(s.x*Math.cos(angle)+s.y*Math.sin(angle))}
    <g transform={feedPose(add,147,55,33,s.x,s.y,s.i/18,x,y)}><g transform="scale(.68)">{@render herbs(s.i)}</g></g>
  {/if}{/each}{/if}
  {@render stir(turn,1,51)}
  {@render seasoning(part(p,.67,.835),false)}{@render seasoning(part(p,.816,.99),true)}
{/snippet}
{#snippet serve()}
  {@const scatter=part(p,0,.32)}
  {@const set=ease(p,.30,.48)}
  {@const reach=ease(p,.46,.54)}
  {@const move=ease(p,.55,.77)}
  {@const retract=ease(p,.77,.87)}
  {@const front=ease(p,.79,.97)}
  {@const px=160-76*set-180*front}
  {@const py=93+19*set}
  {@const ps=1-.37*set}
  {@const dx=mix(411,232,set)-71*front}
  {@const dy=126-4*front}
  {@const dishScale=.91+.60*front}
  {@const x=mix(px,dx-8*dishScale,move)}
  {@const y=mix(py,dy-1,move)-44*Math.sin(Math.PI*move)}
  {@const size=mix(ps,dishScale*.82,move)}
  <defs>
    <g id="{id}-full">{@render portion(.71)}
      {#each parsley as s (s.i)}{#if s.i>=19}
        {@const drop=ease(scatter,.23+(s.i-19)*.055,.43+(s.i-19)*.055)}
        {#if drop===1}<g transform="translate({70*s.y} {17*s.x-4}) scale(.68)">{@render herbs(s.i)}</g>{/if}
      {/if}{/each}
    </g>
    <clipPath id="{id}-scoop"><path d={scoop}/></clipPath>
    <mask id="{id}-rest" x="-105" y="-42" width="210" height="84" maskUnits="userSpaceOnUse"><rect x="-105" y="-42" width="210" height="84" fill="white" stroke="none"/><path d={scoop} fill="black" stroke="none"/></mask>
  </defs>
  <g transform="translate({px} {py}) scale({ps})"><g transform="translate(-160 -93)">{@render base(0)}</g><use href="#{id}-full" mask="url(#{id}-rest)"/></g>
  <g transform="translate({dx} {dy}) scale({dishScale})"><g transform="scale(1.38 1.50)">{@render plate()}</g>
    {#each rimWedges as v (v)}<g transform="translate({v[0]} {v[1]}) rotate({v[2]}) scale(.82)">{@render wedge()}</g>{/each}
  </g>
  {#if reach>0 && retract<1}<g opacity={reach*(1-retract)} transform="translate({x+8+32*(1-reach)+35*retract} {y+4-27*(1-reach)-28*retract}) scale({1.26*size})">{@render slotted()}</g>{/if}
  <g transform="translate({x} {y}) scale({size})"><use href="#{id}-full" clip-path="url(#{id}-scoop)"/></g>
  {#if scatter<1}<g transform="translate({154+19*ease(scatter,.78,1)} {54-13*ease(scatter,.78,1)}) rotate({-38*ease(scatter,.05,.30)}) scale(.78)" opacity={1-ease(scatter,.8,1)}>{@render spoon()}</g>
    {#each parsley as s (s.i)}{#if s.i>=19}
      {@const fall=ease(scatter,.23+(s.i-19)*.055,.43+(s.i-19)*.055)}
      {#if fall<1}<g transform="translate({mix(154+4*s.x,px+70*s.y,fall)} {mix(51+s.y,py+17*s.x-4,fall*fall)}) scale(.68)">{@render herbs(s.i)}</g>{/if}
    {/if}{/each}
  {/if}
{/snippet}

{#if step===17}{@render uncover()}{:else if step===18}{@render fold()}{:else if step===19}{@render warm()}
{:else if step===21}{@render herbRice()}{:else if step===23}{@render serve()}
{:else if step===24}
  <clipPath id="{id}-limit"><path d="M0 0H320V200H0V101H138V81H0Z"/></clipPath>
  <g clip-path="url(#{id}-limit)"><Leftovers step={6} progress={p}>
    {#snippet leftovers()}<g transform="scale(.55 .60)">{@render portion(1)}</g>{/snippet}
  </Leftovers></g>
{/if}
