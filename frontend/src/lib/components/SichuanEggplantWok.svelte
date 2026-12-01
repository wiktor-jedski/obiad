<svelte:options namespace="svg" />
<script lang="ts">
  import { burner, wok, bowl as pinchBowl } from './KitchenWok.svelte';
  import { plate } from './PierogiFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { cilantro } from './BengaliChickenCurryWithPotatoesFood.svelte';
  import { stream, bubbles } from './OssobucoFood.svelte';
  import { prepBowl, eggSites, greenSites, baton, scallion, beanPaste, aromatics } from './SichuanEggplantFood.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const tau=Math.PI*2;
  const pulses=[[.39,.51],[.58,.70],[.81,.94]];
  const garnishSites=greenSites.filter(s=>s.i%2===0);
  const flip=$derived(step===11?pulses.reduce((sum,[a,b])=>sum+Math.sin(Math.PI*part(p,a,b)),0):0);
  const dry=$derived(step===11?ease(p,.31,.65):1);
  const pour=$derived(part(p,.02,.47));
  const stir=$derived([12,14,15].includes(step)?part(p,.40,step===15?.80:.93):0);
  const turn=$derived(stir*tau*2);
  const coat=$derived(step===12?ease(stir,.05,.92):+(step>12));
  const stock=$derived(step===13?ease(pour,.30,.80):+(step>13));
  const thick=$derived(step===14?ease(stir,.09,.91):+(step>14));
  const heat=$derived(step<13?.72:step===13?.72-.38*ease(p,.40,.58):.34);

  function along(x:number,y:number,angle:number,scale:number,ox:number,oy:number) {
    const r=angle*Math.PI/180;return [ox+scale*(x*Math.cos(r)-y*Math.sin(r)),oy+scale*(x*Math.sin(r)+y*Math.cos(r))];
  }
  function batchPoint(x:number,y:number,i:number,t:number,fromPlate:boolean) {
    const delay=i%5*.045;
    const slide=ease(t,.09+delay,.38+delay),fall=part(t,.38+delay,.70+delay);
    const edge=fromPlate?64:69, tilt=42*ease(t,.035,.32);
    const at=along(mix(x,edge,slide)-edge,mix(y,0,slide),tilt,.72,123,67);
    return {x:at[0],y:at[1],fall};
  }
</script>

{#snippet sauce(amount:number,gloss:number)}
  {#if amount>0}
    <g transform="scale({Math.sqrt(amount)} {Math.sqrt(amount)})">
      <path d="M-79 -.5 C-76 -12 -39 -16 -18 -14 Q11 -20 43 -12 Q70 -11 79 -2 Q84 4 69 9 Q36 17 10 14 Q-29 19 -56 10 Q-76 9 -79 -.5Z" fill="rgb({151-18*gloss} {80-16*gloss} {48-13*gloss})" stroke="#9f5d38" stroke-width="1.1"/>
      <path d="M-69 1 q8 -4 17 -4 M41 9 q15 -1 23 -4 M-16 12 q10 .5 17 -.7" stroke="#e3a165" stroke-width={1+gloss} opacity={.5+.45*gloss} fill="none"/>
    </g>
  {/if}
{/snippet}

{#snippet source(t:number,kind:'batons'|'paste'|'stock'|'slurry'|'greens')}
  {@const leave=ease(t,.83,1)}
  {@const tilt=42*ease(t,.035,.32)}
  {@const level=1-ease(t,.24,.77)}
  {@const liquid=kind==='stock'?'#ad7742':kind==='slurry'?'#f2edda':'#c79556'}
  {@const rim=kind==='batons'?64:69}
  {#if leave<1}
    {#if kind==='stock'||kind==='slurry'||kind==='greens'}
      {@render stream(123,67,133,120,liquid,kind==='greens'?2.8:4.7,ease(t,.25,.33)-ease(t,.68,.78))}
    {/if}
    <g transform="translate({123-42*leave} {67-31*leave}) rotate({tilt}) scale(.72) translate({-rim} 0)" opacity={1-leave}>
      {#if kind==='batons'}{@render plate()}
      {:else}{@render prepBowl(kind==='stock'?1:kind==='paste'?2:kind==='slurry'?3:4)}
        {#if kind!=='paste' && level>0}<ellipse cx={50*(1-level)} cy="0" rx={57*level} ry={10*level} fill={liquid} stroke="none"/>{/if}
      {/if}
    </g>
  {/if}
{/snippet}

{#snippet tossedGreens(t:number)}
  {#each greenSites as s (s.i)}
    {@const rot=(s.i%2?1:-1)*1.3*Math.PI}
    {@const at=batchPoint(47*(s.x*Math.cos(rot)-s.y*Math.sin(rot)),10*(s.x*Math.sin(rot)+s.y*Math.cos(rot)),s.i,t,false)}
    {@const x=144+63*s.x+5*Math.sin(turn+s.i)*Math.sin(Math.PI*stir)}
    {@const y=119+12*s.y+2*Math.cos(turn+s.i)*Math.sin(Math.PI*stir)}
    <g transform="translate({mix(at.x,x,at.fall)} {mix(at.y,y,at.fall*at.fall)}) rotate({s.a*.53+38*Math.sin(at.fall*Math.PI)+9*Math.sin(turn)}) scale({.65+.08*at.fall})">{@render scallion(s.i,1)}</g>
  {/each}
{/snippet}

{#snippet hob()}
  {@const load=step===11?part(p,0,.37):1}
  {@const wx=144-6*flip}
  {@const wy=120-10*flip}
  {@render burner(heat)}
  <g transform="translate({wx} {wy}) rotate({-6*flip})">{@render wok(1-.94*dry)}{@render sauce(stock,thick)}
    {#if step>=13}{@render bubbles(p,0,0,69,13,(step===13?ease(p,.46,.65):.74)*(1-.37*thick))}{/if}
    {#if step===14 && pour>.26 && thick<1}
      <path d="M-12 0 q-19 -5 -21 -1 t24 6 q22 2 29 -3 q4 -4 -7 -3" fill="none" stroke="#eee3bb" stroke-width={1+3*(1-thick)} transform="translate({-8*(1-thick)} 0) scale({.3+ease(pour,.26,.7)} 1)" opacity={ease(pour,.26,.63)*(1-thick)}/>
    {/if}
  </g>
  {#if step===11}{@render source(load,'batons')}
  {:else}{@render source(pour,step===12?'paste':step===13?'stock':step===14?'slurry':'greens')}{/if}
  {#each eggSites as q,i (i)}
    {@const at=batchPoint(q[0]*.80,q[1]*.70,i,load,true)}
    {@const orbit=.48*Math.sin(turn)}
    {@const ex=q[0]*Math.cos(orbit)-3.4*q[1]*Math.sin(orbit)}
    {@const ey=q[0]*Math.sin(orbit)/3.4+q[1]*Math.cos(orbit)}
    {@const pan=along(ex+(i%2?6:-4)*flip,ey-flip*(16+5*(i%3)),-6*flip,1,wx,wy)}
    {@const brown=step===11?ease(p,.32+(i%4)*.03,.86+(i%4)*.025):1}
    <g transform="translate({mix(at.x,pan[0],at.fall)} {mix(at.y,pan[1],at.fall*at.fall)}) rotate({q[2]+flip*(i%2?59:-51)+17*Math.sin(turn+i)*Math.sin(stir*Math.PI)+39*Math.sin(at.fall*Math.PI)}) scale({mix(.62,.85,at.fall)})">
      {@render baton(i,brown,coat,thick)}
    </g>
  {/each}
  {#if step===11 && p>.68 && p<.81}
    <g transform="translate(-5 26) scale(.78)" opacity={ease(p,.68,.694)-ease(p,.79,.81)}>{@render oilBottle(part(p,.68,.81)*.31)}</g>
    <path d="M113 119 q7 3 12 3" fill="none" stroke="#ebc76b" stroke-width="1.6" opacity={ease(p,.705,.73)-ease(p,.78,.81)}/>
  {/if}
  {#if step===12}
    {@const at=batchPoint(-1,0,1,pour,false)}
    {@const x=mix(at.x,143,at.fall)}
    {@const y=mix(at.y,117,at.fall*at.fall)}
    {#if coat<1}<g transform="translate({x+12*coat} {y}) scale({.87+.28*coat} {.55-.28*coat})" opacity={1-coat}>
      {@render beanPaste()}{#each [-10,2,9] as dx,i (dx)}<g transform="translate({dx} {-3*i%4}) scale(.54)">{@render aromatics(i)}</g>{/each}
    </g>{/if}
  {/if}
  {#if step===15}{@render tossedGreens(pour)}{/if}
  {#if [12,14,15].includes(step) && stir>0 && stir<1}
    {@const dip=ease(stir,0,.12)-ease(stir,.88,1)}
    <g opacity={ease(stir,0,.08)-ease(stir,.94,1)}><WoodenSpoon x={144+48*Math.sin(turn)+23*(1-dip)} y={117+9*Math.cos(turn)-46*(1-dip)} angle={33+11*Math.sin(turn)} /></g>
  {/if}
  {#if step===12||step===13||step===15}
    {@const timed=part(p,step===15?.70:.47,.97)}
    <g opacity={ease(p,.48,.56)}>{@render timer(step===12?'30 s':step===13?'90 s':'15 s',timed)}</g>
  {/if}
  {#if step>=13}<g opacity={step===13?ease(p,.47,.69):.77}>{@render steam(200,100,p)}</g>{/if}
{/snippet}

{#snippet serve()}
  {@const lift=ease(p,.025,.30)}
  {@const tip=38*ease(p,.20,.43)}
  {@const depart=ease(p,.62,.75)}
  {@const shrink=1-.43*lift}
  {@const wx=mix(144,70,lift)-111*depart}
  {@const wy=mix(120,63,lift)-54*depart}
  {@const lip=along(90,0,tip,shrink,wx,wy)}
  {@const plateX=161+334*(1-lift)}
  {@const sauceIn=ease(p,.34,.61)}
  <g transform="translate({-272*lift} 0)">{@render burner(.34*(1-lift))}</g>
  <g transform="translate({plateX} 132) scale(1.82 1.99)">{@render plate()}</g>
  <g transform="translate({plateX} 130) scale(1.1 1.59)">{@render sauce(sauceIn,1)}</g>
  {#if depart<1}<g transform="translate({wx} {wy}) rotate({tip}) scale({shrink})" opacity={1-depart}>{@render wok(0)}{@render sauce(1-sauceIn,1)}</g>{/if}
  {@render stream(lip[0],lip[1],plateX-22,129,'#985232',4.8,ease(p,.34,.39)-ease(p,.53,.60))}
  {#each eggSites as q,i (i)}
    {@const slide=ease(p,.25+(i%6)*.024,.375+(i%6)*.024)}
    {@const fall=part(p,.375+(i%6)*.024,.49+(i%6)*.024)}
    {@const xy=along(mix(q[0],89,slide),mix(q[1],0,slide),tip,shrink,wx,wy)}
    <g transform="translate({mix(xy[0],plateX+q[0]*1.18,fall)} {mix(xy[1],128+q[1]*1.62,fall*fall)}) rotate({q[2]+29*Math.sin(Math.PI*fall)+tip*(1-fall)}) scale({mix(.85*shrink,1.08,fall)})">{@render baton(i,1,1,1)}</g>
  {/each}
  {#each greenSites as s (s.i)}
    {@const delay=s.i%6*.022}
    {@const slide=ease(p,.26+delay,.39+delay)}
    {@const fall=part(p,.39+delay,.51+delay)}
    {@const xy=along(mix(63*s.x,89,slide),mix(12*s.y,0,slide),tip,shrink,wx,wy)}
    <g transform="translate({mix(xy[0],plateX+70*s.x,fall)} {mix(xy[1],127+22*s.y,fall*fall)}) rotate({s.a*.53+38*Math.sin(Math.PI*fall)}) scale({mix(.73*shrink,.92,fall)})">{@render scallion(s.i,1)}</g>
  {/each}
  {#if p>=.64}
    {@const garnish=part(p,.64,.97)}
    {@const show=ease(garnish,0,.14)-ease(garnish,.80,.99)}
    {@const x=126+63*ease(garnish,.22,.71)}
    <g transform="translate({x} 60) rotate({35*ease(garnish,.12,.27)}) scale(.75) translate(-28 0)" opacity={show}>{@render pinchBowl()}
      {#each garnishSites as s,i (s.i)}
        {@const released=.21+i*.041}
        {@const slide=ease(garnish,released-.14,released)}
        {#if garnish<released}<g transform="translate({mix(15*s.x,28,slide)} {4*s.y*(1-slide)}) scale(1.04)">{@render cilantro(3*s.i,0)}</g>{/if}
      {/each}
    </g>
    {#each garnishSites as s,i (s.i)}
      {@const released=.21+i*.041}
      {@const f=part(garnish,released,released+.21)}
      {#if garnish>=released}<g transform="translate({mix(126+63*ease(released,.22,.71),161+76*s.x,f)} {mix(60,125+26*s.y,f*f)}) rotate({s.a*f+35*(1-f)}) scale({mix(.78,1.46,f)})">{@render cilantro(3*s.i,0)}</g>{/if}
    {/each}
  {/if}
{/snippet}

{#if step===16}{@render serve()}{:else}{@render hob()}{/if}
