<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { counterBase, measuringCup, fork } from './CarbonaraFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { foundations } from './ChickenBasquaiseFood.svelte';
  import { stream, lid, bay } from './OssobucoFood.svelte';
  import { minutes } from './MejadraKitchen.svelte';
  import { oilBottle, thermometer } from './ChickenCouscousTools.svelte';
  import { salt } from './RatatouilleFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { groups, kinds, bit, atX, atY, broth, type Kind, type Site } from './FishSoupUkhaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const entry:Record<Kind,number>={onion:5,carrot:6,potato:8,bay:8,pepper:8,millet:11,fish:13};
  const bubbleSites=groups.millet.filter(s=>s.i%3===0);
  const heat=$derived(step===4?.85*ease(p,.02,.28):step===9?mix(.8,1.05,ease(p,.02,.57)):step===10?mix(1.05,.29,ease(p,.04,.32)):step>=11?.29:.85);
  const oilTime=$derived(step===4?.30*part(p,.035,.61):.30);
  const simmer=$derived(step===9?ease(p,.04,.88):step===10?1-.78*ease(p,.05,.38):step===11?.23:step===13?.21*(1-ease(p,.15,.45)):step===14?.32*ease(p,.04,.37)*(1-ease(p,.74,.92)):0);
  const move=$derived(step===14?ease(p,.72,.96):+(step===15));
  // The leaf-removal shot fits the unlit burner, trivet, pot and discard bowl together.
  const fit=$derived(step===15?.75:1);
  const baseScale=$derived(1-.23*move);
  const scale=$derived(baseScale*fit);
  const cx=$derived((160+(146*baseScale-75)*move)*fit);
  const cy=$derived(108+(93+30*(1-baseScale)-108)*fit);
  const soft=$derived(step>=13?1:step===11?.65+.35*ease(p,.36,.91):step===10?.65*ease(p,.35,.96):0);
  const cooked=$derived(step===14?ease(p,.06,.37):+(step>14));
  const liquid=$derived(step===7?.50*ease(p,.10,.39)+.50*ease(p,.57,.88):+(step>7));
  const stir=$derived(step===5||step===6?part(p,.40,.91):step===13?part(p,.47,.90):0);
  const turn=$derived(stir*Math.PI*(step===13?2:4));
  const movement=$derived(Math.sin(turn)*Math.sin(Math.PI*stir));
  const bayTime=$derived(step===15?3*part(p,.14,.95):0);
  const closed=$derived(step===10?ease(p,.26,.59):step===11?1-ease(p,.01,.18):0);
  const sourceLip=[133,62,47] as const;
  const cubedFish=groups.fish[0];
  const flakeSite=groups.fish[2];
  const flakeDrift=$derived(step===14?ease(p,.435,.50):+(step>14));
  function loading(kind:Kind,t:number) {
    if(kind==='potato')return part(t,0,.39);
    if(kind==='bay')return part(t,.37,.57);
    if(kind==='pepper')return part(t,.57,.77);
    if(kind==='millet')return part(t,.17,.55);
    if(kind==='fish')return part(t,0,.50);
    return part(t,0,.47);
  }
  function stirringX(s:Site){return 9*movement*Math.cos(s.i*2);}
  function stirringY(s:Site){return 3*movement*Math.sin(s.i*2);}
</script>

{#snippet morsel(kind:Kind,s:Site,land:number)}
  {@const tender=kind==='onion'?(step===5?ease(p,.43,.93):1):kind==='carrot'?(step===6?ease(p,.43,.92):1):kind==='millet' && step===11?ease(p,.52,.91):soft}
  {@const depth=kind==='fish'?(step===13?ease(p,.52,.85):step===14?1-.86*cooked:.14):liquid}
  {@const alpha=(kind==='onion'?.43:kind==='carrot'?.24:kind==='fish'?.34:kind==='pepper'?.14:0)*depth*land}
  <g transform="rotate({s.angle*.33+movement*9})" opacity={1-alpha}>
    {#if kind==='fish' && s.i===flakeSite.i && flakeDrift>0}
      <clipPath id="{id}-main-bite"><path d="M-15 -12 H15 V-4 L-1 7 V13 H-15Z"/></clipPath>
      <clipPath id="{id}-loose-flake"><path d="M15 -4 L-1 7 V13 H15Z"/></clipPath>
      <g clip-path="url(#{id}-main-bite)">{@render bit(kind,s.i,tender,cooked)}</g>
      <g transform="translate({6*flakeDrift} {2*flakeDrift})"><g clip-path="url(#{id}-loose-flake)">{@render bit(kind,s.i,tender,cooked)}</g></g>
    {:else if kind==='fish' && depth>0}
      <clipPath id="{id}-depth-{s.i}"><rect x="-15" y="-13" width="30" height={23-10*depth}/></clipPath>
      <g clip-path="url(#{id}-depth-{s.i})">{@render bit(kind,s.i,tender,cooked)}</g>
      <path d="M-9 {10-10*depth} q4 1.7 9 .5 t8 -.5" fill="none" stroke="#fff0bc" stroke-width="1.15" opacity={depth}/>
    {:else}{@render bit(kind,s.i,tender,cooked)}{/if}
  </g>
{/snippet}

{#snippet plateful(kind:Kind,t:number)}
  {@const [x,y,r]=sourceLip}
  {#if t<1}<g transform={tipPose(Math.min(.81,t),x,y,r,67)} opacity={1-ease(t,.81,1)}>{@render plate()}</g>{/if}
  {#each groups[kind] as s (s.i)}
    {@const fraction=s.i/groups[kind].length}
    {@const land=part(t,.24+.36*fraction,.43+.36*fraction)}
    <g transform={feedPose(t,x,y,r,s.x,s.y,fraction,atX(s)+stirringX(s),atY(s)+stirringY(s))}>
      {@render morsel(kind,s,land)}
    </g>
  {/each}
{/snippet}

{#snippet addBroth(t:number,water:boolean)}
  {@const x=water?189:146}
  {@const y=55}
  {@const color=water?'#a6d3db':'#cc9f52'}
  {@const tip=ease(t,.04,.23)-ease(t,.84,.99)}
  <g opacity={water?ease(t,0,.10)-ease(t,.86,1):1-ease(t,.86,1)}>
    {@render stream(x,y,water?175:137,94,color,4.7,ease(t,.22,.29)-ease(t,.73,.83))}
    <g transform="translate({x} {y}) rotate({-61*tip}) scale(.82) translate(27 25)">
      <g class="broth-measure">{@render measuringCup(1-part(t,.24,.8),color)}</g>
      <text x="0" y="-13" text-anchor="middle" fill="#384e50" stroke="none" font-size="12" font-weight="bold">3</text>
    </g>
  </g>
{/snippet}

{#snippet addMillet(t:number)}
  {@const tilt=ease(t,.03,.24)-ease(t,.78,.96)}
  {@const away=ease(t,.81,1)}
  {@const level=1-part(t,.24,.71)}
  {#if t<1}
    <g transform="translate({144-19*away} {57-5*away}) rotate({-65*tilt}) scale(.84) translate(27 25)" opacity={1-away}>
      {@render measuringCup(.35*level,'#e1ba65')}
      {#each groups.millet as s (s.i)}
        {#if s.i/groups.millet.length<level}<ellipse cx={15*s.x} cy={18-10*level+8*s.y*level} rx="1.42" ry="1.1" fill={s.i%3?'#f5d992':'#b89a5c'} stroke="none"/>{/if}
      {/each}
    </g>
  {/if}
  {#each groups.millet as s (s.i)}
    {@const start=.24+.49*(1-s.i/groups.millet.length)}
    {@const fall=part(t,start,start+.15)}
    {#if fall>0}<g transform="translate({mix(144,atX(s),fall)} {mix(57,atY(s),fall*fall)})">{@render morsel('millet',s,fall)}</g>{/if}
  {/each}
{/snippet}

{#snippet surface()}
  {@render foundations(ease(oilTime,.05,.22))}
  {#if step===4}
    <g transform="translate(159 93) scale(.74) translate(-159 -120)" opacity={1-ease(oilTime,.22,.30)}>{@render oilBottle(Math.min(.215,oilTime))}</g>
    <g opacity={ease(p,.45,.90)} fill="none" stroke="#ffe2a0" stroke-width="2">
      {#each [-1,0,1] as j (j)}
        {@const wave=Math.sin(p*32+j*2)}
        <path d="M{136+j*25+4*wave} {92+j*8} q7 {-3+wave} 15 -.7 t15 -1"/>
      {/each}
    </g>
  {/if}
  {#if liquid>0}
    <ellipse cx="160" cy="93" rx={93*Math.sqrt(liquid)} ry={23*Math.sqrt(liquid)} fill={broth} stroke="none"/>
    <path d="M84 92 q12 -8 25 -8 m84 23 q16 -1 30 -6" stroke="#fae4a6" fill="none" stroke-width="1.8" opacity={liquid}/>
  {/if}
  {#each kinds as kind (kind)}
    {#if step>entry[kind]}
      {#each groups[kind] as s (s.i)}
        {#if kind!=='bay' || step!==15 || bayTime<s.i+.21}
          <g transform="translate({atX(s)+stirringX(s)} {atY(s)+stirringY(s)})">{@render morsel(kind,s,1)}</g>
        {/if}
      {/each}
    {/if}
  {/each}
  {#if step!==11}
    {#each kinds as kind (kind)}
      {#if step===entry[kind]}
        {@const t=loading(kind,p)}
        {#if t>0 || kind==='onion' || kind==='carrot' || kind==='potato' || kind==='fish'}{@render plateful(kind,t)}{/if}
      {/if}
    {/each}
  {:else if p>=.17}{@render addMillet(loading('millet',p))}{/if}
  {#if simmer>0}
    <g fill="none" stroke="#fff0c1" stroke-width="1.45">
      {#each bubbleSites as s (s.i)}
        {@const f=(p*(3.4+2*simmer)+s.i*.381)%1}
        {#if s.i%3===0 && s.i/3<4+21*simmer}<ellipse cx={atX(s)} cy={atY(s)-2*f} rx={(1+f*4.4)*(.55+.6*simmer)} ry={(.7+f*2.7)*(.55+.6*simmer)} opacity={Math.sin(Math.PI*f)*Math.min(1,simmer*3.3)}/>{/if}
      {/each}
    </g>
  {/if}
  {#if step>=6}
    <g transform="translate(161 77)" opacity={1-closed}>{@render steam(p,step<9?.36:.52+.42*simmer)}</g>
  {/if}
{/snippet}

{#snippet checks()}
  {@const touch=ease(p,.28,.414)}
  {@const leave=ease(p,.48,.56)}
  {#if touch>0 && leave<1}
    <g transform="translate({atX(flakeSite)+19*(1-touch)+5*flakeDrift+24*leave} {atY(flakeSite)-39*(1-touch)-28*leave}) rotate(-49) scale(.77)" opacity={touch*(1-leave)}>{@render fork()}</g>
  {/if}
  {@const retract=ease(p,.70,.755)}
  {#if p>=.48 && retract<1}<g transform="translate({atX(cubedFish)-171+21*retract} {atY(cubedFish)-134-33*retract})" opacity={1-retract}>{@render thermometer(.68+.33*part(p,.48,.68),'63°C')}</g>{/if}
{/snippet}

{#snippet removeLeaves()}
  {@const n=Math.min(2,Math.floor(bayTime))}
  {@const f=bayTime-n}
  {@const s=groups.bay[n]}
  {@const near=ease(f,.01,.21)}
  {@const carry=ease(f,.27,.68)}
  {@const drop=ease(f,.70,.83)}
  {@const back=ease(f,.84,1)}
  {@const sx=cx+(atX(s)-160)*scale}
  {@const sy=cy+(atY(s)-93)*scale}
  {@const bx=264}
  {@const dx=bx+(n-1)*21}
  {@const x=mix(sx,dx,carry)}
  {@const y=mix(sy,119,carry)-41*Math.sin(Math.PI*carry)}
  <g transform="translate({bx} 122) scale(.59)">{@render bowl()}</g>
  {#each groups.bay as leaf (leaf.i)}
    {#if bayTime>=leaf.i+.21}
      {@const active=leaf.i===n}
      <g transform="translate({active?x:bx+(leaf.i-1)*21} {active?y+3*drop:122}) rotate({leaf.angle*.33+(active?carry:1)*27}) scale({scale*.87+.25*(active?carry:1)})">{@render bay()}</g>
    {/if}
  {/each}
  {#if p>=.14 && p<.95}
    <g transform="translate({x+16*(1-near)+23*back} {y-45*(1-near)-35*back}) rotate(-17) scale(.72)" opacity={ease(f,0,.07)-back}>{@render tongs(1-near+drop)}</g>
  {/if}
{/snippet}

<g transform="translate(0 {108*(1-fit)}) scale({fit}) translate(14 3)">{@render counterBase(move,heat*(1-move))}</g>
<g transform="translate({cx} {cy}) scale({scale}) translate(-160 -93)">
  <g transform="translate(0 {-16*Math.sin(Math.PI*move)})">
    {@render surface()}
    {#if stir>0 && stir<1}
      {@const dip=ease(stir,0,.15)-ease(stir,.85,1)}
      <g opacity={Math.min(1,dip*3)}><WoodenSpoon x={160+43*Math.cos(turn)} y={93+9*Math.sin(turn)-30*(1-dip)} angle={26+10*Math.cos(turn)}/></g>
      <path d="M{153+43*Math.cos(turn)} {96+9*Math.sin(turn)} q7 3 14 -.5" stroke={step===13?'#f6df9e':'#f1cb6e'} stroke-width="1.8" fill="none" opacity={dip}/>
    {/if}
    {#if step===7}
      {@const water=p>=.49}
      {@const t=water?part(p,.49,.98):part(p,0,.49)}
      {@render addBroth(t,water)}
    {:else if step===8 && p>=.76}
      {@const t=part(p,.76,.98)}
      {@render salt(178,47,t)}
      {#each groups.millet.slice(0,28) as s (s.i)}
        {@const f=part(t,.10+.020*s.i,.36+.020*s.i)}
        {#if f>0 && f<1}<circle cx={mix(177+3*s.x,159+55*s.x,f)} cy={mix(49,92+10*s.y,f*f)} r="1.2" fill="#fffae7" stroke="#a5987f" stroke-width=".45"/>{/if}
      {/each}
    {:else if step===11 && p>.75}
      {@const dip=ease(p,.75,.86)-ease(p,.91,.99)}
      {@const test=groups.potato[8]}
      <g transform="translate({atX(test)+15*(1-dip)} {atY(test)-36*(1-dip)}) rotate(-14) scale(.74)" opacity={Math.min(1,dip*3)}>{@render fork()}</g>
    {:else if step===14}{@render checks()}{/if}
    {#if closed>0}
      <g transform="translate({160+28*(1-closed)} {93-38*(1-closed)}) rotate({4*(1-closed)})" opacity={Math.min(1,closed*2.5)}>{@render lid()}</g>
      {#if closed>.96}<g transform="translate(79 75)">{@render steam(p,.48)}</g>{/if}
    {/if}
  </g>
</g>
{#if step===6 && p>.48}<g opacity={ease(p,.48,.57)}>{@render minutes(4,254,45)}</g>
{:else if step===10 && p>.57}<g opacity={ease(p,.57,.68)}>{@render minutes(10,247,41)}</g>
{:else if step===11 && p>.57}<g opacity={ease(p,.57,.69)}>{@render minutes(15,251,43)}</g>
{:else if step===15}{@render removeLeaves()}{/if}

<style>
  .broth-measure :global(text) { display:none }
</style>
