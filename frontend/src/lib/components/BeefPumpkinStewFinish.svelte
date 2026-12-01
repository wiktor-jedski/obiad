<svelte:options namespace="svg" />

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { spoonPour } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { part, ease, mix, spoon, bowl } from './ZucchiniKitchen.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { timer } from './PadThai.svelte';
  import { plate } from './PierogiFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { soup, roots, vegetable, sprigs, sprig, herbs, meats, beef, bubbling, vapour, finishedColor } from './BeefPumpkinStewFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const vegetablePlate=sites(roots.length);
  const groups=[[6,2,11],[3,1,9]];
  const bowlSpots=[[-26,-1],[-6,-4],[-14,5],[19,-2],[36,1],[9,5]];
</script>

{#snippet season()}
  {@const sauce=part(p,.01,.23)}
  {@const salt=part(p,.21,.42)}
  {@const pepper=part(p,.40,.60)}
  {@const mixT=ease(p,.58,.94)}
  {@const theta=part(p,.58,.94)*4*Math.PI}
  <g transform="translate(160 93)">{@render soup(.8,mixT,0,Math.sin(theta))}{@render vapour(p,.36)}</g>
  {#if sauce>0 && mixT<1}
    {@const puddle=ease(sauce,.3,.76)}
    <g transform="translate({139+15*mixT*Math.sin(theta)} 94) scale({puddle*(1+1.6*mixT)} {puddle*(1-.65*mixT)})" opacity={1-mixT}>
      <path d="M-17 1 Q-15 -4 -6 -3 Q-3 -7 6 -4 Q15 -5 19 -.5 Q17 3 6 3 Q-7 6 -17 1Z" fill="#603d2c" stroke="#75472d" stroke-width="1" />
    </g>
  {/if}
  {#if p<.24}{@render spoonPour(sauce,139,94,'#593823',false)}{/if}
  {#if p>.21 && mixT<1}<g opacity={1-mixT} transform="translate({mixT*15*Math.sin(theta)} {2*mixT*Math.cos(theta)})">{@render powder(salt,164,93,'#fff2d5')}</g>{/if}
  {#if p>.40 && mixT<1}<g opacity={1-mixT} transform="translate({mixT*24*Math.sin(theta)} {3*mixT*Math.cos(theta)})">{@render powder(pepper,187,94,'#514234',true)}</g>{/if}
  {#if p>.55 && p<.99}
    {@const down=ease(p,.55,.61)-ease(p,.94,.99)}
    <g opacity={down}><WoodenSpoon x={160+48*Math.sin(theta)} y={94+10*Math.cos(theta)-32*(1-down)} angle={36+13*Math.sin(theta)} /></g>
  {/if}
{/snippet}

{#snippet boilOrSimmer()}
  {@const boil=step===10}
  {@const change=ease(p,boil?.13:.05,boil?.81:.26)}
  {@const cook=boil?0:ease(p,.22,.93)}
  {@const heat=boil?.8:.8-.49*change}
  {@const strength=boil?.12+.88*change:1-.73*change}
  {@const pass1=part(p,.28,.49)}
  {@const pass2=part(p,.66,.85)}
  {@const turn=(pass1+pass2)*Math.PI*2}
  <g transform="translate(160 93)">
    {@render soup(heat,1,cook,boil?strength*.6*Math.sin(p*32):Math.sin(turn))}
    {@render bubbling(p,strength)}{@render vapour(p,.37+strength*.55)}
  </g>
  {#if !boil}
    {@const down=ease(p,.23,.29)-ease(p,.49,.55)+ease(p,.61,.67)-ease(p,.85,.92)}
    {#if down>0}<g opacity={down}><WoodenSpoon x={160+49*Math.sin(turn)} y={95+9*Math.cos(turn)-28*(1-down)} angle={29+14*Math.sin(turn)} /></g>{/if}
    <g transform="translate(5 4) scale(.9)">{@render timer('3 h',cook)}</g>
  {/if}
{/snippet}

{#snippet addVegetables()}
  {@const add=part(p,.045,.65)}
  {@const addHerbs=part(p,.65,.97)}
  <g transform="translate(160 93)">{@render soup(.31,1,1)}{@render bubbling(p,.27)}</g>
  <g transform="translate(5 4) scale(.85)" opacity={1-ease(p,.03,.19)}>{@render timer('3 h',1)}</g>
  {#if add<1}<g transform={tipPose(add,161,53,52,67)}>{@render plate()}</g>{/if}
  {#each roots as s,i (s)}
    {@const start=vegetablePlate[i]}
    <g transform={feedPose(add,161,53,52,start.x,start.y,i/(roots.length-1),160+s[0],93+s[1])}>{@render vegetable(i,0)}</g>
  {/each}
  {#if p>=.65}
    {#if addHerbs<1}<g transform={tipPose(addHerbs,165,57,38,67)} opacity={ease(addHerbs,0,.07)}>{@render plate()}</g>{/if}
    {#each sprigs as s,i (s)}
      <g transform={feedPose(addHerbs,165,57,38,.44-.33*i,-.75+i*.44,i/3,160+s[0],93+s[1])} opacity={ease(addHerbs,0,.07)}><g transform="rotate({mix(3,s[2],ease(addHerbs,.24+i*.12,.43+i*.12))})">{@render sprig(0)}</g></g>
    {/each}
  {/if}
  <g transform="translate(160 93)">{@render vapour(p,.48)}</g>
{/snippet}

{#snippet cookVegetables()}
  {@const heat=ease(p,.06,.26)}
  {@const soft=ease(p,.24,.82)}
  {@const inspect=ease(p,.72,.82)}
  {@const lift=ease(p,.82,.87)-ease(p,.90,.96)}
  {@const test=roots[3]}
  <g transform="translate(160 93)">
    {@render soup(.31+.24*heat,1,1)}
    {#each roots as s,i (s)}<g transform="translate({s[0]} {s[1]-(i===3?19*lift:0)})">
      {#if soft<1}<g opacity={1-soft}>{@render vegetable(i,0)}</g>{/if}
      {#if soft>0}<g opacity={soft}>{@render vegetable(i,1)}</g>{/if}
    </g>{/each}
    {@render herbs(soft)}{@render bubbling(p,.27+.22*heat)}{@render vapour(p,.5+.18*heat)}
    {#if p>.68 && p<.99}<g transform="translate({test[0]+1} {test[1]-30+30*inspect-19*lift-22*ease(p,.96,.99)}) scale(.79)" opacity={ease(p,.68,.72)-ease(p,.96,.99)}>{@render fork()}</g>{/if}
  </g>
  <g transform="translate(4 4) scale(.88)">{@render timer('30 min',soft)}</g>
{/snippet}

{#snippet keepRoots(served=0)}
  {#each roots as s,i (s)}
    {#if !(served>=1 && (i===2 || i===11)) && !(served>=2 && (i===1 || i===9))}
      <g transform="translate({s[0]} {s[1]})">{@render vegetable(i,1)}</g>
    {/if}
  {/each}
{/snippet}

{#snippet removeThyme()}
  {@const frame=ease(p,.02,.17)}
  {@const potX=mix(160,113,frame)}
  {@const size=1-.26*frame}
  {@const potY=93+14*frame}
  {@const px=249}
  {@const clock=4*part(p,.17,.95)}
  {@const n=Math.min(3,Math.floor(clock))}
  {@const f=clock-n}
  <g transform="translate({potX} {potY}) scale({size})">{@render soup(.25,1,1)}{@render keepRoots()}{@render bubbling(p,.23)}{@render vapour(p,.5)}</g>
  <g transform="translate({px} 138) scale(.82 .8)" opacity={frame}>{@render plate()}</g>
  {#each sprigs as s,i (s)}
    {@const age=clock-i}
    {@const lift=ease(age,.23,.43)}
    {@const carry=ease(age,.38,.77)}
    {@const set=ease(age,.72,.86)}
    {@const homeX=potX+s[0]*size}
    {@const homeY=potY+s[1]*size}
    <g transform="translate({mix(homeX,px-6+(i%2)*15,carry)} {mix(homeY,132+Math.floor(i/2)*8,carry)-26*lift*(1-set)}) rotate({mix(s[2],i*8-17,carry)}) scale({mix(size,.85,carry)})">{@render sprig(1)}</g>
  {/each}
  {#if clock>0 && p<.97}
    {@const here=sprigs[n]}
    {@const next=sprigs[Math.min(n+1,3)]}
    {@const pick=ease(f,.03,.21)}
    {@const carry=ease(f,.38,.77)}
    {@const set=ease(f,.72,.86)}
    {@const back=ease(f,.87,1)}
    {@const x=mix(mix(potX+here[0]*size,px-6+(n%2)*15,carry),potX+next[0]*size,back)}
    {@const y=mix(mix(potY+here[1]*size,132+Math.floor(n/2)*8,carry)-26*ease(f,.23,.43)*(1-set),potY+next[1]*size-22,back)}
    <g transform="translate({x} {y-20*(1-pick)-16*Math.sin(back*Math.PI)}) scale(.72)" opacity={ease(p,.17,.2)-ease(p,.938,.968)}>{@render tongs(1-pick+set)}</g>
  {/if}
{/snippet}

{#snippet tasteAndServe()}
  {@const taste=ease(p,.025,.13)}
  {@const lift=ease(p,.13,.245)}
  {@const salt=part(p,.245,.415)}
  {@const frame=ease(p,.415,.56)}
  {@const final=ease(p,.917,.995)}
  {@const potX=mix(160,84,frame)-209*final}
  {@const potY=93+15*frame}
  {@const size=1-.46*frame}
  {@const bx=383-157*frame-66*final}
  {@const by=132-19*final}
  {@const bowlSize=.98+.32*final}
  {@const time=2*part(p,.54,.91)}
  {@const n=Math.min(1,Math.floor(time))}
  {@const f=time-n}
  {@const dip=ease(f,.015,.19)}
  {@const pickup=ease(f,.16,.28)}
  {@const carry=ease(f,.28,.63)}
  {@const tip=ease(f,.63,.87)}
  {@const reset=ease(f,.88,1)}
  {@const served=n+Number(f>=.16)}
  {@const sel=groups[n]}
  {@const pickupX=potX+meats[sel[0]][0]*size}
  {@const pickupY=potY+meats[sel[0]][1]*size}
  {@const x=mix(pickupX,bx+(n?11:-12),carry)}
  {@const y=mix(pickupY-22*(1-dip),by-29,carry)-29*Math.sin(carry*Math.PI)}
  {@const filled=(n+tip)/2}
  <g transform="translate({potX} {potY}) scale({size})">
    {@render soup(.25*(1-frame),1,1,0,served)}{@render keepRoots(served)}{@render vapour(p,.60)}
    {#if p<.25}<g transform="translate({-21+48*lift} {-27+27*taste-110*lift}) rotate({20-10*lift}) scale(.91)">
      {@render spoon()}<ellipse rx={10.8*taste} ry={4.5*taste} transform="rotate(-20)" fill={finishedColor} stroke="none" />
    </g>{/if}
    {#if p>.245 && p<.47}<g opacity={1-ease(p,.394,.47)} transform="translate(-160 -93)">{@render seasoning(salt,'salt',168,94,32)}</g>{/if}
  </g>
  {#if frame>0}<g transform="translate({bx} {by}) scale({bowlSize})">
    {@render bowl()}
    {#if filled>0}
      <ellipse cx={-12*(1-filled)} rx={63*Math.sqrt(filled)} ry={13.7*Math.sqrt(filled)} fill={finishedColor} stroke="none" />
      <path d="M-52 .8 q4 3 10 3 m58 -12 9 1.5 m6 14 q8 -.7 12 -3" fill="none" stroke="#df995c" stroke-width="1.7" opacity={filled} />
    {/if}
  </g>{/if}
  {#if p>.53 && time<2}
    {@const angle=49*tip}
    <g opacity={ease(p,.53,.555)*(1-reset)}>
      {@render stream(x+11*Math.cos(angle*Math.PI/180),y+11*Math.sin(angle*Math.PI/180),bx+(n?11:-12),by,finishedColor,6.6,Math.sin(tip*Math.PI))}
      <g transform="translate({x} {y-11*reset}) rotate({angle}) translate(11 1)"><KitchenLadle full={pickup*(1-tip)} liquid={finishedColor} /></g>
    </g>
  {/if}
  {#each groups as g,j (g)}
    {@const age=time-j}
    {#if age>=.16}
      {#each g as source,k (source)}
        {@const src=k===0?meats[source]:roots[source]}
        {@const dest=bowlSpots[j*3+k]}
        {@const off=k===0?-3:k===1?4:0}
        {@const load=ease(age,.16,.28)}
        {@const drop=ease(age,.66+k*.024,.84+k*.024)}
        {@const ex=mix(mix(potX+size*src[0],x+off,load),bx+dest[0]*bowlSize,drop)}
        {@const ey=mix(mix(potY+size*src[1],y+(k-1)*1.6,load),by+dest[1]*bowlSize,drop*drop)}
        <g transform="translate({ex} {ey}) scale({mix(size,bowlSize,drop)})">
          {#if k===0}<g transform="scale(.78 .54)">{@render beef(1,0,.57)}</g>{:else}{@render vegetable(source,1)}{/if}
        </g>
      {/each}
    {/if}
  {/each}
  {#if filled>0}<g transform="translate({bx} {by-3}) scale({bowlSize})">{@render vapour(p,.66*filled)}</g>{/if}
{/snippet}

{#if step===9}{@render season()}
{:else if step===10 || step===11}{@render boilOrSimmer()}
{:else if step===15}{@render addVegetables()}
{:else if step===16}{@render cookVegetables()}
{:else if step===17}{@render removeThyme()}
{:else if step===18}{@render tasteAndServe()}{/if}
