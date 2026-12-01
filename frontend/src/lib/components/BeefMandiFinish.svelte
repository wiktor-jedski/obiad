<svelte:options namespace="svg" />
<script lang="ts">
  import { pot } from './OssobucoFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { grains, longGrain } from './CurryRiceWithChickenFood.svelte';
  import { bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { meats, beef, cookedMeat, rice, cover } from './BeefMandiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const portions=[6,8];
  const tuft=grains.slice(0,32);
</script>

{#snippet patio()}
  <path d="M0 0 H320 V150 H0Z" fill="#c7dedb" stroke="none"/>
  <circle cx="267" cy="30" r="14" fill="#f7dea0" stroke="none"/>
  <path d="M0 78 Q36 45 67 67 Q107 86 154 62 Q206 36 246 68 Q284 87 320 60 V148 H0Z" fill="#a3b6a0" stroke="none"/>
  <path d="M0 107 Q33 69 83 92 Q119 112 173 87 Q223 61 259 87 Q287 99 320 89 V150 H0Z" fill="#788f74" stroke="none"/>
  <path d="M0 128 L320 120 V200 H0Z" fill="#b58e66" stroke="none"/>
  <path d="M0 148 L320 141 M0 180 L320 174 M221 185 l39 -1 m-234 -29 34 -1" stroke="#9b7656" stroke-width="1.4" fill="none"/>
  <path d="M0 30 Q18 28 37 10 M13 27 Q14 16 22 9 M28 18 l15 -2" fill="none" stroke="#7c8261" stroke-width="3"/>
  {#each [[10,27,-16],[18,16,-32],[25,21,30],[37,12,-26],[42,16,24]] as l (l)}<path d="M0 0 q0 -7 11 -9 q-.5 7 -11 9Z" transform="translate({l[0]} {l[1]}) rotate({l[2]})" fill="#7b986e" stroke="none"/>{/each}
{/snippet}
{#snippet foil()}
  <path d="M-20 -1 L-14 11 L-5 14 L7 14 L16 10 L21 -2Z" fill="#a0aba9" stroke="#576565" stroke-width="1.4"/>
  <path d="M-20 -1 L-15 -5 L-7 -4 L-3 -7 L5 -5 L9 -7 L15 -4 L20 -3 L21 0 L14 4 L1 5 L-9 4Z" fill="#e4e6d9" stroke="#707f80" stroke-width="1.2"/>
  <path d="M-15 -1 q14 -6 31 0 q-13 7 -31 0Z" fill="#839291" stroke="#c6d4cd" stroke-width="1.1"/>
  <path d="m-15 2 4 7 3 -6 3 10 m5 -8 3 7 3 -8 4 4 4 -7" fill="none" stroke="#e7e9dd" stroke-width="1.3"/>
{/snippet}
{#snippet coal(hot:number)}
  <path d="M-10 -.8 L-7 -7 L-.7 -10 L6 -8 L10 -4 L10 1 L6 5 L-1 6 L-8 4Z" fill="#3b3e39" stroke="#39362f" stroke-width="1.2"/>
  <path d="M-8 -2 l3 -4 5 -2 6 1 -3 3 -5 -1 -4 4Z" fill="#66675d" stroke="none"/>
  <path d="m-6 2 2 -3 4 -.6 1 -3 m0 4 4 .5 3 -2 m-2 5 -4 1.5" stroke="#ef8d45" stroke-width="1.25" opacity={hot} fill="none"/>
  <path d="m-6 -4 2 -1 m3 -2 2 -.5 m4 1 2 1" stroke="#c3bbab" stroke-width="1.2" fill="none"/>
{/snippet}
{#snippet smoke(x:number,y:number,n:number)}
  <g transform="translate({x} {y})" stroke="#e8e4d7" stroke-width="2.3" fill="none" opacity={n}>
    {#each [-5,1,6] as dx,i (dx)}<path d="M{dx} -4 q{-8+3*Math.sin(p*15+i)} -7 1 -15 t-1 -14 q-6 -6 -2 -12" opacity={.88-.15*i}/>{/each}
  </g>
{/snippet}
{#snippet outdoorPot()}
  <g transform="translate(127 114) scale(.8) translate(-160 -93)">{@render pot('#aa8a52')}{@render rice(1)}{@render cookedMeat()}</g>
{/snippet}
{#snippet smokeStage()}
  {@const setting=step===19}
  {@const oiling=step===20}
  {@const opening=setting?ease(p,.005,.16):oiling?1:ease(p,.02,.22)}
  {@const closed=oiling?ease(p,.37,.52):1-opening}
  {@const lower=setting?ease(p,.12,.32):1}
  {@const depart=step===21?ease(p,.37,.77):0}
  {@const fx=setting?mix(190,127,lower):mix(127,262,depart)}
  {@const fy=setting?mix(66,109,lower):mix(109,143,depart)-43*Math.sin(Math.PI*depart)}
  {@const carry=setting?ease(p,.54,.85):1}
  {@const cx=setting?mix(262,127,carry):fx}
  {@const cy=setting?mix(142,106,carry)-48*Math.sin(Math.PI*carry):fy-3}
  {@const cool=step===21?ease(p,.79,.99):0}
  {@const tip=ease(p,.06,.24)}
  {@render patio()}{@render outdoorPot()}
  <g transform="translate(262 148) scale(.53 .51)">{@render plate()}</g>
  {#if !oiling || closed<1}<g transform="translate({fx} {fy}) scale(.83)">{@render foil()}</g><g transform="translate({cx} {cy}) scale(.92)">{@render coal(1-cool)}</g>{/if}
  {#if setting}
    {@const reach=ease(p,.34,.54)}
    {@const letGo=ease(p,.84,.93)}
    {@const x=reach<1?mix(fx,262,reach):cx+28*letGo}
    {@const y=reach<1?mix(fy,142,reach)-36*Math.sin(Math.PI*reach):cy-43*letGo}
    <g transform="translate({x} {y-2}) scale(.86)" opacity={1-ease(p,.90,.98)}>{@render tongs(.85*(1-reach)+.81*Math.sin(Math.PI*reach)+letGo)}</g>
  {:else if oiling}
    <g opacity={1-ease(p,.31,.40)} transform="translate({130+50*ease(p,.31,.40)} {67-31*ease(p,.31,.40)}) rotate({-36*tip}) scale(.73)">
      {@render spoon()}<ellipse rx={10*(1-ease(p,.17,.32))} ry={4*(1-ease(p,.17,.32))} transform="rotate(-20)" fill="#e5c365" stroke="none"/>
    </g>
    {#each [0,1,2] as i (i)}
      {@const fall=part(p,.12+i*.055,.23+i*.055)}
      {#if fall>0 && fall<1}<path d="M0 -3 q-3.5 4 0 5.3 q3 0 0 -5.3Z" transform="translate(126 {70+32*fall*fall})" fill="#e7bf53" stroke="#b08d39" stroke-width=".65"/>{/if}
    {/each}
    {@render smoke(128,101,(ease(p,.23,.36)-ease(p,.42,.52)))}
  {:else}
    {@const grasp=ease(p,.20,.37)}
    {@const free=ease(p,.78,.93)}
    {#if p>.17}<g transform="translate({fx+21*(1-grasp)+17*free} {fy-2-29*(1-grasp)-33*free}) scale(.95)" opacity={ease(p,.17,.24)-ease(p,.85,.98)}>{@render tongs(.87+.60*(1-grasp)+.55*free)}</g>{/if}
    {@render smoke(cx,cy-7,.42*opening*(1-cool))}
  {/if}
  <g transform="translate(127 114) scale(.8) translate(-160 -93)">{@render cover(closed,-1)}</g>
  {#if oiling && closed>.8}<g opacity={ease(p,.49,.59)}><rect x="22" y="67" width="48" height="18" rx="6" fill="#455947" stroke="none"/>{@render timer('5 min',ease(p,.52,.96))}</g>{/if}
{/snippet}

{#snippet serving()}
  {@const strokes=3*part(p,.015,.39)}
  {@const n=Math.min(2,Math.floor(strokes))}
  {@const f=strokes-n}
  {@const tineX=88+16*n+26*ease(f,.22,.73)}
  {@const rise=ease(f,.44,.67)-ease(f,.68,.86)}
  {@const tineY=100+8*ease(f,.08,.23)-23*rise-14*(1-ease(f,0,.1))-17*ease(f,.85,1)}
  {@const frame=ease(p,.385,.50)}
  {@const hero=ease(p,.86,.99)}
  {@const px=mix(160,77,frame)}
  {@const py=mix(93,92,frame)}
  {@const size=1-.46*frame}
  {@const plateX=225-64*hero}
  {@const plateY=140-13*hero}
  {@const servingSize=1+.28*hero}
  {@const clock=2*part(p,.51,.86)}
  {@const pass=Math.min(1,Math.floor(clock))}
  {@const phase=clock-pass}
  {@const selected=portions[pass]}
  {@const travel=ease(phase,.16,.66)}
  {@const reset=ease(phase,.75,.98)}
  {@const next=portions[Math.min(1,pass+1)]}
  {@const targetX=plateX+(-17+pass*32)*servingSize}
  {@const targetY=plateY-3-pass*3}
  {@const sx=mix(mix(px+(meats[selected][0]-160)*size,targetX,travel),px+(meats[next][0]-160)*size,reset)}
  {@const sy=mix(mix(py+(meats[selected][1]-93)*size,targetY,travel)-31*Math.sin(Math.PI*travel),py+(meats[next][1]-93)*size,reset)-22*Math.sin(Math.PI*reset)}
  <g opacity={1-hero} transform="translate({px} {py}) scale({size}) translate(-160 -93)">
    {@render pot('#ac8c55')}{@render rice(1,.34*part(strokes,0,3))}
    {#each meats as m,i (m)}
      {#if !portions.includes(i) || clock<=portions.indexOf(i)+.16}
        <g transform="translate({m[0]} {m[1]-3}) rotate({(i%3-1)*7}) scale(.85 .68)">{@render beef(i,1,1)}</g>
      {/if}
    {/each}
    {#if p<.41}
      {#each tuft.slice(0,12) as s (s.i)}
        <g transform="translate({tineX+s.x*10} {106+s.y*3-22*rise}) rotate({s.angle+13*rise})" opacity={rise}>{@render longGrain(s.i,1,.47)}</g>
      {/each}
      <g transform="translate({tineX} {tineY}) rotate({-16-16*rise})" opacity={1-ease(p,.38,.41)}>{@render fork()}</g>
    {/if}
    <g opacity=".55">{@render steam(170,69,p)}</g>
  </g>
  <g opacity={frame}>
    <g transform="translate({plateX} {plateY}) scale({1.19*servingSize} {1.28*servingSize})">{@render plate()}</g>
    <g transform="translate({plateX+53*servingSize} {plateY-33*servingSize}) scale({.37*servingSize} {.42*servingSize})">{@render bowl()}<ellipse rx="63" ry="13.4" fill="#a44731" stroke="#893b2d" stroke-width="1.2"/><path d="M-45 0 q13 -7 26 -6 m13 11 q20 2 38 -4" stroke="#d77b4a" fill="none" stroke-width="3.3"/><path d="m-12 -4 9 -3 -4 6 7 -2 -8 6Z" fill="#80944d" stroke="none"/></g>
  </g>
  {#if p>.49 && p<.88}<g transform="translate({sx} {sy+6-22*(1-ease(p,.49,.532))}) scale(.80) rotate({10*ease(phase,.64,.77)})" opacity={ease(p,.49,.515)-ease(p,.84,.88)}>{@render slotted()}</g>{/if}
  {#each portions as which,k (which)}
    {@const t=part(clock-k)}
    {@const go=ease(t,.16,.66)}
    {@const spread=ease(t,.63,.77)}
    {@const x=mix(px+(meats[which][0]-160)*size,plateX+(-17+k*32)*servingSize,go)}
    {@const y=mix(py+(meats[which][1]-93)*size,plateY-3-k*3,go)-31*Math.sin(Math.PI*go)}
    {#if t>.16}
      <g transform="translate({x} {y}) scale({(1+.28*hero)*(.68+.32*go)})">
        <path d="M-29 1 Q-26 -5 -18 -6 Q-9 -11 -4 -9 Q8 -13 14 -8 Q24 -9 28 -3 Q35 1 27 5 Q15 10 5 8 Q-9 11 -19 7 Q-31 6 -29 1Z" transform="scale({.53+.47*spread} {.6+.4*spread})" fill="#e5c37d" stroke="#c4a265" stroke-width="1.1"/>
        {#each tuft as s (s.i)}<g transform="translate({(12+14*spread)*s.x*1.6} {(3.5+3.1*spread)*s.y*1.6-1}) rotate({s.angle}) scale(.77)">{@render longGrain(s.i,1,.47)}</g>{/each}
        <g transform="translate({k?-4:1} -6) rotate({k?8:-10}) scale({.70+.14*spread} {.68+.09*spread})">{@render beef(which,1,1)}</g>
      </g>
    {/if}
  {/each}
  {#if hero>0}<g opacity={hero*.62}>{@render steam(plateX-5,plateY-18,p)}</g>{/if}
{/snippet}
{#if step>=19 && step<=21}{@render smokeStage()}{:else if step===22}{@render serving()}{/if}
