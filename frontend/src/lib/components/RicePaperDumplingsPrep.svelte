<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import Skillet from './Skillet.svelte';
  import Processor from './FlamicheDough.svelte';
  import PeelGinger from './KidneyBeanCurryPrep.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { shred as gingerShred } from './SweetAndSourChickenFood.svelte';
  import { shreds as carrotShred } from './CurryRiceWithChickenFood.svelte';
  import Garlic from './FalafelPitaPrep.svelte';
  import { board, bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { half, coreWedge, cabbageNotch } from './JamaicanSteamedCabbageFood.svelte';
  import { cap } from './BigosFood.svelte';
  import { peeledGinger } from './KidneyBeanCurryFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { timer } from './PadThai.svelte';
  import { sesame } from './SesameCucumberSaladFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { cabbage, pile } from './RicePaperDumplingsFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const leafX=[0,24,46,72], leafY=[-48,-13,15,46];
  const capX=[-64,-55,-46,-37,-28,-19,-10,-1,8,17,26,35,44,53,64], capY=[-29,-19,-10,-1,8,17,28];
  const stems=[-15,-7,1,9,17], cuts=[84,98,112,126,140,154,168,182,196,210,226];
  const crumbs=sites(63), coarse=sites(16), seeds=sites(34);
  // Completed strokes plus the fractional release immediately after blade contact.
  function released(t:number,index:number,count:number) {
    const n=Math.floor(t);
    return Math.max(0,Math.min(count-index,n-index))+(n>=index && n<count?ease(t-n,.62,.92):0);
  }
</script>

{#snippet chop(isCap:boolean,t:number)}
  {@const xs=isCap?capX:leafX}
  {@const ys=isCap?capY:leafY}
  {@const h=ys.length-2}
  {@const v=xs.length-2}
  {@const cuts=(h+v)*part(t,.025,.94)}
  {@const current=Math.min(h+v-1,Math.floor(cuts))}
  {@const f=cuts-current}
  {@const hor=current<h}
  {@const first=hor?xs[0]:ys[0]-(isCap?17:13)}
  {@const last=hor?xs[xs.length-1]:ys[ys.length-1]}
  {@const travel=mix(first-3,last+1,ease(f,.04,.62)-ease(f,.72,1))}
  {@const fix=hor?ys[current+1]:xs[current-h+1]}
  {#each ys.slice(1) as y,r (y)}
    {@const dy=-(isCap?3.5:5)*released(cuts,r,h)}
    {#each xs.slice(1) as x,c (x)}
      {@const dx=-(isCap?2.45:9)*released(cuts-h,c,v)}
      {@const loose=isCap?ease(cuts-h,Math.min(c,v-1)+.62,Math.min(c,v-1)+.96):0}
      {@const cx=(xs[c]+x)/2}
      {@const cy=(ys[r]+y)/2}
      <clipPath id="{id}-cell-{r}-{c}"><rect x={xs[c]} y={ys[r]} width={x-xs[c]} height={y-ys[r]}/></clipPath>
      <g transform="translate({dx+loose*((r*17+c*31)%13-6)*1.5} {dy+loose*(-.58*cy+((r*11+c*7)%17-8)*1.5)}) rotate({loose*((r*53+c*37)%140-70)} {cx} {cy})"><use href="#{id}-source" clip-path="url(#{id}-cell-{r}-{c})"/></g>
    {/each}
  {/each}
  {#if t>0 && t<.99}<g opacity={ease(t,0,.025)-ease(t,.94,.99)}><ChefKnife transform="translate({hor?travel:fix} {hor?fix:travel}) rotate({hor?-10:-104}) scale(.52) translate(48 22)"/></g>{/if}
{/snippet}

{#if step===1}
  {@const split=ease(p,.08,.23)}
  {@const remove=ease(p,.23,.36)}
  {@render board()}
  <defs>
    <clipPath id="{id}-quarter"><rect x="0" y="-50" width="73" height="99"/></clipPath>
    <clipPath id="{id}-core"><path d={coreWedge}/></clipPath><clipPath id="{id}-notch"><path d={cabbageNotch}/></clipPath>
    <g id="{id}-face" clip-path="url(#{id}-quarter)">{@render half()}</g>
    <g id="{id}-source" clip-path="url(#{id}-notch)"><use href="#{id}-face"/></g>
  </defs>
  <g transform="translate(128 125) scale(1.04 .83)">
    <g transform="translate({-68*remove} {15*remove}) rotate({-35*remove} 0 29)"><use href="#{id}-face" clip-path="url(#{id}-core)"/></g>
    {@render chop(false,part(p,.36,.97))}
    {#if p<.35}<g opacity={1-ease(p,.24,.35)}><ChefKnife transform="translate({-3+24*split} {-13+57*split}) rotate(-111) scale(.7) translate(48 22)"/></g>{/if}
  </g>
{:else if step===2}
  {@const close=ease(p,.19,.33)-ease(p,.86,.98)}
  {@const cycles=3*part(p,.34,.86)}
  {@const f=cycles%1}
  {@const spin=Math.sin(ease(f,.04,.77)*Math.PI*4)}
  {@const fine=(Math.floor(cycles)+ease(f,.04,.77))/3}
  <defs><clipPath id="{id}-jug"><rect x="90" y="72" width="155" height="106"/></clipPath><clipPath id="{id}-lid"><path d="M-59 -43q0 -3 5 -3h32l4 -19h-1v-4h31v4h-2l3 19h41q5 0 5 5v2q0 4 -5 4H-54q-6 0 -6 -5Z"/></clipPath></defs>
  <g transform="translate({spin} 0)" clip-path="url(#{id}-jug)"><Processor step={1} progress={0}/></g>
  <g transform="translate({161+spin} 127)">
    {#each coarse as s (s.i)}
      {@const drop=ease(p,.01+s.i*.004,.13+s.i*.004)}
      {@const chopAt=part(fine,(s.i%3)/3,(s.i%3+1)/3)}
      {#if chopAt<1}<g transform="translate({s.x*38+6*spin} {mix(-50+s.y*14,4+s.y*8,drop)-Math.abs(spin)*3}) rotate({s.angle+spin*24}) scale({1-.8*chopAt})" opacity={1-chopAt}>{@render cabbage(s.i,true)}</g>{/if}
    {/each}
    {#each crumbs as s (s.i)}<g transform="translate({s.x*44+spin*3} {5+s.y*10-5*(1-s.x*s.x)}) rotate({s.angle+spin*18})" opacity={part(fine,(s.i%3)/3,(s.i%3+1)/3)}>{@render cabbage(s.i)}</g>{/each}
  </g>
  <circle cx={196+spin} cy="160" r="5.8" fill="#ebb557" stroke="none" opacity={Math.abs(spin)}/>
  {#if close>0}<g transform="translate({161+spin+65*(1-close)} {122-46*(1-close)}) rotate({15*(1-close)})" opacity={Math.min(1,close*4)} clip-path="url(#{id}-lid)"><g transform="translate(-161 -122)"><Processor step={2} progress={1}/></g></g>{/if}
{:else if step===3}
  {@const salt=part(p,.05,.255)}
  {@const toss=part(p,.28,.59)}
  {@const rest=ease(p,.60,.94)}
  {@const wave=Math.sin(toss*4*Math.PI)}
  <g transform="translate(160 118) scale(1.32 1.06)">{@render bowl()}
    {#if rest>0}<ellipse cy="1" rx={60*rest} ry={12*rest} fill="#b2ca9c" stroke="#d9e7bc" stroke-width="1.3"/>{/if}
    {#each crumbs as s (s.i)}<g transform="translate({(56-7*rest)*s.x+4*wave*s.y} {-4+s.y*(9-rest*2)-8*(1-s.x*s.x)*(1-rest*.65)-Math.max(0,wave*s.x)*16}) rotate({s.angle+wave*s.x*43})">{@render cabbage(s.i)}</g>{/each}
  </g>
  {#if p<.29}
    {@const tip=ease(salt,.07,.45)}
    <g opacity={1-ease(p,.245,.29)} transform="translate(153 64) rotate({-47*tip}) scale(.88)">{@render spoon()}{#if salt<.6}<ellipse cy="-4" rx={10*(1-part(salt,.3,.6))} ry="3.5" fill="#fff8e6" stroke="none"/>{/if}</g>
    {#each pile as s (s.i)}{@const d=part(salt,.31+s.i*.006,.66+s.i*.006)}{#if d>0 && d<1}<circle cx={149+s.x*(4+24*d)} cy={66+43*d*d} r="1" fill="#fff7de" stroke="none"/>{/if}{/each}
  {/if}
  {#if p>.26 && p<.62}<g opacity={ease(p,.26,.31)-ease(p,.57,.62)}><WoodenSpoon x={162+43*wave} y={109-12*Math.sin(toss*2*Math.PI)**2} angle={31+wave*13}/></g>{/if}
  {#if p>.59}<g opacity={ease(p,.59,.65)}>{@render timer('15 min',rest)}</g>{/if}
{:else if step===4}<PeelGinger step={1} progress={p}/>
{:else if step===5}
  {@const root=p<.465}
  {@const strokes=root?4:6}
  {@const time=strokes*(root?part(p,.025,.42):part(p,.52,.9))}
  {@const k=Math.min(strokes-1,Math.floor(time))}
  {@const f=time-k}
  {@const down=ease(f,.07,.63)-ease(f,.70,.99)}
  {@const used=(k+ease(f,.07,.63))/strokes}
  {@const move=ease(p,.42,.52)}
  {@const exit=ease(p,.9,.98)}
  {@const shift=-54+70*move}
  {@render board()}
  <g transform="translate({shift} {-12*Math.sin(move*Math.PI)-16*exit})" opacity={1-exit}><BoxGrater/></g>
  {#if used<1}
    {@const end=root?37:142}
    {@const edge=mix(root?-35:0,end,used)}
    <g transform="translate({shift+178-19*down} {67+52*down}) rotate(-14) scale({root?.65:.79}) translate({-edge} 0)" opacity={root?1:move}>
      <clipPath id="{id}-grating"><rect x={edge} y="-31" width={end-edge} height="62"/></clipPath>
      <g clip-path="url(#{id}-grating)">{#if root}{@render peeledGinger()}{:else}{@render carrot()}{/if}</g>
    </g>
  {/if}
  {#each [true,false] as ginger (ginger)}
    {@const n=ginger?4:6}
    {@const elapsed=n*(ginger?part(p,.025,.42):part(p,.52,.9))}
    {@const x=ginger?100:178}
    {#each pile as s (s.i)}
      {@const onset=s.i%n+.10+Math.floor(s.i/n)*.033}
      {@const fall=part(elapsed,onset,onset+.48)}
      {#if fall>0}<g transform="translate({x+mix(s.x*11,s.x*(ginger?28:40),fall)} {139+fall*fall*(13+s.y*8)}) rotate({s.angle})">{#if ginger}{@render gingerShred()}{:else}{@render carrotShred(s.i)}{/if}</g>{/if}
    {/each}
  {/each}
{:else if step===6}
  {@render board()}
  <defs><g id="{id}-source">{#each [-38,3,44] as x,i (x)}<g transform="translate({x} {i%2?-4:3}) rotate({i%2?7:-9}) scale(.9 .94)">{@render cap()}<path d="M-17 -5q6 3 12 1m5 1 4 -1m3 -.6 5 -1" fill="none" stroke="#dfc198" stroke-width="1.35"/></g>{/each}</g></defs>
  <g transform="translate(164 127) scale(1.12 1.06)">{@render chop(true,p)}</g>
{:else if step===7}<Garlic step={4} progress={p}/>
{:else if step===8}
  {@const t=cuts.length*part(p,.02,.66)}
  {@const k=Math.min(cuts.length-1,Math.floor(t))}
  {@const f=t-k}
  {@const tip=86+55*(ease(f,.03,.58)-ease(f,.65,.88))}
  {@const divide=ease(p,.68,.96)}
  {@render board()}
  <defs><linearGradient id="{id}-stalk"><stop stop-color="#447b4d"/><stop offset=".52" stop-color="#85b277"/><stop offset=".83" stop-color="#d6dda9"/><stop offset="1" stop-color="#ffefd0"/></linearGradient></defs>
  {#each stems as dy (dy)}
    {@const done=k+Number(f>=.58 || tip>=119+dy)}
    {#if done<cuts.length}<clipPath id="{id}-remaining-{dy}"><rect x={done?cuts[done-1]:61} y="80" width="180" height="76"/></clipPath><path clip-path="url(#{id}-remaining-{dy})" d="M69 {115+dy}q59 -4 118 0 22 -2 32 -1 9 2 6 6 -4 4 -21 1 -18 -3 -59 -2l-76 1Z" fill="url(#{id}-stalk)" stroke="#72915f" stroke-width="1.05"/>{/if}
  {/each}
  {#each [0,1] as b (b)}<g transform="translate({b?222:96} {158+8*(1-divide)}) scale(.83 .52)" opacity={divide}>{@render plate()}</g>{/each}
  {#each cuts as cut,i (cut)}{#each stems as dy,j (dy)}{#if i<k || (i===k && (f>=.58 || tip>=119+dy))}
    {@const release=ease(t,i+.58,i+.88)}
    <g transform="translate({mix(cut-3-7*release,(j<3?96:222)+(i-5)*7.5,divide)} {mix(116+dy+(i%2)*2*release,156+(j<3?j-1:j-3.5)*5.5+(i%2)*1.3,divide)}) rotate({i*11+j*16})"><ellipse rx="4.25" ry="2.6" fill={i<6?'#8eb16d':'#d7dcaa'} stroke="#597e4d" stroke-width="1"/><ellipse rx="2.1" ry="1.2" fill="#e6dfbb" stroke="none"/></g>
  {/if}{/each}{/each}
  {#if p<.69}<g opacity={1-ease(p,.66,.69)}><ChefKnife transform="translate({mix(cuts[k],cuts[Math.min(k+1,cuts.length-1)],ease(f,.85,1))} {tip}) rotate(-105) scale(.62) translate(48 22)"/></g>{/if}
{:else if step===9}
  {@const toast=ease(p,.16,.60)}
  {@const stir=part(p,.08,.59)}
  {@const tilt=ease(p,.64,.78)}
  {@const out=ease(p,.89,.99)}
  {@const panX=mix(121,147,tilt)}
  {@const panY=mix(118,72,tilt)}
  {@const angle=tilt*23*Math.PI/180}
  <g transform="translate(124 157) scale(.83)">{@render burner(0,0,1-tilt)}</g>
  {#if out<1}<g transform="translate({panX-24*out} {panY-8*out}) rotate({23*tilt}) scale(.82) translate(-146 -120)" opacity={1-out}><Skillet/></g>{/if}
  <g transform="translate(244 143) scale(.76 .69)">{@render bowl()}</g>
  {#each seeds as s (s.i)}
    {@const toss=Math.sin(stir*5*Math.PI+s.x)*Math.sin(stir*Math.PI)}
    {@const slide=ease(p,.69+s.i*.002,.78+s.i*.002)}
    {@const fall=ease(p,.78+s.i*.002,.885+s.i*.002)}
    {@const localX=mix(52*s.x+toss*14,78,slide)}
    {@const localY=(14*s.y+toss*2)*(1-slide)}
    {@const x=mix(panX+localX*Math.cos(angle)-localY*Math.sin(angle),244+s.x*37,fall)}
    {@const y=mix(panY+localX*Math.sin(angle)+localY*Math.cos(angle),141+s.y*7,fall*fall)}
    <g transform="translate({x} {y}) rotate({s.angle+toss*41})"><g opacity={1-toast}><ellipse rx="3" ry="1.55" fill="#f2e7bd" stroke="#b3a581" stroke-width=".65"/></g><g opacity={toast}>{@render sesame(s.i)}</g></g>
  {/each}
  {#if p<.64}<g opacity={ease(p,0,.08)-ease(p,.59,.64)}><WoodenSpoon x={122+40*Math.sin(stir*5*Math.PI)} y={117+8*Math.cos(stir*5*Math.PI)} angle={33+10*Math.sin(stir*5*Math.PI)}/></g>{/if}
{/if}
