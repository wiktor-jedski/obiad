<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { burner, stream } from './CarbonaraFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { bowl, part, ease, mix } from './ZucchiniKitchen.svelte';
  import { chunky, pitcher, bowlful, smooth, pieces, morsel, broth, puree } from './CreamyCornSoupRecipeFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const jarX=161, jarY=104, jarSize=.85, bowlX=265, bowlY=140, bowlSize=.70;
  const inStream=pieces.slice(24,33);
</script>

{#snippet motor(run:number)}
  <path d="M-27 37h55l13 35q2 9 -7 10h-70q-9 -1 -7 -10Z" fill="#7e9c98"/>
  <path d="M-38 70h75l-2 7h-72Z" fill="#556e6a" stroke="none"/>
  <circle cx="-2" cy="58" r="9" fill="#e2d9bf"/><path d="M-2 57l{run*4} -5" stroke="#58655f" stroke-width="2.4"/>
  <circle cx="21" cy="59" r="2.5" fill={run>.05?'#efc267':'#5d6e65'} stroke="none"/>
{/snippet}

{#snippet ventedLid(seal:number,run:number)}
  <g transform="translate({mix(225,jarX,seal)} {mix(184,jarY-45*jarSize,seal)-20*Math.sin(Math.PI*seal)}) scale({jarSize})">
    <path d="M-33 -2 Q-6 -10 39 -2 L36 4 Q3 -1 -31 4Z" fill="#556362" stroke="#3e5150"/>
    <ellipse cx="2" cy="-4.1" rx="8.5" ry="2.6" fill="#243b3c" stroke="#93a9a2" stroke-width="1.3"/>
    {#if seal===1}<g transform="translate(2 -7) scale(.4 .91)">{@render steam(p,.65+.35*run)}</g>{/if}
  </g>
  <g transform="translate(273 184) rotate(-13)"><ellipse rx="7.8" ry="2.8" fill="#77918f"/><path d="M-6.5 -.8 v-5 Q-.4 -8 6 -5 v5 Q1 2 -6.5 -.8Z" fill="#a5b9b1" stroke="#5d7674" stroke-width="1.2"/></g>
{/snippet}

{#snippet batches()}
  {@const off=ease(p,.018,.155)}
  {@const stage=ease(p,.075,.165)}
  {@const time=2*part(p,.156,.975)}
  {@const k=Math.min(1,Math.floor(time))}
  {@const t=time-k}
  {@const pourIn=ease(t,.166,.326)}
  {@const pourOut=ease(t,.811,.905)}
  {@const reach=ease(t,.015,.15)-ease(t,.35,.428)}
  {@const turn=22*(ease(t,.1,.17)-ease(t,.35,.415))}
  {@const scale=mix(1.13,.68,off)}
  {@const homeX=mix(160,68,off)}
  {@const homeY=mix(112,119,off)-12*Math.sin(Math.PI*off)}
  {@const lipX=mix(homeX+scale*61,159,reach)}
  {@const lipY=mix(homeY,54,reach)}
  {@const heat=.39*(1-ease(p,0,.068))}
  {@const seal=ease(t,.355,.437)-ease(t,.638,.701)}
  {@const run=ease(t,.446,.483)-ease(t,.612,.630)}
  {@const blended=ease(t,.47,.624)}
  {@const carry=ease(t,.697,.793)-ease(t,.915,.995)}
  {@const tilt=-47*(ease(t,.736,.801)-ease(t,.916,.985))-27*(pourOut-ease(t,.916,.985))}
  {@const height=22*Math.sin(Math.PI*carry)}
  {@const jugLipX=mix(jarX+40*jarSize,242,carry)}
  {@const jugLipY=mix(jarY-45*jarSize,92,carry)-height}
  {@const jugLevel=.46*pourIn*(1-pourOut)}
  {@const fillingY=jarY+(32-76*jugLevel)*jarSize}
  {@const bowlLevel=(k+pourOut)/2}
  {#if stage<1}<g opacity={1-stage} transform="translate(160 112) scale(1.13) translate(-160 -112)">{@render burner(160,172,heat)}</g>{/if}
  <g transform="translate({lipX} {lipY}) rotate({turn}) scale({scale}) translate(-61 0)">
    <g transform="translate(-160 -112)"><SoupVessel fill="#877260"/></g>
    {@render chunky(id+'-source',1-(k+pourIn)/2,1,.13,p)}
    <g transform="translate(0 -14)">{@render steam(p,.52*(1-(k+pourIn)/2))}</g>
  </g>
  <g opacity={stage}>
    <g transform="translate({bowlX} {bowlY}) scale({bowlSize})">{@render bowlful(id+'-collect',bowlLevel,0)}</g>
    <g transform="translate({jarX} {jarY}) scale({jarSize})">{@render motor(run)}</g>
    <g transform="translate({jugLipX+run*Math.sin(p*189)*.75} {jugLipY}) scale({-jarSize} {jarSize}) rotate({tilt}) translate(40 45)">
      {@render pitcher(id+'-jug',jugLevel,blended,run*part(t,.45,.65)*26,tilt)}
    </g>
    {@render ventedLid(seal,run)}
  </g>
  {#if t>.14 && t<.343}
    {@render stream(`M${lipX} ${lipY} Q166 62 164 ${fillingY}`,0,1,part(t,.155,.343),broth,5)}
    {#each inStream as s,i (s.i)}
      {@const f=part(t,.164+i*.012,.20+i*.012)}
      {#if f>0 && f<1}<g transform="translate({mix(lipX,164,f)+s.x*Math.sin(Math.PI*f)*2} {mix(lipY,fillingY,f*f)}) rotate({f*80}) scale(.57)">{@render morsel(s)}</g>{/if}
    {/each}
  {/if}
  {#if t>.80 && t<.917}
    {@render stream(`M${jugLipX} ${jugLipY} Q${jugLipX+13} ${jugLipY+6} 262 ${bowlY+12*(1-bowlLevel)}`,0,1,part(t,.80,.917),puree,5.5)}
  {/if}
{/snippet}

{#snippet returnSoup()}
  {@const set=ease(p,.015,.33)}
  {@const lift=ease(p,.042,.38)}
  {@const tip=-47*(ease(p,.30,.51)-ease(p,.774,.91))}
  {@const fill=ease(p,.414,.793)}
  {@const out=ease(p,.791,.97)}
  {@const cx=mix(68,160,set)}
  {@const cy=mix(119,112,set)}
  {@const size=mix(.68,1.13,set)}
  {@const lipX=mix(bowlX-66*bowlSize,174,lift)+31*out}
  {@const lipY=mix(bowlY,82,lift)-24*Math.sin(Math.PI*lift)-14*out}
  <g transform="translate({cx} {cy}) scale({size})"><g transform="translate(-160 -112)"><SoupVessel fill="#877260"/></g>
    {@render smooth(id+'-pot',.92*fill,0)}
  </g>
  {#if set<1}<g opacity={1-set}><g transform="translate({jarX} {jarY}) scale({jarSize})">{@render motor(0)}<g transform="scale(-1 1)">{@render pitcher(id+'-empty',0,1,0)}</g></g>{@render ventedLid(0,0)}</g>{/if}
  {#if out<1}<g transform="translate({lipX} {lipY}) rotate({tip}) scale({bowlSize}) translate(66 0)" opacity={1-out}>
    {@render bowl()}
    {#if fill<1}<g transform="translate({-63*fill} 0) scale({1.05*(1-fill)} {.89*Math.sqrt(1-fill)})">{@render smooth(id+'-bowl',1,0)}</g>{/if}
  </g>{/if}
  {@render stream(`M${lipX} ${lipY} Q164 91 165 114`,.375,.822,p,puree,7.3)}
  <g transform="translate(175 91)">{@render steam(p,.59*fill)}</g>
{/snippet}

{#if step===10}{@render batches()}{:else if step===11}{@render returnSoup()}{/if}
