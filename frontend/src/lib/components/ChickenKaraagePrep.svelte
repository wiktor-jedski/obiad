<svelte:options namespace="svg" />
<script lang="ts">
  import BoxGrater from './BoxGrater.svelte';
  import BalloonWhisk from './BalloonWhisk.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { peeledGinger } from './KidneyBeanCurryFood.svelte';
  import { shreds } from './TandooriChickenFood.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { pourCup } from './SweetAndSourChickenFood.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { film } from './BrownStewChickenFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import ThighCuts from './JamaicanCurryChickenRecipePrep.svelte';
  import { pieces, bits, bite, liquidBowl } from './ChickenKaraageFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const handfuls=[pieces.slice(0,6),pieces.slice(6)];
</script>

{#snippet grating()}
  {@const lift=ease(p,.88,.99)}
  {@render board()}
  <g transform="translate({6*lift} {-12*lift})" opacity={1-lift}><BoxGrater/></g>
  {#each [0,1] as kind (kind)}
    {@const phase=part(p,kind?.48:.02,kind?.865:.45)}
    {@const travel=ease(phase,0,.15)}
    {@const strokes=3*part(phase,.15,1)}
    {@const n=Math.min(2,Math.floor(strokes))}
    {@const f=strokes-n}
    {@const down=ease(f,.04,.62)-ease(f,.67,.95)}
    {@const use=(n+ease(f,.04,.62))/3}
    {@const edge=kind?mix(-23,23,use):mix(-37,39,use)}
    {@const startX=kind?80:60}
    {@const x=mix(startX,kind?181:165,travel)-12*down}
    {@const y=mix(kind?141:107,65,travel)+56*down}
    {#if use<1}
      <clipPath id="{id}-grate-{kind}"><rect x={edge} y="-32" width={42-edge} height="55"/></clipPath>
      <g transform="translate({x} {y}) rotate({-14+8*(1-travel)}) scale({kind?.76:.84}) translate({-edge} 0)">
        <g clip-path="url(#{id}-grate-{kind})">{#if kind}{@render whole('garlic')}{:else}{@render peeledGinger()}{/if}</g>
      </g>
    {/if}
    {@const mound=Math.sqrt(part(strokes,.38,2.9))}
    {#if mound>0}<g transform="translate({kind?194:149} 146) scale({mound})">
      {#if kind}{@render garlicMash()}
      {:else}<path d="M-23 4q-3 -4 3 -6 0 -4 6 -4 1 -4 7 -3 3 -5 9 -2 5 -2 8 3 6 -1 8 4 7 0 7 6-7 6 -22 5-15 2 -26 -3Z" fill="#e1af60" stroke="#996b3d" stroke-width="1.7"/>{/if}
    </g>{/if}
    {#each bits as b (b.i)}
      {@const at=Math.floor(b.i/12)+.07+(b.i%12)*.043}
      {@const fall=part(strokes,at,at+.41)}
      {@const endX=(kind?194:149)+(kind?14:23)*b.x}
      {#if fall>0}<g transform="translate({mix(kind?174:157,endX,fall)} {mix(86+43*(b.i%12)/12,146+(kind?4:6)*b.y,fall*fall)}) rotate({b.angle}) scale({kind?.71:.93})">
        {#if kind}<path d="M-3 1q-2 -2 1 -3l3 -.3 2 2-1.6 1.8Z" fill="#fff0cb" stroke="#c6a575" stroke-width="1.2"/>{:else}{@render shreds()}{/if}
      </g>{/if}
    {/each}
  {/each}
{/snippet}

{#snippet whiskMarinade()}
  {@const soy=part(p,.01,.235)}
  {@const sake=part(p,.22,.405)}
  {@const sugar=part(p,.394,.596)}
  {@const stir=part(p,.59,.925)}
  {@const turn=stir*Math.PI*5}
  {@const blend=ease(stir,.02,.91)}
  <g transform="translate(160 134)">
    {@render liquidBowl(.81*ease(soy,.33,.79)+.19*ease(sake,.33,.79),ease(sake,.33,.79),blend)}
    {#if blend<1}<g opacity={1-blend}>
      {#each bits as b (b.i)}<g transform="translate({-22+13*b.x+Math.sin(turn)*8*blend} {5*b.y}) rotate({b.angle}) scale(.6)">{@render shreds()}</g>{/each}
      <g transform="translate({20+5*Math.sin(turn)} 0) scale(.8)">{@render garlicMash()}</g>
    </g>{/if}
  </g>
  {#if soy<1}{@render pourCup(soy,131,64,142,134,'#53382b',.48,.9)}{/if}
  {#if p>=.22 && sake<1}{@render pourCup(sake,174,64,177,133,'#c7dfd9',.27,.85)}{/if}
  {#if p>=.394 && blend<1}<g opacity={1-blend}>{@render powder(sugar,154,133,'#fffae7')}</g>{/if}
  {#if stir>0 && stir<1}<g transform="translate(160 134)" opacity={Math.sin(Math.PI*stir)*.9} fill="none" stroke="#c3916d" stroke-width="1.5"><path d="M-54 1q8 -7 33 -7 m44 15q21 -.6 30 -5" transform="translate({4*Math.sin(turn)} 0)"/></g>{/if}
  {#if p>.54 && p<.99}
    {@const enter=ease(p,.54,.597)}
    {@const leave=ease(p,.925,.99)}
    <g transform="translate({160+44*Math.sin(turn)+24*leave} {132+7*Math.cos(turn)-50*(1-enter)-50*leave}) rotate({26+11*Math.cos(turn)})" opacity={enter-leave} style="filter:drop-shadow(0 0 1px #e4e6d9)"><BalloonWhisk/></g>
  {/if}
{/snippet}

{#snippet marinate()}
  {@const toss=part(p,.45,.93)}
  {@const wave=Math.sin(toss*4*Math.PI)}
  {@const away=ease(p,.40,.48)}
  {#if away<1}<g transform="translate({73-125*away} 53) rotate({10*ease(p,.04,.18)}) scale(.74 .71)">{@render plate()}</g>{/if}
  <g transform="rotate({5*wave} 160 134)">
    <g transform="translate(160 134)">{@render liquidBowl()}</g>
    {#each pieces as c (c.i)}
      {@const drop=ease(p,.02+.018*c.i,.192+.018*c.i)}
      {@const flight=Math.sin(drop*Math.PI)}
      {@const flip=part(toss*2-(c.i%3)*.06,0,1.88)*2}
      {@const loft=Math.abs(Math.sin(flip*Math.PI))}
      {@const x=mix(73+.73*c.px,160+c.bx,drop)+loft*(c.i%2?7:-7)}
      {@const y=mix(51+.7*c.py,131+c.by,drop)-17*flight-loft*(20+c.slot*2)}
      <g transform="translate({x} {y}) rotate({(c.i%2?1:-1)*60*loft+9*flight}) scale({mix(.78,1.16,drop)} {mix(.70,1.02,drop)*(1-.42*loft)})">
        {@render bite(c.i,.2*ease(drop,.93,1)+.8*ease(flip,.03,.87))}
      </g>
    {/each}
  </g>
{/snippet}

{#snippet chill()}
  {@const seal=ease(p,.018,.28)}
  {@const reveal=ease(p,.29,.48)}
  {@const stow=ease(p,.46,.70)}
  {@const close=ease(p,.70,.85)}
  <clipPath id="{id}-cabinet"><path d="M150 0H281V59H276V199H150Z"/></clipPath>
  <g transform="translate({178*(1-reveal)} 0)" clip-path="url(#{id}-cabinet)">{@render fridge()}</g>
  <g transform="translate({mix(mix(160,84,reveal),218,stow)} {mix(134,117,stow)-18*Math.sin(Math.PI*stow)}) scale({mix(mix(1,.68,reveal),.36,stow)})">
    {@render liquidBowl()}
    {#each pieces as c (c.i)}<g transform="translate({c.bx} {-3+c.by}) scale(1.16 1.02)">{@render bite(c.i,1)}</g>{/each}
    <g transform="translate({10*(1-seal)} {-71*(1-seal)-1}) scale(1.34 1.18)" opacity={.65+.35*seal}>{@render film()}</g>
  </g>
  {@const door=mix(308,157,close)}
  <g transform="translate({178*(1-reveal)} 0)">
    <path d="M276 60 L{door} {60+12*(1-close)} V{173+11*(1-close)} L276 173Z" fill="#d5ded2" stroke="#78918e"/>
    {#if door>276}<path d="M277 106l{door-278} {9*(1-close)}v7l{278-door} {-9*(1-close)}Z M277 139l{door-278} {9*(1-close)}v7l{278-door} {-9*(1-close)}Z" fill="#b2c7bd" stroke="#98ada5"/>
    {:else}<path d="M{door+10} 74v18" stroke="#79908d" stroke-width={3.5*close}/>{/if}
  </g>
  {#if p>.78}<g transform="translate(78 103) scale(1.3)" opacity={ease(p,.78,.85)}>{@render clock(0,0,'≥1 h',part(p,.82,.98))}</g>{/if}
{/snippet}

{#snippet dredge()}
  {@const fill=part(p,.015,.24)}
  {@const amount=ease(fill,.31,.82)}
  {@const sourceOut=ease(p,.79,.96)}
  {@const roll=(Math.sin(2*Math.PI*part(p,.32,.49))+Math.sin(2*Math.PI*part(p,.69,.86)))*4}
  <g transform="translate({72-163*sourceOut} 57) scale(.73 .70)">{@render liquidBowl()}</g>
  <g transform="translate(246 62) scale(.77 .71)">{@render plate()}</g>
  <g transform="translate(158 134) rotate({roll}) scale(1.21 1.01)">
    {@render bowl()}
    <g transform="scale({Math.sqrt(amount)})"><path d="M-62 1q4 -7 17 -8 12 -5 22 -4 11 -7 23 -4 16 -3 25 4 25 1 36 11-2 10 -50 12-55 2 -73 -7Z" fill="#f3efdf" stroke="#cecab8" stroke-width="1.1"/>
      {#each bits as b (b.i)}<path d="M{54*b.x} {9*b.y}l2 -.7" stroke="#d7d2c0" stroke-width="1.15"/>{/each}
    </g>
  </g>
  {#if fill<1}
    {@const tilt=ease(fill,.04,.24)-ease(fill,.76,.98)}
    <g transform="translate(161 {65-8*(1-tilt)}) rotate({-77*tilt}) scale(.85) translate(27 25)" opacity={1-ease(fill,.82,1)}>{@render measuringCup((1-ease(fill,.17,.78))/3,'#f9f5e7')}</g>
    {#each bits as b (b.i)}
      {@const fall=part(fill,.16+.013*b.i,.34+.013*b.i)}
      {#if fall>0 && fall<1}<ellipse cx={161+15*b.x*fall} cy={65+67*fall*fall} rx="2.3" ry="1.4" fill="#f5f0df" stroke="#c8c0ab" stroke-width=".45"/>{/if}
    {/each}
  {/if}
  {#each handfuls as handful,batch (handful)}
    {@const f=part(p,.20+batch*.37,.57+batch*.37)}
    {@const collect=ease(f,.012,.075)}
    {@const scoop=ease(f,.075,.265)}
    {@const spread=ease(f,.25,.35)}
    {@const gather=ease(f,.68,.75)}
    {@const unload=ease(f,.75,.92)}
    {@const release=ease(f,.91,.985)}
    {@const cx=mix(mix(72,158,scoop),246,unload)}
    {@const cy=mix(mix(56,131,scoop),60,unload)-23*Math.sin(Math.PI*scoop)-27*Math.sin(Math.PI*unload)}
    {@const reach=ease(f,0,.065)-ease(f,.29,.355)+ease(f,.67,.745)-ease(f,.936,.998)}
    {#if reach>0}<g transform="translate({cx+6*(1-reach)} {cy+5-5*(1-reach)}) rotate({-21+5*Math.sin(Math.PI*scoop)}) scale(-.90 .78)" opacity={Math.min(1,reach*3)}>{@render slotted()}</g>{/if}
    {#each handful as c (c.i)}
      {@const col=c.slot%3-1}
      {@const row=c.slot<3?-1:1}
      {@const toss=ease(f,.345+.009*c.slot,.65+.007*c.slot)}
      {@const up=Math.sin(toss*Math.PI)}
      {@const dx=mix(mix(mix(.73*c.bx,col*11,collect),mix(col*36,col*11,gather),spread),.77*c.px,release)}
      {@const dy=mix(mix(mix(.70*c.by,row*3,collect),mix(row*5.5,row*3,gather),spread),.71*c.py,release)}
      {@const x=cx+dx+up*(c.slot-2.5)*2}
      {@const y=cy+dy-33*up}
      <g transform="translate({x} {y}) rotate({(c.slot%2?1:-1)*77*up+roll*up}) scale({mix(mix(.79,1.18,spread),.82,gather)} {mix(mix(.74,1.08,spread),.72,gather)*(1-.35*up)})">
        {@render bite(c.i,1,.54*spread+.15*ease(toss,.02,.15)+.31*ease(toss,.83,.98))}
      </g>
      {#if toss>0 && toss<1}<g opacity={.7*up} fill="#ece6d4" stroke="none"><ellipse cx={x+9} cy={y+10+14*up} rx="1.6" ry="1.1"/><circle cx={x-8} cy={y+8+7*up} r="1.2"/></g>{/if}
    {/each}
  {/each}
{/snippet}

{#if step===1}{@render grating()}
{:else if step===2}{@render whiskMarinade()}
{:else if step===3}<ThighCuts {step} progress={p}/>
{:else if step===4}{@render marinate()}
{:else if step===5}{@render chill()}
{:else if step===8}{@render dredge()}{/if}
