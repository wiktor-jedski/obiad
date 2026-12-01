<svelte:options namespace="svg" />
<script lang="ts">
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { oilBottle, thermometer, steam } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { wedge } from './ChickenBasquaiseFood.svelte';
  import Rack from './TonkatsuPorkRack.svelte';
  import { pieces, bite, oilPot, linedRack, towelSheet } from './ChickenKaraageFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const oilX=156, oilY=106, potSize=.94;
  const rackX=75, rackY=49, smallRack=.58;
  const largeX=210, largeY=132, largeRack=.91;
  const foam=[[-12,-2],[-8,4],[-3,7],[4,6],[10,3],[11,-2],[6,-6],[-6,-6]];
  const wedges=[[-66,0,-51],[68,-2,23]];
  const checkedPieces=pieces.filter(c=>c.size>1);
  const fryTime=(batch:number,p:number)=>batch?part(p,.515,.98):part(p,.012,.51);
  const checkLift=(batch:number,t:number)=>ease(t,.54,.604)-(batch?0:ease(t,.745,.79));
</script>

{#snippet hob(x:number,y:number,k:number,level=1,heat=1)}
  <g transform="translate({x} {y}) scale({k}) translate(-160 -96)">{@render oilPot(id,level,heat,p)}</g>
{/snippet}
{#snippet bubbles(x:number,y:number,energy:number,k:number)}
  {#if energy>0}<g transform="translate({x} {y}) scale({k})" opacity={energy} fill="#fff1bb" fill-opacity=".47" stroke="#fff0c0" stroke-width="1.15">
    {#each foam as b,i (b)}
      {@const pulse=(p*12+i*.31)%1}
      <ellipse cx={b[0]+Math.sin(i*2.7)*pulse} cy={b[1]-2*pulse} rx={1+1.9*pulse} ry={.5+1.0*pulse} opacity={Math.sin(pulse*Math.PI)}/>
    {/each}
  </g>{/if}
{/snippet}
{#snippet moveTongs(f:number,x:number,y:number,k:number,left=false)}
  {#if f>0 && f<1}
    {@const grip=ease(f,.01,.15)-ease(f,.83,.97)}
    <g transform="translate({x} {y-2*k-8*(1-grip)}) scale({left?-1:1} 1) rotate(23) scale({.77*k})" opacity={ease(f,0,.085)-ease(f,.92,1)}>{@render tongs(1-grip)}</g>
  {/if}
{/snippet}
{#snippet stains(k:number)}
  {#if k>0}<ellipse rx={13*Math.sqrt(k)} ry={4*Math.sqrt(k)} fill="#c9ac71" stroke="none" opacity=".46"/>{/if}
{/snippet}
{#snippet drops(f:number,x:number,y:number)}
  {#each [0,1,2] as d (d)}
    {@const fall=part(f,.17+d*.16,.41+d*.16)}
    {#if fall>0 && fall<1}<ellipse cx={x+2.6*(d-1)} cy={y+6+24*fall*fall} rx="1.2" ry="2.4" fill="#d5ab55" stroke="none" opacity={1-fall}/>{/if}
  {/each}
{/snippet}

{#snippet checkTemperature(x:number,y:number,lift:number,probe:number,k:number)}
  {#if lift>0}<g transform="translate({x} {y}) scale({-.62*k} {.62*k}) rotate(19)" opacity={Math.min(1,lift*5)}>{@render tongs(1-lift)}</g>{/if}
  {#if probe>0}<g transform="translate({x-171} {y-134})">{@render thermometer(.68+.22*probe,'74°C')}</g>{/if}
{/snippet}

{#snippet heating()}
  {@const t=p*.82}
  {@const level=ease(t,.06,.20)}
  {@const heat=ease(p,.23,.47)}
  {@const insert=.68+.22*ease(p,.39,.61)}
  {@const temp=Math.round(mix(24,182,ease(p,.37,.93)))}
  {@render hob(160,96,1,level,heat)}
  <g transform="translate(0 -24)">{@render oilBottle(t)}</g>
  {#if level>0}<g transform="translate(125 125)" opacity={level}>
    <path d="M-32 0h66v29q-32 7-65 -1Z" fill="#746650" stroke="#693f33" stroke-width="1.6"/>
    <path d="M-30 16h62v12q-28 6 -61 -1Z" fill="#dfb95d" stroke="none"/>
    <path d="M-23 17v11m-3 -11h6m-6 11h6" stroke="#fff4cc" stroke-width="1.5"/>
    <text x="6" y="12" font-family="sans-serif" font-size="12" font-weight="bold" text-anchor="middle" fill="#fff7df" stroke="none">2.5 cm</text>
  </g>{/if}
  {#if p>.39}<g transform="translate(-13 -37)">{@render thermometer(insert,`${temp}°C`)}</g>{/if}
{/snippet}

{#snippet lining()}
  {@render hob(58,54,.36)}
  <g transform="translate(196 140) scale(1.02 1.15)">
    <Rack/>
    {#each [0,1] as i (i)}
      {@const start=.014+i*.43}
      {@const down=ease(p,start,start+.39)}
      {#if i===0 || p>=.395}<g opacity={i?ease(p,.395,.439):1}>{@render towelSheet(i,down,0)}</g>{/if}
    {/each}
  </g>
{/snippet}

{#snippet frying()}
  <g transform="translate({rackX} {rackY}) scale({smallRack})">{@render linedRack()}</g>
  <g transform="translate(246 62) scale(.77 .71)">{@render plate()}</g>
  {@render hob(oilX,oilY,potSize)}
  {#each pieces as c (c.i)}
    {@const t=fryTime(c.batch,p)}
    {@const first=c.slot===0}
    {@const pick=first?part(t,.005,.111):part(t,.114+(c.slot-1)*.056,.167+(c.slot-1)*.056)}
    {@const load=ease(pick,.10,.85)}
    {@const take=c.batch===0?(first?part(t,.734,.805):part(t,.807+(c.slot-1)*.038,.843+(c.slot-1)*.038)):0}
    {@const remove=ease(take,.085,.86)}
    {@const brown=ease(t,.17+.050*c.slot,.505+.014*c.slot)}
    {@const lift=c.size>1?checkLift(c.batch,t):0}
    {@const x=mix(mix(246+.77*c.px,oilX+potSize*c.ox,load),rackX+smallRack*c.rx,remove)}
    {@const y=mix(mix(60+.71*c.py,oilY+potSize*c.oy,load),rackY+smallRack*c.ry-2,remove)-16*Math.sin(Math.PI*load)-28*Math.sin(Math.PI*remove)-19*lift}
    {@const k=mix(mix(.82,1.08*potSize,load),.68,remove)}
    {#if remove>.9}<g transform="translate({rackX+smallRack*c.rx} {rackY+smallRack*c.ry}) scale({smallRack})">{@render stains(ease(remove,.9,1))}</g>{/if}
    {#if pick>0 && pick<1}<g transform="translate({x} {y+3}) rotate(-21) scale({-.75*k} {.70*k})" opacity={ease(pick,0,.09)-ease(pick,.9,1)}>{@render slotted()}</g>{/if}
    <g transform="translate({x} {y}) rotate({10*Math.sin(load*Math.PI)}) scale({k} {k*.86})">{@render bite(c.i,1,1,brown)}</g>
    {@render bubbles(x,y,ease(load,.94,1)*(1-ease(remove,0,.07))*(1-lift),k)}
    {@render moveTongs(take,x,y,k)}
  {/each}
  {#each checkedPieces as c (c.i)}
    {@const t=fryTime(c.batch,p)}
    {@const lift=checkLift(c.batch,t)}
    {@const probe=ease(t,.605,.650)-(c.batch?0:ease(t,.71,.745))}
    {@render checkTemperature(oilX+potSize*c.ox,oilY+potSize*c.oy-19*lift,lift,probe,potSize)}
  {/each}
{/snippet}

{#snippet draining()}
  {@const zoom=ease(p,.055,.269)}
  {@const rackCx=mix(rackX,largeX,zoom)}
  {@const rackCy=mix(rackY,largeY,zoom)}
  {@const rk=mix(smallRack,largeRack,zoom)}
  {@const cx=mix(oilX,80,zoom)}
  {@const cy=mix(oilY,84,zoom)}
  {@const pk=mix(potSize,.52,zoom)}
  {#if zoom<1}<g transform="translate({246+145*zoom} {62-24*zoom}) scale(.77 .71)">{@render plate()}</g>{/if}
  {@render hob(cx,cy,pk)}
  <g transform="translate({rackCx} {rackCy}) scale({rk})">{@render linedRack(.17)}</g>
  {#each pieces as c (c.i)}
    {@const take=c.batch?(c.slot===0?part(p,.256,.458):part(p,.461+(c.slot-1)*.097,.553+(c.slot-1)*.097)):1}
    {@const lift=ease(take,.11,.86)}
    {@const checking=c.batch && c.size>1?1-ease(p,.055,.14):0}
    {@const rx=rackCx+rk*c.rx}
    {@const ry=rackCy+rk*c.ry}
    {@const x=mix(cx+pk*c.ox,rx,lift)}
    {@const y=mix(cy+pk*c.oy,ry-2,lift)-40*Math.sin(lift*Math.PI)-19*checking}
    {@const k=mix(1.08*pk,1.17*rk,lift)}
    <g transform="translate({rx} {ry}) scale({rk})">{@render stains(ease(take,.84,1))}</g>
    <g transform="translate({x} {y}) scale({k} {k*.86})">{@render bite(c.i,1,1,1)}</g>
    {@render bubbles(x,y,(1-ease(lift,0,.07))*(1-checking),k)}
    {#if c.batch}{@render moveTongs(take,x,y,k)}{@render drops(take,x,y)}{/if}
  {/each}
  {#each checkedPieces as c (c.i)}
    {#if c.batch && p<.14}
      {@const checking=1-ease(p,.055,.14)}
      {@render checkTemperature(cx+pk*c.ox,cy+pk*c.oy-19*checking,checking,1-ease(p,0,.055),pk)}
    {/if}
  {/each}
{/snippet}

{#snippet refry()}
  {@const switchView=ease(p,.17,.31)}
  {@const finish=ease(p,.93,1)}
  {@const cx=mix(mix(80,oilX,switchView),252,finish)}
  {@const cy=mix(mix(84,oilY,switchView),60,finish)}
  {@const pk=mix(mix(.52,potSize,switchView),.38,finish)}
  {@const rx=mix(mix(largeX,rackX,switchView),157,finish)}
  {@const ry=mix(mix(largeY,rackY,switchView),119,finish)}
  {@const rk=mix(mix(largeRack,smallRack,switchView),1.10,finish)}
  {#if finish<1}<g opacity={1-finish}>{@render hob(cx,cy,pk)}</g>{/if}
  <g transform="translate({rx} {ry}) scale({rk})">{@render linedRack(.44)}</g>
  {#each pieces as c (c.i)}
    {@const f=c.batch?part(p,.609,.938):part(p,.271,.607)}
    {@const pick=c.slot===0?part(f,.005,.12):part(f,.122+(c.slot-1)*.056,.175+(c.slot-1)*.056)}
    {@const load=ease(pick,.07,.87)}
    {@const take=c.slot===0?part(f,.59,.699):part(f,.701+(c.slot-1)*.060,.758+(c.slot-1)*.060)}
    {@const leave=ease(take,.09,.86)}
    {@const dark=ease(f,.15+.051*c.slot,.57+.034*c.slot)}
    {@const x=mix(mix(rx+rk*c.rx,cx+pk*c.ox,load),rx+rk*c.rx,leave)}
    {@const y=mix(mix(ry+rk*c.ry-2,cy+pk*c.oy,load),ry+rk*c.ry-2,leave)-30*Math.sin(load*Math.PI)-32*Math.sin(leave*Math.PI)}
    {@const k=mix(mix(1.17*rk,1.08*pk,load),1.17*rk,leave)}
    <g transform="translate({rx+rk*c.rx} {ry+rk*c.ry}) scale({rk})">{@render stains(1)}</g>
    <g transform="translate({x} {y}) scale({k} {k*.86})">{@render bite(c.i,1,1,1,dark)}</g>
    {@render bubbles(x,y,ease(load,.94,1)*(1-ease(leave,0,.08)),k)}
    {@render moveTongs(pick,x,y,k)}{@render moveTongs(take,x,y,k)}
  {/each}
  {#if p<.17}<g opacity={1-ease(p,.025,.17)}>{@render steam(170,108,p)}{@render steam(230,110,p)}</g>{/if}
{/snippet}

{#snippet serving()}
  {@const arrange=ease(p,0,.20)}
  {@const center=ease(p,.78,.985)}
  {@const rx=mix(157,65,arrange)-144*center}
  {@const ry=mix(119,56,arrange)}
  {@const rk=mix(1.10,.53,arrange)}
  {@const px=mix(mix(429,187,arrange),160,center)}
  {@const py=mix(134,122,center)}
  {@const pk=mix(1.26,1.59,center)}
  <g transform="translate({rx} {ry}) scale({rk})">{@render linedRack(.44)}</g>
  <g transform="translate({px} {py}) scale({pk} {pk*1.21})">{@render plate()}</g>
  {#each pieces as c (c.i)}
    {@const take=c.i===0?part(p,.175,.273):part(p,.275+(c.i-1)*.044,.317+(c.i-1)*.044)}
    {@const move=ease(take,.10,.86)}
    {@const x=mix(rx+rk*c.rx,px+pk*.77*c.sx,move)}
    {@const y=mix(ry+rk*c.ry-2,py+pk*.77*c.sy-4,move)-34*Math.sin(move*Math.PI)}
    {@const k=mix(1.17*rk,1.09*pk,move)}
    <g transform="translate({rx+rk*c.rx} {ry+rk*c.ry}) scale({rk})">{@render stains(1)}</g>
    <g transform="translate({x} {y}) scale({k} {k*.86})">{@render bite(c.i,1,1,1,1)}</g>
    {@render moveTongs(take,x,y,k,true)}
  {/each}
  {#each wedges as w,i (w)}
    {@const f=part(p,.761+i*.106,.862+i*.106)}
    {@const place=ease(f,.07,.86)}
    {@const x=px+pk*w[0]+(i?12:-12)*(1-place)}
    {@const y=py+pk*w[1]-45*(1-place)}
    {#if f>0}<g opacity={ease(f,0,.10)}><g transform="translate({x} {y}) rotate({w[2]}) scale({pk*.93})">{@render wedge()}</g>{@render moveTongs(f,x,y,.94*pk,Boolean(i))}</g>{/if}
  {/each}
{/snippet}

{#if step===6}{@render heating()}
{:else if step===7}{@render lining()}
{:else if step===9}{@render frying()}
{:else if step===10}{@render draining()}
{:else if step===11}{@render refry()}
{:else if step===12}{@render serving()}{/if}
