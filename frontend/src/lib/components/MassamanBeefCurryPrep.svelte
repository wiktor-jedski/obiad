<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import Deseed from './ChilliPrawnLinguinePrep.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { peeledOnion } from './OnionPrep.svelte';
  import { nut } from './NasiLemakFood.svelte';
  import { roastingPan } from './BakedChickenDrumsticksWithPotatoesFood.svelte';
  import { chilli } from './TofuStirFryFood.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { bite } from './MassamanBeefCurryFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const nuts=sites(31);
  const nutCols=[80,112,144,176,208,240];
  const nutRows=[97,121,145];
  const sides=[-1,1];
  const angles=[-92,-55,-32,-12,9,30,54,92].map(a=>a*Math.PI/180);
  const onionEdges=angles.map(a=>[180*Math.sin(a),37-180*Math.cos(a)]);
  const chilliEdges=[-64,-43,-35,-27,-19,-11,-3,5,13,21,29,37,48];
</script>

{#snippet roast()}
  {@const load=part(p,.012,.31)}
  {@const set=ease(p,.31,.40)}
  {@const insert=ease(p,.40,.49)}
  {@const close=ease(p,.49,.58)}
  {@const brown=ease(p,.58,.77)}
  {@const open=ease(p,.77,.84)}
  {@const pull=ease(p,.84,.93)}
  {@const leave=ease(p,.92,.99)}
  {@const depth=insert-pull}
  {@const cy=117+35*(set-leave)-40*depth}
  {#snippet tray()}
    <g transform="translate(160 {cy}) scale({1-.27*(set-leave)-.13*depth} {1-.30*(set-leave)-.28*depth}) translate(-160 -117)">
      {@render roastingPan(0)}
      {#if load<1}<g transform={tipPose(Math.min(load,.81),145,59,46,67)} opacity={1-ease(load,.81,1)}>{@render plate()}</g>{/if}
      {#each nuts as n (n.i)}
        <g transform="{feedPose(load,145,59,46,n.x,n.y,n.i/30,159+102*n.x,117+25*n.y)} rotate({n.angle+29*load}) scale({.73+.27*load})">{@render nut(brown)}</g>
      {/each}
    </g>
  {/snippet}
  {#if set>leave}<g opacity={set-leave}><KitchenOven heat={1} setting="200°C" timing="5 min" door={1-close+open}>
    {#if insert===1 && pull===0}{@render tray()}{/if}
  </KitchenOven></g>{/if}
  {#if insert<1 || pull>0}{@render tray()}{/if}
  {#if pull>0}<g transform="translate(159 {cy-18})">{@render steam(p,.48*pull)}</g>{/if}
{/snippet}

{#snippet roughChop()}
  {@const t=nutCols.length*part(p,.13,.935)}
  {@const col=Math.min(nutCols.length-1,Math.floor(t))}
  {@const f=t-col}
  {@const down=part(f,.08,.68)-ease(f,.72,.90)}
  {@render board()}
  <defs>
    <g id="{id}-kernel">{@render nut(1)}</g>
    {#each sides as sign (sign)}<clipPath id="{id}-chip{sign}"><path d={sign<0?'M-12 -10 H-1.6 L1.6 10 H-12Z':'M-1.6 -10 H12 V10 H1.6Z'}/></clipPath>{/each}
  </defs>
  {#each nutCols as x,c (x)}{#each nutRows as y,r (y)}
    {@const at=.08+.6*(y+5-80)/75}
    {@const split=ease(t-c,at,at+.19)}
    <g transform="translate({x} {y}) scale({1.3+(c+r)%3*.12})">
      {#each sides as sign (sign)}
        <g transform="translate({sign*3.1*split} {sign*split*(1+(r+c)%2)}) rotate({sign*(10+(c%2)*12)*split})" clip-path="url(#{id}-chip{sign})">
          <g transform="rotate({(c*13+r*11)%47-23})"><use href="#{id}-kernel"/></g>
          {#if split>0}<path d="M-.55 -3 L.5 3" fill="none" stroke="#ffdfa0" stroke-width="1.7" opacity={split}/>{/if}
        </g>
      {/each}
    </g>
  {/each}{/each}
  {#if p<.13}<g transform="translate(148 86)">{@render steam(p,.42*(1-ease(p,0,.115)))}</g>{/if}
  {#if p>.09 && p<.99}<g opacity={ease(p,.09,.13)-ease(p,.935,.99)}><ChefKnife transform="translate({mix(nutCols[col],nutCols[Math.min(col+1,nutCols.length-1)],ease(f,.90,1))} {80+75*down}) rotate(-104) scale(.56) translate(48 22)"/></g>{/if}
{/snippet}

{#snippet wedges()}
  {@const open=ease(p,.135,.245)}
  {@const cuts=angles.length-2}
  {@const time=cuts*2*part(p,.25,.95)}
  {@render board()}
  <defs>
    <g id="{id}-bulb" transform="translate(-148 -115)">{@render peeledOnion()}</g>
    {#each onionEdges.slice(1) as right,j (right)}<clipPath id="{id}-sector{j}"><path d="M0 37 L{onionEdges[j][0]} {onionEdges[j][1]} L{right[0]} {right[1]}Z"/></clipPath>{/each}
  </defs>
  {#each sides as sign,h (sign)}
    {@const t=time-h*cuts}
    <g transform="translate({160+sign*50*open} 115)">
      <clipPath id="{id}-half{h}"><rect x={h?-49*open:-49} y="-50" width={49*(1+open)} height="99"/></clipPath>
      <g clip-path={open<1?`url(#${id}-half${h})`:undefined}>
          {#each onionEdges.slice(1) as right,j (right)}
            {@const split=ease(t,Math.min(j,cuts-1)+.57,Math.min(j,cuts-1)+.93)}
            {@const mid=(angles[j]+angles[j+1])/2}
            {@const cx=32*Math.sin(mid)}
            {@const cy=37-38*Math.cos(mid)}
            <g transform="translate({((j-3)*13-cx)*split} {((-11+(j%2)*23)-cy)*split})">
              {#if split<1}<g clip-path="url(#{id}-sector{j})" opacity={1-split}>
                <use href="#{id}-bulb"/>
                <path d="M-30 4 Q-23 -12 -.5 -26 Q18 -15 26 1 M-31 13 Q-28 25 -11 27 Q14 32 28 15 M-18 4 Q-9 -5 0 -12 Q13 -.5 15 9 Q14 18 2 23 Q-15 17 -18 4Z M-6 8 Q0 -2 6 8 Q6 13 0 16Z" stroke="#c5af85" stroke-width="1.45" fill="none" opacity={open}/>
              </g>{/if}
              {#if split>0}<g transform="translate({cx} {cy}) rotate({-47+j%3*9}) scale(1.38)" opacity={split}>{@render bite('onion',0,j)}</g>{/if}
            </g>
          {/each}
      </g>
    </g>
  {/each}
  {#if p<.25}
    {@const down=ease(p,.015,.135)-ease(p,.15,.23)}
    <g opacity={1-ease(p,.19,.25)}><ChefKnife transform="translate(160 {75+75*down}) rotate(-104) scale(.51) translate(48 22)"/></g>
  {:else if p<.985}
    {@const k=Math.min(2*cuts-1,Math.floor(time))}
    {@const f=time-k}
    {@const ang=angles[k%cuts+1]}
    {@const d=(52+26*Math.cos(ang)**3)*(1-ease(f,.07,.57))}
    <g opacity={ease(f,0,.06)-ease(f,.69,.97)}><ChefKnife transform="translate({(k<cuts?110:210)+d*Math.sin(ang)} {152-d*Math.cos(ang)-23*ease(f,.65,.95)}) rotate({-104+ang*180/Math.PI}) scale(.48) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet slicedChilli()}
  {@const cuts=chilliEdges.length-2}
  {@const t=cuts*part(p,.415,.94)}
  {@const k=Math.min(cuts-1,Math.floor(t))}
  {@const f=t-k}
  {@render board()}
  <defs>
    <g id="{id}-pod">{@render chilli(true)}</g>
    {#each sides as s (s)}<clipPath id="{id}-pepperHalf{s}"><path d="M-67 -14L-62 -14L-42 -8 Q-17 1 4 3 Q26 7 56 -7 V{s*44} H-67Z"/></clipPath>{/each}
    {#each chilliEdges.slice(1) as right,i (right)}<clipPath id="{id}-slice{i}"><rect x={chilliEdges[i]} y="-35" width={right-chilliEdges[i]} height="70"/></clipPath>{/each}
  </defs>
  {#each [0,1,2,3,4,5,6] as i (i)}<ellipse cx={79+i%3*5} cy={110+i%4*3} rx="3.1" ry="2.2" fill="#ffedbd" stroke="#996d42" stroke-width="1"/>{/each}
  {#each sides as s,h (s)}
    {#each chilliEdges.slice(1) as right,i (right)}
      {@const cut=Math.min(i,cuts-1)+(h?.62:.35)}
      {@const sep=ease(t,cut,cut+.22)}
      {@const discard=i===0?ease(t,.75,1.8):0}
      {@const face=i>0?ease(t,cut+.04,cut+.33):0}
      {@const mid=(chilliEdges[i]+right)/2}
      {@const axis=mid<4?-8+(mid+42)*.24:3-(mid-5)**2*.005}
      <g transform="translate({161+(i===cuts?5:-(cuts-i)*3.3)*sep-8*discard} {120+s*10+4*s*sep+(s<0?8:-9)*discard})">
        {#if face<1}<g clip-path="url(#{id}-slice{i})" opacity={1-face}><use href="#{id}-pod" clip-path="url(#{id}-pepperHalf{s})"/></g>{/if}
        {#if face>0}<g transform="translate({mid} {axis+s*2}) rotate({s*(10+i%3*7)}) scale({i===cuts?.7:1.04})" opacity={face}>{@render bite('chilli',0,i)}</g>{/if}
      </g>
    {/each}
  {/each}
  {#if p<.985}
    {@const down=part(f,.05,.68)-ease(f,.71,.88)}
    {@const x=mix(chilliEdges[k+1],chilliEdges[Math.min(k+2,cuts)],ease(f,.88,1))}
    <g opacity={ease(p,.40,.415)-ease(p,.94,.985)}><ChefKnife transform="translate({161+x} {86+52*down}) rotate(-104) scale(.58) translate(48 22)"/></g>
  {/if}
{/snippet}

{#if step===2}{@render roast()}
{:else if step===3}{@render roughChop()}
{:else if step===6}{@render wedges()}
{:else if step===16}
  <g display={p<.40?undefined:'none'}><Deseed step={5} progress={part(p,0,.40)}/></g>
  {#if p>=.40}{@render slicedChilli()}{/if}
{/if}
