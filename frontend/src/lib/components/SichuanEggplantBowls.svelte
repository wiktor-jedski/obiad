<svelte:options namespace="svg" />
<script lang="ts">
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { cupPour, stream } from './OssobucoFood.svelte';
  import BalloonWhisk from './BalloonWhisk.svelte';
  import { prepBowl, aromatics, beanPaste, greenSites, scallion } from './SichuanEggplantFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const grains=[0,1,2,3,4,5,6,7,8,9,10,11];
  type Dose='sugar'|'soy'|'starch'|'vinegar'|'paste';
  const colors={sugar:'#faf0d2',soy:'#4e312b',starch:'#fff8e6',vinegar:'#c68e4a',paste:'#a33e2a'};
</script>

{#snippet measure(kind:Dose,t:number,x:number,y:number,target:number)}
  {@const tilt=ease(t,.06,.26)-ease(t,.78,1)}
  {@const drain=ease(t,.27,.68)}
  {@const fall=part(t,.29,.71)}
  {@const grainsOnly=kind==='starch'||kind==='sugar'}
  {#if t>0 && t<1}
    <g opacity={ease(t,0,.07)-ease(t,.84,1)}>
      <g transform="translate({x+8*(1-tilt)} {y-12*(1-tilt)}) rotate({-41*tilt}) scale(.79)">{@render spoon()}
        {#if drain<1}<g transform="translate({-5*drain} 0) scale({1-.4*drain} {1-drain})">
          {#if kind==='paste'}<g transform="scale(.60)">{@render beanPaste()}</g>
          {:else if grainsOnly}<path d="M-12 1 q0 -3 3 -5 q2 -4 5 -3 q4 -4 8 -.8 q6 .3 8 4 q0 4 -11 6 q-9 2 -13 -1Z" fill={colors[kind]} stroke="#c6b692" stroke-width="1.1"/>
          {:else}<ellipse cy="-.5" rx="12" ry="4.6" transform="rotate(-20)" fill={colors[kind]} stroke="none"/>{/if}
        </g>{/if}
      </g>
      {#if grainsOnly}
        {#each grains as j (j)}
          {@const d=part(t,.25+j*.023,.52+j*.023)}
          {#if d>0 && d<1}<ellipse cx={mix(x-8+2*Math.cos(j),target+8*Math.sin(j*3),d)} cy={mix(y+4,124+3*Math.cos(j),d*d)} rx={kind==='sugar'?1.5:2.5} ry={kind==='sugar'?1.2:1.55} fill={colors[kind]} stroke="#c9ba99" stroke-width=".5"/>{/if}
        {/each}
      {:else if kind==='paste'}
        {#if fall>0 && fall<1}<g transform="translate({mix(x-7,target,fall)} {mix(y+2,124,fall*fall)}) scale(.68)">{@render beanPaste()}</g>{/if}
      {:else}{@render stream(x-8,y+5,target,124,colors[kind],3.1,ease(t,.26,.34)-ease(t,.66,.76))}{/if}
    </g>
  {/if}
{/snippet}

{#snippet stir(t:number,whisk:boolean)}
  {@const lower=ease(t,0,.15)-ease(t,.84,1)}
  {@const a=part(t,.15,.86)*6*Math.PI}
  {#if t>0 && t<1}
    <g transform="translate({155+29*Math.sin(a)+29*(1-lower)} {124+5*Math.cos(a)-57*(1-lower)}) rotate({whisk?23+8*Math.sin(a):10*Math.sin(a)}) scale({whisk?.95:.87})" opacity={ease(t,0,.09)-ease(t,.93,1)}>
      {#if whisk}<g class="slurry-whisk"><BalloonWhisk/></g>{:else}{@render spoon()}{/if}
    </g>
  {/if}
{/snippet}

{#snippet stockBowl()}
  {@const stock=part(p,0,.25)}
  {@const level=ease(stock,.24,.8)}
  {@const soy=part(p,.51,.68)}
  {@const mixTime=part(p,.66,.97)}
  {@const smooth=ease(mixTime,.13,.85)}
  <g transform="translate(155 125)">{@render prepBowl(1)}
    {#if level>0}<ellipse rx={61*Math.sqrt(level)} ry={12*Math.sqrt(level)} fill="rgb({211-46*smooth} {168-59*smooth} {87-33*smooth})" stroke="#b58a54" stroke-width="1"/>{/if}
    {#each greenSites as s (s.i)}
      {@const landed=ease(p,.31+(s.i%2)*.13+(s.i%6)*.004,.34+(s.i%2)*.13+(s.i%6)*.004)}
      <rect x={s.x*15-8+s.i%2*14+smooth*9} y={s.y*5} width="2.3" height="1.6" rx=".4" fill="#fff0c8" stroke="none" opacity={landed*(1-smooth)}/>
    {/each}
    <path d="M14 1 q-6 -5 5 -7 q8 -.7 13 3 q-5 7 -18 4Z" transform="translate({-18*smooth} 0) scale({1+smooth} 1)" fill="#694331" stroke="none" opacity={ease(soy,.29,.69)*(1-smooth)}/>
    <path d="M-43 1 q13 -4 24 -3 m44 5 10 -2" fill="none" stroke="#ecd29a" stroke-width="1.8" opacity={level}/>
  </g>
  {#if stock<1}<g opacity={1-ease(stock,.86,1)}>{@render cupPour(stock,117,69,137,123,'#d9b469',.72,.69)}</g>{/if}
  {@render measure('sugar',part(p,.235,.385),149,73,147)}
  {@render measure('sugar',part(p,.374,.52),159,75,157)}
  {@render measure('soy',soy,184,78,176)}
  {@render stir(mixTime,false)}
{/snippet}

{#snippet pasteBowl()}
  {@const dose=part(p,.02,.40)}
  {@const stirred=part(p,.39,.97)}
  {@const smooth=ease(stirred,.15,.87)}
  <g transform="translate(155 125)">{@render prepBowl(2)}
    {#if dose>=.71}<g transform="translate({-3*(1-smooth)} 0) scale({.68+1.83*smooth} {.68+.12*smooth})">{@render beanPaste()}</g>{/if}
    {#each greenSites as s (s.i)}
      {@const startX=[-30,0,31][s.i%3]+s.x*13}
      {@const a=stirred*5*Math.PI+2*s.i}
      <g transform="translate({mix(startX,43*s.x,smooth)+5*Math.sin(a)*Math.sin(Math.PI*smooth)} {mix(5*s.y+(s.i%3===1?-3:1),7*s.y,smooth)}) rotate({s.a*.72+30*smooth}) scale({1-.48*smooth})" opacity={1-.3*smooth}>{@render aromatics(s.i)}</g>
    {/each}
  </g>
  {@render measure('paste',dose,143,69,152)}
  {@render stir(stirred,false)}
{/snippet}

{#snippet slurry()}
  {@const starch=part(p,.01,.25)}
  {@const pour=part(p,.25,.52)}
  {@const wet=ease(pour,.24,.82)}
  {@const whisk=part(p,.50,.98)}
  {@const smooth=ease(whisk,.15,.85)}
  <g transform="translate(155 125)">{@render prepBowl(3)}
    {#if wet>0}<ellipse rx={55*Math.sqrt(wet)} ry={11*Math.sqrt(wet)} fill="rgb({176+66*smooth} {205+31*smooth} {205+16*smooth})" stroke="#aebcb1" stroke-width="1"/>{/if}
    {#each greenSites as s (s.i)}
      {@const landed=ease(starch,.52+(s.i%7)*.035,.60+(s.i%7)*.035)}
      <ellipse cx={s.x*(10+25*wet)+14*Math.sin(s.i+whisk*14)*smooth} cy={s.y*(3+4*wet)-1} rx={4.5-2*smooth} ry={2.2-smooth} fill="#fff9e7" stroke="#d7ceba" stroke-width=".65" opacity={landed*(1-smooth)}/>
    {/each}
    <path d="M-38 0 q10 -4 25 -3 m34 6 14 -1" stroke="#fffcee" fill="none" stroke-width="1.9" opacity={smooth}/>
  </g>
  {@render measure('starch',starch,159,73,155)}
  {#if pour>0 && pour<1}<g opacity={ease(pour,0,.08)-ease(pour,.86,1)}>{@render cupPour(pour,125,70,145,124,'#b4d9d9',.44,.68)}</g>{/if}
  {@render stir(whisk,true)}
{/snippet}

{#snippet greens()}
  {@const vinegar=part(p,.02,.28)}
  {@const second=part(p,.27,.49)}
  {@const toss=part(p,.49,.95)*2}
  {@const f=toss-Math.min(1,Math.floor(toss))}
  {@const lift=Math.sin(part(f,.2,.86)*Math.PI)}
  {@const rock=Math.sin(f*2*Math.PI)}
  {@const wet=ease(p,.11,.45)}
  <g transform="translate({155+6*rock} {125-4*lift}) rotate({-8*rock})">{@render prepBowl(4)}
    <ellipse rx={48*wet} ry={8*wet} fill="#c4934f" stroke="none" opacity=".8"/>
    {#each greenSites as s (s.i)}
      {@const turn=(s.i%2?1:-1)*toss*Math.PI*.65}
      <g transform="translate({47*(s.x*Math.cos(turn)-s.y*Math.sin(turn))} {10*(s.x*Math.sin(turn)+s.y*Math.cos(turn))-(22+s.i%4*5)*lift}) rotate({s.a*.53+lift*s.a}) scale(.9)">{@render scallion(s.i,wet)}</g>
    {/each}
  </g>
  {@render measure('vinegar',vinegar,158,73,154)}
  {@render measure('vinegar',second,174,76,166)}
{/snippet}

{#if step===2}{@render stockBowl()}{:else if step===6}{@render pasteBowl()}{:else if step===7}{@render slurry()}{:else if step===9}{@render greens()}{/if}

<style>
  .slurry-whisk :global(path[fill="none"]) {
    stroke: #8a989b;
  }
</style>
