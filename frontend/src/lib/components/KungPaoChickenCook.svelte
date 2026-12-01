<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, bowl } from './KitchenWok.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { thermometer, steam } from './ChickenCouscousTools.svelte';
  import { ease, part, mix, spoon } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { aromatics, coating, vegBit, meat, chickenBit } from './KungPaoChickenFood.svelte';
  import Drain from './KungPaoChickenDrain.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const grains=sites(15), bubbles=sites(16);
  const powders=['#b54329','#dfd8a8','#a16939'];
  const turn=Math.PI*2;

  function orbit(x:number,y:number,a:number,rx:number,ry:number){
    return {x:146+rx*(x*Math.cos(a)-y*Math.sin(a)),y:120+ry*(x*Math.sin(a)+y*Math.cos(a))};
  }
</script>

{#snippet stirring(t:number,rounds:number)}
  {@const down=ease(t,0,.13)-ease(t,.86,1)}
  {@const a=turn*rounds*part(t,.12,.87)}
  {#if down>0}<g opacity={Math.min(1,3*down)}><WoodenSpoon x={146+53*Math.cos(a)+18*(1-down)} y={117+13*Math.sin(a)-49*(1-down)} angle={26+15*Math.cos(a)} /></g>{/if}
{/snippet}

{#snippet season()}
  {@const stir=part(p,.54,.97)}
  {@const mixed=ease(stir,.12,.85)}
  {@render burner(0)}<Skillet/>{@render coating(.78+.14*ease(p,.30,.41),mixed)}
  {#each powders as color,k (color)}
    {@const x=96+43*k}
    {@const t=part(p,.018+.184*k,.232+.184*k)}
    {@const tip=ease(t,.06,.24)}
    {@const out=ease(t,.73,1)}
    {@const scale=k===1?.59:.77}
    {#if out<1}<g transform="translate({x+32*out} {65-70*out}) rotate({-44*tip}) scale({scale})" opacity={1-out}>
      {@render spoon()}
      <g transform="scale({1-ease(t,.21,.65)})"><ellipse cy="-1.6" rx="12" ry={k===1?4:5} fill={color} stroke={k===1?'#ebe4c2':color}/>
        {#if k!==1}<path d="m-7 -2 1.8 -.8 m2.5 1.2 1 -.4 m3 -2 2 .3 m2 2 1 -.3" stroke={k===0?'#dc7950':'#dfaa70'} stroke-width="1.3"/>{/if}
      </g>
    </g>{/if}
    {#if k===1}
      {@const head=part(t,.2,.34)}
      {@const tail=part(t,.63,.77)}
      {#if head>tail}<path d="M{x-6} 69 q-4 9 -3 50" fill="none" stroke={color} stroke-width="3.4" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
      <ellipse cx={x-9} cy="119" rx={14*ease(t,.32,.72)} ry={4*ease(t,.32,.72)} fill={color} opacity={.65*(1-mixed)} stroke="none" />
    {:else}
      {#each grains as s (s.i)}
        {@const fall=part(t,.17+s.i*.024,.43+s.i*.024)}
        {#if fall>0}<ellipse cx={x+mix(-5+4*s.x,12*s.x-3+18*mixed,fall)} cy={mix(64+s.y*2,120+s.y*4,fall*fall)} rx={2+(s.i%3)*.65} ry={1.2+s.i%2} fill={s.i%5?color:k===0?'#dc7850':'#c89662'} opacity={1-mixed} stroke="none"/>{/if}
      {/each}
    {/if}
  {/each}
  {@render stirring(stir,1.8)}
{/snippet}

{#snippet simmer(t:number,strength:number)}
  {#if strength>0}
    {#each bubbles as s (s.i)}
      {@const f=(t*3+s.i*.167)%1}
      <ellipse cx={146+s.x*79} cy={120+s.y*21} rx={(1+f*2.9)*strength} ry={(1+f)*strength} fill="#f2bf88" fill-opacity={.51*(1-f)} stroke="#e9b781" stroke-width={.95*strength} opacity={(1-f)*strength}/>
    {/each}
    <g opacity={.85*strength}>{@render steam(133,94,t)}{@render steam(170,89,t+.1)}</g>
  {/if}
{/snippet}

{#snippet vegetables(adding:boolean,angle:number)}
  {#if adding}
    {#each ['onion','garlic','chestnut','peanut'] as kind,k (kind)}
      {@const t=part(p,.025+.132*k,.255+.132*k)}
      {@const out=ease(t,.75,1)}
      {@const dir=k<2?1:-1}
      {@const lip=61+k*62+dir*22}
      {#if out<1}<g transform="translate({lip} {63-74*out}) rotate({dir*49*ease(t,.05,.30)}) scale(.69) translate({-dir*30} 0)" opacity={1-out}>{@render bowl()}</g>{/if}
    {/each}
  {/if}
  {#each aromatics as s (s.i)}
    {@const k=s.i%4}
    {@const dir=k<2?1:-1}
    {@const lip=61+k*62+dir*22}
    {@const t=adding?part(p,.025+.132*k,.255+.132*k):1}
    {@const pos=Math.floor(s.i/4)}
    {@const start=.11+pos*.033}
    {@const slide=ease(t,start,start+.18)}
    {@const fall=part(t,start+.18,start+.44)}
    {@const rad=dir*49*ease(t,.05,.30)*Math.PI/180}
    {@const dx=(-dir*30+19*s.x)*.69*(1-slide)}
    {@const dy=(-3+4*s.y)*.69*(1-slide)}
    {@const at=orbit(s.x,s.y,angle,81,22)}
    <g transform="translate({mix(lip+dx*Math.cos(rad)-dy*Math.sin(rad),at.x,fall)} {mix(63+dx*Math.sin(rad)+dy*Math.cos(rad),at.y,fall*fall)}) rotate({s.angle+dir*35*(1-fall)+15*Math.sin(angle)}) scale({mix(.62,k===2?.99:.91,fall)})">{@render vegBit(s.kind,s.i)}</g>
  {/each}
{/snippet}

{#snippet sauceHob()}
  {@const heating=step===11}
  {@const stir=heating?1:part(p,.625,.97)}
  {@const angle=turn*ease(stir,.11,.86)}
  {@const heat=heating?ease(p,.08,.56):0}
  {@render burner(.66*heat)}<Skillet/>{@render coating(.92,1)}
  {@render vegetables(!heating,angle)}
  {#if heating}{@render simmer(p,.66*ease(p,.34,.85))}{:else}{@render stirring(stir,1)}{/if}
{/snippet}

{#snippet saute()}
  {@const tip=ease(p,.02,.15)}
  {@const out=ease(p,.28,.40)}
  {@const stir=part(p,.31,.73)}
  {@const a=turn*ease(stir,.10,.85)}
  {@const cook=ease(p,.34,.79)}
  {@render burner(.79)}<Skillet metalHandle/>
  {#if out<1}<g transform="translate({185+143*out} {75-25*out}) rotate({-34*tip}) scale(.70) translate(84 0)">{@render plate()}</g>{/if}
  {#each meat as pos,i (pos)}
    {@const slide=ease(p,.055+i*.009,.120+i*.009)}
    {@const fall=part(p,.120+i*.009,.233+i*.009)}
    {@const rad=-34*tip*Math.PI/180}
    {@const dx=(84+pos[0]*.91)*.70*(1-slide)}
    {@const dy=pos[1]*.70*(1-slide)}
    {@const at=orbit(pos[0]/62,pos[1]/17,a,73,17.7)}
    <g transform="translate({mix(185+dx*Math.cos(rad)-dy*Math.sin(rad),at.x,fall)} {mix(75+dx*Math.sin(rad)+dy*Math.cos(rad),at.y,fall*fall)-6*Math.sin(a)**2}) rotate({i*31%53-24+32*Math.sin(a)}) scale({mix(.69,.97,fall)})">{@render chickenBit(i,cook,.39-.25*cook)}</g>
  {/each}
  {@render stirring(stir,1)}
  <g opacity={.6*cook}>{@render steam(132,94,p)}</g>
  {@render thermometer(.68+.32*part(p,.75,.98),'74°C')}
{/snippet}

{#snippet finish()}
  {@const tip=ease(p,.035,.16)}
  {@const out=ease(p,.32,.44)}
  {@const stir=part(p,.34,.72)}
  {@const a=turn*ease(stir,.10,.85)}
  {@const thick=ease(p,.65,.97)}
  {@render burner(.56)}<Skillet/>{@render coating(.92,1,thick)}
  {@render vegetables(false,a)}
  {#if out<1}<g transform="translate({174+4*out} {76-6*out}) rotate({-21*tip}) scale(.54) translate(-43 -120)" opacity={1-out}><Skillet metalHandle/></g>{/if}
  {#each meat as pos,i (pos)}
    {@const start=.065+i*.011}
    {@const slide=ease(p,start,start+.08)}
    {@const fall=part(p,start+.08,start+.22)}
    {@const rad=-21*tip*Math.PI/180}
    {@const dx=(103+pos[0]*1.18)*.54*(1-slide)}
    {@const dy=pos[1]*1.04*.54*(1-slide)}
    {@const at=orbit(pos[0]/62,pos[1]/17,a,71,19)}
    <g transform="translate({mix(174+dx*Math.cos(rad)-dy*Math.sin(rad),at.x,fall)} {mix(76+dx*Math.sin(rad)+dy*Math.cos(rad),at.y,fall*fall)}) rotate({i*31%53-24+30*Math.sin(a)}) scale({mix(.54,.97,fall)})">
      {@render chickenBit(i,1,.14+.45*ease(stir,.13,.86)+.41*thick)}
    </g>
  {/each}
  {@render stirring(stir,1)}
  {@render simmer(p,.52+.40*thick)}
{/snippet}

{#if step===9}{@render season()}
{:else if step===10 || step===11}{@render sauceHob()}
{:else if step===12}<Drain progress={p}/>
{:else if step===13}{@render saute()}
{:else if step===14}{@render finish()}
{/if}
