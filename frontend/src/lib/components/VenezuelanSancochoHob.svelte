<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon,ease,part,mix } from './ZucchiniKitchen.svelte';
  import { cover } from './ChickenCouscousTools.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { rangeClock } from './KoshariFood.svelte';
  import { pot,simmer } from './SnertDutchSplitPeaSoupFood.svelte';
  import { broth,first,roots,finish } from './VenezuelanSancochoFood.svelte';
  import { meats,addition,seasoning } from './VenezuelanSancochoSoup.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
</script>

{#snippet lid(up:number,fog:number)}<g transform="translate(160 112) scale(.67 .64) translate(-146 -120)">{@render cover(up,fog)}</g>{/snippet}
{#snippet stock(turn=0)}
  {@render pot(.48,broth)}{@render meats(turn)}
  {#if step>=15}{@render addition(id,first,1,turn)}{/if}
  {#if step>=17}{@render addition(id,roots,1,turn)}{/if}
  {#if step>=19}{@render seasoning(1)}{/if}
{/snippet}

{#if step===14 || step===16 || step===19}
  {@const final=step===19}
  {@const t=part(p,step===16?.12:0,final?.49:.65)}
  {@const enter=ease(p,final?.41:.52,final?.49:.64)}
  {@const end=final?.73:.97}
  {@const away=ease(p,end-.07,end)}
  {@const a=Math.PI*2*part(p,final?.48:.63,end-.052)}
  {@const swirl=(step===16?.24:.56)*Math.sin(a)}
  {@render stock(swirl)}
  {@render addition(id,step===14?first:step===16?roots:finish,t,swirl)}
  {@render simmer(p,final && p>.73?.44:.24)}
  {#if enter>0 && away<1}<g opacity={Math.min(1,enter*4)*(1-away)}><WoodenSpoon x={159+42*Math.cos(a)+19*away} y={110+8*Math.sin(a)-35*(1-enter+away)} angle={24+14*Math.cos(a)}/></g>{/if}
  {#if step===16}{@render lid(ease(p,.005,.14),.65*(1-ease(p,0,.10)))}{/if}
  {#if final && p>.72}<g opacity={ease(p,.72,.82)}>{@render rangeClock(251,69,'2 min',part(p,.75,.98))}</g>{/if}
{:else if step===15 || step===17}
  {@const test=step===17}
  {@const elapsed=part(p,.25,test?.72:.98)}
  {@const up=1-ease(p,.01,.25)+(test?ease(p,.695,.807):0)}
  {@const tip=test?ease(p,.807,.918):0}
  {@render stock()}
  <ellipse cx="160" cy="112" rx="60" ry="15" fill={broth} stroke="none" opacity={.12*elapsed}/>
  {@render simmer(p,.5)}{@render lid(up,ease(p,.24,.64))}
  {#if elapsed>0}<g opacity={Math.min(1,elapsed*6)}>{@render rangeClock(239,58,test?'5–6 min':'5–8 min',elapsed)}</g>{/if}
  {#if tip>0}<g transform="translate({160+roots[8].x+8*(1-tip)} {112+roots[8].y-35*(1-tip)}) scale(.84)" opacity={Math.min(1,tip*3)}>{@render fork()}</g>{/if}
{:else if step===18}
  {@const dip=ease(p,.04,.18)}
  {@const lift=ease(p,.21,.35)}
  {@const taste=ease(p,.34,.45)}
  {@const sx=mix(166,93,lift)-44*taste}
  {@const sy=mix(75+38*dip,63,lift)-73*taste}
  {@render stock()}{@render simmer(p,.32)}
  {#if p<.45}<g transform="translate({sx} {sy}) rotate(-7) scale(.81)">{@render spoon()}
    <ellipse rx={10*ease(p,.15,.205)} ry={4.5*ease(p,.15,.205)} transform="rotate(-22)" fill={broth} stroke="none"/>
  </g>{/if}
  {#each [0,1] as kind (kind)}
    {@const s=part(p,.45+kind*.245,.69+kind*.245)}
    {@const x=kind?178:143}
    {#if s>0 && s<1}<g opacity={ease(s,0,.11)-ease(s,.85,1)}>{@render shaker(x,!!kind,s)}</g>{/if}
    {#each [0,1,2,3,4,5,6,7] as j (j)}
      {@const f=part(s,.14+j*.053,.43+j*.053)}
      {@const n=kind*8+j}
      {@const r=Math.sqrt((n+.5)/16)}
      {@const a=n*2.39996}
      {#if f>0}<ellipse cx={mix(x+5*Math.sin((.14+j*.053)*7*Math.PI),160+51*r*Math.cos(a),f)} cy={mix(64,112+11*r*Math.sin(a),f*f)} rx="1.15" ry={1.4-.64*f} fill={kind?'#4c443c':'#f6ead1'} stroke="none"/>{/if}
    {/each}
  {/each}
{/if}
