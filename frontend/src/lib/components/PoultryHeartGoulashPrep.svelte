<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { carrot, carrotShape } from './BeefStewFood.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { heart, trimCap } from './PoultryHeartGoulashFood.svelte';

  let {step, progress:p}: {step:number; progress:number} = $props();
  const id = $props.id();
  const hearts = [[85,129],[157,133],[230,125]];
  const rows = [-18,-4,4,18];
  const cuts = [-2,15,32,49,66,83,100,117,131,142];
</script>

{#snippet trim()}
  {@const clock = 3*part(p,.035,.94)}
  {@const k = Math.min(2,Math.floor(clock))}
  {@const f = clock-k}
  <g style="filter:hue-rotate(-48deg) saturate(.72)">{@render board()}</g>
  {#each hearts as xy,i (xy)}
    {@const cut = ease(clock-i,.16,.68)}
    {@const x = mix(-25,20,cut)}
    {@const away = ease(clock-i,.68,.94)}
    <g transform="translate({xy[0]} {xy[1]}) scale(1.17)">
      {@render heart()}
      {#if cut<1}<clipPath id="{id}-attached{i}"><rect {x} y="-32" width="48" height="39" /></clipPath><g clip-path="url(#{id}-attached{i})">{@render trimCap()}</g>{/if}
      {#if cut>0}<clipPath id="{id}-offcut{i}"><rect x="-26" y="-32" width={x+26} height="39" /></clipPath>
        <g transform="translate({-5*away} {-24*away}) rotate({18*cut} {x} -6)"><g clip-path="url(#{id}-offcut{i})">{@render trimCap()}</g></g>
      {/if}
    </g>
  {/each}
  {@const advance = ease(f,.80,1)}
  {@const next = hearts[Math.min(k+1,2)]}
  {@const sx = ease(f,.16,.68)}
  {@const h = 1-ease(f,.04,.16)+ease(f,.69,.8)}
  {#if p<.98}<g opacity={1-ease(p,.94,.98)}><ChefKnife transform={`translate(${mix(hearts[k][0]+1.17*mix(-25,20,sx),next[0]-29.25,advance)} ${mix(hearts[k][1],next[1],advance)-6*1.17-30*h}) rotate(-16) scale(.51) translate(48 22)`} /></g>{/if}
{/snippet}

{#snippet unpeeled()}
  <path d={carrotShape} fill="#de893f" stroke="#9b613a" stroke-width="1.6" />
  <path d="M22 0 l3 2 m23 -7 4 3 m14 4 3 2 m12 -12 3 3 m13 5 4 3 m12 -10 3 4 M126 -10 q4 10 0 20" fill="none" stroke="#ad6b3b" stroke-width="1.55" />
{/snippet}

{#snippet wash()}
  {@const t = ease(p,.11,.80)}
  {@const jet = ease(p,.04,.12)-ease(p,.80,.89)}
  {@const nozzle = 96+133*t}
  {@render basin()}
  <g transform="translate(161 119) scale(1.32 1.06)">{@render colander()}</g>
  <g transform="translate(91 115)">
    {@render unpeeled()}
    {#each [15,30,44,58,77,93,106,120,130] as x,i (x)}
      {@const clean = ease(nozzle-91,x-8,x+6)}
      <path d="M-3 -1 l3 -1 2 2 m2 2 .8 -.5" transform="translate({x} {(i%3-1)*Math.min(5,x/12)})" fill="none" stroke="#886544" stroke-width="2.3" opacity={1-clean} />
      <ellipse cx={x} cy={(i%2?1:-1)*Math.min(4,x/15)} rx="2.1" ry="1.2" fill="#d5ebe0" stroke="none" opacity={.88*clean} />
    {/each}
  </g>
  {@render shower(nozzle+2,43,59,jet)}
  {#each [-38,-7,26] as x,i (x)}
    {@const fall = (p*5+i*.3)%1}
    <path d="M0 0 q-2 3 -.8 5 q3 1 .8 -5Z" transform="translate({159+x} {156+15*fall})" fill="#9ccdd3" stroke="none" opacity={jet*Math.sin(fall*Math.PI)} />
  {/each}
{/snippet}

{#snippet peelRoot(t:number)}
  {@const passes = 2*part(t,.02,.94)}
  {@const k = Math.min(1,Math.floor(passes))}
  {@const f = passes-k}
  {@render carrot()}
  {#each [0,1] as lane (lane)}
    {@const sweep = ease(passes-lane,.07,.70)}
    {@const edge = 141-143*sweep}
    {@const fall = ease(passes-lane,.7,.93)}
    {#if sweep<1}<clipPath id="{id}-rind{lane}"><rect x="-2" y={lane?0:-17} width={edge+2} height="17" /></clipPath><g clip-path="url(#{id}-rind{lane})">{@render unpeeled()}</g>{/if}
    {#if sweep>0}<g transform="translate({edge+9*fall} {(lane?4:-4)+(lane?27:23)*fall}) scale({sweep} {Math.sqrt(sweep)})">
      <path d="M0 0 q8 -1 15 -7 q8 -6 14 1 t18 3 q8 -6 16 -1" fill="none" stroke="#b36c39" stroke-width="4.7" /><path d="M1 -.6 q7 -1 14 -7 q8 -6 14 1" fill="none" stroke="#eda458" stroke-width="2" />
    </g>{/if}
  {/each}
  {@const reset = ease(f,.73,1)}
  {#if t<.97}<g transform="translate({141-143*ease(f,.07,.70)+(k===0?143:0)*reset} {(k?2:-5)-19*Math.sin(Math.PI*reset)}) rotate(76) scale(1.6)" opacity={1-ease(t,.9,.97)}>{@render peeler()}</g>{/if}
{/snippet}

{#snippet diceRoot(t:number)}
  {@const lengthwise = 2*part(t,.025,.32)}
  {@const cross = (cuts.length-2)*part(t,.37,.94)}
  <defs><g id="{id}-carrot">{@render carrot()}</g><clipPath id="{id}-outline"><path d={carrotShape} /></clipPath></defs>
  {#each rows.slice(0,-1) as y,r (y)}
    {@const split = r===0?-5*ease(lengthwise,.69,.96):r===2?5*ease(lengthwise,1.69,1.96):0}
    {#each cuts.slice(0,-1) as x,c (x)}
      {@const release = ease(cross-Math.min(c,cuts.length-3),.29+r*.12,.63+r*.12)}
      <clipPath id="{id}-cell{r}-{c}"><rect {x} {y} width={cuts[c+1]-x} height={rows[r+1]-y} /></clipPath>
      <g transform="translate({(c===cuts.length-2?3:(c-cuts.length+2)*3.1)*release} {split+((c+r)%2?2:-2)*release}) rotate({((c+r)%3-1)*7*release} {(x+cuts[c+1])/2} {(y+rows[r+1])/2})">
        <g clip-path="url(#{id}-cell{r}-{c})"><use href="#{id}-carrot" />
          <g clip-path="url(#{id}-outline)" stroke="#be6935" stroke-width="1.4" fill="none">
            {#if r!==0}<path d="M{x} {y+.5} h{cuts[c+1]-x}" opacity={ease(lengthwise,r-1+.69,r-1+.96)} />{/if}
            {#if c!==cuts.length-2}<path d="M{cuts[c+1]-.6} {y} v{rows[r+1]-y}" opacity={release} />{/if}
          </g>
        </g>
      </g>
    {/each}
  {/each}
  {#if t<.345}
    {@const k = Math.min(1,Math.floor(lengthwise))}
    {@const f = lengthwise-k}
    {@const reset = ease(f,.72,1)}
    <g opacity={1-ease(t,.32,.345)}><ChefKnife transform={`translate(${139-140*ease(f,.06,.69)+(k===0?140:0)*reset} ${rows[k+1]-22*Math.sin(Math.PI*reset)}) rotate(-8) scale(.57) translate(48 22)`} /></g>
  {:else if t<.98}
    {@const k = Math.min(cuts.length-3,Math.floor(cross))}
    {@const f = cross-k}
    {@const down = ease(f,.05,.64)-ease(f,.67,.85)}
    <g opacity={ease(t,.345,.37)-ease(t,.94,.98)}><ChefKnife transform={`translate(${mix(cuts[k+1],cuts[Math.min(k+2,cuts.length-2)],ease(f,.85,1))} ${-24+46*down}) rotate(-104) scale(.51) translate(48 22)`} /></g>
  {/if}
{/snippet}

{#if step===1}{@render trim()}
{:else if step===2}{@render wash()}
{:else}
  <!-- Two stations keep the carrot out of the onion going into the oil. -->
  <g transform="translate(-5 -3) scale(.80 .76)">{@render board()}<g transform="translate(90 117) scale(1.18)">{#if step===3}{@render peelRoot(p)}{:else}{@render diceRoot(p)}{/if}</g></g>
  <g transform="translate(78 72) scale(.72 .69)"><OnionPrep action={step===3?'peel':'dice'} progress={p} /></g>
{/if}
